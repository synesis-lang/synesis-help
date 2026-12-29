---
id: REF_WRITING
title: "Writing rules"
category: reference
summary: "Comments, indentation, long values, quotation marks, upper and lower case, names and encoding."
aliases: [comment, comments, continuation, continuation lines, multiline, quotes, quotation marks, case, case sensitive, case sensitivity, encoding, utf-8, indentation, tabs, names, naming, identifier, lexical rules, end, "#"]
see_also: [GRAMMAR, AGENT_PITFALLS, BLOCK_ITEM, MOD_GUIDELINES, SYNESIS_E033, SYNESIS_E076]
source: authored
order: 10
---

# Writing rules

## Blocks

A block opens with its keyword and closes with `END` plus the same keyword:
`ITEM ... END ITEM`, `ITEM FIELDS ... END ITEM FIELDS`. A bare `END` does not
close anything (`SYNESIS_E076`). Data blocks never nest: `ITEM` stands beside
`SOURCE`, not inside it. Empty lines are free. The order of the blocks in a
file does not matter.

## Indentation

Indent the content of a block, by the same amount within the block; four
spaces is the convention. A line that continues a value is indented **more**
than the field. The exception is the `DESCRIPTION` block of a project, whose
lines are not indented.

## Long values

Both forms give the same kind of value:

```synesis
ITEM @s1
    quote: the river rose without warning,
        and nobody had told us
    note:
        The speaker blames the lack of an alert,
        not the rain.
END ITEM
```

A field with a name and no value is an error: leave the line out.

## Several values

Codes are separated by commas. Any field may be repeated in a block, which
makes a list; fields of a `BUNDLE` pair by position (`MOD_BUNDLE`).

## Comments

A comment starts with `#` on **a line of its own**. After a value, `#` is
part of the value: `note: tired # check` stores `tired # check`. An indented
`#` line that continues a value, and any `#` line inside `GUIDELINES`, are
text too.

## Quotation marks

In `.synp` files, paths need double quotes. In field values they are
optional and, when written, are **kept** as part of the value. Choose one
form for the whole corpus.

## Upper and lower case

| Element | Case |
|---|---|
| keywords (`ITEM`, `item`) | ignored |
| field names | ignored |
| `@bibref` | ignored |
| concepts, when matched to `ONTOLOGY` | ignored |
| values of `ENUMERATED` | **must match** (`SYNESIS_E027`) |

Write concepts in one form anyway: people read them.

## Names

| Name | Accepts |
|---|---|
| concept, field, value, relation | letters (accents included), digits, `_` and `-`; no spaces (`SYNESIS_E033`) |
| `@bibref` | unaccented letters, digits, `_` and `-` |

A BibTeX key with `:`, `.` or `/` cannot be cited: rename it in the `.bib`.
Conventions: concepts and fields in `snake_case`, relations in `UPPER_CASE`.

## Encoding

Save files as UTF-8. Values may contain any character, in any script.

## See also

`GRAMMAR`, `AGENT_PITFALLS`, `BLOCK_ITEM`, `MOD_GUIDELINES`
