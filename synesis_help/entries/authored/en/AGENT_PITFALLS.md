---
id: AGENT_PITFALLS
title: "Pitfalls: what models get wrong"
category: agent
summary: "The mistakes language models make in Synesis files, each with the wrong form, its code and the correct form."
aliases: [pitfalls, common mistakes, common errors, mistakes, wrong]
see_also: [AGENT_START, REF_WRITING, AGENT_FIX_ERRORS, GRAMMAR, BLOCK_ITEM, BLOCK_TEMPLATE]
source: authored
order: 20
---

# Pitfalls: what models get wrong

Every pair below is compiled when this guide is built: the wrong form
produces the code shown, the correct one produces no error. The annotation
examples use this template:

```synesis
# template.synt
TEMPLATE pitfalls
SOURCE FIELDS
    OPTIONAL year ON BIBLIOGRAPHY
END SOURCE FIELDS
ITEM FIELDS
    REQUIRED quote
    OPTIONAL code, note, level, stance, confidence
    OPTIONAL BUNDLE chain, status
END ITEM FIELDS
ONTOLOGY FIELDS
    OPTIONAL definition
END ONTOLOGY FIELDS
FIELD year TYPE TEXT
    SCOPE SOURCE
END FIELD
FIELD quote TYPE QUOTATION
    SCOPE ITEM
END FIELD
FIELD code TYPE CODE
    SCOPE ITEM
END FIELD
FIELD note TYPE MEMO
    SCOPE ITEM
END FIELD
FIELD level TYPE ORDERED
    SCOPE ITEM
    VALUES
        [1] Low: weak evidence
        [2] High: strong evidence
    END VALUES
END FIELD
FIELD stance TYPE ENUMERATED
    SCOPE ITEM
    VALUES
        For: supports the claim
        Against: opposes the claim
    END VALUES
END FIELD
FIELD confidence TYPE SCALE
    SCOPE ITEM
    FORMAT [0..100]
END FIELD
FIELD chain TYPE CHAIN
    SCOPE ITEM
    ARITY >= 2
    RELATIONS
        CAUSES: one factor produces another
    END RELATIONS
END FIELD
FIELD status TYPE ENUMERATED
    SCOPE ITEM
    VALUES
        Asserted: the source states it
        Negated: the source denies it
    END VALUES
END FIELD
FIELD definition TYPE TEXT
    SCOPE ONTOLOGY
END FIELD
```

## Closing a block with a bare END

`END` always repeats the name of the block.

Wrong (`SYNESIS_E076`):

```synesis
ITEM @s1
    quote: the river rose
END
```

Correct:

```synesis
ITEM @s1
    quote: the river rose
END ITEM
```

## Nesting ITEM inside SOURCE

They are siblings, linked by the `@bibref`, not by position.

Wrong (`SYNESIS_E076`):

```synesis
SOURCE @s1
    ITEM @s1
        quote: the river rose
    END ITEM
END SOURCE
```

Correct:

```synesis
SOURCE @s1
END SOURCE

ITEM @s1
    quote: the river rose
END ITEM
```

## An ITEM whose SOURCE was never opened

Wrong (`SYNESIS_E002`):

```synesis
SOURCE @s1
END SOURCE

ITEM @s2
    quote: the river rose
END ITEM
```

Correct:

```synesis
SOURCE @s2
END SOURCE

ITEM @s2
    quote: the river rose
END ITEM
```

## Spaces in a concept name

A comma separates concepts; a space inside one is refused. The same code
appears when the comma was forgotten.

Wrong (`SYNESIS_E033`):

```synesis
ITEM @s1
    quote: the river rose
    code: early warning, neighbour help
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the river rose
    code: early_warning, neighbour_help
END ITEM
```

## Continuing a value without indentation

A line that continues a value is indented more than the field name.

Wrong (`SYNESIS_E076`):

```synesis
ITEM @s1
    quote: the river rose
    and nobody had told us
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the river rose
        and nobody had told us
END ITEM
```

## An empty field

Leave out a field that has no value; do not write its name alone.

Wrong (`SYNESIS_E076`):

```synesis
ITEM @s1
    quote: the river rose
    note:
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the river rose
END ITEM
```

## A field the template does not declare

Wrong (`SYNESIS_E022`):

```synesis
ITEM @s1
    quote: the river rose
    comment: the speaker sounds tired
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the river rose
    note: the speaker sounds tired
END ITEM
```

## Writing the label of an ORDERED value

`ORDERED` takes the index declared in `VALUES`.

Wrong (`SYNESIS_E088`):

```synesis
ITEM @s1
    quote: the river rose
    level: High
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the river rose
    level: 2
END ITEM
```

## Changing the case of an ENUMERATED value

Keywords and field names ignore case. Values of a closed list do not.

Wrong (`SYNESIS_E027`):

```synesis
ITEM @s1
    quote: the river rose
    stance: against
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the river rose
    stance: Against
END ITEM
```

## A decimal in a SCALE

Wrong (`SYNESIS_E026`):

```synesis
ITEM @s1
    quote: the river rose
    confidence: 0.8
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the river rose
    confidence: 80
END ITEM
```

## An invented relation

A chain uses only the relations of the field's `RELATIONS`.

Wrong (`SYNESIS_E010`):

```synesis
ITEM @s1
    quote: the rain made the river rise
    chain: rain -> LEADS_TO -> flood
    status: Asserted
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the rain made the river rise
    chain: rain -> CAUSES -> flood
    status: Asserted
END ITEM
```

## A chain without the relation

Wrong (`SYNESIS_E009`):

```synesis
ITEM @s1
    quote: the rain made the river rise
    chain: rain -> flood
    status: Asserted
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the rain made the river rise
    chain: rain -> CAUSES -> flood
    status: Asserted
END ITEM
```

## Half a BUNDLE

Fields of a bundle appear together, the same number of times.

Wrong (`SYNESIS_E017`):

```synesis
ITEM @s1
    quote: the rain made the river rise and the road close
    chain: rain -> CAUSES -> flood
    chain: rain -> CAUSES -> road_closure
    status: Asserted
END ITEM
```

Correct:

```synesis
ITEM @s1
    quote: the rain made the river rise and the road close
    chain: rain -> CAUSES -> flood
    status: Asserted
    chain: rain -> CAUSES -> road_closure
    status: Asserted
END ITEM
```

## Copying bibliographic data into SOURCE

A field declared `ON BIBLIOGRAPHY` is read from the `.bib`, never written.

Wrong (`SYNESIS_E300`):

```synesis
SOURCE @s1
    year: 2024
END SOURCE

ITEM @s1
    quote: the river rose
END ITEM
```

Correct:

```synesis
SOURCE @s1
END SOURCE

ITEM @s1
    quote: the river rose
END ITEM
```

## Metadata of the template on its own line

Wrong (`SYNESIS_E076`):

```synesis
TEMPLATE interviews
version: "1.0"

ITEM FIELDS
    REQUIRED quote
END ITEM FIELDS
FIELD quote TYPE QUOTATION
    SCOPE ITEM
END FIELD
```

Correct:

```synesis
TEMPLATE interviews version: "1.0"

ITEM FIELDS
    REQUIRED quote
END ITEM FIELDS
FIELD quote TYPE QUOTATION
    SCOPE ITEM
END FIELD
```

## A FIELD defined and not listed

Every field is defined in a `FIELD` and listed in the `... FIELDS` block of
its scope. Both are needed.

Wrong (`SYNESIS_E042`):

```synesis
TEMPLATE interviews
ITEM FIELDS
    REQUIRED quote
END ITEM FIELDS
FIELD quote TYPE QUOTATION
    SCOPE ITEM
END FIELD
FIELD note TYPE MEMO
    SCOPE ITEM
END FIELD
```

Correct:

```synesis
TEMPLATE interviews
ITEM FIELDS
    REQUIRED quote
    OPTIONAL note
END ITEM FIELDS
FIELD quote TYPE QUOTATION
    SCOPE ITEM
END FIELD
FIELD note TYPE MEMO
    SCOPE ITEM
END FIELD
```

## A guideline that starts with "End"

Inside `GUIDELINES`, a line whose first word starts with "End" is read as the
end of the block. Other keywords are kept as text.

Wrong (`SYNESIS_E076`):

```synesis
FIELD quote TYPE QUOTATION
    SCOPE ITEM
    GUIDELINES
        Copy one to three sentences.
        End at a full stop.
    END GUIDELINES
END FIELD
```

Correct:

```synesis
FIELD quote TYPE QUOTATION
    SCOPE ITEM
    GUIDELINES
        Copy one to three sentences.
        Stop at a full stop.
    END GUIDELINES
END FIELD
```

## Indenting the project DESCRIPTION

The other blocks indent their content. This one does not.

Wrong (syntax error):

```synesis
PROJECT flood
TEMPLATE "template.synt"
INCLUDE BIBLIOGRAPHY "references.bib"
INCLUDE ANNOTATIONS "data.syn"
INCLUDE ONTOLOGY "concepts.syno"
DESCRIPTION
    Interviews after a flood.
END DESCRIPTION
END PROJECT
```

Correct:

```synesis
PROJECT flood
TEMPLATE "template.synt"
INCLUDE BIBLIOGRAPHY "references.bib"
INCLUDE ANNOTATIONS "data.syn"
INCLUDE ONTOLOGY "concepts.syno"
DESCRIPTION
Interviews after a flood.
END DESCRIPTION
END PROJECT
```

## Mistakes the compiler does not report

- **A quotation that is not in the source.** Only `synesis-coder anchor`
  finds it (`GUIDE_REVIEW`).
- **A comment at the end of a value.** `note: tired # check` stores
  `tired # check`. A comment has a line of its own.
- **A date in another format.** `DATE` is stored as written (`TYPE_DATE`).
- **A code without a concept.** Only a warning (`SYNESIS_E090`): a
  misspelled code compiles. `synesis compile --check-codes` lists them.
- **A field in the wrong unit.** One `status` for an ITEM with two claims
  compiles when the template has no `BUNDLE`.

## See also

`REF_WRITING`, `AGENT_FIX_ERRORS`, `GRAMMAR`, `BLOCK_ITEM`, `BLOCK_TEMPLATE`
