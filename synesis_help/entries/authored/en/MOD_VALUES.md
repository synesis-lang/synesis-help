---
id: MOD_VALUES
title: "VALUES"
category: modifier
summary: "The closed list of an ENUMERATED or ORDERED field, each value with its meaning."
syntax: "VALUES [[<n>]] <name>: <meaning> END VALUES"
aliases: [value, values, value list, closed list]
see_also: [TYPE_ENUMERATED, TYPE_ORDERED, AGENT_FIELD_TYPES, SYNESIS_E027, SYNESIS_E086, SYNESIS_E087, SYNESIS_E088]
source: authored
order: 36
---

# VALUES

## Description

Required in `ENUMERATED` and `ORDERED`. The text after each name is the
criterion for choosing it: people, the AI coder and the graph read it.

## Syntax

```synesis
FIELD stance TYPE ENUMERATED
    SCOPE ITEM
    VALUES
        For: the speaker supports the measure
        Against: the speaker opposes it
        Not_stated: the excerpt does not say
    END VALUES
END FIELD
```

```synesis
FIELD strength TYPE ORDERED
    SCOPE ITEM
    VALUES
        [1] Weak: a single mention
        [2] Strong: repeated or emphasized
    END VALUES
END FIELD
```

## Rules

- `ORDERED` requires the `[n]` index and `ENUMERATED` refuses it
  (`SYNESIS_E087`).
- In the annotation, `ORDERED` is written as the index, `strength: 2`
  (`SYNESIS_E088`), and `ENUMERATED` as the name, with the same case
  (`SYNESIS_E027`).
- Names have no spaces: `Not_stated`.
- Only in these two types (`SYNESIS_E086`).

Include a value for "the source does not say" when silence is a possible
answer. Without it, coders and models guess.

## See also

`TYPE_ENUMERATED`, `TYPE_ORDERED`, `AGENT_FIELD_TYPES`
