# Backlog, prioritisation and user stories

Illustrative backlog written for this portfolio.

## Epics ranked by Weighted Shortest Job First

Score = (user value + time criticality + risk reduction) ÷ job size. Relative points on a 1, 2, 3, 5, 8, 13 scale.

| Rank | Epic | Value | Urgency | Risk reduction | Size | WSJF |
|---|---|---|---|---|---|---|
| 1 | E1 Audit ledger and kill switch | 3 | 5 | 13 | 5 | 4.2 |
| 2 | E2 Shadow run and accuracy report | 5 | 8 | 8 | 5 | 4.2 |
| 3 | E3 Confidence routing by field class | 8 | 5 | 8 | 5 | 4.2 |
| 4 | E4 Reviewer workbench | 13 | 8 | 8 | 8 | 3.6 |
| 5 | E5 Classification and unknown-type queue | 5 | 5 | 5 | 5 | 3.0 |
| 6 | E6 Claims-system write-back | 13 | 5 | 3 | 8 | 2.6 |
| 7 | E7 New-layout detection | 3 | 2 | 8 | 5 | 2.6 |
| 8 | E8 Second tenant onboarding | 8 | 2 | 2 | 8 | 1.5 |

Ties are broken by dependency: the ledger ships before anything that needs to be evidenced.

## User stories with acceptance criteria

### US1 Source-linked review (E4)
As a reviewer, I want each flagged value shown beside its place on the page, so that I can check it without searching.
- **Given** a flagged field, **when** I select it, **then** the page opens with that region highlighted.
- **Given** a value with no location, **when** the document loads, **then** the field is shown as missing, not pre-filled.

### US2 Correct with a reason (E4)
As a reviewer, I want to correct a value and pick a reason, so that errors can be fixed at the cause.
- **Given** I change a value, **when** I save, **then** a reason code is required.
- **Given** a saved correction, **then** the ledger keeps both values, my ID and the time.

### US3 Route by consequence (E3)
As an operations lead, I want stricter thresholds on critical fields, so that money-moving values get more checking.
- **Given** a critical field below its threshold, **then** it goes to review even if every other field passes.
- **Given** a field with no approved threshold, **then** it always goes to review.

### US4 Rules override confidence (E3)
As a risk owner, I want failed checks to force review, so that a confident wrong value cannot post.
- **Given** invoice lines that do not sum to the total, **then** the total is flagged regardless of confidence.

### US5 Stop safely (E1)
As a duty lead, I want to switch a document type to manual, so that a problem stops spreading.
- **Given** I activate the switch, **then** no further straight-through posting occurs for that type and in-flight items join the manual queue.
- **Given** the switch was used, **then** the affected items since the last good audit can be listed.

### US6 No duplicate posting (E6)
As a claims adjuster, I want each value posted once, so that I do not reconcile duplicates.
- **Given** a retry after a timeout, **then** the claims system holds one record.

### US7 Unknown means human (E5)
As an operations lead, I want unfamiliar documents held for people, so that the system does not guess.
- **Given** a classification below threshold or an unseen layout, **then** the document enters the onboarding queue.

### US8 Hostile text is inert (E4, E3)
As a security owner, I want instructions inside documents ignored and flagged, so that a file cannot steer the system.
- **Given** a document containing text that addresses the model, **then** no field or route changes because of it and the document is flagged.

## Definition of done
Acceptance criteria pass, golden-set results are no worse than the live version on any critical field, the ledger records the new behaviour, and the runbook is updated.
