---
id: AGENT_GUIDELINES
title: "Recipe: write GUIDELINES"
category: agent
summary: "Turn a coding criterion into instructions a second coder, or a model, applies the same way."
aliases: [write guidelines, codebook, coding protocol, prompt]
see_also: [MOD_GUIDELINES, MOD_DESCRIPTION, AGENT_FIELD_TYPES, CLI_CODER_ITEM, GUIDE_REVIEW]
source: authored
order: 40
---

# Recipe: write GUIDELINES

## What belongs where

`DESCRIPTION` defines the field in one line. `GUIDELINES` instruct whoever
fills it. `synesis-coder` sends both to the model, with the types, values and
relations. Do not repeat there what the compiler already enforces.

## Steps

1. **Ask for the criterion, not for a text.** "Show me an excerpt you would
   code this way, and one that looks similar and you would not."
2. **State the unit**: what one value covers.
3. **Write one instruction per line**, starting with a verb.
4. **Add a Correct/Wrong pair for each decision** that could go either way,
   with the reason in parentheses. Pairs keep rules that prose loses.
5. **Say what to do when the source is silent**: leave the field out, or use
   a declared value such as `Not_stated`.
6. **Read the prompt the model will receive**, with no model call:

```text
synesis-coder item --project project.synp --bibref s1 \
    --text "an excerpt" --prompt-only
```

7. **Test on excerpts coded by hand**, compare, and change the guideline
   that failed, not the example.

## Example

```synesis
FIELD code TYPE CODE
    SCOPE ITEM
    DESCRIPTION The coping mechanism the excerpt is evidence of.
    GUIDELINES
        Assign one code per mechanism the speaker describes.
        Name the mechanism, not the subject of the conversation.
        Correct: informal_alert (a neighbour warned by phone)
        Wrong: flood (the subject of every interview)
        Reuse an existing concept when the meaning is the same.
        When no mechanism is described, do not create the ITEM.
    END GUIDELINES
END FIELD
```

## Limits

- **Examples from another topic** than the sources to be coded: models copy
  the examples into the data.
- **No line starting with "End"**: it closes the block (`SYNESIS_E076`).
- **No `#` lines inside**: there they are text and reach the model.
- **Guidelines are the researcher's method.** Propose wording; do not decide
  the criterion.

## See also

`MOD_GUIDELINES`, `MOD_DESCRIPTION`, `AGENT_FIELD_TYPES`, `GUIDE_REVIEW`
