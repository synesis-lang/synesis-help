# Copyright (c) 2026 Christian Maciel De Britto
# SPDX-License-Identifier: LicenseRef-Synesis-AGPL-3.0-with-Data-Output-Exception
"""An upgrade or an edit must never leave the old index answering.

`pip install -U` from 0.4.1 to 0.5.0 kept `data/guide.db`: the new version
answered with the old entries and said nothing.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import pytest

from synesis_help import cli
from synesis_help.index import Guide

ENTRY = """---
id: {id}
title: "{id}"
category: overview
summary: "{summary}"
source: authored
---

# {id}
"""


@pytest.fixture
def install(tmp_path, monkeypatch) -> Path:
    """A package folder of its own, with one entry and no index."""
    entries = tmp_path / "entries" / "authored" / "en"
    entries.mkdir(parents=True)
    (entries / "GUIDE_A.md").write_text(ENTRY.format(id="GUIDE_A", summary="first"), encoding="utf-8")
    monkeypatch.setattr(cli, "ENTRIES", tmp_path / "entries")
    monkeypatch.setattr(cli, "DB", tmp_path / "data" / "guide.db")
    monkeypatch.setattr(cli, "_user_db", lambda: tmp_path / "cache" / "guide.db")
    return entries


def _summary(entry_id: str) -> str | None:
    guide = Guide(cli._ensure_db())
    try:
        entry = guide.get(entry_id)
        return entry.summary if entry else None
    finally:
        guide.close()


def test_new_version_rebuilds(install, monkeypatch) -> None:
    assert _summary("GUIDE_A") == "first"
    before = cli.DB.stat().st_mtime_ns
    assert _summary("GUIDE_A") == "first"
    assert cli.DB.stat().st_mtime_ns == before  # nothing changed: not rebuilt
    monkeypatch.setattr(cli, "__version__", "99.0.0")
    cli._ensure_db()
    assert cli.DB.stat().st_mtime_ns != before


def test_changed_and_added_entries_rebuild(install) -> None:
    assert _summary("GUIDE_A") == "first"
    (install / "GUIDE_A.md").write_text(ENTRY.format(id="GUIDE_A", summary="second one"), encoding="utf-8")
    (install / "GUIDE_B.md").write_text(ENTRY.format(id="GUIDE_B", summary="new"), encoding="utf-8")
    assert _summary("GUIDE_A") == "second one"
    assert _summary("GUIDE_B") == "new"


def test_index_of_an_older_version_is_replaced(install) -> None:
    """The index of 0.5.0 had only two keys in `meta`."""
    cli.DB.parent.mkdir(parents=True)
    con = sqlite3.connect(cli.DB)
    con.execute("CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT)")
    con.execute("INSERT INTO meta VALUES ('locale', 'en')")
    con.commit()
    con.close()
    assert _summary("GUIDE_A") == "first"


def test_corrupt_index_is_replaced(install) -> None:
    cli.DB.parent.mkdir(parents=True)
    cli.DB.write_bytes(b"not a database")
    assert _summary("GUIDE_A") == "first"


def test_read_only_package_uses_the_user_folder(install, monkeypatch) -> None:
    real = cli.build

    def build(entries, db, version=""):
        if db == cli.DB:
            raise PermissionError("read-only")
        return real(entries, db, version)

    monkeypatch.setattr(cli, "build", build)
    assert cli._ensure_db() == cli._user_db()
    assert _summary("GUIDE_A") == "first"


def test_no_temporary_file_is_left(install) -> None:
    cli._ensure_db()
    assert [p.name for p in cli.DB.parent.iterdir()] == ["guide.db"]


def test_envelope_names_both_compilers(capsys) -> None:
    from importlib.metadata import version

    cli.main(["lookup", "TYPE_CHAIN", "--format=json"])
    data = json.loads(capsys.readouterr().out)
    assert data["installed_synesis_version"] == version("synesis")


@pytest.mark.parametrize("argv", [
    ["lookup", "--strict", "--format=json"],
    ["lookup", "--format", "json", "--strict"],
])
def test_an_option_can_be_looked_up(capsys, argv) -> None:
    """argparse would refuse `--strict` as an unknown option of this command."""
    assert cli.main(argv) == cli.EXIT_FOUND
    data = json.loads(capsys.readouterr().out)
    assert (data["id"], data["category"], data["query"]) == ("--strict", "parameter", "--strict")


def test_export_llms(tmp_path, capsys) -> None:
    assert cli.main(["export", "--llms", str(tmp_path / "out")]) == cli.EXIT_FOUND
    index = (tmp_path / "out" / "llms.txt").read_text(encoding="utf-8")
    full = (tmp_path / "out" / "llms-full.txt").read_text(encoding="utf-8")
    assert index.startswith("# ") and "- AGENT_START: " in index
    assert "<!-- entry TYPE_CHAIN |" in full and "`--budget-tokens`" in full
