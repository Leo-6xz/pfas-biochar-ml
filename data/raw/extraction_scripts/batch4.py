"""Batch 4: B0023 SI + B0024-B0035 and batch 5: B0036-B0045 (received 24 Dec 2026)."""


def _excl(b, rows):
    for sid, doi, au, yr, jn, ti, why, scope, note in rows:
        b.study(study_id=sid, scope=scope, doi=doi, first_author=au, year=yr, journal=jn, title=ti,
                screen_decision="exclude", exclusion_reason=why, extractor="CL", notes=note)


def extract(b):
    # ======================================================== B0023 Militao 2023 (study row in batch3b) - SI Tables S1, S2, S8, S11
    sid = "B0023"
    common = dict(feedstock="rice straw", feedstock_class="crop_residue", pyrolysis_temp_C=600.0, residence_time_h=0.5,
                  activation="none", adsorbent_class="biochar_composite", modification_class="chitosan_or_biopolymer",
                  modifier_agent="Ca-alginate bead (2 % alginate, 2 % CaCl2), 3 % biochar")
    a_nt = b.ads(sid, 1, name_in_paper="3% NT biochar-alginate beads", bet_m2_g=4.70, v_total_cm3_g=0.056,
                 pore_diam_avg_nm=6.12, C_wt_pct=38.70, H_wt_pct=2.85, N_wt_pct=0.20, O_wt_pct=58.25, ph_pzc=7.05,
                 elemental_basis="unknown", notes="SI Tables S1-S2; values are for the bead (mostly alginate), not the biochar",
                 **common)
    a_dap = b.ads(sid, 2, name_in_paper="3% DAP biochar-alginate beads", bet_m2_g=6.03, v_total_cm3_g=0.064,
                  pore_diam_avg_nm=6.42, C_wt_pct=34.94, H_wt_pct=2.70, N_wt_pct=0.89, O_wt_pct=60.35, ph_pzc=4.37,
                  elemental_basis="unknown", notes="Rice straw pre-treated with 0.1 M diammonium phosphate; SI Tables S1-S2",
                  **common)
    for aid, p, KF, n, r2, rng in ((a_nt, "PFOS", 45.21, 2.13, .99, (5.0, 590.0)), (a_dap, "PFBS", 6.19, 1.27, .99, None)):
        eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=22.0, dose_g_L=1.5,
                    contact_time_h=72.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=100.0, c0_max=2000.0,
                    notes="15 beads (15 mg dry) in 10 mL; pH not controlled")
        b.iso(eid, model="freundlich", freundlich_KF=KF, freundlich_exponent=n, freundlich_convention="n_in_1_over_n",
              KF_q_unit="ug/g", KF_c_unit="ug/L", r2=r2, ce_min=rng[0] if rng else None, ce_max=rng[1] if rng else None,
              source="supplementary",
              source_location="SI Table S8 (PFOS) / S11 (PFBS)" + ("; Ce range implied by fit + mass balance at C0 100-2000"
                                                                   if rng else "; isotherm dose not stated, Ce range unknown"))
    b.note(sid, "caution", "PFBS fit (KF 6.19, n 1.27) implies ~84 % removal at 100 ug/L and 1.5 g/L, but the text reports "
                           "26-39 % - isotherm dose probably differs; keep flagged.")

    # ======================================================== B0025 Steigerwald & Ray 2021
    sid = b.study(study_id="B0025", scope="biochar", doi="10.1016/j.hazl.2021.100025", first_author="Steigerwald", year=2021,
                  journal="J. Hazard. Mater. Lett.", title="Adsorption behavior of perfluorooctanesulfonate (PFOS) onto "
                  "activated spent coffee grounds biochar in synthetic wastewater effluent", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2, q_characterisation=1,
                  q_replication=2, data_availability="in_paper",
                  notes="KOH-activated SCG biochar vs F300 and MCG; PFOS isotherms (5 d, 0.1 g/L, pH 7 HEPES), Fig. 2 table. "
                        "MCG is the same commercial biochar as B0013 (Mountain Crest Gardens).")
    rows = [("SCGKOH", "activated_biochar", "spent coffee grounds", "food_waste", 800.0, "chemical_koh", 858, 81.42, .76, 2.17,
             12.23, 3.9, 1.581, .414, .988, 3400.0),
            ("F300", "activated_carbon_ref", "bituminous coal (Calgon F300)", "other", None, "other", 1060, 87.372, .172, .722,
             4.592, 6.8, 9.434, .228, .992, 2400.0),
            ("MCG", "pristine_biochar", "Mountain Crest Gardens biochar (pine)", "wood", None, "none", 801, 81.33, 1.21, None,
             12.82, 5.0, 2.272, .439, .998, 2200.0)]
    for n, (nm, cls, feed, fc, T, act, ssa, C, H, N, O, ash, KF, inv, r2, cmax) in enumerate(rows, start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, commercial=nm != "SCGKOH", feedstock=feed,
                    feedstock_class=fc, pyrolysis_temp_C=T, activation=act, modification_class="none", bet_m2_g=ssa,
                    C_wt_pct=C, H_wt_pct=H, N_wt_pct=N, O_wt_pct=O, ash_wt_pct=ash, elemental_basis="unknown",
                    particle_size_um=446.0, notes="Table 1 (elemental analysis on wet-mass basis); 297-595 um" + ("; SCG400 + KOH (1:1) at 800 C, 30 min"
                                                                           if nm == "SCGKOH" else ""))
        eid = b.exp(sid, aid, "PFOS", f"{aid}_iso", system="single_solute", matrix="synthetic_background", ph=7.0,
                    temp_C=22.0, dose_g_L=0.1, contact_time_h=120.0, equilibrium_reached=True, conc_unit="ug/L",
                    c0_min=2.0, c0_max=8900.0, notes="HEPES buffer; C0 2-8900 ug/L")
        b.iso(eid, model="freundlich", freundlich_KF=KF, freundlich_exponent=inv, freundlich_convention="exponent_on_Ce",
              KF_q_unit="mg/g", KF_c_unit="ug/L", r2=r2, ce_min=1.0, ce_max=cmax, source="figure_digitized",
              source_location="Fig. 2 table (KF in mg/g per (ug/L)^1/n, checked against plotted points); Ce range from Fig. 2")
    b.note(sid, "to_digitise", "Fig. 3: Ca2+ 26 mg/L, Mg2+ 12 mg/L and EfOM effects on PFOS removal (SCGKOH).")

    # ======================================================== B0026 Yea 2022 (PANI-decorated activated biochar)
    sid = b.study(study_id="B0026", scope="biochar", doi="10.1016/j.cej.2021.132837", first_author="Yea", year=2022,
                  journal="Chemical Engineering Journal", title="Selective sequestration of perfluorinated compounds using "
                  "polyaniline decorated activated biochar", screen_decision="include", extractor="CL",
                  data_availability="supplementary",
                  notes="Bamboo biochar 500 C, H2SO4/HNO3-oxidised (AB) + polyaniline (AB@75%PANI); PFOA/PFOS/PFHxS 0-100 mg/L, "
                        "0.12 g/L, pH 3, 12 h, UPW/surface water/WW effluent. Only Langmuir qm in text; SI Table S5 (KL, KF, n) "
                        "was an embedded object missing from the supplied docx. No Kd rows until Fig. 8 is digitised or S5 obtained.")
    b.ads(sid, 1, name_in_paper="AB", adsorbent_class="modified_biochar", feedstock="bamboo", feedstock_class="grass",
          pyrolysis_temp_C=500.0, residence_time_h=1.5, activation="other", modification_class="oxidation", bet_m2_g=2.056,
          v_total_cm3_g=0.005, pore_diam_avg_nm=3.638, notes="Table 1; H2SO4:HNO3 (3:1) oxidation at 80 C")
    b.ads(sid, 2, name_in_paper="AB@75%PANI", adsorbent_class="biochar_composite", feedstock="bamboo",
          feedstock_class="grass", pyrolysis_temp_C=500.0, residence_time_h=1.5, activation="other",
          modification_class="cationic_polymer", modifier_agent="polyaniline (in situ APS polymerisation)", bet_m2_g=8.481,
          v_total_cm3_g=0.053, pore_diam_avg_nm=3.649, notes="Table 1; qm (UPW) PFOA 264.6, PFOS 349.5, PFHxS 327.6 mg/g")
    b.note(sid, "request_data", "Ask authors / re-download SI for Table S5 (Langmuir KL, Freundlich KF/n by matrix).")

    # ======================================================== B0028 Patel 2023 (biosolids biochar, CNM-coated)
    sid = b.study(study_id="B0028", scope="biochar", doi="10.1016/j.wasman.2023.01.033", first_author="Patel", year=2023,
                  journal="Waste Management", title="Production of H2 and CNM from biogas decomposition using biosolids-"
                  "derived biochar and the application of the CNM-coated biochar for PFAS adsorption",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=0, data_availability="in_paper",
                  notes="Trade wastewater (PFOS 310, PFOA 25, PFHxS 140 ug/L), 1 g in 50 mL (20 g/L), 48 h; Table 3 Ce. "
                        "Ilmenite-only sorbent not entered.")
    ads = [("Biochar", "pristine_biochar", "none", None, 91.0, .028),
           ("CVD-Biochar", "modified_biochar", "carbon_nanomaterial_composite", "CNM from biogas CVD at 900 C, 6 h", 40.0, .056),
           ("CVD-Biochar-Ilmenite", "biochar_composite", "carbon_nanomaterial_composite",
            "CNM from biogas CVD on biochar + ilmenite (FeTiO3)", 34.0, .018),
           ("GAC", "activated_carbon_ref", "none", None, 1000.0, .354)]
    ce = {"Biochar": (38, 9.7, 50), "CVD-Biochar": (17, 7.3, 39), "CVD-Biochar-Ilmenite": (43, 14, 97), "GAC": (.52, .07, .18)}
    for n, (nm, cls, mod, agent, ssa, vmu) in enumerate(ads, start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, commercial=nm == "GAC",
                    feedstock="biosolids" if nm != "GAC" else "unknown",
                    feedstock_class="sewage_sludge" if nm != "GAC" else "unknown",
                    pyrolysis_temp_C=700.0 if nm != "GAC" else None, residence_time_h=3.0 if nm != "GAC" else None,
                    activation="none" if nm != "GAC" else "other", modification_class=mod, modifier_agent=agent,
                    bet_m2_g=ssa, v_micro_cm3_g=vmu, notes="SI Table S2")
        for p, c0, c in zip(("PFOS", "PFOA", "PFHxS"), (310.0, 25.0, 140.0), ce[nm]):
            eid = b.exp(sid, aid, p, f"{aid}_WW", system="mixture", n_pfas_in_mixture=3, matrix="wastewater_effluent",
                        temp_C=22.0, dose_g_L=20.0, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L",
                        notes="Trade wastewater (South East Water); pH not reported")
            b.pt(eid, 0, c0=c0, ce=float(c), value_qualifier="exact", source="table", source_location="Table 3")

    # ======================================================== B0035 Chen 2011 (maize/willow chars)
    sid = b.study(study_id="B0035", scope="biochar", doi="10.1016/j.chemosphere.2011.04.018", first_author="Chen", year=2011,
                  journal="Chemosphere", title="A comparative study on sorption of perfluorooctane sulfonate (PFOS) by chars, "
                  "ash and carbon nanotubes", screen_decision="include", extractor="CL", q_equilibrium_verified=2,
                  q_analytical=2, q_controls=2, q_characterisation=1, q_replication=2, data_availability="in_paper",
                  notes="PFOS on maize-straw and willow chars (400 C) and maize ash; 3 mM phosphate pH 7, 25 C, chars 16 d. "
                        "Table 5 log Kd at Ce 1/10/50 mg/L entered as points; Table 4 Freundlich KF gives log Kd(1 mg/L) 3.72 vs "
                        "3.34 in Table 5 for W400 - internal inconsistency, Table 5 used. CNTs not entered (not char).")
    t5 = {"W400": (3.34, 3.12, 2.81), "M400": (3.38, 3.23, 3.06), "MA": (3.46, 3.65, 3.75)}
    t1 = {"W400": ("willow sawdust", "wood", 73.1, 4.46, .486, 7.21, 2.3, "pristine_biochar"),
          "M400": ("maize straw", "crop_residue", 66.6, 4.09, 1.68, 11.6, 2.2, "pristine_biochar"),
          "MA": ("maize straw (ash, open burning)", "crop_residue", 11.2, 3.76, 1.32, 38.3, 10.5, "other_ref")}
    for n, (nm, (feed, fc, C, H, N, ssa, pzc, cls)) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, feedstock=feed, feedstock_class=fc,
                    pyrolysis_temp_C=400.0 if nm != "MA" else None, residence_time_h=2.0 if nm != "MA" else None,
                    activation="none", modification_class="none", bet_m2_g=ssa, ph_pzc=pzc, C_wt_pct=C, H_wt_pct=H,
                    N_wt_pct=N, elemental_basis="unknown",
                    notes="Table 1" + ("; ash, micropore area 12.1 m2/g; kept as other_ref (excluded by biochar scope)"
                                       if nm == "MA" else ""))
        eid = b.exp(sid, aid, "PFOS", f"{aid}_iso", system="single_solute", matrix="synthetic_background", ph=7.0,
                    temp_C=25.0, dose_g_L=None, contact_time_h=384.0 if nm != "MA" else 48.0, equilibrium_reached=True,
                    conc_unit="mg/L", c0_min=1.0, c0_max=500.0, notes="3 mM phosphate buffer; 5-30 mg in 25 mL")
        for k, (c, lk) in enumerate(zip((1.0, 10.0, 50.0), t5[nm])):
            b.pt(eid, k, ce=c, qe=10 ** lk * c / 1000.0, qe_unit="mg/g", value_qualifier="exact", source="table",
                 source_location="Table 5 log Kd at fixed Ce (q back-calculated = Kd*Ce)")

    # ======================================================== B0038 Kabiri 2023 - include, figure-only
    b.study(study_id="B0038", scope="biochar", doi="10.1016/j.scitotenv.2023.162653", first_author="Kabiri", year=2023,
            journal="Science of the Total Environment", title="Physical and chemical properties of carbon-based sorbents that "
            "affect the removal of per- and polyfluoroalkyl substances from solution and soil", screen_decision="include",
            extractor="CL", data_availability="in_paper",
            notes="28 sorbents incl. 4 biochars (wheat chaff, eucalyptus; 450 C; BET 1-2 m2/g) in AFFF-spiked 0.1 M CaCl2; "
                  "Kd per PFAS in figures only. 'PZC 2' is a convention for 'negative at all pH', not a measured pHpzc. To digitise.")

    # ======================================================== AC-only (ac_extension) with tabulated Freundlich
    sid = b.study(study_id="B0044", scope="ac_extension", doi="10.1016/j.scitotenv.2021.148821", first_author="Cantoni",
                  year=2021, journal="Science of the Total Environment", title="Perfluoroalkyl substances (PFAS) adsorption "
                  "in drinking water by granular activated carbon: Influence of activated carbon and PFAS characteristics",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="in_paper",
                  notes="4 GACs (virgin/reactivated coconut and bituminous), 8 PFAS at 1 ug/L each in tap water (DOC 5 mg/L); "
                        "Table 3 Freundlich. PFBA fits have 1/n 2.6-11 and are rejected by the fit-plausibility rule.")
    t3 = {"vc-AC": ([2.44e-32, .01, .60, .87, 2.09, 1.74, 2.20, 2.43], [11.01, .94, .54, .43, .30, .45, .33, .23],
                    [.82, .96, .92, .94, .99, .98, .97, .94], "coconut", 1001.9, "virgin"),
          "vb-AC": ([3.12e-7, .82, 2.21, 2.3, 4.43, 4.91, 5.40, 5.95], [2.55, .44, .41, .41, .32, .40, .28, .27],
                    [.94, .97, .92, .97, .94, .95, .92, .86], "bituminous coal", 992.4, "virgin"),
          "rc-AC": ([3.13e-17, .05, 1.16, 1.7, 2.86, 2.14, 3.43, 3.66], [5.95, .77, .48, .36, .31, .48, .29, .18],
                    [.84, .93, .93, .85, .95, .99, .97, .93], "coconut", 839.7, "reactivated"),
          "rb-AC": ([2.07e-9, .62, 1.90, 2.06, 3.02, 3.13, 4.02, 4.48], [3.30, .45, .41, .35, .34, .44, .31, .21],
                    [.95, .98, .95, .83, .97, .98, .94, .85], "bituminous coal", 897.3, "reactivated")}
    order = ["PFBA", "PFPeA", "PFBS", "PFHxA", "PFHpA", "PFHxS", "PFOA", "PFOS"]
    for n, (nm, (kf, inv, r2, feed, ssa, state)) in enumerate(t3.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class="activated_carbon_ref", commercial=True, feedstock=feed,
                    feedstock_class="nutshell_husk" if feed == "coconut" else "other", activation="other",
                    modification_class="none", bet_m2_g=ssa, notes=f"Table 1; {state}")
        for p, k_, i_, r_ in zip(order, kf, inv, r2):
            eid = b.exp(sid, aid, p, f"{aid}_tap", system="mixture", n_pfas_in_mixture=8, matrix="drinking_water", ph=7.5,
                        doc_mg_L=5.0, dom_type="natural", conc_unit="ng/L", c0_min=1000.0, c0_max=1000.0,
                        equilibrium_reached=True, notes="Tap water; 6 dose levels; dose range not tabulated")
            b.iso(eid, model="freundlich", freundlich_KF=k_, freundlich_exponent=i_, freundlich_convention="exponent_on_Ce",
                  KF_q_unit="ug/g", KF_c_unit="ng/L", r2=r_, ce_max=1000.0, source="table",
                  source_location="Table 3 (KF in (ng/mg)(ng/L)^-1/n); Ce <= C0 = 1000 ng/L, lower bound not reported")

    sid = b.study(study_id="B0045", scope="ac_extension", doi="10.1016/j.hazadv.2023.100311", first_author="Sun", year=2023,
                  journal="J. Hazard. Mater. Adv.", title="Sorptive removal of per- and polyfluoroalkyl substances (PFAS) in "
                  "organic-free water, surface water, and landfill leachate and thermal reactivation of spent sorbents",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=2,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="5 GACs, 10 PFAS in 1 mM NaHCO3, 4 d. Table 3 Freundlich; KF printed as (umol/kg)(umol/L)^-n but "
                        "Cs was computed in umol/g and only umol/g gives plausible GAC Kd -> entered as umol/g (assumption). "
                        "Surface water / leachate panels (Fig. 2) not entered.")
    gac = {"HD4000": ("lignite coal", 650), "ACX": ("coconut shell", 1056), "CN400": ("bituminous coal", 963),
           "F400": ("bituminous coal", 1035), "F200": ("bituminous coal", 840)}
    aids = {}
    for n, (nm, (feed, ssa)) in enumerate(gac.items(), start=1):
        aids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class="activated_carbon_ref", commercial=True, feedstock=feed,
                         feedstock_class="nutshell_husk" if "coconut" in feed else "other", activation="other",
                         modification_class="none", bet_m2_g=float(ssa), notes="Table 2 (literature values)")
    t3b = {"PFBA": [("HD4000", 7.9, .32, .95), ("ACX", 3.3, .97, .86), ("CN400", 7.8, .61, .81), ("F400", 12, .64, .97)],
           "PFPeA": [("HD4000", 5.5, .32, .98), ("ACX", 6.0, .48, .90), ("CN400", 8.5, .36, .99), ("F400", 12, .51, .99)],
           "PFHpA": [("HD4000", 17, .30, .99), ("ACX", 25, .34, .98), ("CN400", 30, .25, .97), ("F400", 34, .25, .94), ("F200", 20, .13, .79)],
           "PFOA": [("HD4000", 18, .32, .97), ("ACX", 29, .29, .97), ("CN400", 34, .28, .92), ("F400", 34, .25, .93), ("F200", 42, .23, .92)],
           "PFDA": [("HD4000", 18, .51, .95), ("ACX", 41, .22, .74), ("CN400", 38, .52, .95), ("F400", 52, .26, .88)],
           "PFNA": [("HD4000", 24, .36, .99), ("ACX", 48, .22, .96), ("CN400", 59, .25, .95), ("F400", 53, .23, .96)],
           "PFBS": [("HD4000", 9.4, .22, .97), ("ACX", 12, .26, .93), ("CN400", 17, .27, .99), ("F400", 22, .27, .98), ("F200", 12, .23, .99)],
           "PFHxS": [("HD4000", 19, .25, .991), ("ACX", 29, .22, .99), ("CN400", 34, .22, .97), ("F400", 34, .20, .96), ("F200", 23, .25, .97)],
           "PFOS": [("HD4000", 33, .33, .97), ("ACX", 36, .23, .84), ("CN400", 72, .31, .94), ("F400", 54, .25, .98), ("F200", 30, .21, .71)],
           "HFPO-DA": [("HD4000", 9.4, .22, .97), ("ACX", 11, .27, .91), ("CN400", 17, .27, .98), ("F400", 21, .29, .98), ("F200", 8.7, .19, .95)]}
    for p, rows in t3b.items():
        for nm, KF, ex, r2 in rows:
            eid = b.exp(sid, aids[nm], p, f"{aids[nm]}_OFW", system="mixture", matrix="synthetic_background", ph=8.3,
                        na_mM=1.0, conc_unit="umol/L", c0_min=15.0, c0_max=40.0, contact_time_h=96.0,
                        equilibrium_reached=True, notes="1 mM NaHCO3 (pH assumed ~8.3); 0.01-0.5 g in 25 mL")
            b.iso(eid, model="freundlich", freundlich_KF=float(KF), freundlich_exponent=ex,
                  freundlich_convention="exponent_on_Ce", KF_q_unit="umol/g", KF_c_unit="umol/L", r2=r2, source="table",
                  source_location="Table 3; Ce range not reported")

    # ======================================================== excluded (batch 4 + 5)
    _excl(b, [
        ("B0024", "10.1016/j.envres.2022.114004", "Saawarn", 2022, "Environmental Research",
         "Sources, occurrence, and treatment techniques of PFAS in aqueous matrices: A comprehensive review", "review",
         "secondary_source", "Review."),
        ("B0027", "", "Patel", 2026, "Environ. Sci.: Water Res. Technol.",
         "Thermal treatment options for biosolids management: a critical review", "review", "secondary_source", "Review."),
        ("B0029", "10.1016/j.wroa.2023.100167", "Zhao", 2023, "Water Research X",
         "Sewage sludge derived biochar for environmental improvement: Advances, challenges, and solutions", "review",
         "secondary_source", "Review."),
        ("B0030", "10.1016/j.cej.2022.137953", "Fu", 2022, "Chemical Engineering Journal",
         "Peroxymonosulfate activation by iron self-doped sludge-derived biochar for degradation of PFOA", "other", "biochar",
         "Degradation (PMS) study; adsorption-only removal ~10 % of PFOA reported without isotherm conditions."),
        ("B0031", "10.3390/pr11010111", "Navarathna", 2023, "Processes",
         "Adsorption of Phosphates onto Mg/Al-Oxide/Hydroxide/Sulfate-Impregnated Douglas Fir Biochar", "other", "biochar",
         "Phosphate, not PFAS."),
        ("B0032", "10.1016/j.jhazmat.2019.03.162", "Wang", 2019, "Journal of Hazardous Materials",
         "Biochar-supported nZVI (nZVI/BC) for contaminant removal from soil and water: A critical review", "review",
         "secondary_source", "Review."),
        ("B0033", "10.3389/fchem.2021.814647", "Sun", 2022, "Frontiers in Chemistry",
         "Adsorption of Sulfonamides in Aqueous Solution on Reusable Coconut-Shell Biochar", "other", "biochar",
         "Sulfonamides, not PFAS."),
        ("B0034", "10.1016/j.chemosphere.2021.131622", "Vo", 2022, "Chemosphere",
         "Biochar sorption of PFASs in AFFF-impacted groundwater: Effects of PFASs properties and groundwater chemistry",
         "column_only", "biochar",
         "RSSCT column only. SI Table S3 gives column-equilibrium log Kd for 19 PFAS in 5 waters - strong short-chain "
         "candidate if the protocol admits column-derived Kd (sensitivity analysis)."),
        ("B0036", "10.3390/toxics11010047", "Tan", 2023, "Toxics",
         "Adsorption behaviors of legacy and emerging PFASs on various anion-exchange resins", "other", "biochar",
         "Ion-exchange resins only."),
        ("B0037", "10.1016/j.chemosphere.2024.142088", "Behnami", 2024, "Chemosphere",
         "Treatment of aqueous PFAS: A review of biochar adsorbent preparation methods", "review", "secondary_source",
         "Review - mine its tables for snowball leads."),
        ("B0039", "10.1016/j.jaap.2022.105769", "Colomba", 2022, "J. Anal. Appl. Pyrolysis",
         "Model for the physical activation of biochar to activated carbon", "other", "biochar", "No PFAS data."),
        ("B0040", "10.1016/j.watres.2015.12.039", "Zaggia", 2016, "Water Research",
         "Use of strong anion exchange resins for the removal of perfluoroalkylated substances", "other", "biochar",
         "Ion-exchange resins only."),
        ("B0041", "10.1016/j.jhazmat.2021.127603", "Zoroufchi Benis", 2022, "Journal of Hazardous Materials",
         "Selenium removal from water using adsorbents: A critical review", "review", "secondary_source",
         "Review; selenium."),
        ("B0042", "10.1016/j.envres.2024.119893", "Zoroufchi Benis", 2024, "Environmental Research",
         "Transforming drinking water treatment residuals into efficient adsorbents: A review", "review",
         "secondary_source", "Review."),
        ("B0043", "10.1016/j.cej.2021.129070", "Saeidi", 2021, "Chemical Engineering Journal",
         "Controlling adsorption of perfluoroalkyl acids on activated carbon felt by means of electrical potentials",
         "other", "ac_extension", "Activated carbon felt under applied potential; not biochar, not open-circuit equilibrium."),
    ])
