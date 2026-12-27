"""Batch 12: B0096-B0103 plus H1-queue papers B0111 and B0156 (received 25 Dec 2026)."""
from batch6 import _iso_pair

EX = "exclude"


def _lb(r, hi=99.5):
    return (hi, "lower_bound") if r >= hi else (r, "exact")


def extract(b):
    # ======================================================== B0096 Mahfoud 2025 (JWPE) pistachio-shell biochars
    sid = b.study(study_id="B0096", scope="biochar", doi="10.1016/j.jwpe.2025.108789", first_author="Mahfoud",
                  year=2025, journal="Journal of Water Process Engineering",
                  title="Influence of pyrolysis temperature on pistachio shell biochar for enhanced PFOA removal from "
                        "wastewater: A sustainable approach to PFAS remediation",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="PFOA only. Pistachio shell 700-1000 C, 3 h. Isotherm (Table 6) for BC-900 only: C0 4-50 mg/L, "
                        "1 g/L, pH 5, 22 C, 24 h, UPLC-MS. Freundlich written as KF*Ce^nF with nF 2.46 but KF units "
                        "(mg/g)/(mg/L)^(1/n) - exponent taken as 1/2.46 (consistent with mass balance). Real food-"
                        "industry wastewater tests only in Fig. 7. No micropore volumes (SI Table S1: total pore "
                        "volume, mean pore radius).")
    props = {700: (22.25, .0244, 2.19), 800: (129.51, .111, 1.72), 900: (687.87, .489, 1.42),
             1000: (1096.85, .800, 1.46)}
    for n, (T, (s, vt, r)) in enumerate(props.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=f"BC-{T}", adsorbent_class="pristine_biochar", feedstock="pistachio shell",
                    feedstock_class="nutshell_husk", pyrolysis_temp_C=float(T), residence_time_h=3.0, activation="none",
                    modification_class="none", bet_m2_g=s, v_total_cm3_g=vt, pore_diam_avg_nm=2 * r,
                    ph_pzc=10.0 if T == 900 else None, particle_size_um=500.0,
                    notes="BET (text) and SI Table S1 (pore diameter = 2 x mean pore radius)")
        if T == 900:
            eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=5.0,
                        temp_C=22.0, dose_g_L=1.0, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L",
                        c0_min=4.0, c0_max=50.0, notes="pHi 5")
            _iso_pair(b, eid, [("langmuir", (41.07, .72), .9319), ("freundlich", (15.58, 1 / 2.46), .9366)], 4.0, 50.0,
                      1.0, "mg/g", "mg/L", "Table 6")

    # ======================================================== B0097 Afrooz 2025 (JWPE) microwave canola-straw biochars
    sid = b.study(study_id="B0097", scope="biochar", doi="10.1016/j.jwpe.2024.106586", first_author="Afrooz",
                  year=2025, journal="Journal of Water Process Engineering",
                  title="A novel biochar adsorbent for treatment of perfluorooctanoic acid (PFOA) contaminated water: "
                        "Exploring batch and dynamic adsorption behavior",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="PFOA only. Canola straw, H3PO4 (PBC) or ZnCl2 (ZnBC) activation + microwave pyrolysis (600 W, "
                        "6 min; temperature not measured). Isotherms C0 50-300 ug/L, 25 C; isotherm dose not stated - "
                        "0.5 g/L assumed (kinetic dose); pH not stated. LOQ 1 ug/L. CCD screening runs (SI Table S3) "
                        "have no characterisation and are not entered.")
    for n, (name, act, s, vt, pzc, L, F) in enumerate((
            ("PBC", "chemical_h3po4", 1067.0, .553, 3.65, (341.0, .164, .932), (121.0, 1 / 4.53, .990)),
            ("ZnBC", "chemical_zncl2", 982.0, .481, 6.08, (317.0, .156, .921), (133.0, 1 / 5.59, .965))), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_biochar", feedstock="canola straw",
                    feedstock_class="crop_residue", activation=act, modification_class="none", bet_m2_g=s,
                    v_total_cm3_g=vt, ph_pzc=pzc, notes="microwave pyrolysis 600 W 6 min; BET and pore volume (text)")
        eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=25.0,
                    dose_g_L=.5, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=50.0,
                    c0_max=300.0, notes="dose 0.5 g/L assumed; pH not stated")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 50.0, 300.0, .5, "ug/g", "ug/L",
                  "Table 1", assumed="; dose assumed 0.5 g/L", ce_floor=1.0)

    # ======================================================== B0098 Guo 2024 (STOTEN) FeCl3-activated dairy manure
    sid = b.study(study_id="B0098", scope="biochar", doi="10.1016/j.scitotenv.2024.176926", first_author="Guo",
                  year=2024, journal="Science of the Total Environment",
                  title="Enhanced adsorption of aqueous perfluorooctanoic acid on iron-functionalized biochar: "
                        "elucidating the roles of inner-sphere complexation",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="in_paper",
                  notes="Dairy manure 800 C 2 h, without (P-MBC, HCl washed) or with FeCl3 (1:2, Fe@MBC). PFOA "
                        "isotherms: 20 mg in 100 mL (0.2 g/L), C0 1-100 mg/L, pH 3, 23 C, 48 h, HPLC (LOQ not given; "
                        "0.05 mg/L assumed as Ce floor). Other-PFAS test (Fig. 4B): 10 mg/L each, 10 mg in 50 mL, pH 6, "
                        "23 C - PFPeA 74 %, PFBS/PFOS/PFOA 100 % (text). BJH micropore AREA only (Table 1), no volume. "
                        "Environmentally relevant short-chain test (Fig. S11) only as an SI image.")
    a1 = b.ads(sid, 1, name_in_paper="Fe@MBC", adsorbent_class="biochar_composite", feedstock="dairy manure",
               feedstock_class="manure", pyrolysis_temp_C=800.0, residence_time_h=2.0, activation="none",
               modification_class="metal_oxide_fe", modifier_agent="FeCl3 (1 g manure : 2 g FeCl3) before pyrolysis",
               bet_m2_g=449.70, ph_pzc=2.97, C_wt_pct=36.74, H_wt_pct=.99, O_wt_pct=9.35, N_wt_pct=.86,
               ash_wt_pct=52.06, fe_wt_pct=22.3, elemental_basis="unknown", particle_size_um=500.0,
               notes="Table 1; BJH micropore area 15.03 m2/g")
    a2 = b.ads(sid, 2, name_in_paper="P-MBC", adsorbent_class="pristine_biochar", feedstock="dairy manure",
               feedstock_class="manure", pyrolysis_temp_C=800.0, residence_time_h=2.0, activation="chemical_acid_wash",
               modification_class="none", bet_m2_g=218.58, ph_pzc=3.59, C_wt_pct=65.32, H_wt_pct=.93, O_wt_pct=5.94,
               N_wt_pct=1.87, ash_wt_pct=25.95, fe_wt_pct=.09, elemental_basis="unknown", particle_size_um=106.0,
               notes="Table 1; 3 M HCl wash; BJH micropore area 16.13 m2/g")
    b.ads(sid, 3, name_in_paper="Norit AC", adsorbent_class="activated_carbon_ref", commercial=True,
          feedstock="unknown", feedstock_class="unknown", activation="other", modification_class="none",
          bet_m2_g=779.03, C_wt_pct=83.09, H_wt_pct=.77, O_wt_pct=7.81, ash_wt_pct=8.25, elemental_basis="unknown",
          notes="Table 1 (only in SI-image tests)")
    for aid, L, F in ((a1, (232.854, 1.492, .919), (131.885, .176, .962)), (a2, (46.380, .097, .888), (13.010, .272, .944))):
        eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=3.0, temp_C=23.0,
                    dose_g_L=.2, contact_time_h=48.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=1.0,
                    c0_max=100.0, notes="pH 3 (optimum pH used for kinetics/thermodynamics)")
        _iso_pair(b, eid, [("freundlich", F[:2], F[2]), ("langmuir", L[:2], L[2])], 1.0, 100.0, .2, "mg/g", "mg/L",
                  "Table 2(A)", assumed="; HPLC LOQ assumed 0.05 mg/L", ce_floor=.05)
    for p, r in (("PFOA", 100.0), ("PFOS", 100.0), ("PFBS", 100.0), ("PFPeA", 74.0)):
        v, q = _lb(r)
        eid = b.exp(sid, a1, p, f"{a1}_10", system="single_solute", matrix="deionized", ph=6.0, temp_C=23.0,
                    dose_g_L=.2, contact_time_h=48.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=10.0,
                    c0_max=10.0, notes="each PFAS at 10 mg/L (single solute assumed)")
        b.pt(eid, 1, c0=10.0, removal_pct=v, dose_g_L=.2, value_qualifier=q, source="text",
             source_location="Section 3.6 / Fig. 4B (removal stated in text)")
    b.note(sid, "caution", "Fe@MBC Freundlich (KF 132, 1/n 0.18) implies near-complete removal at C0 1 mg/L; the "
                           "low-Ce end is floored at an assumed HPLC LOQ of 0.05 mg/L.")

    # ======================================================== B0099 Bhattarai 2026 (WST) water-hyacinth biochar
    sid = b.study(study_id="B0099", scope="biochar", doi="10.2166/wst.2026.260", first_author="Bhattarai", year=2026,
                  journal="Water Science & Technology", title="PFOA adsorption onto biochar derived from invasive "
                  "water hyacinth", screen_decision="include", extractor="CL", q_equilibrium_verified=1,
                  q_analytical=2, q_controls=2, q_replication=1, q_characterisation=1, data_availability="supplementary",
                  notes="PFOA only, 25-100 ug/L, 10 mL, LC-MS/MS (LOQ 8.9 ng/L). Water hyacinth 700 C 2 h, washed. "
                        "Isotherms at S/L 1:1 mg/mL (1 g/L) for pH 2, 5 and 12 (SI Table S9). pH 2 not entered: "
                        "Qe at 50 ug/L (53.6 ug/g) exceeds the 50 ug/g mass-balance maximum. S/L 5:1 and 20:1 (5 and "
                        "20 g/L) not entered: removal ~100 %, fits not constrained. Fits report reduced chi-square, "
                        "not R2; Langmuir had the lower chi-square at pH 5 and 12.")
    aid = b.ads(sid, 1, name_in_paper="WHBC", adsorbent_class="pristine_biochar", feedstock="water hyacinth",
                feedstock_class="grass", pyrolysis_temp_C=700.0, residence_time_h=2.0, activation="none",
                modification_class="none", bet_m2_g=336.02, pore_diam_avg_nm=1.9, ph_pzc=10.3,
                notes="BET and PZC (text); EDS C 56 wt% (SI Table S4)")
    for ph, L, F in ((5.0, (154.398, .137), (20.705, .679)), (12.0, (97.289, .015), (2.669, .717))):
        eid = b.exp(sid, aid, "PFOA", f"{aid}_pH{ph:g}", system="single_solute", matrix="deionized", ph=ph,
                    temp_C=22.0, dose_g_L=1.0, conc_unit="ug/L", c0_min=25.0, c0_max=100.0,
                    notes="1 g/L (10 mg in 10 mL); room temperature; contact time from kinetics (not stated)")
        _iso_pair(b, eid, [("langmuir", L, None), ("freundlich", F, None)], 25.0, 100.0, 1.0, "ug/g", "ug/L",
                  "SI Table S9", ce_floor=.0089)

    # ======================================================== B0100 Kang 2025 (Sep. Purif. Technol.) Ca/Fe mandarin peel
    sid = b.study(study_id="B0100", scope="biochar", doi="10.1016/j.seppur.2025.133906", first_author="Kang",
                  year=2025, journal="Separation and Purification Technology",
                  title="Investigation of perfluorooctanoic acid and perfluorooctane sulfonate adsorption by Ca- and "
                        "Fe-modified biochars: Potential of Ca-modified biochar in real water matrices",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="in_paper",
                  notes="PFOA and PFOS only. Mandarin peel, raw or soaked in 1 M CaCl2 / FeCl3, 600 C 2 h. Isotherms "
                        "(Table 3): 0.2 g/L, C0 1-15 mg/L, pH 7, 25 C, 24 h. Real waters (tap, river, effluent; SI "
                        "Table S5) only in figures. CMB PFOS Freundlich KF printed identical to n (2.004) and "
                        "inconsistent with its Langmuir fit - Freundlich not entered for that pair.")
    t1 = {"MB": (None, None, 81.02, 1.42, 10.81, 1.77, 4.98, 2.788, .004, 6.186, 5.63),
          "CMB": ("other", "CaCl2 (1 M) soak before pyrolysis", 63.75, 1.34, 13.03, 1.17, 20.69, 294.632, .337, 9.734,
                  7.62),
          "IMB": ("metal_oxide_fe", "FeCl3 (1 M) soak before pyrolysis", 53.00, 1.22, 15.66, .82, 29.36, 446.036, .156,
                  4.218, 8.89)}
    iso = {"MB": {"PFOA": ((5.392, .222, .968), (1.898, 3.035, .991)),
                  "PFOS": ((4.537, .599, .981), (1.162, 1.767, .987))},
           "CMB": {"PFOA": ((23.184, .432, .979), (6.685, 1.967, .997)), "PFOS": ((24.900, .494, .979), None)},
           "IMB": {"PFOA": ((36.792, 4.933, .998), (24.909, 3.977, .985)),
                   "PFOS": ((35.753, 5.162, .999), (24.208, 3.851, .975))}}
    for n, (name, (mod, agent, C, H, O, N, ash, s, vt, d, pzc)) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="biochar_composite" if mod else "pristine_biochar",
                    feedstock="mandarin peel", feedstock_class="food_waste", pyrolysis_temp_C=600.0,
                    residence_time_h=2.0, activation="none", modification_class=mod or "none", modifier_agent=agent,
                    C_wt_pct=C, H_wt_pct=H, O_wt_pct=O, N_wt_pct=N, ash_wt_pct=ash, elemental_basis="unknown",
                    bet_m2_g=s, v_total_cm3_g=vt, pore_diam_avg_nm=d, ph_pzc=pzc, particle_size_um=150.0,
                    notes="Table 1; pHpzc from Section 3.2")
        for p, (L, F) in iso[name].items():
            eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", ph=7.0, temp_C=25.0,
                        dose_g_L=.2, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=1.0,
                        c0_max=15.0)
            fits = [("langmuir", L[:2], L[2])] + ([("freundlich", (F[0], 1 / F[1]), F[2])] if F else [])
            _iso_pair(b, eid, fits, 1.0, 15.0, .2, "mg/g", "mg/L", "Table 3")

    # ======================================================== B0101 Nguyen 2025 (JECE) lipid-extracted microalgae
    sid = b.study(study_id="B0101", scope="biochar", doi="10.1016/j.jece.2025.119797", first_author="Nguyen",
                  year=2025, journal="Journal of Environmental Chemical Engineering",
                  title="Per- and polyfluoroalkyl substances (PFAS) removal by microalgae-derived biochar: Valorising "
                        "from spent biomass after lipid extraction",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=0, q_replication=1, data_availability="in_paper",
                  notes="PFOA and PFOS only at trace level. Lipid-extracted C. vulgaris and Scenedesmus sp., 600 C 2 h; "
                        "commercial GAC reference. Isotherms (Table 3): 0.25 g/L, C0 0.5-20 ug/L (methods; table "
                        "caption says 0.05-20), pH 6.5 (PFOA) / 6.0 (PFOS), 20 C, 24 h. Calibration from 0.02 ug/L "
                        "(Ce floor). Freundlich 'n' is the 1/n denominator. Only BET and zeta reported.")
    t = {"C. vulgaris biochar": ("algae", 23.0, -22.4, {"PFOA": ((21.4, .82, .932), (8.88, 3.20, .832)),
                                                       "PFOS": ((35.7, .10, .982), (4.29, 1.61, .982))}),
         "Scenedesmus sp. biochar": ("algae", 37.0, -38.7, {"PFOA": ((30.1, .31, .949), (7.49, 2.11, .872)),
                                                           "PFOS": ((43.1, .14, .965), (6.78, 1.76, .980))}),
         "GAC": (None, 1050.0, -23.2, {"PFOA": ((79.4, 12.4, .790), (121.0, 1.98, .727)),
                                       "PFOS": ((319.0, .04, .979), (11.9, 1.18, .983))})}
    for n, (name, (fc, s, z, fits)) in enumerate(t.items(), start=1):
        if fc:
            aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar",
                        feedstock=name.replace(" biochar", "") + " (lipid-extracted)", feedstock_class=fc,
                        pyrolysis_temp_C=600.0, residence_time_h=2.0, activation="none", modification_class="none",
                        bet_m2_g=s, zeta_mV=z, zeta_at_pH=7.0, particle_size_um=150.0, notes="Table 1")
        else:
            aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_carbon_ref", commercial=True,
                        feedstock="unknown", feedstock_class="unknown", activation="other", modification_class="none",
                        bet_m2_g=s, zeta_mV=z, zeta_at_pH=7.0, notes="Table 1")
        for p, (L, F) in fits.items():
            ph = 6.5 if p == "PFOA" else 6.0
            eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", ph=ph, temp_C=20.0,
                        dose_g_L=.25, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=.5,
                        c0_max=20.0)
            _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", (F[0], 1 / F[1]), F[2])], .5, 20.0, .25,
                      "ug/g", "ug/L", "Table 3", ce_floor=.02)

    # ======================================================== B0102 Qu 2026 (JECE) crab-shell biochars
    sid = b.study(study_id="B0102", scope="biochar", doi="10.1016/j.jece.2026.121989", first_author="Qu", year=2026,
                  journal="Journal of Environmental Chemical Engineering",
                  title="Synergistic mechanism of pore channel-surface interaction enhancing adsorption performance of "
                        "perfluorooctanoic acid on crab shell-derived biochar",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="supplementary",
                  notes="PFOA only. Crab shell 500 C + acid removal of the CaCO3 template (W-BC); polypyrrole (B-BC), "
                        "quaternary-ammonium copolymer (J-BC) and Fe-Cu oxide 800 C (T-BC). Isotherms C0 10-100 mg/L, "
                        "1 g/L, 25 C, 48 h; pH not stated. SI Table S5 298 K fits entered; Sips not used.")
    ads = {"W-BC": ("pristine_biochar", 500.0, "chemical_acid_wash", "none", None, 37.15, .111, 13.85, .0034, 4.45,
                    (69.153, .334, .963), (25.473, .291, .844)),
           "B-BC": ("modified_biochar", 500.0, "chemical_acid_wash", "cationic_polymer",
                    "polypyrrole (Fe3O4-templated in situ polymerisation)", 2.85, .011, 43.89, .0009, 8.51,
                    (112.125, .185, .989), (22.196, .495, .951)),
           "J-BC": ("modified_biochar", 500.0, "chemical_acid_wash", "amine_or_quaternary_ammonium",
                    "acrylamide-SBMA copolymer (radical grafting)", 181.36, .266, 6.09, .0002, 7.41,
                    (97.481, .424, .963), (36.419, .4, .972)),
           "T-BC": ("biochar_composite", 800.0, "none", "metal_oxide_fe",
                    "CuCl2 + FeCl3 + NH3 impregnation of crab shell, pyrolysed 800 C", 327.64, .296, 3.51, .0346, 7.17,
                    (117.581, .066, .953), (13.002, .545, .993))}
    for n, (name, (cls, T, act, mod, agent, s, vt, d, vmi, pzc, L, F)) in enumerate(ads.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, feedstock="crab shell", feedstock_class="other",
                    pyrolysis_temp_C=T, residence_time_h=2.0 if name == "T-BC" else None, activation=act,
                    modification_class=mod, modifier_agent=agent, bet_m2_g=s, v_total_cm3_g=vt, v_micro_cm3_g=vmi,
                    pore_diam_avg_nm=d, frac_pores_lt_2nm=round(vmi / vt, 4), pore_method="unknown", ph_pzc=pzc,
                    notes="Table 1; pHpzc from Section 3.1")
        eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=25.0,
                    dose_g_L=1.0, contact_time_h=48.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=10.0,
                    c0_max=100.0, notes="pH not stated")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 10.0, 100.0, 1.0, "mg/g", "mg/L",
                  "SI Table S5 (298 K)")

    # ======================================================== B0103 Gray 2026 (JHM Adv.) FeCl3-activated sludge biochar
    sid = b.study(study_id="B0103", scope="biochar", doi="10.1016/j.hazadv.2026.101533", first_author="Gray", year=2026,
                  journal="Journal of Hazardous Materials Advances",
                  title="FeCl3-activated digested sludge-derived biochar for PFOS and PFOA removal in real municipal "
                        "wastewater: Mechanistic insights and reusability",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=1, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="PFOA and PFOS only at 25 mg/L in UV-treated secondary effluent (P-UV-SE; TOC 8 mg/L, sulfate "
                        "~167 mg/L, pH 6.5), 24 h, room temperature. Sludge 600 C 2 h, raw or FeCl3 (1.4 M) "
                        "impregnated, HCl washed. Text points entered (1 g/L screening; PFOA 80.7 % at 0.75 g/L; PFOS "
                        "99.9 % at 0.5 g/L). Table 2 'isotherms' vary dose at fixed C0 - not entered; PFOA qmax 12.5 "
                        "mg/g also contradicts qe,exp 28.3 mg/g.")
    a1 = b.ads(sid, 1, name_in_paper="Pristine BC", adsorbent_class="pristine_biochar", feedstock="digested municipal sludge",
               feedstock_class="sewage_sludge", pyrolysis_temp_C=600.0, residence_time_h=2.0,
               activation="chemical_acid_wash", modification_class="none", bet_m2_g=7.87, v_total_cm3_g=.04, ph_pzc=8.0,
               notes="Table 1")
    a2 = b.ads(sid, 2, name_in_paper="FeCl3-A-BC", adsorbent_class="biochar_composite",
               feedstock="digested municipal sludge", feedstock_class="sewage_sludge", pyrolysis_temp_C=600.0,
               residence_time_h=2.0, activation="chemical_acid_wash", modification_class="metal_oxide_fe",
               modifier_agent="FeCl3 1.4 M (2 g sludge in 40 mL) before pyrolysis", bet_m2_g=246.97, v_total_cm3_g=.26,
               v_micro_cm3_g=.03, v_meso_cm3_g=.23, frac_pores_lt_2nm=round(.03 / .26, 3), pore_method="unknown",
               ph_pzc=3.0, notes="Table 1 (micropore area 53.1 m2/g)")
    wq = dict(matrix="wastewater_effluent", ph=6.5, temp_C=22.0, contact_time_h=24.0, equilibrium_reached=True,
              conc_unit="mg/L", c0_min=25.0, c0_max=25.0, doc_mg_L=8.0, so4_mM=round(167 / 96.06, 2))
    for k, (aid, p, dose, r, qual) in enumerate((
            (a1, "PFOA", 1.0, 8.1, "exact"), (a1, "PFOS", 1.0, 2.0, "upper_bound"),
            (a2, "PFOA", 1.0, 99.5, "lower_bound"), (a2, "PFOS", 1.0, 99.5, "lower_bound"),
            (a2, "PFOA", .75, 80.7, "exact"), (a2, "PFOS", .5, 99.5, "lower_bound")), start=1):
        eid = b.exp(sid, aid, p, f"{aid}_{dose:g}", system="single_solute", dose_g_L=dose,
                    notes="P-UV-SE wastewater; room temperature (22 C assumed)", **wq)
        b.pt(eid, 1, c0=25.0, removal_pct=r, dose_g_L=dose, value_qualifier=qual, source="text",
             source_location="Sections 3.2-3.3 (99.9 % entered as >=99.5 %; 'negligible' as <=2 %)")

    # ======================================================== B0111 Meservey 2024 (Chemosphere) sewage-sludge biochars
    sid = b.study(study_id="B0111", scope="biochar", doi="10.1016/j.chemosphere.2024.143331", first_author="Meservey",
                  year=2024, journal="Chemosphere",
                  title="Adsorption of per- and polyfluoroalkyl substances on biochar derived from municipal sewage "
                        "sludge",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=2, q_replication=2, data_availability="supplementary",
                  notes="Biosolids pyrolysed 300/600/900/1000 C 1 h; DR micropore volumes (Table 1). 100 mg in 10 mL "
                        "(10 g/L) synthetic groundwater (TDS 373 mg/L, I 8.5 mM; MgSO4, NaHCO3, KCl, CaCl2 - amounts "
                        "not given), 14 d. PFOS isotherms on all four chars (SI Table A2, KF in mg units, C0 0.1-10000 "
                        "ug/L). 8-PFAS mixture on 1000 C char (C0 1-2500 ug/L): Freundlich parameters not reported; "
                        "SI Table A4 gives Cs at Ceq 10 ug/L, entered as interpolated points (PFBS, GenX, PFBA, PFOA, "
                        "PFHxS, PFOS, PFNA, 8:2 FTS). Single-solute PFBS/PFHxS/GenX only in Fig. 4. Reference GACs: PFOS "
                        "Cs at 10 ug/L only.")
    t1 = {300: (32.0, 41, .062, .012, .050), 600: (31.4, 113, .138, .043, .095), 900: (22.7, 103, .095, .038, .057),
          1000: (16.3, 148, .193, .054, .139)}
    kf = {300: (.15, .64, .998), 600: (.10, .87, .999), 900: (7.51, .83, .999), 1000: (25.39, .70, .998)}
    aids = {}
    for n, (T, (oc, s, vt, vmi, vme)) in enumerate(t1.items(), start=1):
        aids[T] = b.ads(sid, n, name_in_paper=f"{T} C biochar", adsorbent_class="pristine_biochar",
                        feedstock="municipal biosolids", feedstock_class="sewage_sludge", pyrolysis_temp_C=float(T),
                        residence_time_h=1.0, activation="none", modification_class="none", bet_m2_g=float(s),
                        v_total_cm3_g=vt, v_micro_cm3_g=vmi, v_meso_cm3_g=vme, frac_pores_lt_2nm=round(vmi / vt, 3),
                        pore_method="DR", C_wt_pct=oc, elemental_basis="unknown",
                        notes="Table 1 (C_wt_pct = organic char content); feedstock XRF Fe 19 %, Ca 12 % (SI Table A1)")
        KF, nF, r2 = kf[T]
        eid = b.exp(sid, aids[T], "PFOS", f"{aids[T]}_iso", system="single_solute", matrix="synthetic_background",
                    ionic_strength_mM=8.535, temp_C=22.0, dose_g_L=10.0, contact_time_h=336.0, equilibrium_reached=True,
                    conc_unit="mg/L", c0_min=.0001, c0_max=10.0, notes="synthetic groundwater; room temperature assumed")
        _iso_pair(b, eid, [("freundlich", (KF, nF), r2)], .0001, 10.0, 10.0, "mg/g", "mg/L", "SI Table A2",
                  ce_floor=9.2e-5)
    a = aids[1000]
    cs10 = {"PFOS": 384.9, "8:2 FTS": 177.1, "PFHxS": 102.8, "PFBS": 19.0, "PFNA": 224.7, "PFOA": 106.4,
            "HFPO-DA": 5.5, "PFBA": .4}
    for p, cs in cs10.items():
        eid = b.exp(sid, a, p, f"{a}_mix", system="mixture", n_pfas_in_mixture=8, matrix="synthetic_background",
                    ionic_strength_mM=8.535, temp_C=22.0, dose_g_L=10.0, contact_time_h=336.0,
                    equilibrium_reached=True, conc_unit="ug/L", c0_min=1.0, c0_max=2500.0,
                    notes="8 PFAS at equal mass concentrations")
        b.pt(eid, 1, c0=round(10.0 + cs * 10.0, 2), ce=10.0, qe=cs, qe_unit="ug/g", dose_g_L=10.0,
             value_qualifier="approximate", source="supplementary",
             source_location="SI Table A4 (Cs from the authors' Freundlich fit at Ceq 10 ug/L; C0 back-calculated)")
    for n, (name, s, vt, vmi, cs) in enumerate((("DARCO 12-20 GAC", 550.0, .670, .200, 4526.0),
                                                ("Filtrasorb 400 GAC", 1207.0, .721, .630, 7585.8)), start=5):
        g = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_carbon_ref", commercial=True,
                  feedstock="coal", feedstock_class="other", activation="other", modification_class="none", bet_m2_g=s,
                  v_total_cm3_g=vt, v_micro_cm3_g=vmi, pore_method="DR", notes="Table 1")
        eid = b.exp(sid, g, "PFOS", f"{g}_10", system="single_solute", matrix="synthetic_background",
                    ionic_strength_mM=8.535, temp_C=22.0, dose_g_L=10.0, contact_time_h=336.0,
                    equilibrium_reached=True, conc_unit="ug/L", c0_min=.1, c0_max=10000.0)
        b.pt(eid, 1, c0=round(10.0 + cs * 10.0, 1), ce=10.0, qe=cs, qe_unit="ug/g", dose_g_L=10.0,
             value_qualifier="approximate", source="text",
             source_location="Section 3.2 (Cs at Ceq 10 ug/L from Freundlich fit; C0 back-calculated)")
    b.note(sid, "caution", "PFOS Cs on the 1000 C char at Ceq 10 ug/L is given as 1010.8 ug/g (Section 3.2, = Table A2 "
                           "fit) and 649.0 ug/g (Section 3.3); the mixture value is 384.9 ug/g. Mixture Cs points are "
                           "model-interpolated, not measured.")

    # ======================================================== B0156 Hamid 2024 (J. Environ. Manage.) ZnCl2 biosolid carbon
    sid = b.study(study_id="B0156", scope="biochar", doi="10.1016/j.jenvman.2024.120839", first_author="Hamid",
                  year=2024, journal="Journal of Environmental Management",
                  title="Adsorption and leaching of fluorotelomer compounds and perfluoroalkyl acids in aqueous media "
                        "by activated carbon prepared from municipal biosolids",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=2,
                  q_characterisation=2, q_replication=1, data_availability="supplementary",
                  notes="Bio-SBAC: biosolids soaked in saturated ZnCl2, 500 C 2 h, 5 M HCl washed (activated biochar). "
                        "Isotherms (Table 2) for a 9-PFAA mixture, C0 50-750 ug/L each, 5 mg in 5 mL (1 g/L), 20 C, "
                        "DI water, 30 min equilibration (kinetic equilibrium < 0.5-2 h); pH not reported. Freundlich "
                        "'n^-1' is the exponent. LODs 2.5 (PFBA), 1 (PFPeA), 0.5 ug/L (others) used as Ce floors. PFOS "
                        "omitted by the authors. Micropore volume by t-plot (SI Table S7).")
    aid = b.ads(sid, 1, name_in_paper="Bio-SBAC", adsorbent_class="activated_biochar", feedstock="municipal biosolids",
                feedstock_class="sewage_sludge", pyrolysis_temp_C=500.0, residence_time_h=2.0,
                activation="chemical_zncl2", activation_temp_C=500.0, modification_class="none", bet_m2_g=723.0,
                v_total_cm3_g=.266, v_micro_cm3_g=.133, pore_diam_avg_nm=2.38, frac_pores_lt_2nm=.5,
                pore_method="t-plot", C_wt_pct=60.0, N_wt_pct=5.67, elemental_basis="unknown",
                notes="SI Tables S2 and S7 (t-plot micropore area 296 m2/g; IEP 5.07)")
    t2 = {"PFBA": ((667, .0034, .99), (3.2, .858, .99), 2.5), "PFPeA": ((625, .0045, .98), (3.4, .889, .98), 1.0),
          "PFHxA": ((714, .0051, .98), (4.8, .863, .98), .5), "PFHpA": ((625, .0085, .97), (7.3, .821, .97), .5),
          "PFOA": ((1429, .0050, .98), (7.8, .938, .96), .5), "PFNA": ((1111, .0229, .99), (27.5, .764, .94), .5),
          "PFBS": ((455, .0157, .98), (9.9, .762, .98), .5), "PFHxS": ((588, .0372, .99), (24.1, .707, .96), .5)}
    for p, (L, F, lod) in t2.items():
        eid = b.exp(sid, aid, p, f"{aid}_iso", system="mixture", n_pfas_in_mixture=9, matrix="deionized", temp_C=20.0,
                    dose_g_L=1.0, contact_time_h=.5, equilibrium_reached=True, conc_unit="ug/L", c0_min=50.0,
                    c0_max=750.0, notes="9 PFAAs at equal concentration; 30 min equilibration")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 50.0, 750.0, 1.0, "ug/g", "ug/L",
                  "Table 2", ce_floor=lod)
    b.note(sid, "caution", "30-min isotherm equilibration: the kinetic data show 4 PFAAs at equilibrium within 0.5 h "
                           "but the others slower (PSO), so short-chain Kd may be slightly underestimated.")
