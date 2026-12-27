"""Merge the linked tables into one modelling frame and build mechanism-motivated features."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import schema

ION_CHARGE = {"na_mM": 1, "k_mM": 1, "ca_mM": 2, "mg_mM": 2, "cl_mM": -1, "so4_mM": -2,
              "hco3_mM": -1, "no3_mM": -1}

# Feature blocks used for grouped importance. Every model feature must belong to one block.
BLOCKS = {
    "pfas_molecular": ["n_CF", "head_sulfonate", "mw_g_mol", "is_ether"],
    "porosity": ["log_bet", "v_total_cm3_g", "v_micro_cm3_g", "micro_frac", "pore_diam_avg_nm",
                 "frac_pores_lt_2nm"],
    "surface_chemistry": ["o_c_molar", "h_c_molar", "on_c_molar", "ash_wt_pct", "N_wt_pct"],
    "surface_charge": ["ph_pzc", "delta_ph_pzc", "zeta_mV"],
    "water_chemistry": ["ph", "ionic_strength_mM", "divalent_mM", "doc_mg_L", "matrix_natural",
                        "is_mixture", "n_pfas_in_mixture"],
    "process": ["temp_C", "log_dose", "contact_time_h", "log_ce_mid"],
    "preparation": ["pyrolysis_temp_C", "activated", "is_activated_carbon"],
    "modification": [],  # filled with one-hot columns at build time
}


def _molar(wt, aw):
    return pd.to_numeric(wt, errors="coerce") / aw


def build_frame(tables: dict[str, pd.DataFrame], kd: pd.DataFrame, pfas_ref: pd.DataFrame) -> pd.DataFrame:
    e = tables["experiments"].copy()
    a = tables["adsorbents"].copy()
    s = tables["studies"][["study_id", "year", "q_equilibrium_verified", "q_analytical", "q_controls",
                           "q_characterisation", "q_replication"]].copy()
    df = (e.merge(a.drop(columns=["study_id", "notes"], errors="ignore"), on="adsorbent_id", how="left")
            .merge(s, on="study_id", how="left")
            .merge(pfas_ref, on="pfas", how="left")
            .merge(kd, on="experiment_id", how="left"))

    num = [c.name for t in ("experiments", "adsorbents") for c in schema.TABLES[t] if c.dtype == "float"]
    for c in num:
        if c in df:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    # --- background water: deionized with blank ions means zero, not missing
    di = df["matrix"].eq("deionized")
    for c in list(ION_CHARGE) + ["doc_mg_L"]:
        df.loc[di & df[c].isna(), c] = 0.0
    ions = df[list(ION_CHARGE)]
    computed_I = 0.5 * sum(ions[c].fillna(0) * z ** 2 for c, z in ION_CHARGE.items())
    any_ion = ions.notna().any(axis=1)
    df["ionic_strength_computed"] = df["ionic_strength_mM"].isna() & any_ion
    df["ionic_strength_mM"] = df["ionic_strength_mM"].fillna(computed_I.where(any_ion))
    df["divalent_mM"] = df["ca_mM"].fillna(0) + df["mg_mM"].fillna(0)
    df.loc[df["ca_mM"].isna() & df["mg_mM"].isna(), "divalent_mM"] = np.nan

    # --- PFAS
    df["head_sulfonate"] = df["head_group"].eq("sulfonate").astype(float)
    df["is_ether"] = df["family"].isin(["ether_PFCA", "ether_PFSA"]).astype(float)
    df["is_short"] = df["chain_class_oecd"].eq("short").astype(int)

    # --- material
    df["log_bet"] = np.log10(df["bet_m2_g"].clip(lower=0.1))
    df["micro_frac"] = (df["v_micro_cm3_g"] / df["v_total_cm3_g"]).clip(0, 1)
    C, H, O, N = (_molar(df["C_wt_pct"], 12.011), _molar(df["H_wt_pct"], 1.008),
                  _molar(df["O_wt_pct"], 15.999), _molar(df["N_wt_pct"], 14.007))
    df["o_c_molar"], df["h_c_molar"], df["on_c_molar"] = O / C, H / C, (O + N) / C
    df["delta_ph_pzc"] = df["ph"] - df["ph_pzc"]
    df["activated"] = (~df["activation"].isin(["none", np.nan, None])).astype(float)
    df.loc[df["activation"].isna(), "activated"] = np.nan
    df["is_composite_or_modified"] = df["adsorbent_class"].isin(["modified_biochar", "biochar_composite"]).astype(float)

    # --- water / process
    df["matrix_natural"] = (~df["matrix"].isin(["deionized", "synthetic_background"])).astype(float)
    df["is_mixture"] = df["system"].eq("mixture").astype(float)
    df["n_pfas_in_mixture"] = pd.to_numeric(df["n_pfas_in_mixture"], errors="coerce")
    df.loc[df["is_mixture"].eq(0) & df["n_pfas_in_mixture"].isna(), "n_pfas_in_mixture"] = 1
    df["log_dose"] = np.log10(df["dose_g_L"].clip(lower=1e-4))

    mod = pd.get_dummies(df["modification_class"].fillna("none"), prefix="mod", dtype=float)
    df = pd.concat([df, mod], axis=1)
    df["quality_score"] = df[["q_equilibrium_verified", "q_analytical", "q_controls",
                              "q_characterisation", "q_replication"]].apply(pd.to_numeric, errors="coerce").sum(axis=1, min_count=1)
    # material identity across studies is unknown; adsorbent_id is unique per study
    df["adsorbent_uid"] = df["adsorbent_id"]
    return df


def feature_blocks(df: pd.DataFrame) -> dict[str, list[str]]:
    blocks = {k: [c for c in v if c in df.columns] for k, v in BLOCKS.items()}
    blocks["modification"] = [c for c in df.columns if c.startswith("mod_") and c != "mod_none"]
    return {k: v for k, v in blocks.items() if v}


def feature_list(df: pd.DataFrame, exclude_blocks=()) -> list[str]:
    return [c for b, cols in feature_blocks(df).items() if b not in exclude_blocks for c in cols]


def study_weights(df: pd.DataFrame, se_col: str | None = None, tau: float = 0.3) -> np.ndarray:
    """Down-weight studies that contribute many rows; optionally inverse-variance weight."""
    n = df.groupby("study_id")["study_id"].transform("size").astype(float)
    w = 1.0 / n
    if se_col and se_col in df:
        se = df[se_col].fillna(df[se_col].median() if df[se_col].notna().any() else 0)
        w = w / (se ** 2 + tau ** 2)
    return (w / w.mean()).values
