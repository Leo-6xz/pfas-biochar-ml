"""Batch 8: B0067-B0075 and B0153 (tier-2 retrieval list, received 24 Dec 2026, 21:47).

Same consistency screen as batch 7 (q vs. C0/dose maximum; fits vs. measured points).
"""
from batch6 import _iso_pair
from batch7 import _pt_from_q

EX = "exclude"


def extract(b):
    # ======================================================== B0067 Papini 2024 (Materials) pinewood / date-seed
    sid = b.study(study_id="B0067", scope="biochar", doi="10.3390/ma17174169", first_author="Petrangeli Papini",
                  year=2024, journal="Materials", title="Adsorption technology for PFAS removal in water: comparison "
                  "between novel carbonaceous materials", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=1, q_replication=1,
                  data_availability="supplementary",
                  notes="Pinewood gasification char (Burkhardt) and date-seed pyrolysis char; single PFAS (PFHxA, GenX, "
                        "PFOA, PFOS, PFDA, PFTeDA), 2 g/L (2 mg sorbent), C0 0.5-40 mg/L, 24 h. SI Table S4 Freundlich "
                        "parameters NOT entered: q/Ce units undefined ('KF L/g'), PFOA-DS exponent exactly 1.00 with "
                        "r2 1.00, GenX-DS KF 8e-14 with exponent 3.55, and Ce in Fig. 5 (<=9000 ug/L) does not match "
                        "C0 up to 40 mg/L.")
    for n, (nm, feed, vt, vmi, ssa, smi, note) in enumerate(
            [("PW", "pinewood (gasification, Burkhardt GmbH)", .383, .136, 343.0, 224.0, "gasification char, powder"),
             ("DS", "date seeds (high-temperature pyrolysis)", .136, .110, 290.0, 270.0, "Briska University, Algeria")],
            start=1):
        b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar", feedstock=feed,
              feedstock_class="wood" if nm == "PW" else "food_waste", activation="none", modification_class="none",
              bet_m2_g=ssa, v_total_cm3_g=vt, v_micro_cm3_g=vmi, v_meso_cm3_g=round(vt - vmi, 3),
              frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="unknown",
              notes=f"Table 1 (volumes printed as m3/g, read as cm3/g); micropore area {smi} m2/g; {note}")
    b.note(sid, "to_digitise", "Fig. 5 isotherm points (PFHxA and GenX short-chain; PW and DS) - would replace the "
                               "unusable SI Table S4 fits.")

    # ======================================================== B0068 Deng 2023 (Chemosphere) sulfobetaine polymer / BC
    sid = b.study(study_id="B0068", scope="biochar", doi="10.1016/j.chemosphere.2023.140051", first_author="Deng",
                  year=2023, journal="Chemosphere", title="Efficient removal of per- and polyfluoroalkyl substances "
                  "from biochar composites: cyclic adsorption and spent regenerant treatment", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=2,
                  q_replication=1, data_availability="supplementary",
                  notes="Wood-chip BC (600 C) and BC-P(SB-co-AM) (sulfobetaine methacrylate/acrylamide copolymer grafted). "
                        "Single-solute isotherms PFOS/PFOA/PFBS/PFBA, 15 mg in 150 mL (0.1 g/L), C0 2-100 mg/L; pH and "
                        "temperature not stated. SI Table S4 Freundlich + Langmuir (consistent with each other).")
    b.ads(sid, 1, name_in_paper="BC", adsorbent_class="pristine_biochar", feedstock="wood chips", feedstock_class="wood",
          pyrolysis_temp_C=600.0, residence_time_h=2.0, activation="none", modification_class="none", bet_m2_g=22.82,
          v_total_cm3_g=.029, pore_diam_avg_nm=3.01, ph_pzc=3.34, C_wt_pct=79.63, H_wt_pct=4.46, O_wt_pct=12.84,
          N_wt_pct=.52, S_wt_pct=.21, elemental_basis="unknown", notes="SI Tables S1-S2; pzc text (Fig. S6)")
    a = b.ads(sid, 2, name_in_paper="BC-P(SB-co-AM)", adsorbent_class="biochar_composite", feedstock="wood chips",
              feedstock_class="wood", pyrolysis_temp_C=600.0, residence_time_h=2.0, activation="none",
              modification_class="amine_or_quaternary_ammonium",
              modifier_agent="poly(sulfobetaine methacrylate-co-acrylamide), radical polymerisation on BC",
              bet_m2_g=167.34, v_total_cm3_g=.208, pore_diam_avg_nm=5.63, ph_pzc=7.55, C_wt_pct=56.82, H_wt_pct=6.22,
              O_wt_pct=20.56, N_wt_pct=10.21, S_wt_pct=5.33, elemental_basis="unknown",
              notes="SI Tables S1-S2; zwitterionic (quaternary ammonium + sulfonate)")
    s4 = {"PFOS": (197.35, .1843, .9764, 370.15, 1.1766, .8776), "PFOA": (159.04, .2266, .9741, 325.93, 1.8345, .9044),
          "PFBS": (111.03, .2316, .9537, 233.62, 1.3539, .9460), "PFBA": (92.27, .2315, .9649, 197.54, 1.2280, .9506)}
    for p, (KF, inv, r2F, qm, KL, r2L) in s4.items():
        eid = b.exp(sid, a, p, f"{a}_iso", system="single_solute", matrix="deionized", dose_g_L=0.1,
                    contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=2.0, c0_max=100.0,
                    notes="15 mg in 150 mL; pH/temperature not stated; equilibrium time from Fig. 3")
        _iso_pair(b, eid, [("freundlich", (KF, inv), r2F), ("langmuir", (qm, KL), r2L)], 2.0, 100.0, 0.1, "mg/g",
                  "mg/L", "SI Table S4")
    b.note(sid, "caution", "PFBA capacity (Qm 198 mg/g) is close to PFOS (370 mg/g) on a 167 m2/g composite - "
                           "plausible for anion exchange but high; pH unknown.")

    # ======================================================== B0069 Yu 2023 (JEM) PPy/pine-sawdust biochar
    sid = b.study(study_id="B0069", scope="biochar", doi="10.1016/j.jenvman.2023.118745", first_author="Yu", year=2023,
                  journal="J. Environ. Manage.", title="In situ self-sacrificial synthesis of polypyrrole/biochar "
                  "composites for efficiently removing short- and long-chain perfluoroalkyl acid from contaminated water",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="Pine sawdust BC 700 C; PPy/BC via Fe3+ from HCl-dissolved Fe3O4/BC. Single-solute isotherms "
                        "PFBA/PFBS/PFOA/PFOS, 20 mg in 50 mL (0.4 g/L), C0 10-800 mg/L, 25 C, 40 h, pH not adjusted. "
                        "Table 1 Freundlich (n^-1) and Langmuir. Effects of pH/anions at 1 mg/L multi-solute: figures only.")
    b.ads(sid, 1, name_in_paper="BC", adsorbent_class="pristine_biochar", feedstock="pine sawdust", feedstock_class="wood",
          pyrolysis_temp_C=700.0, residence_time_h=2.0, activation="none", modification_class="none", bet_m2_g=362.0,
          C_wt_pct=83.1, H_wt_pct=2.65, N_wt_pct=0.0, elemental_basis="unknown", notes="SI Table S2")
    a = b.ads(sid, 2, name_in_paper="PPy/BC", adsorbent_class="biochar_composite", feedstock="pine sawdust",
              feedstock_class="wood", pyrolysis_temp_C=700.0, residence_time_h=2.0, activation="none",
              modification_class="cationic_polymer",
              modifier_agent="polypyrrole (3 mL Py) via Fe3+ released from Fe3O4/BC (self-sacrificial)", bet_m2_g=34.8,
              C_wt_pct=55.3, H_wt_pct=6.10, N_wt_pct=11.2, elemental_basis="unknown", notes="SI Table S2")
    t1 = {"PFBA": (68.4, .400, .960, 829.0, .0166, .999), "PFBS": (103.0, .252, .944, 456.0, .0795, .994),
          "PFOA": (388.0, .189, .838, 1050.0, .671, .996), "PFOS": (260.0, .151, .954, 608.0, .203, .955)}
    for p, (KF, inv, r2F, qm, KL, r2L) in t1.items():
        eid = b.exp(sid, a, p, f"{a}_iso", system="single_solute", matrix="deionized", temp_C=25.0, dose_g_L=0.4,
                    contact_time_h=40.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=10.0, c0_max=800.0,
                    notes="20 mg in 50 mL; pH not adjusted")
        _iso_pair(b, eid, [("freundlich", (KF, inv), r2F), ("langmuir", (qm, KL), r2L)], 10.0, 800.0, 0.4, "mg/g",
                  "mg/L", "Table 1")
    b.note(sid, "to_digitise", "Fig. 4/5: pH 3-11, HA, anions and NaCl effects (4 PFAAs at 1 mg/L, 0.4 g/L).")

    # ======================================================== B0070 Liu 2023 (CEJ) Fe-doped / ball-milled maize straw
    sid = b.study(study_id="B0070", scope="biochar", doi="10.1016/j.cej.2023.146888", first_author="Liu", year=2023,
                  journal="Chemical Engineering Journal", title="Porous Fe-doped graphitized biochar: an innovative "
                  "approach for co-removing per-/polyfluoroalkyl substances with different chain lengths from natural "
                  "waters and wastewater", screen_decision="include", extractor="CL", q_equilibrium_verified=2,
                  q_analytical=1, q_controls=1, q_characterisation=2, q_replication=2, data_availability="supplementary",
                  notes="Maize straw, 4 treatments (BC, M-BC wet ball-milled, Fe-BC FeCl3-impregnated, Fe-M-BC both) x "
                        "500/700/900 C, plus commercial GAC and PAC. Single-solute PFOA/PFBA isotherms, 50 mg in 40 mL "
                        "(1.25 g/L) 50 mM CaCl2, pH 6.5 +/- 0.2, 25 C, 48 h, C0 0-100 mg/L (HPLC). SI Tables S10/S11 "
                        "(Freundlich exponent on Ce; Langmuir). BC500-900 PFBA sorption too low to fit.")
    s9 = {"Fe-M-BC900": (79.5, .10, .08, .02, 4.91, (38.7, .93, .80), 46.4, "metal_oxide_fe", "FeCl3 36 g/L + wet ball milling", 900),
          "Fe-M-BC700": (16.6, .06, .05, .01, 13.5, (34.2, .62, .93), 44.8, "metal_oxide_fe", "FeCl3 36 g/L + wet ball milling", 700),
          "Fe-M-BC500": (10.2, .03, .03, 0.0, 10.8, (35.5, 1.20, 1.11), 41.5, "metal_oxide_fe", "FeCl3 36 g/L + wet ball milling", 500),
          "Fe-BC900": (14.3, .04, .04, 0.0, 10.9, (39.6, .81, .77), 41.6, "metal_oxide_fe", "FeCl3 36 g/L impregnation", 900),
          "Fe-BC700": (15.3, .04, .04, 0.0, 10.4, (38.5, .71, 1.10), 41.5, "metal_oxide_fe", "FeCl3 36 g/L impregnation", 700),
          "Fe-BC500": (8.75, .02, .02, 0.0, 11.4, (36.7, 1.38, 1.35), 36.2, "metal_oxide_fe", "FeCl3 36 g/L impregnation", 500),
          "M-BC900": (158.0, .14, .08, .05, 3.31, (41.5, .75, .96), 47.9, "other", "wet ball milling", 900),
          "M-BC700": (201.0, .13, .07, .07, 2.68, (40.2, .78, 1.14), 44.4, "other", "wet ball milling", 700),
          "M-BC500": (25.5, .05, .04, .01, 7.20, (40.7, 1.44, 1.87), 38.5, "other", "wet ball milling", 500),
          "BC900": (64.1, .08, .06, .02, 4.39, (44.1, .83, 1.26), 38.3, "none", None, 900),
          "BC700": (171.0, .10, .04, .06, 2.24, (44.3, .94, 1.06), 35.1, "none", None, 700),
          "BC500": (7.05, .02, .02, 0.0, 11.2, (40.8, 1.67, 3.15), 35.2, "none", None, 500)}
    ids = {}
    for n, (nm, (ssa, vt, vme, vmi, d, (C, H, N), ash, mod, agent, T)) in enumerate(s9.items(), start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar" if mod == "none" else "modified_biochar",
                        feedstock="maize straw", feedstock_class="crop_residue", pyrolysis_temp_C=float(T),
                        residence_time_h=2.0, activation="none", modification_class=mod, modifier_agent=agent,
                        bet_m2_g=ssa, v_total_cm3_g=vt, v_micro_cm3_g=vmi, v_meso_cm3_g=vme,
                        frac_pores_lt_2nm=round(vmi / vt, 3) if vt else None, pore_diam_avg_nm=d, pore_method="unknown",
                        C_wt_pct=C, H_wt_pct=H, N_wt_pct=N, ash_wt_pct=ash, elemental_basis="unknown",
                        notes="SI Tables S6, S9 (volumes to 2 dp; Vmicro 0.00 = below 0.005)")
    ids["GAC"] = b.ads(sid, 13, name_in_paper="GAC", adsorbent_class="activated_carbon_ref", commercial=True,
                       feedstock="unknown (commercial GAC)", feedstock_class="unknown", activation="other",
                       modification_class="none", bet_m2_g=651.0, particle_size_um=1500.0, notes="SI Table S17")
    ids["PAC"] = b.ads(sid, 14, name_in_paper="PAC", adsorbent_class="activated_carbon_ref", commercial=True,
                       feedstock="unknown (commercial PAC)", feedstock_class="unknown", activation="other",
                       modification_class="none", bet_m2_g=998.0, particle_size_um=40.0, notes="SI Table S17")
    s10 = {  # name: (PFOA KF, n, r2, PFBA KF, n, r2)   Freundlich Qe = Kf Ce^n (mg/g, mg/L)
        "Fe-M-BC900": (7.733, .422, .947, 2.685, .343, .956), "Fe-M-BC700": (2.127, .308, .930, .498, .326, .948),
        "Fe-M-BC500": (1.299, .445, .989, .370, .537, .961), "Fe-BC900": (2.188, .478, .971, .574, .336, .977),
        "Fe-BC700": (1.916, .364, .979, .512, .397, .968), "Fe-BC500": (1.508, .330, .979, .248, .498, .983),
        "M-BC900": (2.474, .445, .956, .236, .410, .971), "M-BC700": (2.027, .384, .960, .238, .386, .976),
        "M-BC500": (1.285, .222, .981, .214, .411, .976), "BC900": (1.493, .364, .945, None, None, None),
        "BC700": (1.651, .380, .950, None, None, None), "BC500": (.686, .277, .977, None, None, None),
        "GAC": (9.25, .351, .958, 1.22, .192, .931), "PAC": (9.71, .360, .949, 1.39, .292, .972)}
    s11 = {  # name: (PFOA Qm, KL, r2, PFBA Qm, KL, r2)
        "Fe-M-BC900": (38.62, .222, .998, 10.07, .212, .994), "Fe-M-BC700": (7.29, .266, .994, 1.62, .292, .986),
        "Fe-M-BC500": (4.26, .383, .990, 1.52, .310, .989), "Fe-BC900": (5.66, .768, .996, 1.23, .945, .996),
        "Fe-BC700": (4.36, .883, .992, 1.13, .958, .995), "Fe-BC500": (3.38, .871, .991, .57, .907, .998),
        "M-BC900": (5.68, 1.063, .992, .50, 1.12, .994), "M-BC700": (4.18, 1.126, .996, .45, 1.44, .997),
        "M-BC500": (2.13, 1.570, .986, .41, 1.36, .934), "BC900": (2.90, 1.579, .993, None, None, None),
        "BC700": (3.26, 1.425, .991, None, None, None), "BC500": (1.22, 1.726, .975, None, None, None),
        "GAC": (34.73, .259, .996, 2.25, 1.18, .979), "PAC": (37.47, .247, .998, 3.89, .405, .981)}
    for nm in s10:
        for j, p in ((0, "PFOA"), (3, "PFBA")):
            KF, n_, r2F = s10[nm][j:j + 3]
            qm, KL, r2L = s11[nm][j:j + 3]
            if KF is None:
                continue
            eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_iso", system="single_solute", matrix="synthetic_background",
                        ph=6.5, temp_C=25.0, ca_mM=50.0, cl_mM=100.0, ionic_strength_mM=150.0,
                        dose_g_L=1.25, contact_time_h=48.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=0.5,
                        c0_max=100.0, notes="50 mg in 40 mL 50 mM CaCl2; lowest nonzero C0 not stated (0.5 assumed)")
            _iso_pair(b, eid, [("langmuir", (qm, KL), r2L), ("freundlich", (KF, n_), r2F)], 0.5, 100.0, 1.25, "mg/g",
                      "mg/L", "SI Tables S10-S11", assumed=" (C0,min 0.5 mg/L assumed)")
    b.note(sid, "caution", "Vmicro reported to 2 dp only (many 0.00); FeCl3-treated chars have 36-46 % ash.")

    # ======================================================== B0071 Nguyen 2023 (Chemosphere) biosolids + commercial BC
    sid = b.study(study_id="B0071", scope="biochar", doi="10.1016/j.chemosphere.2023.139412", first_author="Nguyen",
                  year=2023, journal="Chemosphere", title="Investigation on removal of perfluorooctanoic acid (PFOA), "
                  "perfluorooctane sulfonate (PFOS), perfluorohexane sulfonate (PFHxS) using water treatment sludge "
                  "and biochar", screen_decision="include", extractor="CL", q_equilibrium_verified=0, q_analytical=2,
                  q_controls=1, q_characterisation=1, q_replication=1, data_availability="supplementary",
                  notes="1 g in 50 mL (20 g/L), DI water, 20 C, 24 h. SI Tables S3/S4 report concentrations labelled "
                        "'ppb' but the text gives C0 ~1 ug/L (single) and 0.17-0.29 ug/L (mixture) -> values read as "
                        "ng/L. Only the two biochars entered (WTS sludges are not biochar). No short-chain PFAS.")
    ids = {}
    for n, (nm, feed, fc, ssa, vt, d, sz) in enumerate(
            [("BB", "biosolids (semi-pilot pyrolysis)", "sewage_sludge", 10.88, .032, 3.39, 400.0),
             ("CB", "commercial biochar", "unknown", 211.79, .165, 3.71, 1250.0)], start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar", commercial=nm == "CB",
                        feedstock=feed, feedstock_class=fc, activation="none", modification_class="none", bet_m2_g=ssa,
                        v_total_cm3_g=vt, pore_diam_avg_nm=d, particle_size_um=sz, notes="Table 2")
    s3 = {"BB": {"PFOA": (1040.59, 65.07), "PFOS": (681.17, 100.0), "PFHxS": (1023.24, 41.75)},
          "CB": {"PFOA": (1040.59, 88.07), "PFOS": (681.17, 100.0), "PFHxS": (1023.24, 91.09)}}
    s4m = {"BB": {"PFOA": (181.95, 53.90), "PFOS": (172.16, 100.0), "PFHxS": (297.15, 44.23)},
           "CB": {"PFOA": (181.95, 68.11), "PFOS": (172.16, 100.0), "PFHxS": (297.15, 56.09)}}
    for nm in ids:
        for tag, tab, sysm, loc in (("single", s3, "single_solute", "SI Table S3"), ("mix", s4m, "mixture", "SI Table S4")):
            for p, (c0_ng, rem) in tab[nm].items():
                c0 = round(c0_ng / 1000.0, 5)
                eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_{tag}", system=sysm,
                            n_pfas_in_mixture=3 if sysm == "mixture" else None, matrix="deionized", temp_C=20.0,
                            dose_g_L=20.0, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=c0,
                            c0_max=c0, notes="1 g in 50 mL")
                b.pt(eid, 1, c0=c0, removal_pct=rem, dose_g_L=20.0,
                     value_qualifier="lower_bound" if rem >= 100.0 else "exact", source="supplementary",
                     source_location=f"{loc} (removal %; 'ppb' read as ng/L)")

    # ======================================================== B0072 Steigerwald 2023 (ACS ES&T Eng.) MIP / coffee BC
    sid = b.study(study_id="B0072", scope="biochar", doi="10.1021/acsestengg.2c00336", first_author="Steigerwald",
                  year=2023, journal="ACS ES&T Engineering", title="Novel perfluorooctanesulfonate-imprinted polymer "
                  "immobilized on spent coffee grounds biochar for selective removal of perfluoroalkyl acids in "
                  "synthetic wastewater", screen_decision="include", extractor="CL", q_equilibrium_verified=1,
                  q_analytical=2, q_controls=1, q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="Spent-coffee-ground biochar (858 m2/g) and N-modified / PFOS-MIP composites; PFOS, PFBS, PFOA "
                        "at ~1.2-1.5 mg/L, 100 mg/L sorbent. Kd only as SSA-normalised bars in Fig. 3 - nothing entered.")
    b.ads(sid, 1, name_in_paper="BC", adsorbent_class="pristine_biochar", feedstock="spent coffee grounds",
          feedstock_class="food_waste", activation="none", modification_class="none", bet_m2_g=858.0,
          notes="text (Table 1 image); #30-50 mesh")
    b.note(sid, "to_digitise", "LOW PRIORITY: Fig. 3B Kd (L/m2) for PFOS/PFBS/PFOA on BC and BC@MIP variants, 100 mg/L.")

    # ======================================================== B0073 Kundu 2020 (ES:WRT) biosolids biochar
    sid = b.study(study_id="B0073", scope="biochar", doi="10.1039/d0ew00763c", first_author="Kundu", year=2021,
                  journal="Environ. Sci.: Water Res. Technol.", title="Removal of PFASs from biosolids using a semi-pilot "
                  "scale pyrolysis reactor and the application of biosolids derived biochar for the removal of PFASs "
                  "from contaminated water", screen_decision="include", extractor="CL", q_equilibrium_verified=0,
                  q_analytical=2, q_controls=1, q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="Mainly PFAS destruction during biosolids pyrolysis. Adsorption section: BSBC-600 (biosolids) and "
                        "BMBC-600 (pine sawdust) in two real PFAS-contaminated waters (pH 4.3 and 7.85), results only in "
                        "Fig. 9 (short-chain 19-27 %). Nothing entered.")
    for n, (nm, feed, fc, ssa) in enumerate([("BSBC-600", "biosolids", "sewage_sludge", 55.29),
                                            ("BMBC-600", "pine sawdust", "wood", 79.87)], start=1):
        b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar", feedstock=feed, feedstock_class=fc,
              pyrolysis_temp_C=600.0, activation="none", modification_class="none", bet_m2_g=ssa,
              particle_size_um=400.0, notes="text; sieved 0.3-0.5 mm")
    b.note(sid, "to_digitise", "Fig. 9a/b: % adsorption of PFOS, PFOA, PFHxS, PFBS, PFPeS, PFHpS, PFDoA-PFTeDA on "
                               "BSBC-600 and BMBC-600 in two contaminated waters (dose: check Section 2).")

    # ======================================================== B0074 Celma 2025 (Remediation) 13 biochars, stormwater
    sid = b.study(study_id="B0074", scope="biochar", doi="10.1002/rem.70041", first_author="Celma", year=2025,
                  journal="Remediation", title="Using biochar in static and dynamic flow systems to remediate per- and "
                  "polyfluoroalkyl substances from contaminated stormwater runoff", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=2, q_characterisation=1,
                  q_replication=1, data_availability="supplementary",
                  notes="13 biochars (commercial A-E, G; research F, H-M), 18 g in 180 mL (L/S 10 = 100 g/L) of real "
                        "stormwater (Uppsala pond) spiked with 15 PFAS at 1.25 ug/L each, 7 d. SI Table S1 removal %. "
                        "BET split into external and micropore SURFACE AREA (no micropore volume -> not usable for H1). "
                        "Stormwater pH/DOC/ions not reported.")
    t1 = [("BC-A", "agricultural residues", "crop_residue", 14.4, 6.34, 7.98, True),
          ("BC-B", "bark from pine and spruce", "wood", 74.7, 44.5, 2.78, True),
          ("BC-C", "spruce", "wood", 279.0, 238.0, 2.27, True),
          ("BC-D", "wood/forest residues", "wood", 85.0, 64.7, 4.12, True),
          ("BC-E", "garden residues", "mixed", 221.0, 177.0, 2.82, True),
          ("BC-F", "forest biomass", "wood", 335.0, 251.0, 2.37, False),
          ("BC-G", "wood chips", "wood", 174.0, 124.0, 2.58, True),
          ("BC-H", "waste timber", "wood", 36.8, 23.7, 5.42, False),
          ("BC-I", "demolition wood", "wood", 49.7, 37.1, 5.11, False),
          ("BC-J", "digestate sludge", "other", 78.3, 10.1, 5.74, False),
          ("BC-K", "conifer and broadleaf trees", "wood", 262.0, 188.0, 3.69, False),
          ("BC-L", "conifer and broadleaf trees", "wood", 60.1, 40.8, 2.82, False),
          ("BC-M", "sewage sludge", "sewage_sludge", 36.47, 14.94, 6.87, False)]
    ids = {}
    for n, (nm, feed, fc, ssa, smi, d, com) in enumerate(t1, start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar", commercial=com, feedstock=feed,
                        feedstock_class=fc, activation="none", modification_class="none", bet_m2_g=ssa,
                        pore_diam_avg_nm=d, notes=f"Table 1; micropore surface area {smi} m2/g "
                                                  f"({smi / ssa:.2f} of BET); pyrolysis conditions not reported")
    s1 = {"PFBA": (26.69, 90.61, 21.45, 31.17, 27.54, 47.61, 88.35, 6.20, -6.90, 29.64, 73.50, 39.50, 27.12),
          "PFPeA": (42.85, 98.13, 25.17, 45.25, 48.39, 84.69, 98.52, 14.19, -.78, 37.49, 96.79, 55.02, 39.66),
          "PFHxA": (79.36, 98.65, 45.10, 66.52, 73.58, 98.76, 99.80, 26.84, 5.25, 50.16, 99.20, 74.03, 54.82),
          "PFHpA": (93.65, 98.57, 67.10, 79.03, 87.03, 99.69, 100.00, 46.69, 32.24, 49.13, 99.15, 84.88, 60.25),
          "PFOA": (93.30, 98.37, 87.15, 89.36, 94.17, 99.36, 99.95, 74.49, 64.78, 56.87, 97.75, 92.30, 68.18),
          "PFNA": (86.56, 98.48, 91.23, 93.51, 96.72, 99.16, 99.90, 91.96, 87.78, 71.82, 95.89, 95.77, 71.29),
          "PFDA": (82.82, 98.76, 88.75, 96.77, 99.07, 99.45, 99.93, 98.81, 97.65, 95.42, 99.05, 98.41, 79.03),
          "PFUnDA": (84.28, 98.08, 88.12, 97.54, 99.56, 99.61, 99.90, 99.53, 99.07, 98.97, 99.53, 99.06, 85.94),
          "PFDoDA": (82.89, 96.01, 88.88, 97.96, 99.55, 99.66, 99.88, 99.56, 98.92, 99.35, 99.59, 99.22, 91.93),
          "PFBS": (83.22, 98.82, 42.65, 66.30, 76.63, 98.60, 99.70, 25.40, 10.78, 51.68, 99.12, 77.18, 58.99),
          "PFHxS": (95.13, 98.95, 87.70, 89.50, 94.91, 99.63, 99.96, 73.68, 65.05, 62.21, 98.62, 93.92, 72.85),
          "PFOS": (84.52, 98.95, 91.79, 97.60, 99.05, 99.57, 99.91, 98.82, 97.72, 93.54, 98.80, 98.89, 86.01),
          "6:2 FTS": (91.96, 99.02, 92.49, 91.08, 95.74, 99.46, 99.88, 64.72, 49.68, 52.60, 97.07, 94.21, 69.55)}
    for p, vals in s1.items():
        for (nm, *_), rem in zip(t1, vals):
            if rem <= 0:
                continue  # negative removal = no measurable sorption; not a usable point
            eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_static", system="mixture", n_pfas_in_mixture=15, matrix="other",
                        dose_g_L=100.0, contact_time_h=168.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=1.25,
                        c0_max=1.25, notes="spiked stormwater (Kunsangsdammen pond, Uppsala), L/S 10, 7 d")
            b.pt(eid, 1, c0=1.25, removal_pct=rem, dose_g_L=100.0,
                 value_qualifier="lower_bound" if rem >= 99.5 else "exact", source="supplementary",
                 source_location="SI Table S1 (removal %, PFHxS/PFOS = linear isomer)")
    b.note(sid, "caution", "100 g/L dose: removal >99 % for most long-chain PFAS (censored); Kd resolvable mainly for "
                           "short-chain. Negative removals (BC-I PFBA/PFPeA) dropped. Stormwater chemistry unknown.")
    b.note(sid, "request_data", "Ask for stormwater pH, DOC, Ca/Mg and the biochars' pyrolysis temperature.")

    # ======================================================== B0075 Zhi & Liu 2018 (CEJ) commercial biochar
    sid = b.study(study_id="B0075", scope="biochar", doi="10.1016/j.cej.2018.04.042", first_author="Zhi", year=2018,
                  journal="Chemical Engineering Journal", title="Sorption and desorption of anionic, cationic and "
                  "zwitterionic polyfluoroalkyl substances by soil organic matter and pyrogenic carbonaceous materials",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=2, q_replication=2, data_availability="in_paper",
                  notes="Charcoal Green Pure Biochar MIXED (Charcoal House). Single solute in 5 mM CaCl2 + NaN3, 20 C, pH "
                        "8.1 (biochar), C0 2-3500 ug/L, dose set for 20-80 % sorption (not stated). Table 3 Freundlich "
                        "(KF ug/g (ug/L)^-n, n on Ce) with interpolated Kd at Cw 0.5-100 ug/L. PFOAB/6:2 FTAB/PFOAAmS "
                        "(zwitterionic/cationic) not in the PFAS table; peat and soot not biochar.")
    a = b.ads(sid, 1, name_in_paper="Biochar", adsorbent_class="pristine_biochar", commercial=True,
              feedstock="unknown (Charcoal Green Pure Biochar MIXED)", feedstock_class="unknown", activation="none",
              modification_class="none", bet_m2_g=442.0, v_total_cm3_g=.36, ph_pzc=8.6, C_wt_pct=86.3, H_wt_pct=1.1,
              N_wt_pct=.3, O_wt_pct=1.3, S_wt_pct=0.0, ash_wt_pct=11.0, elemental_basis="unknown", notes="Table 2")
    for p, KF, n_, r2 in (("PFOS", 5.37, .73, .99), ("PFOA", 1.03, .82, .98)):
        eid = b.exp(sid, a, p, f"{a}_iso", system="single_solute", matrix="synthetic_background", ph=8.1, temp_C=20.0,
                    ca_mM=5.0, cl_mM=10.0, ionic_strength_mM=15.0, contact_time_h=168.0, equilibrium_reached=True,
                    conc_unit="ug/L", c0_min=2.0, c0_max=3500.0, notes="5 mM CaCl2, 200 mg/L NaN3")
        b.iso(eid, model="freundlich", freundlich_KF=KF, freundlich_exponent=n_, freundlich_convention="exponent_on_Ce",
              KF_q_unit="ug/g", KF_c_unit="ug/L", r2=r2, ce_min=0.5, ce_max=100.0, source="table",
              source_location="Table 3 (Ce range = Cw range of the interpolated Kd)")

    # ======================================================== B0153 Hanphaiboon 2026 (SM&T) steam-activated coffee grounds
    sid = b.study(study_id="B0153", scope="biochar", doi="10.1016/j.susmat.2026.e01857", first_author="Hanphaiboon",
                  year=2026, journal="Sustainable Materials and Technologies", title="Sustainable nitrogen-self-doped "
                  "coffee ground-derived activated carbon for efficient adsorption of short- and long-chain PFAS: "
                  "mechanistic insights and practical applications", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=2, q_controls=2, q_characterisation=2, q_replication=2,
                  data_availability="supplementary",
                  notes="Spent coffee grounds carbonised 450-650 C then steam-activated 800-950 C (CGAC = CGAC-900, "
                        "~1240 m2/g). Single-solute PFOS/PFBS, 2.5 mg in 100 mL (0.025 g/L), UP water, pH 7.0, 25 C, "
                        "72 h. Isotherms (Table 4; q ug/g, Ce ug/L): PFOS 50-15000, PFBS 50-2000 ug/L. Kinetic qe at "
                        "200 ug/L (Table 3). Filter-loss controls done (PFOS centrifuged). Commercial coconut/bamboo AC "
                        "only in Fig. 2b.")
    s3 = [("CGBC", "pristine_biochar", None, None, 4.00, .008, 7.56, .2166),
          ("CGAC-800", "activated_biochar", "physical_steam", 800.0, 816.99, .35, .86, .9147),
          ("CGAC-850", "activated_biochar", "physical_steam", 850.0, 1024.64, .47, .92, .8739),
          ("CGAC-900", "activated_biochar", "physical_steam", 900.0, 1241.00, .62, 1.00, .8092),
          ("CGAC-950", "activated_biochar", "physical_steam", 950.0, 1452.01, .75, 1.04, .8032)]
    ids = {}
    for n, (nm, cls, act, aT, ssa, vt, d, fmi) in enumerate(s3, start=1):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, feedstock="spent coffee grounds",
                        feedstock_class="food_waste", pyrolysis_temp_C=550.0, activation=act or "none",
                        activation_temp_C=aT, modification_class="none", bet_m2_g=ssa, v_total_cm3_g=vt,
                        v_micro_cm3_g=round(vt * fmi, 3), v_meso_cm3_g=round(vt * (1 - fmi), 3), frac_pores_lt_2nm=fmi,
                        pore_diam_avg_nm=d, pore_method="unknown", ph_pzc=3.26 if nm == "CGAC-900" else None,
                        notes="SI Table S3 (Rmicro % applied to total volume); carbonisation 450-650 C (550 = midpoint)"
                              + ("; pHpzc 3.26" if nm == "CGAC-900" else ""))
    a = ids["CGAC-900"]
    for p, qexp in (("PFOS", 7709.0), ("PFBS", 5923.56)):
        eid = b.exp(sid, a, p, f"{a}_kin", system="single_solute", matrix="deionized", ph=7.0, temp_C=25.0,
                    dose_g_L=0.025, contact_time_h=72.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=200.0,
                    c0_max=200.0, notes="2.5 mg in 100 mL")
        _pt_from_q(b, eid, 200.0, qexp / 1000.0, 0.025, 1000.0, "Table 3 (qe,exp)", qual="exact")
    for p, (qm, KL, r2L, KF, inv, r2F), (c0lo, c0hi) in (
            ("PFOS", (286139.0, .001, .983, 11251.0, .353, .971), (50.0, 15000.0)),
            ("PFBS", (32410.0, .003, .971, 1503.0, .407, .988), (50.0, 2000.0))):
        eid = b.exp(sid, a, p, f"{a}_iso", system="single_solute", matrix="deionized", ph=7.0, temp_C=25.0,
                    dose_g_L=0.025, contact_time_h=72.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=c0lo,
                    c0_max=c0hi, notes="2.5 mg in 100 mL; 298 K")
        _iso_pair(b, eid, [("langmuir", (qm, KL), r2L), ("freundlich", (KF, inv), r2F)], c0lo, c0hi, 0.025, "ug/g",
                  "ug/L", "Table 4 (298 K)")
    b.note(sid, "caution", "PFOS Langmuir qm 286 mg/g with KL 0.001 L/ug is poorly constrained (C0 max 15 mg/L). Text "
                           "abstract quotes Freundlich KF 11,172 vs 11,251 in Table 4.")
    b.note(sid, "to_digitise", "Fig. 2b: CGAC vs commercial coconut (CNAC) and bamboo (BBAC) AC at 200 ug/L; pH and "
                               "Ca/Mg/HA effects (Fig. 5).")
