---
id: REF_ENVIRONMENT
title: "Environment variables"
category: reference
summary: "The settings of synesis-coder and the other tools, with defaults, and where to write them."
aliases: [environment, environment variable, environment variables, env, ".env", dotenv, api key, model, openrouter, ollama, budget, configuration, settings]
see_also: [ECO_CODER, BLOCK_PHASE, REF_MCP, GUIDE_REVIEW, REF_EXIT_CODES]
source: authored
order: 70
---

# Environment variables

## Where they are read

`synesis-coder` takes the first value it finds, in this order:

1. the option on the command line (`--model`, `--concurrent`);
2. the environment of the shell;
3. the `.env` file of the project, found from the folder where the command
   runs;
4. the file named in `SYNESIS_CODER_ENV_FILE`, for defaults shared by
   several projects.

A `.env` holds keys: never commit it, and never paste it into a conversation
with an assistant.

## Connection

| Variable | Default | Meaning |
|---|---|---|
| `SYNESIS_CODER_BACKEND` | `anthropic` | `anthropic`, or `openai` for any compatible server (OpenRouter, Ollama, vLLM, llama.cpp) |
| `ANTHROPIC_API_KEY` | — | key of the `anthropic` backend |
| `SYNESIS_CODER_API_URL` | `http://localhost:11434` | server of the `openai` backend |
| `SYNESIS_CODER_API_KEY` | — | its key; a local server needs none |
| `SYNESIS_CODER_MODEL` | see `synesis-coder --help` | model name |

## Generation

| Variable | Default | Meaning |
|---|---|---|
| `SYNESIS_CODER_LANGUAGE` | the template's | language of the free-text fields (`pt-BR`) |
| `SYNESIS_CODER_MAX_TOKENS` | the model's | output limit of **each call** |
| `SYNESIS_CODER_TEMPERATURE` | `0` | ignored by models that refuse it |
| `SYNESIS_CODER_MAX_RETRIES` | `3` | attempts to correct a block that does not compile |
| `SYNESIS_CODER_CONCURRENT` | the command's | simultaneous calls; use `1` with one local GPU |
| `SYNESIS_CODER_THINKING_BUDGET` | `0` | above 0 turns reasoning on |
| `SYNESIS_CODER_EFFORT` | the model's | `anthropic`: `low`, `medium`, `high`, `xhigh`, `max` |
| `SYNESIS_CODER_THINKING_RESERVE` | `8000` | extra output tokens when the model reasons without a budget |
| `SYNESIS_CODER_REASONING_EFFORT` | off | `openai` backend: `none`, `minimal`, `low`, `medium`, `high` |

## Rules of the method

| Variable | Default | Meaning |
|---|---|---|
| `SYNESIS_CODER_REQUIRE_GUIDELINES` | off | `1` stops when a field has no `GUIDELINES` |
| `SYNESIS_CODER_CODEBOOK` | `200` | how many concepts already used are shown to the model; `0` turns it off |
| `SYNESIS_CODER_CONCEPT_REFRESH` | at least `10` | `document`: chunks between updates of the concept list; `0` keeps one list |
| `SYNESIS_CODER_QUOTE_CHECK` | on | `0` stops checking, while coding, that each quotation is in the text |
| `SYNESIS_CODER_QUOTE_LITERAL` | off | `1` makes that check exact |
| `SYNESIS_CODER_QUOTE_HEADINGS` | on | `0` accepts a quotation that runs into the next section title |

## Spending and records

| Variable | Default | Meaning |
|---|---|---|
| `SYNESIS_CODER_BUDGET_TOKENS` | none | input plus output tokens of the **whole run**; at the cap no new call starts and the exit code is 3 |
| `SYNESIS_CODER_BUDGET_COST` | none | the same cap in US dollars; needs the two prices below |
| `SYNESIS_CODER_PRICE_IN`, `SYNESIS_CODER_PRICE_OUT` | — | dollars per million tokens |
| `SYNESIS_CODER_REPORT` | on | `0` writes no run record |
| `SYNESIS_CODER_REPORT_DIR` | `<project>.runs/` | folder of the run records |
| `SYNESIS_CODER_MAX_RPM` | `50` | requests per minute (`anthropic`) |
| `SYNESIS_CODER_MAX_INPUT_TPM` | `40000` | input tokens per minute (`anthropic`) |
| `SYNESIS_CODER_MAX_OUTPUT_TPM` | `8000` | output tokens per minute (`anthropic`) |

Calls already in flight finish: with concurrency N, a run may pass the cap
by up to N calls.

## Review and phases

| Variable | Default | Meaning |
|---|---|---|
| `SYNESIS_CODER_CRITIQUE_MODEL` | the main model | critic of `critique` and `refine` |
| `SYNESIS_CODER_CRITIQUE_BACKEND` | the main one | a second connection, so the critic is not the author |
| `SYNESIS_CODER_CRITIQUE_API_URL` | the main one | its server |
| `SYNESIS_CODER_CRITIQUE_API_KEY` | the main one | its key |
| `SYNESIS_CODER_SUSPICION_THRESHOLD` | `0.20` | from which score an ITEM is flagged |
| `SYNESIS_CODER_NORMALIZATION_MODEL` | the main model | model of `normalize` |
| `SYNESIS_CODER_MERGE_CONFIDENCE_THRESHOLD` | `0.65` | minimum confidence to unify two codes |
| `SYNESIS_CODER_REFINE_MODEL` | the main model | model that rewrites in `refine` |
| `SYNESIS_CODER_REFINE_MAX_ITER` | `2` | rounds per ITEM in `refine` |

Each `PHASE` may have its own connection:
`SYNESIS_CODER_PHASE_<NAME>_MODEL`, `_BACKEND`, `_API_URL` and `_API_KEY`
(`BLOCK_PHASE`).

## Other tools

| Variable | Tool | Meaning |
|---|---|---|
| `SYNESIS_DB_PASSWORD` | `synesis-graph serve` | password of the local database (8 or more characters); generated when absent |
| `SYNESIS_MCP_CONFIG` | `synesis-graph serve --install` | configuration file of the chat client, when it is not in the usual place |
| `SYNESIS_LSP_LOG_LEVEL` | `synesis-lsp` | `DEBUG`, `INFO`, `WARNING`, `ERROR` |

The credentials of Neo4j and ArcadeDB servers go in the `config.toml` of
`synesis-graph`, not in variables.

## Example

```text
# .env, beside the .synp
SYNESIS_CODER_BACKEND=openai
SYNESIS_CODER_API_URL=https://openrouter.ai/api
SYNESIS_CODER_API_KEY=<your key>
SYNESIS_CODER_MODEL=<provider/model>
SYNESIS_CODER_LANGUAGE=pt-BR
SYNESIS_CODER_BUDGET_TOKENS=500000
```

## See also

`ECO_CODER`, `BLOCK_PHASE`, `REF_MCP`, `GUIDE_REVIEW`
