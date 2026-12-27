"""S002 Fabregat-Palau, Vidal, Rigol (2022) Chemosphere 302:134733."""

NAN3_mM = 1.0 / 65.01 * 1000  # 0.1 % w/w NaN3 = ~1 g/L -> 15.4 mM Na+ and N3-

MAT = {  # name: (class, feedstock, feedstock_class, T, time_h, TC, TN, TH, TO, pH, pHpzc, ash, median_um, SSA, pore_A, DOC, ions)
    # ions (meq/L): Ca, Mg, K, Na, Cl, SO4, NO3 from Table S4
    "TB": ("pristine_biochar", "tree bark", "wood", 400, 3, 80, .65, 2.2, 12, 8.9, 9.3, 4.0, 40, 162, None, 8.4,
           (0.90, 0.22, 0.33, 0.07, 0.20, 0.25, 0.41)),
    "CE": ("pristine_biochar", "eucalyptus crop residue", "wood", 350, 70 / 60, 70, .57, 4.0, 26, 7.2, 6.3, 4.5, 378, 0.61, 334, 185,
           (0.79, 1.8, 0.76, 0.26, 1.4, 2.3, 0.17)),
    "SB": ("pristine_biochar", "sugarcane bagasse", "crop_residue", 350, 70 / 60, 65, .60, 4.4, 22, 6.0, 5.2, 5.0, 226, 1.3, 246, 122,
           (0.33, 0.38, 0.47, 0.04, 0.07, 0.03, 0.0)),
    "WH": ("pristine_biochar", "water hyacinth", "other", 350, 70 / 60, 45, 4.0, 3.3, 25, 9.2, 9.1, 31, 87, 3.0, 4771, 827,
           (2.2, 25, 31, 12, 58, 1.8, 0.0)),
    "CM": ("pristine_biochar", "castor meal", "crop_residue", 350, 70 / 60, 55, 7.0, 5.4, 22, 7.3, 6.4, 11, 482, 0.06, 290, 832,
           (1.4, 2.0, 2.3, 0.06, 0.85, 1.1, 0.0)),
    "PC": ("pristine_biochar", "coconut pericarp", "nutshell_husk", 350, 70 / 60, 65, 1.0, 4.0, 24, 8.9, 5.7, 5.5, 381, 0.97, 2203, 125,
           (0.06, 0.35, 5.3, 2.7, 12, 0.08, 0.0)),
    "MOW": ("other_ref", "municipal organic waste compost", "food_waste", None, None, 27, 1.8, 2.9, 27, 8.3, 9.3, 35, 1010, 9.2, 346, 134,
            (1.6, 1.8, 3.0, 5.7, 8.8, 1.8, 0.25)),
    "CF": ("other_ref", "charcoal fines (metallurgy)", "other", None, None, 50, 1.4, 2.3, 21, 8.0, 7.5, 24, 386, 7.3, 300, 13,
           (0.34, 0.31, 1.6, 0.05, 0.31, 0.22, 1.7)),
    "GAC": ("activated_carbon_ref", "GAC Sigma C2889", "unknown", None, None, 76, .47, .59, 8.5, 10.1, 10.4, 6.6, None, 580, 28, 2.7,
            (1.0, 1.6, 0.68, 0.29, 0.33, 1.9, 0.02)),
    "NGAC": ("activated_carbon_ref", "Norit 1240W", "unknown", None, None, 79, .38, .49, 2.3, 8.7, 10.9, 14, 1135, 964, 22, 1.9,
             (0.14, 0.02, 0.01, 0.03, 0.05, 0.04, 0.01)),
}
PFAS = ["PFBS", "PFHxA", "PFHxS", "PFOA", "PFNA", "PFOS", "PFDoDA"]
KD = {  # Table 2, L/kg (= mL/g)
    "TB": [19, 25, 115, 450, 1.2e3, 2.9e3, 5.6e4], "CE": [8, 20, 23, 35, 61, 75, 395],
    "SB": [9, 17, 22, 27, 110, 110, 1.3e3], "WH": [10, 19, 29, 41, 68, 145, 1.8e3],
    "CM": [16, 38, 47, 53, 74, 89, 185], "PC": [11, 15, 20, 30, 38, 75, 355],
    "MOW": [9, 21, 33, 41, 105, 130, 680], "CF": [8, 10, 16, 31, 42, 63, 360],
    "GAC": [8.0e3, 1.6e4, 5.3e4, 1.3e5, 1.7e5, 2.3e5, 1.7e6], "NGAC": [8.9e4, 1.2e5, 1.9e5, 2.7e5, 3.2e5, 4.3e5, 2.6e6],
}
C0 = {  # Table S2, ng/mL = ug/L ; None = from isotherm (PFOS)
    "bio": [100, 100, 100, 100, 400, 400, 500], "GAC": [2000, 2000, 2500, 2500, 4500, 4500, 5000],
    "NGAC": [2000, 2000, 2500, 2500, 4000, None, 5000],
}
PFOS_ISO_C0 = {"TB": (10, 600), "CE": (10, 600), "MOW": (10, 600), "CF": (10, 600), "NGAC": (500, 10000)}
DOSE_KG_L = 0.04


def ionic(ions, extra_na=NAN3_mM, extra_ca_cl=0.0):
    ca, mg, k, na, cl, so4, no3 = ions
    ca_mM, mg_mM, so4_mM = ca / 2 + extra_ca_cl, mg / 2, so4 / 2
    na_mM, cl_mM = na + extra_na, cl + 2 * extra_ca_cl
    I = 0.5 * (na_mM + k + 4 * ca_mM + 4 * mg_mM + cl_mM + 4 * so4_mM + no3 + extra_na)  # last term: N3-
    return dict(ca_mM=ca_mM, mg_mM=mg_mM, k_mM=k, na_mM=na_mM, cl_mM=cl_mM, so4_mM=so4_mM, no3_mM=no3,
                ionic_strength_mM=round(I, 2))


def extract(b):
    sid = b.study(study_id="S002", scope="biochar", doi="10.1016/j.chemosphere.2022.134733", first_author="Fabregat-Palau", year=2022,
                  journal="Chemosphere",
                  title="Modelling the sorption behaviour of perfluoroalkyl carboxylates and perfluoroalkane sulfonates in biochars "
                        "and other carbon-rich materials",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=1, q_replication=2, data_availability="in_paper",
                  notes="Kd (L/kg) for 7 PFAS x 10 materials, Table 2; single spike (Table S2) assumed in linear range; "
                        "PFOS linear isotherms for 5 materials. Dose 40 g/L. pH/Ca series for PFOS (Fig. 3).")
    aid = {}
    for n, (m, v) in enumerate(MAT.items(), start=1):
        cls, feed, fcls, T, th, TC, TN, TH, TO, pH, pzc, ash, med, ssa, pore, doc, ions = v
        aid[m] = b.ads(sid, n, name_in_paper=m, adsorbent_class=cls, feedstock=feed, feedstock_class=fcls,
                       commercial=m in ("GAC", "NGAC"), pyrolysis_temp_C=T, residence_time_h=th,
                       activation="none" if cls != "activated_carbon_ref" else "other", modification_class="none",
                       bet_m2_g=ssa, pore_diam_avg_nm=pore / 10 if pore else None, ph_pzc=pzc, C_wt_pct=TC, H_wt_pct=TH,
                       O_wt_pct=TO, N_wt_pct=TN, ash_wt_pct=ash, elemental_basis="dry", particle_size_um=med,
                       notes="Table 1; C = total carbon; pore width converted from Angstrom")
    base = dict(system="single_solute", matrix="synthetic_background", temp_C=19.0, dose_g_L=40.0, contact_time_h=48.0,
                equilibrium_reached=True, conc_unit="ug/L", dom_type="natural", ph_is_equilibrium=True)
    for m, v in MAT.items():
        pH, doc, ions = v[9], v[15], v[16]
        c0s = C0["GAC"] if m == "GAC" else C0["NGAC"] if m == "NGAC" else C0["bio"]
        for p, kd, c0 in zip(PFAS, KD[m], c0s):
            eid = b.exp(sid, aid[m], p, f"{aid[m]}_natural", ph=pH, doc_mg_L=doc, **ionic(ions), **base,
                        notes="0.1 % NaN3 background (Na+ and N3- added to ionic strength); DOC and soluble ions released "
                              "by the material (Tables 1, S4)")
            if c0 is None or (p == "PFOS" and m in PFOS_ISO_C0):
                lo, hi = PFOS_ISO_C0[m]
                cemin, cemax = lo / (1 + kd * DOSE_KG_L), hi / (1 + kd * DOSE_KG_L)
                loc = "Table 2; PFOS linear isotherm Fig. 2 (C0 range Sec. 2.3)"
            else:
                cemin = cemax = c0 / (1 + kd * DOSE_KG_L)
                loc = "Table 2; single spike C0 from Table S2; Ce back-calculated"
            b.iso(eid, model="linear", linear_Kd_L_kg=kd, KF_q_unit="ug/g", KF_c_unit="ug/L", ce_min=cemin, ce_max=cemax,
                  source="table", source_location=loc)
    # Fig. 3: PFOS sorption % vs pH (5, 7, 11) and Ca (natural, 10, 100 mM), C0 = 400 ng/mL, read by eye
    fig3 = {"TB": {"nat": (100, 98, 73), "10": (99.7, 99, 97), "100": (100, 100, 96)},
            "CE": {"nat": (89.6, 73, 45), "10": (90, 74, 55), "100": (94.5, 80.5, 76)}}
    doc3 = {"TB": {"nat": (10, 12, 28), "10": (10, 12, 18), "100": (10, 12, 15)},
            "CE": {"nat": (190, 260, 1090), "10": (175, 240, 800), "100": (150, 170, 240)}}
    for m in fig3:
        for ca, rems in fig3[m].items():
            for pH, r, doc in zip((5, 7, 11), rems, doc3[m][ca]):
                extra = 0.0 if ca == "nat" else float(ca)
                eid = b.exp(sid, aid[m], "PFOS", f"{aid[m]}_pH{pH}_Ca{ca}", ph=pH, doc_mg_L=doc,
                            **ionic(MAT[m][16], extra_ca_cl=extra), **{**base, "matrix": "synthetic_background"},
                            notes="Fig. 3; Ca added (salt not stated, CaCl2 assumed); DOC read from the figure line")
                b.pt(eid, 0, c0=400.0, removal_pct=r, value_qualifier="approximate", source="figure_digitized",
                     source_location="Fig. 3, bars read by eye")
    b.note(sid, "decision", "Compost (MOW) and charcoal fines (CF) kept as 'other_ref' class; GAC/NGAC as activated_carbon_ref.")
    b.note(sid, "decision", "Kd entered as linear isotherms; Ce back-calculated from C0 (Table S2) and dose 40 g/L, "
                            "so the extrapolation check uses the actual equilibrium concentration.")
    b.note(sid, "assumption", "Ca in Fig. 3 assumed added as CaCl2 (not stated). Natural-Ca DOC and ions from Tables 1/S4.")
    b.note(sid, "caution", "Fig. 3 sorption % near 100 % gives very uncertain Kd; such points are censored >99.5 % by the pipeline.")
    b.note(sid, "to_digitise", "Fig. 3C-D (compost, charcoal fines) not extracted; Fig. 2 isotherm points if needed.")
