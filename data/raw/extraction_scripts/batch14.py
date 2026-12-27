"""Batch 14: B0104, B0106-B0110, B0112, B0114, B0115, B0175, B0176 (received 25 Dec 2026)."""
from batch6 import _iso_pair
from data_b0104 import S14
from data_b0176 import VARIANTS, SCREEN, ISO

EX = "exclude"
MW = {"PFBA": 214.04, "PFPeA": 264.05, "PFHxA": 314.05, "PFHpA": 364.06, "PFOA": 414.07, "PFNA": 464.08,
      "PFDA": 514.08, "PFBS": 300.10, "PFPeS": 350.11, "PFHxS": 400.12, "PFHpS": 450.12, "PFOS": 500.13}


def _lb(r, hi=99.5):
    return (hi, "lower_bound") if r >= hi else (r, "exact")


def extract(b):
    # ======================================================== B0104 Roig-Paul 2026 (ACS ES&T Eng.) biochar, petcoke, GACs
    sid = b.study(study_id="B0104", scope="biochar", doi="10.1021/acsestengg.6c00557", first_author="Roig-Paul",
                  year=2026, journal="ACS ES&T Engineering",
                  title="A novel isotherm methodology for predicting PFAS mixture adsorption to alternative "
                        "carbonaceous materials using specific surface area",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=0, q_replication=1, data_availability="supplementary",
                  notes="19-PFAS equimolar mixture at 0.002-2 uM each in synthetic groundwater (pH 5.8; NaCl, NaBr, "
                        "NaNO3, Na2SO4, CaCl2 - SI Table S1), 30 d. Sorbent fixed at 2 g/L (biochar, petcoke) or 0.02 "
                        "g/L (HD4000, AquaCarb 1230C, F400). SI Table S14 % removal entered per dose (column order "
                        "checked on the rendered table); removals < 3 % or negative not entered; >=99.5 % as lower "
                        "bound. Biochar feedstock not stated ('organics', 51.9 m2/g). Petcoke not entered (not a "
                        "biochar). Only perfluoroalkyl acids entered (FTS/FTCA/FASA/PFPrS not in the PFAS table).")
    ads = {"Biochar": dict(adsorbent_class="pristine_biochar", feedstock="unknown (commercial 'organics' biochar)",
                           feedstock_class="unknown", activation="none", bet_m2_g=51.9, particle_size_um=140.0),
           "HD4000": dict(adsorbent_class="activated_carbon_ref", commercial=True, feedstock="lignite",
                          feedstock_class="other", activation="other", bet_m2_g=650.0, particle_size_um=200.0),
           "AquaCarb": dict(adsorbent_class="activated_carbon_ref", commercial=True, feedstock="coconut shell",
                            feedstock_class="nutshell_husk", activation="other", bet_m2_g=900.0,
                            particle_size_um=200.0),
           "F400": dict(adsorbent_class="activated_carbon_ref", commercial=True, feedstock="bituminous coal",
                        feedstock_class="other", activation="other", bet_m2_g=1050.0, particle_size_um=200.0)}
    chem = dict(matrix="synthetic_background", ph=5.8, temp_C=22.0, na_mM=2.02, ca_mM=.42, cl_mM=1.35, so4_mM=.74,
                no3_mM=.02, contact_time_h=720.0, equilibrium_reached=True, system="mixture", n_pfas_in_mixture=19)
    for n, (name, kw) in enumerate(ads.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, modification_class="none",
                    notes="SI Table S3 (commercial SSA from literature / assumed for AquaCarb)", **kw)
        dose = 2.0 if name == "Biochar" else .02
        for p in MW:
            k = 0
            eid = None
            for duM, vals in sorted(S14[name].items()):
                r = vals.get(p)
                if r is None or r < 3.0:
                    continue
                if eid is None:
                    eid = b.exp(sid, aid, p, f"{aid}_S14", dose_g_L=dose, conc_unit="ug/L",
                                c0_min=round(.002 * MW[p], 3), c0_max=round(2 * MW[p], 1), notes="19-PFAS mixture", **chem)
                k += 1
                v, q = _lb(r)
                b.pt(eid, k, c0=round(duM * MW[p], 3), removal_pct=v, dose_g_L=dose, value_qualifier=q,
                     source="supplementary", source_location=f"SI Table S14 (dose {duM} uM)")
    b.note(sid, "caution", "Removals at 2 g/L biochar are low and erratic (e.g. PFBA 23 % but PFHxA 4.5 % at 0.02 uM); "
                           "treat B0104 biochar Kd as noisy.")

    # ======================================================== B0106 Pavithra 2026 (ChemEngineering) bagasse biochar-chitosan
    sid = b.study(study_id="B0106", scope="biochar", doi="10.3390/chemengineering10020030", first_author="Pavithra",
                  year=2026, journal="ChemEngineering",
                  title="Adsorption of perfluorooctanoic acid from aqueous media using an engineered sugarcane bagasse "
                        "biochar-chitosan composite",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=0, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="PFOA only, GC-ECD after derivatisation. Bagasse 350 C 70 min + chitosan 2:1 crosslinked with "
                        "epichlorohydrin (SBCT). Isotherm 0.5-4 mg/L, 0.02 g in 30 mL (0.667 g/L), 25 C, 240 min; pH "
                        "not stated. Table 1 Freundlich 'n = 0.69' taken as the exponent (equation written C^(1/n)).")
    aid = b.ads(sid, 1, name_in_paper="SBCT", adsorbent_class="biochar_composite", feedstock="sugarcane bagasse",
                feedstock_class="crop_residue", pyrolysis_temp_C=350.0, residence_time_h=70 / 60, activation="none",
                modification_class="chitosan_or_biopolymer", modifier_agent="chitosan (2:1 biochar:chitosan), ECH",
                bet_m2_g=127.07, v_total_cm3_g=.072, ph_pzc=6.1, particle_size_um=150.0, notes="Section 3.1")
    eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=25.0,
                dose_g_L=.667, contact_time_h=4.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=.5, c0_max=4.0)
    _iso_pair(b, eid, [("langmuir", (9.01, 6.80), .95), ("freundlich", (7.28, .69), .92)], .5, 4.0, .667, "mg/g",
              "mg/L", "Table 1")

    # ======================================================== B0107 Hu 2025 (WECN) KHCO3-activated biochars
    sid = b.study(study_id="B0107", scope="biochar", doi="10.20517/wecn.2025.01", first_author="Hu", year=2025,
                  journal="Water Emerging Contaminants & Nanoplastics",
                  title="Efficient adsorptive removal of perfluorooctanoic acid by large surface area biochar modified "
                        "with KHCO3", screen_decision="include", extractor="CL", q_equilibrium_verified=2,
                  q_analytical=1, q_controls=1, q_characterisation=2, q_replication=1, data_availability="in_paper",
                  notes="PFOA only. Pine sawdust (PBC) and corn stalk (CBC) + KHCO3 (2:1), 600-800 C 2 h, HCl washed; "
                        "t-plot micropore volumes (Table 1). Isotherms 30-240 mg/L, 10 mg in 50 mL (0.2 g/L), pH 7, "
                        "1 d; Freundlich at 298 K only for PBC-800 and CBC-800 (Table 3; Langmuir/other chars in an SI "
                        "not provided). CBC-800 87.4 % at 10 ug/L (text).")
    t1 = {"PBC-600": ("pine sawdust", "wood", 600, 672.39, .32, .25, 1.92, 90.09, 1.65, .89, 6.61, .54),
          "PBC-700": ("pine sawdust", "wood", 700, 955.89, .51, .42, 2.15, 88.70, .89, .88, 8.92, .36),
          "PBC-800": ("pine sawdust", "wood", 800, 1253.46, .60, .49, 1.91, 89.35, .49, 1.08, 7.68, 1.16),
          "CBC-600": ("corn stalk", "crop_residue", 600, 765.48, .42, .28, 2.17, 84.18, .99, 1.03, 12.07, 1.58),
          "CBC-700": ("corn stalk", "crop_residue", 700, 1197.19, .81, .57, 2.71, 78.63, .91, 1.22, 16.20, 2.80),
          "CBC-800": ("corn stalk", "crop_residue", 800, 1471.64, .81, .62, 2.20, 86.17, .35, 1.42, 6.69, 5.10)}
    fr = {"PBC-800": (71.89, .35, .975), "CBC-800": (141.67, .28, .991)}
    for n, (name, (fs, fc, T, s, vt, vmi, d, C, H, N, O, ash)) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_biochar", feedstock=fs, feedstock_class=fc,
                    pyrolysis_temp_C=float(T), residence_time_h=2.0, activation="other", activation_temp_C=float(T),
                    modification_class="none", modifier_agent="KHCO3 (biomass:KHCO3 2:1) one-step activation",
                    bet_m2_g=s, v_total_cm3_g=vt, v_micro_cm3_g=vmi, pore_diam_avg_nm=d,
                    frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="t-plot", C_wt_pct=C, H_wt_pct=H, N_wt_pct=N,
                    O_wt_pct=O, ash_wt_pct=ash, elemental_basis="unknown", notes="Tables 1-2")
        if name in fr:
            KF, nF, r2 = fr[name]
            eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=7.0,
                        temp_C=25.0, dose_g_L=.2, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L",
                        c0_min=30.0, c0_max=240.0)
            _iso_pair(b, eid, [("freundlich", (KF, nF), r2)], 30.0, 240.0, .2, "mg/g", "mg/L", "Table 3 (298 K)")
        if name == "CBC-800":
            eid = b.exp(sid, aid, "PFOA", f"{aid}_10ug", system="single_solute", matrix="deionized", ph=7.0,
                        temp_C=25.0, dose_g_L=.2, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L",
                        c0_min=10.0, c0_max=10.0)
            b.pt(eid, 1, c0=10.0, removal_pct=87.4, dose_g_L=.2, value_qualifier="exact", source="text",
                 source_location="Section 3.5 (87.4 % at 10 ug/L)")

    # ======================================================== B0108 Wu 2025 (JWPE) - F-53B only
    b.study(study_id="B0108", scope="biochar", doi="10.1016/j.jwpe.2024.106794", first_author="Wu", year=2025,
            journal="Journal of Water Process Engineering", title="Rapid removal of 6:2 chlorinated polyfluorinated "
            "ether sulfonate from water by sludge-based biochar: Performance and mechanism", screen_decision=EX,
            exclusion_reason="other", extractor="CL",
            notes="Only 6:2 Cl-PFESA (F-53B) tested - not in the target PFAS set; no PFAA data.")

    # ======================================================== B0109 Saawarn 2025 (Environ. Pollut.) chitosan magnetic biochar
    sid = b.study(study_id="B0109", scope="biochar", doi="10.1016/j.envpol.2025.125734", first_author="Saawarn",
                  year=2025, journal="Environmental Pollution",
                  title="Adsorption of perfluorooctanoic acid from aqueous matrices onto chitosan-modified magnetic "
                        "biochar: Response surface methodology-based modeling, performance, and mechanism",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=1, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="supplementary",
                  notes="PFOA only. Peanut husk + 1 M FeCl3, 600 C 2 h (MBC); chitosan-coated (CS1_MBC). Isotherms "
                        "20-120 mg/L at 298 K (SI Table S7) under the RSM optimum (pH 4, 0.12 g/L, 60 min - "
                        "assumed for the isotherms). RSM runs (SI Table S4) not entered.")
    a0 = b.ads(sid, 1, name_in_paper="MBC", adsorbent_class="biochar_composite", feedstock="peanut husk",
               feedstock_class="nutshell_husk", pyrolysis_temp_C=600.0, residence_time_h=2.0, activation="none",
               modification_class="metal_oxide_fe", modifier_agent="FeCl3 (1 M) before pyrolysis", bet_m2_g=647.55,
               v_total_cm3_g=.361, pore_diam_avg_nm=1.18, C_wt_pct=66.36, H_wt_pct=2.53, O_wt_pct=21.51,
               N_wt_pct=.96, ash_wt_pct=8.3, elemental_basis="unknown", particle_size_um=75.0, notes="SI Table S3")
    a1 = b.ads(sid, 2, name_in_paper="CS1_MBC", adsorbent_class="biochar_composite", feedstock="peanut husk",
               feedstock_class="nutshell_husk", pyrolysis_temp_C=600.0, residence_time_h=2.0, activation="none",
               modification_class="chitosan_or_biopolymer", modifier_agent="chitosan coating of Fe-magnetic biochar",
               bet_m2_g=132.13, v_total_cm3_g=.088, pore_diam_avg_nm=1.18, ph_pzc=7.09, C_wt_pct=49.17,
               H_wt_pct=6.76, O_wt_pct=28.72, N_wt_pct=5.70, ash_wt_pct=9.5, elemental_basis="unknown",
               particle_size_um=75.0, notes="SI Table S3")
    eid = b.exp(sid, a1, "PFOA", f"{a1}_iso", system="single_solute", matrix="deionized", ph=4.0, temp_C=25.0,
                dose_g_L=.12, contact_time_h=1.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=20.0,
                c0_max=120.0, notes="dose and pH assumed from the RSM optimum")
    _iso_pair(b, eid, [("freundlich", (118.63, .33), .9954), ("langmuir", (482.49, .169), .9869)], 20.0, 120.0, .12,
              "mg/g", "mg/L", "SI Table S7 (298 K)", assumed="; dose 0.12 g/L assumed")

    # ======================================================== B0110 Liu 2025 (JWPE) bamboo biochar, PFOS
    sid = b.study(study_id="B0110", scope="biochar", doi="10.1016/j.jwpe.2025.107102", first_author="Liu", year=2025,
                  journal="Journal of Water Process Engineering",
                  title="Behavior and mechanism of perfluorooctane sulfonate (PFOS) removal from wastewater samples "
                        "using bamboo powder biochar", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=1, q_analytical=2, q_controls=1, q_characterisation=0, q_replication=1,
                  data_availability="in_paper",
                  notes="PFOS only. Bamboo 300/500/700 C 2 h. Table 2 isotherm parameters have swapped/garbled units "
                        "and the Langmuir fit is inconsistent with the kinetic uptake (~5x) - isotherms not entered. "
                        "BP500 kinetic end point (PSO qe 1090.75 ug/g at 1 mg/L, 0.5 g/L, 48 h) entered as approximate. "
                        "Table 1 total pore volume for BP700 (4.31) is implausible - not entered.")
    for n, (name, T, s, ph) in enumerate((("BP300", 300, 76.18, 6.90), ("BP500", 500, 184.25, 9.01),
                                          ("BP700", 700, 155.81, 9.43)), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar", feedstock="bamboo powder",
                    feedstock_class="grass", pyrolysis_temp_C=float(T), residence_time_h=2.0, activation="none",
                    modification_class="none", bet_m2_g=s, notes=f"Table 1; biochar pH {ph}")
        if name == "BP500":
            eid = b.exp(sid, aid, "PFOS", f"{aid}_kin", system="single_solute", matrix="deionized", temp_C=25.0,
                        dose_g_L=.5, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=1000.0,
                        c0_max=1000.0)
            b.pt(eid, 1, c0=1000.0, ce=round(1000 - 1090.75 * .5, 2), qe=1090.75, qe_unit="ug/g", dose_g_L=.5,
                 value_qualifier="approximate", source="table", source_location="Table 2 (PSO qe)")

    # ======================================================== B0112 Saawarn 2024 (Chemosphere) peanut-husk magnetic biochar
    sid = b.study(study_id="B0112", scope="biochar", doi="10.1016/j.chemosphere.2024.142397", first_author="Saawarn",
                  year=2024, journal="Chemosphere",
                  title="Adsorptive removal of perfluorooctanoic acid from aqueous matrices using peanut husk-derived "
                        "magnetic biochar: Statistical and artificial intelligence approaches, kinetics, isotherm, and "
                        "thermodynamics", screen_decision="include", extractor="CL", q_equilibrium_verified=1,
                  q_analytical=1, q_controls=1, q_characterisation=1, q_replication=1,
                  data_availability="supplementary",
                  notes="PFOA only. Peanut husk biochar 600 C (BC600) and Fe-magnetic MBC600. Isotherms 25-200 mg/L at "
                        "298 K (SI Table S7) under the optimum (0.4 g/L, pH 3.4, 60 min - assumed for the isotherms).")
    b.ads(sid, 1, name_in_paper="BC600", adsorbent_class="pristine_biochar", feedstock="peanut husk",
          feedstock_class="nutshell_husk", pyrolysis_temp_C=600.0, activation="none", modification_class="none",
          bet_m2_g=64.47, v_total_cm3_g=.055, pore_diam_avg_nm=2.76, C_wt_pct=76.25, H_wt_pct=3.66, O_wt_pct=11.35,
          N_wt_pct=1.24, ash_wt_pct=7.37, elemental_basis="unknown", notes="SI Table S3")
    a2 = b.ads(sid, 2, name_in_paper="MBC600", adsorbent_class="biochar_composite", feedstock="peanut husk",
               feedstock_class="nutshell_husk", pyrolysis_temp_C=600.0, activation="none",
               modification_class="metal_oxide_fe", modifier_agent="FeCl3 impregnation before pyrolysis",
               bet_m2_g=687.63, v_total_cm3_g=.319, pore_diam_avg_nm=1.18, C_wt_pct=65.87, H_wt_pct=2.86,
               O_wt_pct=19.94, N_wt_pct=.18, ash_wt_pct=11.08, elemental_basis="unknown", notes="SI Table S3")
    eid = b.exp(sid, a2, "PFOA", f"{a2}_iso", system="single_solute", matrix="deionized", ph=3.4, temp_C=25.0,
                dose_g_L=.4, contact_time_h=1.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=25.0, c0_max=200.0,
                notes="dose and pH assumed from the optimum")
    _iso_pair(b, eid, [("freundlich", (153.36, .15), .9951), ("langmuir", (257.43, 3.65), .9657)], 25.0, 200.0, .4,
              "mg/g", "mg/L", "SI Table S7 (298 K)", assumed="; dose 0.4 g/L assumed")

    # ======================================================== B0114 Niu 2020 (Cellulose) magnetic carbonised fibre
    sid = b.study(study_id="B0114", scope="biochar", doi="10.1007/s10570-020-03192-9", first_author="Niu", year=2020,
                  journal="Cellulose", title="Regenerable magnetic carbonized Calotropis gigantea fiber for "
                  "hydrophobic-driven fast removal of perfluoroalkyl pollutants", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=1, q_analytical=1, q_controls=1, q_characterisation=0,
                  q_replication=1, data_availability="in_paper",
                  notes="C. gigantea seed fibre carbonised 600 C 4 h (Ar), then Fe3O4 composite 400 C (MC-CGF). 10 mg "
                        "in 20 mL (0.5 g/L), pH 3, 30 C, CE-C4D detection. PFOA/PFOS isotherms 25-250 mg/L (Table 2). "
                        "Six PFAS at 50 mg/L (Fig. 5, digitised): PFBA 24.8, PFBS 27.3, PFHxS 38.5, PFOA 42.0, PFOS "
                        "50.0, PFDA 51.0 mg/g. No BET reported.")
    aid = b.ads(sid, 1, name_in_paper="MC-CGF", adsorbent_class="biochar_composite",
                feedstock="Calotropis gigantea seed fibre", feedstock_class="other", pyrolysis_temp_C=600.0,
                residence_time_h=4.0, activation="none", modification_class="metal_oxide_fe",
                modifier_agent="Fe3O4 nanoparticles (3:1), 400 C 4 h", notes="Section 2")
    for p, L, F in (("PFOA", (204.7, .0118, .9266), (8.499, .5453, .8517)),
                    ("PFOS", (195.5, .0155, .9504), (11.64, .4925, .8691))):
        eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", ph=3.0, temp_C=30.0,
                    dose_g_L=.5, equilibrium_reached=True, conc_unit="mg/L", c0_min=25.0, c0_max=250.0)
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 25.0, 250.0, .5, "mg/g", "mg/L",
                  "Table 2")
    for p, q in (("PFBA", 24.8), ("PFBS", 27.3), ("PFHxS", 38.5), ("PFOA", 42.0), ("PFOS", 50.0), ("PFDA", 51.0)):
        eid = b.exp(sid, aid, p, f"{aid}_50", system="single_solute", matrix="deionized", ph=3.0, temp_C=30.0,
                    dose_g_L=.5, equilibrium_reached=True, conc_unit="mg/L", c0_min=50.0, c0_max=50.0)
        b.pt(eid, 1, c0=50.0, ce=round(50 - q * .5, 2), qe=q, qe_unit="mg/g", dose_g_L=.5,
             value_qualifier="approximate", source="figure_digitized", source_location="Fig. 5 (digitised)")

    # ======================================================== B0115 Mer 2024 (Chemosphere) sludge-activated sawdust biochar
    sid = b.study(study_id="B0115", scope="biochar", doi="10.1016/j.chemosphere.2024.142160", first_author="Mer",
                  year=2024, journal="Chemosphere",
                  title="Activation of sawdust biochar with water and wastewater treatment residuals for PFOS removal",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="in_paper",
                  notes="PFOS only. Wood-pellet sawdust alone or mixed 1:1 with biosolids or Al sludge, 700 C 90 min. "
                        "Isotherms 0.25 g/L, C0 50-10000 ug/L, pH 5.5, 21 C (Table 2).")
    t1 = {"Sawdust biochar": (None, 322.38, .167, .146, 3.19, 2.07, 6.9, (6.22, .168, .971), (1.062, .577, .975)),
          "Biosolids-sawdust biochar": ("biosolids (1:1)", 170.19, .115, .064, 5.22, 61.64, 8.1,
                                        (27.23, .636, .986), (10.15, .467, .997)),
          "Al sludge-sawdust biochar": ("alum sludge (1:1)", 134.17, .132, .041, 5.76, 55.71, 7.2,
                                        (19.22, .332, .994), (4.753, .558, .991))}
    for n, (name, (mix, s, vt, vmi, d, ash, pzc, L, F)) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="biochar_composite" if mix else "pristine_biochar",
                    feedstock="sawdust" + (f" + {mix}" if mix else ""), feedstock_class="mixed" if mix else "wood",
                    pyrolysis_temp_C=700.0, residence_time_h=1.5, activation="none",
                    modification_class="clay_or_mineral_composite" if mix else "none",
                    modifier_agent=f"co-pyrolysis with {mix}" if mix else None, bet_m2_g=s, v_total_cm3_g=vt,
                    v_micro_cm3_g=vmi, pore_diam_avg_nm=d, frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="unknown",
                    ash_wt_pct=ash, ph_pzc=pzc, particle_size_um=125.0, notes="Table 1; pHpzc Section 3.4")
        eid = b.exp(sid, aid, "PFOS", f"{aid}_iso", system="single_solute", matrix="deionized", ph=5.5, temp_C=21.0,
                    dose_g_L=.25, equilibrium_reached=True, conc_unit="mg/L", c0_min=.05, c0_max=10.0)
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], .05, 10.0, .25, "mg/g", "mg/L",
                  "Table 2")

    # ======================================================== B0175 Nie 2026 (CEJ) - MOF-derived Fe-N-C
    b.study(study_id="B0175", scope="biochar", doi="10.1016/j.cej.2026.181817", first_author="Nie", year=2026,
            journal="Chemical Engineering Journal", title="Performance and mechanism of iron-driven and electron "
            "transfer-mediated adsorption of PFOA and PFOS by an iron-carbon composite", screen_decision=EX,
            exclusion_reason="not_biochar", extractor="CL",
            notes="Fe-N-C from ZIF-8 + iron phthalocyanine pyrolysed at 900 C (MOF-derived, not biomass); PFOA/PFOS "
                  "only.")

    # ======================================================== B0176 Sirisha 2027 (JWPE) 81-variant KOH coconut-shell carbons
    sid = b.study(study_id="B0176", scope="biochar", doi="10.1016/j.jwpe.2026.111368", first_author="Sirisha",
                  year=2027, journal="Journal of Water Process Engineering",
                  title="Explainable machine learning-guided design of coconut-shell activated carbon for emerging "
                        "contaminant adsorption: A laboratory proof of concept",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=2, q_replication=2, data_availability="supplementary",
                  notes="81 KOH-activated coconut-shell carbons (3^4 factorial: 600/750/900 C, KOH 1-4, 30-120 min, N2 "
                        "50-200 mL/min) with BET, Vmicro, Vmeso, pHpzc, surface O. Screening: PFOA, PFOS, GenX single "
                        "solute at 5 mg/L, 0.5 g/L, pH 6.5, 25 C, 24 h, duplicate means (SI Table S1). Isotherms on "
                        "three separate validation carbons (CSAC-I1-I3; 750/800/850 C; BET 959/1198/1486), C0 5-400 "
                        "mg/L, 0.25 g/L, raw duplicate points (SI Table S2). LC-MS/MS. One study contributes 81 "
                        "short-chain (GenX) rows with micropore volumes - check H1 sensitivity.")
    aids = {}
    for n, (vid, (T, rk, tdw, qn2, s, vmi, vme, d, pzc, xo)) in enumerate(sorted(VARIANTS.items()), start=1):
        aids[vid] = b.ads(sid, n, name_in_paper=vid, adsorbent_class="activated_biochar", feedstock="coconut shell",
                          feedstock_class="nutshell_husk", pyrolysis_temp_C=T, residence_time_h=tdw / 60.0,
                          activation="chemical_koh", activation_temp_C=T, modification_class="none",
                          modifier_agent=f"KOH ratio {rk} g/g; N2 {qn2:g} mL/min", bet_m2_g=s, v_micro_cm3_g=vmi,
                          v_meso_cm3_g=vme, v_total_cm3_g=round(vmi + vme, 3), frac_pores_lt_2nm=round(vmi / (vmi + vme), 3),
                          pore_diam_avg_nm=d, pore_method="unknown", ph_pzc=pzc, notes=f"SI Table S1; surface O {xo} at%")
    for vid, p, c0, q, ce in SCREEN:
        eid = b.exp(sid, aids[vid], p, f"{aids[vid]}_scr", system="single_solute", matrix="deionized", ph=6.5,
                    temp_C=25.0, dose_g_L=.5, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L",
                    c0_min=c0, c0_max=c0)
        b.pt(eid, 1, c0=c0, ce=ce, qe=q, qe_unit="mg/g", dose_g_L=.5, value_qualifier="exact", source="supplementary",
             source_location="SI Table S1 (duplicate mean)")
    iso_ads = {"CSAC-I1": (750, 1.5, 959, .445), "CSAC-I2": (800, 2.5, 1198, .556), "CSAC-I3": (850, 3.5, 1486, .689)}
    n0 = len(VARIANTS)
    for k, (name, (T, rk, s, vt)) in enumerate(iso_ads.items(), start=1):
        aids[name] = b.ads(sid, n0 + k, name_in_paper=name, adsorbent_class="activated_biochar",
                           feedstock="coconut shell", feedstock_class="nutshell_husk", pyrolysis_temp_C=float(T),
                           residence_time_h=2.0, activation="chemical_koh", activation_temp_C=float(T),
                           modification_class="none", modifier_agent=f"KOH ratio {rk}:1; N2 200 mL/min", bet_m2_g=float(s),
                           v_total_cm3_g=vt, notes="validation batch (labelled CSAC-10/11/12 in raw files; not the "
                           "library variants)")
    exps = {}
    for name, src, p, c0, rep, m, v, ce, phf, q in ISO:
        key = (name, p)
        if key not in exps:
            exps[key] = [b.exp(sid, aids[name], p, f"{aids[name]}_iso", system="single_solute", matrix="deionized",
                               ph=6.5, temp_C=25.0, dose_g_L=.25, contact_time_h=24.0, equilibrium_reached=True,
                               conc_unit="mg/L", c0_min=5.0, c0_max=400.0, notes="final pH 6.2-6.9"), 0]
        exps[key][1] += 1
        b.pt(exps[key][0], exps[key][1], c0=c0, ce=ce, qe=q, qe_unit="mg/g", dose_g_L=m / v,
             value_qualifier="exact", source="supplementary", source_location=f"SI Table S2 (rep {rep})")
