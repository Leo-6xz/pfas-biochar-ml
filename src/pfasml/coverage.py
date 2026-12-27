"""Coverage matrix for the pilot go/no-go decision."""
from __future__ import annotations

import pandas as pd

from . import schema

# Variables each WP4 hypothesis needs (derived names refer to features.build_frame output)
DECISION_VARS = {
    "response: log Kd at ref Ce": ["log_kd_primary"],
    "H1 micropore vs BET": ["bet_m2_g", "v_micro_cm3_g", "v_total_cm3_g"],
    "H2 surface charge": ["ph", "ph_pzc"],
    "H3 divalent cations": ["ca_mM", "mg_mM", "ionic_strength_mM"],
    "H3b DOC": ["doc_mg_L"],
    "H4 modification": ["modification_class"],
    "within-study contrasts": ["condition_set_id"],
}


def coverage_matrix(frame: pd.DataFrame) -> pd.DataFrame:
    """% non-missing for every schema/derived variable, overall and by chain class."""
    cols = [c.name for t in ("adsorbents", "experiments") for c in schema.TABLES[t]
            if c.priority in ("core", "hypothesis")]
    cols += ["log_kd_primary", "micro_frac", "delta_ph_pzc", "o_c_molar", "divalent_mM"]
    cols = [c for c in dict.fromkeys(cols) if c in frame]
    out = pd.DataFrame(index=cols)
    out["pct_all"] = frame[cols].notna().mean() * 100
    for cls in ("short", "long"):
        sub = frame[frame["chain_class_oecd"] == cls]
        out[f"pct_{cls}"] = sub[cols].notna().mean() * 100 if len(sub) else float("nan")
    out["n_studies_reporting"] = [frame.loc[frame[c].notna(), "study_id"].nunique() for c in cols]
    return out.round(1)


def decision_summary(frame: pd.DataFrame, min_rows=100, min_studies=8) -> pd.DataFrame:
    """For each hypothesis: complete-case rows/studies (short-chain only) and a go/no-go flag."""
    rows = []
    short = frame[frame["chain_class_oecd"] == "short"]
    for h, vars_ in DECISION_VARS.items():
        need = [v for v in vars_ if v in frame] + (["log_kd_primary"] if "log_kd_primary" not in vars_ else [])
        cc_all = frame.dropna(subset=need)
        cc_short = short.dropna(subset=need)
        rows.append(dict(analysis=h, rows_all=len(cc_all), rows_short=len(cc_short),
                         studies_short=cc_short.study_id.nunique(),
                         go=(len(cc_short) >= min_rows and cc_short.study_id.nunique() >= min_studies)))
    return pd.DataFrame(rows)


def overview(frame: pd.DataFrame) -> pd.DataFrame:
    g = frame.groupby("pfas").agg(rows=("experiment_id", "size"), studies=("study_id", "nunique"),
                                  adsorbents=("adsorbent_id", "nunique"),
                                  kd_available=("log_kd_primary", lambda s: s.notna().sum()))
    return g.sort_values("rows", ascending=False)
