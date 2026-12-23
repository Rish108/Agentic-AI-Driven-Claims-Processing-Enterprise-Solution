# Agentic AI-Driven Claims Processing: Enterprise Solution

**AI reads the documents; people own the decisions. Let each field earn straight-through processing with evidence.**

**Rishabh Tanwar** · Strategy Manager · 9 years across industrial B2B, digital platforms and AI-enabled services

[One-page site](https://rish108.github.io/Agentic-AI-Driven-Claims-Processing-Enterprise-Solution/) · [Review-screen demo](https://rish108.github.io/Agentic-AI-Driven-Claims-Processing-Enterprise-Solution/demo/) · [LinkedIn](https://www.linkedin.com/in/rishabhtanwar)

## What I did, and what is modelled

| | What it covers |
|---|---|
| **Delivered** | An agentic document-processing platform, live for two US insurance carriers, at a business process management firm. Agent-based extraction, confidence routing to human review, staged rollout from shadow running to auto-posting, formal risk and information-security sign-off. |
| **My part** | Discovery and business case; staged rollout and adoption; backlog ownership, user stories and acceptance criteria; UAT and go-live sign-off. |
| **Modelled and designed** | Everything else in this repository: the business case, architecture, documents and demo show how I would build and scale such a platform. **The figures are not results.** |

## The case in 60 seconds (modelled)

**Problem.** Claims adjusters spend 40% of their time on unstructured documents, and a quarter of documents need manual intervention.

**Recommendation.** Agents extract, rules check, and doubtful or high-consequence fields go to a person. Fund it gate by gate.

| Base case, 100,000 documents a month | Offshore team | US onshore team |
|---|---|---|
| Reviewer minutes per document | 8.0 → 2.4 | 8.0 → 2.4 |
| Net saving a year at full ramp | $1.08M | $6.15M |
| Three-year NPV | $877k | $10.12M |
| Payback | 20 months | 4 months |
| Break-even volume, documents a month | about 67,000 | about 23,000 |

[Case summary](case/README.md) · [Executive deck](case/idp-platform-deck.pdf) · [Backup document](case/idp-platform-backup.pdf) · [Excel model](model/idp_model.xlsx)

## Three things this case shows

### 1. Half of the remaining effort sits at the review screen
<img src="assets/charts/minutes_per_document.png" width="720" alt="Reviewer minutes per document by scenario">

### 2. Measure the baseline before buying the model
<img src="assets/charts/sensitivity_tornado.png" width="720" alt="Sensitivity of three-year NPV">

### 3. Change the price before you scale
<img src="assets/charts/pricing_models.png" width="720" alt="Provider margin under three pricing models">

## Where the plan is weakest

- **Offshore economics are thin.** The downside case has a three-year NPV of −$581k.
- **Inputs are estimates** until a baseline study replaces them.
- **Capacity is not cash** without a redeployment, attrition or growth plan.
- **Confident errors** escape confidence routing; random audit finds them only after posting.

## How I work

| Rule | Builds on |
|---|---|
| Rank work by cost of delay over job size | Weighted Shortest Job First |
| Earn autonomy per field, with sampled evidence | Rule of three; calibration research |
| Treat every document as untrusted input | OWASP Top 10 for LLM applications |
| Design against rubber-stamping | Automation-bias research |
| Modernise around the legacy system | Strangler Fig pattern |
| Run adoption as a workstream | Prosci ADKAR |
| Govern from the first sprint | NIST AI RMF; NAIC AI model bulletin |

Sources and detail: [playbook](playbook/PLAYBOOK.md).

**Built with AI assistance.** An AI assistant helped draft the documents, model code and demo from my brief.

## What's in this repository

| Path | Contents |
|---|---|
| [`case/`](case/README.md) | Case summary, executive deck, backup document |
| [`product/`](product/PRD.md) | [Requirements](product/PRD.md), [backlog and user stories](product/BACKLOG.md), [UAT and go-live](product/UAT_GO_LIVE.md) |
| [`design/`](design/ARCHITECTURE.md) | [Architecture](design/ARCHITECTURE.md), [human-in-the-loop workbench](design/HITL_WORKBENCH.md) |
| [`governance/`](governance/GUARDRAILS.md) | [Guardrails and incidents](governance/GUARDRAILS.md), [risk, controls and regulation](governance/RISK_AND_CONTROLS.md) |
| [`playbook/`](playbook/PLAYBOOK.md) | [Ten rules](playbook/PLAYBOOK.md), [operating model](playbook/OPERATING_MODEL.md) |
| `model/` | Python model, formula-based Excel, chart and workbook builders |
| `demo/` | Static review-workbench demo on synthetic documents |

```bash
pip install -r requirements.txt
python model/idp_model.py      # prints every modelled figure
python model/make_charts.py    # redraws the charts
python model/build_excel.py    # rebuilds the workbook
```

## Disclaimer and licence

Portfolio work. It contains no client data or employer documents, names no employer or client, and is not affiliated with or endorsed by any of them. Nothing here is legal or financial advice. Code is under the [MIT licence](LICENSE); documents, charts and PDFs under [CC BY 4.0](LICENSE-DOCS.md).
