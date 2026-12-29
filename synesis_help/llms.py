# Copyright (c) 2026 Christian Maciel De Britto
# SPDX-License-Identifier: LicenseRef-Synesis-AGPL-3.0-with-Data-Output-Exception
"""The guide as two text files for language models (the llms.txt convention).

`llms.txt` is the index, one line per entry; `llms-full.txt` holds every entry.
For an agent with a shell, `lookup` and `search` are better: they cost a few
hundred tokens instead of the whole guide. These files serve the ones without
a shell, and the web site.
"""

from __future__ import annotations

from pathlib import Path

from .index import Guide
from .texts import DOCS, __version__

ABOUT = (
    "Synesis is a declarative language for qualitative research and knowledge "
    "representation: a template declares the fields and rules of a project, and the "
    "compiler checks every annotation against them and exports traceable data."
)


def export_llms(guide: Guide, folder: Path) -> list[Path]:
    """Write `llms.txt` and `llms-full.txt` into `folder`; return their paths."""
    # Options and variables are in the entries of their commands, and in the A-Z index.
    entries = [e for e in guide.all() if e.category != "parameter"]
    versions = f"synesis-help {__version__}, for synesis {guide.meta('synesis_version')}"

    index = ["# Synesis language reference", "", f"> {ABOUT}", "",
             f"Reference of the language and its tools ({versions}). The text of every",
             "entry is in `llms-full.txt`, after a comment with the entry ID. With a shell,",
             "`synesis-help lookup <ID> --format=json` returns one entry.", "",
             f"Tutorials and methodology: {DOCS}"]
    full = ["# Synesis language reference (complete)", "", f"> {ABOUT}", "",
            f"Version: {versions}."]
    category = ""
    for e in entries:
        if e.category != category:
            category = e.category
            index += ["", f"## {e.category_label}", ""]
        index.append(f"- {e.id}: {e.summary}")
        full += ["", "", f"<!-- entry {e.id} | {e.category_label} -->", "", e.body.strip()]

    folder.mkdir(parents=True, exist_ok=True)
    out = [folder / "llms.txt", folder / "llms-full.txt"]
    for path, lines in zip(out, (index, full)):
        path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return out
