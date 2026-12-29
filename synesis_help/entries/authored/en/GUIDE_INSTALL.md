---
id: GUIDE_INSTALL
title: "Installing"
category: overview
summary: "The packages, the VS Code extension, the Zotero plugin and the assistant, and how to check them."
aliases: [install, installation, installing, pip, uv, vscode, vs code, editor, zotero, update, upgrade, path]
see_also: [GUIDE_START, GUIDE_ECOSYSTEM, GUIDE_PROBLEMS, REF_ENVIRONMENT, ECO_LSP]
source: authored
order: 24
---

# Installing

## The packages

Python 3.10 or later. Install what you will use; only the first is required.

```text
pip install synesis synesis-lsp synesis-help
pip install synesis-coder
pip install synesis-graph
```

| Optional extra | For |
|---|---|
| `"synesis-coder[mcp]"` | agents that drive the coder over MCP |
| `"synesis-graph[embeddings]"` | semantic search in the graph |
| `pandas` | tables in Python (`REF_PYTHON`) |

Check:

```text
synesis --version
synesis-help lookup GUIDE_START
```

Update the tools together, so that all of them follow the same compiler:

```text
pip install -U synesis synesis-lsp synesis-help synesis-coder
```

## VS Code

1. Install `synesis` and `synesis-lsp`.
2. Install the **Synesis** extension.
3. Open the **folder** of the project, not a single file.

Errors appear as you type, with completion, hover and the relation views. If
the panels stay empty, see `GUIDE_PROBLEMS`.

## Zotero

The plugin `zotero-synesis-export` turns the highlights and notes you made on
PDFs into Synesis annotations. Install its `.xpi` file in Zotero (Tools →
Plugins), select the items, right-click, *Export Annotations to Synesis*. The
exported file still has to follow your template: compile it.

## An assistant

The Synesis Skill guides a researcher through a whole project in
conversation. In Claude Code:

```text
/plugin marketplace add synesis-lang/synesis-skill
/plugin install synesis@synesis-lang
```

It also runs in Claude Desktop and in OpenCode, which can use a model of your
own laboratory. Installers and instructions:
`https://github.com/synesis-lang/synesis-skill`.

## A model for the coder

`synesis-coder` needs a model: a key in the `.env` of the project, or a local
server. See `REF_ENVIRONMENT`. The compiler and this guide work offline.

## See also

`GUIDE_START`, `GUIDE_ECOSYSTEM`, `GUIDE_PROBLEMS`, `REF_ENVIRONMENT`
