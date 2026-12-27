"""Synthetic literature with KNOWN effects, written in the extraction schema.

Used only to test that the pipeline (unit conversion -> isotherm fitting -> modelling ->
hypothesis tests) recovers what was planted. Never mix with real data.

Planted truth for log10 Kd (L/kg) at Ce = 0.005 umol/L:
    2.0 + 0.40 n_CF + 0.30 sulfonate + 0.50 log10(BET)
    + micro_frac * (0.30 + 1.50 short)               # micropores matter more for short chains
    - delta_pH * (0.10 + 0.15 short)                 # charge matters more for short chains
    + 0.30 log1p(Ca+Mg mM)                           # divalent bridging/screening
    - 0.06 DOC                                       # competition
    + modification effect (amine +0.9 on short / +0.4 on long, Fe +0.4, surfactant +0.6)
    + study random effect N(0, 0.30) + noise N(0, 0.15)
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .pfas import descriptor_table

TRUTH = dict(micro_short=1.5, micro_long=0.3, dph_short=-0.25, dph_long=-0.10, divalent=0.30)
_MOD_EFFECT = {"none": (0, 0), "amine_or_quaternary_ammonium": (0.9, 0.4), "metal_oxide_fe": (0.4, 0.4),
               "cationic_surfactant": (0.6, 0.3)}


def make(n_studies=60, seed=7):
    rng = np.random.default_rng(seed)
    ref = descriptor_table().set_index("pfas")
    pfas_pool = ["PFBA", "PFPeA", "PFHxA", "PFHpA", "PFOA", "PFNA", "PFBS", "PFHxS", "PFOS"]
    studies, ads, exps, isos, pts = [], [], [], [], []
    e_counter = 0
    for s in range(n_studies):
        sid = f"S{s + 1:03d}"
        year = int(rng.integers(2014, 2027))
        studies.append(dict(study_id=sid, doi=f"10.0000/synthetic.{s}", first_author=f"Author{s}", year=year,
                            screen_decision="include", extractor="SYN",
                            q_equilibrium_verified=rng.integers(0, 3), q_analytical=rng.integers(1, 3),
                            q_controls=rng.integers(0, 3), q_characterisation=rng.integers(0, 3),
                            q_replication=rng.integers(0, 3)))
        u_study = rng.normal(0, 0.30)
        rep_micro, rep_pzc, rep_elem = rng.random() < 0.55, rng.random() < 0.7, rng.random() < 0.6
        rep_zeta = rng.random() < 0.3
        n_ads = int(rng.integers(1, 4))
        pf = rng.choice(pfas_pool, size=int(rng.integers(2, 6)), replace=False)
        conc_unit = rng.choice(["ug/L", "mg/L"])
        q_unit = "mg/g" if conc_unit == "mg/L" else "ug/g"
        for a in range(n_ads):
            aid = f"{sid}_A{a + 1}"
            mod = rng.choice(list(_MOD_EFFECT), p=[0.55, 0.15, 0.2, 0.1])
            T = float(rng.choice([400, 500, 600, 700, 800, 900]))
            bet = float(10 ** rng.uniform(0.8, 3.0))
            vtot = bet * rng.uniform(0.0006, 0.0012)
            mf = float(np.clip(rng.beta(2, 2.5) + (T - 600) / 2000, 0.02, 0.95))
            pzc = float(np.clip(rng.normal(7.5 if mod == "none" else 8.8, 1.2), 2.5, 11))
            C = rng.uniform(55, 90); O = rng.uniform(3, 30)
            ads.append(dict(adsorbent_id=aid, study_id=sid, name_in_paper=f"BC{a}",
                            adsorbent_class="pristine_biochar" if mod == "none" else "modified_biochar",
                            feedstock_class=rng.choice(["wood", "crop_residue", "sewage_sludge"]),
                            pyrolysis_temp_C=T, activation=rng.choice(["none", "none", "physical_steam"]),
                            modification_class=mod, bet_m2_g=bet, v_total_cm3_g=vtot,
                            v_micro_cm3_g=vtot * mf if rep_micro else np.nan,
                            pore_diam_avg_nm=rng.uniform(1.5, 8),
                            ph_pzc=pzc if rep_pzc else np.nan, zeta_mV=rng.normal(-15, 10) if rep_zeta else np.nan,
                            zeta_at_pH=7.0 if rep_zeta else np.nan,
                            C_wt_pct=C if rep_elem else np.nan, O_wt_pct=O if rep_elem else np.nan,
                            H_wt_pct=rng.uniform(1, 4) if rep_elem else np.nan,
                            N_wt_pct=rng.uniform(0.2, 3) if rep_elem else np.nan,
                            ash_wt_pct=rng.uniform(2, 40) if rep_elem else np.nan))
            n_cond = int(rng.integers(1, 3))
            for c in range(n_cond):
                matrix = rng.choice(["deionized", "synthetic_background", "groundwater"], p=[0.55, 0.3, 0.15])
                ph = float(rng.uniform(4, 9))
                ca = mg = na = cl = doc = 0.0
                if matrix != "deionized":
                    ca, mg = rng.uniform(0, 3), rng.uniform(0, 1.5)
                    na = rng.uniform(0, 10); cl = na + 2 * ca + 2 * mg; doc = rng.uniform(0, 8)
                csid = f"{aid}_C{c + 1}"
                for p in pf:
                    e_counter += 1
                    eid = f"{sid}_E{e_counter:04d}"
                    d = ref.loc[p]
                    short = d.chain_class_oecd == "short"
                    me = _MOD_EFFECT[mod][0 if short else 1]
                    dph = ph - pzc
                    logkd = (2.0 + 0.40 * d.n_CF + 0.30 * (d.head_group == "sulfonate") + 0.5 * np.log10(bet)
                             + mf * (TRUTH["micro_short"] if short else TRUTH["micro_long"])
                             + dph * (TRUTH["dph_short"] if short else TRUTH["dph_long"])
                             + TRUTH["divalent"] * np.log1p(ca + mg) - 0.06 * doc + me
                             + u_study + rng.normal(0, 0.15))
                    nF = float(np.clip(rng.normal(0.7, 0.1), 0.4, 1.0))
                    dose = float(rng.choice([0.1, 0.2, 0.5, 1.0]))
                    mw = d.mw_g_mol
                    exps.append(dict(experiment_id=eid, study_id=sid, adsorbent_id=aid, pfas=p,
                                     condition_set_id=csid, system="single_solute", matrix=matrix, ph=ph,
                                     temp_C=25.0, na_mM=na if matrix != "deionized" else np.nan,
                                     ca_mM=ca if matrix != "deionized" else np.nan,
                                     mg_mM=mg if matrix != "deionized" else np.nan,
                                     cl_mM=cl if matrix != "deionized" else np.nan,
                                     doc_mg_L=doc if matrix != "deionized" else np.nan,
                                     dose_g_L=dose, contact_time_h=48.0, equilibrium_reached=True,
                                     conc_unit=conc_unit))
                    # equilibrium points in umol/L, converted to reported units
                    mode = rng.choice(["points", "params", "single"], p=[0.6, 0.15, 0.25])
                    fc = 1 / (mw) if conc_unit == "ug/L" else 1e3 / mw     # unit -> umol/L
                    fq = 1 / (mw) if q_unit == "ug/g" else 1e3 / mw        # unit -> umol/g
                    ce_ref = 0.005
                    if mode in ("points", "params"):
                        ce = 10 ** rng.uniform(-3.3, 0.3, size=int(rng.integers(5, 9)))
                        logq = logkd - 3 + (nF - 1) * (np.log10(ce) - np.log10(ce_ref)) + np.log10(ce)
                        qe = 10 ** (logq + rng.normal(0, 0.05, len(ce)))
                        if mode == "points":
                            for k, (cc, qq) in enumerate(zip(ce, qe)):
                                c0 = cc + qq * dose
                                pts.append(dict(point_id=f"{eid}_P{k}", experiment_id=eid, c0=c0 / fc, ce=cc / fc,
                                                qe=qq / fq, qe_unit=q_unit, source="figure_digitized",
                                                source_location="Fig. 3"))
                        else:
                            # Freundlich parameters in reported units
                            log_KF_std = logkd - 3 - (nF - 1) * np.log10(ce_ref)
                            KF_rep = 10 ** log_KF_std / fq * (fc ** nF)
                            conv = rng.choice(["n_in_1_over_n", "exponent_on_Ce"])
                            isos.append(dict(experiment_id=eid, model="freundlich", freundlich_KF=KF_rep,
                                             freundlich_exponent=1 / nF if conv == "n_in_1_over_n" else nF,
                                             freundlich_convention=conv, KF_q_unit=q_unit, KF_c_unit=conc_unit,
                                             r2=0.98, ce_min=ce.min() / fc, ce_max=ce.max() / fc,
                                             source="table", source_location="Table 2"))
                    else:
                        c0 = 10 ** rng.uniform(-2, 0)  # umol/L
                        # solve mass balance for Ce numerically
                        grid = np.logspace(-7, np.log10(c0), 4000)
                        q_of = 10 ** (logkd - 3 + (nF - 1) * (np.log10(grid) - np.log10(ce_ref))) * grid
                        cc = grid[np.argmin(np.abs(grid + q_of * dose - c0))]
                        rem = 100 * (1 - cc / c0)
                        pts.append(dict(point_id=f"{eid}_P0", experiment_id=eid, c0=c0 / fc, removal_pct=rem,
                                        source="text", source_location="Sec. 3.2"))
                    exps[-1]["_true_log_kd"] = logkd
    tabs = dict(studies=pd.DataFrame(studies), adsorbents=pd.DataFrame(ads), experiments=pd.DataFrame(exps),
                isotherms=pd.DataFrame(isos), points=pd.DataFrame(pts))
    truth = tabs["experiments"][["experiment_id", "_true_log_kd"]].rename(columns={"_true_log_kd": "true_log_kd"})
    tabs["experiments"] = tabs["experiments"].drop(columns="_true_log_kd")
    return tabs, truth
