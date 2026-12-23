# Reference architecture

A design for how I would build this class of platform. It is not the schematic of any employer's system.

![Reference architecture](../assets/architecture.png)

## Layers

| Layer | Does | Fails safe by |
|---|---|---|
| L0 Ingestion | Intake, exact and near-duplicate detection, tokenising personal data where the task allows | Holding unreadable files for people |
| L1 Pre-processing | Deskew, denoise, split bundles, classify | Sending unknown types to people |
| L2 Text and handwriting | Layout-aware OCR with coordinates and confidence | Marking illegible regions |
| L3 Orchestrator | Chooses method and model size by document type | Defaulting to review |
| L4 Extraction agents | Schema-constrained values with page, location, score | Returning "not found", never a guess |
| L5 Validation | Code registries, arithmetic, dates, cross-document checks | Forcing review on any failure |
| L6 Router | Threshold per field class and document type | Reviewing anything without an approved threshold |
| L7 Workbench | Human confirmation and correction | Requiring a reason for change |
| L8 Integration | Canonical record, idempotent writes, legacy adapter | Queuing and retrying, not duplicating |
| L9 Governance | Versions, golden-set gate, drift, kill switch | Routing all to manual |

## Key design decisions

| Decision | Choice | Why | Trade-off |
|---|---|---|---|
| Build or buy | Buy OCR and models; build routing, rules, workbench and evaluation | Differentiation and risk sit in the control layer | Vendor dependence, managed by a model gateway |
| Extraction | Tiered: templates, then small model, then large | [Per-page cost](../case/README.md#assumptions) can erase the offshore case | More paths to test |
| Trust | Grounded values only | Reviewable and auditable | Some correct inferences are rejected |
| Authority | Rules can veto the model, never the reverse | Predictable controls | More items in review |
| Writes | Idempotent, through an adapter | Legacy systems and retries | Extra component to run |
| Learning | No automatic training from corrections | Reviewer mistakes would be learned | Slower improvement |

## Security and data

- Separate storage, keys and evaluation sets per client or business unit.
- Least-privilege service identities; extraction agents cannot initiate payments.
- Document text is data, never instruction.
- Contractual controls on model providers: retention, training use, location of processing.
- Which privacy law applies depends on line of business and jurisdiction. For example, HHS states that [workers' compensation and automobile liability policies are not HIPAA health plans](https://www.hhs.gov/hipaa/for-professionals/faq/which-insurances-are-covered-under-hipaa/index.html), so state law and contract terms carry more weight there.

## Assumptions
Cloud services are permitted for this data; a layout-aware OCR service handles most pages; the claims platform can accept structured writes. Where data cannot leave a region or the client's estate, L2 to L4 must run inside it, which raises platform cost and narrows model choice.
