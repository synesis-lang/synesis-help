# synesis-help

**The Synesis language reference, offline, for people and AI agents.**

[Synesis](https://synesis-lang.org) is an open declarative language for knowledge produced by people or by AI: you declare your project's rules, and the compiler checks every representation against them and produces traceable structures for analysis, graphs and AI applications.

synesis-help answers "how do I write this?" without a browser: every keyword, field type and
diagnostic with syntax, description, example and see-also, in the terminal for people and as JSON
for agents. Inspired by the [Norton Guides](https://harbour.github.io/ng/c52g01b/menu.html) of the
Clipper ecosystem.

What changed in each version: [CHANGELOG.md](CHANGELOG.md).

## Usage

```bash
synesis-help                                  # open the guide (TUI)
synesis-help lookup CHAIN                     # one entry in the terminal
synesis-help lookup --budget-tokens           # any option of any tool
synesis-help lookup "synesis compile"         # any command, with its options
synesis-help lookup INDEX_AZ                  # everything, in alphabetical order
synesis-help search bundle status             # full-text search
synesis-help list --category case_study       # what exists in a category
synesis-help export --llms site/              # llms.txt and llms-full.txt
```

### For agents

Start from `synesis-help lookup AGENT_START`. Agents and scripts use `--format=json`:

```bash
synesis-help lookup E047 --format=json        # SYNESIS_E047 (short forms work)
synesis-help lookup MissingRequiredField --format=json   # as --diagnostics-json reports it
synesis-help search "epistemic status" --format=json
synesis-help list --format=json
```

- Every answer carries `help_version`, `synesis_version` (the compiler the
  generated entries were derived from), `installed_synesis_version` and `locale`.
- `lookup` reports how it matched (`id`, `title`, `alias`, `prefix`, `search`) and
  returns `suggestions` when nothing matches.
- Exit codes: `0` found, `1` not found, `2` usage error.

The Synesis Skill for Claude Code calls these commands before writing or
fixing a template.

### Keys

The active panel has a lit frame; the bottom bar shows the keys that work in
it.

| Key | Action |
|---|---|
| `↑` `↓` | move in the list / scroll the text |
| `Enter` | go forward (category → entries → text) |
| `F2` | open the cross-references ("See also") |
| `F3` or `/` | incremental search |
| `Backspace` | go back |
| `Tab` | switch panel |
| `Esc` | quit |

## Content

259 entries in English, plus one for each option and variable; see [INDEX.md](INDEX.md).

| Category | Entries | Origin |
|---|---|---|
| Overview | 11 | authored |
| Blocks | 10 | authored |
| Field types | 10 | generated from the compiler |
| Modifiers | 14 | authored |
| Linkage | 1 | generated from the compiler |
| Case studies | 9 | authored, compiled as projects |
| For AI agents | 5 | authored; wrong and correct forms are compiled |
| Reference | 8 | authored; the grammar is generated |
| Ecosystem | 5 | captured from each module's `--help` |
| Commands | 30 | captured from each command's `--help` |
| Diagnostics | 156 | generated from the compiler |
| Parameters A–Z | — | derived from the commands and variables when the index is built |

**Case studies** are complete projects (template, annotations, ontology,
project file, exports) adapted from real research: literature reviews, factor
reviews, exegesis of a term, news framing, linked assessments, survey
answers, topical indexes, participatory diagnosis, causation coding. Names,
sources and excerpts are fictitious; the designs are real. Start from
`GUIDE_CASE_STUDIES`.

## How the content is kept in sync

What the compiler knows about itself (type × property matrix, diagnostic
codes and messages) is **derived by probing it**, never copied, so the guide
cannot drift from the compiler. What takes methodological judgement (what a
type is for, how to design a template, the case studies) is authored and
lives apart.

```text
synesis_help/entries/
├── _generated/en/   generated from the compiler: never edit by hand
└── authored/en/     human content: this is where you write
```

The guide is English-only: one source, regenerated with every compiler
release. Agents translate for researchers who work in other languages.

Writing guide: `synesis-help docs`.

## Tools

```bash
python tools/generate_entries.py           # generate derived entries
python tools/generate_ecosystem.py         # capture the --help of modules and commands
python tools/generate_entries.py --check   # fail on drift (CI)
python tools/generate_index.py             # write INDEX.md
python tools/validate_entries.py           # frontmatter, ids, links, English
python tools/check_examples.py             # examples compile; wrong forms fail as stated
```

`check_examples.py` compiles every example against the installed `synesis`,
and builds each case study as a project and compiles it. It is what keeps an
example written today from rotting silently when the compiler evolves.

## Installation

```bash
pip install synesis-help
```

Requires Python 3.10+ and the `synesis` compiler, installed as a dependency;
the derived entries are generated by probing it.

From the repository:

```bash
git clone https://github.com/synesis-lang/synesis-help
cd synesis-help
pip install -e ".[dev]"
synesis-help build     # compile the index from the entries
```

The index (`guide.db`) is not versioned: it is built on first run and again
whenever the version or an entry changes.

## Relation to the ecosystem

Depends on [`synesis`](https://github.com/synesis-lang/synesis) and imports
`synesis.language_info` and `synesis.ast.results` as the derived source of
truth.

## Synesis ecosystem

| Module | Role | Repository |
|---|---|---|
| Compiler | Validates a project against its template and exports the knowledge | [synesis](https://github.com/synesis-lang/synesis) |
| Coder | Method-guided AI extraction; agents drive it over MCP | [synesis-coder](https://github.com/synesis-lang/synesis-coder) |
| Skill | The assistant: teaches the language and runs a project with you, in Claude or OpenCode | [synesis-skill](https://github.com/synesis-lang/synesis-skill) |
| Graph | Materializes the knowledge in graph databases for queries, metrics and AI agents | [synesis-graph](https://github.com/synesis-lang/synesis-graph) |
| Explorer | VS Code extension: editing, validation, conceptual navigation, relation views | [synesis-vscode](https://github.com/synesis-lang/synesis-vscode) |
| LSP | Language server: the compiler's diagnostics in any editor | [synesis-lsp](https://github.com/synesis-lang/synesis-lsp) |
| **Help** ← you are here | Offline language reference for people and agents | [synesis-help](https://github.com/synesis-lang/synesis-help) |
| Zotero | Sources, highlights and notes enter the project | [zotero-synesis-export](https://github.com/synesis-lang/zotero-synesis-export) |

Website: [synesis-lang.org](https://synesis-lang.org) · Documentation: [English](https://synesis-lang.org/en/) · [Português](https://synesis-lang.org/pt/) · Examples: [case-studies](https://github.com/synesis-lang/case-studies)

---

## License

Distributed under the **GNU Affero General Public License, version 3 only
(AGPL-3.0-only), with the Synesis Data-Output Exception**; see
[LICENSE](LICENSE) and [LICENSE.exception](LICENSE.exception).

SPDX identifier: `LicenseRef-Synesis-AGPL-3.0-with-Data-Output-Exception`

**What you take from the guide is yours.** Text you copy from an entry into
your template, script or paper is not covered by the AGPL and carries no
copyleft obligation towards Synesis. See `LICENSE.exception`.

The copyleft applies to the **guide as software**: modifying and distributing
it, or offering it as a network service, requires publishing the code under
the same license.

## How to cite

De Britto, C. M. (2026). *synesis-help: reference guide to the Synesis
language* (version 0.6.0) [Software]. https://github.com/synesis-lang/synesis-help

See [CITATION.cff](CITATION.cff); GitHub reads it and offers the citation.

