---
id: REF_EXIT_CODES
title: "Exit codes"
category: reference
summary: "What each command returns to the shell, and whether it wrote its output."
aliases: [exit code, exit codes, return code, exit status, ci, continuous integration]
see_also: [REF_DIAGNOSTICS, CLI_SYNESIS_COMPILE, CLI_SYNESIS_EXPORT, CLI_CODER_ANCHOR, AGENT_FIX_ERRORS]
source: authored
order: 30
---

# Exit codes

## synesis

| Code | `synesis compile` |
|---|---|
| 0 | no errors; there may be warnings |
| 1 | errors, or warnings with `--strict` |
| 2 | wrong usage, or the `.synp` does not exist |

- **With errors, no artifact is written**: an old `out.json` in the folder is
  still the old one. The file of `--diagnostics-json` is always written.
- **`--force`** writes the artifacts despite the errors and **still returns
  1**. What it writes may lack the blocks that failed.
- **`synesis export`** returns 0 when the project has no `EXPORT` block: it
  had nothing to do. Check that the file exists.
- **`synesis check`** looks at the syntax of one file, not at the project. A
  file it accepts can still fail in `compile`.

## synesis-coder

| Code | Meaning |
|---|---|
| 0 | done |
| 1 | error |
| 2 | wrong usage |
| 3 | incomplete: some units are pending (a spending cap was reached, or a unit failed), or `anchor --strict` did not find every quotation |
| 4 | conflict: a file changed while the command ran; nothing was written |

After a 3, `synesis-coder status project.synp` shows what is pending, and
`--resume` (in `abstract`) continues.

## synesis-help

0 found, 1 not found, 2 wrong usage.

## In continuous integration

```text
synesis compile project.synp --strict
synesis-coder anchor annotations.syn --project project.synp --strict
```

Test for "not zero", not for a given number.

## See also

`REF_DIAGNOSTICS`, `CLI_SYNESIS_COMPILE`, `CLI_CODER_ANCHOR`,
`AGENT_FIX_ERRORS`
