# Copyright (c) 2026 Christian Maciel De Britto
# SPDX-License-Identifier: LicenseRef-Synesis-AGPL-3.0-with-Data-Output-Exception
"""Compile the Markdown entries into a SQLite index with full-text search.

The modern equivalent of a compiled .NG file: entries live in Markdown (easy to
edit and review), and queries run on a binary index that opens instantly.
"""

from __future__ import annotations

import hashlib
import os
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator, Optional

from .parameters import derived_entries

#: Ordem de apresentacao das categorias no painel esquerdo.
CATEGORY_ORDER = [
    ("overview", "Overview"),
    ("block", "Blocks"),
    ("field_type", "Field types"),
    ("modifier", "Modifiers"),
    ("linkage", "Linkage"),
    ("case_study", "Case studies"),
    ("agent", "For AI agents"),
    ("reference", "Reference"),
    ("ecosystem", "Ecosystem"),
    ("command", "Commands"),
    ("parameter", "Parameters A–Z"),
    ("diagnostic", "Diagnostics"),
]
CATEGORY_LABEL = dict(CATEGORY_ORDER)


@dataclass(frozen=True)
class Entry:
    id: str
    title: str
    category: str
    summary: str
    syntax: str
    body: str
    see_also: tuple[str, ...]
    source: str
    #: Posicao dentro da categoria. Menor vem primeiro; 100 e o padrao, e
    #: empate cai no alfabetico. Serve para que a ordem seja DIDATICA — do
    #: panorama ao detalhe — e nao alfabetica por acidente.
    order: int = 100
    #: Other words that lead here (keywords, diagnostic class names).
    aliases: tuple[str, ...] = ()

    @property
    def category_label(self) -> str:
        return CATEGORY_LABEL.get(self.category, self.category)


def _parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Devolve (metadados, corpo). Sem frontmatter, metadados vazios."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    meta: dict[str, str] = {}
    for line in text[3:end].splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = _unquote(value.strip())
    return meta, text[end + 4 :].lstrip("\n")


def _unquote(value: str) -> str:
    """Value of a frontmatter line: outer quotes removed, `\\"` and `\\\\` undone.

    Without this, a syntax such as `OUTPUT \\"<file>\\"` reached the index and
    the JSON contract with the backslashes still in it.
    """
    if len(value) >= 2 and value[0] == value[-1] == '"':
        value = value[1:-1]
        return value.replace('\\"', '"').replace("\\\\", "\\")
    return value.strip('"')


_COMMENT = re.compile(r"<!--.*?-->\s*", re.DOTALL)


def _strip_comments(body: str) -> str:
    """Remove comentarios HTML — sao nota para quem edita, nao conteudo."""
    return _COMMENT.sub("", body).lstrip("\n")


def _parse_list(raw: str) -> tuple[str, ...]:
    raw = raw.strip()
    if raw.startswith("["):
        raw = raw[1:-1] if raw.endswith("]") else raw[1:]
    return tuple(x.strip().strip('"`') for x in raw.split(",") if x.strip())


def read_entries(root: Path) -> Iterator[Entry]:
    """Le as entries de disco, mesclando geradas e autorais pelo `id`.

    Uma entry autoral com o mesmo `id` de uma gerada substitui o corpo: e a
    camada de sobreposicao descrita no estudo (secao 4.3).
    """
    merged: dict[str, Entry] = {}
    # Geradas primeiro, autorais depois — as ultimas vencem.
    for sub in ("_generated", "authored"):
        base = root / sub
        if not base.exists():
            continue
        for md in sorted(base.rglob("*.md")):
            meta, body = _parse_frontmatter(md.read_text(encoding="utf-8"))
            eid = meta.get("id")
            if not eid:
                continue
            merged[eid] = Entry(
                id=eid,
                title=meta.get("title", eid),
                category=meta.get("category", "?"),
                summary=meta.get("summary", ""),
                syntax=meta.get("syntax", ""),
                body=_strip_comments(body),
                see_also=_parse_list(meta.get("see_also", "")),
                source=meta.get("source", "?"),
                order=int(meta.get("order", 100)),
                aliases=_parse_list(meta.get("aliases", "")),
            )
    yield from merged.values()


SCHEMA = """
CREATE TABLE entry (
    id        TEXT PRIMARY KEY,
    title     TEXT NOT NULL,
    category  TEXT NOT NULL,
    summary   TEXT,
    syntax    TEXT,
    body      TEXT,
    source    TEXT,
    "order"   INTEGER NOT NULL DEFAULT 100,
    locale    TEXT NOT NULL DEFAULT 'en'
);
CREATE TABLE meta (
    key   TEXT PRIMARY KEY,
    value TEXT
);
CREATE TABLE link (
    from_id TEXT NOT NULL,
    to_id   TEXT NOT NULL
);
CREATE TABLE alias (
    term TEXT PRIMARY KEY,
    id   TEXT NOT NULL
);
CREATE INDEX idx_link_from ON link(from_id);
CREATE INDEX idx_entry_cat ON entry(category);
CREATE VIRTUAL TABLE entry_fts USING fts5(
    id UNINDEXED, title, summary, body,
    tokenize = 'unicode61 remove_diacritics 2'
);
"""


_REQUIRES = re.compile(r'^requires_synesis:\s*"?>=\s*([0-9][^"\s]*)', re.MULTILINE)


def derived_synesis_version(entries_dir: Path) -> str:
    """Compiler version the generated entries were derived from ("" if unknown)."""
    versions = set()
    for md in (entries_dir / "_generated").rglob("*.md"):
        m = _REQUIRES.search(md.read_text(encoding="utf-8"))
        if m:
            versions.add(m.group(1))
    if not versions:
        return ""
    return max(versions, key=lambda v: tuple(int(x) if x.isdigit() else 0 for x in re.split(r"[.]", v)))


def fingerprint(entries_dir: Path, version: str) -> str:
    """Identity of what an index was built from: help version plus the entry files.

    Uses size and modification time, not content: it runs on every command.
    An upgrade with pip, or an edited entry, changes it.
    """
    digest = hashlib.sha256(version.encode())
    for md in sorted(entries_dir.rglob("*.md")):
        stat = md.stat()
        rel = md.relative_to(entries_dir).as_posix()
        digest.update(f"\n{rel} {stat.st_size} {stat.st_mtime_ns}".encode())
    return digest.hexdigest()


#: How many entries a diagnostic points to when it has no hand-written links.
MAX_BACKLINKS = 6


def _backlinks(entries: list[Entry]) -> list[tuple[str, str]]:
    """For each diagnostic without `see_also`, the entries that explain its construct.

    They are the entries that cite the code: the block or modifier whose rule it
    enforces comes first, in the presentation order of the categories.
    """
    rank = {key: i for i, key in enumerate(
        ("block", "modifier", "field_type", "linkage", "agent", "reference",
         "overview", "case_study"))}
    citing = sorted((e for e in entries if e.category in rank),
                    key=lambda e: (rank[e.category], e.order, e.id))
    cited: dict[str, list[str]] = {}
    for e in citing:
        codes = set(re.findall(r"SYNESIS_[EWI]\d+", e.body)) | set(e.see_also)
        for code in codes:
            cited.setdefault(code, []).append(e.id)
    return [(e.id, target) for e in entries
            if e.category == "diagnostic" and not e.see_also
            for target in cited.get(e.id, [])[:MAX_BACKLINKS]]


def build(entries_dir: Path, db_path: Path, version: str = "") -> int:
    """(Re)build the index and return the number of entries written.

    Written to a temporary file and moved into place, so that two commands
    started together (agents do that) never read a half-written index.
    """
    db_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = db_path.with_name(f"{db_path.name}.{os.getpid()}.tmp")
    tmp.unlink(missing_ok=True)
    stamp = fingerprint(entries_dir, version)
    try:
        total = _write(entries_dir, tmp, version, stamp)
        try:
            os.replace(tmp, db_path)
        except PermissionError as exc:  # Windows: another instance has it open
            raise RuntimeError(
                f"The index is in use and cannot be rebuilt:"
                f" {db_path}\nClose the guide (synesis-help) and try again."
            ) from exc
    finally:
        tmp.unlink(missing_ok=True)
    return total


def _write(entries_dir: Path, db_path: Path, version: str, stamp: str) -> int:
    con = sqlite3.connect(db_path)
    try:
        con.executescript(SCHEMA)
        rows = list(read_entries(entries_dir))
        rows += derived_entries(rows, Entry)
        con.executemany(
            'INSERT INTO entry (id,title,category,summary,syntax,body,'
            'source,"order") VALUES (?,?,?,?,?,?,?,?)',
            [
                (e.id, e.title, e.category, e.summary, e.syntax, e.body,
                 e.source, e.order)
                for e in rows
            ],
        )
        con.executemany(
            "INSERT INTO link (from_id,to_id) VALUES (?,?)",
            [(e.id, t) for e in rows for t in e.see_also] + _backlinks(rows),
        )
        con.executemany(
            "INSERT OR IGNORE INTO alias (term,id) VALUES (?,?)",
            [(a.lower(), e.id) for e in rows for a in e.aliases],
        )
        con.executemany(
            "INSERT INTO entry_fts (id,title,summary,body) VALUES (?,?,?,?)",
            [(e.id, f"{e.title} {' '.join(e.aliases)}", e.summary, e.body) for e in rows],
        )
        con.executemany(
            "INSERT INTO meta (key,value) VALUES (?,?)",
            [("synesis_version", derived_synesis_version(entries_dir)),
             ("help_version", version),
             ("fingerprint", stamp),
             ("locale", "en")],
        )
        con.commit()
        return len(rows)
    finally:
        con.close()


class Guide:
    """Consulta somente-leitura sobre o indice compilado."""

    def __init__(self, db_path: Path) -> None:
        self.con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        self.con.row_factory = sqlite3.Row

    def _entry(self, row: sqlite3.Row) -> Entry:
        see = [
            r["to_id"]
            for r in self.con.execute(
                "SELECT to_id FROM link WHERE from_id=?", (row["id"],)
            )
        ]
        return Entry(
            id=row["id"],
            title=row["title"],
            category=row["category"],
            summary=row["summary"] or "",
            syntax=row["syntax"] or "",
            body=row["body"] or "",
            see_also=tuple(see),
            source=row["source"] or "?",
            order=row["order"] if "order" in row.keys() else 100,
        )

    def categories(self) -> list[tuple[str, str, int]]:
        """(chave, rotulo, contagem) na ordem de apresentacao."""
        counts = {
            r["category"]: r["n"]
            for r in self.con.execute(
                "SELECT category, COUNT(*) n FROM entry GROUP BY category"
            )
        }
        return [
            (key, label, counts[key])
            for key, label in CATEGORY_ORDER
            if key in counts
        ]

    def by_category(self, category: str) -> list[Entry]:
        rows = self.con.execute(
            'SELECT * FROM entry WHERE category=? ORDER BY "order", title',
            (category,),
        )
        return [self._entry(r) for r in rows]

    def get(self, entry_id: str) -> Optional[Entry]:
        row = self.con.execute(
            "SELECT * FROM entry WHERE id=?", (entry_id,)
        ).fetchone()
        return self._entry(row) if row else None

    def search(self, query: str, limit: int = 60) -> list[Entry]:
        """Busca full-text. Termos parciais casam por prefixo."""
        query = query.strip()
        if not query:
            return []
        # Cada termo vira prefixo, para busca incremental enquanto digita.
        terms = " ".join(f'"{t}"*' for t in re.findall(r"\w+", query))
        if not terms:
            return []
        # Quem procura "chain" quer o verbete CHAIN, nao o erro que mais
        # repete a palavra. Casamento no titulo/id vem primeiro; so depois
        # entra o ranking de relevancia do FTS.
        like = f"{query.lower()}%"
        try:
            rows = self.con.execute(
                "SELECT e.* FROM entry_fts f JOIN entry e ON e.id=f.id"
                " WHERE entry_fts MATCH ?"
                " ORDER BY"
                "   CASE WHEN lower(e.title) = ? THEN 0"
                "        WHEN lower(e.title) LIKE ? THEN 1"
                "        WHEN lower(e.id) LIKE ? THEN 2"
                # Options and variables are found by name; in a search for
                # words they come after the entries that explain a subject.
                "        WHEN e.category = 'parameter' OR e.id = 'INDEX_AZ' THEN 4"
                "        ELSE 3 END,"
                "   rank"
                " LIMIT ?",
                (terms, query.lower(), like, like, limit),
            ).fetchall()
        except sqlite3.OperationalError:
            return []
        return [self._entry(r) for r in rows]

    def search_any(self, query: str, limit: int = 10) -> list[Entry]:
        """Looser search for suggestions: any term matches (OR), by relevance."""
        words = re.findall(r"\w+", query)
        if not words:
            return []
        terms = " OR ".join(f'"{w}"*' for w in words)
        try:
            rows = self.con.execute(
                "SELECT e.* FROM entry_fts f JOIN entry e ON e.id=f.id"
                " WHERE entry_fts MATCH ? ORDER BY"
                " (e.category = 'parameter' OR e.id = 'INDEX_AZ'), rank LIMIT ?",
                (terms, limit),
            ).fetchall()
        except sqlite3.OperationalError:
            return []
        return [self._entry(r) for r in rows]

    def find(self, term: str) -> tuple[Optional[Entry], str]:
        """Entry for a lookup term and how it matched: id, title, alias, prefix or search.

        `E047` finds `SYNESIS_E047`; `chain` finds the CHAIN type before any
        entry that merely mentions chains.
        """
        term = term.strip()
        if not term:
            return None, ""
        # `synesis compile --strict` asks about the option.
        option = term.split()[-1].split("=")[0]
        entry = self.get(term) or self.get(term.upper())
        if entry is None and option.startswith("--"):
            entry = self.get(option.lower())
        if entry:
            return entry, "id"
        row = self.con.execute(
            "SELECT * FROM entry WHERE lower(title)=? ORDER BY"
            " CASE category WHEN 'field_type' THEN 0 WHEN 'block' THEN 1"
            " WHEN 'modifier' THEN 2 ELSE 3 END LIMIT 1",
            (term.lower(),),
        ).fetchone()
        if row:
            return self._entry(row), "title"
        row = self.con.execute(
            "SELECT e.* FROM alias a JOIN entry e ON e.id=a.id WHERE a.term=?",
            (" ".join(term.lower().split()),),
        ).fetchone()
        if row:
            return self._entry(row), "alias"
        entry = self.get("--" + re.sub(r"[\s_]+", "-", term.lower()))
        if entry:
            return entry, "prefix"
        upper = term.upper().replace(" ", "_")
        for prefix in ("SYNESIS_", "TYPE_", "BLOCK_", "MOD_", "GUIDE_", "CASE_", "AGENT_",
                       "REF_", "ECO_", "CLI_SYNESIS_", "CLI_CODER_", "CLI_GRAPH_"):
            entry = self.get(prefix + upper.replace("-", "_") if prefix.startswith("CLI_")
                             else prefix + upper)
            if entry:
                return entry, "prefix"
        found = self.search(term, limit=1)
        if found:
            return found[0], "search"
        return None, ""

    def all(self, category: Optional[str] = None) -> list[Entry]:
        """Every entry, in presentation order (category, then didactic order)."""
        order = {key: i for i, (key, _label) in enumerate(CATEGORY_ORDER)}
        cats = [category] if category else [k for k, _l in CATEGORY_ORDER]
        out: list[Entry] = []
        for cat in sorted(cats, key=lambda c: order.get(c, 99)):
            out.extend(self.by_category(cat))
        return out

    def meta(self, key: str) -> str:
        try:
            row = self.con.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
        except sqlite3.OperationalError:  # index built by an older version
            return ""
        return (row[0] if row else "") or ""

    def total(self) -> int:
        return self.con.execute("SELECT COUNT(*) FROM entry").fetchone()[0]

    def close(self) -> None:
        self.con.close()
