---
id: MOD_ARITY
title: "ARITY"
category: modifier
summary: "How many concepts a CHAIN must have."
syntax: "ARITY <operator> <n>"
see_also: [TYPE_CHAIN, GUIDE_CHAINS, MOD_RELATIONS, SYNESIS_E007, SYNESIS_E048, SYNESIS_E055]
source: authored
order: 32
---

# ARITY

## Description

Required in every `CHAIN` field. It counts **concepts**, not relations or
arrows: `rain -> CAUSES -> flood` has two.

## Syntax

```synesis
FIELD chain TYPE CHAIN
    SCOPE ITEM
    ARITY >= 2
    RELATIONS
        CAUSES: one factor produces another
    END RELATIONS
END FIELD
```

Operators: `>=`, `<=`, `=`, `>`, `<`.

## Choosing

- `ARITY = 2`: one claim per chain. Simplest to count and to compare, and
  each claim can have its own status in a `BUNDLE`.
- `ARITY >= 2`: longer paths in one line, when the sequence itself is the
  finding.

## Rules

- A chain with another number of concepts: `SYNESIS_E007`.
- An `ARITY` above what the declared relations allow: `SYNESIS_E048`.
- Only in `CHAIN` (`SYNESIS_E055`).

## See also

`TYPE_CHAIN`, `GUIDE_CHAINS`, `MOD_RELATIONS`
