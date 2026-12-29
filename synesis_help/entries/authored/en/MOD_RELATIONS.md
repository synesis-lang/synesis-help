---
id: MOD_RELATIONS
title: "RELATIONS"
category: modifier
summary: "The closed list of relations a CHAIN may use, each with its meaning."
syntax: "RELATIONS <NAME>: <meaning> END RELATIONS"
aliases: [relation, relations]
see_also: [TYPE_CHAIN, GUIDE_CHAINS, MOD_ARITY, BLOCK_EXPORT, SYNESIS_E009, SYNESIS_E010, SYNESIS_E014, SYNESIS_E056]
source: authored
order: 34
---

# RELATIONS

## Description

The verbs of the project. Closing the list is what makes chains comparable:
`CAUSES`, `LEADS_TO` and `RESULTS_IN` chosen freely by three coders are one
relation counted three times.

## Syntax

```synesis
FIELD chain TYPE CHAIN
    SCOPE ITEM
    ARITY >= 2
    RELATIONS
        CAUSES: the source says A produces B
        PRECEDES: the source says A comes before B, no cause implied
    END RELATIONS
END FIELD
```

## Writing them

- Write the meaning as a test a coder can apply, and say what separates it
  from its nearest neighbour.
- Few relations are applied more consistently than many.
- The direction is part of the meaning: `A -> CAUSES -> B`.
- Names have no spaces; upper case is the convention.

## Rules

- With `RELATIONS`, a chain without one: `SYNESIS_E009`.
- A relation not declared: `SYNESIS_E010`.
- A concept with the name of a relation: `SYNESIS_E014`.
- Only in `CHAIN` (`SYNESIS_E056`).
- `MAP RELATIONS`, in an `EXPORT SKOS`, is another thing: it says how to
  export them (`BLOCK_EXPORT`).

## See also

`TYPE_CHAIN`, `GUIDE_CHAINS`, `MOD_ARITY`, `BLOCK_EXPORT`
