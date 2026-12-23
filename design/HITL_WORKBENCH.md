# Human-in-the-loop workbench and feedback loop

A design proposal, not a description of any employer's system.

**Try it:** [interactive demo on synthetic documents](https://rish108.github.io/Agentic-AI-Driven-Claims-Processing-Enterprise-Solution/demo/).

The aim is not to have a human in the loop. It is to have a human who can, and does, catch the error.

## Queue

- Order by claim urgency and service-level clock, then consequence of the flagged field.
- Show why each item is here: low confidence, failed rule, new layout, audit sample or hostile text.
- Match critical medical or high-value items to reviewers qualified for them.

## Screen

| Element | Design choice | Why |
|---|---|---|
| Source and value side by side | Selecting a field highlights its region | No searching |
| Flagged fields first | Passed fields collapsed, still inspectable | Attention goes where risk is |
| Rule failures in plain words | "Lines total 4,180; stated total 4,810" | Tells the reviewer what to check |
| Keyboard first | Accept, edit, next without a mouse | Speed |
| Reason code on change | Short fixed list | Makes errors countable |
| No bulk accept for critical fields | One decision each | Slows rubber-stamping |

## Controls on the reviewers

- **Seeded errors:** a small, declared share of items carries a planted error to measure attention. Catch rate is used for coaching, not punishment.
- **Blind re-keying:** a sample is keyed without seeing the machine value, to measure how much the pre-fill biases people.
- **Four eyes:** above a value limit, a second person confirms.
- **Workload:** cap continuous review time and rotate document types.

## Reason codes

| Code | Meaning | Usual fix |
|---|---|---|
| OCR | Characters read wrongly | Image quality, OCR settings |
| LOC | Right text, wrong place or field | Schema or prompt |
| NEW | Layout not seen before | Onboard template and golden samples |
| RULE | Rule wrong or too strict | Change rule under version control |
| SRC | Source document itself is wrong | Upstream follow-up |
| AMB | Genuinely ambiguous | Clarify labelling guide |

## Feedback loop

1. **Capture:** correction, reason, versions and source location go to the ledger.
2. **Triage weekly:** group by reason, field and document type.
3. **Adjudicate:** a second person confirms corrections before they become ground truth.
4. **Fix at the cause:** rule, schema, prompt, template or, last, model training.
5. **Gate:** the change must be no worse on any critical field in the golden set.
6. **Release in shadow,** then promote.
7. **Recalibrate:** reset confidence thresholds for the changed version; earned autonomy does not carry over untested.

## What the loop should never do

- Train automatically on unreviewed corrections.
- Lower a threshold to clear a backlog.
- Drop the random audit once accuracy looks good.

## Assumptions
Reviewers have time to give reason codes (a few seconds per change), and someone owns the weekly triage. Without an owner the corrections pile up and nothing improves.
