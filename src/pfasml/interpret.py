"""Interpretation that is robust to correlated descriptors.

* grouped permutation importance computed on held-out study folds (not on training data)
* grouped |SHAP| (sum over the columns of a block)
* SHAP interaction values between chain class and material / water descriptors
* accumulated local effects (ALE), optionally stratified by chain class
* stability of importances across folds and seeds
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.model_selection import GroupKFold

from .validation import _fit


def grouped_permutation_importance(est, df, features, blocks, target, weights=None,
                                   n_splits=5, n_repeats=5, seed=0, subset_mask=None):
    """ΔRMSE on held-out study folds when all columns of a block are permuted jointly.

    subset_mask: optional boolean array; importance evaluated only on those test rows
    (e.g. short-chain rows) while the model is trained on all rows.
    """
    rng = np.random.default_rng(seed)
    X = df[features].astype(float).reset_index(drop=True)
    y = df[target].values.astype(float)
    w = np.ones(len(y)) if weights is None else np.asarray(weights)
    g = df["study_id"].values
    out = []
    for k, (tr, te) in enumerate(GroupKFold(min(n_splits, len(set(g)))).split(X, y, g)):
        if subset_mask is not None:
            te = te[np.asarray(subset_mask)[te]]
            if len(te) < 5:
                continue
        m = _fit(clone(est), X.iloc[tr], y[tr], w[tr])
        Xte = X.iloc[te].copy()
        base = np.sqrt(np.mean((y[te] - m.predict(Xte)) ** 2))
        for b, cols in blocks.items():
            cols = [c for c in cols if c in features]
            if not cols:
                continue
            for r in range(n_repeats):
                Xp = Xte.copy()
                perm = rng.permutation(len(Xp))
                Xp[cols] = Xp[cols].values[perm]
                rm = np.sqrt(np.mean((y[te] - m.predict(Xp)) ** 2))
                out.append(dict(fold=k, repeat=r, block=b, delta_rmse=rm - base))
    res = pd.DataFrame(out)
    return res.groupby("block")["delta_rmse"].agg(["mean", "std", "count"]).sort_values("mean", ascending=False), res


def shap_values(model, X):
    import shap
    expl = shap.TreeExplainer(model)
    return expl.shap_values(X), expl


def grouped_shap(sv: np.ndarray, features, blocks) -> pd.DataFrame:
    f = list(features)
    rows = {}
    for b, cols in blocks.items():
        ix = [f.index(c) for c in cols if c in f]
        if ix:
            rows[b] = np.abs(sv[:, ix].sum(axis=1))
    d = pd.DataFrame(rows)
    return d.mean().sort_values(ascending=False).rename("mean_abs_grouped_shap").to_frame()


def shap_interactions_with(model, X, feature: str, top: int = 10) -> pd.DataFrame:
    """Mean |SHAP interaction| between `feature` and every other feature (XGBoost / LightGBM / RF)."""
    import shap
    iv = shap.TreeExplainer(model).shap_interaction_values(X)
    j = list(X.columns).index(feature)
    s = pd.Series(np.abs(iv[:, j, :]).mean(axis=0), index=X.columns).drop(feature)
    return s.sort_values(ascending=False).head(top).rename(f"mean_abs_interaction_with_{feature}").to_frame()


def ale_1d(model, X: pd.DataFrame, feature: str, bins: int = 10, mask=None) -> pd.DataFrame:
    """First-order ALE (Apley & Zhu 2020). Rows with NaN in `feature` are skipped."""
    Xs = X if mask is None else X[np.asarray(mask)]
    xv = Xs[feature]
    ok = xv.notna()
    Xs, xv = Xs[ok], xv[ok]
    if len(xv) < 10:
        return pd.DataFrame(columns=["x", "ale", "n"])
    edges = np.unique(np.quantile(xv, np.linspace(0, 1, bins + 1)))
    if len(edges) < 3:
        return pd.DataFrame(columns=["x", "ale", "n"])
    idx = np.clip(np.searchsorted(edges, xv, side="right") - 1, 0, len(edges) - 2)
    effects, counts = [], []
    for k in range(len(edges) - 1):
        sel = idx == k
        if not sel.any():
            effects.append(0.0); counts.append(0); continue
        lo, hi = Xs[sel].copy(), Xs[sel].copy()
        lo[feature], hi[feature] = edges[k], edges[k + 1]
        effects.append(float(np.mean(model.predict(hi) - model.predict(lo))))
        counts.append(int(sel.sum()))
    ale = np.concatenate([[0], np.cumsum(effects)])
    centers = ale[:-1] + np.diff(ale) / 2
    ale = ale - np.average(centers, weights=np.maximum(counts, 1e-9))
    return pd.DataFrame(dict(x=edges, ale=ale, n=[0] + counts))


def importance_stability(est, df, features, blocks, target, weights=None, seeds=(0, 1, 2), **kw):
    """Grouped permutation importance repeated over seeds -> mean, sd and mean rank per block."""
    tabs = []
    for s in seeds:
        e = clone(est)
        if "random_state" in e.get_params():
            e.set_params(random_state=s)
        summ, _ = grouped_permutation_importance(e, df, features, blocks, target, weights, seed=s, **kw)
        summ = summ.assign(seed=s, rank=summ["mean"].rank(ascending=False))
        tabs.append(summ.reset_index())
    t = pd.concat(tabs)
    return t.groupby("block").agg(mean=("mean", "mean"), sd_across_seeds=("mean", "std"),
                                  mean_rank=("rank", "mean")).sort_values("mean_rank")
