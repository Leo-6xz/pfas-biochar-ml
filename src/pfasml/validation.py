"""Model zoo, generalisation-oriented CV schemes, nested tuning, conformal intervals and
applicability domain."""
from __future__ import annotations

import warnings
from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import ExtraTreesRegressor, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold, KFold, LeaveOneGroupOut, RandomizedSearchCV
from sklearn.neighbors import NearestNeighbors
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR

warnings.filterwarnings("ignore", category=UserWarning)


# ----------------------------------------------------------------------------- models
def _linear(model):
    return Pipeline([("imp", SimpleImputer(strategy="median", add_indicator=True)),
                     ("sc", StandardScaler()), ("model", model)])


def model_zoo(seed: int = 0, include=("dummy", "ridge", "rf", "et", "xgb", "lgbm")) -> dict:
    zoo = {}
    if "dummy" in include:
        zoo["dummy"] = (DummyRegressor(), {})
    if "ridge" in include:
        zoo["ridge"] = (_linear(Ridge()), {"model__alpha": np.logspace(-2, 3, 20)})
    if "svr" in include:
        zoo["svr"] = (_linear(SVR()), {"model__C": np.logspace(-1, 2, 10), "model__epsilon": [0.05, 0.1, 0.2],
                                       "model__gamma": ["scale", 0.01, 0.05]})
    if "rf" in include:
        zoo["rf"] = (RandomForestRegressor(n_estimators=300, random_state=seed, n_jobs=-1),
                     {"min_samples_leaf": [1, 3, 5, 10], "max_features": [0.3, 0.5, 0.8, 1.0]})
    if "et" in include:
        zoo["et"] = (ExtraTreesRegressor(n_estimators=300, random_state=seed, n_jobs=-1),
                     {"min_samples_leaf": [1, 3, 5, 10], "max_features": [0.3, 0.5, 0.8, 1.0]})
    if "xgb" in include:
        from xgboost import XGBRegressor
        zoo["xgb"] = (XGBRegressor(n_estimators=400, random_state=seed, n_jobs=2, tree_method="hist", verbosity=0),
                      {"max_depth": [2, 3, 4, 6], "learning_rate": [0.03, 0.05, 0.1], "subsample": [0.7, 0.9],
                       "colsample_bytree": [0.5, 0.8], "min_child_weight": [1, 5, 10], "reg_lambda": [1, 5, 10]})
    if "lgbm" in include:
        from lightgbm import LGBMRegressor
        zoo["lgbm"] = (LGBMRegressor(n_estimators=400, random_state=seed, verbose=-1, n_jobs=2),
                       {"num_leaves": [7, 15, 31], "learning_rate": [0.03, 0.05, 0.1], "min_child_samples": [5, 10, 20],
                        "subsample": [0.7, 0.9], "subsample_freq": [1], "colsample_bytree": [0.5, 0.8],
                        "reg_lambda": [0, 1, 5]})
    return zoo


def _fit(est, X, y, w):
    key = "model__sample_weight" if isinstance(est, Pipeline) else "sample_weight"
    try:
        return est.fit(X, y, **{key: w})
    except TypeError:
        return est.fit(X, y)


# ----------------------------------------------------------------------------- CV schemes
def cv_schemes(df: pd.DataFrame, which=("random", "group_study", "lopo", "lomo", "temporal"),
               n_splits=5, min_test=10, temporal_cut: int | None = None, seed=0):
    """Yield (scheme, fold_label, train_idx, test_idx) over positional indices of df."""
    idx = np.arange(len(df))
    if "random" in which:
        for k, (tr, te) in enumerate(KFold(n_splits, shuffle=True, random_state=seed).split(idx)):
            yield "random", f"fold{k}", tr, te
    if "group_study" in which:
        g = df["study_id"].values
        for k, (tr, te) in enumerate(GroupKFold(min(n_splits, len(set(g)))).split(idx, groups=g)):
            yield "group_study", f"fold{k}", tr, te
    if "group_adsorbent" in which:
        g = df["adsorbent_uid"].values
        for k, (tr, te) in enumerate(GroupKFold(min(n_splits, len(set(g)))).split(idx, groups=g)):
            yield "group_adsorbent", f"fold{k}", tr, te
    if "lopo" in which:
        g = df["pfas"].values
        for tr, te in LeaveOneGroupOut().split(idx, groups=g):
            if len(te) >= min_test:
                yield "lopo", str(g[te[0]]), tr, te
    if "lomo" in which:
        g = df["modification_class"].fillna("none").values
        for tr, te in LeaveOneGroupOut().split(idx, groups=g):
            if g[te[0]] != "none" and len(te) >= min_test:
                yield "lomo", str(g[te[0]]), tr, te
    if "temporal" in which:
        yrs = df["year"].astype(float)
        cut = temporal_cut or int(np.nanquantile(yrs, 0.75))
        tr, te = idx[yrs <= cut], idx[yrs > cut]
        if len(te) >= min_test:
            yield "temporal", f"train<={cut}", tr, te


# ----------------------------------------------------------------------------- AD + conformal
class ApplicabilityDomain:
    def __init__(self, k=5, q=0.95):
        self.k, self.q = k, q

    def fit(self, X):
        self.imp = SimpleImputer(strategy="median").fit(X)
        self.sc = StandardScaler().fit(self.imp.transform(X))
        Z = self.sc.transform(self.imp.transform(X))
        Z = np.nan_to_num(Z)
        self.nn = NearestNeighbors(n_neighbors=min(self.k + 1, len(Z))).fit(Z)
        d, _ = self.nn.kneighbors(Z)
        self.thr = np.quantile(d[:, 1:].mean(axis=1), self.q)
        return self

    def score(self, X):
        Z = np.nan_to_num(self.sc.transform(self.imp.transform(X)))
        d, _ = self.nn.kneighbors(Z, n_neighbors=self.k)
        return d.mean(axis=1)

    def inside(self, X):
        return self.score(X) <= self.thr


def group_conformal_halfwidth(est, X, y, w, groups, alpha=0.1, n_splits=5):
    """Half-width from group-CV out-of-fold absolute residuals (CV+-style, symmetric)."""
    res = np.full(len(y), np.nan)
    gkf = GroupKFold(min(n_splits, len(np.unique(groups))))
    for tr, te in gkf.split(X, y, groups):
        m = _fit(clone(est), X.iloc[tr], y[tr], w[tr])
        res[te] = np.abs(y[te] - m.predict(X.iloc[te]))
    n = np.isfinite(res).sum()
    level = min(1.0, np.ceil((n + 1) * (1 - alpha)) / n)
    return float(np.nanquantile(res, level))


# ----------------------------------------------------------------------------- main loop
@dataclass
class CVConfig:
    target: str = "log_kd_ref0"
    n_iter: int = 8
    inner_splits: int = 4
    alpha: float = 0.1
    conformal: bool = True
    seed: int = 0


def _metrics(y, p):
    r = y - p
    ss = ((y - y.mean()) ** 2).sum()
    return dict(n=len(y), r2=1 - (r @ r) / ss if ss > 0 and len(y) > 1 else np.nan,
                rmse=float(np.sqrt(np.mean(r ** 2))), mae=float(np.mean(np.abs(r))))


def run_cv(df: pd.DataFrame, features: list[str], models: dict, schemes, cfg: CVConfig,
           weights: np.ndarray | None = None, log=print):
    """Returns (metrics DataFrame, out-of-fold predictions DataFrame)."""
    X = df[features].astype(float)
    y = df[cfg.target].values.astype(float)
    w = np.ones(len(y)) if weights is None else np.asarray(weights)
    groups = df["study_id"].values
    rows, preds = [], []
    for scheme, fold, tr, te in schemes:
        ad = ApplicabilityDomain().fit(X.iloc[tr])
        in_ad = ad.inside(X.iloc[te])
        for name, (est, grid) in models.items():
            est_ = clone(est)
            if grid and cfg.n_iter > 0 and len(np.unique(groups[tr])) >= cfg.inner_splits:
                search = RandomizedSearchCV(est_, grid, n_iter=cfg.n_iter, cv=GroupKFold(cfg.inner_splits),
                                            scoring="neg_root_mean_squared_error", random_state=cfg.seed, n_jobs=1)
                key = "model__sample_weight" if isinstance(est_, Pipeline) else "sample_weight"
                try:
                    search.fit(X.iloc[tr], y[tr], groups=groups[tr], **{key: w[tr]})
                except TypeError:
                    search.fit(X.iloc[tr], y[tr], groups=groups[tr])
                best = clone(est).set_params(**search.best_params_)
            else:
                best = clone(est)
            m = _fit(best, X.iloc[tr], y[tr], w[tr])
            p = m.predict(X.iloc[te])
            hw = np.nan
            if cfg.conformal and name != "dummy":
                hw = group_conformal_halfwidth(best, X.iloc[tr], y[tr], w[tr], groups[tr], cfg.alpha)
            rec = dict(scheme=scheme, fold=fold, model=name, **_metrics(y[te], p))
            if np.isfinite(hw):
                rec["pi_coverage"] = float(np.mean(np.abs(y[te] - p) <= hw))
                rec["pi_halfwidth"] = hw
            rec["frac_in_ad"] = float(in_ad.mean())
            rows.append(rec)
            preds.append(pd.DataFrame(dict(scheme=scheme, fold=fold, model=name, row=te, y=y[te], pred=p,
                                           in_ad=in_ad, halfwidth=hw,
                                           is_short=df["is_short"].values[te], study_id=groups[te],
                                           pfas=df["pfas"].values[te])))
        log(f"  {scheme:<12} {fold:<22} n_test={len(te):>4}  " +
            "  ".join(f"{r['model']}={r['rmse']:.3f}" for r in rows[-len(models):]))
    return pd.DataFrame(rows), pd.concat(preds, ignore_index=True)


def summarise(preds: pd.DataFrame) -> pd.DataFrame:
    """Pooled out-of-fold metrics per scheme x model, overall and by chain class."""
    out = []
    for (s, m), g in preds.groupby(["scheme", "model"]):
        for subset, gg in (("all", g), ("short", g[g.is_short == 1]), ("long", g[g.is_short == 0]),
                           ("in_AD", g[g.in_ad]), ("out_AD", g[~g.in_ad])):
            if len(gg) < 3:
                continue
            rec = dict(scheme=s, model=m, subset=subset, **_metrics(gg.y.values, gg.pred.values))
            if gg.halfwidth.notna().any():
                rec["pi_coverage"] = float(np.mean(np.abs(gg.y - gg.pred) <= gg.halfwidth))
            out.append(rec)
    return pd.DataFrame(out)
