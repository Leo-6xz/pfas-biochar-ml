"""Revision 3 figures: workflow (clean connectors), evidence map (larger type), graphical abstract.
Usage: python make_figures_v3.py <run_dir> <lobo_dir> <h3b_csv> <out_dir>
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd

RUN, LOBO, H3B, OUT = map(Path, sys.argv[1:5])
SHORT, LONG, INK, INK2 = "#257de0", "#f47230", "#191919", "#666666"
plt.rcParams.update({"font.family": "Liberation Sans", "text.color": INK, "axes.edgecolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.labelcolor": INK,
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 600, "pdf.fonttype": 42})


def save(fig, name, dpi=600):
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"{name}.{ext}", bbox_inches="tight", facecolor="white", dpi=dpi)
    plt.close(fig)


def rbox(ax, x, y, w, h, fc, ec, lw=1.0, r=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw))


def arrow(ax, p0, p1, lw=1.0, ms=9, color=INK2):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, lw=lw, color=color, shrinkA=0, shrinkB=0))


# ============================================================ workflow (Figure 2)
fig, ax = plt.subplots(figsize=(7.2, 4.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 66); ax.axis("off")
B, BE, O, OE = "#f4f7fb", "#8fb3dc", "#fdf3ec", "#f2a37a"
H, GAP, TOP = 10.0, 3.6, 57.0
ys = [TOP - H - i * (H + GAP) for i in range(4)]
L = [("Identification", "12,363 records from 8 databases\n+ 26 from other sources"),
     ("Screening", "8,828 unique records screened\n8,633 excluded (title/abstract)"),
     ("Eligibility", "220 full texts sought; 9 not retrieved\n94 excluded with reasons"),
     ("Included", "117 studies; 95 contribute\n1,564 log Kd (680 short-chain)")]
R = [("Extraction and harmonization", "5-table schema; unit conversion;\nmass-balance and censoring screen"),
     ("Response: log Kd at Ce,mid", "single-point or isotherm-based;\nno extrapolation"),
     ("Models and validation", "RF, XGBoost, LightGBM, ridge, baseline;\nsix study-, biochar-, PFAS-aware schemes"),
     ("Interpretation and tests", "block permutation, SHAP, ALE;\nmixed models for H1–H4; sensitivity runs")]
LX, RX, W = 3, 55, 42
for col, x in ((L, LX), (R, RX)):
    for i, ((t, b), y) in enumerate(zip(col, ys)):
        inc = (col is L and t == "Included")
        rbox(ax, x, y, W, H, O if inc else B, OE if inc else BE)
        ax.text(x + W / 2, y + H - 2.0, t, ha="center", va="top", fontsize=8.6, fontweight="bold")
        ax.text(x + W / 2, y + H - 5.0, b, ha="center", va="top", fontsize=7.4, linespacing=1.3)
        if i:
            arrow(ax, (x + W / 2, ys[i - 1]), (x + W / 2, y + H))
# connector: Included (left, bottom) -> Extraction (right, top), orthogonal route through the gutter
gx = (LX + W + RX) / 2
yi = ys[3] + H / 2
ye = ys[0] + H / 2
ax.plot([LX + W, gx, gx], [yi, yi, ye], color=INK2, lw=1.0, solid_capstyle="butt")
arrow(ax, (gx, ye), (RX, ye))
ax.text(1, 65, "(a) Evidence base (PRISMA 2020)", fontsize=9.5, fontweight="bold", va="top")
ax.text(53, 65, "(b) Analysis pipeline", fontsize=9.5, fontweight="bold", va="top")
ax.text(50, 0.8, "42 predictors in 8 blocks: process, porosity, PFAS molecular, water chemistry,\n"
        "surface chemistry, surface charge, preparation, modification", ha="center", fontsize=7.4, color=INK2)
save(fig, "fig_workflow")

# ============================================================ evidence map (Figure 8), larger type
hyp = pd.read_csv(RUN / "hypotheses_mixed_models.csv")
h3b = pd.read_csv(H3B, index_col=0)


def term(model, t):
    r = hyp[(hyp.model == model) & (hyp.term == t)].iloc[0]
    return r.coef, r.ci_low, r.ci_high, r.p


rows = [
    ("Pore structure", "Short × micropore fraction", "per unit", term("bet_plus_micro_frac", "is_short:micro_frac"), "null"),
    ("Pore structure", "Short × micropore volume", "per cm$^3$ g$^{-1}$", term("micro_volume", "is_short:v_micro_cm3_g"), "robust*"),
    ("Pore structure", "log BET area (both classes)", "per log unit", term("bet", "log_bet"), "robust"),
    ("Surface charge", "pH − pH$_{pzc}$ (both classes)", "per pH unit", term("main", "delta_ph_pzc"), "robust"),
    ("Surface charge", "Short × (pH − pH$_{pzc}$)", "per pH unit", term("main", "is_short:delta_ph_pzc"), "null"),
    ("Water chemistry", "Ca$^{2+}$ + Mg$^{2+}$ (both classes)", "per log(1 + mM)", term("plus_divalent", "np.log1p(divalent_mM)"), "design"),
    ("Water chemistry", "Ionic strength (both classes)", "per log(1 + mM)", term("plus_divalent", "np.log1p(ionic_strength_mM)"), "design"),
    ("Water chemistry", "Short × DOC (exploratory)", "per log(1 + mg L$^{-1}$)",
     tuple(h3b.loc["is_short:np.log1p(doc_mg_L)", ["coef", "lo", "hi", "p"]]), "sparse"),
    ("Modification", "Cationic polymer (2 studies)", "vs unmodified", term("main", "C(modification_class, Treatment('none'))[T.cationic_polymer]"), "sparse"),
    ("Modification", "Oxidation (2 studies)", "vs unmodified", term("main", "C(modification_class, Treatment('none'))[T.oxidation]"), "sparse"),
    ("Modification", "Fe oxide (9 studies)", "vs unmodified", term("main", "C(modification_class, Treatment('none'))[T.metal_oxide_fe]"), "null"),
]
style = {"robust": ("#1b7a3e", "o", True), "robust*": ("#1b7a3e", "o", False), "design": ("#c77c00", "s", True),
         "sparse": ("#c77c00", "D", False), "null": ("#7a7a7a", "o", False)}
# positions with gaps between groups
pos, labels, groups, y = [], [], [], 0.0
prev = None
for r in rows[::-1]:
    pass
ypos = []
cur = 0.0
grp_y = {}
for r in rows:
    if r[0] != prev:
        if prev is not None:
            cur -= 0.6
        grp_y[r[0]] = cur
        cur -= 1.0
        prev = r[0]
    ypos.append(cur)
    cur -= 1.0
fig, ax = plt.subplots(figsize=(7.2, 6.4))
for yv, (grp, lab, unit, (c, lo, hi, p), st) in zip(ypos, rows):
    col, mk, filled = style[st]
    ax.plot([lo, hi], [yv, yv], color=col, lw=1.6, solid_capstyle="round")
    ax.plot(c, yv, marker=mk, color=col, mfc=col if filled else "white", ms=7.5, mew=1.5, zorder=3)
    ptxt = "p < 0.001" if p < 0.001 else f"p = {p:.2f}" if p >= 0.01 else f"p = {p:.3f}"
    ax.text(2.02, yv, f"{c:+.2f}   {ptxt}", va="center", fontsize=9, color=INK)
for g, yv in grp_y.items():
    ax.text(-1.0, yv, g, va="center", ha="left", fontsize=10, fontweight="bold")
ax.set_yticks(ypos)
ax.set_yticklabels([f"{r[1]}\n{r[2]}" for r in rows], fontsize=9, linespacing=1.15)
for t in ax.get_yticklabels():
    t.set_color(INK)
ax.axvline(0, color=INK2, lw=0.8)
ax.set_xlim(-1.0, 2.0)
ax.tick_params(axis="x", labelsize=9.5)
ax.set_xlabel("Mixed-model coefficient on log K$_d$ (95% CI)", fontsize=10)
ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
ax.set_ylim(min(ypos) - 0.8, max(grp_y.values()) + 0.6)
ax.text(2.02, max(grp_y.values()) + 0.05, "Estimate", fontsize=9, fontweight="bold", va="center")
leg = [Line2D([], [], color="#1b7a3e", marker="o", ls="-", ms=7, label="Holds in all sensitivity analyses"),
       Line2D([], [], color="#1b7a3e", marker="o", mfc="white", ls="-", ms=7, label="Holds, but sensitive to single studies"),
       Line2D([], [], color="#c77c00", marker="s", ls="-", ms=7, label="Depends on Kd derivation"),
       Line2D([], [], color="#c77c00", marker="D", mfc="white", ls="-", ms=7, label="Rests on few studies"),
       Line2D([], [], color="#7a7a7a", marker="o", mfc="white", ls="-", ms=7, label="No association")]
fig.legend(handles=leg, frameon=False, loc="lower center", ncol=2, fontsize=9, bbox_to_anchor=(0.5, -0.07))
fig.subplots_adjust(bottom=0.12)
save(fig, "fig_evidence")

# ============================================================ graphical abstract
cv = pd.concat([pd.read_csv(RUN / "cv_summary.csv"), pd.read_csv(LOBO / "cv_summary_lobo.csv")])
m = pd.read_csv(RUN / "model_frame.csv")
d = m[m.log_kd_mid.notna()]
fig = plt.figure(figsize=(13 / 2.54 * 2, 5 / 2.54 * 2))  # 26 x 10 cm, reads at 13 x 5 cm
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 40); ax.axis("off")
# panel frames
for x0, ttl in ((1, "The problem"), (34.5, "Evidence and models"), (68, "What the data say")):
    rbox(ax, x0, 2, 31, 34, "#fbfcfe", "#c9d8ea", lw=1.0)
    ax.text(x0 + 15.5, 34.2, ttl, ha="center", va="top", fontsize=11, fontweight="bold")
ax.text(50, 39.4, "Why are short-chain PFAS difficult to adsorb on biochar?", ha="center", va="top", fontsize=13, fontweight="bold")
arrow(ax, (32.3, 19), (34.2, 19), lw=1.6, ms=14); arrow(ax, (65.8, 19), (67.7, 19), lw=1.6, ms=14)
# panel 1: log Kd distributions (inset)
a1 = fig.add_axes([0.055, 0.17, 0.25, 0.47])
bins = np.arange(-0.5, 7.75, 0.35)
for s, col, lab in ((0, LONG, "Long-chain"), (1, SHORT, "Short-chain")):
    v = d[d.is_short == s].log_kd_mid
    a1.hist(v, bins=bins, histtype="stepfilled", alpha=0.3, color=col)
    a1.hist(v, bins=bins, histtype="step", lw=1.6, color=col, label=f"{lab}: mean {v.mean():.2f}")
a1.set_yticks([]); a1.spines["left"].set_visible(False)
a1.set_xlabel("log K$_d$ (L kg$^{-1}$)", fontsize=9); a1.tick_params(labelsize=8.5)
a1.legend(frameon=False, fontsize=8.5, loc="upper left", handlelength=1.2)
a1.set_ylim(0, 200); a1.set_facecolor("none")
ax.text(16.5, 30.2, "Lower, more variable affinity\nfor short-chain PFAS", ha="center", va="top", fontsize=9, color=INK)
# panel 2: dataset facts + validation bars
ax.text(50, 30.2, "95 studies · 440 biochars · 23 PFAS\n1,564 harmonized log K$_d$ values",
        ha="center", va="top", fontsize=9.5, linespacing=1.35)
a2 = fig.add_axes([0.40, 0.14, 0.22, 0.42]); a2.set_facecolor("none")
sch = [("random", "Random"), ("group_adsorbent", "New\nbiochar"), ("lopo", "New\nPFAS"), ("group_study", "New\nstudy")]
vals = [cv[(cv.scheme == s) & (cv.model == "rf") & (cv.subset == "short")].rmse.iloc[0] for s, _ in sch]
base = cv[(cv.scheme == "group_study") & (cv.model == "dummy") & (cv.subset == "short")].rmse.iloc[0]
a2.bar(range(4), vals, color=["#b9cfe9", "#7fa9dd", "#4f8bd6", SHORT], width=0.62)
a2.axhline(base, color=INK2, lw=1, ls="--")
a2.text(3.45, base + 0.03, "baseline", ha="right", va="bottom", fontsize=8, color=INK2)
for i, v in enumerate(vals):
    a2.text(i, v + 0.03, f"{v:.2f}", ha="center", fontsize=8.5)
a2.set_xticks(range(4)); a2.set_xticklabels([l for _, l in sch], fontsize=8.2)
a2.set_ylabel("RMSE, short-chain", fontsize=8.5); a2.tick_params(axis="y", labelsize=8); a2.set_ylim(0, 1.6)
# panel 3: findings
items = [("#1b7a3e", ("o", True), "Micropore volume, not fraction or BET area,", "tracks short-chain affinity (+0.74 per cm$^3$ g$^{-1}$)"),
         ("#1b7a3e", ("o", True), "pH above pH$_{pzc}$ lowers K$_d$", "for both chain classes"),
         ("#c77c00", ("D", False), "Ca$^{2+}$/Mg$^{2+}$, DOC and modifications:", "conditional or few studies"),
         ("#7a7a7a", ("o", False), "Surface chemistry, pH$_{pzc}$ and pore sizes", "reported too rarely to judge")]
yy = 29.6
for col, mk, l1, l2 in items:
    ax.plot(71.0, yy - 1.0, marker=mk[0], color=col, mfc=col if mk[1] else "white", ms=8, mew=1.5)
    ax.text(72.6, yy - 0.15, l1 + "\n" + l2, fontsize=8.6, va="top", ha="left", linespacing=1.3)
    yy -= 6.4
ax.text(83.5, 3.6, "Associations, not proven mechanisms", ha="center", fontsize=8.2, style="italic", color=INK2)
save(fig, "graphical_abstract", dpi=300)
print("done")
