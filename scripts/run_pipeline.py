#!/usr/bin/env python3
"""End-to-end pipeline.

    python scripts/run_pipeline.py --data data/raw/extraction.xlsx --out outputs/run1
    python scripts/run_pipeline.py --synthetic --out outputs/synthetic_check

Steps: validate -> harmonise -> log Kd at fixed Ce -> features -> coverage/go-no-go ->
CV under 5 schemes -> interpretation -> hypothesis tests -> figures + report.md
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pfasml import coverage, features, figures, harmonize, hypotheses, interpret, io, schema, synthetic, validation  # noqa: E402
from pfasml.pfas import descriptor_table  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="extraction .xlsx or folder of CSVs")
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--out", default="outputs/run")
    ap.add_argument("--basis", default="molar", choices=["molar", "mass"])
    ap.add_argument("--ce-refs", default="0.2,0.005",
                    help="reference Ce in umol/L (molar) or ug/L (mass); first one is the primary target")
    ap.add_argument("--primary-ref", type=int, default=0, help="index into --ce-refs used as the target")
    ap.add_argument("--target", default="ref", choices=["ref", "mid"],
                    help="ref: log Kd at a fixed reference Ce; mid: log Kd at the midpoint of each experiment's own Ce "
                         "range with log Ce as a feature (no extrapolation)")
    ap.add_argument("--models", default="dummy,ridge,rf,xgb,lgbm")
    ap.add_argument("--schemes", default="random,group_study,lopo,lomo,temporal")
    ap.add_argument("--final-model", default="xgb")
    ap.add_argument("--n-iter", type=int, default=8)
    ap.add_argument("--allow-extrapolated", action="store_true")
    ap.add_argument("--exclude-single-point", action="store_true", help="sensitivity analysis")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--scope", default="biochar", choices=["biochar", "all"],
                    help="biochar: biochar-family sorbents from biochar-scope studies only; all: also activated carbon "
                         "and other reference sorbents (widened-scope sensitivity analysis)")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    log_lines = []

    def log(msg=""):
        print(msg, flush=True); log_lines.append(str(msg))

    # 1 ---------------------------------------------------------------- load + validate
    pfas_ref = descriptor_table()
    truth = None
    if a.synthetic:
        tabs, truth = synthetic.make(seed=a.seed + 7)
        io.write_tables(tabs, out / "synthetic_input")
        tabs = io.read_tables(out / "synthetic_input")
    else:
        tabs = io.read_tables(a.data)
    probs = schema.validate(tabs)
    (out / "validation_problems.txt").write_text("\n".join(probs) or "none")
    log(f"[1] tables: " + ", ".join(f"{k}={len(v)}" for k, v in tabs.items()) + f" | schema problems: {len(probs)}")
    inc = tabs["studies"]
    if "screen_decision" in inc:
        ok = inc.screen_decision.eq("include")
        if a.scope == "biochar" and "scope" in inc:
            ok &= inc["scope"].fillna("biochar").eq("biochar")
        keep = set(inc.loc[ok, "study_id"])
        for t in ("studies", "adsorbents", "experiments"):
            tabs[t] = tabs[t][tabs[t].study_id.isin(keep)]
        eids = set(tabs["experiments"].experiment_id)
        for t in ("isotherms", "points"):
            tabs[t] = tabs[t][tabs[t].experiment_id.isin(eids)]

    # 2 ---------------------------------------------------------------- harmonise
    refs = tuple(float(x) for x in a.ce_refs.split(","))
    pts = harmonize.standardise_points(tabs["points"], tabs["experiments"], pfas_ref, a.basis)
    kd = harmonize.derive_kd(tabs["experiments"], pts, tabs["isotherms"], pfas_ref, refs, a.basis)
    log(f"[2] Kd derivation methods: {kd.kd_method.value_counts(dropna=False).to_dict()}")
    log(f"    pooled Freundlich exponent by chain class: "
        f"{ {k: round(v, 3) for k, v in kd.attrs['pooled_nF'].items()} }")
    pts.to_csv(out / "points_standardised.csv", index=False)

    frame = features.build_frame(tabs, kd, pfas_ref)
    BIOCHAR = ["pristine_biochar", "activated_biochar", "modified_biochar", "biochar_composite"]
    if a.scope == "biochar":
        frame = frame[frame.adsorbent_class.isin(BIOCHAR)].reset_index(drop=True)
    else:
        frame["is_activated_carbon"] = frame.adsorbent_class.eq("activated_carbon_ref").astype(float)
    log(f"    scope={a.scope}: {len(frame)} experiments in {frame.study_id.nunique()} studies")
    pr = a.primary_ref
    if a.target == "mid":
        frame["log_kd_primary"] = frame["log_kd_mid"]
    else:
        frame["log_kd_primary"] = frame[f"log_kd_ref{pr}"].where(~frame[f"log_kd_ref{pr}_extrapolated"].astype(bool))
    frame.to_csv(out / "model_frame.csv", index=False)
    if truth is not None:
        # synthetic truth is defined at Ce = 0.005 umol/L
        if 0.005 not in refs:
            raise SystemExit("--synthetic needs 0.005 among --ce-refs")
        k = refs.index(0.005)
        chk = frame.merge(truth, on="experiment_id")
        chk = chk[~chk[f"log_kd_ref{k}_extrapolated"].astype(bool)]
        for m, g in chk.groupby("kd_method"):
            err = g[f"log_kd_ref{k}"] - g.true_log_kd
            log(f"    [synthetic check] {m:<20} n={len(g):>4} bias={err.mean():+.3f} sd={err.std():.3f}")

    # 3 ---------------------------------------------------------------- coverage
    cov = coverage.coverage_matrix(frame); cov.to_csv(out / "coverage_matrix.csv")
    dec = coverage.decision_summary(frame); dec.to_csv(out / "go_no_go.csv", index=False)
    coverage.overview(frame).to_csv(out / "pfas_overview.csv")
    log("[3] go/no-go (short-chain complete cases):")
    log(dec.to_string(index=False))

    # 4 ---------------------------------------------------------------- modelling set
    for i, r in enumerate(refs):
        ok = frame[f"log_kd_ref{i}"].notna() & ~frame[f"log_kd_ref{i}_extrapolated"].astype(bool)
        log(f"    ref{i} Ce={r}: {int(ok.sum())} non-extrapolated rows "
            f"({int((ok & frame.is_short.eq(1)).sum())} short-chain)")
    target = "log_kd_mid" if a.target == "mid" else f"log_kd_ref{a.primary_ref}"
    d = frame[frame[target].notna() & frame.equilibrium_reached.fillna(False).astype(bool)].copy()
    if a.target == "ref" and not a.allow_extrapolated:
        d = d[~d[f"{target}_extrapolated"].astype(bool)]
    if a.exclude_single_point:
        d = d[d.kd_method != "single_point"]
    d = d.reset_index(drop=True)
    feats = features.feature_list(d)
    feats = [f for f in feats if d[f].notna().any() and d[f].nunique() > 1]
    if a.target == "ref":
        feats = [f for f in feats if f != "log_ce_mid"]
    blocks = {b: [c for c in cols if c in feats] for b, cols in features.feature_blocks(d).items()}
    blocks = {b: c for b, c in blocks.items() if c}
    w = features.study_weights(d, se_col=f"{target}_se")
    log(f"[4] modelling rows={len(d)}  studies={d.study_id.nunique()}  short={int(d.is_short.sum())}  "
        f"features={len(feats)}")
    json.dump(dict(features=feats, blocks=blocks), open(out / "features.json", "w"), indent=1)

    # 5 ---------------------------------------------------------------- CV
    zoo = validation.model_zoo(a.seed, include=tuple(a.models.split(",")))
    cfg = validation.CVConfig(target=target, n_iter=a.n_iter, seed=a.seed)
    log("[5] cross-validation (RMSE per fold)")
    fold_metrics, preds = validation.run_cv(
        d, feats, zoo, validation.cv_schemes(d, which=tuple(a.schemes.split(",")), seed=a.seed), cfg, w, log)
    fold_metrics.to_csv(out / "cv_fold_metrics.csv", index=False)
    preds.to_csv(out / "cv_predictions.csv", index=False)
    summ = validation.summarise(preds); summ.to_csv(out / "cv_summary.csv", index=False)
    piv = summ[summ.subset == "all"].pivot(index="model", columns="scheme", values="rmse").round(3)
    log("    pooled RMSE (all rows):\n" + piv.to_string())
    piv_s = summ[summ.subset == "short"].pivot(index="model", columns="scheme", values="rmse").round(3)
    log("    pooled RMSE (short-chain rows):\n" + piv_s.to_string())

    # 6 ---------------------------------------------------------------- interpretation
    est, _ = zoo[a.final_model]
    # tune once on all data with group CV, then explain
    from sklearn.model_selection import GroupKFold, RandomizedSearchCV
    X = d[feats].astype(float); y = d[target].values
    grid = zoo[a.final_model][1]
    if grid:
        srch = RandomizedSearchCV(est, grid, n_iter=a.n_iter, cv=GroupKFold(4), random_state=a.seed,
                                  scoring="neg_root_mean_squared_error")
        try:
            srch.fit(X, y, groups=d.study_id, sample_weight=w)
        except TypeError:
            srch.fit(X, y, groups=d.study_id)
        est = est.set_params(**srch.best_params_)
        json.dump({k: (v if not isinstance(v, np.generic) else v.item()) for k, v in srch.best_params_.items()},
                  open(out / "final_model_params.json", "w"), indent=1)
    final = validation._fit(est, X, y, w)

    imp_short, _ = interpret.grouped_permutation_importance(est, d, feats, blocks, target, w,
                                                            subset_mask=d.is_short.eq(1).values, seed=a.seed)
    imp_long, _ = interpret.grouped_permutation_importance(est, d, feats, blocks, target, w,
                                                           subset_mask=d.is_short.eq(0).values, seed=a.seed)
    imp_short.to_csv(out / "importance_blocks_short.csv"); imp_long.to_csv(out / "importance_blocks_long.csv")
    stab = interpret.importance_stability(est, d, feats, blocks, target, w, seeds=(0, 1, 2), n_repeats=3)
    stab.to_csv(out / "importance_stability.csv")
    log("[6] grouped permutation importance (ΔRMSE, held-out studies)")
    log(pd.concat([imp_short["mean"].rename("short"), imp_long["mean"].rename("long")], axis=1).round(3).to_string())

    try:
        sv, _ = interpret.shap_values(final, X)
        gs = interpret.grouped_shap(sv, feats, blocks); gs.to_csv(out / "shap_grouped.csv")
        np.save(out / "shap_values.npy", sv)
        if "n_CF" in feats:
            inter = interpret.shap_interactions_with(final, X, "n_CF")
            inter.to_csv(out / "shap_interactions_with_nCF.csv")
            log("    top SHAP interactions with n_CF:\n" + inter.round(4).to_string())
    except Exception as ex:  # noqa: BLE001
        log(f"    SHAP skipped: {ex}")

    ale = {}
    for f in ("micro_frac", "delta_ph_pzc", "divalent_mM"):
        if f in feats:
            ale[f] = {cls: interpret.ale_1d(final, X, f, mask=d.is_short.eq(1 if cls == "short" else 0).values)
                      for cls in ("short", "long")}
            for cls, t in ale[f].items():
                t.to_csv(out / f"ale_{f}_{cls}.csv", index=False)

    # 7 ---------------------------------------------------------------- hypotheses
    res = hypotheses.run_hypotheses(d, target, extra=" + log_ce_mid" if a.target == "mid" else "")
    ht = hypotheses.hypotheses_table(res); ht.to_csv(out / "hypotheses_mixed_models.csv", index=False)
    cs = hypotheses.chain_sensitivity(d, target); cs.to_csv(out / "chain_sensitivity.csv", index=False)
    mr = hypotheses.meta_regress_sensitivity(cs) if len(cs) else pd.DataFrame()
    mr.to_csv(out / "chain_sensitivity_meta_regression.csv", index=False)
    log("[7] mixed models - key interaction terms")
    if len(ht) and "term" in ht:
        key = ht[ht.term.astype(str).str.contains("is_short|divalent|modification", regex=True, na=False)]
        log(key[["hypothesis", "model", "term", "coef", "ci_low", "ci_high", "p", "aic_ml"]].round(4).to_string(index=False))
    log(f"    within-study chain sensitivity: {len(cs)} condition sets")
    if len(mr):
        log(mr.round(4).to_string(index=False))

    # 8 ---------------------------------------------------------------- figures
    fig_dir = out / "figures"
    if a.synthetic:
        figures.WATERMARK = "SYNTHETIC DATA - pipeline test, not results"
    figures.parity(preds, a.final_model, fig_dir)
    figures.block_importance(imp_short, imp_long, fig_dir)
    if ale:
        figures.ale_panels(ale, fig_dir)
    figures.inflation(summ, fig_dir)
    log(f"[8] done in {time.time() - t0:.0f}s -> {out}")
    (out / "run_log.txt").write_text("\n".join(log_lines))


if __name__ == "__main__":
    main()
