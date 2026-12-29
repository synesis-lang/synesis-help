---
id: AGENT_FIELD_TYPES
title: "Recipe: choose the field types"
category: agent
summary: "From what the researcher wants to read at the end to the TYPE, SCOPE and BUNDLE of each field."
aliases: [choose field type, field types, types, type, which type, template design]
see_also: [BLOCK_FIELD, BLOCK_FIELDS_SPEC, MOD_SCOPE, MOD_BUNDLE, GUIDE_CASE_STUDIES, AGENT_GUIDELINES, TYPE_CODE, TYPE_CHAIN]
source: authored
order: 30
---

# Recipe: choose the field types

## 1. Ask what the answer looks like

Do not start from the types. Ask the researcher which table, list or figure
would answer the research question, and work backwards.

| They want to read | Type | Example |
|---|---|---|
| the exact words of the source | `TYPE_QUOTATION` | the excerpt |
| why the coder decided so | `TYPE_MEMO` | justification |
| themes or concepts that emerge | `TYPE_CODE` | `support_network` |
| who affects what, and how | `TYPE_CHAIN` | `rain -> CAUSES -> flood` |
| one of a few named categories | `TYPE_ENUMERATED` | stance: For, Against |
| a category with an order | `TYPE_ORDERED` | level: 1 Low, 2 High |
| a number in an interval | `TYPE_SCALE` | confidence, 0 to 100 |
| a theme that groups concepts | `TYPE_TOPIC` | in ONTOLOGY |
| a date | `TYPE_DATE` | date of the interview |
| a short free text | `TYPE_TEXT` | place, definition |

Two hesitations settle most cases:

- **CODE or ENUMERATED?** If the list may grow while coding, `CODE`. If a new
  value would be an error, `ENUMERATED`.
- **CODE or CHAIN?** If "and then what?" matters, `CHAIN`. Two codes in one
  ITEM say they occur together, not that one produces the other.

## 2. Choose the scope

What does the value vary with? The whole source: `SOURCE`. Each excerpt:
`ITEM`. The concept, wherever it appears: `ONTOLOGY`. See `MOD_SCOPE`.

What is already in the bibliography (year, journal, interviewee) is a SOURCE
field `ON BIBLIOGRAPHY`, never typed again (`MOD_ON_BIBLIOGRAPHY`).

## 3. Tie the qualifiers

If a field qualifies another (the status of a claim, the page of an
excerpt), put both in a `BUNDLE`. Without it, two claims and one status in
the same ITEM compile, and nobody can tell which claim it belongs to.

## 4. Start small

An excerpt, one analytic field and a memo are enough for the first five
sources. Each `REQUIRED` field has a cost in every ITEM.

## 5. Write and test

```text
synesis help-field CHAIN
synesis validate-template template.synt
```

Copy the closest case study instead of starting from nothing:
`synesis-help list --category case_study`. Then write the guidelines
(`AGENT_GUIDELINES`) and code a few excerpts by hand before running the AI
coder: a field nobody can fill by hand is not ready.

## Example

Question: *do residents attribute the flood to nature or to management, and
how sure are they?*

```synesis
TEMPLATE flood_attribution

ITEM FIELDS
    REQUIRED quote
    REQUIRED BUNDLE chain, certainty
    OPTIONAL memo_note
END ITEM FIELDS

FIELD quote TYPE QUOTATION
    SCOPE ITEM
    DESCRIPTION The words in which the resident explains the flood.
END FIELD

FIELD chain TYPE CHAIN
    SCOPE ITEM
    DESCRIPTION The cause the resident gives, linked to its effect.
    ARITY >= 2
    RELATIONS
        CAUSES: the speaker says one thing produced the other
        PREVENTS: the speaker says one thing stopped the other
    END RELATIONS
END FIELD

FIELD certainty TYPE ORDERED
    SCOPE ITEM
    DESCRIPTION How sure the speaker sounds of this attribution.
    VALUES
        [1] Doubtful: hedged ("maybe", "I think")
        [2] Assured: stated as a fact
    END VALUES
END FIELD

FIELD memo_note TYPE MEMO
    SCOPE ITEM
    DESCRIPTION Why the excerpt was read this way.
END FIELD
```

## See also

`BLOCK_FIELD`, `BLOCK_FIELDS_SPEC`, `MOD_SCOPE`, `MOD_BUNDLE`,
`GUIDE_CASE_STUDIES`, `AGENT_GUIDELINES`
