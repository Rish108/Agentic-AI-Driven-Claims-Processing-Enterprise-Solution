# Playbook: ten rules for enterprise AI that touches money

How I would run any AI programme that reads documents, recommends actions or writes to a system of record. Each rule names what it builds on.

## 1. Measure the work before modelling the saving
Time a representative sample: handling time by document type, exception causes, re-keying, rework and error cost. In [this case](../case/README.md), handling time moves the return more than anything else.
**Output:** a baseline the business signs. **Builds on:** time-and-motion study.

## 2. Choose use cases by economics and consequence
Score each on volume, handling time, variability, data access and cost of a wrong answer. Start where value is high and a mistake is catchable.
**Output:** a ranked intake list. **Builds on:** [Weighted Shortest Job First](https://framework.scaledagile.com/wsjf/) (cost of delay divided by job size).

## 3. Use the simplest tool that meets the bar
Registry lookups, arithmetic and date logic belong in rules. Use a model only where layout or language varies. The model proposes and the rules engine disposes.
**Output:** a field-by-field method map. **Builds on:** good engineering, and it makes validation easier: US bank model-risk guidance [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) does not treat deterministic rule-based software as a model.

## 4. Make every value traceable
No value without a page, a location on the page and a confidence score. A value that cannot point to its source is treated as missing.
**Output:** grounded records and an audit ledger.

## 5. Earn autonomy one field at a time
Calibrate confidence before using it as a threshold, then require evidence. To show with 95% confidence that an error rate is below 1%, you need about 300 reviewed samples with no errors; below 0.1%, about 3,000.
**Output:** a threshold register per field and document type. **Builds on:** the [rule of three](https://pmc.ncbi.nlm.nih.gov/articles/PMC2550668) and research showing modern neural networks can be [badly calibrated](https://proceedings.mlr.press/v70/guo17a.html).

## 6. Treat every document as untrusted input
A claim file can carry text written to steer a model. Keep document text apart from instructions, give extraction agents no tools that move money, and check outputs against rules.
**Output:** adversarial test set in UAT. **Builds on:** [OWASP Top 10 for LLM applications](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), prompt injection.

## 7. Design the reviewer's screen as the product
People who see the machine usually right start agreeing with it. Show the source beside the value, make correction faster than acceptance is careless, and seed known errors to measure attention.
**Output:** the [workbench design](../design/HITL_WORKBENCH.md). **Builds on:** [Parasuraman and Manzey on automation complacency and bias](https://pubmed.ncbi.nlm.nih.gov/21077562/).

## 8. Modernise around the legacy system
Put an adapter between the new platform and the claims system, move one document type at a time, keep the old path as fallback.
**Output:** a migration plan with rollback. **Builds on:** the [Strangler Fig pattern](https://martinfowler.com/bliki/StranglerFigApplication.html).

## 9. Run adoption as a workstream
Name what each role stops doing, starts doing and is measured on. Involve reviewers in screen design before go-live.
**Output:** role-level change plan. **Builds on:** [Prosci ADKAR](https://www.prosci.com/methodology/adkar).

## 10. Govern from the first sprint
Bring risk, InfoSec and compliance into discovery, not sign-off week. Keep an inventory, an owner, an evaluation record and a kill switch for every model and prompt.
**Output:** a [risk and control matrix](../governance/RISK_AND_CONTROLS.md). **Builds on:** [NIST AI RMF](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) and, for insurers, the [NAIC model bulletin on AI](https://content.naic.org/article/naic-members-approve-model-bulletin-use-ai-insurers).

## Assumptions

- The work is high-volume and document-heavy, with a human accountable for each decision.
- Labelled history exists, or can be created during shadow running.
- The organisation can change the pricing or capacity plan that automation affects. If it cannot, the saving will not reach the P&L.
