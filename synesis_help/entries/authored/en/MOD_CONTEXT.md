---
id: MOD_CONTEXT
title: "CONTEXT FROM DATASET"
category: modifier
summary: "Shows a section of the source's record to the AI coder while it fills a field."
syntax: "CONTEXT FROM DATASET \"<section>\"[, \"<section>\"]"
aliases: [context, from, dataset]
see_also: [MOD_ON_BIBLIOGRAPHY, MOD_INCLUDE, BLOCK_FIELD, CLI_CODER_DATASET, CASE_LINKED_PROFILES]
source: authored
order: 55
---

# CONTEXT FROM DATASET

## Description

In projects with structured records (`INCLUDE DATASET`, one TOML per source),
names the sections `synesis-coder dataset` sends to the model with this
field. It guides the generation; it is not a source of values and the
compiler does not require them.

| Want | Use |
|---|---|
| the model to **read** the record and write the field | `CONTEXT FROM DATASET` |
| the value **copied** from the record, with no model | `ON DATASET` (`MOD_ON_BIBLIOGRAPHY`) |

## Syntax

```synesis
FIELD expertise TYPE CODE
    SCOPE ITEM
    DESCRIPTION Research areas shown by the record.
    CONTEXT FROM DATASET "profile", "projects.titles"
END FIELD
```

The paths are quoted, in dot notation, relative to the record. It is a line
of the `FIELD`, not of the `... FIELDS` block.

## Rules

- Without quotes it does not parse (`SYNESIS_E076`).
- The records are declared with `INCLUDE DATASET` in the `.synp`
  (`MOD_INCLUDE`).

## See also

`MOD_ON_BIBLIOGRAPHY`, `MOD_INCLUDE`, `BLOCK_FIELD`, `CLI_CODER_DATASET`
