"""Batch 3b: B0012-B0023 (received 24 Dec 2026, second batch)."""

# ---------------------------------------------------------------- B0012 Krebsbach et al. 2023 Chemosphere
KB_T1 = {  # name: (T, pH, SSA, PV, PD, C, H, N, S, removal %, IEP read from Fig. 2)
    "Corn 500": (500, 6.82, 56.7, .117, 9.18, 83.2, 3.02, 1.00, .04, 69.5, 3.4),
    "Corn 700": (700, 6.78, 112, .119, 4.00, 86.7, 1.83, .81, .03, 78.5, 1.9),
    "Corn 900": (900, 6.85, 33.6, .070, 33.5, 86.0, 1.36, .72, .07, 41, 2.2),
    "Douglas fir 500": (500, 5.91, 163, .122, 2.70, 84.4, 2.99, .07, .02, 85, 2.6),
    "Douglas fir 700": (700, 6.00, 453, .107, 12.8, 91.3, 1.98, .13, .01, 70, 2.6),
    "Douglas fir 900": (900, 6.09, 410, .124, 10.7, 95.6, .98, .31, .06, 96.5, 4.0),
    "Eucalyptus 500": (500, 6.16, 379, .117, 8.35, 86.6, 2.94, .10, .01, 54, 2.2),
    "Eucalyptus 700": (700, 6.70, 134, .090, 7.83, 90.7, 1.55, .19, .02, 83, 2.2),
    "Eucalyptus 900": (900, 6.61, 429, .099, 12.0, 84.3, 2.63, .17, .02, 88.5, 2.2),
    "Poplar 500": (500, 6.47, 292, .238, 2.59, 88.3, 3.09, .09, .02, 53, 2.2),
    "Poplar 700": (700, 6.51, 393, .129, 14.6, 87.6, 1.79, .14, .02, 51.5, 1.9),
    "Poplar 900": (900, 6.72, 60.9, .073, 8.02, 83.8, 2.68, 1.26, .07, 98, 2.2),
    "Switchgrass 500": (500, 7.03, 121, .087, 16.6, 83.2, 2.59, 1.07, .09, 59, 3.2),
    "Switchgrass 700": (700, 7.02, 232, .099, 18.8, 74.1, 1.53, .72, .06, 65.5, 3.0),
    "Switchgrass 900": (900, 5.92, 60.9, .082, 22.7, 77.9, 1.25, .75, .07, 54.5, 2.2),
    "Commercial": (1000, 8.60, 471, .184, 8.94, 83.0, 1.71, .27, .17, 99.2, 2.0),
}
KB_FEED = {"Corn": ("corn", "crop_residue"), "Douglas": ("Douglas fir", "wood"), "Eucalyptus": ("eucalyptus", "wood"),
           "Poplar": ("poplar", "wood"), "Switchgrass": ("switchgrass", "grass"),
           "Commercial": ("softwood-dominated (Oregon Biochar Solutions)", "wood")}

# ---------------------------------------------------------------- B0013 Xiao et al. 2017 ES&T
XI_ADS = {"MCG": ("pristine_biochar", "Mountain Crest Gardens biochar (gasified pine wood)", 1100, 351, .310, .400),
          "PN150": ("pristine_biochar", "pine needle", 150, 42.3, .039, None),
          "PN250": ("pristine_biochar", "pine needle", 250, 0.964, .013, None),
          "PN350": ("pristine_biochar", "pine needle", 350, 34.3, .042, None),
          "PN500": ("pristine_biochar", "pine needle", 500, 18.2, .011, None),
          "PN700": ("pristine_biochar", "pine needle", 700, 37.3, .048, None),
          "F300": ("activated_carbon_ref", "Calgon Filtrasorb 300 (coal, re-agglomerated)", None, 997, .623, .458)}
# Fig. 1: log cw (ng/L) after 5 d, 0.1 g/L; control PFOA 4.04, PFOS 4.34
XI_FIG1 = {"MCG": (3.42, 2.42), "PN150": (4.01, 4.31), "PN250": (4.03, 4.37), "PN350": (4.01, 4.34),
           "PN500": (4.04, 4.35), "PN700": (4.01, 4.37)}
XI_C0 = {"PFPeA": 5.2, "PFHxA": 7.6, "PFHpA": 1.5, "PFOA": 10.7, "PFBS": 1.8, "PFPeS": None, "PFHxS": 21.0,
         "PFHpS": 1.7, "PFOS": 33.1}  # ug/L, Table S2
XI_KDEQ = {"PFPeA": 4.29, "PFHxA": 4.18, "PFHpA": 4.49, "PFOA": 5.25, "PFBS": 4.69, "PFPeS": 4.64, "PFHxS": 5.28,
           "PFHpS": 5.79, "PFOS": 5.95}  # Table S6 log Kd,eq (L/kg), F300
XI_GW = dict(matrix="afff_impacted", ph=7.5, ca_mM=35.5 / 40.08, na_mM=21.5 / 22.99 + 200 / 65.01, mg_mM=8.0 / 24.31,
             k_mM=1.8 / 39.10, cl_mM=31.7 / 35.45, so4_mM=15.9 / 96.06, doc_mg_L=46.0, dom_type="natural")


def extract(b):
    # ======================================================== B0012
    sid = b.study(study_id="B0012", scope="biochar", doi="10.1016/j.chemosphere.2023.138661", first_author="Krebsbach",
                  year=2023, journal="Chemosphere", title="Mechanistic understanding of perfluorooctane sulfonate (PFOS) "
                  "sorption by biochars", screen_decision="include", extractor="CL", q_equilibrium_verified=1,
                  q_analytical=2, q_controls=1, q_characterisation=2, q_replication=2, data_availability="in_paper",
                  notes="16 biochars (5 feedstocks x 500/700/900 C + commercial), PFOS 500 ug/L, 0.1 g/L, 1 mM NaCl, 48 h "
                        "(Fig. 4 bars, read by eye). Douglas fir 900 and Commercial are the same materials as S007.")
    for n, (name, (T, pH, ssa, pv, pd_, C, H, N, S, rem, iep)) in enumerate(KB_T1.items(), start=1):
        feed, fc = KB_FEED[name.split()[0]]
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar", commercial=name == "Commercial",
                    feedstock=feed, feedstock_class=fc, pyrolysis_temp_C=float(T), activation="none",
                    modification_class="none", bet_m2_g=ssa, v_total_cm3_g=pv, pore_diam_avg_nm=pd_, pore_method="BJH",
                    ph_pzc=iep, C_wt_pct=C, H_wt_pct=H, N_wt_pct=N, S_wt_pct=S, elemental_basis="unknown",
                    notes=f"Table 1; biochar pH {pH}. ph_pzc = isoelectric point read from zeta-pH curves (Fig. 2), "
                          "approximate. Ball-milled." + (" Same material as S007_A1." if name == "Douglas fir 900" else
                                                         " Same material as S007_A2." if name == "Commercial" else ""))
        eid = b.exp(sid, aid, "PFOS", f"{aid}_NaCl1", system="single_solute", matrix="synthetic_background",
                    na_mM=1.0, cl_mM=1.0, doc_mg_L=0.0, dom_type="none", temp_C=22.0, dose_g_L=0.1,
                    contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L",
                    notes="pH not reported (biochar suspensions pH 5.9-8.6)")
        b.pt(eid, 0, c0=500.0, removal_pct=rem, value_qualifier="approximate", source="figure_digitized",
             source_location="Fig. 4, read by eye")
    b.note(sid, "duplicate_material", "DF900 and Commercial overlap with S007; give them a shared adsorbent_uid before "
                                      "grouped CV by adsorbent.")

    # ======================================================== B0013
    sid = b.study(study_id="B0013", scope="biochar", doi="10.1021/acs.est.7b00970", first_author="Xiao", year=2017,
                  journal="Environmental Science & Technology", title="Sorption of Poly- and Perfluoroalkyl Substances "
                  "(PFASs) Relevant to Aqueous Film-Forming Foam (AFFF)-Impacted Groundwater by Biochars and Activated "
                  "Carbon", screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2,
                  q_controls=1, q_characterisation=1, q_replication=2, data_availability="supplementary",
                  notes="AFFF-impacted groundwater (DOC 46 mg/L). Biochars only screened at 5 d (Fig. 1, PFOA/PFOS) -> "
                        "not equilibrium. Equilibrium Kd (kinetic-model fit) for F300 GAC only (Table S6) -> ac_extension "
                        "rows inside a biochar-scope study.")
    aid = {}
    for n, (k, (cls, feed, T, ssa, vt, vmu)) in enumerate(XI_ADS.items(), start=1):
        aid[k] = b.ads(sid, n, name_in_paper=k, adsorbent_class=cls, commercial=k in ("MCG", "F300"), feedstock=feed,
                       feedstock_class="wood" if k == "MCG" else "other" if k == "F300" else "grass",
                       pyrolysis_temp_C=T, activation="none" if cls != "activated_carbon_ref" else "other",
                       modification_class="none", bet_m2_g=ssa, v_total_cm3_g=vt, v_micro_cm3_g=vmu,
                       notes="Table S1" + ("; pine needle feedstock_class set to 'grass' (no needle class) - revisit"
                                           if k.startswith("PN") else "") +
                             ("; Vmicro > Vtot as printed (0.400 vs 0.310)" if k == "MCG" else ""))
    base = dict(system="mixture", n_pfas_in_mixture=9, temp_C=22.0, dose_g_L=0.1, conc_unit="ng/L", **XI_GW)
    for k, (lpfoa, lpfos) in XI_FIG1.items():
        for p, lc, c0 in (("PFOA", lpfoa, 10 ** 4.04), ("PFOS", lpfos, 10 ** 4.34)):
            eid = b.exp(sid, aid[k], p, f"{aid[k]}_GW_5d", contact_time_h=120.0, equilibrium_reached=False, **base,
                        notes="5-d screening in AFFF groundwater + 200 mg/L NaN3; not at equilibrium")
            ce = 10 ** lc
            b.pt(eid, 0, c0=c0, ce=min(ce, c0), value_qualifier="approximate" if k == "MCG" else "upper_bound",
                 source="figure_digitized", source_location="Fig. 1 (log cw), read by eye",
                 notes=None if k == "MCG" else "no measurable removal")
    for p, lk in XI_KDEQ.items():
        c0 = XI_C0[p]
        if c0 is None:
            continue
        eid = b.exp(sid, aid["F300"], p, f"{aid['F300']}_GW_eq", contact_time_h=30 * 24.0, equilibrium_reached=True,
                    **{**base, "conc_unit": "ug/L"}, notes="Equilibrium log Kd from intraparticle-diffusion model fit")
        ce = c0 / (1 + 10 ** lk * 1e-4)
        b.iso(eid, model="linear", linear_Kd_L_kg=10 ** lk, KF_q_unit="ug/g", KF_c_unit="ug/L", ce_min=ce, ce_max=ce,
              source="supplementary", source_location="Table S6 log[Kd,eq]; Ce back-calculated from Table S2 C0")
    b.note(sid, "excluded", "PFBA/PFPrS and precursors: F300 20-d Kd (Table S7) not entered (kinetic, not equilibrium).")

    # ======================================================== B0014 Guo 2017
    sid = b.study(study_id="B0014", scope="biochar", doi="10.1016/j.jtice.2017.06.013", first_author="Guo", year=2017,
                  journal="J. Taiwan Inst. Chem. Eng.", title="Adsorption of perfluorooctane sulfonate (PFOS) on corn "
                  "straw-derived biochar prepared at different pyrolytic temperatures", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=0, q_characterisation=1,
                  q_replication=0, data_availability="in_paper",
                  notes="Freundlich/Langmuir for PFOS on 4 corn-straw biochars (Table 2); 0.01 M CaCl2. Mass balance "
                        "inconsistent: kinetic qe 49-60 mg/g exceeds the maximum possible 50 mg/g (C0 10 mg/L, 0.2 g/L).")
    for n, (T, ash, C, H, N, ssa, pv, KF, inv_n, r2) in enumerate(
            [(250, 4.87, 51.14, 4.81, 1.57, 2.50, .013, 58.61, .83, .933), (400, 6.31, 64.61, 3.66, 2.08, 3.75, .017, 68.99, .82, .940),
             (550, 8.34, 68.53, 2.64, 2.42, 41.10, .043, 83.14, .81, .970), (700, 10.04, 70.22, 1.77, 1.55, 297.58, .199, 97.82, .79, .950)],
            start=1):
        aid = b.ads(sid, n, name_in_paper=f"BC{T}", adsorbent_class="pristine_biochar", feedstock="corn straw",
                    feedstock_class="crop_residue", pyrolysis_temp_C=float(T), residence_time_h=1.5, activation="none",
                    modification_class="none", bet_m2_g=ssa, v_total_cm3_g=pv, C_wt_pct=C, H_wt_pct=H, N_wt_pct=N,
                    ash_wt_pct=ash, ph_pzc=10.3 if T == 700 else None, elemental_basis="unknown",
                    particle_size_um=154.0, notes="Table 1; HCl-washed; <0.154 mm. pHpzc reported for BC700 only.")
        eid = b.exp(sid, aid, "PFOS", f"{aid}_CaCl2", system="single_solute", matrix="synthetic_background", ph=7.0,
                    ca_mM=10.0, cl_mM=20.0, na_mM=200 / 65.01, temp_C=25.0, dose_g_L=0.2, contact_time_h=48.0,
                    equilibrium_reached=True, conc_unit="mg/L", notes="C0 0.5-10 mg/L; 0.01 M CaCl2 + 200 mg/L NaN3")
        b.iso(eid, model="freundlich", freundlich_KF=KF, freundlich_exponent=inv_n, freundlich_convention="exponent_on_Ce",
              KF_q_unit="mg/g", KF_c_unit="mg/L", r2=r2, source="table",
              source_location="Table 2; Ce range not reported -> treated as extrapolated")
    b.note(sid, "inconsistency", "Kinetic qe exceeds the mass-balance maximum for the stated C0 and dose; isotherm parameters retained with q_controls = 0.")
    b.note(sid, "to_digitise", "Fig. 3 isotherm points (needed for Ce range) and Fig. 4a pH series (BC700, pH 3-10).")

    # ======================================================== B0015 Hassan 2020 and B0017 Hassan 2022
    sid = b.study(study_id="B0015", scope="biochar", doi="10.1016/j.eti.2020.100816", first_author="Hassan", year=2020,
                  journal="Environmental Technology & Innovation", title="Adsorption of Perfluorooctane sulfonate (PFOS) onto "
                  "metal oxides modified biochar", screen_decision="include", extractor="CL", q_equilibrium_verified=2,
                  q_analytical=1, q_controls=1, q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="Sawdust biochar 600 C vs red-mud (Fe/Al oxide) composite; PFOS isotherms 0.5-325 mg/L, 0.67 g/L, 24 h.")
    for n, (nm, cls, mod, C, S, N, pH, pzc, ssa, ph_iso, KF, inv_n, r2) in enumerate(
            [("SDN600", "pristine_biochar", "none", 87.08, .05, .15, 8.30, 6.51, 395.51, 6.5, 4.242, .59, .99),
             ("RMSDN600", "biochar_composite", "clay_or_mineral_composite", 11.85, .17, .04, 10.60, 10.04, 120.65, 8.5, 5.984, .55, .98)],
            start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, feedstock="sawdust" + (" + red mud" if n == 2 else ""),
                    feedstock_class="wood", pyrolysis_temp_C=600.0, activation="none", modification_class=mod,
                    modifier_agent="red mud (bauxite residue)" if n == 2 else None, bet_m2_g=ssa, ph_pzc=pzc,
                    C_wt_pct=C, S_wt_pct=S, N_wt_pct=N, elemental_basis="unknown", particle_size_um=500.0,
                    notes=f"Table 1; material pH {pH}; <1 mm")
        eid = b.exp(sid, aid, "PFOS", f"{aid}_iso", system="single_solute", matrix="deionized", ph=ph_iso, temp_C=25.0,
                    dose_g_L=0.67, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L")
        b.iso(eid, model="freundlich", freundlich_KF=KF, freundlich_exponent=inv_n, freundlich_convention="exponent_on_Ce",
              KF_q_unit="mg/g", KF_c_unit="mg/L", r2=r2, ce_min=0.5, ce_max=245.0, source="table",
              source_location="Table 2; Ce range read from Fig. 4")
    sid = b.study(study_id="B0017", scope="biochar", doi="10.1016/j.eti.2022.102593", first_author="Hassan", year=2022,
                  journal="Environmental Technology & Innovation", title="Magnetic biochar for removal of perfluorooctane "
                  "sulphonate (PFOS): Interfacial interaction and adsorption mechanism", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=1,
                  q_replication=1, data_availability="in_paper",
                  notes="Hematite-doped sugarcane bagasse pyrolysed at 200 C (sensor 238 C); PFOS isotherm, pH 5, 1 g/L.")
    aid = b.ads(sid, 1, name_in_paper="MBC", adsorbent_class="modified_biochar", feedstock="sugarcane bagasse",
                feedstock_class="crop_residue", pyrolysis_temp_C=238.0, residence_time_h=1.0, activation="none",
                modification_class="metal_oxide_fe", modifier_agent="Fe2O3 -> Fe3O4/maghemite", bet_m2_g=2.27,
                v_total_cm3_g=0.0061, ph_pzc=6.89, notes="Table S1; material pH 4.95; raw BC BET 16.8 m2/g not tested for PFOS")
    eid = b.exp(sid, aid, "PFOS", f"{aid}_iso", system="single_solute", matrix="deionized", ph=5.0, temp_C=25.0,
                dose_g_L=1.0, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L")
    b.iso(eid, model="freundlich", freundlich_KF=5.86, freundlich_exponent=0.54, freundlich_convention="exponent_on_Ce",
          KF_q_unit="mg/g", KF_c_unit="mg/L", r2=.99, source="table",
          source_location="Table 1; Ce range not reported (digitise Fig. 3)")

    # ======================================================== B0019 Fagbayigbo 2017
    sid = b.study(study_id="B0019", scope="biochar", doi="10.1007/s11356-017-8912-x", first_author="Fagbayigbo", year=2017,
                  journal="Environ. Sci. Pollut. Res.", title="Removal of PFOA and PFOS from aqueous solutions using activated "
                  "carbon produced from Vitis vinifera leaf litter", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=1, q_controls=0, q_characterisation=1, q_replication=1,
                  data_availability="in_paper",
                  notes="Biomass charred at 750 C (2 h) then chemically activated -> activated_biochar. Table 1 removals "
                        "(AC-H3PO4, PFOA+PFOS mixture, pH 4, 30 mL). Freundlich parameters (Table 2) are inconsistent with the "
                        "data range (KF 26-184 mg/g at Ce < 1 mg/L) and were not entered.")
    a1 = b.ads(sid, 1, name_in_paper="AC-H3PO4", adsorbent_class="activated_biochar", feedstock="grape (Vitis vinifera) leaf litter",
               feedstock_class="crop_residue", pyrolysis_temp_C=750.0, residence_time_h=2.0, activation="chemical_h3po4",
               modification_class="none", bet_m2_g=295.488, particle_size_um=250.0, notes="<500 um biomass")
    b.ads(sid, 2, name_in_paper="AC-KOH", adsorbent_class="activated_biochar", feedstock="grape (Vitis vinifera) leaf litter",
          feedstock_class="crop_residue", pyrolysis_temp_C=750.0, residence_time_h=2.0, activation="chemical_koh",
          modification_class="none", bet_m2_g=158.67, notes="No per-point data in tables")
    rem = {0.02: {"PFOS": (93.27, 90.17, 87.48, 87.69, 85.78), "PFOA": (92.5, 88.54, 87.57, 87.01, 85.29)},
           0.05: {"PFOS": (98.27, 93.08, 89.97, 98.21, 96.32), "PFOA": (99.00, 91.27, 89.85, 98.23, 95.95)}}
    for mass, d in rem.items():
        for p, vals in d.items():
            eid = b.exp(sid, a1, p, f"{a1}_pH4_{mass}g", system="mixture", n_pfas_in_mixture=2, matrix="deionized",
                        ph=4.0, temp_C=25.0, dose_g_L=mass / 0.030, contact_time_h=24.0, equilibrium_reached=True,
                        conc_unit="mg/L", notes="Table 1; 30 mL, equilibrium < 60 min")
            for k, (c0, r) in enumerate(zip((0.125, 0.25, 0.5, 0.75, 1.0), vals)):
                b.pt(eid, k, c0=c0, removal_pct=r, value_qualifier="exact", source="table", source_location="Table 1")
    b.note(sid, "caution", "Removals are non-monotonic with C0 (e.g. 98 % at 0.125 and 0.75 mg/L, 90 % at 0.5 mg/L).")

    # ======================================================== B0020 Mohamed 2022
    sid = b.study(study_id="B0020", scope="biochar", doi="10.1016/j.chemosphere.2022.133707", first_author="Mohamed",
                  year=2022, journal="Chemosphere", title="Sludge-based activated carbon and its application in the removal "
                  "of perfluoroalkyl substances: A feasible approach towards a circular economy", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=0,
                  q_replication=1, data_availability="in_paper",
                  notes="ZnCl2-activated sewage-sludge carbon (SBAC) vs PAC and 2 GACs; 9 PFAS at 50 ug/L, 1 g/L, 24 h. "
                        "Only PFBA was measurably left in solution (others >98 %, censored).")
    sb = b.ads(sid, 1, name_in_paper="SBAC", adsorbent_class="activated_biochar", feedstock="sewage sludge",
               feedstock_class="sewage_sludge", activation="chemical_zncl2", modification_class="none", bet_m2_g=721.2,
               C_wt_pct=61.68, N_wt_pct=6.38, H_wt_pct=3.54, particle_size_um=334.0,
               notes="Table S4 (from Gong 2013); pH in CaCl2 3.83; pyrolysis temperature not given in this paper")
    refs = {"PAC": 88, "GAC1": 80, "GAC2": 57}
    for n, nm in enumerate(refs, start=2):
        b.ads(sid, n, name_in_paper=nm, adsorbent_class="activated_carbon_ref", commercial=True, feedstock="unknown",
              feedstock_class="unknown", activation="other", modification_class="none", notes="Table S5")
    for n, (nm, r) in enumerate([("SBAC", 91)] + list(refs.items()), start=1):
        eid = b.exp(sid, f"{sid}_A{n}", "PFBA", f"{sid}_A{n}_mix9", system="mixture", n_pfas_in_mixture=9,
                    matrix="deionized", temp_C=20.0, dose_g_L=1.0, contact_time_h=24.0,
                    equilibrium_reached=nm != "GAC2", conc_unit="ug/L",
                    notes="Sec. 3.3 text ('~'); GAC2 short chains not at equilibrium in 22 h")
        b.pt(eid, 0, c0=50.0, removal_pct=r, value_qualifier="approximate", source="text", source_location="Sec. 3.3")

    # ======================================================== include, figure-only (no rows yet)
    b.study(study_id="B0021", scope="biochar", doi="10.1016/j.jhazmat.2022.129266", first_author="Salawu", year=2022,
            journal="Journal of Hazardous Materials", title="Shrimp waste-derived porous carbon adsorbent: Performance, "
            "mechanism, and application of machine learning", screen_decision="include", extractor="CL",
            data_availability="in_paper",
            notes="KOH-activated shrimp-waste carbon (850 C, 2262 m2/g) vs PAC; PFOA, PFOS, PFBA, PFBS at 200 ug/L in "
                  "river water / effluent. Per-compound results only in figures; tables give sum PFAS only. To digitise.")
    b.study(study_id="B0023", scope="biochar", doi="10.1016/j.jwpe.2023.103616", first_author="Militao", year=2023,
            journal="Journal of Water Process Engineering", title="PFAS removal from water by adsorption with alginate-"
            "encapsulated plant albumin and rice straw-derived biochar", screen_decision="include", extractor="CL",
            data_availability="in_paper",
            notes="Rice-straw biochar (600 C, untreated / DAP / AS pre-treated) encapsulated at 3 % in alginate beads; "
                  "PFOS isotherm, PFBS removal 26-39 % (Fig. 4). Composite is mostly alginate - decide whether the "
                  "'biochar_composite' class should include it. Freundlich parameters from SI (rows added in batch4.py).")

    # ======================================================== excluded
    for sid, doi, au, yr, jn, ti, why, scope, note in [
        ("B0016", "", "Almawgood", 2021, "Egyptian Journal of Chemistry",
         "Sugarcane Bagasse Biochar with Nanomagnetite: A novel Composite Heavy Metals Pollutants Removal", "other",
         "biochar", "Heavy metals, not PFAS."),
        ("B0018", "10.1007/s11356-022-22357-6", "Chen", 2023, "Environ. Sci. Pollut. Res.",
         "Iron-modified biochar derived from sugarcane bagasse for adequate removal of aqueous imidacloprid", "other",
         "biochar", "Imidacloprid, not PFAS."),
        ("B0022", "10.1016/j.jece.2021.105271", "Militao", 2021, "J. Environ. Chem. Eng.",
         "Removing PFAS from aquatic systems using natural and renewable material-based adsorbents: A review", "review",
         "secondary_source", "Review."),
    ]:
        b.study(study_id=sid, scope=scope, doi=doi, first_author=au, year=yr, journal=jn, title=ti,
                screen_decision="exclude", exclusion_reason=why, extractor="CL", notes=note)
