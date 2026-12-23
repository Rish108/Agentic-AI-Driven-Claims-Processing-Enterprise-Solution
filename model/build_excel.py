"""Writes model/idp_model.xlsx with live formulas.  Run: python model/build_excel.py"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as col

import idp_model as m

wb = Workbook()
NAVY, BLUE_INPUT = "0E1B3D", "1F4FD1"
HEAD = PatternFill("solid", fgColor=NAVY)
INPUT_FILL = PatternFill("solid", fgColor="EEF3FB")


def header(ws, row, values):
    for i, v in enumerate(values, 1):
        c = ws.cell(row, i, v)
        c.font, c.fill = Font(bold=True, color="FFFFFF"), HEAD
        c.alignment = Alignment(wrap_text=True, vertical="center")


def widths(ws, *w):
    for i, x in enumerate(w, 1):
        ws.column_dimensions[col(i)].width = x


def put_input(ws, r, c, v, fmt="General"):
    x = ws.cell(r, c, v)
    x.font, x.fill, x.number_format = Font(color=BLUE_INPUT), INPUT_FILL, fmt


# ---------------------------------------------------------------- Read me
ws = wb.active
ws.title = "Read me"
for i, t in enumerate([
    "Agentic document processing: business-case model",
    "Every figure is a modelled assumption or derived from one. None are results achieved anywhere.",
    "Blue cells on the Inputs sheet are inputs. Everything else is a formula.",
    "Model: one column per case (six scenario and delivery cases, then fourteen sensitivity cases).",
    "Commercial: provider margin under three pricing models. Checks: should all read OK.",
    "Same logic in Python: model/idp_model.py",
], 1):
    ws.cell(i, 1, t).font = Font(bold=i == 1, size=14 if i == 1 else 11)
widths(ws, 110)

# ---------------------------------------------------------------- Inputs
inp = wb.create_sheet("Inputs")
ref = {}
header(inp, 1, ["Driver", "Value", "Basis"])
common_rows = [
    ("docs_per_month", "Documents per month", "#,##0", "Assumption"),
    ("base_min_normal", "Manual minutes, ordinary document", "0.0", "Assumption: measure in discovery"),
    ("base_exception_share", "Share needing manual intervention today", "0%", "Scenario baseline"),
    ("base_min_exception", "Manual minutes, exception document", "0.0", "Assumption"),
    ("doc_time_share", "Share of team time spent on documents", "0%", "Scenario baseline"),
    ("hours_per_fte", "Productive hours per FTE per year", "#,##0", "Assumption"),
    ("audit_rate", "Random audit of straight-through documents", "0%", "Design choice"),
    ("audit_min", "Minutes per audit", "0.0", "Assumption"),
    ("manual_min", "Minutes per manually handled document (future)", "0.0", "Assumption"),
    ("pages_per_doc", "Pages per document", "0", "Assumption"),
    ("discount_rate", "Discount rate", "0%", "Assumption"),
]
r = 2
for key, label, fmt, basis in common_rows:
    inp.cell(r, 1, label)
    put_input(inp, r, 2, m.COMMON[key], fmt)
    inp.cell(r, 3, basis)
    ref[key] = f"Inputs!$B${r}"
    r += 1
for i, v in enumerate(m.COMMON["ramp"], 1):
    inp.cell(r, 1, f"Share of saving realised, year {i}")
    put_input(inp, r, 2, v, "0%")
    inp.cell(r, 3, "Assumption")
    ref[f"ramp{i}"] = f"Inputs!$B${r}"
    r += 1

r += 1
header(inp, r, ["Scenario driver", *m.SCENARIOS, "Basis"])
r += 1
scen_rows = [
    ("stp", "Straight-through share", "0%", "Assumption"),
    ("manual", "Share still handled manually", "0%", "Assumption"),
    ("review_min", "Minutes to review flagged fields", "0.0", "Assumption"),
    ("build", "One-off build cost, USD", "#,##0", "Estimate"),
    ("ai_page", "Blended AI cost per page, USD", "0.000", "Estimate; see case/README.md for list prices"),
    ("platform", "Platform and licences per year, USD", "#,##0", "Estimate"),
]
for key, label, fmt, basis in scen_rows:
    inp.cell(r, 1, label)
    for j, s in enumerate(m.SCENARIOS, 2):
        put_input(inp, r, j, m.SCENARIOS[s][key], fmt)
        ref[(key, s)] = f"Inputs!${col(j)}${r}"
    inp.cell(r, 5, basis)
    r += 1

r += 1
header(inp, r, ["Delivery driver", *m.DELIVERY, "Basis"])
r += 1
for key, label, basis in [
    ("fte_cost", "Loaded cost per FTE per year, USD", "Offshore: estimate. Onshore: BLS median USD 78,000 x 1.3"),
    ("run_team", "Run team per year, USD", "Estimate"),
]:
    inp.cell(r, 1, label)
    for j, d in enumerate(m.DELIVERY, 2):
        put_input(inp, r, j, m.DELIVERY[d][key], "#,##0")
        ref[(key, d)] = f"Inputs!${col(j)}${r}"
    inp.cell(r, 4, basis)
    r += 1

r += 1
header(inp, r, ["Commercial driver", "Value", "Basis"])
r += 1
for key, label, fmt in [("price_per_fte", "Price billed per FTE per year, USD", "#,##0"),
                        ("unit_price_cut", "Price reduction to client under per-document pricing", "0%")]:
    inp.cell(r, 1, label)
    put_input(inp, r, 2, m.COMMERCIAL[key], fmt)
    inp.cell(r, 3, "Estimate")
    ref[key] = f"Inputs!$B${r}"
    r += 1
widths(inp, 52, 16, 16, 16, 48)

# ---------------------------------------------------------------- Model
mo = wb.create_sheet("Model")
KEYS = [k for k, *_ in common_rows] + ["ramp1", "ramp2", "ramp3"] + \
       [k for k, *_ in scen_rows] + ["fte_cost", "run_team"]

# (title, scenario, delivery, {key: formula override})
cases = [(f"{d} {s}", s, d, {}) for d in m.DELIVERY for s in m.SCENARIOS]
B = ("Base", "Offshore")
times = lambda key, f: f"={ref[key]}*{f}"
sens = [
    ("Straight-through share", {"stp": "=0.4"}, {"stp": "=0.6"}),
    ("Review time", {"review_min": "=4"}, {"review_min": "=2"}),
    ("Baseline handling time",
     {"base_min_normal": times("base_min_normal", 0.8), "base_min_exception": times("base_min_exception", 0.8)},
     {"base_min_normal": times("base_min_normal", 1.2), "base_min_exception": times("base_min_exception", 1.2)}),
    ("Volume", {"docs_per_month": times("docs_per_month", 0.75)}, {"docs_per_month": times("docs_per_month", 1.25)}),
    ("Cost per FTE", {"fte_cost": f"={ref[('fte_cost','Offshore')]}*0.75"},
     {"fte_cost": f"={ref[('fte_cost','Offshore')]}*1.25"}),
    ("Build cost", {"build": f"={ref[('build','Base')]}*1.3"}, {"build": f"={ref[('build','Base')]}*0.7"}),
    ("AI cost per page", {"ai_page": "=0.065"}, {"ai_page": "=0.005"}),
]
for name, lo, hi in sens:
    cases.append((f"{name}: low case", *B, lo))
    cases.append((f"{name}: high case", *B, hi))

header(mo, 1, ["Line"] + [c[0] for c in cases])
mo.row_dimensions[1].height = 45
row_of = {}
r = 2
for key in KEYS:
    row_of[key] = r
    mo.cell(r, 1, key)
    for j, (_, s, d, over) in enumerate(cases, 2):
        if key in over:
            f = over[key]
        elif (key, s) in ref:
            f = f"={ref[(key, s)]}"
        elif (key, d) in ref:
            f = f"={ref[(key, d)]}"
        else:
            f = f"={ref[key]}"
        mo.cell(r, j, f)
    r += 1

CALCS = [
    ("base_min", "Manual minutes per document today", "0.00",
     "(1-{base_exception_share})*{base_min_normal}+{base_exception_share}*{base_min_exception}"),
    ("review", "Review minutes", "0.00", "(1-{stp}-{manual})*{review_min}"),
    ("manual_c", "Manual-handling minutes", "0.00", "{manual}*{manual_min}"),
    ("audit", "Audit minutes", "0.000", "{stp}*{audit_rate}*{audit_min}"),
    ("new_min", "Future minutes per document", "0.00", "{review}+{manual_c}+{audit}"),
    ("base_fte", "Document FTE today", "0.0", "{docs_per_month}*12*{base_min}/60/{hours_per_fte}"),
    ("new_fte", "Document FTE after", "0.0", "{docs_per_month}*12*{new_min}/60/{hours_per_fte}"),
    ("released", "FTE capacity released", "0.0", "{base_fte}-{new_fte}"),
    ("team", "Team size implied", "0", "{base_fte}/{doc_time_share}"),
    ("new_share", "Document work as share of team capacity", "0%", "{new_fte}/{team}"),
    ("gross", "Gross yearly saving, USD", "#,##0", "{released}*{fte_cost}"),
    ("ai", "AI cost per year, USD", "#,##0", "{docs_per_month}*12*{pages_per_doc}*{ai_page}"),
    ("run", "Run cost per year, USD", "#,##0", "{ai}+{platform}+{run_team}"),
    ("net", "Net yearly saving at full ramp, USD", "#,##0", "{gross}-{run}"),
    ("n1", "Net cash year 1, USD", "#,##0", "{gross}*{ramp1}-{run}"),
    ("n2", "Net cash year 2, USD", "#,##0", "{gross}*{ramp2}-{run}"),
    ("n3", "Net cash year 3, USD", "#,##0", "{gross}*{ramp3}-{run}"),
    ("npv", "Three-year NPV, USD", "#,##0",
     "-{build}+{n1}/(1+{discount_rate})+{n2}/(1+{discount_rate})^2+{n3}/(1+{discount_rate})^3"),
    ("payback", "Payback, months", "0",
     'IF(AND({n1}>0,{n1}>={build}),{build}/{n1}*12,IF(AND({n2}>0,{n1}+{n2}>={build}),12+({build}-{n1})/{n2}*12,'
     'IF(AND({n3}>0,{n1}+{n2}+{n3}>={build}),24+({build}-{n1}-{n2})/{n3}*12,"over 36")))'),
    ("breakeven", "Break-even documents per month (NPV = 0)", "#,##0",
     "({build}+({platform}+{run_team})*(1/(1+{discount_rate})+1/(1+{discount_rate})^2+1/(1+{discount_rate})^3))"
     "/(({released}*{fte_cost}/{docs_per_month})*({ramp1}/(1+{discount_rate})+{ramp2}/(1+{discount_rate})^2+{ramp3}/(1+{discount_rate})^3)"
     "-(12*{pages_per_doc}*{ai_page})*(1/(1+{discount_rate})+1/(1+{discount_rate})^2+1/(1+{discount_rate})^3))"),
]
for i, (key, *_) in enumerate(CALCS):
    row_of[key] = len(KEYS) + 3 + i
for key, label, fmt, template in CALCS:
    r = row_of[key]
    mo.cell(r, 1, label)
    for j in range(2, len(cases) + 2):
        cells = {k: f"{col(j)}{v}" for k, v in row_of.items()}
        x = mo.cell(r, j, "=" + template.format(**cells))
        x.number_format = fmt
widths(mo, 44, *[17] * len(cases))
mo.freeze_panes = "B2"

# ---------------------------------------------------------------- Commercial
cm = wb.create_sheet("Commercial")
header(cm, 1, ["Pricing model (offshore, base case, full ramp)", "Revenue", "Delivery cost", "Margin", "Margin %"])
base_col = col(2 + [c[0] for c in cases].index("Offshore Base"))
M = lambda key: f"Model!{base_col}{row_of[key]}"
before = f"={M('base_fte')}*{M('fte_cost')}"
after = f"={M('new_fte')}*{M('fte_cost')}+{M('run')}"
for r, (name, rev, cost) in enumerate([
    ("Today: manual, priced per head", f"={M('base_fte')}*{ref['price_per_fte']}", before),
    ("Automated, priced per head", f"={M('new_fte')}*{ref['price_per_fte']}", after),
    ("Automated, priced per document", f"=B2*(1-{ref['unit_price_cut']})", after),
], 2):
    cm.cell(r, 1, name)
    for c, f in ((2, rev), (3, cost), (4, f"=B{r}-C{r}"), (5, f"=D{r}/B{r}")):
        cm.cell(r, c, f).number_format = "0%" if c == 5 else "#,##0"
cm.cell(6, 1, "Steady state: excludes recovery of the one-off build cost.")
widths(cm, 48, 16, 16, 16, 12)

# ---------------------------------------------------------------- Checks
ck = wb.create_sheet("Checks")
header(ck, 1, ["Check", "Result"])
checks = [("Baseline is 8.0 minutes per document",
           f'=IF(ABS(Model!B{row_of["base_min"]}-8)<0.001,"OK","CHECK")')]
for s in m.SCENARIOS:
    checks.append((f"{s}: straight-through plus manual is at most 100%",
                   f'=IF({ref[("stp", s)]}+{ref[("manual", s)]}<=1,"OK","CHECK")'))
for j, (name, s, d, over) in enumerate(cases[:6], 2):
    v = m.run(s, d)["npv"]
    checks.append((f"{name}: NPV matches Python at published inputs ({v:,.0f})",
                   f'=IF(ABS(Model!{col(j)}{row_of["npv"]}-({v:.4f}))<1,"OK","DIFFERS")'))
for r, (name, f) in enumerate(checks, 2):
    ck.cell(r, 1, name)
    ck.cell(r, 2, f)
widths(ck, 70, 12)

out = Path(__file__).resolve().parent / "idp_model.xlsx"
wb.save(out)
print("written", out)
