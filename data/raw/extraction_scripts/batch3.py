"""Batch 3: B001-B0011 (received 24 Dec 2026). Study IDs keep the user's B-prefix file names."""

# ---------------------------------------------------------------- B001 Inyang & Dickenson 2017
INY_MAT = {  # name: (class, prep, feed, fclass, T, activation, SSA, PV, C, H, N, O, pH, pHpzc)
    "PPC": ("pristine_biochar", "pyrolysed peach pit", "peach pit", "nutshell_husk", None, "none", 6.4, None, 69.1, 1.8, 0.8, 28.3, 6.5, 6.1),
    "PLC": ("pristine_biochar", "wood + poultry litter, 530 C", "wood and poultry litter", "mixed", 530, "none", 14.8, 0.03, 16.6, 0.9, 1.2, 81.2, 9.5, 6.4),
    "SWC": ("pristine_biochar", "spruce-pine wood, 650 C", "spruce pine wood", "wood", 650, "none", 98.8, 0.01, 85.7, 1.2, 0.5, 12.6, 8.8, 10.3),
    "PWC": ("activated_biochar", "steam-activated pinewood gasified at 700 C", "pinewood", "wood", 700, "physical_steam", 413, 0.10, 83.0, 0.9, 0.2, 15.9, 8.6, 9.2),
    "HWC": ("pristine_biochar", "hardwood sawdust pellets gasified at 900 C", "hardwood sawdust", "wood", 900, "none", 453, 0.11, 92.8, 1.1, 0.2, 6.0, 6.5, 7.0),
    "GAC830": ("activated_carbon_ref", "Norit GAC 830, steam-activated bituminous coal", "bituminous coal", "other", None, "physical_steam", 924, 0.14, 82.5, 0.5, 0.5, 16.5, 6.0, 6.9),
}
INY_T2 = {"PLC": (0, 0), "PPC": (4.7, 0), "SWC": (7.2, 34), "PWC": (18, 94), "HWC": (87, 93), "GAC830": (94, 93)}
# Table S3 isotherm points (Ce mg/L, mean of duplicate qe mg/g); first two rows (0, 0) are not usable
INY_ISO = {
    ("HWC", "WW"): [(0.002, 0.095), (0.033, 1.02), (0.087, 2.30), (2.8, 14.55), (56.0, 30.0)],
    ("PWC", "WW"): [(0.002, 0.095), (0.039, 1.00), (0.110, 2.23), (2.5, 15.57), (57.0, 26.89)],
    ("HWC", "LM"): [(0.007, 0.09), (0.017, 1.05), (0.020, 2.195), (2.1, 17.30), (44.0, 38.67)],
    ("PWC", "LM"): [(0.011, 0.08), (0.018, 1.055), (0.029, 2.165), (2.1, 17.37), (44.0, 38.77)],
}
INY_FR = {("HWC", "WW"): (8.5, .32, .98), ("PWC", "WW"): (8.7, .29, .95), ("HWC", "LM"): (11.5, .32, .99),
          ("PWC", "LM"): (11.2, .33, .98)}
WATER = {"WW": dict(matrix="wastewater_effluent", ph=7.2, doc_mg_L=4.9, dom_type="natural"),
         "LM": dict(matrix="surface_water", ph=7.2, doc_mg_L=2.0, dom_type="natural")}

# ---------------------------------------------------------------- B007 Liu N. et al. 2024
NA_MAT = {"R": (1133.91, 0.59, 732.89, 3.73, "none", None),
          "R-Fe": (694.15, 0.31, 583.23, 4.95, "metal_oxide_fe", "FeCl3 (Fe0/FeO/Fe2O3/Fe3O4)"),
          "R-Cu": (681.88, 0.31, 571.09, 4.60, "metal_oxide_other", "Cu(CH3COO)2 -> CuO/Cu2O, 300 C")}
NA_ISO = {  # Fig. 4, read by eye: (Ce mg/L, qe mg/g)
    ("PFBA", "R"): [(0.07, 0.4), (0.2, 2.6), (0.45, 5.9), (0.7, 7.8), (1.7, 10.5), (2.5, 11.8)],
    ("PFBA", "R-Fe"): [(0.07, 0.7), (0.18, 5.6), (0.4, 9.2), (0.6, 11.5), (1.35, 16.4)],
    ("PFBA", "R-Cu"): [(0.07, 0.3), (0.2, 3.1), (0.35, 5.1), (0.55, 7.2), (1.05, 9.9), (1.65, 12.1)],
    ("PFPeA", "R"): [(0.15, 7.0), (0.45, 10.5), (1.05, 12.3), (1.95, 17.5), (4.25, 23.7)],
    ("PFPeA", "R-Fe"): [(0.05, 5.6), (0.1, 6.8), (0.25, 10.4), (0.6, 18.2), (2.0, 32.2)],
    ("PFPeA", "R-Cu"): [(0.05, 4.6), (0.13, 7.4), (0.65, 15.1), (1.55, 22.7), (2.15, 27.0)],
}
NA_FR = {("PFBA", "R"): (7.85, 1.96, .94), ("PFBA", "R-Fe"): (14.35, 1.67, .94), ("PFBA", "R-Cu"): (9.36, 1.62, .96),
         ("PFPeA", "R"): (12.75, 2.35, .98), ("PFPeA", "R-Fe"): (22.50, 1.94, .99), ("PFPeA", "R-Cu"): (18.22, 1.96, .99)}
NA_PH = {"PFBA": {"R": (97.5, 80.5, 78, 86), "R-Fe": (96, 85, 82.5, 86), "R-Cu": (97, 82, 79.5, 87)},
         "PFPeA": {"R": (99, 82, 80.5, 86), "R-Fe": (98.5, 92, 85.5, 87), "R-Cu": (98.5, 85.5, 80.5, 87.5)}}
NA_HA = {"PFBA": {"R": (87.5, 90, 92.5, 88.5, 87.5), "R-Fe": (91.8, 91.8, 85.5, 74.5, 71), "R-Cu": (88.5, 94.3, 92.5, 84.5, 78)},
         "PFPeA": {"R": (97, 99.2, 99.5, 97.5, 97), "R-Fe": (98, 98.7, 97, 89, 82), "R-Cu": (96.5, 99.4, 99, 95.5, 88.5)}}
NA_IS = {"PFBA": {"R": (87.5, 70.5, 74, 43.5, 63.5), "R-Fe": (88, 72, 65, 57.5, 66), "R-Cu": (88.5, 72, 55.5, 67, 65)},
         "PFPeA": {"R": (97, 66.5, 71.5, 54.5, 72), "R-Fe": (98, 74, 68, 64.5, 71), "R-Cu": (96.5, 73, 56, 78.5, 73.5)}}
# Fig. 9, 50 ug/L each of 7 PFAS; only PFBA/PFPeA are below 100 % (others censored, not entered)
NA_MIX = {"deionized": {"R": (84, 100), "R-Fe": (87, 100), "R-Cu": (85, 100)},
          "tap": {"R": (82, 98), "R-Fe": (78, 94), "R-Cu": (76, 89)},
          "lake": {"R": (75, 97), "R-Fe": (69, 89), "R-Cu": (62, 85)},
          "river": {"R": (78, 91), "R-Fe": (72, 89), "R-Cu": (71, 84)}}
# Table S2 (mg/L): TOC, K, Na, Ca, Mg, Cl, CO3, NO3, SO4, pH
NA_WATER = {"lake": (11.62, .55, 0, 8.65, 1.86, 7.88, 94.50, 5.17, 34.48, 7.60),
            "river": (4.48, .77, 3.84, 0, 4.95, 27.54, 150.84, 37.79, 101.13, 7.76),
            "tap": (2.68, .56, 0, 9.96, 2.44, 15.39, 108.99, 12.63, 35.81, 7.85),
            "deionized": (0.44, .18, 0, 0, 0, 0.20, 0, 0.84, 0, 7.02)}
NA_MATRIX = {"lake": "surface_water", "river": "surface_water", "tap": "drinking_water", "deionized": "deionized"}


def extract(b):
    # ======================================================== B001
    sid = b.study(study_id="B001", scope="biochar", doi="10.1016/j.chemosphere.2017.05.161", first_author="Inyang",
                  year=2017, journal="Chemosphere", title="The use of carbon adsorbents for the removal of perfluoroalkyl "
                  "acids from potable reuse systems", screen_decision="include", extractor="CL", q_equilibrium_verified=2,
                  q_analytical=1, q_controls=2, q_characterisation=1, q_replication=1, data_availability="supplementary",
                  notes="Screening of 5 biochars + GAC for PFBA/PFOA (Table 2, 1 mg/L, 0.33 g/L, 7 d, pH 7.2); PFOA "
                        "isotherms on HWC/PWC in wastewater effluent and Lake Mead water (Table S3 points, 30 d); PFBA "
                        "kinetic qe in wastewater. Pilot columns excluded.")
    aid = {}
    for n, (m, v) in enumerate(INY_MAT.items(), start=1):
        cls, prep, feed, fc, T, act, ssa, pv, C, H, N, O, pH, pzc = v
        aid[m] = b.ads(sid, n, name_in_paper=m, adsorbent_class=cls, commercial=True, feedstock=feed, feedstock_class=fc,
                       pyrolysis_temp_C=T, activation=act, modification_class="none", bet_m2_g=ssa, v_total_cm3_g=pv,
                       ph_pzc=pzc, C_wt_pct=C, H_wt_pct=H, N_wt_pct=N, O_wt_pct=O if O < 50 else None,
                       elemental_basis="unknown", particle_size_um=675.0,
                       notes=f"Table 1: {prep}; carbon pH {pH}. Sieved 0.35-1 mm." +
                             (" O = 81.2 % is by difference incl. ash, not entered." if O >= 50 else ""))
    base = dict(temp_C=22.0, dose_g_L=1 / 3, equilibrium_reached=True, conc_unit="mg/L", system="single_solute")
    for m, (pfba, pfoa) in INY_T2.items():
        for p, r in (("PFBA", pfba), ("PFOA", pfoa)):
            eid = b.exp(sid, aid[m], p, f"{aid[m]}_MQ", matrix="synthetic_background", ph=7.2, ph_is_equilibrium=True,
                        na_mM=0.15, ionic_strength_mM=0.2, doc_mg_L=0.0, dom_type="none", contact_time_h=7 * 24.0,
                        **base, notes="Table 2 screening; Milli-Q + phosphate buffer (stated as 1 mM and as "
                                      "0.05 mM NaH2PO4 + 0.05 mM Na2HPO4)")
            q = "upper_bound" if r == 0 else "exact"
            b.pt(eid, 0, c0=1.0, removal_pct=r, value_qualifier=q, source="table", source_location="Table 2",
                 notes="0 % removal reported" if r == 0 else None)
    for (m, w), pts in INY_ISO.items():
        eid = b.exp(sid, aid[m], "PFOA", f"{aid[m]}_{w}", ph_is_equilibrium=True, contact_time_h=30 * 24.0,
                    **WATER[w], **base, notes="PFOA isotherm, 30 d, 1 mM phosphate buffer; water quality Table S1")
        for k, (ce, qe) in enumerate(pts):
            b.pt(eid, k, ce=ce, qe=qe, qe_unit="mg/g", value_qualifier="exact", source="supplementary",
                 source_location="Table S3 (mean of duplicates)")
        KF, n, r2 = INY_FR[(m, w)]
        b.iso(eid, model="freundlich", freundlich_KF=KF, freundlich_exponent=n, freundlich_convention="exponent_on_Ce",
              KF_q_unit="mg/g", KF_c_unit="mg/L", r2=r2, ce_min=pts[0][0], ce_max=pts[-1][0], source="table",
              source_location="Table 3 (S = KF Ce^n)")
    for m, qe in (("HWC", 0.58), ("PWC", 0.36)):
        eid = b.exp(sid, aid[m], "PFBA", f"{aid[m]}_WW_kin", ph_is_equilibrium=True, contact_time_h=30 * 24.0,
                    **WATER["WW"], **base, notes="PFBA kinetics in wastewater effluent; qe from first-order fit "
                                                 "(Table 3, r2 0.50 / 0.82)")
        b.pt(eid, 0, c0=1.0, qe=qe, qe_unit="mg/g", value_qualifier="approximate", source="table",
             source_location="Table 3 (first-order qe)")
    b.note(sid, "inconsistency", "Fig. S2 caption says '1 ug/L PFOA or PFBA'; methods and Table 2 say 1 mg/L. Kd values in "
                                 "Table 2 match 1 mg/L at 0.33 g/L, so 1 mg/L was entered.")
    b.note(sid, "excluded", "Leopold anthracite (screened only in pilot) and 18-month pilot columns (9 PFAA) excluded - "
                            "flow-through.")

    # ======================================================== B007
    sid = b.study(study_id="B007", scope="biochar", doi="10.1016/j.scitotenv.2024.174223", first_author="Liu", year=2024,
                  journal="Science of the Total Environment", title="Efficient adsorption of short-chain perfluoroalkyl "
                  "substances by pristine and Fe/Cu-loaded reed straw biochars", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=2,
                  q_replication=2, data_availability="in_paper",
                  notes="First author Na Liu (file named 'Na_2024'). Same group as S001 (reed straw, 900 C). PFBA/PFPeA "
                        "isotherms (Fig. 4, read by eye; Freundlich Table 2), pH / HA / ionic-strength series (Figs 5-7) "
                        "and a 7-PFAS mixture in 4 real water matrices (Fig. 9). 0.5 g/L, 24 h, 25 C.")
    aid = {}
    for n, (m, (ssa, pv, micro_ssa, pzc, mod, agent)) in enumerate(NA_MAT.items(), start=1):
        aid[m] = b.ads(sid, n, name_in_paper=m, adsorbent_class="pristine_biochar" if mod == "none" else "modified_biochar",
                       feedstock="reed straw (Phragmites australis)", feedstock_class="grass", pyrolysis_temp_C=900,
                       activation="none", modification_class=mod, modifier_agent=agent, bet_m2_g=ssa, v_total_cm3_g=pv,
                       ph_pzc=pzc, pore_method="HK", particle_size_um=150.0,
                       notes=f"Table 1; micropore SSA {micro_ssa} m2/g (HK) - micropore VOLUME not reported; pHpzc from "
                             "zeta-pH (Fig. 5c), i.e. an isoelectric point. Pulverised, <150 um (100 mesh).")
    base = dict(temp_C=25.0, dose_g_L=0.5, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L")
    for (p, m), pts in NA_ISO.items():
        eid = b.exp(sid, aid[m], p, f"{aid[m]}_iso_pH7", system="single_solute", matrix="deionized", ph=7.0, **base,
                    notes="Isotherm C0 0.05-10 mg/L, pH 7")
        for k, (ce, qe) in enumerate(pts):
            b.pt(eid, k, ce=ce, qe=qe, qe_unit="mg/g", value_qualifier="approximate", source="figure_digitized",
                 source_location="Fig. 4, read by eye")
        KF, n_, r2 = NA_FR[(p, m)]
        b.iso(eid, model="freundlich", freundlich_KF=KF, freundlich_exponent=n_, freundlich_convention="n_in_1_over_n",
              KF_q_unit="mg/g", KF_c_unit="mg/L", r2=r2, ce_min=pts[0][0], ce_max=pts[-1][0], source="table",
              source_location="Table 2 (qe = KF Ce^(1/n)); Ce range from Fig. 4")
    one = dict(system="single_solute", **base)
    for p in ("PFBA", "PFPeA"):
        for m in NA_MAT:
            for pH, r in zip((3, 6, 7, 10), NA_PH[p][m]):
                eid = b.exp(sid, aid[m], p, f"{aid[m]}_{p}_pH{pH}", matrix="deionized", ph=float(pH), **one,
                            notes="Fig. 5 pH series, C0 1 mg/L (caption '0.5 mg/L adsorbent' read as 0.5 g/L)")
                b.pt(eid, 0, c0=1.0, removal_pct=r, value_qualifier="approximate", source="figure_digitized",
                     source_location="Fig. 5, read by eye")
            for ha, r in zip((0, 1, 10, 30, 50), NA_HA[p][m]):
                eid = b.exp(sid, aid[m], p, f"{aid[m]}_{p}_HA{ha}", matrix="synthetic_background" if ha else "deionized",
                            doc_mg_L=0.5 * ha, dom_type="humic_acid" if ha else "none", **one,
                            notes="Fig. 6 HA series (pH not stated); DOC = 0.5 x HA assumed")
                b.pt(eid, 0, c0=1.0, removal_pct=r, value_qualifier="approximate", source="figure_digitized",
                     source_location="Fig. 6, read by eye")
            for I, r in zip((0, 10, 100, 1000, 2000), NA_IS[p][m]):
                eid = b.exp(sid, aid[m], p, f"{aid[m]}_{p}_IS{I}", matrix="synthetic_background" if I else "deionized",
                            ionic_strength_mM=float(I), na_mM=float(I), cl_mM=float(I), **one,
                            notes="Fig. 7 ionic-strength series; electrolyte not named (NaCl assumed)")
                b.pt(eid, 0, c0=1.0, removal_pct=r, value_qualifier="approximate", source="figure_digitized",
                     source_location="Fig. 7, read by eye")
    for w, vals in NA_MIX.items():
        toc, k, na, ca, mg, cl, co3, no3, so4, pH = NA_WATER[w]
        ions = dict(k_mM=k / 39.10, na_mM=na / 22.99, ca_mM=ca / 40.08, mg_mM=mg / 24.31, cl_mM=cl / 35.45,
                    hco3_mM=co3 / 61.02, no3_mM=no3 / 62.00, so4_mM=so4 / 96.06)
        for m, (pfba, pfpea) in vals.items():
            cs = f"{aid[m]}_mix7_{w}"
            for p, r in (("PFBA", pfba), ("PFPeA", pfpea)):
                eid = b.exp(sid, aid[m], p, cs, system="mixture", n_pfas_in_mixture=7, matrix=NA_MATRIX[w], ph=pH,
                            doc_mg_L=toc, dom_type="natural" if w != "deionized" else "none", **ions, **base,
                            notes="Fig. 9: 50 ug/L each of 7 PFAS in synthetic wastewater made with this water (Table S2, "
                                  "TOC as DOC; 'CO3' entered as HCO3 - speciation not stated). PFBS, PFHxA, PFHxS, PFOA, "
                                  "PFOS were 100 % removed (censored, not entered).")
                b.pt(eid, 0, c0=0.05, removal_pct=r, value_qualifier="approximate", source="figure_digitized",
                     source_location="Fig. 9, read by eye",
                     notes="100 % removal -> censored" if r >= 100 else None)
    b.note(sid, "inconsistency", "Text gives SSA of R as 1139.91 m2/g, Table 1 as 1133.91 m2/g (table value entered). "
                                 "HA = 0 removals (Fig. 6) differ from pH 7 removals (Fig. 5) for the same conditions "
                                 "(PFBA on R: 87.5 vs 78 %).")
    b.note(sid, "decision", "Freundlich n > 1 in qe = KF Ce^(1/n) -> exponent 0.43-0.62, plausible; refit from Fig. 4 points "
                            "preferred by the pipeline.")
    b.note(sid, "to_digitise", "Fig. 4 isotherms and Figs 5-7, 9 were read by eye; re-digitise with WebPlotDigitizer.")

    # ======================================================== screened out
    out = [
        ("B002", "10.1016/j.scitotenv.2019.133606", "Zhang", 2019, "Science of the Total Environment",
         "Adsorption of perfluoroalkyl and polyfluoroalkyl substances (PFASs) from aqueous solution - A review",
         "review", "secondary_source",
         "Review (not the waste-wood biochar primary study listed in snowball_candidates rank 2 - that lead was misattributed). "
         "Reference list can be mined for primary studies."),
        ("B003", "10.1038/s44296-024-00022-y", "Li", 2024, "npj Materials Sustainability",
         "Research progress on synthesis mechanism and performance evaluation of ball milling biochar-iron based materials",
         "review", "secondary_source", "Review of ball-milled biochar-Fe materials; not PFAS-specific."),
        ("B004", "10.1016/j.chemosphere.2019.125542", "Zhang", 2020, "Chemosphere",
         "Enhanced removal of aqueous Cr(VI) by a green synthesized nanoscale zero-valent iron supported on oak wood biochar",
         "other", "biochar", "Cr(VI), not PFAS."),
        ("B005", "10.1016/j.scitotenv.2020.136650", "Liu", 2020, "Science of the Total Environment",
         "Remediation and its biological responses of Cd contaminated sediments using biochar and minerals with nanoscale "
         "zero-valent iron loading", "other", "biochar", "Cd in sediments, not PFAS."),
        ("B006", "10.1016/j.envpol.2019.01.005", "Dalahmeh", 2019, "Environmental Pollution",
         "Potential of biochar filters for onsite wastewater treatment: Effects of active and inactive biofilms on adsorption "
         "of per- and polyfluoroalkyl substances in laboratory column experiments", "column_only", "biochar",
         "Column filters (22 weeks, 13 PFAS incl. PFBA, PFBS) - column list. SI data statement: data confidential."),
        ("B008", "", "Muoghalu", 2025, "Environ. Sci.: Water Res. Technol.",
         "Domestic wastewater treatment using oakwood biochar: filter column performance, influencing factors, and machine "
         "learning predictions", "other", "biochar", "Nutrients/COD in septic effluent; no PFAS."),
        ("B009", "10.3389/fenvs.2023.1095920", "Muoghalu", 2023, "Frontiers in Environmental Science",
         "Biochar as a novel technology for treatment of onsite domestic wastewater: A critical review", "review",
         "secondary_source", "Review; no PFAS data."),
        ("B0010", "10.1016/j.scitotenv.2024.176199", "Bui", 2024, "Science of the Total Environment",
         "Biochar-based fixed filter columns for water treatment: A comprehensive review", "review", "secondary_source",
         "Review of biochar columns."),
        ("B0011", "10.3390/w10121835", "Perez-Mercado", 2018, "Water",
         "Potential of Biochar Filters for Onsite Wastewater Treatment: Effects of Biochar Type, Physical Properties and "
         "Operating Conditions", "other", "biochar", "COD/N/P in wastewater filters; no PFAS."),
    ]
    for sid, doi, au, yr, jn, ti, why, scope, note in out:
        b.study(study_id=sid, scope=scope, doi=doi, first_author=au, year=yr, journal=jn, title=ti,
                screen_decision="exclude", exclusion_reason=why, extractor="CL", notes=note)
