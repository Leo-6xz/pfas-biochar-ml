"""Unit harmonisation and derivation of the primary response, log10 Kd at a fixed Ce.

Standard internal units
    concentration  umol/L      (or ug/L when basis='mass')
    sorbed amount  umol/g      (or ug/g)
    Kd             L/kg

Response derivation, in order of preference, per experiment:
    1. isotherm_fit      Freundlich fitted here to >= MIN_POINTS equilibrium points
    2. isotherm_reported Freundlich / Langmuir / linear parameters reported in the paper
    3. single_point      Kd = qe/Ce at one Ce, projected to the reference Ce with a pooled
                         Freundlich exponent (flagged; excluded in a sensitivity analysis)
Each derived value carries `kd_method`, `kd_extrapolated` and `kd_se_log` so that weighting
and sensitivity analyses are possible.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

MIN_POINTS = 3
MIN_CE_SPAN = 3.0        # max(Ce)/min(Ce) needed to fit an exponent
EXTRAP_FACTOR = 3.0      # allowed extrapolation beyond the fitted Ce range
SINGLE_POINT_MAX_DECADES = 1.5  # max |log10(Ce_ref / Ce_point)| for projecting a single point
REMOVAL_CENSOR = 99.5    # removal (%) above which Ce is treated as censored

_MASS_C = {"ng/L": 1e-3, "ug/L": 1.0, "mg/L": 1e3}          # -> ug/L
_MOL_C = {"nmol/L": 1e-3, "umol/L": 1.0, "mmol/L": 1e3}      # -> umol/L
_MASS_Q = {"ng/g": 1e-3, "ug/g": 1.0, "mg/g": 1e3, "ug/kg": 1e-3, "mg/kg": 1.0}  # -> ug/g
_MOL_Q = {"umol/g": 1.0, "mmol/g": 1e3}                      # -> umol/g


def conc_factor(unit: str, mw: float, basis: str = "molar") -> float:
    """Multiply a concentration in `unit` by this to obtain the standard unit."""
    if basis == "molar":
        if unit in _MOL_C:
            return _MOL_C[unit]
        if unit in _MASS_C:
            return _MASS_C[unit] / mw          # ug/L / (g/mol) = umol/L
    else:
        if unit in _MASS_C:
            return _MASS_C[unit]
        if unit in _MOL_C:
            return _MOL_C[unit] * mw
    raise ValueError(f"unknown concentration unit '{unit}'")


def q_factor(unit: str, mw: float, basis: str = "molar") -> float:
    if basis == "molar":
        if unit in _MOL_Q:
            return _MOL_Q[unit]
        if unit in _MASS_Q:
            return _MASS_Q[unit] / mw
    else:
        if unit in _MASS_Q:
            return _MASS_Q[unit]
        if unit in _MOL_Q:
            return _MOL_Q[unit] * mw
    raise ValueError(f"unknown sorbed-amount unit '{unit}'")


# ----------------------------------------------------------------------------- points
def standardise_points(points: pd.DataFrame, experiments: pd.DataFrame, pfas_ref: pd.DataFrame,
                       basis: str = "molar") -> pd.DataFrame:
    """Return points with ce_std, qe_std, kd_L_kg and flags; fills gaps by mass balance."""
    mwmap = pfas_ref.set_index("pfas")["mw_g_mol"]
    pts = points.rename(columns={"dose_g_L": "point_dose_g_L"}) if "dose_g_L" in points else points
    p = pts.merge(experiments[["experiment_id", "pfas", "conc_unit", "dose_g_L", "equilibrium_reached"]],
                  on="experiment_id", how="left")
    if "point_dose_g_L" in p:  # dose-series isotherms: per-point dose overrides the experiment dose
        p["dose_g_L"] = pd.to_numeric(p["point_dose_g_L"], errors="coerce").fillna(pd.to_numeric(p["dose_g_L"], errors="coerce"))
    p["mw"] = p["pfas"].map(mwmap)
    if p["mw"].isna().any():
        missing = p.loc[p["mw"].isna(), "pfas"].unique().tolist()
        raise ValueError(f"PFAS not in descriptor table: {missing}")
    fc = np.array([conc_factor(u, m, basis) for u, m in zip(p["conc_unit"], p["mw"])])
    c0 = pd.to_numeric(p["c0"], errors="coerce") * fc
    ce = pd.to_numeric(p["ce"], errors="coerce") * fc
    fq = np.array([q_factor(u, m, basis) if isinstance(u, str) else np.nan
                   for u, m in zip(p["qe_unit"], p["mw"])])
    qe = pd.to_numeric(p["qe"], errors="coerce") * fq
    rem = pd.to_numeric(p["removal_pct"], errors="coerce")
    dose = pd.to_numeric(p["dose_g_L"], errors="coerce")

    filled = pd.Series("", index=p.index)
    m = ce.isna() & c0.notna() & rem.notna()
    ce[m] = c0[m] * (1 - rem[m] / 100); filled[m] += "ce_from_removal;"
    m = ce.isna() & c0.notna() & qe.notna() & dose.notna()
    ce[m] = c0[m] - qe[m] * dose[m]; filled[m] += "ce_from_massbalance;"
    m = qe.isna() & c0.notna() & ce.notna() & dose.notna()
    qe[m] = (c0[m] - ce[m]) / dose[m]; filled[m] += "qe_from_massbalance;"
    m = rem.isna() & c0.notna() & ce.notna()
    rem[m] = 100 * (1 - ce[m] / c0[m])

    p["c0_std"], p["ce_std"], p["qe_std"], p["removal_std"] = c0, ce, qe, rem
    p["derived"] = filled
    below = p.get("below_loq", pd.Series(False, index=p.index)).fillna(False).astype(bool)
    # removal-derived Ce is unreliable near 100 % removal; a measured Ce above LOQ is kept
    from_removal = filled.str.contains("ce_from_removal")
    p["censored"] = below | (from_removal & (rem > REMOVAL_CENSOR)) | (ce <= 0)
    qual = p.get("value_qualifier", pd.Series("exact", index=p.index)).fillna("exact")
    p["bounded"] = qual.isin(["upper_bound", "lower_bound"])
    ok = (ce > 0) & (qe > 0) & ~p["censored"] & ~p["bounded"]
    p["kd_L_kg"] = np.where(ok, qe / ce * 1000.0, np.nan)
    p["usable_equilibrium"] = ok & p["equilibrium_reached"].fillna(False).astype(bool)
    return p


# ----------------------------------------------------------------------------- isotherms
def fit_freundlich(ce: np.ndarray, qe: np.ndarray) -> dict | None:
    ce, qe = np.asarray(ce, float), np.asarray(qe, float)
    m = (ce > 0) & (qe > 0)
    ce, qe = ce[m], qe[m]
    if len(ce) < MIN_POINTS or ce.max() / ce.min() < MIN_CE_SPAN:
        return None
    x, y = np.log10(ce), np.log10(qe)
    X = np.column_stack([np.ones_like(x), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    dof = max(len(x) - 2, 1)
    s2 = resid @ resid / dof
    cov = s2 * np.linalg.inv(X.T @ X)
    ss_tot = ((y - y.mean()) ** 2).sum()
    return dict(log_KF=beta[0], nF=beta[1], cov=cov, r2=1 - (resid @ resid) / ss_tot if ss_tot > 0 else np.nan,
                n_points=len(x), ce_min=ce.min(), ce_max=ce.max())


def _logkd_from_freundlich(log_KF, nF, cov, ce_ref):
    """log10 Kd (L/kg) at ce_ref; q in std/g, ce in std/L."""
    lc = np.log10(ce_ref)
    logkd = log_KF + (nF - 1) * lc + 3.0
    se = np.nan
    if cov is not None:
        g = np.array([1.0, lc])
        se = float(np.sqrt(g @ cov @ g))
    return logkd, se


def derive_kd(experiments: pd.DataFrame, points_std: pd.DataFrame, isotherms: pd.DataFrame,
              pfas_ref: pd.DataFrame, ce_refs=(0.005, 0.5), basis: str = "molar",
              pooled_nF: dict | None = None) -> pd.DataFrame:
    """One row per experiment with log Kd at each reference Ce (standard units)."""
    mwmap = pfas_ref.set_index("pfas")["mw_g_mol"]
    chain = pfas_ref.set_index("pfas")["chain_class_oecd"]
    iso = isotherms.set_index("experiment_id") if len(isotherms) else pd.DataFrame()
    out = []
    fitted_n = []
    eq = points_std[points_std["usable_equilibrium"].astype(bool)]
    groups = dict(tuple(eq.groupby("experiment_id")))

    for _, e in experiments.iterrows():
        eid = e["experiment_id"]
        rec = dict(experiment_id=eid, kd_method=None, nF=np.nan, ce_fit_min=np.nan, ce_fit_max=np.nan,
                   n_points=0, fit_r2=np.nan)
        res = None
        g = groups.get(eid)
        if g is not None:
            res = fit_freundlich(g["ce_std"].values, g["qe_std"].values)
        if res is not None and not (0.05 < res["nF"] < 1.5 and (np.isnan(res["r2"]) or res["r2"] >= 0.5)):
            rec["fit_rejected"] = f"nF={res['nF']:.2f}, r2={res['r2']:.2f}"
            res = None  # implausible exponent or poor fit -> fall back to reported params / single point
        if res is not None:
            rec.update(kd_method="isotherm_fit", nF=res["nF"], ce_fit_min=res["ce_min"],
                       ce_fit_max=res["ce_max"], n_points=res["n_points"], fit_r2=res["r2"])
            fitted_n.append((chain.get(e["pfas"]), res["nF"]))
            params = (res["log_KF"], res["nF"], res["cov"])
        elif eid in iso.index:
            r = iso.loc[eid]
            if isinstance(r, pd.DataFrame):
                r = r.iloc[0]
            mwv = mwmap[e["pfas"]]
            params = None
            if r["model"] == "freundlich" and pd.notna(r["freundlich_KF"]):
                expo = float(r["freundlich_exponent"])
                nF = 1 / expo if r["freundlich_convention"] == "n_in_1_over_n" else expo
                if not 0.05 < nF < 1.5:
                    rec["fit_rejected"] = f"reported nF={nF:.2f} outside 0.05-1.5"
                    out.append(rec)
                    continue
                aq = q_factor(r["KF_q_unit"], mwv, basis)
                ac = conc_factor(r["KF_c_unit"], mwv, basis)
                log_KF = np.log10(float(r["freundlich_KF"]) * aq) - nF * np.log10(ac)
                params = (log_KF, nF, None)
                fitted_n.append((chain.get(e["pfas"]), nF))
                rec.update(kd_method="isotherm_reported", nF=nF, fit_r2=r.get("r2", np.nan))
            elif r["model"] == "langmuir" and pd.notna(r["langmuir_qmax"]):
                aq = q_factor(r["KF_q_unit"], mwv, basis)
                ac = conc_factor(r["KF_c_unit"], mwv, basis)
                qmax, KL = float(r["langmuir_qmax"]) * aq, float(r["langmuir_KL"]) / ac
                rec.update(kd_method="isotherm_reported_langmuir", fit_r2=r.get("r2", np.nan),
                           lang_qmax=qmax, lang_KL=KL)
                for i, cr in enumerate(ce_refs):
                    rec[f"log_kd_ref{i}"] = np.log10(qmax * KL / (1 + KL * cr) * 1000)
                    rec[f"log_kd_ref{i}_se"] = np.nan
                params = "done"
            elif r["model"] == "linear" and pd.notna(r["linear_Kd_L_kg"]):
                rec.update(kd_method="isotherm_reported_linear", nF=1.0)
                for i, _ in enumerate(ce_refs):
                    rec[f"log_kd_ref{i}"] = np.log10(float(r["linear_Kd_L_kg"]))
                    rec[f"log_kd_ref{i}_se"] = np.nan
                params = "done"
            if pd.notna(r.get("ce_min", np.nan)) and pd.notna(r.get("ce_max", np.nan)):
                ac = conc_factor(r["KF_c_unit"], mwv, basis)
                rec["ce_fit_min"], rec["ce_fit_max"] = float(r["ce_min"]) * ac, float(r["ce_max"]) * ac
        else:
            params = None

        if isinstance(params, tuple):
            for i, cr in enumerate(ce_refs):
                lk, se = _logkd_from_freundlich(*params, cr)
                rec[f"log_kd_ref{i}"], rec[f"log_kd_ref{i}_se"] = lk, se
        elif params is None and g is not None and len(g):
            # single point (or too few points): keep point Kd at its own Ce; project later
            gg = g.sort_values("ce_std")
            mid = gg.iloc[len(gg) // 2]
            rec.update(kd_method="single_point", n_points=len(gg),
                       ce_fit_min=mid["ce_std"], ce_fit_max=mid["ce_std"],
                       log_kd_point=np.log10(mid["kd_L_kg"]), ce_point=mid["ce_std"])
        out.append(rec)

    kd = pd.DataFrame(out)
    # pooled exponent by chain class for projection of single points
    fn = pd.DataFrame(fitted_n, columns=["chain", "nF"])
    if pooled_nF is None:
        pooled_nF = fn.groupby("chain")["nF"].median().to_dict() if len(fn) else {}
    default_n = float(fn["nF"].median()) if len(fn) else 0.7
    sp = kd["kd_method"] == "single_point"
    if sp.any():
        ch = kd.loc[sp, "experiment_id"].map(experiments.set_index("experiment_id")["pfas"]).map(chain)
        nvals = ch.map(pooled_nF).fillna(default_n).astype(float)
        nsd = float(fn["nF"].std()) if len(fn) > 2 else 0.2
        for i, cr in enumerate(ce_refs):
            dl = np.log10(cr) - np.log10(kd.loc[sp, "ce_point"].astype(float))
            kd.loc[sp, f"log_kd_ref{i}"] = kd.loc[sp, "log_kd_point"] + (nvals - 1) * dl
            kd.loc[sp, f"log_kd_ref{i}_se"] = np.abs(dl) * nsd
    for i, cr in enumerate(ce_refs):
        col = f"log_kd_ref{i}"
        if col not in kd:
            kd[col] = np.nan
        lo = kd["ce_fit_min"] / EXTRAP_FACTOR
        hi = kd["ce_fit_max"] * EXTRAP_FACTOR
        extrap = ~((cr >= lo) & (cr <= hi))
        if sp.any():
            dec = np.abs(np.log10(cr) - np.log10(kd.loc[sp, "ce_point"].astype(float)))
            extrap[sp] = dec > SINGLE_POINT_MAX_DECADES
        kd[f"{col}_extrapolated"] = extrap
    # In-range target: log Kd at the geometric midpoint of each experiment's own Ce range (never extrapolated).
    lo, hi = kd["ce_fit_min"].astype(float), kd["ce_fit_max"].astype(float)
    mid = np.sqrt(lo * hi)
    kd["log_ce_mid"] = np.log10(mid)
    nF_used = kd["nF"].astype(float)
    lk0 = kd["log_kd_ref0"].astype(float)
    proj = lk0 + (nF_used.fillna(1.0) - 1) * (np.log10(mid) - np.log10(ce_refs[0]))
    sp_mask = kd["kd_method"].eq("single_point")
    kd["log_kd_mid"] = np.where(sp_mask, kd.get("log_kd_point", np.nan), proj)
    # Langmuir: evaluate the reported isotherm at the mid Ce itself (a power-law projection from the reference Ce
    # with nF = 1 would return Kd at the reference concentration instead).
    if "lang_qmax" in kd:
        lm = kd["kd_method"].eq("isotherm_reported_langmuir") & mid.notna()
        q, K = kd.loc[lm, "lang_qmax"].astype(float), kd.loc[lm, "lang_KL"].astype(float)
        kd.loc[lm, "log_kd_mid"] = np.log10(q * K / (1 + K * mid[lm]) * 1000)
    kd.loc[kd["kd_method"].isna() | mid.isna(), ["log_kd_mid", "log_ce_mid"]] = np.nan
    kd.attrs["ce_refs"] = ce_refs
    kd.attrs["basis"] = basis
    kd.attrs["pooled_nF"] = pooled_nF
    return kd
