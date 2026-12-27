"""Batch 17: B0136-B0140, B0143, B0147-B0151 (received 25 Dec 2026)."""
from batch6 import _iso_pair

EX = "exclude"


def _q(r):
    if r >= 99.5:
        return 99.5, "lower_bound"
    if r <= 2.0:
        return 2.0, "upper_bound"
    return r, "approximate"


def _ex(b, sid, doi, au, yr, jr, title, reason, notes):
    b.study(study_id=sid, scope="biochar", doi=doi, first_author=au, year=yr, journal=jr, title=title,
            screen_decision=EX, exclusion_reason=reason, extractor="CL", notes=notes)


def extract(b):
    # ======================================================== B0136 Lin 2025 (CEJ) modified wheat-straw biochars
    sid = b.study(study_id="B0136", scope="biochar", doi="10.1016/j.cej.2025.168638", first_author="Lin", year=2025,
                  journal="Chemical Engineering Journal",
                  title="Rapid and efficient removal of aqueous perfluorooctane sulfonate at environmentally relevant "
                        "concentrations using photoregenerable modified biochar", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=2,
                  q_replication=2, data_availability="in_paper",
                  notes="Wheat straw 600 C 2 h (biochar); washed with H2O / 1 M HCl / 0.1 M NaOH (WBC, HBC, NBC), then "
                        "re-calcined 550 C 3 h under N2 (WBCC, HBCC, NBCC). PFOS only (LC-MS/MS). Screening at 100 ug/L, "
                        "pH 7, 24 h: 0.30 g/L for uncalcined chars (text values) and 0.10 g/L for calcined chars (text "
                        "values); calcined chars at 0.30 g/L only '>95.6 %' (not entered). NBCC isotherm 10-1000 ug/L at "
                        "0.10 g/L (SI Table S3). Pore data Table 1 (micropore volume, HK/BJH).")
    t1 = {  # name: (S, Vt, Vmic, Vmeso, d, mod, agent, calcined, pzc, (dose, removal))
        "Biochar": (2.61, .02, .01, .02, 28.34, "none", None, False, None, (.30, 11.4)),
        "WBC": (38.00, .06, .01, .02, 4.40, "other", "water wash", False, None, (.30, 34.3)),
        "HBC": (107.03, .09, .05, .04, 3.25, "other", "1 M HCl wash", False, None, (.30, 5.0)),
        "NBC": (122.21, .11, .02, .09, 3.75, "other", "0.1 M NaOH wash", False, None, (.30, 29.2)),
        "WBCC": (324.61, .15, .13, .03, .45, "other", "water wash + 550 C N2 re-calcination", True, 4.35, (.10, 46.0)),
        "HBCC": (333.79, .15, .13, .03, .49, "other", "1 M HCl wash + 550 C N2 re-calcination", True, 4.14,
                 (.10, 38.2)),
        "NBCC": (254.05, .13, .10, .03, .89, "other", "0.1 M NaOH wash + 550 C N2 re-calcination", True, 6.08,
                 (.10, 90.2)),
    }
    for n, (name, (s, vt, vmi, vme, d, mod, agent, calc, pzc, (dose, r))) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar" if name == "Biochar" else
                    "modified_biochar", feedstock="wheat straw", feedstock_class="crop_residue",
                    pyrolysis_temp_C=600.0, residence_time_h=2.0,
                    activation="thermal_post_treatment" if calc else "none", activation_temp_C=550.0 if calc else None,
                    modification_class=mod, modifier_agent=agent, bet_m2_g=s, v_total_cm3_g=vt, v_micro_cm3_g=vmi,
                    v_meso_cm3_g=vme, frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="HK", pore_diam_avg_nm=d,
                    ph_pzc=pzc, notes="Table 1; pHpzc of all chars 2.60-6.08 (Fig. S1)")
        eid = b.exp(sid, aid, "PFOS", f"{aid}_scr", system="single_solute", matrix="deionized", ph=7.0, temp_C=25.0,
                    dose_g_L=dose, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=100.0,
                    c0_max=100.0)
        b.pt(eid, 1, c0=100.0, removal_pct=r, dose_g_L=dose, value_qualifier="exact", source="text",
             source_location="Section 3.2 (Fig. 5)")
        if name == "NBCC":
            eid = b.exp(sid, aid, "PFOS", f"{aid}_iso", system="single_solute", matrix="deionized", ph=7.0,
                        temp_C=25.0, dose_g_L=.10, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L",
                        c0_min=10.0, c0_max=1000.0)
            _iso_pair(b, eid, [("freundlich", (3.16, .32), .9566), ("langmuir", (2.71, 18.81), .9029)], .01, 1.0, .10,
                      "mg/g", "mg/L", "SI Table S3")

    # ======================================================== B0137 Song 2024 (Chemosphere) Douglas-fir 900 C biochars
    sid = b.study(study_id="B0137", scope="biochar", doi="10.1016/j.chemosphere.2024.142760", first_author="Song",
                  year=2024, journal="Chemosphere",
                  title="Enhanced sorption and destruction of PFAS by biochar-enabled advanced reduction process",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="in_paper",
                  notes="Douglas-fir 900 C biochar (from Krebsbach 2023) and Fe3O4-, ZVI-chitosan- and chitosan-modified "
                        "versions. Single-solute PFBA, PFBS, PFOA, PFOS at 10 ug/L, 0.1 g/L, 1 mM NaCl, pH 7, 48 h "
                        "(Fig. 4, digitised from the vector figure; chi-BC minus BC differences match the text to within "
                        "~1 %). Table 1: BET, BJH pore volume, pHpzc.")
    t1 = {"BC": ("pristine_biochar", "none", None, 271.0, .193, 34.6, 1.05, (8.0, 29.8, 2.0, 61.2)),
          "Fe3O4-BC": ("biochar_composite", "metal_oxide_fe", "Fe3O4 co-precipitation (~1:2 Fe3O4:BC)", 217.0, .204,
                       45.2, 6.65, (10.5, 32.1, 18.8, 76.1)),
          "ZVI-chi-BC": ("biochar_composite", "chitosan_or_biopolymer", "chitosan + ZVI (BC:chitosan:Fe 1:1:0.5)", 31.2, .072, 92.2,
                         7.51, (12.5, 20.4, 24.6, 83.2)),
          "Chi-BC": ("modified_biochar", "chitosan_or_biopolymer", "chitosan coating (1:1)", 8.26, .015, 135.0, 7.95,
                     (16.6, 34.1, 33.6, 96.1))}
    for n, (name, (cls, mod, agent, s, pv, d, pzc, rem)) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, feedstock="Douglas fir", feedstock_class="wood",
                    pyrolysis_temp_C=900.0, activation="none", modification_class=mod, modifier_agent=agent,
                    bet_m2_g=s, v_total_cm3_g=pv, pore_diam_avg_nm=d, ph_pzc=pzc, notes="Table 1 (BJH pore volume)")
        for p, r in zip(("PFBA", "PFBS", "PFOA", "PFOS"), rem):
            eid = b.exp(sid, aid, p, f"{aid}_{p}", system="single_solute", matrix="synthetic_background", ph=7.0,
                        temp_C=25.0, dose_g_L=.1, contact_time_h=48.0, equilibrium_reached=True, na_mM=1.0, cl_mM=1.0,
                        conc_unit="ug/L", c0_min=10.0, c0_max=10.0, notes="1 mM NaCl")
            v, q = _q(r)
            b.pt(eid, 1, c0=10.0, removal_pct=v, dose_g_L=.1, value_qualifier=q, source="figure_digitized",
                 source_location="Fig. 4 (digitised)")

    # ======================================================== B0147 Shaikh 2023 (JWPE) H3PO4 Karanja-shell carbon
    sid = b.study(study_id="B0147", scope="biochar", doi="10.1016/j.jwpe.2023.103965", first_author="Shaikh",
                  year=2023, journal="Journal of Water Process Engineering",
                  title="PFOA remediation from aqueous media using CTAB impregnated activated carbon: A closed-loop sustainable study with comprehensive selectivity analysis",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=0, q_controls=0,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="Karanja (Pongamia pinnata) shells, H3PO4 1:2.5, 450 C 1.5 h (K_AC), +1 % CTAB (CTAB_K-AC). PFOA "
                        "by ion chromatography. Entered: kinetic-equilibrium uptake at C0 10 mg/L, 25 mg in 100 mL "
                        "(0.25 g/L), pH ~5, 24 h (PSO qe 29.9 and 33.4 mg/g, text). Langmuir parameters in the text are "
                        "internally inconsistent (the stated equation does not reproduce the stated prediction) and "
                        "are not entered.")
    for n, (name, mod, agent, s, d, pzc, qe) in enumerate((("K_AC", "none", None, 974.65, 3.7, 4.5, 29.9),
                                                           ("CTAB_K-AC", "cationic_surfactant", "1 % CTAB impregnation", 438.5,
                                                            5.54, 5.3, 33.4)), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_biochar", feedstock="Karanja shells",
                    feedstock_class="nutshell_husk", pyrolysis_temp_C=450.0, residence_time_h=1.5,
                    activation="chemical_h3po4", activation_temp_C=450.0, modification_class=mod, modifier_agent=agent,
                    bet_m2_g=s, v_total_cm3_g=.9 if name == "K_AC" else None, pore_diam_avg_nm=d, ph_pzc=pzc,
                    notes="Section 3.2 (BET, pore size, pHzpc)")
        eid = b.exp(sid, aid, "PFOA", f"{aid}_kin", system="single_solute", matrix="deionized", ph=5.0, temp_C=25.0,
                    dose_g_L=.25, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=10.0,
                    c0_max=10.0)
        b.pt(eid, 1, c0=10.0, ce=10.0 - qe * .25, qe=qe, qe_unit="mg/g", dose_g_L=.25, value_qualifier="approximate",
             source="text", source_location="Section 3.2.4 (PSO qe)")

    # ======================================================== exclusions
    _ex(b, "B0138", "10.1016/j.scitotenv.2019.06.450", "Liu", 2019, "Science of the Total Environment",
        "Removal of pharmaceutical compounds, artificial sweeteners, and perfluoroalkyl substances from water using a "
        "passive treatment system containing zero-valent iron and biochar", "column_only",
        "Four sand/ZVI/biochar columns; PFOA/PFOS effluent data only.")
    _ex(b, "B0139", "10.1021/acsenvironau.2c00037", "Pritchard", 2023, "ACS Environmental Au",
        "Black carbon-amended engineered media filters for improved treatment of stormwater runoff", "other",
        "Column study; batch isotherms (Fig. 3) cover hydrophilic TrOCs, and the only PFAS batch test is a PFOS "
        "dose-response from an AFFF spike at 86 ng/L (SI Fig. A.13, 5 d, figure only).")
    _ex(b, "B0140", "10.1016/j.jece.2025.119244", "Han", 2025, "Journal of Environmental Chemical Engineering",
        "Coconut-shell biochar fixed-bed for groundwater remediation: Co-removal of microplastics and "
        "perfluorooctanoic acid", "column_only", "Fixed-bed breakthrough (PFOA + PS microplastics) only.")
    _ex(b, "B0143", "10.1016/j.chemosphere.2020.126403", "Yanala", 2020, "Chemosphere",
        "Use of biochar to produce reclaimed water for irrigation use", "column_only",
        "Native/KOH biochar columns treating reclaimed water; Thomas-model capacities only.")
    _ex(b, "B0148", "10.1007/s11270-022-05599-5", "An", 2022, "Water, Air, & Soil Pollution",
        "Investigation of adsorption kinetics for PFAS adsorption onto powder activated carbon (PAC) in the competing "
        "systems", "not_biochar",
        "Coal-based commercial PAC; 9-PFAS kinetics in surface water at 100 ng/L and 4 doses (AC-extension candidate).")
    _ex(b, "B0149", "10.1016/j.watres.2019.115364", "Park", 2020, "Water Research",
        "Adsorption of perfluoroalkyl substances (PFAS) in groundwater by granular activated carbons: Roles of "
        "hydrophobicity of PFAS and carbon characteristics", "column_only", "Commercial GACs; RSSCT breakthrough only.")
    _ex(b, "B0150", "10.1016/j.cej.2026.178300", "Guo", 2026, "Chemical Engineering Journal",
        "Unraveling the adsorption mechanism of PFAS on biochar: A cross-scale integration of DFT calculations and "
        "interpretable machine learning", "secondary_data",
        "DFT + ML on a 1961-sample literature dataset; no new measurements. Closest published comparator for this "
        "study's ML design.")
    _ex(b, "B0151", "10.1016/j.jece.2025.119989", "He", 2025, "Journal of Environmental Chemical Engineering",
        "Prediction of removal performance of per- and polyfluoroalkyl substances by biochar based on machine learning models", "secondary_data",
        "ML on a literature-compiled removal dataset (SI xlsx, 2122 rows, no source references); comparator only.")
