"""Batch 7: B0056-B0066 (tier-2 retrieval list, received 24 Dec 2026, 21:30).

Consistency screen applied to every paper: reported q vs. the maximum allowed by C0/dose, and agreement
between isotherm fits, kinetic qe and removal %. Failures are documented in the extraction log.
"""
from batch6 import _iso_pair

EX = "exclude"


def _pt_from_q(b, eid, c0, qe_mg_g, dose, unit_factor, loc, qual="approximate"):
    """Point from qe (mg/g) at known C0 (ug/L) and dose (g/L); Ce by mass balance. unit_factor: ug per mg."""
    qe_ug = qe_mg_g * unit_factor
    ce = c0 - qe_ug * dose
    if ce <= 0:
        b.pt(eid, 1, c0=c0, removal_pct=100.0, dose_g_L=dose, value_qualifier="lower_bound", source="table",
             source_location=loc + "; qe implies >=100 % removal")
        return
    b.pt(eid, 1, c0=c0, ce=round(ce, 4), qe=round(qe_ug, 4), qe_unit="ug/g", dose_g_L=dose, value_qualifier=qual,
         source="table", source_location=loc + "; Ce by mass balance")


def extract(b):
    # ======================================================== B0056 Sorengard 2020 (JECE) 44 sorbents - adsorbents only
    sid = b.study(study_id="B0056", scope="biochar", doi="10.1016/j.jece.2020.103744", first_author="Sorengard", year=2020,
                  journal="J. Environ. Chem. Eng.", title="Adsorption behavior of per- and polyfluoralkyl substances "
                  "(PFASs) to 44 inorganic and organic sorbents and use of dyes as proxies for PFAS sorption",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=2,
                  q_characterisation=0, q_replication=1, data_availability="in_paper",
                  notes="17 PFAS (C3-C17 PFCAs, PFBS/PFHxS/PFOS, 6:2/8:2 FTSA, FOSA) at 100 ug/L each, L/S 400 (0.1 g "
                        "in 40 mL = 2.5 g/L), 6 mM phosphate buffer pH 7.5, duplicates. log Kd only in Fig. 1 (dot "
                        "plot). Biochars are undescribed SLU materials (no feedstock, T, BET). Not entered.")
    for n, (nm, mod, agent) in enumerate([("Biochar 1", "none", None), ("Biochar 2", "none", None),
                                          ("Biochar MgCl2", "metal_oxide_other", "MgCl2"),
                                          ("Biochar MnO", "metal_oxide_other", "MnO"),
                                          ("Biochar FeCl3", "metal_oxide_fe", "FeCl3")], start=1):
        b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar" if mod == "none" else "modified_biochar",
              feedstock="unknown (SLU, Sweden)", feedstock_class="unknown", activation="none", modification_class=mod,
              modifier_agent=agent, notes="SI Table S5: no feedstock, pyrolysis temperature or BET reported")
    b.note(sid, "to_digitise", "LOW PRIORITY: Fig. 1 log Kd of 17 PFAS on 5 biochars. Short-chain biochar values sit "
                               "near log Kd 0 (<1 % removal at L/S 400), i.e. below what the design can resolve; "
                               "useful only as upper bounds. No biochar descriptors.")

    # ======================================================== B0057 Teng 2025 (Environ. Res.) - exclude
    b.study(study_id="B0057", scope="biochar", doi="10.1016/j.envres.2025.122395", first_author="Teng", year=2025,
            journal="Environ. Res.", title="Study on the effect of alginate coated Ca-Fe bimetallic composite biochar "
            "microspheres on the removal of short-chain PFAS", screen_decision=EX, exclusion_reason="other",
            extractor="CL",
            notes="Reported kinetic qe values (SI Table S2) exceed the mass-balance maximum for the stated C0 (20 mg/L) and "
                  "dose (1 g/L); SI Table S3 isotherm rows match those reported in B0064 for differently named sorbents. "
                  "Not entered.")

    # ======================================================== B0058 Magee 2026 (Water Res.) - adsorbents; isotherms need SI
    sid = b.study(study_id="B0058", scope="biochar", doi="10.1016/j.watres.2025.124569", first_author="Magee",
                  year=2026, journal="Water Research", title="Tailored carbonaceous materials as biofilter amendments for "
                  "PFAS removal in stormwater runoff", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=2, q_replication=1,
                  data_availability="supplementary",
                  notes="Almond-shell biomass impregnated with ZnCl2/FeCl3/AlCl3 (with/without pH adjustment) and "
                        "pyrolysed; Corigin almond-shell biochar and F400 GAC as references. Isotherms (Zn Char, "
                        "unmodified char, GAC; 6 PFAS; 5-1000 ug/L; 0.2 or 0.5 g/L; pH 8.0 carbonate buffer; 20 C; "
                        "48 h) fitted with Sips only, parameters in SI Table S2 (received; unusable - see batch9 note).")
    rows = [("Zn Char", "metal_oxide_other", "ZnCl2", 586.28, .04, 3.44, (61.42, 1.19, 1.61), 31.71, 5.2),
            ("Zn Char pH adj", "metal_oxide_other", "ZnCl2, pH-adjusted", 272.89, .11, 3.93, (13.60, None, 1.28), 82.02, 4.0),
            ("Fe Char", "metal_oxide_fe", "FeCl3", 372.89, .03, 4.45, (48.18, 1.75, 1.08), 38.03, 6.5),
            ("Fe Char pH adj", "metal_oxide_fe", "FeCl3, pH-adjusted", 41.93, .03, 4.82, (61.12, 1.84, 2.31), 25.97, 4.6),
            ("Al Char", "metal_oxide_al", "AlCl3", 362.69, .16, 5.65, (41.03, .95, 1.02), 52.38, 6.7),
            ("Al Char pH adj", "metal_oxide_al", "AlCl3, pH-adjusted", 66.52, .03, 5.80, (5.28, None, .65), 90.95, 6.7),
            ("Unmodified biochar", "none", None, 61.11, .02, 7.25, (50.31, 1.23, 1.30), 36.35, None)]
    for n, (nm, mod, agent, ssa, vt, d, (C, H, N), ash, pzc) in enumerate(rows, start=1):
        b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar" if mod == "none" else "modified_biochar",
              commercial=mod == "none", feedstock="almond shell", feedstock_class="nutshell_husk", activation="none",
              modification_class=mod, modifier_agent=agent, bet_m2_g=ssa, v_total_cm3_g=vt, pore_diam_avg_nm=d,
              C_wt_pct=C, H_wt_pct=H, N_wt_pct=N, ash_wt_pct=ash, elemental_basis="unknown", ph_pzc=pzc,
              notes="Table 1; pzc from text (Fig. 1)" + ("; Corigin commercial; zeta negative pH 2-10, no pzc"
                                                          if mod == "none" else ""))
    b.ads(sid, 8, name_in_paper="F400 GAC", adsorbent_class="activated_carbon_ref", commercial=True,
          feedstock="bituminous coal (Calgon F400)", feedstock_class="other", activation="other",
          modification_class="none", bet_m2_g=1050.0, v_total_cm3_g=.49, pore_diam_avg_nm=2.32, C_wt_pct=83.49,
          H_wt_pct=.64, N_wt_pct=.65, ash_wt_pct=9.93, elemental_basis="unknown", notes="Table 1")
    b.note(sid, "request_data", "SI needed (Table S2 Sips parameters; Fig. 4 isotherm points). Sips is not "
                                "pipeline-usable: digitise Fig. 4 points (PFBA, PFBS, HFPO-DA, PFOA, PFOS, 6:2 FTS on "
                                "Zn Char, unmodified char, GAC) instead.")

    # ======================================================== B0059 Kim 2026 (Sep. Purif. Technol.) Miscanthus - figure only
    sid = b.study(study_id="B0059", scope="biochar", doi="10.1016/j.seppur.2026.139777", first_author="Kim", year=2026,
                  journal="Sep. Purif. Technol.", title="Pyrolysis-dependent performance of Miscanthus-derived biochar "
                  "for simultaneous removal of short- and long-chain PFAS from water", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=2,
                  q_replication=1, data_availability="in_paper",
                  notes="Same Miscanthus BC400/BC700 as B0052 (identical SI Table S2). 12-PFAS mixture (C4-C9 PFCAs, "
                        "C4-C9 PFSAs incl. PFPeS/PFHpS/PFNS), 1-200 ug/L, 1:6 mg/mL, DI water, 20 C, 24 h, equilibrium "
                        "pH 6.5 (measured). Linear Kd retained by AICc, but values only in Fig. S3/Fig. 2. Thermo "
                        "'ln K' (Table S7) has undefined units; kinetic C0 not stated -> nothing entered yet.")
    for n, (nm, T, pzc, meso, micro, (C, H, O, N, S)) in enumerate(
            [("BC400", 400.0, 8.8, 5.6, 191.6, (70.5, 3.5, 25.4, .6, .02)),
             ("BC700", 700.0, 10.0, 236.3, 57.2, (79.2, 1.1, 19.3, .4, .02))], start=1):
        b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar", feedstock="Miscanthus stalks",
              feedstock_class="grass", pyrolysis_temp_C=T, residence_time_h=1.0, activation="none",
              modification_class="none", bet_m2_g=meso + micro, ph_pzc=pzc, C_wt_pct=C, H_wt_pct=H, O_wt_pct=O,
              N_wt_pct=N, S_wt_pct=S, elemental_basis="unknown", particle_size_um=112.5,
              notes=f"SI Table S2 (= B0052 Table S3): mesopore {meso} + micropore {micro} m2/g")
    b.note(sid, "to_digitise", "PRIORITY (H2 + chain length): Fig. S3 log Kd (L/g) for 12 PFAS on BC400 and BC700 at "
                               "measured pH 6.5 (pzc 8.8/10.0); short-chain PFBA, PFPeA, PFBS, PFPeS.")

    # ======================================================== B0060 Hassan 2025 (JHM) 30-PFAS mixture, bagasse biochars
    sid = b.study(study_id="B0060", scope="biochar", doi="10.1016/j.jhazmat.2025.137742", first_author="Hassan",
                  year=2025, journal="J. Hazard. Mater.", title="Comparative immobilization of 30 PFAS mixtures onto "
                  "biochar, clay, nanoparticle, and polymer derived engineered adsorbents: machine learning insights "
                  "into carbon chain length and removal mechanism", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=1, q_analytical=2, q_controls=0, q_characterisation=1, q_replication=1,
                  data_availability="in_paper",
                  notes="30-PFAS mixture, 10 ug/L each, 4 and 20 g/L, pH 7.0, 25 C, 60 h. Table 3 removal %. Only the "
                        "biochar-containing sorbents are entered (BC400, MBC400, CMBC400, HNT-BC@Alg); HNT, HNT-FeNPs/"
                        "beta-CD and NiZnFe4O4-HNT omitted (no biochar).")
    ads = [("BC400", "pristine_biochar", "none", None, 3.59, .0007, .83),
           ("MBC400", "modified_biochar", "metal_oxide_fe", "Fe2O3 nanoparticles, co-pyrolysis", .16, .003, .94),
           ("CMBC400", "modified_biochar", "metal_oxide_fe", "Fe2O3 co-pyrolysis + ball milling", .13, .0003, .95),
           ("HNT-BC@Alg", "biochar_composite", "clay_or_mineral_composite",
            "halloysite nanotubes + biochar in Ca-alginate beads", 38.71, .004, 7.19)]
    ids = {}
    for n, (nm, cls, mod, agent, ssa, vt, d) in enumerate(ads, start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, feedstock="sugarcane bagasse",
                        feedstock_class="crop_residue", pyrolysis_temp_C=400.0, activation="none",
                        modification_class=mod, modifier_agent=agent, bet_m2_g=ssa, v_total_cm3_g=vt,
                        pore_diam_avg_nm=d, notes="SI Table S4 (Langmuir SSA; BJH pore diameter)")
    t3 = {  # PFAS: (BC400 D4, D20, MBC400 D4, D20, CMBC400 D4, D20, HNT-BC@Alg D4, D20)
        "PFBA": (53.27, 53.29, 57.57, 57.38, 53.57, 53.00, 52.60, 73.34),
        "PFPeA": (45.17, 45.74, 45.97, 43.36, 37.57, 42.31, 34.54, 46.11),
        "PFHxA": (52.02, 52.36, 56.61, 57.86, 53.76, 55.84, 50.30, 73.13),
        "PFHpA": (60.13, 61.53, 71.40, 69.60, 65.36, 75.19, 49.49, 73.76),
        "PFOA": (78.49, 89.18, 94.01, 94.74, 88.92, 96.47, 57.58, 74.97),
        "PFNA": (98.78, 100.0, 100.0, 100.0, 100.0, 100.0, 70.38, 80.48),
        "PFDA": (100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 79.95, 78.97),
        "PFUnDA": (100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 89.05, 86.77),
        "PFDoDA": (100.0, 100.0, 100.0, 100.0, 99.99, 100.0, 91.85, 91.72),
        "PFBS": (63.48, 62.19, 65.77, 64.69, 62.01, 63.16, 57.29, 76.95),
        "PFPeS": (43.73, 44.11, 53.66, 53.64, 48.83, 58.54, 43.74, 66.27),
        "PFHxS": (64.27, 50.62, 81.37, 78.98, 67.42, 84.52, 48.53, 72.99),
        "PFHpS": (91.58, 98.49, 98.97, 98.85, 98.06, 99.99, 58.00, 72.42),
        "PFOS": (100.0, 100.0, 100.0, 100.0, 100.0, 77.87, 54.52, 69.12),
        "PFDS": (100.0, 99.99, 100.0, 99.99, 100.0, 100.0, 82.35, 83.86),
        "6:2 FTS": (80.98, 92.18, 95.04, 93.22, 92.02, 99.42, 63.37, 78.68)}
    order = [("BC400", 4.0), ("BC400", 20.0), ("MBC400", 4.0), ("MBC400", 20.0), ("CMBC400", 4.0), ("CMBC400", 20.0),
             ("HNT-BC@Alg", 4.0), ("HNT-BC@Alg", 20.0)]
    for p, vals in t3.items():
        for (nm, dose), rem in zip(order, vals):
            eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_D{int(dose)}", system="mixture", n_pfas_in_mixture=30,
                        matrix="deionized", ph=7.0, temp_C=25.0, dose_g_L=dose, contact_time_h=60.0,
                        equilibrium_reached=True, conc_unit="ug/L", c0_min=10.0, c0_max=10.0,
                        notes=f"30-PFAS mixture, 10 ug/L each; dose {dose:g} g/L")
            b.pt(eid, 1, c0=10.0, removal_pct=rem, dose_g_L=dose,
                 value_qualifier="lower_bound" if rem >= 99.99 else "exact", source="table",
                 source_location="Table 3 (removal %)")
    b.note(sid, "caution", "Short-chain removal is ~50 % for every sorbent and barely changes between 4 and 20 g/L "
                           "(BC400 PFBA 53.27 vs 53.29 %; HNT clay 55.5 %), which is inconsistent with partitioning "
                           "(Kd would fall 5-fold). No blanks reported. "
                           "Use with a study random effect; run sensitivity analysis without B0060.")

    # ======================================================== B0061 Kim 2026 (ACS Omega) alfalfa biochars
    sid = b.study(study_id="B0061", scope="biochar", doi="10.1021/acsomega.6c06097", first_author="Kim", year=2026,
                  journal="ACS Omega", title="Tailoring alfalfa-derived biochar via pyrolysis temperature for enhanced "
                  "adsorption of diverse per- and polyfluoroalkyl substances in water", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=2,
                  q_replication=1, data_availability="in_paper",
                  notes="Alfalfa biochars AF300-AF900. PFOA/PFBA single solute, 100 ug/L, 10 mg in 40 mL (0.25 g/L), "
                        "23 C, 120 h, pH 3-9 (Fig. 3). Isotherms AF900 at pH 3, C0 25-2000 ug/L (Table 3; Kf in "
                        "mg/g (L/ug)^(1/n), Ce in ug/L - checked against the measured pH 3 points).")
    ids = {}
    for n, (T, ssa, (C, H, N, O), ash) in enumerate([(300, 4.80, (64.26, 4.93, 4.83, 20.08), 5.9),
                                                    (500, 46.69, (64.44, 2.42, 3.59, 17.02), 12.4),
                                                    (700, 186.54, (65.54, 1.46, 3.55, 16.40), 13.0),
                                                    (900, 242.29, (66.16, .97, 1.65, 16.77), 14.4)], start=1):
        nm = f"AF{T}"
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar", feedstock="alfalfa",
                        feedstock_class="crop_residue", pyrolysis_temp_C=float(T), activation="none",
                        modification_class="none", bet_m2_g=ssa, C_wt_pct=C, H_wt_pct=H, N_wt_pct=N, O_wt_pct=O,
                        ash_wt_pct=ash, elemental_basis="unknown", ph_pzc=6.21 if T == 900 else None,
                        notes="Table 1 (micro/meso/macro columns have ambiguous units - not entered)"
                              + ("; pHpzc 6.21 (Fig. S5)" if T == 900 else ""))
    a = ids["AF900"]
    for p, ph, q in (("PFOA", 3.0, .394), ("PFBA", 3.0, .097), ("PFOA", 9.0, .278)):
        eid = b.exp(sid, a, p, f"{a}_pH{int(ph)}", system="single_solute", matrix="deionized", ph=ph, temp_C=23.0,
                    dose_g_L=0.25, contact_time_h=120.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=100.0,
                    c0_max=100.0, notes="40 mL, 10 mg AF900")
        _pt_from_q(b, eid, 100.0, q, 0.25, 1000.0, f"Section 3.2 text (q {q} mg/g at pH {ph:g})", qual="exact")
    for p, KF, n_, r2 in (("PFOA", .05998, 1.64320, .99638), ("PFBA", .01579, 2.11164, .95357)):
        eid = b.exp(sid, a, p, f"{a}_iso", system="single_solute", matrix="deionized", ph=3.0, temp_C=23.0,
                    dose_g_L=0.25, contact_time_h=120.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=25.0,
                    c0_max=2000.0, notes="isotherm at pH 3")
        _iso_pair(b, eid, [("freundlich", (KF / 1000.0 * 1000.0, round(1 / n_, 4)), r2)], 25.0, 2000.0, 0.25,
                  "mg/g", "ug/L", "Table 3 (nf -> exponent 1/nf)")
    b.note(sid, "to_digitise", "PRIORITY (H2): Fig. 3 PFOA/PFBA adsorption on AF300-AF900 at pH 3, 5, 7, 9 (only AF900 "
                               "has a pzc).")

    # ======================================================== B0062 Chen 2024 (Environ. Pollut.) activated hydrochar
    sid = b.study(study_id="B0062", scope="biochar", doi="10.1016/j.envpol.2023.122820", first_author="Chen", year=2024,
                  journal="Environ. Pollut.", title="Removal of per- and polyfluoroalkyl substances by activated "
                  "hydrochar derived from food waste: sorption performance and desorption hysteresis",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=1, q_replication=2, data_availability="supplementary",
                  notes="Food-waste hydrochar (HTC 260 C, 4 h) + ZnCl2 activation 500 C -> AHC. 10-PFAS mixture at 40 "
                        "ug/L each, 50 mM CaCl2 + 200 mg/L NaN3 background, pH 7.0, 22 C, 96 h; 90 mg AHC in a 50 mL "
                        "tube (dose 1.8 g/L assumed; mass balance on PSO qe/Kd gives ~1.65 g/L). 96 h log Kd SI "
                        "Table S5; Freundlich parameters only in Fig. 6.")
    a = b.ads(sid, 1, name_in_paper="AHC", adsorbent_class="activated_biochar", feedstock="food waste",
              feedstock_class="food_waste", pyrolysis_temp_C=500.0, residence_time_h=1.5, activation="chemical_zncl2",
              activation_temp_C=500.0, modification_class="none",
              modifier_agent="hydrochar (HTC 260 C, 4 h) soaked in 200 g/L ZnCl2, then 500 C; HCl washed",
              bet_m2_g=206.97, pore_diam_avg_nm=2.29, frac_pores_lt_2nm=0.667, C_wt_pct=69.3,
              elemental_basis="unknown", notes="text/Table 1; micropores 66.7 % of pore volume; HC (5.54 m2/g) not tested")
    s5 = {"PFBA": (2.52, 8.57), "PFPeA": (2.60, 9.37), "PFHxA": (2.94, 14.64), "PFHpA": (3.26, 16.69),
          "PFOA": (3.88, 19.19), "PFBS": (2.38, 9.29), "PFHxS": (3.18, 17.80), "PFOS": (6.49, 24.03),
          "HFPO-DA": (2.33, 8.42), "6:2 FTS": (3.55, 19.55)}
    for p, (logkd, qe) in s5.items():
        eid = b.exp(sid, a, p, f"{a}_40ugL", system="mixture", n_pfas_in_mixture=10, matrix="synthetic_background",
                    ph=7.0, temp_C=22.0, ca_mM=50.0, cl_mM=100.0, ionic_strength_mM=150.0, dose_g_L=1.8,
                    contact_time_h=96.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=40.0, c0_max=40.0,
                    notes="50 mM CaCl2, 200 mg/L NaN3")
        ce = qe / (10 ** logkd / 1000.0)  # ug/L
        if p == "PFOS":
            b.pt(eid, 1, c0=40.0, removal_pct=99.9, dose_g_L=1.8, value_qualifier="lower_bound", source="supplementary",
                 source_location="SI Table S5 (log Kd 6.49 +/- 0.87, effectively complete removal)")
        else:
            b.pt(eid, 1, c0=40.0, ce=round(ce, 3), qe=qe, qe_unit="ug/g", dose_g_L=1.8, value_qualifier="approximate",
                 source="supplementary",
                 source_location=f"SI Table S5 (96 h log Kd {logkd}) + SI Table S6 PSO qe; Ce = qe/Kd")
    b.note(sid, "to_digitise", "Fig. 6 sorption/desorption isotherms (2-3500 ug/L) for 10 PFAS; Freundlich KF/n in "
                               "figure only.")

    # ======================================================== B0063 Huang 2026 (CEJ) peanut-shell biochars, PFBS
    sid = b.study(study_id="B0063", scope="biochar", doi="10.1016/j.cej.2025.172418", first_author="Huang", year=2026,
                  journal="Chemical Engineering Journal", title="Enhanced removal of perfluorobutane sulfonate via high-"
                  "temperature pyrolyzed biochar-microbe synergy: toward sustainable PFAS remediation",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=2, q_replication=2, data_availability="supplementary",
                  notes="Peanut-shell biochars PB400-PB600 and HPB700-HPB900 (pristine, high-T pyrolysis). PFBS only, "
                        "25 C, 48 h, pH not adjusted. Kinetics 15 mg/150 mL (0.1 g/L) at 500 ug/L (SI Table S2 PSO "
                        "qe); removal at 500 ug/L and 0.4 g/L from text. Table 1 Langmuir/Freundlich parameters NOT "
                        "entered (1/n 0.04-0.15; HPB900 Langmuir predicts ~5x the kinetic qe at the same Ce).")
    s1 = [("PB400", 400.0, 160.700, .228, .018, 6.329, None), ("PB500", 500.0, 211.322, .128, .040, 3.062, None),
          ("PB600", 600.0, 257.194, .241, .041, 4.077, None), ("HPB700", 700.0, 388.383, .225, .158, 2.319, None),
          ("HPB800", 800.0, 473.833, .325, .156, 2.740, 3.15), ("HPB900", 900.0, 568.514, .488, .159, 3.435, 3.31)]
    ids = {}
    for n, (nm, T, ssa, vt, vmi, d, pzc) in enumerate(s1, start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar", feedstock="peanut shell",
                        feedstock_class="nutshell_husk", pyrolysis_temp_C=T, activation="none",
                        modification_class="none", bet_m2_g=ssa, v_total_cm3_g=vt, v_micro_cm3_g=vmi,
                        v_meso_cm3_g=round(vt - vmi, 3), frac_pores_lt_2nm=round(vmi / vt, 3), pore_diam_avg_nm=d,
                        pore_method="unknown", ph_pzc=pzc,
                        notes="SI Table S1" + ("; pHpzc < 3 (not entered)" if nm == "HPB700" else ""))
    for nm, q in (("HPB700", 1.05), ("HPB800", 4.07), ("HPB900", 4.75)):
        eid = b.exp(sid, ids[nm], "PFBS", f"{ids[nm]}_kin", system="single_solute", matrix="deionized", temp_C=25.0,
                    dose_g_L=0.1, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=500.0,
                    c0_max=500.0, notes="15 mg in 150 mL; pH not adjusted")
        _pt_from_q(b, eid, 500.0, q, 0.1, 1000.0, "SI Table S2 (PSO qe)")
    for nm, rem, qual in (("HPB700", 49.63, "exact"), ("HPB900", 99.73, "lower_bound")):
        eid = b.exp(sid, ids[nm], "PFBS", f"{ids[nm]}_04gL", system="single_solute", matrix="deionized", temp_C=25.0,
                    dose_g_L=0.4, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=500.0,
                    c0_max=500.0, notes="10 mg in 25 mL; pH not adjusted")
        b.pt(eid, 1, c0=500.0, removal_pct=rem, dose_g_L=0.4, value_qualifier=qual, source="text",
             source_location="Section 3.2 text (Fig. 3b)")
    b.note(sid, "caution", "HPB900: >99.73 % removal at 0.4 g/L implies Kd >= 920 L/g, but kinetic qe at 0.1 g/L gives "
                           "~190 L/g; HPB700 is consistent between the two (2.5 vs 2.7 L/g).")
    b.note(sid, "to_digitise", "Fig. 3a pH 3-11 (H2: pzc 3.15/3.31); Fig. 2 isotherm points; Text S4 PB400-600 data.")

    # ======================================================== B0064 Teng 2025 (JECE) - exclude
    b.study(study_id="B0064", scope="biochar", doi="10.1016/j.jece.2025.120333", first_author="Teng", year=2025,
            journal="J. Environ. Chem. Eng.", title="Study on PFAS removal by different forms of iron-modified biochar: "
            "adsorption effects and catalytic activity", screen_decision=EX, exclusion_reason="duplicate_data",
            extractor="CL",
            notes="SI Table S3 rows match those reported in B0057 for differently named sorbents; reported kinetic qe values "
                  "exceed the mass-balance maximum for the stated C0 (0.5 mg/L) and dose (1 g/L). Not entered.")

    # ======================================================== B0065 Chaudhary 2025 (JWPE) AC + hardwood/sludge biochars
    sid = b.study(study_id="B0065", scope="biochar", doi="10.1016/j.jwpe.2025.107875", first_author="Chaudhary",
                  year=2025, journal="J. Water Process Eng.", title="Simultaneous removal of PFAS and cadmium from "
                  "different water matrices using regenerable carbonaceous adsorbents", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=1,
                  q_replication=1, data_availability="in_paper",
                  notes="PFOA, PFOS, GenX (10 mg/L each) + Cd(II) 10 mg/L (0.089 mM), 1 g/L, 20 mL, pH ~7, 24 h. "
                        "Freundlich (Table 3) for AC and BC-W only; isotherm C0 0.1-100 mg/L. BC-SS550/700 only in Fig. 1.")
    ads = [("AC", "activated_carbon_ref", "unknown (Sigma-Aldrich)", "unknown", None, 792.0, .83, 4.2),
           ("BC-W", "pristine_biochar", "hardwood (ElemenTerre, France)", "wood", None, 232.0, .39, 6.7),
           ("BC-SS550", "pristine_biochar", "sewage sludge (UKBRC SS550)", "sewage_sludge", 550.0, 19.0, .17, 35.2),
           ("BC-SS700", "pristine_biochar", "sewage sludge (UKBRC SS700)", "sewage_sludge", 700.0, 24.0, .15, 24.7)]
    ids = {}
    for n, (nm, cls, feed, fc, T, ssa, vt, d) in enumerate(ads, start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, commercial=True, feedstock=feed,
                        feedstock_class=fc, pyrolysis_temp_C=T, activation="other" if cls != "pristine_biochar" else "none",
                        modification_class="none", bet_m2_g=ssa, v_total_cm3_g=vt, pore_diam_avg_nm=d,
                        notes="Table 1")
    t3 = {"AC": {"PFOA": (8.52, .41, .97, 7.80), "PFOS": (26.52, .39, .96, 10.09), "HFPO-DA": (3.78, .45, .97, 2.24)},
          "BC-W": {"PFOA": (5.61, .59, .99, 7.76), "PFOS": (24.96, .33, .96, 10.27), "HFPO-DA": (3.63, .19, .99, 2.53)}}
    for nm, byp in t3.items():
        for p, (KF, inv, r2, qe) in byp.items():
            eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_iso", system="mixture", n_pfas_in_mixture=3, matrix="deionized",
                        ph=7.0, temp_C=22.0, dose_g_L=1.0, contact_time_h=24.0, equilibrium_reached=True,
                        conc_unit="mg/L", c0_min=0.1, c0_max=100.0, notes="PFOA+PFOS+GenX with 10 mg/L Cd(II)")
            _iso_pair(b, eid, [("freundlich", (KF, inv), r2)], 0.1, 100.0, 1.0, "mg/g", "mg/L", "Table 3")
            eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_kin", system="mixture", n_pfas_in_mixture=3, matrix="deionized",
                        ph=7.0, temp_C=22.0, dose_g_L=1.0, contact_time_h=24.0, equilibrium_reached=True,
                        conc_unit="ug/L", c0_min=10000.0, c0_max=10000.0, notes="kinetic run, 10 mg/L each + 10 mg/L Cd")
            _pt_from_q(b, eid, 10000.0, qe, 1.0, 1000.0, "Table 3 (PSO Qe)")
    b.note(sid, "to_digitise", "Fig. 1: removal by BC-SS550/BC-SS700 at 10 mg/L; Fig. S? pH 4-9.")

    # ======================================================== B0066 Kwak 2025 (JWPE) - exclude
    b.study(study_id="B0066", scope="biochar", doi="10.1016/j.jwpe.2025.107829", first_author="Kwak", year=2025,
            journal="J. Water Process Eng.", title="Enhanced removal of short-chain perfluoroalkyl substance using "
            "aminated waste-derived sorbent", screen_decision=EX, exclusion_reason="not_biochar", extractor="CL",
            notes="Char from co-pyrolysis of PVC plastic with 1 wt% LDH@cellulose (280/450 C), then aminated - "
                  "plastic-derived, not biochar. PFOA/PFBA Langmuir data in SI Table S3 if a plastic-char "
                  "sensitivity set is ever wanted.")
