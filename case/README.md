# Case summary: agentic document processing for insurance claims

> **Read this first.** The situation below is a scenario and every number is modelled. It is not a report of any employer's or client's results. What I did on a live platform is listed separately in the [main README](../README.md#what-i-did-and-what-is-modelled).

Downloads: [executive deck (PDF)](idp-platform-deck.pdf) · [backup document (PDF)](idp-platform-backup.pdf) · [Excel model](../model/idp_model.xlsx)

## The answer

**Build a document-processing platform that reads every page, checks what it read against rules, and sends only doubtful or high-consequence fields to a person.** Let each field move to straight-through processing only when reviewed samples show it is safe.

## The problem (scenario)

- Claims adjusters spend **40% of their time** reading medical records, repair invoices, police reports and appraisals, and keying what they find.
- **25% of documents** need manual intervention: illegible handwriting, unusual layouts or missing fields.
- Weak integration upstream means the same data is entered more than once.

## Options

| Option | What it fixes | What it does not | Verdict |
|---|---|---|---|
| Add offshore capacity | Backlog, unit cost | Re-keying, error rate, cost that grows with volume | Stop-gap |
| Template OCR plus screen automation | Fixed forms | Changing layouts, handwriting, free text | Use for fixed forms only |
| **Agentic extraction, rules and human review** | Variable layouts, cross-document checks, audit trail | Needs governance, a reviewer screen and ongoing evaluation | **Recommended** |
| Fully automated straight-through | Most labour | Unsafe without field-level evidence; weak accountability for payment decisions | Rejected as a starting point |

## Business case (modelled)

100,000 documents a month, 8 minutes each by hand, 100 full-time equivalents (FTE) of document work.

| Three-year view | Downside | Base | Upside |
|---|---|---|---|
| Straight-through share | 35% | 50% | 65% |
| Reviewer minutes per document | 4.1 | 2.4 | 1.5 |
| FTE capacity released | 49 | 70 | 81 |
| **Offshore team:** net saving a year at full ramp | $496k | $1.08M | $1.38M |
| Offshore: 3-year NPV | **-$581k** | **$877k** | $1.57M |
| Offshore: payback | over 36 months | 20 months | 15 months |
| **US onshore team:** 3-year NPV | $5.54M | $10.12M | $12.48M |
| US onshore: payback | 10 months | 4 months | 3 months |

**Break-even volume in the base case:** about 67,000 documents a month for an offshore team, and about 23,000 for a US onshore team.

"Capacity released" is not the same as cost saved. The saving is real only if the capacity is redeployed, attrition is not backfilled, or volume growth is absorbed.

![Reviewer minutes per document](../assets/charts/minutes_per_document.png)

![Cumulative cash, offshore](../assets/charts/cumulative_cash_offshore.png)

## Stage gates

| Gate | Evidence required to pass | If it fails |
|---|---|---|
| 0. Baseline | Time-and-motion on a representative sample; volume and exception mix confirmed | Re-run the case; stop if offshore volume is below break-even |
| 1. Shadow | Field-level accuracy against human keying, by document type | Fix extraction or narrow scope |
| 2. Assisted | Reviewer time at or below plan; users adopt the screen | Redesign the screen before adding automation |
| 3. Supervised autonomy | Per field: enough error-free reviewed samples for its risk class | That field stays in review |

## Assumptions

| Assumption | Base value | If it is wrong |
|---|---|---|
| Manual handling time | 7 min ordinary, 11 min exception | 20% lower takes offshore NPV from $877k to $52k |
| Loaded offshore cost per FTE | $22,000 (my estimate) | 25% lower takes NPV to $152k |
| Volume | 100,000 documents a month | 25% lower takes NPV to $217k |
| Blended AI cost per page | $0.015 (my estimate) | At $0.065 a page NPV falls to about $13k |
| Loaded onshore cost per FTE | $101,400 | From a BLS median of $78,000 with a 1.3 loading (the loading is my estimate) |
| Build cost | $900,000 (my estimate) | 30% higher takes NPV to $607k |

The AI cost point matters for design. AWS lists [Textract](https://aws.amazon.com/textract/pricing/) at $0.0015 a page for text detection, $0.015 for tables and $0.05 for forms (US West, first million pages a month). Running the richest features on every page nearly wipes out the offshore case, so route by document type.

## What would change my recommendation

- **Volume well under break-even:** buy a packaged tool, do not build.
- **Mostly fixed-layout forms:** use templates and rules; agentic extraction is not worth its governance cost.
- **Measured exception handling much faster than assumed:** the offshore case weakens sharply, and quality and turnaround must justify it instead.

## Sources

- US Bureau of Labor Statistics, [claims adjusters, appraisers, examiners and investigators](https://www.bls.gov/ooh/business-and-financial/claims-adjusters-appraisers-examiners-and-investigators.htm) (median pay, May 2025)
- AWS, [Amazon Textract pricing](https://aws.amazon.com/textract/pricing/)
- All other figures: modelled assumptions in [`model/idp_model.py`](../model/idp_model.py)
