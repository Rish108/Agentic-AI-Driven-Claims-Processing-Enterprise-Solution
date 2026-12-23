# Changing formats, accuracy assurance and incidents

A design for how I would run this, not a description of any employer's process.

## When formats keep changing

| Stage | What happens |
|---|---|
| Detect | Compare each page's layout and field-presence pattern with known ones; watch confidence, override and rule-failure trends by source |
| Contain | New or drifting layouts lose straight-through rights and go to review |
| Learn | Collect samples, label them, add to the golden set |
| Adapt | Prefer schema-driven extraction over coordinates; change prompt or template under version control |
| Re-earn | The layout returns to straight-through only after meeting the sample bar |

## How accuracy is assured

1. **Before release:** golden-set regression, by field class and document type.
2. **On every document:** grounding, registry, arithmetic and cross-document checks.
3. **After posting:** random audit of straight-through items, independent of confidence.
4. **Monthly:** calibration check: among values scored near 0.95, are about 95% right?
5. **Continuously:** drift in input mix, confidence and override rate.

Random audit is the control that finds confident errors. Confidence routing cannot, by construction.

**Sample sizes (95% confidence, no errors observed):**

| To show the error rate is below | Reviewed samples needed |
|---|---|
| 2% | 149 |
| 1% | 299 |
| 0.5% | 598 |
| 0.1% | 2,995 |

This assumes independent samples from the same conditions as live traffic. A new layout or model version restarts the count.

## Guardrails against serious mistakes

- No automated coverage, liability or payment decision.
- No approved threshold, no straight-through.
- Failed rules outrank high confidence.
- Value limits require a second person.
- Document text can never change instructions or routes.
- Kill switch by document type, drilled quarterly.
- Manual capacity kept sufficient to run the critical queue if the platform stops.

## Incident runbook

| Step | Action | Owner |
|---|---|---|
| Detect | Audit, rule alert, user report or client query | Anyone |
| Stop | Switch the affected document type to manual | Duty lead |
| Scope | List items processed by the same version since the last good audit | Product and data |
| Correct | Re-review and fix records; notify those affected as contract and law require | Operations, compliance |
| Cause | Blameless review: data, model, rule, screen or process | Product owner |
| Prevent | Add the case to the golden and adversarial sets; update thresholds | Data, risk |
| Report | Record in the incident log and model inventory | Risk |

## Assumptions
The ledger is complete enough to scope an incident by version. If it is not, the only safe scope is everything since go-live, which is why the ledger is built first.
