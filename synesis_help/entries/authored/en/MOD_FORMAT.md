---
id: MOD_FORMAT
title: "FORMAT"
category: modifier
summary: "The interval of a SCALE field."
syntax: "FORMAT [<min>..<max>]"
see_also: [TYPE_SCALE, TYPE_ORDERED, SYNESIS_E026, SYNESIS_E030, SYNESIS_E054]
source: authored
order: 38
---

# FORMAT

## Description

Required in `SCALE`: the lowest and the highest value accepted, both
included. Here the brackets are part of the syntax, not a mark of optional.

## Syntax

```synesis
FIELD confidence TYPE SCALE
    SCOPE ITEM
    DESCRIPTION Certainty of the coder about this reading.
    FORMAT [1..5]
END FIELD
```

## Rules

- Whole numbers from zero up. `[-2..2]` does not parse, and a decimal in the
  annotation is `SYNESIS_E026`.
- A value outside the interval: `SYNESIS_E030`.
- Only in `SCALE` (`SYNESIS_E054`).

If each step has a meaning, use `ORDERED`: its `VALUES` say what each number
stands for, and two coders apply the same scale.

## See also

`TYPE_SCALE`, `TYPE_ORDERED`
