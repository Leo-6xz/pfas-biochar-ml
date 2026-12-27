"""Additional / revised manuscript figures (revision 2).

fig_framework   conceptual PFAS-biochar-water chemistry framework with hypotheses H1-H4
fig_validation  RMSE by scheme incl. leave-biochar-out + RF parity under study-grouped CV
fig_interpret   block permutation importance, block mean |SHAP| by chain class, SHAP interactions with n_CF
fig_ale         ALE curves (micropore fraction, pH - pHpzc, Ca+Mg) by chain class
fig_evidence    evidence map of short-chain-relevant associations and their robustness
Usage: python make_manuscript_figures_v2.py <run_dir> <lobo_dir> <h1_loso_csv> <h3b_csv> <out_dir>
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd

RUN, LOBO, LOSO, H3B, OUT = map(Path, sys.argv[1:6])
OUT.mkdir(parents=True, exist_ok=True)
SHORT, LONG, INK, INK2 = "#257de0", "#f47230", "#191919", "#666666"
plt.rcParams.update({
    "font.family": "Liberation Sans", "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.2, "axes.edgecolor": INK2,
    "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
    "savefig.dpi": 600, "pdf.fonttype": 42,
})
NUM = {}


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"{name}.{ext}", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def panel(ax, letter, x=-0.02):
    ax.text(x, 1.02, f"({letter})", transform=ax.transAxes, fontsize=9, fontweight="bold", ha="right", va="bottom")


m = pd.read_csv(RUN / "model_frame.csv")
d = m[m.log_kd_mid.notna() & m.equilibrium_reached.fillna(False).astype(bool)].reset_index(drop=True)

# ============================================================ framework
fig, ax = plt.subplots(figsize=(7.2, 4.4))
ax.set_xlim(0, 100); ax.set_ylim(0, 62); ax.axis("off")


def box(x, y, w, h, title, body, fc, ec):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.5", fc=fc, ec=ec, lw=0.9))
    ax.text(x + w / 2, y + h - 1.8, title, ha="center", va="top", fontsize=7.8, fontweight="bold")
    ax.text(x + w / 2, y + h - 5.4, body, ha="center", va="top", fontsize=6.6, linespacing=1.3)


B, BE = "#f4f7fb", "#8fb3dc"
box(2, 43, 28, 15, "PFAS molecular traits", "fluorinated chain length (n$_{CF}$)\nhead group (carboxylate, sulfonate)\nether linkage, molar mass", B, BE)
box(70, 43, 28, 15, "Biochar pore structure", "BET surface area\nmicropore volume and fraction\npore-size distribution (< 2 nm, < 1 nm)", B, BE)
box(2, 4, 28, 15, "Water chemistry", "pH, ionic strength\nCa$^{2+}$ + Mg$^{2+}$\ndissolved organic carbon (DOC)", B, BE)
box(70, 4, 28, 15, "Surface chemistry and charge", "O/C, (O + N)/C, ash, N\npH$_{pzc}$, pH − pH$_{pzc}$, zeta potential\ncationic or oxidative modification", B, BE)
box(37, 24, 26, 14, "Solid–water distribution", "log K$_d$ at C$_{e,mid}$\nshort-chain vs long-chain", "#fdf3ec", "#f2a37a")
ax.text(50, 47.0, "Process conditions (dose, C$_e$, contact time,\ntemperature) shape every observed K$_d$",
        ha="center", fontsize=6.6, color=INK2, style="italic")


def arr(x0, y0, x1, y1, label, lx, ly, ha="center"):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", lw=0.9, color=INK2))
    ax.text(lx, ly, label, ha=ha, va="center", fontsize=6.5, color=INK, linespacing=1.25)


arr(30.5, 46, 37.5, 37.5, "hydrophobic and\nfluorophobic partitioning", 22, 34.5)
arr(69.5, 46, 62.5, 37.5, "H1: confinement in\nnarrow micropores", 78, 34.5)
arr(30.5, 16, 37.5, 24.5, "H3: cation bridging/screening\nH3b: DOC competition", 21, 27.5)
arr(69.5, 16, 62.5, 24.5, "H2: electrostatic attraction\nH4: added positive sites", 79, 27.5)
save(fig, "fig_framework")

# ============================================================ validation + parity
cv = pd.read_csv(RUN / "cv_summary.csv")
lb = pd.read_csv(LOBO / "cv_summary_lobo.csv")
cv = pd.concat([cv, lb], ignore_index=True)
schemes = [("random", "Random"), ("group_adsorbent", "Biochar\nheld out"), ("lopo", "PFAS\nheld out"),
           ("lomo", "Modification\nheld out"), ("group_study", "Study\nheld out"), ("temporal", "Later\nyears")]
models = [("rf", "Random forest", SHORT, "o"), ("xgb", "XGBoost", LONG, "s"), ("lgbm", "LightGBM", "#00b894", "D"),
          ("ridge", "Ridge", "#f2a600", "^")]
fig = plt.figure(figsize=(7.2, 5.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], hspace=0.55, wspace=0.18)
axa = fig.add_subplot(gs[0, 0]); axb = fig.add_subplot(gs[0, 1], sharey=axa)
for ax, sub, ttl, let in ((axa, "all", "All rows", "a"), (axb, "short", "Short-chain rows", "b")):
    for i, (s, _) in enumerate(schemes):
        base = cv[(cv.scheme == s) & (cv.model == "dummy") & (cv.subset == sub)].rmse.iloc[0]
        ax.bar(i, base, width=0.62, color="#ececec", edgecolor="#cfcfcf", lw=0.6, zorder=0)
        for j, (mk, lab, col, sh) in enumerate(models):
            r = cv[(cv.scheme == s) & (cv.model == mk) & (cv.subset == sub)].rmse.iloc[0]
            ax.scatter(i - 0.21 + j * 0.14, r, s=20, marker=sh, color=col, edgecolor="white", lw=0.5, zorder=3,
                       label=lab if i == 0 else None)
    ax.set_xticks(range(len(schemes))); ax.set_xticklabels([l for _, l in schemes], fontsize=6.2)
    ax.set_title(ttl, loc="left"); ax.set_ylim(0, 1.6)
    ax.grid(axis="y", color="#e6e6e6", lw=0.5); ax.set_axisbelow(True); panel(ax, let)
axa.set_ylabel("RMSE (log K$_d$ units)")
plt.setp(axb.get_yticklabels(), visible=False)
h, l = axa.get_legend_handles_labels(); h.append(Patch(fc="#ececec", ec="#cfcfcf")); l.append("Mean-only baseline")
fig.legend(h, l, ncol=5, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 0.505), fontsize=7)
NUM["lobo"] = {f"{mk}|{sub}": round(lb[(lb.model == mk) & (lb.subset == sub)].rmse.iloc[0], 2)
               for mk in ["dummy", "ridge", "rf", "xgb", "lgbm"] for sub in ("all", "short")}
NUM["lobo_r2_rf"] = [round(lb[(lb.model == "rf") & (lb.subset == s)].r2.iloc[0], 2) for s in ("all", "short")]
NUM["lobo_cov_rf"] = [round(lb[(lb.model == "rf") & (lb.subset == s)].pi_coverage.iloc[0], 2) for s in ("all", "short")]
# parity
pr = pd.read_csv(RUN / "cv_predictions.csv")
pr = pr[(pr.scheme == "group_study") & (pr.model == "rf")]
for col_idx, (s, col, lab) in enumerate(((0, LONG, "Long-chain"), (1, SHORT, "Short-chain"))):
    ax = fig.add_subplot(gs[1, col_idx])
    g = pr[pr.is_short == s]
    ax.scatter(g.y, g.pred, s=5, color=col, alpha=0.45, lw=0)
    lim = (-0.8, 7.8)
    ax.plot(lim, lim, color=INK2, lw=0.7)
    hw = g.halfwidth.median()
    ax.plot(lim, np.array(lim) + hw, color=INK2, lw=0.5, ls="--"); ax.plot(lim, np.array(lim) - hw, color=INK2, lw=0.5, ls="--")
    rmse = float(np.sqrt(np.mean((g.y - g.pred) ** 2))); r2 = 1 - ((g.y - g.pred) ** 2).sum() / ((g.y - g.y.mean()) ** 2).sum()
    cov = float(np.mean(np.abs(g.y - g.pred) <= g.halfwidth))
    ax.text(0.03, 0.97, f"{lab}, n = {len(g)}\nRMSE {rmse:.2f}, R$^2$ {r2:.2f}\n90% interval coverage {cov*100:.0f}%",
            transform=ax.transAxes, va="top", fontsize=6.8)
    ax.set_xlim(lim); ax.set_ylim(lim); ax.set_aspect("equal")
    ax.set_xlabel("Observed log K$_d$ (L kg$^{-1}$)")
    if col_idx == 0:
        ax.set_ylabel("Predicted log K$_d$ (study held out)")
    panel(ax, "cd"[col_idx])
    NUM[f"parity_{lab}"] = dict(n=int(len(g)), rmse=round(rmse, 2), r2=round(float(r2), 2), cov=round(cov, 2), median_hw=round(float(hw), 2))
save(fig, "fig_validation")

# ============================================================ interpretation
bs = pd.read_csv(RUN / "importance_blocks_short.csv").set_index("block")
bl = pd.read_csv(RUN / "importance_blocks_long.csv").set_index("block")
blocks = json.load(open(RUN / "features.json"))["blocks"]
feats = json.load(open(RUN / "features.json"))["features"]
sv = np.load(RUN / "shap_values.npy")
order = ["process", "porosity", "pfas_molecular", "water_chemistry", "surface_chemistry", "surface_charge", "preparation", "modification"]
names = {"process": "Process", "porosity": "Porosity", "water_chemistry": "Water chemistry", "pfas_molecular": "PFAS molecular",
         "modification": "Modification", "preparation": "Preparation", "surface_charge": "Surface charge", "surface_chemistry": "Surface chemistry"}
fig, axs = plt.subplots(1, 3, figsize=(7.2, 3.0), gridspec_kw={"width_ratios": [1.25, 1, 1]})
y = np.arange(len(order))[::-1]
ax = axs[0]
for off, tab, col, lab in ((0.18, bs, SHORT, "Short-chain"), (-0.18, bl, LONG, "Long-chain")):
    mu = tab.loc[order, "mean"].clip(lower=0).values; sd = tab.loc[order, "std"].values
    ax.barh(y + off, mu, height=0.34, color=col, label=lab)
    ax.errorbar(mu, y + off, xerr=sd, fmt="none", ecolor=INK2, elinewidth=0.5, capsize=1.2)
ax.set_yticks(y); ax.set_yticklabels([names[o] for o in order]); ax.axvline(0, color=INK2, lw=0.5)
ax.set_xlabel("ΔRMSE when block permuted"); ax.legend(frameon=False, loc="lower right"); panel(ax, "a")
ax = axs[1]
idx = {f: i for i, f in enumerate(feats)}
res = {}
for off, s, col in ((0.18, 1, SHORT), (-0.18, 0, LONG)):
    rows = d.is_short.values == s
    vals = [np.abs(sv[rows][:, [idx[f] for f in blocks[b]]].sum(1)).mean() for b in order]
    res["short" if s else "long"] = dict(zip(order, np.round(vals, 3)))
    ax.barh(y + off, vals, height=0.34, color=col)
ax.set_yticks(y); ax.set_yticklabels([]); ax.set_xlabel("Mean |SHAP| of block (log K$_d$)"); panel(ax, "b")
NUM["shap_block_by_chain"] = res
ax = axs[2]
it = pd.read_csv(RUN / "shap_interactions_with_nCF.csv", index_col=0).iloc[:, 0].sort_values(ascending=False).head(8)
lab_map = {"v_total_cm3_g": "Total pore volume", "log_dose": "log dose", "pore_diam_avg_nm": "Mean pore diameter",
           "log_ce_mid": "log C$_{e,mid}$", "log_bet": "log BET area", "mw_g_mol": "Molar mass", "ph": "pH",
           "ionic_strength_mM": "Ionic strength", "ph_pzc": "pH$_{pzc}$", "temp_C": "Temperature", "v_micro_cm3_g": "Micropore volume",
           "pyrolysis_temp_C": "Pyrolysis T", "head_sulfonate": "Sulfonate head", "contact_time_h": "Contact time",
           "doc_mg_L": "DOC", "divalent_mM": "Ca + Mg", "n_pfas_in_mixture": "No. PFAS in mixture", "N_wt_pct": "N content"}
yy = np.arange(len(it))[::-1]
ax.barh(yy, it.values, color="#8a8a8a", height=0.6)
ax.set_yticks(yy); ax.set_yticklabels([lab_map.get(k, k) for k in it.index], fontsize=6.8)
ax.set_xlabel("Mean |SHAP interaction| with n$_{CF}$"); panel(ax, "c")
NUM["shap_int"] = {k: round(float(v), 4) for k, v in it.items()}
fig.tight_layout(w_pad=0.8)
save(fig, "fig_interpret")

# ============================================================ ALE
fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.5))
spec = [("micro_frac", "Micropore fraction (–)"), ("delta_ph_pzc", "pH − pH$_{pzc}$"), ("divalent_mM", "Ca$^{2+}$ + Mg$^{2+}$ (mmol L$^{-1}$)")]
for ax, (v, lab), let in zip(axs, spec, "abc"):
    for s, col, nm in (("short", SHORT, "Short-chain"), ("long", LONG, "Long-chain")):
        a = pd.read_csv(RUN / f"ale_{v}_{s}.csv")
        ax.plot(a.x, a.ale, color=col, lw=1.5, marker="o", ms=2.5, label=nm)
        NUM[f"ale_{v}_{s}"] = dict(range=round(float(a.ale.max() - a.ale.min()), 3), first=round(float(a.ale.iloc[0]), 3),
                                   last=round(float(a.ale.iloc[-1]), 3), xmin=float(a.x.min()), xmax=float(a.x.max()))
    ax.axhline(0, color=INK2, lw=0.5)
    ax.set_xlabel(lab); panel(ax, let)
    if v == "divalent_mM":
        ax.set_xscale("symlog", linthresh=0.1); ax.set_xlim(0, 120); ax.set_xticks([0, 0.1, 1, 10, 100]); ax.set_xticklabels(["0", "0.1", "1", "10", "100"])
axs[0].set_ylabel("ALE (log K$_d$ units)")
axs[0].legend(frameon=False, loc="lower left")
fig.tight_layout(w_pad=1.0)
save(fig, "fig_ale")

# ============================================================ evidence map
hyp = pd.read_csv(RUN / "hypotheses_mixed_models.csv")
loso = pd.read_csv(LOSO)
h3b = pd.read_csv(H3B, index_col=0)


def term(model, t):
    r = hyp[(hyp.model == model) & (hyp.term == t)].iloc[0]
    return r.coef, r.ci_low, r.ci_high, r.p


rows = [
    ("Pore structure", "Short × micropore fraction (per unit)", term("bet_plus_micro_frac", "is_short:micro_frac"), "null"),
    ("Pore structure", "Short × micropore volume (per cm$^3$ g$^{-1}$)", term("micro_volume", "is_short:v_micro_cm3_g"), "robust*"),
    ("Pore structure", "log BET area, both classes (per log unit)", term("bet", "log_bet"), "robust"),
    ("Surface charge", "pH − pHpzc, both classes (per pH unit)", term("main", "delta_ph_pzc"), "robust"),
    ("Surface charge", "Short × (pH − pHpzc)", term("main", "is_short:delta_ph_pzc"), "null"),
    ("Water chemistry", "log(1 + Ca + Mg), both classes", term("plus_divalent", "np.log1p(divalent_mM)"), "design-dependent"),
    ("Water chemistry", "log(1 + ionic strength), both classes", term("plus_divalent", "np.log1p(ionic_strength_mM)"), "design-dependent"),
    ("Water chemistry", "Short × log(1 + DOC) [exploratory]",
     (h3b.loc["is_short:np.log1p(doc_mg_L)", "coef"], h3b.loc["is_short:np.log1p(doc_mg_L)", "lo"],
      h3b.loc["is_short:np.log1p(doc_mg_L)", "hi"], h3b.loc["is_short:np.log1p(doc_mg_L)", "p"]), "sparse"),
    ("Modification", "Cationic polymer, short-chain (2 studies)", term("main", "C(modification_class, Treatment('none'))[T.cationic_polymer]"), "sparse"),
    ("Modification", "Oxidation, short-chain (2 studies)", term("main", "C(modification_class, Treatment('none'))[T.oxidation]"), "sparse"),
    ("Modification", "Fe oxide, short-chain (9 studies)", term("main", "C(modification_class, Treatment('none'))[T.metal_oxide_fe]"), "null"),
]
style = {"robust": ("#1b7a3e", "o", "full"), "robust*": ("#1b7a3e", "o", "none"), "design-dependent": ("#c77c00", "s", "full"),
         "sparse": ("#c77c00", "D", "none"), "null": ("#7a7a7a", "o", "none")}
fig, ax = plt.subplots(figsize=(7.2, 3.6))
yy = np.arange(len(rows))[::-1]
for yv, (grp, lab, (c, lo, hi, p), st) in zip(yy, rows):
    col, mk, fill = style[st]
    ax.plot([lo, hi], [yv, yv], color=col, lw=1.1)
    ax.plot(c, yv, marker=mk, color=col, mfc=col if fill == "full" else "white", ms=5, mew=1.1)
    ax.text(3.05, yv, f"{c:+.2f}  (p {'<0.001' if p < 0.001 else f'= {p:.2g}'})", va="center", fontsize=6.6, color=INK)
ax.axvline(0, color=INK2, lw=0.6)
ax.set_yticks(yy); ax.set_yticklabels([r[1] for r in rows], fontsize=6.8)
ax.set_xlim(-1.0, 3.0); ax.set_xlabel("Mixed-model coefficient on log K$_d$ (95% CI; units as labeled)")
prev = None
for yv, r in zip(yy, rows):
    if r[0] != prev:
        ax.text(-0.66, yv + 0.45, r[0], transform=ax.get_yaxis_transform(), fontsize=7, fontweight="bold", ha="left")
        prev = r[0]
leg = [Line2D([], [], color="#1b7a3e", marker="o", ls="-", label="Holds in sensitivity analyses"),
       Line2D([], [], color="#1b7a3e", marker="o", mfc="white", ls="-", label="Holds, but sensitive to single studies"),
       Line2D([], [], color="#c77c00", marker="s", ls="-", label="Depends on Kd derivation"),
       Line2D([], [], color="#c77c00", marker="D", mfc="white", ls="-", label="Few studies"),
       Line2D([], [], color="#7a7a7a", marker="o", mfc="white", ls="-", label="No association")]
ax.legend(handles=leg, frameon=False, loc="upper right", fontsize=6.4)
save(fig, "fig_evidence")

(OUT / "numbers_v2.json").write_text(json.dumps(NUM, indent=1, default=float))
print(json.dumps(NUM, indent=1, default=float))
