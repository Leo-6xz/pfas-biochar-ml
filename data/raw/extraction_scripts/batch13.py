"""Batch 13: H1-queue papers B0160, B0190-B0195, B0205 (received 25 Dec 2026).
Also received: B0188 (byte-identical to the copy already excluded), Sormo 2021 (= S008, soil-only, stays excluded) and
Zhang 2026 Chem. Eng. J. 534:174984 (= B0048, already extracted) - no new entries for these."""
from batch6 import _iso_pair

EX = "exclude"
MW = {"PFOA": 414.07, "PFHxA": 314.05, "PFPeA": 264.05, "PFBA": 214.04, "PFBS": 300.10, "HFPO-DA": 330.05,
      "PFHpA": 364.06, "PFHxS": 400.12}


def _lb(r, hi=99.5):
    return (hi, "lower_bound") if r >= hi else (r, "exact")


def _kd_point(b, eid, k, c0, logkd_Lkg, dose, qual, loc, cu="ug/L"):
    """Enter a reported single-point Kd as (Ce, qe) by mass balance at the stated C0 and dose."""
    f = 10 ** logkd_Lkg / 1000.0 * dose
    ce = c0 / (1.0 + f)
    b.pt(eid, k, c0=c0, ce=round(ce, 5), qe=round((c0 - ce) / dose, 5), qe_unit="ug/g" if cu == "ug/L" else "mg/g",
         dose_g_L=dose, value_qualifier=qual, source="table", source_location=loc)


B0195_ROWS = [  # PFAS, condition, logKF, n, logKd (L/g at Caq 0.05 uM), R2 - SI Table S5
    ('PFOA', 'Base Case', 2.20, 0.13, 3.31, 0.95),
    ('PFOA', 'I = 10 mM, NaCl', 2.38, 0.19, 3.43, 0.96), ('PFOA', 'I = 50 mM, NaCl', 2.37, 0.22, 3.38, 0.99),
    ('PFOA', 'I = 100 mM, NaCl', 2.41, 0.21, 3.44, 0.98), ('PFOA', 'I = 100 mM, CaCl2', 2.71, 0.29, 3.64, 0.92),
    ('PFOA', 'SRNOM2 = 10 mg/L', 2.09, 0.26, 3.06, 0.99),
    ('PFOA', 'SRNOM2 = 10 mg/L + 1 mM CaCl2', 2.21, 0.29, 3.14, 0.97),
    ('PFOA', 'SRNOM2 = 10 mg/L + I = 100 mM, NaCl', 2.32, 0.3, 3.23, 0.99),
    ('PFOA', 'SRNOM1 = 10 mg/L', 2.1, 0.25, 3.08, 0.91), ('PFOA', 'SRHA = 10 mg/L', 2.18, 0.36, 3.01, 0.91),
    ('PFOA', 'PPHA = 10 mg/L', 2.21, 0.21, 3.24, 0.88), ('PFOA', 'SRNOM1 = 1 mg/L', 2.32, 0.2, 3.35, 0.95),
    ('PFOA', 'SRHA = 1 mg/L', 2.28, 0.25, 3.26, 0.97), ('PFOA', 'PPHA = 1 mg/L', 2.31, 0.22, 3.32, 0.95),
    ('PFOA', 'Base Case + CMC', 2.36, 0.22, 3.38, 0.98), ('PFOA', 'CMC + SRNOM2', 2.16, 0.27, 3.11, 0.99),
    ('PFHxA', 'Base Case', 1.89, 0.26, 2.84, 0.88), ('PFHxA', 'I = 100 mM, NaCl', 1.66, 0.5, 2.32, 0.96),
    ('PFHxA', 'I = 100 mM, CaCl2', 1.77, 0.45, 2.49, 0.97), ('PFHxA', 'SRNOM2 = 10 mg/L', 1.22, 0.23, 2.22, 0.85),
    ('PFHxA', 'SRNOM2 = 10 mg/L + 1 mM CaCl2', 1.48, 0.4, 2.27, 0.97),
    ('PFPeA', 'Base Case', 1.72, 0.52, 2.34, 0.96), ('PFPeA', 'I = 100 mM, NaCl', 1.24, 0.72, 1.61, 0.99),
    ('PFPeA', 'I = 100 mM, CaCl2', 1.09, 0.73, 1.44, 0.99), ('PFPeA', 'SRNOM2 = 10 mg/L', 0.81, 0.52, 1.43, 0.94),
    ('PFPeA', 'SRNOM2 = 10 mg/L + 1 mM CaCl2', 0.92, 0.51, 1.57, 0.98),
    ('PFPeA', 'SRNOM2 = 10 mg/L + I = 100 mM, NaCl', 0.82, 0.82, 1.06, 0.99),
    ('PFPeA', 'SRNOM1 = 10 mg/L', 0.94, 0.52, 1.57, 0.94), ('PFPeA', 'SRHA = 10 mg/L', 1.39, 0.52, 2.01, 0.97),
    ('PFPeA', 'PPHA = 10 mg/L', 1.51, 0.51, 2.15, 0.98), ('PFPeA', 'SRNOM1 = 1 mg/L', 1.41, 0.49, 2.08, 0.97),
    ('PFPeA', 'SRHA = 1 mg/L', 1.47, 0.48, 2.16, 0.97), ('PFPeA', 'PPHA = 1 mg/L', 1.48, 0.51, 2.11, 0.96),
    ('PFPeA', 'Base Case + CMC', 1.73, 0.45, 2.44, 0.97), ('PFPeA', 'CMC + SRNOM2', 0.98, 0.65, 1.44, 0.99),
    ('PFPeA', 'CMC + I = 100 mM, NaCl', 1.23, 0.68, 1.65, 0.99),
    ('PFBA', 'Base Case', 1.14, 0.64, 1.61, 0.98), ('PFBA', 'I = 10 mM, NaCl', 0.92, 0.67, 1.35, 0.99),
    ('PFBA', 'I = 50 mM, NaCl', 0.56, 0.77, 0.86, 0.99), ('PFBA', 'I = 100 mM, NaCl', 0.5, 1.03, 0.46, 0.97),
    ('PFBA', 'I = 100 mM, CaCl2', 0.84, 1.01, 0.82, 1.0), ('PFBA', 'SRNOM2 = 10 mg/L', 0.09, 1.62, -0.71, 0.94),
    ('HFPO-DA', 'Base Case', 1.99, 0.3, 2.9, 0.98), ('HFPO-DA', 'I = 10 mM, NaCl', 1.92, 0.34, 2.78, 0.99),
    ('HFPO-DA', 'I = 50 mM, NaCl', 1.76, 0.46, 2.46, 0.99), ('HFPO-DA', 'I = 100 mM, NaCl', 1.67, 0.44, 2.41, 0.96),
    ('HFPO-DA', 'I = 100 mM, CaCl2', 1.78, 0.46, 2.48, 0.99), ('HFPO-DA', 'SRNOM2 = 10 mg/L', 1.26, 0.5, 1.91, 1.0),
    ('HFPO-DA', 'SRNOM2 = 10 mg/L + 1 mM CaCl2', 1.24, 0.49, 1.91, 0.97),
    ('HFPO-DA', 'Base Case + CMC', 1.99, 0.36, 2.82, 0.95), ('HFPO-DA', 'CMC + SRNOM2', 1.33, 0.52, 1.96, 0.99),
    ('PFBS', 'Base Case', 1.97, 0.32, 2.86, 0.97), ('PFBS', 'I = 100 mM, NaCl', 1.72, 0.49, 2.38, 0.98),
    ('PFBS', 'I = 100 mM, CaCl2', 1.71, 0.41, 2.49, 0.96), ('PFBS', 'SRNOM2 = 10 mg/L', 1.38, 0.34, 2.23, 0.97),
    ('PFBS', 'SRNOM2 = 10 mg/L + 1 mM CaCl2', 1.43, 0.39, 2.26, 0.98),
    ('PFBS', 'SRNOM2 = 10 mg/L + I = 100 mM, NaCl', 2.0, 0.5, 2.07, 0.99),
    ('PFBS', 'SRNOM1 = 10 mg/L', 1.42, 0.38, 2.22, 0.98), ('PFBS', 'SRHA = 10 mg/L', 1.66, 0.31, 2.55, 0.95),
    ('PFBS', 'PPHA = 10 mg/L', 1.73, 0.27, 2.68, 0.89), ('PFBS', 'SRNOM1 = 1 mg/L', 1.74, 0.31, 2.64, 0.96),
    ('PFBS', 'SRHA = 1 mg/L', 1.8, 0.29, 2.72, 0.96), ('PFBS', 'PPHA = 1 mg/L', 1.88, 0.35, 2.72, 0.9),
    ('PFBS', 'Base Case + CMC', 2.0, 0.31, 2.9, 0.97), ('PFBS', 'CMC + SRNOM2', 1.44, 0.39, 2.22, 0.99),
]


def _b0195_chem(cond):
    """Water chemistry for a B0195 condition string (base: 1 mM NaHCO3, pH 7.5)."""
    w = dict(na_mM=1.0, hco3_mM=1.0, cl_mM=0.0, ca_mM=0.0, doc_mg_L=0.0, dom_type="none")
    if "I = 10 mM, NaCl" in cond:
        w.update(na_mM=10.0, cl_mM=9.0)
    if "I = 50 mM, NaCl" in cond:
        w.update(na_mM=50.0, cl_mM=49.0)
    if "I = 100 mM, NaCl" in cond:
        w.update(na_mM=100.0, cl_mM=99.0)
    if "I = 100 mM, CaCl2" in cond:
        w.update(ca_mM=33.0, cl_mM=66.0)
    if "1 mM CaCl2" in cond:
        w.update(ca_mM=1.0, cl_mM=2.0)
    for tag, dt in (("SRNOM2", "srnom"), ("SRNOM1", "srnom"), ("SRHA", "humic_acid"), ("PPHA", "humic_acid")):
        if tag in cond:
            mg = 10.0 if "10 mg/L" in cond else 1.0
            w.update(doc_mg_L=mg / 2.0, dom_type=dt)
    if cond == "CMC + SRNOM2":
        w.update(doc_mg_L=5.0, dom_type="srnom")
    return w


def extract(b):
    # ======================================================== B0160 Roman 2025 (Chem. Eng. Sci.) bio-based adsorbents
    sid = b.study(study_id="B0160", scope="biochar", doi="10.1016/j.ces.2025.121215", first_author="Roman", year=2025,
                  journal="Chemical Engineering Science", title="Assessing the viability of bio-based adsorbents for "
                  "PFAS removal", screen_decision="include", extractor="CL", q_equilibrium_verified=2,
                  q_analytical=2, q_controls=2, q_characterisation=0, q_replication=2, data_availability="in_paper",
                  notes="Miscanthus lignin, lignin carbonised at 600 C under N2, and Norit CASP-F (AC). 4-PFAS mixture "
                        "(PFBA, PFBS, PFOA, PFOS) at 50-1000 ng/L each (PFOA 10x for carbonised lignin), 15 mL, pH 5.3 "
                        "unadjusted, >=100 h; linear isotherms (Table 3) in 100 mM KCl. Lignin 1.26 g (84 g/L), "
                        "carbonised lignin 12.3 mg (0.82 g/L); AC dose not given - not entered. Ionic-strength series "
                        "(Table 4) on a second carbonised-lignin batch (SSA 10.7 vs 140 m2/g): linear PFBA/PFBS, "
                        "Langmuir PFOA/PFOS (KD, Nmax -> qmax = Nmax, KL = KD/Nmax), C0 50-1600 ng/L. No pore volumes.")
    a_lig = b.ads(sid, 1, name_in_paper="Miscanthus lignin", adsorbent_class="other_ref", feedstock="miscanthus lignin",
                  feedstock_class="grass", activation="none", modification_class="none", bet_m2_g=5.1,
                  particle_size_um=1000.0, notes="uncarbonised lignin (not a char)")
    a_cl1 = b.ads(sid, 2, name_in_paper="Carbonized lignin (140 m2/g batch)", adsorbent_class="pristine_biochar",
                  feedstock="miscanthus lignin", feedstock_class="grass", pyrolysis_temp_C=600.0, activation="none",
                  modification_class="none", bet_m2_g=140.0, notes="Table 1 / Fig. 3 caption (batch variability)")
    a_cl2 = b.ads(sid, 3, name_in_paper="Carbonized lignin (10.7 m2/g batch)", adsorbent_class="pristine_biochar",
                  feedstock="miscanthus lignin", feedstock_class="grass", pyrolysis_temp_C=600.0, activation="none",
                  modification_class="none", bet_m2_g=10.7, particle_size_um=10.0, notes="Table 1 / Fig. 5 caption")
    t3 = {"PFBA": (9.18e-3, .310), "PFBS": (1.95e-3, .335), "PFOA": (1.23e-2, 1.40), "PFOS": (8.26e-2, 3.59)}
    for aid, dose, j in ((a_lig, 84.0, 0), (a_cl1, .82, 1)):
        for p, kds in t3.items():
            c0x = 10.0 if (j == 1 and p == "PFOA") else 1.0
            eid = b.exp(sid, aid, p, f"{aid}_T3", system="mixture", n_pfas_in_mixture=4, matrix="synthetic_background",
                        ph=5.3, temp_C=20.0, ionic_strength_mM=100.0, k_mM=100.0, cl_mM=100.0, dose_g_L=dose,
                        contact_time_h=100.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=.05 * c0x,
                        c0_max=1.0 * c0x, notes="100 mM KCl; room temperature assumed 20 C")
            _iso_pair(b, eid, [("linear", (kds[j],), None)], .05 * c0x, 1.0 * c0x, dose, "ug/g", "ug/L", "Table 3")
    t4 = {"PFBA": {0: ("linear", (.18,)), 100: ("linear", (.40,))},
          "PFBS": {0: ("linear", (.29,)), 100: ("linear", (.29,))},
          "PFOA": {0: ("langmuir", (8.118, 4.3 / 8.118)), 100: ("langmuir", (13.611, 4.3 / 13.611))},
          "PFOS": {0: ("langmuir", (2.509, 72 / 2.509)), 100: ("langmuir", (2.222, 139 / 2.222))}}
    for p, d in t4.items():
        for ism, (model, par) in d.items():
            eid = b.exp(sid, a_cl2, p, f"{a_cl2}_I{ism}", system="mixture", n_pfas_in_mixture=4,
                        matrix="deionized" if ism == 0 else "synthetic_background", ph=5.3, temp_C=20.0,
                        ionic_strength_mM=float(ism), k_mM=float(ism), cl_mM=float(ism), dose_g_L=.82,
                        contact_time_h=100.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=.05, c0_max=1.6,
                        notes="KCl ionic strength series")
            _iso_pair(b, eid, [(model, par, None)], .05, 1.6, .82, "ug/g", "ug/L",
                      "Table 4 (Langmuir Nmax ng/g -> ug/g; KL = KD/Nmax)")

    # ======================================================== B0190 Zhang 2025 (JHM) glucose-derived ZnCl2 porous carbon
    sid = b.study(study_id="B0190", scope="ac_extension", doi="10.1016/j.jhazmat.2025.140063", first_author="Zhang",
                  year=2025, journal="Journal of Hazardous Materials",
                  title="Pore structure modulation and surface functionalization boosted adsorption of PFAS on porous "
                        "carbon: Experimental and theoretical investigations",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=1, q_controls=2,
                  q_characterisation=0, q_replication=1, data_availability="supplementary",
                  notes="Glucose hydrochar (200 C 7 h) + ZnCl2 (ratio x) pyrolysed 400-600 C 1 h, HCl washed. Pure-"
                        "carbohydrate precursor -> scope ac_extension. PFOA isotherms (SI Table S2): 10 mg in 50 mL "
                        "(0.2 g/L), C0 50-400 mg/L, pH 3, UV-Vis. PFBS/PFHxS >99 % at 500 ng/L on Glu-Zn4-500 (0.2 "
                        "g/L, text). Pore volumes only in figures (SSA >3500 m2/g for Glu-Zn4-500).")
    fits = {4: ((1161.57, .0057, .9355), (29.46, 1.75, .9618)), 5: ((893.8318, .009982, .8756), (63.3, 2.39, .9327)),
            8: ((900.0078, .008129, .9671), (42.8, 2.09, .9952))}
    for n, (x, (L, F)) in enumerate(fits.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=f"Glu-Zn{x}-500", adsorbent_class="activated_biochar", feedstock="glucose",
                    feedstock_class="other", pyrolysis_temp_C=500.0, residence_time_h=1.0, activation="chemical_zncl2",
                    activation_temp_C=500.0, modification_class="none", bet_m2_g=3500.0 if x == 4 else None,
                    notes="HTC 200 C 7 h; ZnCl2:glucose = %d" % x)
        eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=3.0, temp_C=25.0,
                    dose_g_L=.2, equilibrium_reached=True, conc_unit="mg/L", c0_min=50.0, c0_max=400.0,
                    notes="initial pH 3 (Text S1)")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", (F[0], 1 / F[1]), F[2])], 50.0, 400.0, .2,
                  "mg/g", "mg/L", "SI Table S2")
        if x == 4:
            for p in ("PFBS", "PFHxS"):
                e2 = b.exp(sid, aid, p, f"{aid}_500ng", system="mixture", n_pfas_in_mixture=3, matrix="deionized",
                           temp_C=25.0, dose_g_L=.2, equilibrium_reached=True, conc_unit="ug/L", c0_min=.5,
                           c0_max=.5, notes="PFBS/PFHxS/PFOS 500 ng/L")
                b.pt(e2, 1, c0=.5, removal_pct=99.0, dose_g_L=.2, value_qualifier="lower_bound", source="text",
                     source_location="Section 3.3.1 ('>99 %')")

    # ======================================================== B0191 Selmi 2024 (JECE) steam-activated wood charcoal
    sid = b.study(study_id="B0191", scope="biochar", doi="10.1016/j.jece.2024.114855", first_author="Selmi", year=2024,
                  journal="Journal of Environmental Chemical Engineering",
                  title="Enhancing micropollutant removal efficiency using sustainable activated charcoal",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="supplementary",
                  notes="Wood-waste charcoal steam-activated 850 C 2 h (AC850C-2h; Vmic 0.419 cm3/g). PFOS/PFOA/PFHxA "
                        "isotherms at 0.2 g/L, 24 h, UPLC-MS/MS: C0 5-400 / 5-500 / 10-1000 mg/L (SI Table S4). PFHxA "
                        "Freundlich exponent >1 (nF 0.84) and Langmuir unbounded. Kinetic end points (Table 1 / SI "
                        "Table S3) entered as single points. Temperature and pH not stated.")
    aid = b.ads(sid, 1, name_in_paper="AC850C-2h", adsorbent_class="activated_biochar", feedstock="wood waste charcoal",
                feedstock_class="wood", activation="physical_steam", activation_temp_C=850.0, modification_class="none",
                bet_m2_g=1110.0, v_total_cm3_g=.630, v_micro_cm3_g=.419, v_meso_cm3_g=.211,
                frac_pores_lt_2nm=round(.419 / .630, 3), pore_method="unknown", ph_pzc=9.3, particle_size_um=1000.0,
                notes="SI Tables S1, S5; 2 h activation (burn-off 56 %)")
    iso = {"PFOS": (5.0, 400.0, (674.32, .10, .8665), (196.24, 1 / 4.44, .8467)),
           "PFOA": (5.0, 500.0, (3549.80, .01, .8662), (106.25, 1 / 1.59, .8233)),
           "PFHxA": (10.0, 1000.0, None, (1.83, 1 / .84, .9828))}
    for p, (lo, hi, L, F) in iso.items():
        eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=22.0, dose_g_L=.2,
                    contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=lo, c0_max=hi,
                    notes="temperature not stated (22 C assumed)")
        fl = ([("langmuir", L[:2], L[2])] if L else []) + [("freundlich", F[:2], F[2])]
        _iso_pair(b, eid, fl, lo, hi, .2, "mg/g", "mg/L", "SI Table S4")
    for p, c0, dose, q in (("PFOS", 4.80, .2, 23.94), ("PFOA", 5.10, 1.0, 4.99), ("PFHxA", 15.80, .2, 74.62)):
        eid = b.exp(sid, aid, p, f"{aid}_kin", system="single_solute", matrix="deionized", temp_C=22.0, dose_g_L=dose,
                    equilibrium_reached=True, conc_unit="mg/L", c0_min=c0, c0_max=c0, notes="kinetic end point")
        r = q * dose / c0 * 100
        v, qual = _lb(r)
        b.pt(eid, 1, c0=c0, removal_pct=round(v, 2), dose_g_L=dose, value_qualifier=qual, source="supplementary",
             source_location=f"Table 1 / SI Table S3 (Qe,exp {q} mg/g)")
    b.note(sid, "caution", "PFOS kinetic Qe (23.94 mg/g at 4.80 mg/L, 0.2 g/L) is 99.75 % of the mass-balance maximum "
                           "- entered as >=99.5 % removal.")

    # ======================================================== B0192 Wang 2025 (RCR) quaternized cork carbon
    sid = b.study(study_id="B0192", scope="biochar", doi="10.1016/j.resconrec.2025.108488", first_author="Wang",
                  year=2025, journal="Resources, Conservation & Recycling",
                  title="Quaternized hierarchical porous activated carbon derived from waste cork for efficient "
                        "adsorption of per-/polyfluoroalkyl substances",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="supplementary",
                  notes="Waste cork carbonised, KOH 1:5 at 850 C 2 h, HCl washed (CAC), then grafted with DAC "
                        "(quaternary ammonium silane, 0.02-0.2 %). PFOA isotherms 20-400 mg/L, 0.25 g/L (SI Table S3; "
                        "Freundlich 'n' is the exponent). PFOA 99.7 % at 500 ng/L on CAC-N-0.02; tap water CAC-N-0.02 "
                        ">88.5 %, CAC 81.4 %. Chain-length test (Fig. 4d: PFBA-PFOS at 500 ng/L) not digitised: the "
                        "broken upper y-axis has only one labelled tick.")
    t1 = {"CAC": (3224, 1.82, .99, .83, 2.44, None, (764.26, .04, .9378), (106.82, .37, .9296)),
          "CAC-N-0.02": (2554, 1.48, .88, .60, 2.31, "0.02 %", (828.74, .05, .9463), (120.67, .36, .9355)),
          "CAC-N-0.05": (1421, .83, .47, .36, 2.32, "0.05 %", (676.29, .05, .9121), (109.50, .34, .9075)),
          "CAC-N-0.1": (808, .46, .25, .21, 2.26, "0.1 %", (490.54, .09, .9720), (106.83, .29, .9591)),
          "CAC-N-0.2": (122, .09, .06, .03, 2.85, "0.2 %", (423.13, .13, .9065), (108.91, .27, .9482))}
    aids = {}
    for n, (name, (s, vt, vmi, vme, d, dac, L, F)) in enumerate(t1.items(), start=1):
        aids[name] = b.ads(sid, n, name_in_paper=name,
                           adsorbent_class="modified_biochar" if dac else "activated_biochar", feedstock="waste cork",
                           feedstock_class="wood", activation="chemical_koh", activation_temp_C=850.0,
                           modification_class="amine_or_quaternary_ammonium" if dac else "none",
                           modifier_agent=f"DAC quaternary ammonium silane {dac}" if dac else None, bet_m2_g=float(s),
                           v_total_cm3_g=vt, v_micro_cm3_g=vmi, v_meso_cm3_g=vme, pore_diam_avg_nm=d,
                           frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="unknown", notes="SI Table S1")
        eid = b.exp(sid, aids[name], "PFOA", f"{aids[name]}_iso", system="single_solute", matrix="deionized",
                    temp_C=25.0, dose_g_L=.25, equilibrium_reached=True, conc_unit="mg/L", c0_min=20.0, c0_max=400.0,
                    notes="pH and temperature not stated")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 20.0, 400.0, .25, "mg/g", "mg/L",
                  "SI Table S3")
    for k, (name, mx, r, qual) in enumerate((("CAC-N-0.02", "deionized", 99.5, "lower_bound"),
                                             ("CAC-N-0.02", "drinking_water", 88.5, "lower_bound"),
                                             ("CAC", "drinking_water", 81.4, "exact")), start=1):
        eid = b.exp(sid, aids[name], "PFOA", f"{aids[name]}_500ng_{mx}", system="single_solute", matrix=mx,
                    temp_C=25.0, dose_g_L=.25, equilibrium_reached=True, conc_unit="ug/L", c0_min=.5, c0_max=.5)
        b.pt(eid, 1, c0=.5, removal_pct=r, dose_g_L=.25, value_qualifier=qual, source="text",
             source_location="Sections 3.2.2 and 3.2.5")

    # ======================================================== B0193 Prola 2026 (Sep. Purif. Technol.) N/S-modified BAX
    sid = b.study(study_id="B0193", scope="ac_extension", doi="10.1016/j.seppur.2026.138354", first_author="Prola",
                  year=2026, journal="Separation and Purification Technology",
                  title="Weighting the roles of heteroatom-imposed interactions in adsorption of Perfluorobutanoic "
                        "acid on S and/or N- modified activated carbons",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=1, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="in_paper",
                  notes="Commercial wood-based H3PO4 AC (BAX-1500) modified with HNO3, thiourea, NH3 or H2S at 600 C. "
                        "PFBA isotherms (Sips) at pH 3.6, 20 mg carbon, 5 h; dose (volume) not legible in the text. "
                        "Table 2 Qe at Ce 0.05 and 0.2 mmol/L entered as fit-interpolated (Ce, qe) points. Table 1 "
                        "gives V<0.7 nm, Vmic, Vmeso, Vt.")
    t1 = {"BAX": (2132, .06, .64, .88, 1.52, "none", None, 6.4, (.02, .08)),
          "BAXT6": (1386, .13, .48, .44, .92, "heteroatom_doping_n_s", "thiourea, 600 C N2", 7.2, (.03, .13)),
          "BAXO": (1225, .14, .46, .31, .77, "oxidation", "HNO3 oxidation", 3.3, (.01, .02)),
          "BAXOT6": (718, .16, .32, .09, .41, "heteroatom_doping_n_s", "HNO3 then thiourea, 600 C", 6.1, (.02, .06)),
          "BAXN6": (1829, .08, .57, .70, 1.30, "heteroatom_doping_n_s", "NH3 gas 600 C", 7.0, (.03, .11)),
          "BAXS6": (1875, .08, .58, .72, 1.27, "heteroatom_doping_n_s", "H2S gas 600 C", 7.3, (.04, .11))}
    for n, (name, (s, vu, vmi, vme, vt, mod, agent, phs, qs)) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_carbon_ref", commercial=True,
                    feedstock="wood (BAX-1500)", feedstock_class="wood", activation="chemical_h3po4",
                    modification_class=mod, modifier_agent=agent, bet_m2_g=float(s), v_total_cm3_g=vt,
                    v_micro_cm3_g=vmi, v_meso_cm3_g=vme, frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="unknown",
                    notes=f"Table 1 (ultramicropores <0.7 nm {vu} cm3/g); surface pH {phs} (SI Table S1)")
        eid = b.exp(sid, aid, "PFBA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=3.6, temp_C=22.0,
                    contact_time_h=5.0, equilibrium_reached=True, conc_unit="mg/L",
                    notes="dose not legible (20 mg carbon); room temperature assumed")
        for k, (ce_mM, q) in enumerate(zip((.05, .2), qs), start=1):
            b.pt(eid, k, ce=round(ce_mM * MW["PFBA"], 3), qe=round(q * MW["PFBA"], 3), qe_unit="mg/g",
                 value_qualifier="approximate", source="table",
                 source_location="Table 2 (Qe from Sips fit at Ce 0.05 / 0.2 mmol/L)")

    # ======================================================== B0194 Meservey 2026 (JHM) six colloidal ACs
    sid = b.study(study_id="B0194", scope="ac_extension", doi="10.1016/j.jhazmat.2026.141462", first_author="Meservey",
                  year=2026, journal="Journal of Hazardous Materials",
                  title="Competitive adsorption of per- and polyfluoroalkyl substances (PFAS) on activated carbon: "
                        "Impact of activated carbon and PFAS properties",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=2, q_replication=2, data_availability="in_paper",
                  notes="Six colloidal ACs (lignite, bituminous, coconut, 3 purified bituminous). Single-solute PFOA, "
                        "PFOS, PFBS isotherms (Table 2): 0.2 g/L (1 mL of 2 mg/mL slurry in 10 mL), C0 10-10000 ug/L, "
                        "synthetic groundwater (TDS 373 mg/L, I 8.54 mM), 7 d. Freundlich 'n' is the exponent. "
                        "Mixture / NOM experiments fitted only with competitive models - not entered. File named "
                        "2023 but the paper is 2026.")
    t1 = {"L": ("lignite coal", 573, 12.1, 27.5, .66, .20, .46, 590),
          "B": ("bituminous coal", 980, 10.3, 8.4, .57, .32, .25, 915),
          "C": ("coconut shell", 1297, 9.7, 4.4, .92, .69, .23, 1804),
          "PB-1": ("purified bituminous coal", 1021, 10.8, 11.7, .66, .44, .22, 1153),
          "PB-2": ("purified bituminous coal", 1119, 10.8, 11.5, .70, .44, .26, 1167),
          "PB-3": ("purified bituminous coal", 909, 11.0, 10.2, .56, .35, .21, 946)}
    t2 = {"PFOA": {"L": ((2466, .39, .907), (44681, .0043, .961)), "B": ((19706, .34, .939), (105067, .0879, .997)),
                   "C": ((11868, .32, .920), (85326, .0247, .974)), "PB-1": ((5375, .38, .935), (62282, .0137, .987)),
                   "PB-2": ((4569, .32, .931), (32651, .0317, .992)), "PB-3": ((8437, .32, .965), (43661, .0881, .999))},
          "PFOS": {"L": ((10418, .32, .930), (41880, .2090, .999)), "B": ((21310, .53, .983), (44186, 1.256, .974)),
                   "C": ((45939, .41, .978), (96393, 1.175, .999)), "PB-1": ((19622, .74, .945), None),
                   "PB-2": ((37486, .88, .985), None), "PB-3": ((25542, .26, .933), (33579, 5.638, .940))},
          "PFBS": {"L": ((214, .44, .980), (12385, .0006, .963)), "B": ((2474, .29, .967), (28212, .0040, .995)),
                   "C": ((1152, .37, .972), (24924, .0024, .994)), "PB-1": ((3240, .28, .933), (25957, .0114, .995)),
                   "PB-2": ((1991, .34, .991), (33042, .0027, .973)), "PB-3": ((1582, .35, .989), (25066, .0043, .971))}}
    aids = {}
    for n, (name, (fs, iod, sph, ash, vt, vmi, vme, s)) in enumerate(t1.items(), start=1):
        aids[name] = b.ads(sid, n, name_in_paper=f"AC {name}", adsorbent_class="activated_carbon_ref", commercial=True,
                           feedstock=fs, feedstock_class="nutshell_husk" if name == "C" else "other",
                           activation="other", modification_class="none", bet_m2_g=float(s), v_total_cm3_g=vt,
                           v_micro_cm3_g=vmi, v_meso_cm3_g=vme, frac_pores_lt_2nm=round(vmi / vt, 3),
                           pore_method="unknown", ash_wt_pct=ash, particle_size_um=1.0,
                           notes=f"Table 1; iodine number {iod}; slurry pH {sph}; colloidal (D50 ~1 um)")
    for p, d in t2.items():
        for name, (F, L) in d.items():
            eid = b.exp(sid, aids[name], p, f"{aids[name]}_iso", system="single_solute", matrix="synthetic_background",
                        ionic_strength_mM=8.54, temp_C=22.0, dose_g_L=.2, contact_time_h=168.0,
                        equilibrium_reached=True, conc_unit="ug/L", c0_min=10.0, c0_max=10000.0)
            fl = [("freundlich", F[:2], F[2])] + ([("langmuir", L[:2], L[2])] if L else [])
            _iso_pair(b, eid, fl, 10.0, 10000.0, .2, "ug/g", "ug/L", "Table 2")

    # ======================================================== B0195 Mole 2024 (JHM) colloidal AC, short-chain PFAA
    sid = b.study(study_id="B0195", scope="ac_extension", doi="10.1016/j.jhazmat.2024.134746", first_author="Mole",
                  year=2024, journal="Journal of Hazardous Materials",
                  title="Groundwater solutes influence the adsorption of short-chain perfluoroalkyl acids (PFAA) to "
                        "colloidal activated carbon and impact performance for in situ groundwater remediation",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=1, q_replication=1, data_availability="supplementary",
                  notes="Colloidal AC (Intraplex). Single-solute isotherms, 72 h, base 1 mM NaHCO3 pH 7.5, plus NaCl / "
                        "CaCl2 ionic strength, four DOM types (1 or 10 mg/L, ~50 % C) and CMC. The authors' log Kd at "
                        "Caq 0.05 uM (SI Table S5, L/g) entered as (Ce, qe) points; CAC dose not stated. 'I = 100 mM, "
                        "CaCl2' read as ionic strength 100 mM (33 mM CaCl2). DOC taken as half the DOM mass.")
    aid = b.ads(sid, 1, name_in_paper="CAC (Intraplex)", adsorbent_class="activated_carbon_ref", commercial=True,
                feedstock="unknown", feedstock_class="unknown", activation="other", modification_class="none",
                bet_m2_g=983.0, v_micro_cm3_g=.29, pore_diam_avg_nm=3.5, ph_pzc=9.5, particle_size_um=.5,
                pore_method="unknown", notes="Section 3.1 (PZC unwashed 9.5; IEP ~4.5)")
    for k, (p, cond, lkf, n, lkd, r2) in enumerate(B0195_ROWS, start=1):
        w = _b0195_chem(cond)
        ce = .05 * MW[p]
        eid = b.exp(sid, aid, p, f"{aid}_{k:02d}", system="single_solute",
                    matrix="synthetic_background" if (w["na_mM"] > 1 or w["ca_mM"] or w["doc_mg_L"] or "CMC" in cond)
                    else "deionized", ph=7.5, temp_C=22.0, contact_time_h=72.0, equilibrium_reached=True,
                    conc_unit="ug/L", notes=f"{cond}; Freundlich logKF {lkf}, n {n}, R2 {r2}", **w)
        b.pt(eid, 1, ce=round(ce, 3), qe=round(10 ** lkd * ce, 3), qe_unit="ug/g", value_qualifier="approximate",
             source="supplementary", source_location="SI Table S5 (log Kd at Caq 0.05 uM from Freundlich fit)")

    # ======================================================== B0205 Wang 2023 (Water Res.) PPAO softwood biochars
    sid = b.study(study_id="B0205", scope="biochar", doi="10.1016/j.watres.2022.119467", first_author="Wang", year=2023,
                  journal="Water Research",
                  title="Enhancement of per- and polyfluoroalkyl substances removal from water by pyrogenic carbons: "
                        "Tailoring carbon surface chemistry and pore properties",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=2,
                  q_characterisation=2, q_replication=2, data_availability="supplementary",
                  notes="Softwood shavings 300/400/600 C 2 h, with/without post-pyrolysis air oxidation (PPAO, 400 C "
                        "30 min). Table 1 single-point log KD (duplicates) for a 6-PFAS mixture (PFPeA 1.32, GenX "
                        "0.871, PFHpA 1.24, PFOA 1.57, PFBS 0.647, PFHxS 0.666 uM), 16 g/L, 2 d, 22 C, 1 mM NaCl + 1 "
                        "mM NaHCO3 pH 7.4. Entered as (Ce, qe) by mass balance; BDL omitted; values flagged as lower "
                        "limits entered as lower bounds. Micropore volume = CO2-DFT pore volume (SI Table S1). pDADMAC "
                        "(PD) series only in figures.")
    t1 = {"SW300": (300, False, 71.4, 4.67, 23.8, 219, .069, 4.89, .00627),
          "SW300-PPAO": (300, True, 67.8, 1.82, 27.0, 671, .178, 312, .185),
          "SW400": (400, False, 75.7, 3.14, 17.8, 395, .106, 3.04, .00454),
          "SW400-PPAO": (400, True, 71.0, 1.69, 23.6, 689, .184, 335, .194),
          "SW600": (600, False, 86.9, 1.82, 6.41, 698, .188, 344, .188),
          "SW600-PPAO": (600, True, 77.9, 1.43, 14.6, 811, .231, 654, .384)}
    kd = {  # PFPeA, GenX, PFHpA, PFOA, PFBS, PFHxS: (rep1, rep2); None = BDL; values ending '+' = lower limit
        "SW300": ((None, .321), (-.0179, .596), (.503, .919), (1.27, 1.16), (.955, 1.01), (2.17, 1.95)),
        "SW300-PPAO": ((None, None), (.731, .653), (1.96, 1.79), (3.49, 3.15), (2.73, 2.43), ("4.22+", "4.32+")),
        "SW400": ((.829, .370), (.691, .354), (1.03, .706), (1.02, 1.05), (.956, .902), (1.10, 1.60)),
        "SW400-PPAO": ((.148, -.405), (.769, .644), (1.85, 1.24), (3.21, 2.02), (2.35, 1.51), ("4.02+", 3.91)),
        "SW600": ((.432, .967), (.669, .996), (1.10, 1.35), (1.61, 1.66), (1.01, 1.25), (1.40, 1.43)),
        "SW600-PPAO": ((2.04, 2.20), (2.47, 2.71), (3.75, "3.89+"), ("4.29+", "3.99+"), (3.02, 3.37), ("4.32+", "4.02+"))}
    c0 = {"PFPeA": 1.32, "HFPO-DA": .871, "PFHpA": 1.24, "PFOA": 1.57, "PFBS": .647, "PFHxS": .666}
    for n, (name, (T, ox, C, H, O, sco2, vco2, sn2, vn2)) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="modified_biochar" if ox else "pristine_biochar",
                    feedstock="softwood shavings", feedstock_class="wood", pyrolysis_temp_C=float(T),
                    residence_time_h=2.0, activation="physical_air" if ox else "none",
                    activation_temp_C=400.0 if ox else None, modification_class="oxidation" if ox else "none",
                    modifier_agent="post-pyrolysis air oxidation 400 C 30 min" if ox else None, bet_m2_g=float(sn2),
                    co2_ssa_m2_g=float(sco2), v_micro_cm3_g=vco2, v_total_cm3_g=vn2, pore_method="DFT/NLDFT",
                    C_wt_pct=C, H_wt_pct=H, O_wt_pct=O, elemental_basis="unknown",
                    notes="SI Table S1 (v_micro = CO2-DFT pore volume; v_total = N2 pore volume)")
        for (p, c0uM), vals in zip(c0.items(), kd[name]):
            c0ug = round(c0uM * MW[p], 2)
            eid = b.exp(sid, aid, p, f"{aid}_mix", system="mixture", n_pfas_in_mixture=6, matrix="synthetic_background",
                        ph=7.4, temp_C=22.0, na_mM=2.0, cl_mM=1.0, hco3_mM=1.0, dose_g_L=16.0, contact_time_h=48.0,
                        equilibrium_reached=True, conc_unit="ug/L", c0_min=c0ug, c0_max=c0ug,
                        notes="2-day single-point KD; 1 mM NaCl + 1 mM NaHCO3")
            for k, v in enumerate(vals, start=1):
                if v is None:
                    continue
                qual = "lower_bound" if isinstance(v, str) else "exact"
                _kd_point(b, eid, k, c0ug, float(str(v).rstrip("+")), 16.0, qual, f"Table 1 (replicate {k})")
