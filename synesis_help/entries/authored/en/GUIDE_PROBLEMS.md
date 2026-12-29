---
id: GUIDE_PROBLEMS
title: "When something goes wrong"
category: overview
summary: "Common situations, by what you see: files ignored, exports missing, empty panels, commands not found."
aliases: [troubleshooting, problems, problem, help, faq, not working, command not found]
see_also: [REF_DIAGNOSTICS, REF_EXIT_CODES, REF_WRITING, GUIDE_FILES, GUIDE_INSTALL, AGENT_FIX_ERRORS]
source: authored
order: 90
---

# When something goes wrong

## The compiler says a file "could not be read"

It is almost always syntax, not the disk (`SYNESIS_E076`). The message gives
line and column. Look there and a little above: an `END` without the block
name, a value continued without indentation, a field with no value. In a
template, look for a `GUIDELINES` line that starts with "End". `REF_WRITING`
has the rules.

## Many errors at once

Fix the first file that could not be read and compile again. Its blocks were
missing, and other errors followed from that.

## I do not understand a message

```text
synesis-help search required field missing
```

Search the words of the message; the terminal does not show the code
(`REF_DIAGNOSTICS`).

## It compiled, and the output is the old one

With errors nothing is written: check the last lines of the output. If there
were none, check the path; `OUTPUT` is relative to the folder of the `.synp`.

## `synesis export` wrote nothing

The `.synp` has no `EXPORT` block (`BLOCK_EXPORT`). For a single file,
`synesis compile project.synp --json out.json` needs no block.

## My annotations do not appear

The file is not in an `INCLUDE`, or is outside the included folder
(`GUIDE_FILES`). The compiler reports undeclared `.syn` and `.syno` files of
the project folder (`SYNESIS_E061`, `SYNESIS_E062`).

## Two spellings of one code

`synesis compile project.synp --check-codes` lists every code without a
concept and suggests the near ones. To join two concepts and keep the
history, see `USE` in `MOD_ROLE`.

## The VS Code panels are empty

Open the folder that contains the `.synp`, not a file or a parent folder.
Check that `python -m pip show synesis-lsp` finds the package. If it is
outside the `PATH`, set `synesisExplorer.lsp.pythonPath` in the settings.

## "Command not found"

The folder where `pip` puts commands is not in the `PATH`, or the package is
in another environment. `python -m pip show synesis` tells where it is.

## The coder does not start

It names what is missing: the key of the model, an `INCLUDE` that does not
exist, an invalid template. Compile the project first, then run the coder
from the folder that has the `.env` (`REF_ENVIRONMENT`).

## The coder stopped before the end

Exit code 3: something is pending. `synesis-coder status project.synp` shows
what, and `synesis-coder abstract ... --resume` continues.

## See also

`REF_DIAGNOSTICS`, `REF_EXIT_CODES`, `REF_WRITING`, `GUIDE_FILES`,
`GUIDE_INSTALL`
