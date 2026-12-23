# UAT and go-live checklist

A template I would start from, written for this portfolio.

## Test sets

| Set | Contents | Purpose |
|---|---|---|
| Golden | Double-keyed, adjudicated sample by document type and carrier or unit | Accuracy and regression |
| Hard cases | Handwriting, poor scans, mixed bundles, missing pages | Behaviour at the edges |
| Adversarial | Embedded instructions, altered totals, wrong claimant pages | Safety |
| Workflow | End-to-end claims including retries and outages | Integration and fallback |

## Entry criteria
- [ ] Golden set signed by operations
- [ ] Field criticality and thresholds approved
- [ ] Test data access approved by InfoSec
- [ ] Manual fallback documented and staffed

## Exit criteria
- [ ] Critical-field accuracy meets the agreed bar for every in-scope document type, not only on average
- [ ] No adversarial case changes a posted value or a route
- [ ] Every posted value traces to a page location and version
- [ ] Retry and outage tests create no duplicates and lose nothing
- [ ] Reviewers complete the queue at or below planned time
- [ ] Open defects triaged; none that can post a wrong critical value

## Go-live sign-off

| Sign-off | Confirms |
|---|---|
| Operations | Staffing, training, fallback |
| Product | Scope, thresholds, known limitations |
| Risk and compliance | Controls in place and evidenced |
| InfoSec | Access, data handling, vendor terms |
| Client or business owner | Acceptance of residual risk |

## Rollout and rollback

1. **Shadow:** system runs, people decide; compare.
2. **Assisted:** people review everything with values pre-filled.
3. **Supervised autonomy:** approved fields post; random audit continues.

**Rollback triggers:** any confirmed wrong critical value posted straight-through; audit accuracy below the bar; calibration gap above the agreed limit. Rollback is per document type and needs no committee.
