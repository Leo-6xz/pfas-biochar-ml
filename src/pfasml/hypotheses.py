"""Confirmatory statistics for the WP4 hypotheses.

Two complementary designs:

1. Mixed-effects models on complete-case subsets
       log Kd ~ fixed effects + short x property + (1 | study)
   One model per hypothesis, fitted only on rows that report the property.

2. Within-study chain-length sensitivity
   For each condition set (same adsorbent, same water chemistry, >= 2 PFAS with the same head
   group), the slope beta_CF = d log Kd / d n_CF is estimated. Lab-specific bias cancels.
   beta_CF is then meta-regressed on material and water descriptors. A material that
   'compensates' for weak hydrophobic interaction shows a SMALLER beta_CF, i.e. short chains
   lose less relative to long chains.
"""
from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")

HYPOTHESES = {
    "H1_micropore_vs_bet": dict(
        question="Does micropore volume explain adsorption better than BET area, especially for short chains?",
        needs=["log_bet", "micro_frac", "v_micro_cm3_g"],
        models={"bet": "{y} ~ n_CF + head_sulfonate + is_short + log_bet + is_short:log_bet",
                "micro_frac": "{y} ~ n_CF + head_sulfonate + is_short + micro_frac + is_short:micro_frac",
                "micro_volume": "{y} ~ n_CF + head_sulfonate + is_short + v_micro_cm3_g + is_short:v_micro_cm3_g",
                "bet_plus_micro_frac": "{y} ~ n_CF + head_sulfonate + is_short + log_bet + is_short:log_bet"
                                       " + micro_frac + is_short:micro_frac"}),
    "H2_charge_short_vs_long": dict(
        question="Is surface charge (pH - pHpzc) more influential for short than for long chains?",
        needs=["delta_ph_pzc"],
        models={"main": "{y} ~ n_CF + head_sulfonate + is_short + delta_ph_pzc + is_short:delta_ph_pzc"}),
    "H3_divalent_cations": dict(
        question="Do Ca2+/Mg2+ increase adsorption beyond ionic-strength screening?",
        needs=["divalent_mM", "ionic_strength_mM"],
        models={"screening_only": "{y} ~ n_CF + head_sulfonate + is_short + np.log1p(ionic_strength_mM)",
                "plus_divalent": "{y} ~ n_CF + head_sulfonate + is_short + np.log1p(ionic_strength_mM) + np.log1p(divalent_mM)"
                                 " + is_short:np.log1p(divalent_mM)"}),
    "H4_modification": dict(
        question="Which modification classes raise short-chain log Kd relative to pristine biochar?",
        needs=["modification_class"],
        models={"main": "{y} ~ n_CF + head_sulfonate + C(modification_class, Treatment('none'))"},
        subset="short"),
}


def _mixed(formula, data, reml=True):
    md = smf.mixedlm(formula, data, groups=data["study_id"])
    try:
        return md.fit(reml=reml, method="lbfgs")
    except Exception:
        return md.fit(reml=reml)


def run_hypotheses(df: pd.DataFrame, y: str = "log_kd_ref0", min_rows=30, min_studies=5, extra: str = "") -> dict:
    results = {}
    for hid, h in HYPOTHESES.items():
        d = df.dropna(subset=[y] + h["needs"] + (["log_ce_mid"] if extra else [])).copy()
        if h.get("subset") == "short":
            d = d[d.is_short == 1]
        n, ns = len(d), d.study_id.nunique()
        entry = dict(question=h["question"], n_rows=n, n_studies=ns, models={})
        if n < min_rows or ns < min_studies:
            entry["status"] = f"insufficient data (n={n}, studies={ns})"
            results[hid] = entry
            continue
        for mname, f in h["models"].items():
            form = f.format(y=y) + extra
            try:
                fit_ml = _mixed(form, d, reml=False)
                fit = _mixed(form, d, reml=True)
                coefs = pd.DataFrame(dict(coef=fit.fe_params, se=fit.bse_fe,
                                          p=fit.pvalues.reindex(fit.fe_params.index)))
                ci = fit.conf_int().reindex(fit.fe_params.index)
                coefs["ci_low"], coefs["ci_high"] = ci[0], ci[1]
                re_var = float(fit.cov_re.iloc[0, 0])
                entry["models"][mname] = dict(formula=form, aic_ml=float(fit_ml.aic), coefs=coefs,
                                              study_var=re_var, resid_var=float(fit.scale),
                                              icc_study=re_var / (re_var + fit.scale))
            except Exception as ex:  # noqa: BLE001
                entry["models"][mname] = dict(formula=form, error=str(ex))
        entry["status"] = "ok"
        results[hid] = entry
    return results


def hypotheses_table(results: dict) -> pd.DataFrame:
    rows = []
    for hid, e in results.items():
        if e.get("status") != "ok":
            rows.append(dict(hypothesis=hid, model="", term="", status=e.get("status"),
                             n_rows=e["n_rows"], n_studies=e["n_studies"]))
            continue
        for m, r in e["models"].items():
            if "coefs" not in r:
                rows.append(dict(hypothesis=hid, model=m, status=r.get("error")))
                continue
            for term, c in r["coefs"].iterrows():
                rows.append(dict(hypothesis=hid, model=m, term=term, coef=c.coef, se=c.se, p=c.p,
                                 ci_low=c.ci_low, ci_high=c.ci_high, aic_ml=r["aic_ml"],
                                 icc_study=r["icc_study"], n_rows=e["n_rows"], n_studies=e["n_studies"],
                                 status="ok"))
    t = pd.DataFrame(rows)
    # Holm correction across the pre-registered primary terms of H1-H3
    primary = {("H1_micropore_vs_bet", "bet_plus_micro_frac", "is_short:micro_frac"),
               ("H2_charge_short_vs_long", "main", "is_short:delta_ph_pzc"),
               ("H3_divalent_cations", "plus_divalent", "np.log1p(divalent_mM)")}
    if len(t) and "term" in t:
        mask = [(h, m, tm) in primary for h, m, tm in zip(t.hypothesis, t.model, t.term)]
        t["primary_term"] = mask
        p = t.loc[mask, "p"].astype(float)
        if len(p):
            order = p.sort_values().index
            m = len(p)
            adj = pd.Series([min(1.0, (m - i) * p[ix]) for i, ix in enumerate(order)], index=order).cummax()
            t.loc[adj.index, "p_holm"] = adj
    return t


# ----------------------------------------------------------------------------- within-study
def chain_sensitivity(df: pd.DataFrame, y: str = "log_kd_ref0", min_pfas: int = 2) -> pd.DataFrame:
    """beta_CF per (condition_set_id, head group)."""
    d = df.dropna(subset=[y, "condition_set_id", "n_CF"])
    rows = []
    for (cs, head), g in d.groupby(["condition_set_id", "head_group"]):
        g = g.groupby("pfas").agg({y: "mean", "n_CF": "first"}).reset_index()
        if g.pfas.nunique() < min_pfas or g.n_CF.nunique() < 2:
            continue
        b = np.polyfit(g.n_CF, g[y], 1)[0]
        rows.append(dict(condition_set_id=cs, head_group=head, beta_cf=b, n_pfas=len(g),
                         ncf_min=g.n_CF.min(), ncf_max=g.n_CF.max()))
    out = pd.DataFrame(rows)
    if out.empty:
        return out
    ctx_cols = ["study_id", "adsorbent_id", "micro_frac", "v_micro_cm3_g", "log_bet", "delta_ph_pzc",
                "ph", "divalent_mM", "ionic_strength_mM", "doc_mg_L", "modification_class",
                "o_c_molar", "pyrolysis_temp_C"]
    ctx = df.drop_duplicates("condition_set_id").set_index("condition_set_id")[[c for c in ctx_cols if c in df]]
    return out.join(ctx, on="condition_set_id")


def meta_regress_sensitivity(cs: pd.DataFrame, predictors=("micro_frac", "delta_ph_pzc", "divalent_mM"),
                             min_rows=15) -> pd.DataFrame:
    """OLS of beta_CF on each predictor (one at a time) with study-clustered SEs."""
    rows = []
    for p in predictors:
        d = cs.dropna(subset=["beta_cf", p])
        if len(d) < min_rows or d.study_id.nunique() < 4:
            rows.append(dict(predictor=p, n=len(d), status="insufficient"))
            continue
        fit = smf.ols(f"beta_cf ~ {p} + C(head_group)", d).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(d.study_id)[0]})
        ci = fit.conf_int().loc[p]
        rows.append(dict(predictor=p, n=len(d), n_studies=d.study_id.nunique(), slope=fit.params[p],
                         se=fit.bse[p], p=fit.pvalues[p], ci_low=ci[0], ci_high=ci[1], status="ok"))
    return pd.DataFrame(rows)
