---
id: REF_DIAGNOSTICS
title: "Reading diagnostics"
category: reference
summary: "Severities, the line printed by the compiler, the JSON of --diagnostics-json and how to find the entry of a problem."
aliases: [diagnostics, severity, error, errors, warning, warnings, diagnostics json, error codes]
see_also: [REF_EXIT_CODES, AGENT_FIX_ERRORS, GUIDE_PROBLEMS, CLI_SYNESIS_COMPILE, SYNESIS_E076, SYNESIS_E090]
source: authored
order: 40
---

# Reading diagnostics

## In the terminal

```text
data.syn:12:5  [ERROR]  Required field `quote` missing in ITEM block
```

File, line, column, severity, message. The line does **not** show the code.
To find the entry, search the words of the message
(`synesis-help search required field missing`) or use the JSON below. In the
editor, the message shown by the extension is the longer one, with the
suggested fix.

## Severities

| Severity | Effect |
|---|---|
| error | stops the compilation: no artifact is written |
| warning | reported; with `--strict` it counts as an error |
| info | a notice; never changes the result |

The letter of a code is not always its severity: `SYNESIS_E003` and
`SYNESIS_E090` are warnings. The entry of each code states it.

## As JSON

`synesis compile project.synp --diagnostics-json diag.json` writes:

| Key | Content |
|---|---|
| `format`, `version` | `synesis-diagnostics`, `1` |
| `synesis` | version of the compiler |
| `project` | the `.synp` |
| `exit_code` | the code the command returns |
| `errors`, `warnings`, `info` | how many of each |
| `diagnostics` | the list |

Each diagnostic has `severity`, `code`, `message`, `file`, `line` and
`column`. Here `code` is the **class name** (`MissingRequiredField`), not the
number. `synesis-help lookup` accepts both:

```text
synesis-help lookup MissingRequiredField
synesis-help lookup E020
```

## Undefined codes

By default the compiler reports codes without an `ONTOLOGY` block in one
summary line (`SYNESIS_E090`). With `--check-codes` it lists each occurrence
and suggests near names, which is how a misspelled code is found.

## See also

`REF_EXIT_CODES`, `AGENT_FIX_ERRORS`, `GUIDE_PROBLEMS`,
`CLI_SYNESIS_COMPILE`
