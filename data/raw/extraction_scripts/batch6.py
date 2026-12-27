"""Batch 6: B0046-B0055 (tier-1/2 retrieval list, received 24 Dec 2026).

Where a paper gives isotherm parameters but no Ce values, the Ce range is back-calculated from the
reported fit + mass balance at the stated C0 range and dose (flagged in source_location).
"""
from math import isfinite

EX = "exclude"


# ----------------------------------------------------------------- helpers
def _solve_ce(q_of_ce, c0, dose):
    """Ce such that Ce + dose*q(Ce) = C0 (q in mass/g, C in mass/L, same mass unit)."""
    lo, hi = 0.0, c0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if mid + dose * q_of_ce(mid) > c0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def _ce_range(model, p, c0min, c0max, dose):
    if model == "freundlich":
        KF, n = p
        q = lambda c: KF * c ** n  # noqa: E731
    elif model == "langmuir":
        qm, KL = p
        q = lambda c: qm * KL * c / (1 + KL * c)  # noqa: E731
    else:  # linear, Kd in L/g
        q = lambda c: p[0] * c  # noqa: E731
    lo, hi = _solve_ce(q, c0min, dose), _solve_ce(q, c0max, dose)
    return (float(f"{lo:.4g}"), float(f"{hi:.4g}")) if isfinite(lo) and isfinite(hi) else (None, None)


def _iso_pair(b, eid, fits, c0min, c0max, dose, qu, cu, loc, assumed="", ce_floor=None):
    """fits: list of (model, params, r2). Best-R2 first (the pipeline uses the first row).
    ce_floor: the study's method quantification limit (same unit as C); a back-calculated Ce below it is
    raised to it so that Kd is never evaluated outside the measurable range."""
    for model, p, r2 in sorted(fits, key=lambda f: -(f[2] if f[2] is not None else 0)):
        lo, hi = _ce_range(model, p, c0min, c0max, dose)
        if ce_floor is not None and lo is not None:
            if lo < ce_floor:
                assumed += f"; Ce,min raised from {lo:.3g} to the MQL {ce_floor:g}"
                lo = ce_floor
            hi = max(hi, ce_floor)
        kw = dict(model=model, KF_q_unit=qu, KF_c_unit=cu, r2=r2, ce_min=lo, ce_max=hi,
                  source="supplementary" if "SI" in loc else "table",
                  source_location=loc + "; Ce range from fit + mass balance at C0 "
                  f"{c0min:g}-{c0max:g} and {dose:g} g/L" + assumed)
        if model == "freundlich":
            kw.update(freundlich_KF=p[0], freundlich_exponent=p[1], freundlich_convention="exponent_on_Ce")
        elif model == "langmuir":
            kw.update(langmuir_qmax=p[0], langmuir_KL=p[1])
        else:
            kw.update(linear_Kd_L_kg=p[0] * 1000.0)
        b.iso(eid, **kw)


MQL_PAN = {"PFBA": .213, "PFBS": .194, "PFHxA": .059, "HFPO-DA": 1.836, "PFHpA": .161, "PFHxS": .497,
           "6:2 FTCA": 4.1, "6:2 FTS": .026, "PFOA": .030, "PFOS": .917}  # ug/L, B0046 SI Table S4 = B0054 SI Table S1


def extract(b):
    # ======================================================== B0046 Wei 2026 (Toxics) ZnCl2 banana-peel biochar
    sid = b.study(study_id="B0046", scope="biochar", doi="10.3390/toxics14030204", first_author="Wei", year=2026,
                  journal="Toxics", title="A novel graphitic biochar derived from banana peels for efficient PFAS removal: "
                  "mechanistic insight from integrated experiments and DFT calculations", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=1,
                  q_replication=2, data_availability="supplementary",
                  notes="10-PFAS mixture (PFBA, PFBS, PFHxA, GenX, PFHpA, PFHxS, 6:2 FTCA, 6:2 FTS, PFOA, PFOS), "
                        "0.25 g/L, pH 7, 24 h, ultrapure water. Isotherm parameters SI Table S8 (q ug/g, Ce ug/L). "
                        "Same group/protocol as B0054. Zeta -2.25 mV at pH 9 and -9.24 mV at pH 11; pHpzc not reported.")
    b.ads(sid, 1, name_in_paper="BBC", adsorbent_class="pristine_biochar", feedstock="banana peel",
          feedstock_class="food_waste", pyrolysis_temp_C=500.0, residence_time_h=2.0, activation="chemical_acid_wash",
          modification_class="none", bet_m2_g=34.0, v_total_cm3_g=0.05, pore_diam_avg_nm=3.41, particle_size_um=153.5,
          notes="SI Table S5; HCl-washed; particle 19-288 um. Removal only in Fig. S4 (not digitised)")
    a = b.ads(sid, 2, name_in_paper="Zn-BBC", adsorbent_class="activated_biochar", feedstock="banana peel",
              feedstock_class="food_waste", pyrolysis_temp_C=500.0, residence_time_h=2.0, activation="chemical_zncl2",
              activation_temp_C=500.0, modification_class="none", modifier_agent="ZnCl2 1:1 (w/w), co-pyrolysis",
              bet_m2_g=1157.0, v_total_cm3_g=0.33, pore_diam_avg_nm=3.82, zeta_mV=-2.25, zeta_at_pH=9.0,
              particle_size_um=122.6, notes="SI Table S5; HCl-washed after pyrolysis; particle 47-198 um")
    s8 = {"PFBA": (12459.25, .004, .62, .77, 86.39, .52), "PFBS": (5083.13, 36.16, .94, .33, 5080.83, .72),
          "PFHxA": (7292.39, .002, .99, .24, 7589.79, .98), "HFPO-DA": (7825.17, .62, .98, .28, 2436.90, .99),
          "PFHpA": (10417.60, .076, .96, .68, 1214.06, .77), "PFHxS": (6218.54, 23.04, .92, .36, 4407.41, .84),
          "6:2 FTCA": (5704.76, 34.58, .76, .34, 5535.63, .45), "6:2 FTS": (3604.38, 148.63, .86, .34, 4956.04, .66),
          "PFOA": (5701.33, 30.89, .91, .16, 7612.58, .92), "PFOS": (7745.64, 13.28, .96, .29, 5318.93, .77)}
    # Table S8 Langmuir/Freundlich parameters fail a consistency check against the measured removal at 100 ug/L
    # (Table S6; e.g. PFHxA 97.9 % -> Ce ~2 ug/L, but Langmuir implies Ce >= 22 and Freundlich Ce < 1.3 even at
    # 2000 ug/L). They are therefore NOT entered; s8 is kept above for the record. Measured removals are used.
    s6 = {"PFBA": 95.7, "PFBS": 100.0, "PFHxA": 97.9, "HFPO-DA": 96.5, "PFHpA": 99.6, "PFHxS": 100.0,
          "6:2 FTCA": 100.0, "6:2 FTS": 100.0, "PFOA": 99.8, "PFOS": 100.0}
    for p, rem in s6.items():
        eid = b.exp(sid, a, p, f"{a}_100ugL", system="mixture", n_pfas_in_mixture=10, matrix="deionized", ph=7.0,
                    temp_C=25.0, dose_g_L=0.25, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L",
                    c0_min=100.0, c0_max=100.0, notes="10 mg in 40 mL; 10-PFAS mixture, 100 ug/L each")
        b.pt(eid, 1, c0=100.0, removal_pct=rem, dose_g_L=0.25, below_loq=rem >= 100.0, loq=MQL_PAN[p],
             value_qualifier="exact" if rem < 100.0 else "lower_bound", source="supplementary",
             source_location="SI Table S6 (removal at 100 ug/L)")
    b.note(sid, "caution", "SI Table S8 isotherm parameters NOT entered: Langmuir and Freundlich fits contradict each other "
                           "and the measured 100 ug/L removals (Table S6); KL spans 0.002-149 L/ug. Kd from Table S6 "
                           "single points only; 100 % removals are censored (Kd lower bound).")
    b.note(sid, "to_digitise", "Fig. 3a/4: pH 3-11 and 10 mM Ca2+/Mg2+/CO3/SO4/Zn2+/HA effects at 100 ug/L; "
                               "Fig. S4: BBC vs Zn-BBC removal; river and lake water removal.")

    # ======================================================== B0047 Cheng 2024 (JWPE) BIPGEM components
    sid = b.study(study_id="B0047", scope="biochar", doi="10.1016/j.jwpe.2024.106231", first_author="Cheng", year=2024,
                  journal="J. Water Process Eng.", title="The effect of biochar in a specialty adsorbent on enhanced PFAS "
                  "removal from surface water", screen_decision="include", extractor="CL", q_equilibrium_verified=1,
                  q_analytical=2, q_controls=1, q_characterisation=0, q_replication=2, data_availability="in_paper",
                  notes="Mainly a column study of a sand/clay/perlite/ZVI/biochar mix (BIPGEM). Only the single-point "
                        "batch Kd of the biochar component is used (Table 4): 1 g in 100 mL DI water, 50 ug/L each of "
                        "5 PFAS, 24 h, room temp. Points back-calculated from Kd + mass balance.")
    a = b.ads(sid, 1, name_in_paper="biochar (BIPGEM component)", adsorbent_class="pristine_biochar", commercial=True,
              feedstock="softwood and tree trimmings (Plantonix)", feedstock_class="wood", pyrolysis_temp_C=650.0,
              activation="none", modification_class="none", ph_pzc=10.7,
              notes="Plantonix commercial biochar, pyrolysed 500-800 C (650 = midpoint); PZC Fig. 1; no BET for "
                    "the biochar alone")
    for p, kd, mix in (("PFBA", 290.03, False), ("PFBS", 2409.47, True), ("HFPO-DA", 2411.98, True),
                       ("PFOA", 12034.23, True), ("PFOS", 9278.58, True)):
        eid = b.exp(sid, a, p, f"{a}_{'mix' if mix else 'single'}", system="mixture" if mix else "single_solute",
                    n_pfas_in_mixture=5 if mix else None, matrix="deionized", temp_C=22.0, dose_g_L=10.0,
                    contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=50.0, c0_max=50.0,
                    notes="pH not controlled; 24 h assumed at equilibrium (no kinetics shown, q_equilibrium_verified=1)" + ("" if mix else "; PFBA-only test (PFBA gave negative Kd in the mixture)"))
        ce = 50.0 / (1 + kd / 1000.0 * 10.0)
        b.pt(eid, 1, c0=50.0, ce=round(ce, 4), qe=round((50.0 - ce) / 10.0, 4), qe_unit="ug/g", dose_g_L=10.0,
             value_qualifier="approximate", source="table",
             source_location=f"Table 4 (Kd {kd} mL/g); Ce and qe back-calculated from Kd and mass balance")
    b.note(sid, "caution", "PFBA in the 5-PFAS mixture gave a negative Kd (not recorded): competitive displacement "
                           "or analytical noise at 10 g/L.")

    # ======================================================== B0048 Zhang 2026 (CEJ) GA + KOH corncob biochar
    sid = b.study(study_id="B0048", scope="biochar", doi="10.1016/j.cej.2026.174984", first_author="Zhang", year=2026,
                  journal="Chemical Engineering Journal", title="A novel gallic acid modification and high-temperature "
                  "alkali activation mesoporous biochar enables ultrafast and high-capacity removal of short- and long-"
                  "chain PFAS from water", screen_decision="include", extractor="CL", q_equilibrium_verified=2,
                  q_analytical=2, q_controls=2, q_characterisation=2, q_replication=2, data_availability="supplementary",
                  notes="Corncob CC400, KOH-activated KCC850 and gallic-acid + KOH GKCC850, plus Calgon FS400. Single-"
                        "solute PFOA and PFBA isotherms, C0 1-100 mg/L, 1 mg in 50 mL (0.02 g/L), 25 C, 48 h, pH not "
                        "adjusted. SI Table S9 (merged-cell table, read with python-docx). SI Table S5 labels the "
                        "activated samples KCC400/GKCC400 but the SSA values match KCC850/GKCC850 in the text.")
    rows = [("CC400", "pristine_biochar", 400.0, "chemical_acid_wash", None, "none", None, 27.6, .032, .010, .030, 1.988),
            ("KCC850", "activated_biochar", 400.0, "chemical_koh", 850.0, "none", "KOH:CC400 3:1 (w/w)", 1729.9, .773,
             .432, .769, 2.215),
            ("GKCC850", "activated_biochar", 400.0, "chemical_koh", 850.0, "oxidation",
             "gallic acid 3:1 (w/w) at 80 C, then KOH 3:1, 850 C", 2782.8, 1.427, .019, 1.423, 2.651)]
    ids = {}
    for n, (nm, cls, T, act, aT, mod, agent, ssa, vt, vmi, vme, d) in enumerate(rows, start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, feedstock="corncob", feedstock_class="crop_residue",
                        pyrolysis_temp_C=T, residence_time_h=2.0, activation=act, activation_temp_C=aT,
                        modification_class=mod, modifier_agent=agent, bet_m2_g=ssa, v_total_cm3_g=vt, v_micro_cm3_g=vmi,
                        v_meso_cm3_g=vme, pore_diam_avg_nm=d, frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="unknown",
                        ph_pzc=6.77 if nm == "GKCC850" else None,
                        notes="SI Table S5" + ("; pHpzc 6.77 from text" if nm == "GKCC850" else
                                               "; pHpzc only in Fig. 3d"))
    ids["Calgon FS400"] = b.ads(sid, 4, name_in_paper="Calgon FS400", adsorbent_class="activated_carbon_ref",
                                commercial=True, feedstock="coal (Calgon FS400)", feedstock_class="other",
                                activation="other", modification_class="none", bet_m2_g=882.7,
                                notes="Iodine number 1000 mg/g (SI Table S4)")
    s9 = {  # (KF, n, r2F, Qm, KL, r2L) per adsorbent and PFAS; KF in mg/g (L/mg)^n, KL L/mg
        "PFOA": {"CC400": (102.519, .366, .918, 537.36, .107, .987), "Calgon FS400": (129.49, .351, .9217, 651.38, .248, .9906),
                 "KCC850": (275.52, .301, .9291, 921.38, .268, .979), "GKCC850": (481.38, .215, .9136, 1118.37, 1.012, .9549)},
        "PFBA": {"CC400": (17.447, .545, .9571, 220.69, .057, .9955), "Calgon FS400": (28.90, .455, .9297, 227.69, .086, .9968),
                 "KCC850": (46.631, .419, .937, 319.63, .084, .9858), "GKCC850": (58.538, .414, .926, 393.34, .086, .9908)}}
    for p, byads in s9.items():
        for nm, (KF, n, r2F, qm, KL, r2L) in byads.items():
            eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_iso", system="single_solute", matrix="deionized", temp_C=25.0,
                        dose_g_L=0.02, contact_time_h=48.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=1.0,
                        c0_max=100.0, notes="1 mg adsorbent in 50 mL; pH not adjusted")
            _iso_pair(b, eid, [("langmuir", (qm, KL), r2L), ("freundlich", (KF, n), r2F)], 1.0, 100.0, 0.02, "mg/g",
                      "mg/L", "SI Table S9")
    b.note(sid, "caution", "0.02 g/L (1 mg per flask) gives very high q (CC400, 27.6 m2/g: PFOA qe 496 mg/g, PFBA 182 "
                           "mg/g); weighing error on 1 mg is large. Keep, but check as an outlier in leave-one-study-out.")
    b.note(sid, "to_digitise", "Fig. 1 screening logKd of 9 biochars (bone meal, alfalfa, corncob, corn stalk, peanut "
                               "shell, pine nutshell; PFOA 50 mg/L, 1 g/L); Fig. 3d pHpzc of CC400/KCC850; Fig. 8 pH, "
                               "HA and ion effects.")

    # ======================================================== B0049 Imran 2025 (Chemosphere) PEI-biochar
    sid = b.study(study_id="B0049", scope="biochar", doi="10.1016/j.chemosphere.2025.144650", first_author="Imran",
                  year=2025, journal="Chemosphere", title="Adsorption of PFCAs using polyethyleneimine modified biochar: "
                  "role of chain length and effects of water matrices", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=1, q_replication=1,
                  data_availability="in_paper",
                  notes="Hickory sawdust BC 500 C + PEI (MW 25,000, 1:1 w/w, glutaraldehyde cross-linked). 4-PFCA "
                        "mixture (PFOA, PFHxA, GenX, PFBA), 0.15 g/L, pH 3.0, 25 C, 20 h. Table 2 isotherm "
                        "parameters (mmol/g, mmol/L). Isotherm C0 range not stated -> no Ce range.")
    b.ads(sid, 1, name_in_paper="Unmodified BC", adsorbent_class="pristine_biochar", feedstock="hickory sawdust",
          feedstock_class="wood", pyrolysis_temp_C=500.0, residence_time_h=1.0, activation="none",
          modification_class="none", bet_m2_g=227.91, v_total_cm3_g=0.115, C_wt_pct=70.25, N_wt_pct=0.0,
          elemental_basis="unknown", notes="SI Table S2 (EDS C/N); no isotherm for unmodified BC")
    a = b.ads(sid, 2, name_in_paper="BC-PEI (1:1)", adsorbent_class="modified_biochar", feedstock="hickory sawdust",
              feedstock_class="wood", pyrolysis_temp_C=500.0, residence_time_h=1.0, activation="none",
              modification_class="amine_or_quaternary_ammonium",
              modifier_agent="branched PEI (MW 25,000), 1:1 w/w, glutaraldehyde cross-link", modifier_loading_wt_pct=50.0,
              bet_m2_g=0.131, v_total_cm3_g=0.000145, ph_pzc=9.9, C_wt_pct=47.92, N_wt_pct=24.60,
              elemental_basis="unknown", notes="SI Table S2 (EDS); PZC by potentiometric titration")
    t2 = {"PFOA": (2.985, 393.764, .965, 13.092, .387, .794), "PFHxA": (1.052, 47.317, .888, 3.245, .506, .775),
          "HFPO-DA": (.997, 49.486, .882, 3.211, .514, .815), "PFBA": (.469, 44.111, .878, 1.238, .462, .767)}
    for p, (qm, KL, r2L, KF, inv, r2F) in t2.items():
        eid = b.exp(sid, a, p, f"{a}_iso", system="mixture", n_pfas_in_mixture=4, matrix="deionized", ph=3.0,
                    temp_C=25.0, dose_g_L=0.15, contact_time_h=20.0, equilibrium_reached=True, conc_unit="mmol/L",
                    notes="isotherm C0 range not stated (kinetic C0 50 mg/L each)")
        for model, kw, r2 in sorted([("langmuir", dict(langmuir_qmax=qm, langmuir_KL=KL), r2L),
                                     ("freundlich", dict(freundlich_KF=KF, freundlich_exponent=inv,
                                                         freundlich_convention="exponent_on_Ce"), r2F)],
                                    key=lambda x: -x[2]):
            b.iso(eid, model=model, KF_q_unit="mmol/g", KF_c_unit="mmol/L", r2=r2, source="table",
                  source_location="Table 2 (Ce range unknown)", **kw)
    b.note(sid, "caution", "Mass balance fails: Table S6 reports PFOA qe 541.5 mg/g at C0 50 mg/L and 0.15 g/L (max "
                           "possible 333 mg/g), and Langmuir qe,cal 2.6 mmol/g exceeds the kinetic C0. pH 3 only. "
                           "Recommend sensitivity analysis excluding B0049.")

    # ======================================================== B0050 Mian 2026 (CEJ) subnanoporous activated biochar
    sid = b.study(study_id="B0050", scope="biochar", doi="10.1016/j.cej.2026.181355", first_author="Mian", year=2026,
                  journal="Chemical Engineering Journal", title="Highly subnanoporous-basic activated biochar for "
                  "enhanced removal of short-chain PFAS from drinking water", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=2, q_replication=2,
                  data_availability="supplementary",
                  notes="Coconut/bamboo carbonised 600 C, steam-activated 900 C to 15-57 % burn-off; KOH and H3PO4 "
                        "activated coconut; 4 commercial GACs. Key H1/H2 study: DFT micropore and sub-nanopore "
                        "(0.56-0.85 nm) volumes and PZC for 9 sorbents (SI Table S2). Competitive batch: 4 PFAS "
                        "(PFBA, HFPO-DA, PFHxS, PFOA) 500 ug/L each, 0.05 g/L, pH 7.5, 7 d. Isotherms single-solute "
                        "PFBA/PFOA 12.5-200 mg/L, pH 7.5 (HPLC-CAD).")
    s2 = {  # name: (cls, feed, fclass, T, act, actT, BET, vtotL, dpore, vtotDFT, vmicro, vsub, pzc, CHNO, notes)
        "C15%b": ("activated_biochar", "coconut shell", "nutshell_husk", 600.0, "physical_steam", 900.0, 499.9, .2226,
                  1.78, .205, .183, .1537, 8.0, (92.3, .37, .23, 3.42), "15 % burn-off"),
        "C34%b": ("activated_biochar", "coconut shell", "nutshell_husk", 600.0, "physical_steam", 900.0, 1146.6, .4976,
                  1.74, .461, .412, .3080, 8.7, (93.1, .54, .15, 3.68), "34 % burn-off; K 2.08, Ca 0.24 mg/g leachable"),
        "C42%b": ("activated_biochar", "coconut shell", "nutshell_husk", 600.0, "physical_steam", 900.0, 1211.4, .5503,
                  1.82, .507, .430, .2809, 8.6, (93.2, .45, .19, 3.54), "42 % burn-off"),
        "C57%b": ("activated_biochar", "coconut shell", "nutshell_husk", 600.0, "physical_steam", 900.0, 1639.1, .7586,
                  1.85, .693, .580, .3512, 8.2, (92.4, .41, .24, 3.81), "57 % burn-off"),
        "CK12": ("activated_biochar", "coconut shell", "nutshell_husk", 800.0, "chemical_koh", 800.0, 1202.9, .6117,
                 2.03, .550, .407, .1687, 5.2, (83.2, .81, .32, 9.57), "biomass:KOH 1:2, 800 C 2 h, HCl washed"),
        "F300": ("activated_carbon_ref", "bituminous coal (Calgon F300)", "other", None, "other", None, 679.8, .3468,
                 2.04, .316, .235, .1310, 7.5, (88.2, .32, .52, 3.49), "reagglomerated, 8-25 mesh"),
        "F400": ("activated_carbon_ref", "bituminous coal (Calgon F400)", "other", None, "other", None, 1104.8, .5785,
                 2.09, .526, .372, .1715, 7.3, (86.4, .51, .31, 4.22), "reagglomerated, 12-25 mesh"),
        "HAC": ("activated_carbon_ref", "bituminous coal (Huaqing HAC)", "other", None, "other", None, 1089.9, .7191,
                2.64, .661, .349, .1614, 7.2, (88.5, .31, .38, 4.81), "reagglomerated"),
        "I900": ("activated_carbon_ref", "bituminous coal (Xinhui I900)", "other", None, "physical_steam", None, 899.9,
                 .4711, 2.11, .510, .300, None, 9.3, (None, None, None, None),
                 "direct steam activation; Ca 21.9, Na 15.2 mg/g leachable"),
    }
    ids = {}
    for n, (nm, (cls, feed, fc, T, act, aT, ssa, vtl, dp, vtd, vmi, vsub, pzc, (C, H, N, O), nt)) in enumerate(
            s2.items(), start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, commercial=cls == "activated_carbon_ref",
                        feedstock=feed, feedstock_class=fc, pyrolysis_temp_C=T, residence_time_h=2.0 if T else None,
                        activation=act, activation_temp_C=aT, modification_class="none", bet_m2_g=ssa,
                        v_total_cm3_g=vtd, v_micro_cm3_g=vmi, v_meso_cm3_g=round(vtd - vmi, 3), pore_diam_avg_nm=dp,
                        frac_pores_lt_2nm=round(vmi / vtd, 3), pore_method="DFT/NLDFT", ph_pzc=pzc, C_wt_pct=C,
                        H_wt_pct=H, N_wt_pct=N, O_wt_pct=O, elemental_basis="unknown" if C else None,
                        particle_size_um=1000.0,
                        notes=f"SI Tables S2/S4; {nt}; Langmuir pore volume {vtl}; DFT sub-nanopore (0.56-0.85 nm) "
                              f"volume {vsub} cm3/g; particle 10-25 mesh (~0.7-2 mm)")
    ids["B49%b"] = b.ads(sid, 10, name_in_paper="B49%b", adsorbent_class="activated_biochar", feedstock="bamboo",
                         feedstock_class="grass", pyrolysis_temp_C=600.0, residence_time_h=2.0,
                         activation="physical_steam", activation_temp_C=900.0, modification_class="none",
                         notes="49 % burn-off; not characterised in Table S2")
    for nm, p, rem in (("C34%b", "PFBA", 35.1), ("B49%b", "PFBA", 38.4), ("I900", "PFBA", 13.2)):
        eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_mix", system="mixture", n_pfas_in_mixture=4, matrix="deionized",
                    ph=7.5, temp_C=22.0, dose_g_L=0.05, contact_time_h=168.0, equilibrium_reached=True,
                    conc_unit="ug/L", c0_min=500.0, c0_max=500.0, notes="20 mg in 400 mL; PFBA/HFPO-DA/PFHxS/PFOA")
        b.pt(eid, 1, c0=500.0, removal_pct=rem, dose_g_L=0.05, value_qualifier="exact", source="text",
             source_location="Section 3.2 text (other sorbents only in Fig. 2a)")
    t5 = {("PFBA", "C34%b"): (141.8, .046, .910, 22.81, 2.88, .997), ("PFBA", "C57%b"): (132.4, .034, .955, 17.22, 2.65, .980),
          ("PFBA", "CK12"): (94.7, .031, .971, 12.27, 2.69, .973), ("PFBA", "F400"): (108.2, .015, .993, 6.20, 2.01, .939),
          ("PFOA", "C34%b"): (411.7, .012, .943, 16.68, 1.79, .993), ("PFOA", "C57%b"): (616.8, .025, .960, 42.70, 1.96, .999),
          ("PFOA", "CK12"): (574.1, .015, .982, 23.29, 1.72, .998), ("PFOA", "F400"): (269.3, .016, .978, 15.02, 1.95, .998)}
    for (p, nm), (qm, KL, r2L, KF, n, r2F) in t5.items():
        eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_iso", system="single_solute", matrix="deionized", ph=7.5, temp_C=22.0,
                    dose_g_L=0.05, contact_time_h=168.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=12.5,
                    c0_max=200.0, notes="isotherm dose not stated; batch default 0.05 g/L assumed")
        _iso_pair(b, eid, [("langmuir", (qm, KL), r2L), ("freundlich", (KF, round(1 / n, 4)), r2F)], 12.5, 200.0, 0.05,
                  "mg/g", "mg/L", "SI Table S5 (Freundlich n -> exponent 1/n; Langmuir b in L/mg)",
                  assumed=" (dose assumed = batch default; not stated for isotherms)")
    b.note(sid, "to_digitise", "Fig. 2a done in batch9. Remaining: Fig. 5a anion effects; Fig. 3a pH 4-9 for "
                               "C34%b; Fig. S4 at 5 mg/L.")
    b.note(sid, "request_data", "Ask authors for the isotherm dose and the Fig. 2a removal table.")

    # ======================================================== B0051 Xin 2026 - exclude
    _ex = [("B0051", "10.1016/j.cej.2026.177573", "Xin", 2026, "Chemical Engineering Journal",
            "Hierarchically porous Fe/Mg-modified biochar for simultaneous sequestration of PFAS and Cr(VI) in water: "
            "experimental evaluation and DFT verification", "no_quantitative_data", "biochar",
            "Mixed/undefined feedstocks, preparation given as ranges (700-900 C, 1:20-1:50), no BET values, no "
            "isotherm parameters; all PFAS data in figures only. Only SI Table S2 pHpzc (NBC 4.3, Fe4Mg1-NBC 7.4). "
            "Not worth digitising.")]
    for sid_, doi, au, yr, jn, ti, why, scope, note in _ex:
        b.study(study_id=sid_, scope=scope, doi=doi, first_author=au, year=yr, journal=jn, title=ti,
                screen_decision=EX, exclusion_reason=why, extractor="CL", notes=note)

    # ======================================================== B0052 Kim 2026 (JECE) Miscanthus BC400/BC700 vs AC
    sid = b.study(study_id="B0052", scope="biochar", doi="10.1016/j.jece.2026.125337", first_author="Kim", year=2026,
                  journal="J. Environ. Chem. Eng.", title="Adsorptive removal of PFAS alternatives by pyrolysis-"
                  "temperature-dependent biochars and activated carbon: mechanistic insights from surface interactions "
                  "and XPS depth profiling", screen_decision="include", extractor="CL", q_equilibrium_verified=2,
                  q_analytical=2, q_controls=1, q_characterisation=2, q_replication=1, data_availability="in_paper",
                  notes="Miscanthus BC400/BC700 + Sigma activated charcoal; GenX and F-53B (6:2 Cl-PFESA) linear Kd "
                        "(L/g) at 20 C, 1:6 mg/mL (0.167 g/L), C0 10-100 ug/L, 24 h, 75-150 um particles. pH not stated. "
                        "Same biochar batches as the group's earlier papers (refs 38, 39 - check for other PFAS data).")
    t3 = {"BC400": (400.0, 8.8, 5.6, 192.0, (70.5, 3.5, 25.4, .6, .02), "carboxylic 0.150, lactonic 0.167, phenolic "
                    "0.421 mmol/g; leachable Na 95.4, Ca 0.49, Mg 0.22 mM"),
          "BC700": (700.0, 10.0, 236.0, 57.2, (79.2, 1.1, 19.3, .4, .02), "carboxylic 0.013, lactonic 0.125, phenolic "
                    "0.013 mmol/g; leachable Na 94.7, Ca 0.33, Mg 0.10 mM")}
    ids = {}
    for n, (nm, (T, pzc, meso, micro, (C, H, O, N, S), nt)) in enumerate(t3.items(), start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar", feedstock="Miscanthus stalks",
                        feedstock_class="grass", pyrolysis_temp_C=T, residence_time_h=1.0, activation="none",
                        modification_class="none", bet_m2_g=meso + micro, ph_pzc=pzc, C_wt_pct=C, H_wt_pct=H, O_wt_pct=O,
                        N_wt_pct=N, S_wt_pct=S, elemental_basis="unknown", particle_size_um=112.5,
                        notes=f"SI Table S3; BET = mesopore {meso} + micropore {micro} m2/g; {nt}")
    ids["AC"] = b.ads(sid, 3, name_in_paper="AC (Sigma-Aldrich activated charcoal)", adsorbent_class="activated_carbon_ref",
                      commercial=True, feedstock="unknown (Sigma-Aldrich activated charcoal, untreated granular)",
                      feedstock_class="unknown", activation="other", modification_class="none", bet_m2_g=1100.0,
                      v_total_cm3_g=0.409, v_micro_cm3_g=0.067, v_meso_cm3_g=0.311, frac_pores_lt_2nm=0.165,
                      pore_method="DFT/NLDFT", ph_pzc=6.2, particle_size_um=112.5, notes="SI Table S3")
    for p, kds in (("HFPO-DA", {"BC400": 1.78, "BC700": 2.11, "AC": 2.67}),
                   ("6:2 Cl-PFESA", {"BC400": 7.57, "BC700": 9.50, "AC": 13.91})):
        for nm, kd in kds.items():
            eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_iso", system="single_solute", matrix="deionized", temp_C=20.0,
                        dose_g_L=0.1667, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=10.0,
                        c0_max=100.0, notes="solid:solution 1:6 mg/mL; linear isotherm r2 0.99")
            _iso_pair(b, eid, [("linear", (kd,), 0.99)], 10.0, 100.0, 0.1667, "ug/g", "ug/L",
                      f"Section 3.1 text (Kd {kd} L/g, Fig. 1B)")
    b.note(sid, "snowball", "Refs [38],[39] of B0052 used the same Miscanthus BC400/BC700 - check for PFBA/PFBS data.")

    # ======================================================== B0053 Yu 2025 (ES&T) PPy@P-doped cornstalk biochar
    sid = b.study(study_id="B0053", scope="biochar", doi="10.1021/acs.est.5c06248", first_author="Yu", year=2025,
                  journal="Environ. Sci. Technol.", title="Rapid and efficient removal of ultrashort- and short-chain "
                  "PFAS from contaminated water by pyrogenic carbons: a strategy via polypyrrole nanostructured coating",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=1, q_replication=2, data_availability="supplementary",
                  notes="Cornstalk BC700, P-doped P1-BC700 (KH2PO4 1:1), PPy0.1@P1-BC700 (Fe3+-confined pyrrole "
                        "polymerisation) vs coconut GAC. Single-solute TFA/PFBA/PFHxA/PFOA isotherms, C0 1-500 mg/L, "
                        "0.4 g/L, pH 6.4 (unadjusted), 25 C, 24 h (text says 5 min equilibration; Fig. 3 caption 24 h). "
                        "Langmuir only (SI Table S7). Real WW/SW/GW removal for 36 PFAS in SI Table S11 (all >95 %).")
    rows = [("BC700", "pristine_biochar", "none", None, 113.5, None, None),
            ("PPy0.1@P1-BC700", "biochar_composite", "cationic_polymer",
             "KH2PO4:cornstalk 1:1 co-pyrolysis, then polypyrrole (0.1 mL Py) via Fe3+-confined oxidation", 84.4, .332,
             7.32)]
    ids = {}
    for n, (nm, cls, mod, agent, ssa, vt, d) in enumerate(rows, start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, feedstock="cornstalk", feedstock_class="crop_residue",
                        pyrolysis_temp_C=700.0, activation="none", modification_class=mod, modifier_agent=agent,
                        bet_m2_g=ssa, v_total_cm3_g=vt, pore_diam_avg_nm=d,
                        notes="text (Fig. 2); " + ("macropore volume 0.284 cm3/g; P1-BC700 precursor 380.4 m2/g, "
                                                   "2.80 cm3/g" if mod != "none" else "pristine cornstalk biochar"))
    ids["GAC"] = b.ads(sid, 3, name_in_paper="GAC (coconut shell, Aladdin)", adsorbent_class="activated_carbon_ref",
                       commercial=True, feedstock="coconut shell", feedstock_class="nutshell_husk", activation="other",
                       modification_class="none", bet_m2_g=739.0, v_total_cm3_g=0.38, v_micro_cm3_g=0.31,
                       v_meso_cm3_g=0.07, frac_pores_lt_2nm=0.816, particle_size_um=1250.0,
                       notes="SI Text S1; 10-20 mesh; iodine number 775 mg/g")
    s7 = {"TFA": {"PPy0.1@P1-BC700": (193.5, .0344, .9949), "GAC": (25.2, .0234, .9813), "BC700": (13.5, .0243, .9915)},
          "PFBA": {"PPy0.1@P1-BC700": (554.2, .0397, .9901), "GAC": (85.6, .0178, .9915), "BC700": (70.3, .0107, .9879)},
          "PFHxA": {"PPy0.1@P1-BC700": (603.4, .0477, .9903), "GAC": (107.0, .0217, .9954), "BC700": (100.3, .0095, .9813)},
          "PFOA": {"PPy0.1@P1-BC700": (798.9, .3055, .9914), "GAC": (126.0, .0232, .9943), "BC700": (114.9, .0183, .994)}}
    for p, byads in s7.items():
        for nm, (qm, KL, r2) in byads.items():
            eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_iso", system="single_solute", matrix="deionized", ph=6.4,
                        temp_C=25.0, dose_g_L=0.4, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L",
                        c0_min=1.0, c0_max=500.0, notes="20 mg in 50 mL; pH not adjusted")
            _iso_pair(b, eid, [("langmuir", (qm, KL), r2)], 1.0, 500.0, 0.4, "mg/g", "mg/L", "SI Table S7")
    b.note(sid, "to_digitise", "Fig. S8: PFBA removal by BC700, P-BC (0.5-2 KH2PO4, 500-900 C), PPy@BC; Fig. 3 "
                               "13-PFAS removal at 10 ug/L.")

    # ======================================================== B0054 Liu 2024 (Bioresour. Technol.) ZnCl2 litchi seed
    sid = b.study(study_id="B0054", scope="biochar", doi="10.1016/j.biortech.2024.131157", first_author="Liu", year=2024,
                  journal="Bioresource Technology", title="Rapid adsorptive removal of emerging and legacy per- and "
                  "polyfluoroalkyl substances (PFASs) from water using zinc chloride-modified litchi seed-derived "
                  "biochar", screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2,
                  q_controls=1, q_characterisation=2, q_replication=2, data_availability="supplementary",
                  notes="Same group and protocol as B0046. 10-PFAS mixture, 10 mg in 40 mL (0.25 g/L), pH 7, 24 h, "
                        "C0 100-5000 ug/L each. SI Table S4 isotherm parameters (q ug/g, Ce ug/L). Pristine L-BC "
                        "<40 % removal at 100 ug/L (figure only).")
    b.ads(sid, 1, name_in_paper="L-BC", adsorbent_class="pristine_biochar", feedstock="litchi seed",
          feedstock_class="food_waste", pyrolysis_temp_C=500.0, residence_time_h=2.0, activation="chemical_acid_wash",
          modification_class="none", bet_m2_g=29.7, v_total_cm3_g=0.017, pore_diam_avg_nm=3.41, particle_size_um=70.6,
          notes="SI Table S2; particle 9-132 um")
    a = b.ads(sid, 2, name_in_paper="M-L-BC", adsorbent_class="activated_biochar", feedstock="litchi seed",
              feedstock_class="food_waste", pyrolysis_temp_C=500.0, residence_time_h=2.0, activation="chemical_zncl2",
              activation_temp_C=500.0, modification_class="none", modifier_agent="ZnCl2 1:1 (w/w), co-pyrolysis",
              bet_m2_g=2056.0, v_total_cm3_g=0.549, pore_diam_avg_nm=3.42, ph_pzc=4.8, zeta_mV=2.21, zeta_at_pH=3.0,
              particle_size_um=93.3, notes="SI Table S2; pHpzc 4.8 from zeta (Fig. 4b); particle 32-155 um")
    s4 = {"PFBA": (10727.34, .004, .83, .56, 179.03, .50), "PFBS": (19848.77, .683, .80, .32, 4925.48, .59),
          "PFHxA": (11836.85, .012, .35, .59, 227.29, .20), "HFPO-DA": (15649.97, .076, .54, .46, 1169.58, .39),
          "PFHpA": (20823.69, .058, .95, .39, 2238.89, .71), "PFHxS": (16266.96, 8.33, .84, .36, 4916.51, .82),
          "6:2 FTCA": (17523.87, 4.06, .73, .25, 6274.13, .85), "6:2 FTS": (37342.48, .12, .86, .32, 4534.23, .97),
          "PFOA": (21928.03, .17, .55, .28, 5895.69, .92), "PFOS": (29598.57, .003, .97, .32, 3932.95, .99)}
    # SI Table S4 parameters are not entered (same inconsistency as B0046; e.g. Langmuir PFBA KL 0.004 L/ug implies
    # <60 % removal at 100 ug/L, against >95 % reported). Only the text statement ">95 % for all PFAS" is usable.
    for p in s4:
        eid = b.exp(sid, a, p, f"{a}_100ugL", system="mixture", n_pfas_in_mixture=10, matrix="deionized", ph=7.0,
                    temp_C=25.0, dose_g_L=0.25, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L",
                    c0_min=100.0, c0_max=100.0, notes="10 mg in 40 mL; 10-PFAS mixture, 100 ug/L each")
        b.pt(eid, 1, c0=100.0, removal_pct=95.0, dose_g_L=0.25, value_qualifier="lower_bound", source="text",
             source_location="Abstract/3.1: removal >95 % for all PFAS (per-compound values only in Fig. 2)")
    b.note(sid, "caution", "SI Table S4 isotherm parameters NOT entered (inconsistent with the reported >95 % removal); "
                           "only lower-bound points. Digitising Fig. 2 would give per-PFAS removals (still mostly >95 %).")
    b.note(sid, "to_digitise", "Fig. 4: pH 3-11, ions, HA; Fig. 2: L-BC vs M-L-BC removal at 100 ug/L; lake/river water.")

    # ======================================================== B0055 Zhou 2021 (STOTEN) molten-KOH coconut HMB
    sid = b.study(study_id="B0055", scope="biochar", doi="10.1016/j.scitotenv.2020.143719", first_author="Zhou",
                  year=2021, journal="Sci. Total Environ.", title="Modulating hierarchically microporous biochar via "
                  "molten alkali treatment for efficient adsorption removal of perfluorinated carboxylic acids from "
                  "wastewater", screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1,
                  q_controls=0, q_characterisation=1, q_replication=0, data_availability="in_paper",
                  notes="Coconut shell biochar, molten KOH (0-2.4 M) + annealing 700-1000 C. Only one number usable: "
                        "PFOA qe 423 mg/g at C0 100 mg/L, 20 mg in 100 mL, pH 3.8, 1 h (UPLC-PDA). Langmuir qmax "
                        "1269 mg/g but KL not reported. PFCA C3-C12 series at 50 ug/L only in Fig. 4b.")
    a = b.ads(sid, 1, name_in_paper="HMB900-2.4", adsorbent_class="activated_biochar", feedstock="coconut shell",
              feedstock_class="nutshell_husk", pyrolysis_temp_C=900.0, activation="chemical_koh", activation_temp_C=900.0,
              modification_class="none", modifier_agent="molten KOH 2.4 M", bet_m2_g=1322.0, ph_pzc=6.9,
              pore_method="DFT/NLDFT", particle_size_um=2.0,
              notes="text; micropores 0.5-1.5 nm; XPS O 4.5 at%; contact angle 129 deg; particles 1.3-2.7 um")
    eid = b.exp(sid, a, "PFOA", f"{a}_pt", system="single_solute", matrix="deionized", ph=3.8, temp_C=25.0,
                dose_g_L=0.2, contact_time_h=1.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=100.0, c0_max=100.0,
                notes="equilibrium within 30 min (Fig. 3a)")
    b.pt(eid, 1, c0=100.0, qe=423.0, qe_unit="mg/g", ce=round(100.0 - 423.0 * 0.2, 2), dose_g_L=0.2,
         value_qualifier="exact", source="text", source_location="Section 3.2 (qe 423 mg/g); Ce by mass balance")
    b.note(sid, "to_digitise", "PRIORITY (chain length): Fig. 4b removal of C3-C12 PFCAs (PFPrA to PFDoDA; done in batch9) on HMB900-2.4 "
                               "at 50 ug/L; Fig. 3d isotherm points; Fig. 4d qe vs micropore area for 7 HMB samples.")
