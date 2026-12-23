"""Draws the charts in assets/charts from model/idp_model.py.  Run: python model/make_charts.py"""
from itertools import accumulate
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import idp_model as m

OUT = Path(__file__).resolve().parent.parent / "assets" / "charts"
OUT.mkdir(parents=True, exist_ok=True)

INK, MUTED, LINE = "#191919", "#5c5f66", "#e3e6ec"
BLUE, ORANGE, TEAL, GREY = "#1f4fd1", "#d9772b", "#0e9078", "#a7abb4"
FOOT = "Modelled scenario, not achieved results. Inputs: model/idp_model.py"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": INK,
    "axes.edgecolor": LINE, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False,
})


def frame(title, size=(9.6, 4.8)):
    fig, ax = plt.subplots(figsize=size, dpi=170)
    fig.text(0.02, 0.955, title, fontsize=13.5, fontweight="bold", ha="left", va="center")
    fig.text(0.02, 0.025, FOOT, fontsize=8.5, color=MUTED, ha="left")
    return fig, ax


def save(fig, name, left=0.13, right=0.96, top=0.82, bottom=0.17):
    fig.subplots_adjust(left=left, right=right, top=top, bottom=bottom)
    fig.savefig(OUT / name, facecolor="white")
    plt.close(fig)


def minutes():
    fig, ax = frame("Reviewer minutes per document")
    names = ["Manual today", "Downside", "Base", "Upside"]
    ax.barh(0, m.baseline_minutes(), color=GREY, height=0.56, label="Manual today")
    colours = [BLUE, ORANGE, TEAL]
    for y, s in enumerate(names[1:], start=1):
        left = 0
        for (label, value), col in zip(m.future_minutes(m.SCENARIOS[s]).items(), colours):
            ax.barh(y, value, left=left, color=col, height=0.56, edgecolor="white",
                    linewidth=1.6, label=label if y == 1 else None)
            left += value
        ax.text(left + 0.12, y, f"{left:.1f} min", va="center", fontsize=11)
    ax.text(m.baseline_minutes() + 0.12, 0, f"{m.baseline_minutes():.1f} min", va="center")
    ax.set_yticks(range(4), names)
    ax.invert_yaxis()
    ax.set_xlim(0, 9.4)
    ax.set_xlabel("Minutes per document")
    ax.legend(frameon=False, ncol=4, loc="lower left", bbox_to_anchor=(-0.14, 1.0), fontsize=9.5)
    save(fig, "minutes_per_document.png")


def cash():
    fig, ax = frame("Offshore delivery: cumulative cash over three years (USD million)")
    for s, col in (("Downside", ORANGE), ("Base", BLUE), ("Upside", TEAL)):
        r = m.run(s)
        ys = list(accumulate([-r["build"]] + r["nets"]))
        ys = [v / 1e6 for v in ys]
        ax.plot(range(4), ys, color=col, lw=2.2, marker="o", ms=6, label=s)
        ax.text(3.08, ys[-1], f"{s}  {ys[-1]:+.1f}", va="center", fontsize=10.5)
    ax.axhline(0, color=MUTED, lw=1, ls=(0, (4, 3)))
    ax.set_xticks(range(4), ["Build", "Year 1", "Year 2", "Year 3"])
    ax.set_xlim(-0.15, 3.75)
    ax.grid(axis="y", color=LINE, lw=0.8)
    ax.set_axisbelow(True)
    save(fig, "cumulative_cash_offshore.png", left=0.07, top=0.86, bottom=0.14)


def tornado():
    base, rows = m.sensitivity()
    fig, ax = frame("What moves the three-year NPV (offshore, base case, USD million)", (9.6, 5.0))
    for y, (name, lo, hi) in enumerate(rows):
        for v, col in ((lo, ORANGE), (hi, BLUE)):
            ax.barh(y, (v - base) / 1e6, left=base / 1e6, color=col, height=0.56)
        ax.text(lo / 1e6 - 0.03, y, f"{lo/1e6:.2f}", va="center", ha="right", fontsize=9.5)
        ax.text(hi / 1e6 + 0.03, y, f"{hi/1e6:.2f}", va="center", ha="left", fontsize=9.5)
    ax.axvline(base / 1e6, color=INK, lw=1)
    ax.axvline(0, color=MUTED, lw=1, ls=(0, (4, 3)))
    ax.set_yticks(range(len(rows)), [r[0] for r in rows], fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xlim(-0.22, 1.95)
    ax.set_xlabel(f"Line at {base/1e6:.2f} = base case.  Orange = first value in the label, blue = second.")
    save(fig, "sensitivity_tornado.png", left=0.33, top=0.89, bottom=0.17)


def pricing():
    c = m.commercial()
    fig, ax = frame("Provider's yearly margin under three pricing models (USD million)")
    for y, (name, v) in enumerate(c.items()):
        val = v["margin"] / 1e6
        ax.barh(y, val, color=BLUE if val >= 0 else ORANGE, height=0.54)
        ax.text(val + (0.03 if val >= 0 else -0.03), y,
                f"{val:+.2f}  (revenue {v['revenue']/1e6:.2f})", va="center",
                ha="left" if val >= 0 else "right", fontsize=10)
    ax.axvline(0, color=MUTED, lw=1)
    ax.set_yticks(range(3), ["Today:\nmanual, per head", "Automated,\nstill per head",
                             "Automated, per document\n(client pays 18% less)"], fontsize=10)
    ax.invert_yaxis()
    ax.set_xlim(-1.05, 2.45)
    save(fig, "pricing_models.png", left=0.26, top=0.87, bottom=0.14)


if __name__ == "__main__":
    minutes(); cash(); tornado(); pricing()
    print("charts written to", OUT)
