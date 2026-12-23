# Operating model: from one use case to an enterprise capability

This is how I would scale. It is a design, not a description of an existing organisation.

## Build once, configure many times

| Shared platform (built once) | Use-case layer (configured each time) |
|---|---|
| Ingestion, de-duplication, classification | Document taxonomy and samples |
| OCR and model gateway, cost metering | Extraction schema and field criticality |
| Confidence router and rules engine | Business rules and thresholds |
| Reviewer workbench | Screen layout, reason codes |
| Evaluation harness, golden-set gate | Golden set and acceptance bar |
| Audit ledger, access control, kill switch | Named owner, risk rating, runbook |

The test of a platform: the second use case should need configuration and evaluation, not a new build. If it needs a new build, stop and fix the platform.

## Who owns what

| Decision | Accountable | Consulted |
|---|---|---|
| Which use cases, in what order | Business head and product owner | Finance, operations, technology |
| Field criticality and thresholds | Operations lead | Product, data science, risk |
| Model or prompt change going live | Product owner | Data science, risk, operations |
| Data use and access | Data owner and InfoSec | Legal, compliance |
| Stop or roll back | Operations lead on duty, without further approval | Everyone informed afterwards |
| Benefit realisation | Business head | Finance, HR |

**Team shape for the first two use cases:** product owner, operations subject experts, data scientists and engineers, platform engineer, reviewer-experience designer, change lead, with named risk and InfoSec partners. A central team owns the platform and standards; business units own use cases and benefits.

## Intake funnel

1. **Screen:** volume, handling time, variability, data access, consequence of error.
2. **Size:** two weeks of sampling; a case summary with break-even volume.
3. **Rank:** cost of delay divided by job size.
4. **Fund in stages:** release money gate by gate, not as one programme budget.

## Run metrics

| Layer | Metric | Watch for |
|---|---|---|
| Outcome | Cost and cycle time per claim | Savings that exist only on slides |
| Flow | Straight-through share, review minutes, queue age | Straight-through rising while audit errors rise |
| Quality | Field accuracy on random audit, by class | Averages hiding one bad document type |
| Trust | Override rate, seeded-error catch rate | Reviewers approving everything |
| Model health | Drift, calibration gap, new-layout rate | Silent degradation |
| Economics | AI cost per page, platform cost per document | Expensive extraction used where cheap would do |

**Cadence:** daily queue and incident check, weekly quality and backlog review, monthly value review with finance, quarterly kill-switch drill and model inventory review.

## The commercial model has to change too

For a services provider billing per head, automation removes revenue. In the [modelled case](../case/README.md), keeping per-head pricing turns a $1.0M yearly margin into a small loss. Pricing per document, with the client paying 18% less, raises margin to $1.5M before recovering build cost. Agree the pricing model before scaling.

![Margin under three pricing models](../assets/charts/pricing_models.png)

## Carrying the pattern across BFSI

| Use case | Same platform | What changes |
|---|---|---|
| KYC and customer onboarding | Classification, extraction, review | Identity verification, screening lists, AML escalation |
| Loan and mortgage origination | Income and collateral documents, cross-checks | Fair-lending testing, explainable declines |
| Trade finance documents | Multi-document consistency | Discrepancy rules, sanctions screening |
| Commercial underwriting submissions | Broker packs, loss runs | Appetite rules, underwriter judgement stays central |

For banks: [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm), which replaced SR 11-7 in April 2026, puts generative and agentic AI outside its scope. That is not a free pass. I would apply the same disciplines of inventory, independent validation and monitoring under the bank's broader risk framework.

## Assumptions

- Use cases share enough document and workflow structure to reuse the platform.
- A central team can set standards without becoming the bottleneck.
- If business units will not own benefits, the platform becomes a cost centre; do not scale it.
