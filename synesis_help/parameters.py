# Copyright (c) 2026 Christian Maciel De Britto
# SPDX-License-Identifier: LicenseRef-Synesis-AGPL-3.0-with-Data-Output-Exception
"""Entries derived from other entries: one per option and variable, and the A-Z index.

They have no file. The text of an option lives in the entry of its command
(captured from `--help`), and that of a variable in `REF_ENVIRONMENT`; here
they are only turned around, so that `lookup --strict` answers which commands
take the option and what it does in each. Built with the index: nothing to
keep in sync.
"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING, Iterable

if TYPE_CHECKING:
    from .index import Entry

#: `  -o, --output PATH  Help text`, or the names alone when they are long.
_OPTION = re.compile(r"^ {2}(-\S.*?)(?: {2,}(\S.*))?$")
_NAME = re.compile(r"(?<![\w-])--?[A-Za-z][\w-]*")
_VARIABLE = re.compile(r"`([A-Z][A-Z_]+)`")
_FENCE = re.compile(r"```text\n(.*?)```", re.DOTALL)

#: Properties that are ordinary words for the grammar, so not in its keywords.
LANGUAGE_PROPERTIES = (
    "ALIAS_LABEL", "GENERATED_AT", "HIERARCHY", "INPUT", "INSTRUCTION", "LABEL",
    "LANGUAGE", "MIN_SOURCES", "NAMESPACE", "NOTE", "OUTPUT", "REGISTRY", "RULES", "USE",
)


def parse_options(help_text: str) -> list[tuple[str, str]]:
    """(declaration, help) of each option in a `--help` text."""
    out: list[tuple[str, str]] = []
    inside = False
    for line in help_text.splitlines():
        if re.match(r"^(Global )?Options:", line):
            inside = True
            continue
        if not inside:
            continue
        if line and not line.startswith(" "):  # next section
            inside = False
            continue
        m = _OPTION.match(line)
        if m:
            out.append((m.group(1).strip(), (m.group(2) or "").strip()))
        elif line.strip() and out:
            decl, text = out[-1]
            # A word broken at a hyphen by the line width: `synesis-` + `graph`.
            glue = "" if re.search(r"\w-$", text) else " "
            out[-1] = (decl, f"{text}{glue}{line.strip()}".strip())
    return out


def _first_sentence(text: str) -> str:
    """Enough to recognize the option in a list; the entry has the whole text."""
    text = re.sub(r"\s*\[(?:default|required|x>)[^\]]*\]", "", text)
    return re.split(r"(?<=[a-z)\]])\. (?=[A-Z])", text)[0].rstrip(".") + "."


def _commands(entries: Iterable[Entry]) -> list[Entry]:
    """The entries that hold a `--help`: every command, and the global options."""
    return sorted((e for e in entries if e.category == "command"
                   or (e.category == "ecosystem" and e.source == "generated")),
                  key=lambda e: (e.category != "command", e.order))


def _option_entries(entries: list[Entry], make: type[Entry]) -> list[Entry]:
    uses: dict[str, list[tuple[Entry, str, str]]] = {}
    shorts: dict[str, set[str]] = {}
    for e in _commands(entries):
        fence = _FENCE.search(e.body)
        for decl, text in parse_options(fence.group(1) if fence else ""):
            names = _NAME.findall(decl)
            longs = [n for n in names if n.startswith("--")]
            for name in longs:
                uses.setdefault(name, []).append((e, decl, text))
                shorts.setdefault(name, set()).update(n for n in names if n not in longs)
    out = []
    for name, found in sorted(uses.items()):
        if name == "--help":
            continue
        # Commands that explain the option in the same words share a section.
        groups: dict[tuple[str, str], list[Entry]] = {}
        for e, decl, text in found:
            groups.setdefault((decl, text), []).append(e)
        body = [f"# {name}", ""]
        for (decl, text), users in groups.items():
            body += [f"## {', '.join(u.title for u in users)}", "",
                     f"`{decl}`", "", text or "(no description)", "",
                     "Entry: " + ", ".join(f"`{u.id}`" for u in users), ""]
        titles = list(dict.fromkeys(e.title for e, _d, _t in found))
        shown = ", ".join(titles[:3]) + (f" and {len(titles) - 3} more" if len(titles) > 3 else "")
        out.append(make(
            id=name, title=name, category="parameter",
            summary=f"{shown}: {_first_sentence(found[0][2])}",
            syntax=found[0][1], body="\n".join(body).strip(),
            see_also=tuple(dict.fromkeys(e.id for e, _d, _t in found)),
            source="derived", aliases=tuple(sorted(shorts[name])),
        ))
    return out


def _variable_entries(entries: list[Entry], make: type[Entry]) -> list[Entry]:
    page = next((e for e in entries if e.id == "REF_ENVIRONMENT"), None)
    out: dict[str, Entry] = {}
    header: list[str] = []
    for line in page.body.splitlines() if page else []:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) != 3:
            continue
        if cells[0] == "Variable":
            header = cells
            continue
        for name in _VARIABLE.findall(cells[0]):
            out[name] = make(
                id=name, title=name, category="parameter", summary=cells[2].replace("**", ""),
                syntax=f"{name}=<value>",
                body="\n".join([f"# {name}", "", "Environment variable.", "", cells[2], "",
                                f"{header[1]}: {cells[1]}", "",
                                "Where to write it: `REF_ENVIRONMENT`"]),
                see_also=("REF_ENVIRONMENT",), source="derived",
            )
    return [out[k] for k in sorted(out)]


def language_words(entries: list[Entry]) -> list[tuple[str, Entry]]:
    """Every keyword and property of the language, with the entry that explains it."""
    by_word: dict[str, Entry] = {}
    for e in entries:
        for alias in e.aliases:
            by_word.setdefault(alias.upper(), e)
    for category in ("reference", "overview", "modifier", "block", "field_type"):
        for e in entries:
            if e.category == category:
                by_word[e.title.upper()] = e
    grammar = next((e for e in entries if e.id == "GRAMMAR"), None)
    fence = _FENCE.search(grammar.body) if grammar else None
    keywords = re.findall(r"[A-Z_]+", fence.group(1)) if fence else []
    return [(w, by_word[w]) for w in sorted({*keywords, *LANGUAGE_PROPERTIES}) if w in by_word]


def index_sections(entries: list[Entry], parameters: list[Entry]) -> list[tuple[str, list[tuple[str, str, str]]]]:
    """The A-Z index: (section, [(term, summary, entry ID)])."""
    options = [e for e in parameters if e.id.startswith("--")]
    variables = [e for e in parameters if not e.id.startswith("--")]
    commands = sorted((e for e in entries if e.category == "command"), key=lambda e: e.title)
    return [
        ("Commands", [(e.title, e.summary, e.id) for e in commands]),
        ("Options", [(e.title, e.summary, ", ".join(e.see_also)) for e in options]),
        ("Words of the language", [(w, e.summary, e.id) for w, e in language_words(entries)]),
        ("Environment variables", [(e.title, e.summary, "REF_ENVIRONMENT") for e in variables]),
    ]


def _cell(text: str) -> str:
    """A `|` inside a cell would end it, in the terminal and on the web."""
    return text.replace("|", "/")


def index_tables(entries: list[Entry], parameters: list[Entry]) -> list[str]:
    """The A-Z index as Markdown lines."""
    lines: list[str] = []
    for section, rows in index_sections(entries, parameters):
        lines += [f"## {section}", "", "| Term | What it is |", "|---|---|"]
        lines += [f"| `{term}` | {_cell(summary)} |" for term, summary, _ids in rows]
        lines.append("")
    return lines


def derived_entries(entries: list[Entry], make: type[Entry]) -> list[Entry]:
    """Options, variables and the A-Z index, ready to enter the database."""
    parameters = _option_entries(entries, make) + _variable_entries(entries, make)
    if not parameters:
        return []
    index = make(
        id="INDEX_AZ", title="Index A–Z", category="overview",
        summary="Every command, option, keyword, property and variable, in alphabetical order.",
        syntax="",
        body="\n".join([
            "# Index A–Z", "",
            "Any term below opens with `synesis-help lookup <term>`, dashes included",
            "(`lookup --strict`), or with F3 in the guide.", "",
            *index_tables(entries, parameters),
        ]).strip(),
        see_also=("GUIDE_START", "GUIDE_ECOSYSTEM", "GRAMMAR", "REF_ENVIRONMENT"),
        source="derived", order=22,
        aliases=("index", "a-z", "options", "option", "commands", "command", "parameters",
                 "parameter", "flags", "flag"),
    )
    return [index, *parameters]
