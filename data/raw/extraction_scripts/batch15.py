"""Batch 15: B0116, B0117, B0119-B0127 (received 25 Dec 2026)."""
from batch6 import _iso_pair

EX = "exclude"


def _lb(r, hi=99.5):
    return (hi, "lower_bound") if r >= hi else (r, "exact")


def extract(b):
    # ======================================================== B0116 Niinipuu 2020 (ESPR) - raw hydrochars
    b.study(study_id="B0116", scope="biochar", doi="10.1007/s11356-020-09164-7", first_author="Niinipuu", year=2020,
            journal="Environmental Science and Pollution Research", title="Influence of water matrix and hydrochar "
            "properties on removal of organic and inorganic contaminants", screen_decision=EX,
            exclusion_reason="not_biochar", extractor="CL",
            notes="Hydrothermal chars only (HTC 180-260 C, not pyrolysed). PFOA (800 ng/L in landfill leachate) "
                  "removal only in figures (0-20 %); Table 2 averages span all contaminants.")

    # ======================================================== B0117 Liu 2026 (PSEP) 1T-MoS2 / Fe pinecone biochar
    sid = b.study(study_id="B0117", scope="biochar", doi="10.1016/j.psep.2026.109433", first_author="Liu", year=2026,
                  journal="Process Safety and Environmental Protection",
                  title="Constructing network magnetic biochar confined 1T-MoS2 nanosheets with enhanced adsorption "
                        "of Hg2+ and PFOA", screen_decision="include", extractor="CL", q_equilibrium_verified=1,
                  q_analytical=1, q_controls=1, q_characterisation=1, q_replication=1,
                  data_availability="in_paper",
                  notes="Pinecone + K2FeO4, 700 C 2 h (Fe-BC); hydrothermal MoS2 (M-MoS2/Fe-BC) and DMF-converted "
                        "1T-MoS2/Fe-BC. PFOA single-solute isotherms 100-800 mg/L, 1 g/L, pH 4 (Table 2, Hg = 0 rows). "
                        "Binary Hg/PFOA isotherms not entered.")
    t4 = {"BC": (12.378, .048, 3.827, None, "none", None),
          "Fe-BC": (57.830, .074, 3.990, None, "metal_oxide_fe", "K2FeO4 (2.5 g pinecone : 0.8 g) one-step"),
          "M-MoS2/Fe-BC": (368.395, .142, 4.933, ((294.12, .022, .9367), (35.14, .344, .9930)), "other",
                           "K2FeO4 + hydrothermal 2H/1T-MoS2"),
          "1T-MoS2/Fe-BC": (517.996, .338, 7.877, ((312.50, .043, .9665), (81.17, .226, .9940)), "other",
                            "K2FeO4 + 1T-MoS2 (DMF solvothermal)")}
    for n, (name, (s, pv, d, fits, mod, agent)) in enumerate(t4.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar" if name == "BC" else "biochar_composite",
                    feedstock="pinecone", feedstock_class="wood", pyrolysis_temp_C=700.0, residence_time_h=2.0,
                    activation="none", modification_class=mod, modifier_agent=agent, bet_m2_g=s, v_total_cm3_g=pv,
                    pore_diam_avg_nm=d, notes="SI Table S4")
        if fits:
            L, F = fits
            eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=4.0,
                        temp_C=25.0, dose_g_L=1.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=100.0,
                        c0_max=800.0)
            _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 100.0, 800.0, 1.0, "mg/g",
                      "mg/L", "Table 2 (Hg2+ = 0)")
    b.note(sid, "caution", "Table 2 Langmuir KL labelled 'min-1' (interpreted as L/mg).")

    # ======================================================== B0119 Tan 2025 (Green Chem.) furfural-residue biochars
    sid = b.study(study_id="B0119", scope="biochar", doi="10.1039/d5gc00199d", first_author="Tan", year=2025,
                  journal="Green Chemistry",
                  title="Integrated biorefinery routes to transform furfural waste into 2G biofuels and PFOA-adsorbing "
                        "biochar", screen_decision="include", extractor="CL", q_equilibrium_verified=1,
                  q_analytical=1, q_controls=1, q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="PFOA only. Biochars from pyrolysis (550 C) of raw furfural residues and of the lignin residue "
                        "after acid/glycerol + AEO pretreatment and hydrolysis. Isotherms 5-300 mg/L, 1 g/L, pH 7, 48 h "
                        "(Table 2, labelled 'kinetic factors'; Sips best but Langmuir/Freundlich entered). Total pore "
                        "volume (11.4 cm3/g) implausible - not entered.")
    for n, (name, fs, s, d, ph, el, L, F) in enumerate((
            ("Raw FRs biochar", "furfural residue", 98.3, 3.7, 7.2, (81.0, 3.4, 1.7, 13.8),
             (31743.92, 5.90e-4, .95), (3930.63, .176, .79)),
            ("Acid/glycerol + AEO biochar", "lignin residue of pretreated furfural residue", None, None, 8.0,
             (52.2, 2.2, 1.0, 43.4), (26229.45, 3.89e-4, .93), (2981.61, .182, .77))), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar", feedstock=fs,
                    feedstock_class="crop_residue", pyrolysis_temp_C=550.0, activation="none",
                    modification_class="none", bet_m2_g=s, pore_diam_avg_nm=d, C_wt_pct=el[0], H_wt_pct=el[1],
                    N_wt_pct=el[2], O_wt_pct=el[3], elemental_basis="unknown", notes=f"Table 3 (biochar pH {ph})")
        eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=7.0, temp_C=25.0,
                    dose_g_L=1.0, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=5000.0,
                    c0_max=300000.0)
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 5000.0, 300000.0, 1.0, "ug/g",
                  "ug/L", "Table 2")

    # ======================================================== B0120 Jha 2025 (Sustainability) KOH camelina meal
    sid = b.study(study_id="B0120", scope="biochar", doi="10.3390/su17052170", first_author="Jha", year=2025,
                  journal="Sustainability",
                  title="KOH-assisted chemical activation of camelina meal (wild flax) to treat PFOA-contaminated "
                        "wastewater", screen_decision="include", extractor="CL", q_equilibrium_verified=0,
                  q_analytical=0, q_controls=0, q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="PFOA only, HPLC-ELSD. 20 CCD KOH activations of camelina-meal biochar (600-800 C, 60-120 min, "
                        "KOH 0.5-1.5). Table 5 screening: 5 mg/L, 150 mg in 100 mL (1.5 g/L), ambient, 8 h - entered. "
                        "Table 6 dose series (50-150 mg/L, 64-96 % removal) contradicts Table 5 by >10x in Kd and is "
                        "not entered. Pore volumes are total only.")
    runs = [(600, 60, .5, 601, .3, 2.1, 62.2), (600, 60, 1.5, 839, .5, 2.5, 63.3), (600, 90, 1, 829, .5, 2.6, 65.8),
            (600, 120, .5, 694, .4, 2.2, 61.0), (600, 120, 1.5, 847, .6, 2.8, 68.7), (700, 60, 1, 981, .7, 2.7, 65.8),
            (700, 90, .5, 983, .7, 2.8, 69.7), (700, 90, 1, 1106, .9, 3.3, 79.7), (700, 90, 1, 1100, .8, 3.0, 72.7),
            (700, 90, 1, 1080, .8, 3.1, 75.7), (700, 90, 1, 1081, .8, 3.1, 74.1), (700, 90, 1, 1109, .7, 2.7, 65.1),
            (700, 90, 1.5, 1107, .8, 2.9, 70.8), (700, 90, 1.5, 1116, .9, 3.2, 77.8), (700, 120, 1, 1111, .9, 3.2, 78.6),
            (800, 60, .5, 1435, 1.2, 3.4, 84.3), (800, 60, 1.5, 1558, 1.4, 3.6, 92.3), (800, 90, 1, 1598, 1.3, 3.4, 85.3),
            (800, 120, .5, 1563, 1.3, 3.3, 82.7), (800, 120, 1.5, 1680, 1.4, 3.4, 86.1)]
    for n, (T, t, r, s, pv, d, rem) in enumerate(runs, start=1):
        aid = b.ads(sid, n, name_in_paper=f"CM-KOH-{T}-{t}-{r:g} (row {n})", adsorbent_class="activated_biochar",
                    feedstock="camelina meal", feedstock_class="crop_residue", pyrolysis_temp_C=float(T),
                    residence_time_h=t / 60.0, activation="chemical_koh", activation_temp_C=float(T),
                    modification_class="none", modifier_agent=f"KOH:feed {r:g}", bet_m2_g=float(s), v_total_cm3_g=pv,
                    pore_diam_avg_nm=d, notes="Tables 2 and 5 (rows matched in order)")
        eid = b.exp(sid, aid, "PFOA", f"{aid}_scr", system="single_solute", matrix="deionized", temp_C=22.0,
                    dose_g_L=1.5, contact_time_h=8.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=5.0,
                    c0_max=5.0, notes="ambient temperature")
        b.pt(eid, 1, c0=5.0, removal_pct=rem, dose_g_L=1.5, value_qualifier="exact", source="table",
             source_location="Table 5")

    # ======================================================== B0121 Papes 2025 (Environ. Eng. Sci.) halophyte biochar
    sid = b.study(study_id="B0121", scope="biochar", doi="10.1089/ees.2025.0028", first_author="Papes", year=2025,
                  journal="Environmental Engineering Science",
                  title="Per- and polyfluoroalkyl substances removal using carbonaceous adsorbents in a brackish "
                        "water circular economy", screen_decision="include", extractor="CL", q_equilibrium_verified=0,
                  q_analytical=2, q_controls=1, q_characterisation=0, q_replication=1, data_availability="in_paper",
                  notes="Brackish groundwater (USBR BGNDRF; Ca ~13 mM, Mg ~12 mM, SO4 ~26 mM, DOC 1.5 mg/L) with native "
                        "PFHxS 14, PFOA 290, PFOS 24 ng/L; 2 h contact (non-equilibrium). Powdered halophyte biochar "
                        "(Atriplex lentiformis, 700 C 1 h; 73 m2/g), powdered bone char, PAC. Only the PFOA removals "
                        "stated in the text at 1000 mg/L are entered (PHB 88 %, PBC 25 %); dose-response curves (Fig. 3) "
                        "not digitised.")
    wq = dict(matrix="groundwater", temp_C=22.0, contact_time_h=2.0, equilibrium_reached=False, ca_mM=12.7,
              mg_mM=12.3, na_mM=27.0, cl_mM=16.4, so4_mM=26.0, hco3_mM=4.3, doc_mg_L=1.5, conc_unit="ug/L",
              c0_min=.29, c0_max=.29, system="mixture", n_pfas_in_mixture=3)
    for n, (name, cls, fs, fc, s, r) in enumerate((("PHB", "pristine_biochar", "Atriplex lentiformis (halophyte) stems",
                                                     "grass", 73.0, 88.0),
                                                    ("PBC", "other_ref", "cattle bone", "other", 90.0, 25.0)), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, feedstock=fs, feedstock_class=fc,
                    pyrolysis_temp_C=700.0 if name == "PHB" else None, residence_time_h=1.0 if name == "PHB" else None,
                    activation="none", modification_class="none", bet_m2_g=s, particle_size_um=75.0,
                    notes="Section 2 (BET); ground to <75 um")
        eid = b.exp(sid, aid, "PFOA", f"{aid}_1000", dose_g_L=1.0, notes="native PFAS in brackish groundwater", **wq)
        b.pt(eid, 1, c0=.29, removal_pct=r, dose_g_L=1.0, value_qualifier="approximate", source="text",
             source_location="Discussion (removal at 1,000 mg/L)")

    # ======================================================== B0122 Cerlanek 2024 (Waste Manag.) - no partitioning data
    b.study(study_id="B0122", scope="biochar", doi="10.1016/j.wasman.2023.12.017", first_author="Cerlanek", year=2024,
            journal="Waste Management", title="Assessing construction and demolition wood-derived biochar for in-situ "
            "per- and polyfluoroalkyl substance (PFAS) removal from landfill leachate", screen_decision=EX,
            exclusion_reason="other", extractor="CL",
            notes="Landfill leachate batch and column tests showed no significant PFAS removal (short-chain PFCAs "
                  "increased, attributed to 5:3 FTCA transformation and leaching from the biochar); no Kd derivable.")

    # ======================================================== B0123 Niaz 2024 (JECE) Mg / MgFe2O4 sawdust biochar
    sid = b.study(study_id="B0123", scope="biochar", doi="10.1016/j.jece.2024.114894", first_author="Niaz", year=2024,
                  journal="Journal of Environmental Chemical Engineering",
                  title="Efficient removal of perfluorooctanoic acid (PFOA) and perfluorooctane sulfonic acid (PFOS) "
                        "from aqueous solution using modified biochar: Preparation, performance, and mechanistic "
                        "insights", screen_decision="include", extractor="CL", q_equilibrium_verified=2,
                  q_analytical=2, q_controls=2, q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="Sawdust 600 C 2 h (P-BC), MgCl2-impregnated (Mg-BC) and MgFe2O4-impregnated (MgFe2O4-BC). "
                        "PFOA/PFOS isotherms C0 40-400 ug/L, 0.1 g/L (Fig. 9 caption dose), pH 6, 25 C, 48 h, LC-MS "
                        "(Table 3; KF units printed (ug/g)(L/mg)^1/n but consistent with Ce in ug/L).")
    t1 = {"P-BC": ("pristine_biochar", "none", None, 85.56, 9.86, 4.53, 310.92, .1662, 2.01, None,
                   {"PFOA": ((1817.11, .0038, .9795), (26.71, .6352, .9815)),
                    "PFOS": ((3301.03, .002, .9843), (24.74, .71942, .9996))}),
          "Mg-BC": ("biochar_composite", "metal_oxide_other", "MgCl2 (0.01 M) impregnation", 77.47, 16.84, 3.18,
                    179.32, .1003, 2.13, 7.98, {"PFOA": ((2615.25, .0099, .9857), (104.86, .5344, .9969)),
                                                "PFOS": ((5529.07, .007, .9857), (115.99, .71798, .995))}),
          "MgFe2O4-BC": ("biochar_composite", "metal_oxide_fe", "MgFe2O4 nanoparticles + MgCl2", 70.35, 20.13, 2.13,
                         173.61, .0890, 2.23, 8.42, {"PFOA": ((2890.17, .068, .9746), (483.88, .3649, .9813)),
                                                     "PFOS": ((7290.52, .046, .9825), (470.89, 1 / 1.7767, .9959))})}
    for n, (name, (cls, mod, agent, C, O, N, s, pv, d, pzc, iso)) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, feedstock="sawdust", feedstock_class="wood",
                    pyrolysis_temp_C=600.0, residence_time_h=2.0, activation="none", modification_class=mod,
                    modifier_agent=agent, C_wt_pct=C, O_wt_pct=O, N_wt_pct=N, elemental_basis="unknown", bet_m2_g=s,
                    v_total_cm3_g=pv, pore_diam_avg_nm=d, ph_pzc=pzc, notes="Table 1 (BJH pore volume)")
        for p, (L, F) in iso.items():
            eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", ph=6.0, temp_C=25.0,
                        dose_g_L=.1, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=40.0,
                        c0_max=400.0)
            _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 40.0, 400.0, .1, "ug/g",
                      "ug/L", "Table 3", ce_floor=.05)

    # ======================================================== B0124 Ao 2024 (ACS ES&T Water) vacuum/steam bamboo biochar
    sid = b.study(study_id="B0124", scope="biochar", doi="10.1021/acsestwater.4c00211", first_author="Ao", year=2024,
                  journal="ACS ES&T Water",
                  title="Bamboo-derived low-cost mesoporous biochar for efficient removal of per- and polyfluoroalkyl "
                        "substances from contaminated water", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=2, q_replication=1,
                  data_availability="in_paper",
                  notes="Bamboo 500 C 1 h under vacuum (V500) or N2 (C500), steam-activated 800 C 30 min (V500A, C500A); "
                        "micropore volume = Vtotal - Vmeso(BJH). PFOS and 6:2 FTS isotherms 50-250 mg/L, 0.25 g/L, pH "
                        "unadjusted, 48 h (Table 3; Freundlich 'n' is the 1/n denominator); PFOS on commercial ACs (SI "
                        "Table S3). Real waters (Fig. 5, digitised): drinking water with PFOA 98, PFOS 137, PFBS 94 ng/L "
                        "at 0.1 g/L; electroplating wastewater PFOS 16, 6:2 FTS 72.3 ug/L at 0.25 g/L.")
    t2 = {"C500": (2.8, .005, .004, 6.4, 56.55, 2.63, 40.45, .37, False, "pristine_biochar"),
          "V500": (62.9, .046, .008, 2.9, 61.49, 2.85, 35.46, .20, False, "pristine_biochar"),
          "V500A": (1085.2, .670, .214, 2.5, 89.50, 1.98, 8.32, .20, True, "activated_biochar"),
          "C500A": (990.7, .505, .111, 2.0, 90.91, 1.86, 6.97, .27, True, "activated_biochar")}
    aids = {}
    for n, (name, (s, vt, vme, d, C, H, O, N, act, cls)) in enumerate(t2.items(), start=1):
        vmi = round(vt - vme, 3)
        aids[name] = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, feedstock="waste bamboo",
                           feedstock_class="grass", pyrolysis_temp_C=500.0, residence_time_h=1.0,
                           activation="physical_steam" if act else "none", activation_temp_C=800.0 if act else None,
                           modification_class="none", bet_m2_g=s, v_total_cm3_g=vt, v_meso_cm3_g=vme,
                           v_micro_cm3_g=vmi, frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="unknown",
                           pore_diam_avg_nm=d, C_wt_pct=C, H_wt_pct=H, O_wt_pct=O, N_wt_pct=N,
                           elemental_basis="unknown",
                           notes=("vacuum" if name[0] == "V" else "N2") + " pyrolysis; Table 2 (v_micro = Vtotal - Vmeso)")
    for n, (name, s, vt, vme, d) in enumerate((("CBAC", 538.0, .334, .039, 2.5), ("CSAC", 936.8, .431, .055, 1.8),
                                               ("F400", 1253.7, .679, .170, 2.2)), start=5):
        vmi = round(vt - vme, 3)
        aids[name] = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_carbon_ref", commercial=True,
                           feedstock={"CBAC": "coal", "CSAC": "coconut shell", "F400": "bituminous coal"}[name],
                           feedstock_class="nutshell_husk" if name == "CSAC" else "other", activation="other",
                           modification_class="none", bet_m2_g=s, v_total_cm3_g=vt, v_meso_cm3_g=vme, v_micro_cm3_g=vmi,
                           frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="unknown", pore_diam_avg_nm=d,
                           notes="SI Table S1")
    iso = {("V500A", "PFOS"): ((663.2, .058, .962), (131.0, 3.1, .998)),
           ("V500A", "6:2 FTS"): ((328.1, 1.026, .969), (193.7, 8.5, .981)),
           ("C500A", "PFOS"): ((460.7, .010, .951), (11.8, 1.5, .974)),
           ("C500A", "6:2 FTS"): ((140.3, .083, .935), (50.0, 5.2, .948)),
           ("CBAC", "PFOS"): ((459.4, .022, .982), (37.2, 2.2, .997)),
           ("CSAC", "PFOS"): ((505.8, .045, .969), (86.1, 2.8, .992)),
           ("F400", "PFOS"): ((755.3, .156, .996), (301.5, 4.9, .997))}
    for (name, p), (L, F) in iso.items():
        eid = b.exp(sid, aids[name], p, f"{aids[name]}_iso_{p.replace(':', '').replace(' ', '')}",
                    system="single_solute", matrix="deionized", temp_C=25.0, dose_g_L=.25, contact_time_h=48.0,
                    equilibrium_reached=True, conc_unit="mg/L", c0_min=50.0, c0_max=250.0, notes="pH not adjusted")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", (F[0], 1 / F[1]), F[2])], 50.0, 250.0, .25,
                  "mg/g", "mg/L", "Table 3 / SI Table S3")
    dw = dict(matrix="drinking_water", ph=7.8, temp_C=25.0, contact_time_h=48.0, equilibrium_reached=True,
              ca_mM=1.08, cl_mM=2.79, so4_mM=.66, doc_mg_L=2.8, conc_unit="ug/L", system="mixture", n_pfas_in_mixture=3)
    ww = dict(matrix="wastewater_effluent", ph=9.0, temp_C=25.0, contact_time_h=48.0, equilibrium_reached=True,
              ca_mM=4.49, cl_mM=32.2, so4_mM=31.2, doc_mg_L=26.4, conc_unit="ug/L", system="mixture",
              n_pfas_in_mixture=2)
    fig5 = {"V500A": {"dw": {"PFOA": 75.8, "PFOS": 72.5, "PFBS": 85.6}, "ww": {"PFOS": 87.6, "6:2 FTS": 98.2}},
            "C500A": {"dw": {"PFOA": 61.7, "PFOS": 54.4, "PFBS": 48.3}, "ww": {"PFOS": 32.7, "6:2 FTS": 57.8}}}
    c0s = {"dw": {"PFOA": .098, "PFOS": .1369, "PFBS": .0941}, "ww": {"PFOS": 16.0, "6:2 FTS": 72.3}}
    for name, d in fig5.items():
        for w, vals in d.items():
            dose = .1 if w == "dw" else .25
            for p, r in vals.items():
                c0 = c0s[w][p]
                eid = b.exp(sid, aids[name], p, f"{aids[name]}_{w}_{p.replace(':', '').replace(' ', '')}", dose_g_L=dose,
                            c0_min=c0, c0_max=c0, notes="drinking water" if w == "dw" else "electroplating wastewater",
                            **(dw if w == "dw" else ww))
                v, q = _lb(r)
                b.pt(eid, 1, c0=c0, removal_pct=v, dose_g_L=dose, value_qualifier="approximate" if q == "exact" else q,
                     source="figure_digitized", source_location="Fig. 5 (digitised)")

    # ======================================================== B0125 Zhang 2023 (ACS ES&T Water) HCl-modified sludge biochar
    sid = b.study(study_id="B0125", scope="biochar", doi="10.1021/acsestwater.2c00597", first_author="Zhang", year=2023,
                  journal="ACS ES&T Water",
                  title="Enhanced removal of polyfluoroalkyl substances by simple modified biochar: Adsorption "
                        "performance and theoretical calculation", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=0, q_replication=1,
                  data_availability="in_paper",
                  notes="12 biochars (straw, wood chips, sludge, cow manure x HCl/NaOH/KOH, 300 C 3 h); screening at 100 "
                        "mg/L only in Fig. 2. PFOS/PFOA isotherms on H-SL (HCl-modified sludge biochar): 5-100 mg/L, 1 "
                        "g/L, pH 7, 48 h (Table 3; Sips/D-R best, Langmuir/Freundlich entered). IEP 4-5. No BET.")
    aid = b.ads(sid, 1, name_in_paper="H-SL", adsorbent_class="modified_biochar", feedstock="sewage sludge",
                feedstock_class="sewage_sludge", pyrolysis_temp_C=300.0, residence_time_h=3.0, activation="none",
                modification_class="other", modifier_agent="HCl modification", C_wt_pct=48.73, H_wt_pct=4.72,
                N_wt_pct=7.92, S_wt_pct=.16, O_wt_pct=13.87, elemental_basis="unknown", ph_pzc=4.5,
                notes="Table 1 (biochar pH 2.51); IEP between 4 and 5 (zeta)")
    for p, L, F in (("PFOS", (79.80, .319, .858), (27.62, .233, .624)), ("PFOA", (49.02, .526, .932), (19.09, .222, .704))):
        eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", ph=7.0, temp_C=25.0,
                    dose_g_L=1.0, contact_time_h=48.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=5.0,
                    c0_max=100.0)
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 5.0, 100.0, 1.0, "mg/g", "mg/L",
                  "Table 3")

    # ======================================================== B0126 Parker 2023 (ES:WRT) stormwater sorbents
    sid = b.study(study_id="B0126", scope="biochar", doi="10.1039/d3ew00028a", first_author="Parker", year=2023,
                  journal="Environmental Science: Water Research & Technology",
                  title="Evaluation of sorbents and matrix effects for treating heavy metals and per- and "
                        "polyfluoroalkyl substances as co-contaminants in stormwater", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=0, q_analytical=2, q_controls=2, q_characterisation=0,
                  q_replication=2, data_availability="supplementary",
                  notes="Commercial Biochar Basic and EarthLite, Calgon F400, RemBind. Screening in simple synthetic "
                        "stormwater (NaCl 1 mM, NaHCO3 0.19 mM): PFOA/PFHxS/PFOS 1000 ng/L each, 5 mg in 125 mL (0.04 "
                        "g/L), 24 h (SI Table S4). Biochar Basic removals (1.8-6.5 %, RSD 200-940 %) entered as <=7 % "
                        "upper bounds. RemBind (AC + Al hydroxide + kaolin) short-chain data in real stormwater not "
                        "entered (not a biochar).")
    s4 = {"Biochar Basic": ("pristine_biochar", 709, 6.01, 55.5, {"PFOA": (7.0, "upper_bound"),
                                                                 "PFHxS": (7.0, "upper_bound"),
                                                                 "PFOS": (7.0, "upper_bound")}),
          "EarthLite": ("pristine_biochar", 187, 9.47, 62.6, {"PFOA": (28.0, "exact"), "PFHxS": (27.0, "exact"),
                                                             "PFOS": (55.0, "exact")}),
          "Calgon F400": ("activated_carbon_ref", 268, 9.76, 28.8, {"PFOA": (28.0, "exact"), "PFHxS": (81.0, "exact"),
                                                                   "PFOS": (64.0, "exact")})}
    for n, (name, (cls, cec, ph, oc, vals)) in enumerate(s4.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, commercial=True, feedstock="unknown",
                    feedstock_class="unknown", activation="none" if cls != "activated_carbon_ref" else "other",
                    modification_class="none", notes=f"Table 2: CEC {cec} meq/kg, pH {ph}, organic carbon (LOI) {oc} %")
        for p, (r, q) in vals.items():
            eid = b.exp(sid, aid, p, f"{aid}_ssw", system="mixture", n_pfas_in_mixture=3, matrix="synthetic_background",
                        temp_C=22.0, dose_g_L=.04, contact_time_h=24.0, equilibrium_reached=False, na_mM=1.0,
                        cl_mM=1.0, hco3_mM=.19, conc_unit="ug/L", c0_min=1.0, c0_max=1.0,
                        notes="simple synthetic stormwater; 24 h (authors note equilibrium may take weeks)")
            b.pt(eid, 1, c0=1.0, removal_pct=r, dose_g_L=.04, value_qualifier=q, source="supplementary",
                 source_location="SI Table S4 (n = 3)")

    # ======================================================== B0127 Niinipuu 2020 (ESPR) - activated hydrochars
    b.study(study_id="B0127", scope="biochar", doi="10.1007/s11356-020-09839-1", first_author="Niinipuu", year=2020,
            journal="Environmental Science and Pollution Research", title="The influence of inorganic components and "
            "carbon-oxygen surface functionalities in activated hydrothermally carbonized waste materials for water "
            "treatment", screen_decision=EX, exclusion_reason="other", extractor="CL",
            notes="KOH/H3PO4-activated hydrochars (horse manure, sewage sludge) in landfill leachate (PFOA 800 ng/L, "
                  "0.5 g/L, 160 min). PFOA appears only as kinetic-fit qe (SI Table S2, several R2 < 0.6); the HTC "
                  "temperature of the tested chars and per-material SSA/micropore values are not tabulated, so the "
                  "rows cannot be linked to adsorbent properties.")
