"""Static manuscript figures (PNG + PDF). Short chains = slot 1 blue, long = slot 2 orange."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

SHORT, LONG = "#257de0", "#f47230"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
    "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "savefig.dpi": 300, "savefig.bbox": "tight",
})


WATERMARK = ""  # set to e.g. "SYNTHETIC DATA - pipeline test" so the figure itself carries it


def _save(fig, out: Path, name: str):
    if WATERMARK:
        fig.text(0.99, 0.005, WATERMARK, ha="right", va="bottom", fontsize=8, color="#c0392b", fontweight="bold")
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.png")
    fig.savefig(out / f"{name}.pdf")
    plt.close(fig)


def parity(preds: pd.DataFrame, model: str, out: Path, schemes=("random", "group_study")):
    fig, axes = plt.subplots(1, len(schemes), figsize=(3.2 * len(schemes), 3.1), sharex=True, sharey=True)
    axes = np.atleast_1d(axes)
    lo = preds[["y", "pred"]].min().min(); hi = preds[["y", "pred"]].max().max()
    for ax, s in zip(axes, schemes):
        g = preds[(preds.scheme == s) & (preds.model == model)]
        for cls, col, lab in ((1, SHORT, "short-chain"), (0, LONG, "long-chain")):
            gg = g[g.is_short == cls]
            ax.scatter(gg.y, gg.pred, s=10, c=col, alpha=0.6, edgecolors="white", linewidths=0.4, label=lab)
        ax.plot([lo, hi], [lo, hi], color=INK2, lw=1, ls="--")
        r = g.y - g.pred
        rmse = np.sqrt(np.mean(r ** 2)); r2 = 1 - (r ** 2).sum() / ((g.y - g.y.mean()) ** 2).sum()
        ax.set_title(f"{s.replace('_', ' ')}\nRMSE {rmse:.2f}, R² {r2:.2f}", fontsize=9, color=INK)
        ax.set_xlabel("observed log Kd (L/kg)")
    axes[0].set_ylabel("predicted log Kd (L/kg)")
    axes[0].legend(loc="upper left", fontsize=8)
    _save(fig, out, f"parity_{model}")


def block_importance(short_imp: pd.DataFrame, long_imp: pd.DataFrame, out: Path):
    blocks = sorted(set(short_imp.index) | set(long_imp.index),
                    key=lambda b: -short_imp["mean"].get(b, 0))
    y = np.arange(len(blocks))
    fig, ax = plt.subplots(figsize=(5.2, 0.35 * len(blocks) + 1))
    for off, imp, col, lab in ((-0.18, short_imp, SHORT, "evaluated on short-chain rows"),
                               (0.18, long_imp, LONG, "evaluated on long-chain rows")):
        m = [imp["mean"].get(b, 0) for b in blocks]
        e = [imp["std"].get(b, 0) for b in blocks]
        ax.barh(y + off, m, height=0.34, color=col, xerr=e, error_kw=dict(ecolor=INK2, lw=0.8), label=lab)
    ax.set_yticks(y, [b.replace("_", " ") for b in blocks])
    ax.invert_yaxis()
    ax.axvline(0, color=INK2, lw=0.8)
    ax.set_xlabel("ΔRMSE when block permuted (held-out studies)")
    ax.legend(loc="lower right", fontsize=8)
    _save(fig, out, "block_importance_short_vs_long")


def ale_panels(ales: dict, out: Path):
    feats = list(ales)
    fig, axes = plt.subplots(1, len(feats), figsize=(3.0 * len(feats), 2.8), sharey=True)
    axes = np.atleast_1d(axes)
    for ax, f in zip(axes, feats):
        for cls, col, lab in (("short", SHORT, "short-chain"), ("long", LONG, "long-chain")):
            a = ales[f].get(cls)
            if a is not None and len(a):
                ax.plot(a.x, a.ale, color=col, lw=2, marker="o", ms=3, label=lab)
        ax.set_xlabel(f.replace("_", " "))
        ax.axhline(0, color=INK2, lw=0.8)
    axes[0].set_ylabel("ALE on log Kd")
    axes[0].legend(fontsize=8)
    _save(fig, out, "ale_short_vs_long")


def inflation(summary: pd.DataFrame, out: Path):
    s = summary[(summary.subset == "all")].pivot(index="model", columns="scheme", values="rmse")
    # three schemes max so the categorical colours stay distinguishable; the rest go in the table
    order = [c for c in ("random", "group_study", "lopo") if c in s]
    s = s[order].sort_values("group_study" if "group_study" in order else order[0])
    fig, ax = plt.subplots(figsize=(5.2, 0.4 * len(s) + 1))
    for i, sch in enumerate(order):
        ax.scatter(s[sch], np.arange(len(s)), s=40, label=sch.replace("_", " "),
                   color=["#257de0", "#f47230", "#00b894"][i],
                   edgecolors="white", linewidths=0.8, zorder=3)
    ax.set_yticks(np.arange(len(s)), s.index)
    ax.set_xlabel("pooled out-of-fold RMSE (log Kd)")
    ax.legend(fontsize=7, loc="lower right")
    _save(fig, out, "rmse_by_validation_scheme")
