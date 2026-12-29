---
id: AGENT_FIX_ERRORS
title: "Recipe: from a diagnostic to the fix"
category: agent
summary: "Read the diagnostics as data, look each one up, fix the cause and know what must not be fixed alone."
aliases: [fix errors, fix, debug, interpret diagnostic]
see_also: [REF_DIAGNOSTICS, REF_EXIT_CODES, AGENT_PITFALLS, CLI_SYNESIS_COMPILE, GUIDE_PROBLEMS]
source: authored
order: 50
---

# Recipe: from a diagnostic to the fix

## Steps

1. **Compile to a file.**

```text
synesis compile project.synp --diagnostics-json diag.json
```

   Exit code 1 means errors; 2, that the command itself was wrong
   (`REF_EXIT_CODES`).

2. **Group by `code`.** Forty occurrences of one code usually have one
   cause. Fix `SYNESIS_E076` (a file that could not be read) first: a file
   that does not parse contributes no blocks, and other errors follow from
   that.

3. **Look it up.** The `code` field holds the class name of the diagnostic,
   and the guide accepts it:

```text
synesis-help lookup MissingRequiredField --format=json
```

   `see_also` lists the blocks and modifiers whose rule was broken.

4. **Open the line** in `file` and `line`. For `SYNESIS_E076` the position is
   inside the message, and the real cause may be a few lines above: usually a
   block that was not closed.

5. **Fix and compile again** until only the warnings you can explain remain.

## Fix alone, or ask

| Situation | Do |
|---|---|
| syntax: unclosed block, indentation, spaces in a code | fix |
| value in the wrong form (label for index, case) | fix |
| undeclared file (`SYNESIS_E061`, `SYNESIS_E062`) | ask: include it or move it? |
| missing required field (`SYNESIS_E020`) | fill it **from the source**; if the source is silent, ask |
| reference not in the `.bib` (`SYNESIS_E001`) | ask for the reference |
| value outside a closed list (`SYNESIS_E027`) | case or spelling: fix; a new value: ask |
| undeclared relation (`SYNESIS_E010`) | use a declared one only if it means the same; otherwise ask |
| duplicate concept (`SYNESIS_E068`) | ask which definition holds |

The dividing line: correcting how something is **written** is yours;
changing what it **says**, or what the template allows, is the
researcher's.

## Warnings

They do not stop the compilation, and each one is a question. The usual two:
codes without a concept (`SYNESIS_E090`; list them with `--check-codes`) and
a `SOURCE` without any `ITEM` (`SYNESIS_E003`). `--strict` makes warnings
count as errors, for a final check.

## See also

`REF_DIAGNOSTICS`, `REF_EXIT_CODES`, `AGENT_PITFALLS`, `GUIDE_PROBLEMS`
