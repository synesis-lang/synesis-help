---
id: REF_MCP
title: "MCP servers and machine outputs"
category: reference
summary: "How agents drive synesis-coder and query the graph over MCP, and the JSON schemas they can rely on."
aliases: [mcp, mcp server, model context protocol, claude desktop, json schemas, queue, handoff]
see_also: [CLI_CODER_MCP, CLI_CODER_SCHEMA, CLI_CODER_STATUS, CLI_GRAPH_SERVE, ECO_CODER, ECO_GRAPH, AGENT_START]
source: authored
order: 80
---

# MCP servers and machine outputs

## Coding: `synesis-coder mcp`

```text
pip install "synesis-coder[mcp]"
```

A stdio server. The usual entry in the configuration of a client:

```json
{
  "mcpServers": {
    "synesis-coder": {"command": "synesis-coder", "args": ["mcp"]}
  }
}
```

| Tool | Does | Calls the model |
|---|---|---|
| `project_info` | reads the project: fields, counts, problems | no |
| `prompt` | returns the prompt that would be sent | no |
| `run_abstract` | codes the abstracts of a `.bib` | yes |
| `run_document` | codes one long document | yes |
| `run_dataset` | codes the records of the project | yes |
| `status` | what a run did and what is pending | no |
| `schema` | the JSON schemas | no |

Two rules protect the researcher. Every run needs a cap (`budget_tokens`),
and the output goes to a folder **outside** the project: a person reviews it
and brings it in.

## Reading a graph: `synesis-graph serve`

```text
synesis-graph arcadedb-embedded --project project.synp
synesis-graph serve --install claude-desktop
```

Keeps a local database running, with an MCP endpoint, read-only unless
`--allow-writes`. `--install vscode` writes the entry for VS Code. An agent
should first read the `ProjectContext` vertex: it holds the template and its
`GUIDELINES` (`ECO_GRAPH`).

## Outputs with a schema

| Output | Schema |
|---|---|
| `<project>.runs/<run>/units.jsonl`, one line per unit | `synesis-coder schema unit` |
| `summary.json` and `synesis-coder status --json` | `synesis-coder schema summary` |
| the file of `--json` in the coding commands | `synesis-coder schema json-output` |
| structured errors (`C001` and following) | `synesis-coder schema error` |

`synesis compile --diagnostics-json` is described in `REF_DIAGNOSTICS`; the
answers of this guide, in `ECO_HELP`.

## Without an API key

An assistant can answer in place of the model. The Synesis Skill calls this
*handoff*: the coder writes each request to a file, the assistant writes the
answer, and the coder parses and validates it as usual. In Python the same
mechanism is `synesis_coder.queue_client.QueueClient`.

## See also

`CLI_CODER_MCP`, `CLI_GRAPH_SERVE`, `REF_DIAGNOSTICS`, `ECO_CODER`,
`ECO_GRAPH`, `AGENT_START`
