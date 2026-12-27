"""Batch 11: B0087-B0095 (received 25 Dec 2026). B0153/B0188 re-sent files are byte-identical to the files already
extracted (md5) - no action."""
from batch6 import _iso_pair

EX = "exclude"
UMOL_PFOA_UG = 414.07  # ug per umol PFOA


def _lb(r, hi=99.5):
    return (hi, "lower_bound") if r >= hi else (r, "exact")


def extract(b):
    extract_b0085(b)
    # ======================================================== B0087 Sanchez-Yepes 2025 (JECE) olive-pomace carbons
    sid = b.study(study_id="B0087", scope="biochar", doi="10.1016/j.jece.2025.120084", first_author="Sanchez-Yepes",
                  year=2025, journal="Journal of Environmental Chemical Engineering",
                  title="Novel carbon-based materials for sustainable water treatment: Perfluorooctanoic acid adsorption "
                        "and adsorbent regeneration via thermally activated persulfate oxidation",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="in_paper",
                  notes="PFOA only at 400 mg/L. Olive pomace: hydrochar (HTC 230 C), pyrochar (800 C), CO2-activated "
                        "carbon (800 C) and activated hydrochar; plus HDPE-derived CNT. Table 3 screening (3 g/L, 72 h, "
                        "pH0 2.66, 25 C) entered as single points with measured final pH. Table 4 isotherms (exp. 2) "
                        "not entered: dose varied 0.1-5 g/L at C0 350-600 mg/L, so the Ce range cannot be rebuilt.")
    common = dict(feedstock="olive pomace", feedstock_class="crop_residue", modification_class="none")
    ads = {
        "HC": dict(adsorbent_class="other_ref", pyrolysis_temp_C=230.0, activation="none", bet_m2_g=13.5,
                   v_micro_cm3_g=0.0, v_total_cm3_g=.016, notes="Hydrochar (HTC 230 C, 3 h); PZC < 7 (value not given)"),
        "PC": dict(adsorbent_class="pristine_biochar", pyrolysis_temp_C=800.0, residence_time_h=4.0, activation="none",
                   notes="Pyrochar 400/600/800 C ramps, 4 h at 800 C; PZC > 7 (value not given)"),
        "AC": dict(adsorbent_class="activated_biochar", pyrolysis_temp_C=800.0, activation="physical_co2",
                   activation_temp_C=800.0, bet_m2_g=527.3, v_micro_cm3_g=.269, v_total_cm3_g=.313,
                   frac_pores_lt_2nm=round(.269 / .313, 3), pore_method="unknown", ph_pzc=10.5,
                   notes="Table 2; pHPZC 10.5 from Section 3.3"),
        "AC-HC": dict(adsorbent_class="activated_biochar", pyrolysis_temp_C=800.0, activation="physical_co2",
                      activation_temp_C=800.0, notes="hydrochar then pyrolysis + CO2 activation; Table 2 lists no "
                      "porosity for it"),
        "CNT": dict(adsorbent_class="other_ref", feedstock="HDPE (CVD over NiFe2O4)", feedstock_class="other",
                    pyrolysis_temp_C=800.0, activation="none", bet_m2_g=118.6, v_micro_cm3_g=0.0,
                    v_total_cm3_g=.657, notes="carbon nanotubes; not a biochar"),
    }
    t3 = {"HC": (3.35, 292.24), "PC": (10.31, None), "AC": (10.74, 74.28), "AC-HC": (3.24, None),
          "CNT": (2.93, 297.54)}
    for n, (name, kw) in enumerate(ads.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, **{**common, **kw})
        phf, ce = t3[name]
        eid = b.exp(sid, aid, "PFOA", f"{aid}_t3", system="single_solute", matrix="deionized", ph=phf,
                    ph_is_equilibrium=True, temp_C=25.0, dose_g_L=3.0, contact_time_h=72.0, equilibrium_reached=True,
                    conc_unit="mg/L", c0_min=400.0, c0_max=400.0, notes="pH0 2.66; ph = final pH (Table 3)")
        if ce is None:
            b.pt(eid, 1, c0=400.0, removal_pct=2.0, dose_g_L=3.0, value_qualifier="upper_bound", source="table",
                 source_location="Table 3 (C_t = C0, q = 0); entered as <=2 % removal")
        else:
            b.pt(eid, 1, c0=400.0, ce=ce, qe=round((400.0 - ce) / 3.0, 2), qe_unit="mg/g", dose_g_L=3.0,
                 value_qualifier="exact", source="table", source_location="Table 3")
    b.note(sid, "caution", "CNT: Table 3 q (32.84 mg/g) vs mass balance from C_t (34.15 mg/g) differ by 4 %; mass "
                           "balance used. Final pH spans 2.9-10.7 at the same pH0.")

    # ======================================================== B0088 Goranov 2024 (Chemosphere) - soil amendment only
    b.study(study_id="B0088", scope="biochar", doi="10.1016/j.chemosphere.2024.141750", first_author="Goranov",
            year=2024, journal="Chemosphere", title="Using the benzenepolycarboxylic acid (BPCA) method to assess "
            "activated biochars and their PFAS sorption abilities", screen_decision=EX, exclusion_reason="not_aqueous",
            extractor="CL",
            notes="PFAS data are only leaching reductions (F_REDUCED, SI Tables S4-S5) from AFFF soils amended with "
                  "AB-Steam (EN 12457 soil:water 1:10) - no adsorbent-water partitioning. AB properties (Table 1: "
                  "N2/CO2 surface areas, ConAC) would be useful for H1 only with water-only sorption data, which come "
                  "from Sormo et al. 2021 (snowball candidate).")

    # ======================================================== B0089 Wang 2024 (STOTEN) 9 biochars, PFOA
    sid = b.study(study_id="B0089", scope="biochar", doi="10.1016/j.scitotenv.2024.177668", first_author="Wang",
                  year=2024, journal="Science of the Total Environment",
                  title="Mechanistic insights into adsorption-desorption of PFOA on biochars: Effects of biomass "
                        "feedstock and pyrolysis temperature, and implication of hysteresis",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="supplementary",
                  notes="PFOA only. Maple sawdust, corn stalk, peanut shell at 400/600/800 C. Isotherms 20 mL, C0 "
                        "7.5-60 mg/L, doses 0.5 (maple), 1 (corn), 2 g/L (peanut), 25 C, HPLC; solution pH not "
                        "controlled or reported (biochar pH 9.2-12.2). Fits (SI Table S5, 298 K) only for the 800 C "
                        "chars; 400/600 C isotherms only in Fig. 4 near the detection limit - not entered. Freundlich "
                        "'n' in Table S5 is the exponent on Ce (0.18-0.22). Vmic by t-plot only for 800 C chars.")
    t1 = {"M": ("maple sawdust", "wood", .5), "C": ("corn stalk", "crop_residue", 1.0),
          "P": ("peanut shell", "nutshell_husk", 2.0)}
    props = {  # SSA, Smic, Vtot, Vmic, d_avg, ash, pH
        "M400": (10.90, None, .02, None, .99, 2.59, 6.31), "C400": (46.08, None, .05, .01, 1.85, 11.43, 7.09),
        "P400": (38.48, None, .04, .01, 1.56, 6.64, 10.16), "M600": (174.90, None, .26, .07, .92, 3.28, 9.16),
        "C600": (70.52, None, .09, None, 1.59, 11.48, 10.56), "P600": (291.70, None, .35, .08, .92, 2.12, 9.21),
        "M800": (371.60, 245.80, .27, .15, .37, 4.04, 12.18), "C800": (404.10, 229.39, .30, .17, .54, 12.71, 10.28),
        "P800": (554.30, 84.29, .54, .22, .57, 1.79, 10.43)}
    fits = {"M800": ((7.51, .54, .965), (3.42, .22, .970)), "C800": ((13.86, .56, .971), (6.70, .20, .917)),
            "P800": ((16.75, .46, .951), (8.53, .18, .945))}
    for n, (name, (s, smic, vt, vmic, d, ash, ph)) in enumerate(props.items(), start=1):
        fs, fc, dose = t1[name[0]]
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar", feedstock=fs, feedstock_class=fc,
                    pyrolysis_temp_C=float(name[1:]), activation="none", modification_class="none", bet_m2_g=s,
                    v_total_cm3_g=vt, v_micro_cm3_g=vmic, pore_diam_avg_nm=d, ash_wt_pct=ash,
                    frac_pores_lt_2nm=round(vmic / vt, 3) if vmic else None,
                    pore_method="t-plot" if vmic else None,
                    notes=f"Table 1; biochar pH {ph}" + (f"; micropore area {smic} m2/g" if smic else "; micropores N.D./trace"))
        if name in fits:
            (qm, KL, r2L), (KF, nF, r2F) = fits[name]
            eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=25.0,
                        dose_g_L=dose, contact_time_h=72.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=7.5,
                        c0_max=60.0, notes="pH not controlled/reported; isotherm contact time taken as the 72 h "
                        "kinetic plateau (not stated)")
            _iso_pair(b, eid, [("langmuir", (qm, KL), r2L), ("freundlich", (KF, nF), r2F)], 7.5, 60.0, dose, "mg/g",
                      "mg/L", "SI Table S5 (298 K)")

    # ======================================================== B0090 Wu 2026 (Sep. Purif. Technol.) amino-silanised AC
    sid = b.study(study_id="B0090", scope="ac_extension", doi="10.1016/j.seppur.2026.138054", first_author="Wu",
                  year=2026, journal="Separation and Purification Technology",
                  title="Efficient adsorption of perfluorooctanoic acid by aminosilanized biochar: Optimization, "
                        "mechanism, and performance in real dyeing effluent",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="in_paper",
                  notes="Commercial granular bamboo AC (Jurong Baicheng) - called biochar by the authors but a "
                        "commercial activated carbon -> scope ac_extension. AC, HCl-washed AC and APTES-grafted AC. "
                        "Chain-length test (Fig. 5e): PFBA, PFHxA, PFOA, PFBS, PFOS at 250 ng/L, 1 g/L (0.2 g in 200 "
                        "mL), 30 C, digitised. Langmuir qm only approximate in text (100/140/163 mg/g, KL not given) - "
                        "isotherms not entered. Contact time for the 250 ng/L tests not stated (12 h in cyclic tests).")
    names = (("AC", "none", None, 761.72, 609.03), ("AC-HCl", "none", "1 M HCl wash", 688.44, 597.41),
             ("AC-HCl-NH2", "amine_or_quaternary_ammonium", "HCl wash + APTES grafting", 607.02, 527.15))
    fig5e = {"AC": {"PFBA": 60.6, "PFHxA": 62.9, "PFOA": 67.8, "PFBS": 64.8, "PFOS": 71.9},
             "AC-HCl": {"PFBA": 63.6, "PFHxA": 65.8, "PFOA": 76.0, "PFBS": 67.4, "PFOS": 78.9},
             "AC-HCl-NH2": {"PFBA": 70.3, "PFHxA": 72.8, "PFOA": 87.9, "PFBS": 74.1, "PFOS": 89.7}}
    for n, (name, mod, agent, s, smic) in enumerate(names, start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_carbon_ref", commercial=True,
                    feedstock="bamboo", feedstock_class="grass", activation="other",
                    modification_class=mod, modifier_agent=agent, bet_m2_g=s,
                    notes=f"Table 1; t-plot micropore area {smic} m2/g (no pore volumes)")
        for p, r in fig5e[name].items():
            eid = b.exp(sid, aid, p, f"{aid}_250", system="single_solute", matrix="deionized", temp_C=30.0,
                        dose_g_L=1.0, conc_unit="ng/L", c0_min=250.0, c0_max=250.0,
                        notes="pH not adjusted; contact time not stated")
            b.pt(eid, 1, c0=250.0, removal_pct=r, dose_g_L=1.0, value_qualifier="approximate",
                 source="figure_digitized", source_location="Fig. 5e (digitised, bar-edge tops)")
    b.note(sid, "caution", "Fig. 5e PFOA bars agree with Fig. 5a (88/76/67 %). AC-HCl PFOA and AC PFBS bars overlap "
                           "the legend; read from the bar edges below it (+/-1.5 %).")

    # ======================================================== B0091 Xu 2025 (Sep. Purif. Technol.) KOH melaleuca bark
    sid = b.study(study_id="B0091", scope="biochar", doi="10.1016/j.seppur.2025.131626", first_author="Xu", year=2025,
                  journal="Separation and Purification Technology",
                  title="A scalable surface nanoarchitectonics approach for melaleuca bark-derived biochar: Rapid PFOA "
                        "removal and superior supercapacitor performance",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=1, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="supplementary",
                  notes="PFOA only. KOH-activated (bark:KOH 0.5/1/2) 750 C, HCl washed. 10 mg in 100 mL (0.1 g/L), "
                        "C0 25-200 mg/L, 2 h, 25 C, pH0 4.25; pHpzc of MBC1 ~4. Real fluorochemical RO wastewater with "
                        "30 PFAS (SI Table S9): only PFOA removal is stated (53.85 %); others only in the Fig. 7a "
                        "bubble chart - not digitisable. No micropore volumes (SI Table S1: SBET, Vt, Davg).")
    t = {"MBC0.5": (.5, 1618.24, .74, 1.76, (1529.53, .027, .894), (173.04, .400, .921)),
         "MBC1": (1.0, 1956.72, 1.04, 2.07, (1702.12, .039, .943), (179.32, .451, .986)),
         "MBC2": (2.0, 1643.37, .76, 1.82, (1145.89, .020, .969), (73.79, .505, .998))}
    for n, (name, (ratio, s, vt, d, L, F)) in enumerate(t.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_biochar", feedstock="melaleuca bark",
                    feedstock_class="wood", pyrolysis_temp_C=750.0, residence_time_h=1.5, activation="chemical_koh",
                    activation_temp_C=750.0, modification_class="none", bet_m2_g=s, v_total_cm3_g=vt,
                    pore_diam_avg_nm=d, ph_pzc=4.0 if name == "MBC1" else None,
                    notes=f"bark:KOH = 1:{ratio:g} (as 'x' in MBCx); SI Table S1")
        eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=4.25, temp_C=25.0,
                    dose_g_L=.1, contact_time_h=2.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=25.0,
                    c0_max=200.0, notes="pH0 4.25 (kinetic solution; isotherm pH assumed the same)")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 25.0, 200.0, .1, "mg/g", "mg/L",
                  "SI Table S5")
        if name == "MBC1":
            eid = b.exp(sid, aid, "PFOA", f"{aid}_ww", system="mixture", n_pfas_in_mixture=30,
                        matrix="wastewater_effluent", temp_C=25.0, dose_g_L=.1, contact_time_h=2.0,
                        equilibrium_reached=True, conc_unit="ug/L", c0_min=17103.8, c0_max=17103.8,
                        notes="fluorochemical park wastewater after RO (SI Table S9); TFA 2288, PFPrA 414 ug/L etc.")
            b.pt(eid, 1, c0=17103.8, removal_pct=53.85, dose_g_L=.1, value_qualifier="exact", source="text",
                 source_location="Section 3.4 (53.85 %, q 92.11 mg/g - consistent with mass balance)")

    # ======================================================== B0092 Mian 2024 (JHM) acid-washed sludge biochar
    sid = b.study(study_id="B0092", scope="biochar", doi="10.1016/j.jhazmat.2024.135572", first_author="Mian",
                  year=2024, journal="Journal of Hazardous Materials",
                  title="Preparation of low-cost sludge-based highly porous biochar for efficient removal of refractory "
                        "pollutants from agrochemical and pharmaceutical wastewater",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=1, q_controls=0,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="PFOA single point only (Fig. 5c, digitised): 200 mg/L, 0.5 g/L, pH 7.2, room temperature, 96 h "
                        "(as for the other sorbates). ASMS91: sludge 700 C 4 h, 3 M HCl 48 h, 800 C 0.5 h; HAC = "
                        "commercial activated carbon reference. Table S8 '0.675 mmol/g (our work)' for PFOA does not "
                        "match Fig. 5c (43 % -> 0.42 mmol/g) - flagged.")
    a1 = b.ads(sid, 1, name_in_paper="ASMS91", adsorbent_class="pristine_biochar", feedstock="municipal sewage sludge",
               feedstock_class="sewage_sludge", pyrolysis_temp_C=800.0, activation="chemical_acid_wash",
               modification_class="none", bet_m2_g=565.0, v_total_cm3_g=.78, C_wt_pct=30.01, H_wt_pct=1.05,
               N_wt_pct=1.04, O_wt_pct=10.81, notes="SI Tables S2-S3; micropore area 275.8 m2/g (no micropore volume)")
    a2 = b.ads(sid, 2, name_in_paper="HAC", adsorbent_class="activated_carbon_ref", commercial=True,
               feedstock="unknown", feedstock_class="unknown", activation="other", modification_class="none",
               notes="commercial AC; micropore area ~1.8x ASMS91 (text)")
    for aid, r in ((a1, 43.0), (a2, 81.8)):
        eid = b.exp(sid, aid, "PFOA", f"{aid}_200", system="single_solute", matrix="deionized", ph=7.2, temp_C=22.0,
                    dose_g_L=.5, contact_time_h=96.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=200.0,
                    c0_max=200.0, notes="room temperature (22 C assumed)")
        b.pt(eid, 1, c0=200.0, removal_pct=r, dose_g_L=.5, value_qualifier="approximate", source="figure_digitized",
             source_location="Fig. 5c (digitised)")

    # ======================================================== B0093 Wu 2022 (J. Clean. Prod.) Fe/CNT engineered biochars
    sid = b.study(study_id="B0093", scope="biochar", doi="10.1016/j.jclepro.2022.130742", first_author="Wu",
                  year=2022, journal="Journal of Cleaner Production",
                  title="A mechanical investigation of perfluorooctane acid adsorption by engineered biochar",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="PFOA only. Switchgrass, water-oak leaves, biosolids; none / FeCl3-impregnated / CNT-coated "
                        "feedstocks, 600 C 1 h, all 1 M HCl washed. 2.5 mg in 50 mL (0.05 g/L), C0 100-2000 ug/L, pH 5 "
                        "(unbuffered), 30 C, LC-MS/MS. Langmuir (Table 2) in umol units converted to ug/g and L/ug. "
                        "Equilibrium within 1 h; isotherm contact time not stated. BS-Fe and BS-CNT Qm (470/236 "
                        "umol/g) exceed the mass-balance maximum (97 umol/g) and BS-Fe R2 = 0.61 - flagged.")
    t1 = {"SG": ("switchgrass", "grass", {"No": (83.737, 2.104, .129, 14.029, 25.50, 1.35, .023),
                                          "Fe": (83.216, 2.265, .034, 14.280, 162.20, 1.41, .114),
                                          "CNT": (86.335, 2.450, .031, 11.184, 218.01, 1.41, .089)}),
          "WO": ("water oak leaves", "other", {"No": (80.395, 4.227, .031, 15.348, 10.987, 1.41, .018),
                                               "Fe": (82.888, 2.914, .031, 14.158, 109.20, 1.32, .032),
                                               "CNT": (82.374, 3.867, .029, 13.730, 64.77, 1.41, .045)}),
          "BS": ("biosolids", "sewage_sludge", {"No": (59.846, 11.429, .032, 27.666, 111.78, 4.15, .19),
                                                "Fe": (50.386, 9.387, .031, 36.588, 52.30, 4.15, .10),
                                                "CNT": (59.327, 10.804, .029, 26.161, 147.12, 3.96, .24)})}
    lang = {"SG-No": (55.47, 3.05, .87), "SG-Fe": (111.64, 2.05, .95), "SG-CNT": (51.58, 2.15, .96),
            "WO-No": (56.43, 1.05, .53), "WO-Fe": (101.98, 2.35, .71), "WO-CNT": (39.54, 2.57, .96),
            "BS-No": (194.00, 1.15, .97), "BS-Fe": (469.65, 1.63, .61), "BS-CNT": (236.40, .24, .92)}
    mods = {"No": ("none", None, "pristine_biochar"),
            "Fe": ("metal_oxide_fe", "FeCl3.6H2O (180 g/L) impregnation of feedstock", "biochar_composite"),
            "CNT": ("carbon_nanomaterial_composite", "CNT dip-coating of feedstock (0.1 wt% suspension)",
                    "biochar_composite")}
    n = 0
    for fk, (fs, fc, rows) in t1.items():
        for mk, (C, N, H, O, s, hw, pv) in rows.items():
            n += 1
            name = f"{fk}-{mk}"
            mod, agent, cls = mods[mk]
            aid = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, feedstock=fs, feedstock_class=fc,
                        pyrolysis_temp_C=600.0, residence_time_h=1.0, activation="chemical_acid_wash",
                        modification_class=mod, modifier_agent=agent, bet_m2_g=s, v_total_cm3_g=pv,
                        pore_diam_avg_nm=2 * hw, C_wt_pct=C, N_wt_pct=N, H_wt_pct=H, O_wt_pct=O,
                        particle_size_um=150.0, notes="Table 1 (pore diameter = 2 x half pore width)")
            qm, K, r2 = lang[name]
            eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=5.0,
                        temp_C=30.0, dose_g_L=.05, equilibrium_reached=True, conc_unit="ug/L", c0_min=100.0,
                        c0_max=2000.0, notes="HCl/ammonium acetate for pH; contact time not stated (eq. < 1 h)")
            _iso_pair(b, eid, [("langmuir", (qm * UMOL_PFOA_UG, K / UMOL_PFOA_UG), r2)], 100.0, 2000.0, .05,
                      "ug/g", "ug/L", "Table 2 (303.15 K; umol converted)")

    # ======================================================== B0094 Yu 2022 (Sep. Purif. Technol.) - column only
    b.study(study_id="B0094", scope="biochar", doi="10.1016/j.seppur.2022.121957", first_author="Yu", year=2022,
            journal="Separation and Purification Technology", title="Removal of perfluorinated compounds at "
            "environmentally relevant concentrations on non-equivalent dual sites regulated by single-atom-"
            "strengthened biochar", screen_decision=EX, exclusion_reason="column_only", extractor="CL",
            notes="PFOA/PFOS only, tested only in continuous-flow (dynamic) mode at <=1 ug/L; no batch equilibrium "
                  "data.")

    # ======================================================== B0095 Zheng 2026 (JEQ) lime-sludge designer biochar
    sid = b.study(study_id="B0095", scope="biochar", doi="10.1002/jeq2.70195", first_author="Zheng", year=2026,
                  journal="Journal of Environmental Quality",
                  title="Designing biochars for improved sorptive removal of per- and polyfluoroalkyl substances",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="in_paper",
                  notes="PFOA and PFOS (linear/branched) only. Pine sawdust biochar vs sawdust pre-mixed with water-"
                        "treatment lime sludge. 0.01 g in 50 mL (0.2 g/L), 21 C, 24 h, UPLC-MS/MS (EPA 1633); pH not "
                        "reported. Table 1 PFOA isotherms (C0 0.1-5 mg/L) for the 850 C 5 h chars; PFOS isomer fits "
                        "not entered (isomer C0 split not given). SI Table S2 screening (850 C 2 h, PFOA+PFOS 0.25 "
                        "mg/L each) entered as removal (q x dose / C0).")
    t3 = {"BC-850-5h": (850, 5.0, None, 91.81, .67, .72, 5.28, 1.52, 9.67, .004),
          "DBC-850-5h": (850, 5.0, "1:4", 42.73, 1.04, .44, 2.50, 53.29, 224.5, .122),
          "BC-850-2h": (850, 2.0, None, 89.21, .58, .77, 6.99, 2.45, 9.18, .011),
          "DBC-850-2h-1:4": (850, 2.0, "1:4", 43.59, .85, .48, 11.52, 43.56, 169.3, .080),
          "DBC-850-2h-1:20": (850, 2.0, "1:20", None, None, None, None, None, None, None),
          "DBC-850-2h-1:1": (850, 2.0, "1:1", None, None, None, None, None, None, None)}
    aids = {}
    for n, (name, (T, h, ls, C, H, N, O, ash, s, pv)) in enumerate(t3.items(), start=1):
        aids[name] = b.ads(sid, n, name_in_paper=name, adsorbent_class="biochar_composite" if ls else "pristine_biochar",
                           feedstock="pine sawdust", feedstock_class="wood", pyrolysis_temp_C=float(T),
                           residence_time_h=h, activation="none", modification_class="metal_oxide_other" if ls else "none",
                           modifier_agent=f"lime sludge (CaCO3) pre-mixed {ls} LS:biomass" if ls else None,
                           C_wt_pct=C, H_wt_pct=H, N_wt_pct=N, O_wt_pct=O, ash_wt_pct=ash, bet_m2_g=s, v_total_cm3_g=pv,
                           elemental_basis="unknown", notes="SI Table S3" if s else "no characterisation reported")
    aids["CAC"] = b.ads(sid, len(t3) + 1, name_in_paper="Commercial activated carbon", adsorbent_class="activated_carbon_ref",
                        commercial=True, feedstock="unknown", feedstock_class="unknown", activation="other",
                        modification_class="none", bet_m2_g=912.4, v_total_cm3_g=.528, notes="SI Table S3")
    for name, L, F in (("BC-850-5h", (1.63, 2.02, .934), (1.02, .65, .967)),
                       ("DBC-850-5h", (7.52, 3.70, .986), (5.41, .37, .989))):
        eid = b.exp(sid, aids[name], "PFOA", f"{aids[name]}_iso", system="single_solute", matrix="deionized",
                    temp_C=21.0, dose_g_L=.2, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L",
                    c0_min=.1, c0_max=5.0, notes="pH not reported")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], .1, 5.0, .2, "mg/g", "mg/L",
                  "Table 1")
    for name, q in (("BC-850-2h", .119), ("DBC-850-2h-1:20", .476), ("DBC-850-2h-1:4", 1.239),
                    ("DBC-850-2h-1:1", 1.236), ("CAC", 1.230)):
        r = round(q * .2 / .25 * 100, 1)
        v, qual = (98.0, "lower_bound") if r >= 98.0 else (r, "exact")
        eid = b.exp(sid, aids[name], "PFOA", f"{aids[name]}_scr", system="mixture", n_pfas_in_mixture=2,
                    matrix="deionized", temp_C=21.0, dose_g_L=.2, contact_time_h=24.0, equilibrium_reached=True,
                    conc_unit="mg/L", c0_min=.25, c0_max=.25, notes="PFOA + PFOS 0.25 mg/L each; pH not reported")
        b.pt(eid, 1, c0=.25, removal_pct=v, dose_g_L=.2, value_qualifier=qual, source="supplementary",
             source_location=f"SI Table S2 (q = {q} mg/g; removal = q x 0.2 g/L / 0.25 mg/L)")
    b.note(sid, "caution", "SI Table S2: q for the 1:4 and 1:1 designer chars and the AC (1.23-1.24 mg/g) is 98-99 % "
                           "of the 1.25 mg/g maximum - entered as >=98 % removal.")


def extract_b0085(b):
    # ======================================================== B0085 Hu 2027 (Sep. Purif. Technol.) K2FeO4 coconut-shell
    sid = b.study(study_id="B0085", scope="biochar", doi="10.1016/j.seppur.2026.140966", first_author="Hu", year=2027,
                  journal="Separation and Purification Technology",
                  title="Pyrolysis temperature-regulated iron-doped porous graphitized magnetic biochar for efficient "
                        "removal of per- and polyfluoroalkyl substances (PFAS) from water: Structure evolution, "
                        "performance, and mechanisms",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=2, q_replication=2, data_availability="supplementary",
                  notes="Full PDF re-sent 25 Dec 2026. Coconut shell + 0.1 M K2FeO4, one-step pyrolysis 500-1000 C 2 h "
                        "(Fe-MBC-T) vs unmodified CSB-900. 50 mL, 0.02 g/L, 25 C, 24 h, pH0 4.8, LC-MS/MS. PFOA "
                        "isotherms C0 2-20 mg/L (methods; Fig. 3c Ce to ~19 mg/L; SI Table S7 says 2-10) from SI Table "
                        "S6 (Freundlich n -> exponent 1/n). Chain-length test (Fig. 8a; q stated in text) PFOA/PFOS/"
                        "PFBA/PFBS/PFPeA at 10 mg/L each on Fe-MBC-900. Real-water test (Fig. 8b, digitised): 5-PFAS "
                        "mixture at 100 ug/L each in DI, tap, ground, river and lake water - dose not stated, 0.02 "
                        "g/L assumed; water chemistry not reported. Micropore volumes (Table 1) for all five chars.")
    t1 = {  # T, C, H, N, S, O, ash, SBET, Vt, Vmeso, Vmicro, Dp
        "CSB-900": (900, 90.73, 1.50, .73, .21, 5.68, 1.15, 7.53, .0060, .0032, .0028, 3.72),
        "Fe-MBC-500": (500, 61.77, 1.85, 1.66, .30, 29.21, 5.21, 452.45, .297, .145, .152, 2.63),
        "Fe-MBC-700": (700, 69.28, 2.01, 1.49, .20, 19.66, 7.36, 634.55, .397, .172, .225, 2.50),
        "Fe-MBC-900": (900, 74.46, 1.48, 1.41, .20, 11.97, 10.48, 889.78, .551, .232, .319, 2.48),
        "Fe-MBC-1000": (1000, 79.74, 1.39, 1.37, .19, 7.94, 9.37, 730.20, .447, .185, .262, 2.45)}
    s6 = {"CSB-900": ((23.5572, .0860, .9994), (3.2880, 1.7601, .9955)),
          "Fe-MBC-500": ((172.8793, .0911, .9935), (21.0620, 1.7397, .9972)),
          "Fe-MBC-700": ((185.5950, .1356, .9839), (32.5654, 2.0004, .9986)),
          "Fe-MBC-900": ((280.7010, .1433, .9736), (51.7298, 2.0316, .9974)),
          "Fe-MBC-1000": ((202.0721, .1806, .9867), (43.8585, 2.1929, .9961))}
    aids = {}
    for n, (name, (T, C, H, N, S, O, ash, s, vt, vme, vmi, dp)) in enumerate(t1.items(), start=1):
        fe = name != "CSB-900"
        aids[name] = b.ads(sid, n, name_in_paper=name, adsorbent_class="biochar_composite" if fe else "pristine_biochar",
                           feedstock="coconut shell", feedstock_class="nutshell_husk", pyrolysis_temp_C=float(T),
                           residence_time_h=2.0, activation="chemical_koh" if fe else "none",
                           activation_temp_C=float(T) if fe else None,
                           modification_class="metal_oxide_fe" if fe else "none",
                           modifier_agent="K2FeO4 impregnation (0.1 M, 200 mL per 5 g), one-step pyrolysis" if fe else None,
                           bet_m2_g=s, v_total_cm3_g=vt, v_meso_cm3_g=vme, v_micro_cm3_g=vmi, pore_diam_avg_nm=dp,
                           frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="unknown",
                           ph_pzc=3.39 if name == "Fe-MBC-900" else None, C_wt_pct=C, H_wt_pct=H, N_wt_pct=N,
                           S_wt_pct=S, O_wt_pct=O, ash_wt_pct=ash, elemental_basis="unknown",
                           notes="Table 1 (O by difference); K2FeO4 releases KOH in situ (activation coded chemical_koh)"
                           if fe else "Table 1")
        L, F = s6[name]
        eid = b.exp(sid, aids[name], "PFOA", f"{aids[name]}_iso", system="single_solute", matrix="deionized", ph=4.8,
                    temp_C=25.0, dose_g_L=.02, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L",
                    c0_min=2.0, c0_max=20.0, notes="pH0 4.8")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", (F[0], 1.0 / F[1]), F[2])], 2.0, 20.0, .02,
                  "mg/g", "mg/L", "SI Table S6")
    a9 = aids["Fe-MBC-900"]
    for p, q in (("PFOA", 132.64), ("PFOS", 197.27), ("PFBA", 92.36), ("PFBS", 113.16), ("PFPeA", 101.18)):
        eid = b.exp(sid, a9, p, f"{a9}_10", system="single_solute", matrix="deionized", ph=4.8, temp_C=25.0,
                    dose_g_L=.02, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=10.0,
                    c0_max=10.0, notes="pH0 4.8; each PFAS at 10 mg/L")
        b.pt(eid, 1, c0=10.0, ce=round(10.0 - q * .02, 4), qe=q, qe_unit="mg/g", dose_g_L=.02, value_qualifier="exact",
             source="text", source_location="Section 3.5 / Fig. 8a (q stated); Ce by mass balance")
    f8b = {"DI": ("deionized", {"PFOA": 99.8, "PFOS": 99.8, "PFBA": 88.5, "PFBS": 99.8, "PFPeA": 99.8}),
           "tap": ("drinking_water", {"PFOA": 99.8, "PFOS": 99.8, "PFBA": 77.5, "PFBS": 99.8, "PFPeA": 92.7}),
           "groundwater": ("groundwater", {"PFOA": 99.8, "PFOS": 99.8, "PFBA": 82.3, "PFBS": 99.8, "PFPeA": 97.2}),
           "river": ("surface_water", {"PFOA": 99.8, "PFOS": 99.8, "PFBA": 69.3, "PFBS": 93.1, "PFPeA": 83.5}),
           "lake": ("surface_water", {"PFOA": 99.8, "PFOS": 99.8, "PFBA": 73.2, "PFBS": 98.6, "PFPeA": 89.4})}
    for w, (mx, vals) in f8b.items():
        for p, r in vals.items():
            v, qual = _lb(r)
            eid = b.exp(sid, a9, p, f"{a9}_{w}", system="mixture", n_pfas_in_mixture=5, matrix=mx, temp_C=25.0,
                        dose_g_L=.02, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=100.0,
                        c0_max=100.0, notes=f"{w} water; dose not stated (0.02 g/L assumed); water chemistry not given")
            b.pt(eid, 1, c0=100.0, removal_pct=v, dose_g_L=.02, value_qualifier=qual if qual == "lower_bound"
                 else "approximate", source="figure_digitized", source_location="Fig. 8b (digitised; median bar-edge top)")
    b.note(sid, "caution", "Fig. 8b dose not stated; if it differs from 0.02 g/L, log Kd shifts by log(0.02/dose). PFOA "
                           "q at 10 mg/L (132.64 mg/g) matches the Freundlich fit (138 mg/g at Ce 7.35 mg/L).")
