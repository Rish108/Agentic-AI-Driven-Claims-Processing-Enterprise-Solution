# Product requirements: claims document intelligence

Portfolio document. It shows how I specify a product of this kind; it is not any employer's specification.

## Vision
An adjuster opens a claim and finds the facts already extracted, checked and linked to their source, with only the doubtful ones waiting for judgement.

## Users

| User | Job to be done | Pain today |
|---|---|---|
| Claims adjuster | Decide coverage and payment | Reads and re-keys long files |
| Document reviewer | Confirm uncertain fields quickly | Switches between several screens |
| Operations lead | Meet turnaround and quality targets | No view of why work queues up |
| Risk and compliance | Evidence how each value was produced | Reconstructs history by hand |
| Claimant (indirect) | A fair, fast decision | Delay from missing or wrong data |

## Goals and non-goals

**Goals:** cut document handling time; make every value traceable; route by consequence of error; keep the claims system as the record.

**Non-goals:** automated coverage or payment decisions; fraud determination; replacing the claims system.

## Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| F1 | Accept portal, email, SFTP, fax and API intake; detect duplicates | Must |
| F2 | Split bundles and classify each document; unknown types go to people | Must |
| F3 | Extract to a fixed schema with page, location and confidence per value | Must |
| F4 | Validate codes, totals, dates and cross-document consistency | Must |
| F5 | Route each field by confidence and criticality | Must |
| F6 | Reviewer screen with source highlight, correction and reason code | Must |
| F7 | Idempotent write to the claims system, with legacy adapter | Must |
| F8 | Ledger of model, prompt and rule versions for every value | Must |
| F9 | Kill switch: route everything to manual by document type | Must |
| F10 | New-layout detection with an onboarding queue | Should |

## Non-functional requirements

| Area | Requirement (design target) |
|---|---|
| Turnaround | 95% of documents ready for review within 5 minutes of receipt |
| Availability | 99.5% in business hours; manual path always available |
| Security | Encryption in transit and at rest, least-privilege access, personal data masked where the task allows |
| Data use | No client data used to train shared models without written permission |
| Audit | Any value reconstructable for the full retention period |

## Success measures

| Measure | Definition | Design target |
|---|---|---|
| Straight-through share | Documents posted with no human touch | 50% at maturity |
| Review time | Median minutes per flagged document | 3 or less |
| Critical-field accuracy | Correct critical fields on random audit of posted items | 99.5% or better |
| Seeded-error catch rate | Planted errors corrected by reviewers | 95% or better |
| Adoption | Share of eligible documents handled in the new screen | 90% or more |

Targets are design intentions to be reset after the baseline, not results.

## Releases

| Release | Scope | Exit test |
|---|---|---|
| MVP | One document type, shadow mode, ledger | Accuracy report accepted |
| v1 | Reviewer screen, routing, write-back for one carrier or unit | Review time at plan |
| v2 | Per-field autonomy, more document types, second tenant | Evidence met per field |

## Open questions

1. Which fields are critical, and who decides?
2. What history can be labelled, and under what consent and contract terms?
3. Which write path does the claims system support?
4. Who carries liability for a wrong straight-through value?

## Assumptions
Documents arrive digitally or can be scanned at intake; the claims system offers an API or a stable batch or screen interface; operations can free experienced reviewers to label the golden set. If the last is untrue, the timeline slips before anything else does.
