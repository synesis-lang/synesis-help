# Copyright (c) 2026 Christian Maciel De Britto
# SPDX-License-Identifier: LicenseRef-Synesis-AGPL-3.0-with-Data-Output-Exception
"""Anything a reader can type leads to the right entry: keywords, codes, options."""

from __future__ import annotations

import dataclasses
import inspect
import re
from pathlib import Path

import pytest
from synesis.ast import results

from synesis_help.cli import ENTRIES
from synesis_help.index import Guide, build
from synesis_help.parameters import LANGUAGE_PROPERTIES, parse_options

GRAMMAR = Path(results.__file__).resolve().parent.parent / "grammar" / "synesis.lark"
DIRECT = {"id", "title", "alias", "prefix"}


@pytest.fixture(scope="module")
def guide(tmp_path_factory):
    db = tmp_path_factory.mktemp("coverage") / "guide.db"
    build(ENTRIES, db)
    g = Guide(db)
    yield g
    g.close()


def _keywords() -> list[str]:
    return re.findall(r"^KW_(\w+?)(?:\.\d+)?:", GRAMMAR.read_text(encoding="utf-8"), re.MULTILINE)


def test_every_keyword_has_an_entry(guide) -> None:
    words = _keywords()
    assert len(words) > 40
    lost = [w for w in [*words, *LANGUAGE_PROPERTIES] if guide.find(w)[1] not in DIRECT]
    assert not lost, f"keywords that only match by text search: {lost}"


def test_grammar_entry_lists_every_keyword(guide) -> None:
    listed = re.findall(r"[A-Z]+", guide.get("GRAMMAR").body.split("```text")[1])
    assert set(_keywords()) <= set(listed)


def test_every_diagnostic_is_found_by_code_and_class_name(guide) -> None:
    """`--diagnostics-json` reports class names, so an agent looks them up."""
    checked = 0
    for name, cls in vars(results).items():
        code = getattr(cls, "CODE", None)
        if not (inspect.isclass(cls) and dataclasses.is_dataclass(cls) and isinstance(code, str)):
            continue
        entry, how = guide.find(name)
        assert entry is not None and (entry.id, how) == (code, "alias"), name
        checked += 1
    assert checked > 150


def test_every_diagnostic_points_to_its_construct(guide) -> None:
    lost = [e.id for e in guide.all("diagnostic") if not e.see_also]
    assert not lost, f"add them to DIAGNOSTIC_TOPICS in tools/generate_entries.py: {lost}"


def test_every_option_of_every_command_is_found(guide) -> None:
    commands = guide.all("command")
    assert len(commands) >= 30
    for command in commands:
        text = command.body.split("```text\n")[1].split("```")[0]
        assert "SYNESIS CODER (v" not in text, f"{command.id}: banner left in the text"
        text = text.partition("Options:")[2]
        for name in set(re.findall(r"^ {2}(?:-\w, )?(--[a-z][\w-]*)", text, re.MULTILINE)):
            if name == "--help":
                continue
            entry, how = guide.find(name)
            assert entry is not None and entry.id == name and how == "id", (command.id, name)
            assert command.id in entry.see_also


def test_index_lists_commands_options_words_and_variables(guide) -> None:
    body = guide.get("INDEX_AZ").body
    for term in ("synesis compile", "synesis-coder anchor", "--budget-tokens", "BUNDLE",
                 "NAMESPACE", "SYNESIS_CODER_MODEL", "ANTHROPIC_API_KEY"):
        assert f"| `{term}` |" in body, term


@pytest.mark.parametrize("term,expected", [
    ("--strict", "--strict"),
    ("budget tokens", "--budget-tokens"),
    ("synesis compile --strict", "--strict"),
    ("synesis compile", "CLI_SYNESIS_COMPILE"),
    ("critique", "CLI_CODER_CRITIQUE"),
    ("SYNESIS_CODER_MODEL", "SYNESIS_CODER_MODEL"),
    ("Exit Code", "REF_EXIT_CODES"),
    ("REQUIRED", "BLOCK_FIELDS_SPEC"),
    (".synr", "GUIDE_FILES"),
])
def test_ways_of_asking(guide, term, expected) -> None:
    entry, how = guide.find(term)
    assert entry is not None and entry.id == expected and how in DIRECT


def test_all_links_resolve(guide) -> None:
    ids = {e.id for e in guide.all()}
    broken = [(e.id, t) for e in guide.all() for t in e.see_also if t not in ids]
    assert not broken


def test_parse_options_handles_long_names_and_broken_words() -> None:
    text = """Usage: x

Options:
  -o, --output PATH          Where to write. Needs the synesis-
                             graph package.
  --very-long-option-name [a|b]
                             On the next line.
  --flag                     Ends the list.

Examples:
  --not-an-option            in an example
"""
    assert parse_options(text) == [
        ("-o, --output PATH", "Where to write. Needs the synesis-graph package."),
        ("--very-long-option-name [a|b]", "On the next line."),
        ("--flag", "Ends the list."),
    ]
