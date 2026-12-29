---
id: AGENT_START
title: "Working with Synesis as an agent"
category: agent
summary: "The commands, the loop and the rules of conduct for an AI agent that writes or fixes Synesis files."
aliases: [agents, agent, ai agents, llm, claude, claude code, opencode, skill, assistant]
see_also: [AGENT_PITFALLS, AGENT_FIELD_TYPES, AGENT_GUIDELINES, AGENT_FIX_ERRORS, REF_WRITING, REF_EXIT_CODES, REF_DIAGNOSTICS, REF_MCP]
source: authored
order: 10
---

# Working with Synesis as an agent

## Description

Synesis is a small language with a strict compiler. Do not write it from
memory: its keywords resemble other languages and its rules do not. Look the
construct up here, write it, and let the compiler judge.

## Before writing

```text
synesis --version
synesis-help list --format=json
synesis-help lookup AGENT_PITFALLS --format=json
synesis-help lookup BLOCK_ITEM --format=json
synesis-help search "status of a claim" --format=json
```

`lookup` accepts an entry ID, a keyword (`ARITY`), a code (`E033`), the class
name of a diagnostic (`MissingRequiredField`), a command
(`"synesis compile"`), an option (`--strict`) or a variable
(`SYNESIS_CODER_MODEL`). `INDEX_AZ` lists them all. Read `match` in the answer: with `search` the entry is
only the best guess, and `suggestions` lists others.

`synesis_version` is the compiler this guide describes;
`installed_synesis_version`, the one that will judge your files. When they
differ, the compiler is right.

## The loop

1. **Read** the `.synp`, then the `.synt`. The template defines the fields;
   a field name from another project does not exist here.
2. **Write** one file, or one block of each kind.
3. **Compile** and read the diagnostics as data:

```text
synesis compile project.synp --diagnostics-json diag.json
```

4. **Fix** by code, not by trial: `AGENT_FIX_ERRORS`.
5. **Check the evidence.** A file that compiles can still quote words the
   source does not contain:

```text
synesis-coder anchor annotations.syn --project project.synp --strict
```

## Rules of conduct

- **Never write a quotation from memory.** Copy it from the source text you
  have open. A paraphrase in a `QUOTATION` field is fabricated evidence.
- **Never invent a bibliographic entry** to silence `SYNESIS_E001`. Ask for
  the reference.
- **Do not weaken the template to make the data pass.** Turning `REQUIRED`
  into `OPTIONAL`, or adding a value to a closed list, changes the method:
  that decision belongs to the researcher.
- **Do not use `--force`** to get an artifact out of a project with errors,
  unless the person asked for a partial file and knows it is one.
- **Leave what you were not asked to change.** Codes and definitions carry
  decisions you do not see.
- **Say what was not checked.** Compiling proves the form, not the reading.

## Coding a corpus

Writing a few blocks by hand is fine. For a corpus use `synesis-coder`: it
builds the prompt from the template, validates every block, retries what
fails and records what was sent and received. Agents reach it through the
command line or MCP (`REF_MCP`).

## Without a shell

`synesis-help export --llms <folder>` writes `llms.txt` (index) and
`llms-full.txt` (every entry), to attach to a conversation.

## See also

`AGENT_PITFALLS`, `AGENT_FIELD_TYPES`, `AGENT_GUIDELINES`,
`AGENT_FIX_ERRORS`, `REF_WRITING`, `REF_DIAGNOSTICS`
