# Risk and control matrix, three lines and regulatory map

A design for review by qualified risk, legal and compliance people. It is not legal advice.

## Risk and control matrix

| Risk | Preventive control | Detective control | Owner |
|---|---|---|---|
| Wrong value posted | Grounding, rules, thresholds | Random audit | Operations |
| Invented value | "Not found" allowed; location required | Grounding check | Data science |
| Drift or new layout | Novelty detection | Trend monitoring | Data science |
| Reviewer complacency | Screen design, workload limits | Seeded errors, blind re-keying | Operations |
| Prompt injection from a document | Instruction and data separation; no payment tools | Adversarial tests, flags | InfoSec |
| Personal data exposure | Least privilege, masking, tenant separation | Access logs | InfoSec |
| Uncontrolled change | Versioning and golden-set gate | Change audit | Product |
| Vendor outage or model change | Model gateway, pinned versions, manual path | Health checks | Technology |
| Unfair treatment of claimant groups | No automated decisions; neutral extraction scope | Error rates by language, handwriting and provider type | Risk |

## Three lines

Based on the [IIA Three Lines Model](https://www.theiia.org/en/content/position-papers/2020/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense).

| Line | Who | Does |
|---|---|---|
| First | Operations, product, data science | Own the risk; run controls daily |
| Second | Risk, compliance, model validation, InfoSec | Set standards; challenge; approve thresholds for critical fields |
| Third | Internal audit | Test that the controls work, using the ledger |

The developer of a model does not validate it.

## Regulatory and standards map

| Source | Relevance |
|---|---|
| [NAIC model bulletin on insurers' use of AI](https://content.naic.org/article/naic-members-approve-model-bulletin-use-ai-insurers) (December 2023) | Sets expectations for a written AI programme, governance and third-party oversight where states adopt it |
| [NAIC Insurance Data Security Model Law #668](https://content.naic.org/sites/default/files/model-law-668.pdf) | Where enacted, insurers must oversee the security of third-party service providers, which includes an outsourcing partner |
| [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) | Voluntary structure: govern, map, measure, manage |
| [OWASP Top 10 for LLM applications](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) | Security test themes, including prompt injection |
| [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) (banks) | Model-risk guidance; generative and agentic AI are outside its scope |
| [HHS on HIPAA and insurers](https://www.hhs.gov/hipaa/for-professionals/faq/which-insurances-are-covered-under-hipaa/index.html) | Workers' compensation and automobile liability policies are not HIPAA health plans; check each line of business |

Check state-by-state adoption and any later amendments before relying on this table.

## Assumptions
The client remains the accountable regulated entity and the provider operates under its contract. If the provider is itself licensed or regulated for the activity, its own obligations apply directly and this map is incomplete.
