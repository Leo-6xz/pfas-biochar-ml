"""Manuscript figures, drawn from the final run.

Inputs: outputs/final_mid_biochar (primary run on data/final/PFAS_biochar_dataset_v1.0.xlsx).
Outputs: PNG (600 dpi) + PDF per figure in the output folder, plus numbers.json with every value quoted
from the figures in the manuscript.
"""
import json
import sys
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "outputs" / "final_mid_biochar"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "figures"
OUT.mkdir(parents=True, exist_ok=True)

SHORT, LONG, GREY, INK, INK2 = "#257de0", "#f47230", "#9a9a9a", "#191919", "#666666"
plt.rcParams.update({
    "font.family": "Liberation Sans", "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.5, "axes.edgecolor": INK2,
    "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
    "savefig.dpi": 600, "pdf.fonttype": 42,
})
NUM = {}


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"{name}.{ext}", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def panel(ax, letter):
    ax.text(-0.02, 1.02, f"({letter})", transform=ax.transAxes, fontsize=9, fontweight="bold",
            ha="right", va="bottom")


m = pd.read_csv(RUN / "model_frame.csv")
d = m.dropna(subset=["log_kd_mid"]).copy()

# ------------------------------------------------------------------ Figure 1: workflow
fig, ax = plt.subplots(figsize=(7.2, 4.3))
ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")


def box(x, y, w, h, title, body, fc="#f4f7fb", ec="#8fb3dc"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=1.2", fc=fc, ec=ec, lw=0.8))
    ax.text(x + w / 2, y + h - 1.6, title, ha="center", va="top", fontsize=7.6, fontweight="bold")
    ax.text(x + w / 2, y + h - 5.0, body, ha="center", va="top", fontsize=6.6, color=INK, linespacing=1.25)


def arrow(x0, y0, x1, y1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", lw=0.8, color=INK2))


ax.text(1, 58.5, "(a) Evidence base (PRISMA 2020)", fontsize=8.5, fontweight="bold", va="top")
ax.text(52, 58.5, "(b) Analysis pipeline", fontsize=8.5, fontweight="bold", va="top")
P = [("Identification", "12,363 records, 8 databases\n+ 26 from other sources", 44),
     ("Screening", "8,828 unique records screened\n8,633 excluded (title/abstract)", 33),
     ("Eligibility", "220 full texts sought; 9 not retrieved\n94 excluded with reasons", 22),
     ("Included", "117 studies; 95 contribute\n1,564 log Kd (680 short-chain)", 11)]
for i, (t, b, y) in enumerate(P):
    box(3, y, 42, 9.5, t, b, fc="#fdf3ec" if t == "Included" else "#f4f7fb",
        ec="#f2a37a" if t == "Included" else "#8fb3dc")
    if i:
        arrow(24, y + 9.5 + 1.3, 24, y + 9.5 + 0.2)
Q = [("Extraction & harmonisation", "5-table schema; unit conversion;\nmass-balance & censoring screen", 44),
     ("Response: log Kd at Ce,mid", "single-point or isotherm-based;\nno extrapolation (Eqs. 1-3)", 33),
     ("Models & validation", "RF, XGBoost, LightGBM, ridge, baseline;\nrandom / study / PFAS / modification / time", 22),
     ("Interpretation & tests", "block permutation, SHAP, ALE;\nmixed models for H1-H4 + sensitivity", 11)]
for i, (t, b, y) in enumerate(Q):
    box(54, y, 43, 9.5, t, b)
    if i:
        arrow(75.5, y + 9.5 + 1.3, 75.5, y + 9.5 + 0.2)
ax.annotate("", xy=(53.4, 48.7), xytext=(45.8, 15.7),
            arrowprops=dict(arrowstyle="-|>", lw=0.8, color=INK2, connectionstyle="angle,angleA=0,angleB=90,rad=0"))
ax.text(49.5, 4.0, "42 predictors in 8 blocks: process, porosity, PFAS molecular, water chemistry,\n"
        "surface chemistry, surface charge, preparation, modification", ha="center", fontsize=6.6, color=INK2)
save(fig, "Figure_1")

# ------------------------------------------------------------------ Figure 2: dataset
fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.7), gridspec_kw={"width_ratios": [1.15, 1, 1]})
cnt = d.groupby(["pfas", "is_short"]).size().reset_index(name="n").sort_values("n", ascending=False)
top = cnt.head(11).iloc[::-1]
other = cnt.iloc[11:].n.sum()
ax = axs[0]
ax.barh(range(len(top)), top.n, color=[SHORT if s else LONG for s in top.is_short], height=0.7)
ax.set_yticks(range(len(top))); ax.set_yticklabels(top.pfas)
for i, n in enumerate(top.n):
    ax.text(n + 6, i, str(n), va="center", fontsize=6.5, color=INK2)
ax.set_xlabel("log Kd values (n)"); ax.set_xlim(0, 450)
ax.text(0.98, 0.04, f"12 others: {other}", transform=ax.transAxes, ha="right", fontsize=6.5, color=INK2)
panel(ax, "a")
ax = axs[1]
bins = np.arange(-0.5, 7.75, 0.25)
for s, c, lab in ((0, LONG, "Long-chain"), (1, SHORT, "Short-chain")):
    v = d[d.is_short == s].log_kd_mid
    ax.hist(v, bins=bins, histtype="stepfilled", alpha=0.28, color=c)
    ax.hist(v, bins=bins, histtype="step", lw=1.2, color=c, label=f"{lab.split('-')[0]} (n = {len(v)})")
    ax.axvline(v.median(), color=c, lw=0.8, ls="--", ymax=0.8)
    NUM[f"logkd_{lab}"] = dict(n=int(len(v)), mean=round(v.mean(), 2), sd=round(v.std(), 2), median=round(v.median(), 2))
ax.set_xlabel("log Kd (L kg$^{-1}$)"); ax.set_ylabel("Count")
ax.set_ylim(0, 140); ax.set_xlim(-1.0, 8.0)
ax.legend(frameon=False, loc="upper left", fontsize=6.0, handlelength=1.2, borderaxespad=0.2)
panel(ax, "b")
ax = axs[2]
vars_ = [("bet_m2_g", "BET area"), ("pyrolysis_temp_C", "Pyrolysis T"), ("doc_mg_L", "DOC"), ("divalent_mM", "Ca + Mg"),
         ("ph_pzc", "pHpzc"), ("v_micro_cm3_g", "Micropore vol."), ("o_c_molar", "O/C")]
y = np.arange(len(vars_))[::-1]
for off, s, c in ((0.18, 0, LONG), (-0.18, 1, SHORT)):
    sub = d[d.is_short == s]
    cov = [sub[v].notna().mean() * 100 for v, _ in vars_]
    ax.barh(y + off, cov, height=0.34, color=c)
ax.set_yticks(y); ax.set_yticklabels([l for _, l in vars_]); ax.set_xlim(0, 100)
ax.set_xlabel("Rows reporting the variable (%)")
NUM["coverage_all"] = {l: round(d[v].notna().mean() * 100) for v, l in vars_}
panel(ax, "c")
fig.tight_layout(w_pad=1.2)
save(fig, "Figure_2")

# ------------------------------------------------------------------ Figure 3: validation
cv = pd.read_csv(RUN / "cv_summary.csv")
schemes = [("random", "Random\n5-fold"), ("lopo", "Leave-one-\nPFAS-out"), ("lomo", "Leave-one-\nmodification-out"),
           ("group_study", "Grouped by\nstudy"), ("temporal", "Temporal")]
models = [("rf", "Random forest", SHORT, "o"), ("xgb", "XGBoost", LONG, "s"), ("lgbm", "LightGBM", "#00b894", "D"),
          ("ridge", "Ridge", "#f2a600", "^")]
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=True)
for ax, sub, ttl, let in ((axs[0], "all", "All rows", "a"), (axs[1], "short", "Short-chain rows", "b")):
    for i, (s, _) in enumerate(schemes):
        base = cv[(cv.scheme == s) & (cv.model == "dummy") & (cv.subset == sub)].rmse.iloc[0]
        ax.bar(i, base, width=0.62, color="#ececec", edgecolor="#cfcfcf", lw=0.6, zorder=0)
        for j, (mk, lab, col, sh) in enumerate(models):
            r = cv[(cv.scheme == s) & (cv.model == mk) & (cv.subset == sub)].rmse.iloc[0]
            ax.scatter(i - 0.21 + j * 0.14, r, s=22, marker=sh, color=col, edgecolor="white", lw=0.5, zorder=3,
                       label=lab if i == 0 else None)
    ax.set_xticks(range(len(schemes))); ax.set_xticklabels([l for _, l in schemes], fontsize=6.6)
    ax.set_title(ttl, loc="left", fontsize=8.5); ax.set_ylim(0, 1.6)
    ax.grid(axis="y", color="#e6e6e6", lw=0.5); ax.set_axisbelow(True)
    panel(ax, let)
axs[0].set_ylabel("RMSE (log Kd units)")
h, l = axs[0].get_legend_handles_labels()
from matplotlib.patches import Patch
h.append(Patch(fc="#ececec", ec="#cfcfcf")); l.append("Mean-only baseline")
fig.legend(h, l, ncol=5, frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.04), fontsize=7)
fig.tight_layout(rect=(0, 0.07, 1, 1))
save(fig, "Figure_3")
NUM["cv"] = {f"{s}|{mk}|{sub}": round(cv[(cv.scheme == s) & (cv.model == mk) & (cv.subset == sub)].rmse.iloc[0], 2)
             for s, _ in schemes for mk in ["rf", "xgb", "lgbm", "ridge", "dummy"] for sub in ("all", "short")}

# ------------------------------------------------------------------ Figure 4: block importance
bs = pd.read_csv(RUN / "importance_blocks_short.csv").set_index("block")
bl = pd.read_csv(RUN / "importance_blocks_long.csv").set_index("block")
order = ["process", "porosity", "water_chemistry", "pfas_molecular", "modification", "preparation", "surface_charge",
         "surface_chemistry"]
names = {"process": "Process", "porosity": "Porosity", "water_chemistry": "Water chemistry",
         "pfas_molecular": "PFAS molecular", "modification": "Modification", "preparation": "Preparation",
         "surface_charge": "Surface charge", "surface_chemistry": "Surface chemistry"}
fig, ax = plt.subplots(figsize=(4.8, 3.0))
y = np.arange(len(order))[::-1]
for off, tab, col, lab in ((0.18, bs, SHORT, "Short-chain rows"), (-0.18, bl, LONG, "Long-chain rows")):
    mu = tab.loc[order, "mean"].clip(lower=0).values; sd = tab.loc[order, "std"].values
    ax.barh(y + off, mu, height=0.34, color=col, label=lab)
    ax.errorbar(mu, y + off, xerr=sd, fmt="none", ecolor=INK2, elinewidth=0.6, capsize=1.5)
    for yy, v, s in zip(y + off, mu, sd):
        ax.text(v + s + 0.008, yy, f"{v:.2f}", va="center", fontsize=6.3, color=INK2)
ax.set_yticks(y); ax.set_yticklabels([names[o] for o in order])
ax.axvline(0, color=INK2, lw=0.6); ax.set_xlim(-0.05, 0.68)
ax.set_xlabel("Increase in study-grouped RMSE when block is permuted (log Kd units)")
ax.legend(frameon=False, loc="lower right")
save(fig, "Figure_4")
NUM["block"] = {o: dict(short=round(bs.loc[o, "mean"], 3), short_sd=round(bs.loc[o, "std"], 3),
                        long=round(bl.loc[o, "mean"], 3), long_sd=round(bl.loc[o, "std"], 3)) for o in order}

# ------------------------------------------------------------------ Figure 5: H1 joint model + LOSO
h1 = d.dropna(subset=["v_micro_cm3_g", "log_bet", "micro_frac", "log_ce_mid", "n_CF", "head_sulfonate"]).copy()
f_joint = ("log_kd_mid ~ n_CF + head_sulfonate + is_short + log_bet + is_short:log_bet + v_micro_cm3_g"
           " + is_short:v_micro_cm3_g + log_ce_mid")
f_vol = "log_kd_mid ~ n_CF + head_sulfonate + is_short + v_micro_cm3_g + is_short:v_micro_cm3_g + log_ce_mid"


def fit(df, f):
    md = smf.mixedlm(f, df, groups=df["study_id"])
    try:
        return md.fit(reml=True, method="lbfgs")
    except Exception:
        return md.fit(reml=True)


res = fit(h1, f_joint)
NUM["h1_rows"] = dict(rows=int(len(h1)), studies=int(h1.study_id.nunique()),
                      short_rows=int(h1.is_short.sum()), short_studies=int(h1[h1.is_short == 1].study_id.nunique()))
ci = res.conf_int()
NUM["h1_joint"] = {k: dict(coef=round(res.params[k], 3), lo=round(ci.loc[k, 0], 3), hi=round(ci.loc[k, 1], 3),
                           p=float(res.pvalues[k])) for k in res.params.index if k != "Group Var"}
grid = np.linspace(h1.v_micro_cm3_g.quantile(0.02), h1.v_micro_cm3_g.quantile(0.98), 60)
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw={"width_ratios": [1.1, 1]})
ax = axs[0]
fe = res.fe_params; cov = res.cov_params().loc[fe.index, fe.index]
for s, ncf, col, lab in ((1, 3, SHORT, "Short chain (PFBA, n$_{CF}$ = 3)"), (0, 7, LONG, "Long chain (PFOA, n$_{CF}$ = 7)")):
    X = pd.DataFrame({"Intercept": 1.0, "n_CF": ncf, "head_sulfonate": 0, "is_short": s,
                      "log_bet": h1.log_bet.median(), "is_short:log_bet": s * h1.log_bet.median(),
                      "v_micro_cm3_g": grid, "is_short:v_micro_cm3_g": s * grid,
                      "log_ce_mid": h1.log_ce_mid.median()})[fe.index]
    mu = X.values @ fe.values
    se = np.sqrt(np.einsum("ij,jk,ik->i", X.values, cov.values, X.values))
    ax.fill_between(grid, mu - 1.96 * se, mu + 1.96 * se, color=col, alpha=0.15, lw=0)
    ax.plot(grid, mu, color=col, lw=1.6, label=lab)
    NUM[f"h1_pred_{'short' if s else 'long'}"] = dict(at_low=round(mu[0], 2), at_high=round(mu[-1], 2),
                                                      v_low=round(grid[0], 3), v_high=round(grid[-1], 3))
rug = h1.v_micro_cm3_g
ax.plot(rug[h1.is_short == 1], np.full((h1.is_short == 1).sum(), ax.get_ylim()[0] if False else 1.55), "|",
        color=SHORT, ms=5, alpha=0.5)
ax.set_xlabel("Micropore volume (cm$^3$ g$^{-1}$)"); ax.set_ylabel("Predicted log Kd (L kg$^{-1}$)")
ax.legend(frameon=False, loc="upper left", fontsize=6.6)
panel(ax, "a")
rows = []
for s in sorted(h1[h1.is_short == 1].study_id.unique()):
    for lab, f in (("joint", f_joint), ("volume", f_vol)):
        r = fit(h1[h1.study_id != s], f)
        c = r.conf_int().loc["is_short:v_micro_cm3_g"]
        rows.append(dict(left_out=s, model=lab, coef=r.params["is_short:v_micro_cm3_g"], lo=c[0], hi=c[1],
                         p=r.pvalues["is_short:v_micro_cm3_g"]))
lo = pd.DataFrame(rows)
lo.to_csv(OUT / "h1_leave_one_study_out.csv", index=False)
full_v = fit(h1, f_vol)
NUM["h1_volume_full"] = dict(coef=round(full_v.params["is_short:v_micro_cm3_g"], 3),
                             lo=round(full_v.conf_int().loc["is_short:v_micro_cm3_g", 0], 3),
                             hi=round(full_v.conf_int().loc["is_short:v_micro_cm3_g", 1], 3),
                             p=float(full_v.pvalues["is_short:v_micro_cm3_g"]))
NUM["h1_loso"] = {mdl: dict(min=round(g.coef.min(), 2), max=round(g.coef.max(), 2), n_p_gt_05=int((g.p > 0.05).sum()),
                            worst=g.sort_values("p").iloc[-1][["left_out", "p"]].to_dict())
                  for mdl, g in lo.groupby("model")}
ax = axs[1]
j = lo[lo.model == "joint"].sort_values("coef").reset_index(drop=True)
yy = np.arange(len(j))
ax.errorbar(j.coef, yy, xerr=[j.coef - j.lo, j.hi - j.coef], fmt="o", ms=3.2, color=SHORT, ecolor="#9cc3ee",
            elinewidth=0.9, capsize=0)
ax.axvline(res.params["is_short:v_micro_cm3_g"], color=INK, lw=0.8, ls="--")
ax.axvline(0, color=INK2, lw=0.6)
st = pd.read_excel(ROOT / "data/final/PFAS_biochar_dataset_v1.0.xlsx", "studies").set_index("study_id")
ax.set_yticks(yy); ax.set_yticklabels([f"{st.loc[i, 'first_author']} {st.loc[i, 'year']}" for i in j.left_out], fontsize=6.0)
ax.set_xlabel("Short-chain × micropore-volume coefficient\n(joint model; study left out on y axis)")
ax.text(res.params["is_short:v_micro_cm3_g"] + 0.04, len(j) - 0.6, "all 17 studies", fontsize=6.2, color=INK)
panel(ax, "b")
fig.tight_layout(w_pad=1.5)
save(fig, "Figure_5")

(OUT / "numbers.json").write_text(json.dumps(NUM, indent=1, default=float))
print(json.dumps({k: NUM[k] for k in ["h1_rows", "h1_volume_full", "h1_loso"]}, indent=1, default=float))
print({k: NUM["h1_joint"][k] for k in ["is_short:v_micro_cm3_g", "is_short:log_bet", "log_bet", "v_micro_cm3_g"]})
print(NUM["h1_pred_short"], NUM["h1_pred_long"], NUM["coverage_all"])
