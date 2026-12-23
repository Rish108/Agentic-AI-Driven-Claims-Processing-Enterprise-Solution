"""Business-case model for an agentic document-processing programme.

Every figure in this repository comes from here. All inputs are modelled
assumptions unless marked otherwise; none are results from any employer
or client. Edit INPUTS, then run:  python model/idp_model.py
"""
from math import ceil, log

COMMON = {
    "docs_per_month": 100_000,
    "base_min_normal": 7.0,        # manual minutes, ordinary document
    "base_exception_share": 0.25,  # scenario baseline: needs manual intervention
    "base_min_exception": 11.0,
    "doc_time_share": 0.40,        # scenario baseline: adjuster time on documents
    "hours_per_fte": 1600,
    "audit_rate": 0.03,            # random audit of straight-through documents
    "audit_min": 5.0,
    "manual_min": 11.0,
    "pages_per_doc": 6,
    "discount_rate": 0.12,
    "ramp": (0.5, 0.9, 1.0),       # share of saving realised in years 1-3
}

SCENARIOS = {
    "Downside": {"stp": 0.35, "manual": 0.20, "review_min": 4.0, "build": 1_200_000,
                 "ai_page": 0.025, "platform": 200_000},
    "Base":     {"stp": 0.50, "manual": 0.10, "review_min": 3.0, "build": 900_000,
                 "ai_page": 0.015, "platform": 150_000},
    "Upside":   {"stp": 0.65, "manual": 0.06, "review_min": 2.5, "build": 800_000,
                 "ai_page": 0.010, "platform": 130_000},
}

# Offshore = BPM or captive-centre (GCC) team. Onshore = US adjusters:
# BLS median pay USD 78,000 (May 2025) x 1.3 loading (loading is an estimate).
DELIVERY = {
    "Offshore": {"fte_cost": 22_000, "run_team": 210_000},
    "Onshore":  {"fte_cost": 101_400, "run_team": 720_000},
}

COMMERCIAL = {"price_per_fte": 32_000, "unit_price_cut": 0.18}


def baseline_minutes(c=COMMON):
    s = c["base_exception_share"]
    return (1 - s) * c["base_min_normal"] + s * c["base_min_exception"]


def future_minutes(sc, c=COMMON):
    assisted = 1 - sc["stp"] - sc["manual"]
    return {
        "Review of flagged fields": assisted * sc["review_min"],
        "Manual handling": sc["manual"] * c["manual_min"],
        "Random audit": sc["stp"] * c["audit_rate"] * c["audit_min"],
    }


def fte(minutes, c=COMMON):
    return c["docs_per_month"] * 12 * minutes / 60 / c["hours_per_fte"]


def payback_months(build, nets):
    cum = -build
    for year, net in enumerate(nets):
        if net > 0 and cum + net >= 0:
            return year * 12 + (-cum) / net * 12
        cum += net
    return None


def run(scenario="Base", delivery="Offshore", c=None, sc=None, d=None):
    c = c or COMMON
    sc = sc or SCENARIOS[scenario]
    d = d or DELIVERY[delivery]
    base_min = baseline_minutes(c)
    new_min = sum(future_minutes(sc, c).values())
    base_fte, new_fte = fte(base_min, c), fte(new_min, c)
    gross = (base_fte - new_fte) * d["fte_cost"]
    ai = c["docs_per_month"] * 12 * c["pages_per_doc"] * sc["ai_page"]
    run_cost = ai + sc["platform"] + d["run_team"]
    nets = [gross * r - run_cost for r in c["ramp"]]
    r = c["discount_rate"]
    npv = -sc["build"] + sum(n / (1 + r) ** (i + 1) for i, n in enumerate(nets))
    team = base_fte / c["doc_time_share"]
    return {
        "base_min": base_min, "new_min": new_min,
        "base_fte": base_fte, "new_fte": new_fte,
        "fte_released": base_fte - new_fte,
        "team_fte": team, "new_doc_share": new_fte / team,
        "gross_saving": gross, "ai_cost": ai, "run_cost": run_cost,
        "net_saving": gross - run_cost, "nets": nets, "build": sc["build"],
        "npv": npv, "payback": payback_months(sc["build"], nets),
    }


def commercial(scenario="Base"):
    """Provider's steady-state margin under two pricing models (offshore)."""
    res, d = run(scenario, "Offshore"), DELIVERY["Offshore"]
    price = COMMERCIAL["price_per_fte"]
    cost_before = res["base_fte"] * d["fte_cost"]
    cost_after = res["new_fte"] * d["fte_cost"] + res["run_cost"]
    rev_before = res["base_fte"] * price
    out = {
        "Today": (rev_before, cost_before),
        "Automated, priced per head": (res["new_fte"] * price, cost_after),
        "Automated, priced per document": (rev_before * (1 - COMMERCIAL["unit_price_cut"]), cost_after),
    }
    return {k: {"revenue": v[0], "cost": v[1], "margin": v[0] - v[1]} for k, v in out.items()}


def sensitivity():
    """Base offshore NPV when one driver moves and the rest stay put."""
    base = run()["npv"]
    B, C, D = SCENARIOS["Base"], COMMON, DELIVERY["Offshore"]
    def n(sc=None, c=None, d=None):
        return run(sc=sc or B, c=c or C, d=d or D)["npv"]
    rows = [
        ("Straight-through share 40% / 60%", n(sc={**B, "stp": .40}), n(sc={**B, "stp": .60})),
        ("Review time 4 / 2 min", n(sc={**B, "review_min": 4}), n(sc={**B, "review_min": 2})),
        ("Baseline handling time -20% / +20%",
         n(c={**C, "base_min_normal": 5.6, "base_min_exception": 8.8}),
         n(c={**C, "base_min_normal": 8.4, "base_min_exception": 13.2})),
        ("Volume -25% / +25%", n(c={**C, "docs_per_month": 75_000}), n(c={**C, "docs_per_month": 125_000})),
        ("Cost per FTE -25% / +25%", n(d={**D, "fte_cost": 16_500}), n(d={**D, "fte_cost": 27_500})),
        ("Build cost +30% / -30%", n(sc={**B, "build": 1_170_000}), n(sc={**B, "build": 630_000})),
        ("AI cost per page $0.065 / $0.005", n(sc={**B, "ai_page": .065}), n(sc={**B, "ai_page": .005})),
    ]
    return base, sorted(rows, key=lambda x: abs(x[2] - x[1]), reverse=True)


def breakeven_volume(scenario="Base", delivery="Offshore"):
    """Documents per month at which three-year NPV is zero (NPV is linear in volume)."""
    npv_at = lambda docs: run(scenario, delivery, c={**COMMON, "docs_per_month": docs})["npv"]
    lo, hi = npv_at(50_000), npv_at(150_000)
    return 50_000 - lo * 100_000 / (hi - lo)


def samples_for_error_cap(cap, confidence=0.95):
    """Error-free reviewed samples needed to show the error rate is below `cap`."""
    return ceil(log(1 - confidence) / log(1 - cap))


def money(v):
    sign = "-" if v < 0 else ""
    v = abs(v)
    return f"{sign}${v/1e6:.2f}M" if v >= 1e6 else f"{sign}${v/1e3:.0f}k"


if __name__ == "__main__":
    print(f"Baseline {baseline_minutes():.2f} min per document")
    for dl in DELIVERY:
        for s in SCENARIOS:
            r = run(s, dl)
            pb = f"{r['payback']:.0f} months" if r["payback"] else "not within 36 months"
            print(f"{dl:8} {s:8} {r['new_min']:.2f} min | FTE {r['base_fte']:.0f}->{r['new_fte']:.1f} "
                  f"| gross {money(r['gross_saving'])} run {money(r['run_cost'])} net {money(r['net_saving'])} "
                  f"| 3y NPV {money(r['npv'])} | payback {pb}")
    r = run()
    print(f"Team {r['team_fte']:.0f}; document work share 40% -> {r['new_doc_share']:.0%}")
    for k, v in commercial().items():
        print(f"{k:32} revenue {money(v['revenue'])} cost {money(v['cost'])} margin {money(v['margin'])}")
    base, rows = sensitivity()
    print("Sensitivity (base NPV", money(base), ")")
    for name, lo, hi in rows:
        print(f"  {name:36} {money(lo):>8} {money(hi):>8}")
    print(f"Break-even volume, offshore base: {breakeven_volume():,.0f} documents a month")
    print(f"Break-even volume, onshore base: {breakeven_volume(delivery='Onshore'):,.0f} documents a month")
    print({c: samples_for_error_cap(c) for c in (0.02, 0.01, 0.005, 0.001)})
