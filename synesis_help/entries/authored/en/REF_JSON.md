---
id: REF_JSON
title: "The compiled JSON"
category: reference
summary: "The sections of the file written by EXPORT JSON and synesis compile --json, for scripts and dashboards."
aliases: [json, compiled json, json export, json schema, output format, corpus, traceability]
see_also: [BLOCK_EXPORT, CLI_SYNESIS_COMPILE, CLI_SYNESIS_EXPORT, REF_PYTHON, GUIDE_CHAINS]
source: authored
order: 50
---

# The compiled JSON

## Description

One file with the whole project: template, bibliography, concepts and
annotations. `synesis-graph` reads it, and so can any script. Prefer it to
parsing `.syn` files.

## Sections

| Key | Content |
|---|---|
| `version` | version of this format |
| `export_metadata` | counts, date, compiler; `until_phase` when partial |
| `project` | name, includes, `METADATA`, `DESCRIPTION` |
| `template` | `field_specs` by field name, with type, scope, values, relations and guidelines; required, optional and bundled fields |
| `bibliography` | the `.bib` entries, by bibref |
| `dataset` | values read by `ON DATASET`, by bibref |
| `ontology` | the concepts and their fields |
| `indices` | `hierarchy`, `triples`, `topics`, `code_frequency` |
| `corpus` | one record per `ITEM` |

## A record of `corpus`

```json
{
  "id": "s1_item0001",
  "source_ref": "@s1",
  "data": {
    "quote": "the rain made the river rise",
    "chain": [{"from": "rain", "relation": "CAUSES", "to": "flood"}],
    "status": "Asserted",
    "note": ["the speaker sounds sure"],
    "level": null
  },
  "traceability": {"file": "data.syn", "line": 4}
}
```

- **Field names come from the template.** A script that expects `quote` works
  for one project. To be general, find the field by its `type` in
  `template.field_specs`.
- **A field without a value** is null. Accept its absence too.
- **One value or a list.** `CODE`, `CHAIN` and `MEMO` fields come as lists.
  Others come as a single value, and as a list when repeated in the ITEM:
  a script must accept both. The members of a `BUNDLE` pair by position.
- **Long values keep their line breaks** (`\n`).
- **`id` follows the position** of the ITEM. Inserting an ITEM above changes
  the ones below: do not use it as a permanent reference.
- **Paths are relative** to the folder of the `.synp`
  (`paths_relative_to`).

`export_metadata.timestamp` changes at each run. To make two exports of the
same project identical, set `GENERATED_AT` in the `EXPORT` block
(`BLOCK_EXPORT`).

## See also

`BLOCK_EXPORT`, `CLI_SYNESIS_COMPILE`, `REF_PYTHON`, `GUIDE_CHAINS`
