"""S007 Krebsbach, He, Oh, Wang (2023) ACS ES&T Water 3:3437-3446."""

KIN = {  # Table 1, pseudo-second-order Qe (ug/g); C0 ~5 ug/L each (8-PFAS mix), 0.1 g/L, 1 mM NaCl
    "DF900": {"PFBS": 11.2, "PFPeA": 1.41, "PFPeS": 35.0, "PFHxA": 25.4, "PFHxS": 47.2, "PFOA": 39.2},
    "COM": {"PFBS": 47.8, "PFPeA": 4.09, "PFPeS": 42.9, "PFHxA": 38.8, "PFHxS": 48.4, "PFOA": 40.2},
}
ORDER = ["PFBA", "PFBS", "PFPeA", "PFPeS", "PFHxA", "PFHxS", "PFOA", "PFOS"]
FIG5 = {  # removal %, read by eye; 0.2 ug/L each, 0.1 g/L
    ("DF900", "clean"): [45, 63.5, 67, 65.5, 70.5, 91.5, 96, 100],
    ("COM", "clean"): [63.5, 73, 77.5, 88.5, 92, 100, 100, 100],
    ("DF900", "agw"): [0, 0, 0, 39.5, 28, 65, 73, 100],
    ("COM", "agw"): [0, 41.5, 0, 95, 73.5, 100, 100, 100],
}
FIG3_DF = {("NaCl", 1): 94.5, ("NaCl", 5): 95.5, ("NaCl", 10): 96.5, ("CaCl2", 0.5): 98.5, ("CaCl2", 1): 97.5,
           ("CaCl2", 2): 98.0, ("none", 0): 89.5}
FIG4 = {"DF900": {0: 92.5, 0.1: 79.5, 0.5: 73.5, 1: 70, 5: 46}, "COM": {0: 99.8, 0.1: 99.8, 0.5: 99.3, 1: 98.3, 5: 96.5}}


def extract(b):
    sid = b.study(study_id="S007", scope="biochar", doi="10.1021/acsestwater.3c00458", first_author="Krebsbach", year=2023,
                  journal="ACS ES&T Water", title="Effects of Environmental Factors on the Sorption of Per- and "
                  "Polyfluoroalkyl Substances by Biochars", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=1, q_replication=2,
                  data_availability="in_paper",
                  notes="Kinetic Qe (8-PFAS mix, 5 ug/L), salt and HA series (PFOS, 500 ug/L), and C4-C8 mixture in clean "
                        "vs artificial groundwater (0.2 ug/L). All at 0.1 g/L, 48 h. Bar values read by eye.")
    df = b.ads(sid, 1, name_in_paper="Douglas Fir 900 biochar", adsorbent_class="pristine_biochar", feedstock="Douglas fir",
               feedstock_class="wood", pyrolysis_temp_C=900, activation="none", modification_class="none", bet_m2_g=410,
               v_total_cm3_g=0.124, pore_diam_avg_nm=10.7, C_wt_pct=96, H_wt_pct=1, N_wt_pct=0.3, S_wt_pct=0.1,
               elemental_basis="unknown", zeta_mV=-30.2, zeta_at_pH=None,
               notes="Table S3 (from ref. 2); biochar pH 6.09; zeta after PFOS sorption without CaCl2 (Fig. S2)")
    com = b.ads(sid, 2, name_in_paper="Commercial biochar (Oregon Biochar Solutions)", adsorbent_class="pristine_biochar",
                commercial=True, feedstock="softwood-dominated (Oregon Biochar Solutions)", feedstock_class="wood",
                pyrolysis_temp_C=1000, activation="none", modification_class="none", bet_m2_g=471, v_total_cm3_g=0.184,
                pore_diam_avg_nm=8.94, C_wt_pct=83, H_wt_pct=1.7, N_wt_pct=0.3, S_wt_pct=0.2, elemental_basis="unknown",
                zeta_mV=-28.5, notes="Table S3; biochar pH 8.60. Same supplier as S003 'Rogue' - possibly the same material "
                                     "(consider a shared adsorbent_uid).")
    aid = {"DF900": df, "COM": com}
    base = dict(temp_C=22.0, dose_g_L=0.1, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L")
    for m, d in KIN.items():
        for p, q in d.items():
            eid = b.exp(sid, aid[m], p, f"{aid[m]}_kin_NaCl1", system="mixture", n_pfas_in_mixture=8,
                        matrix="synthetic_background", na_mM=1, cl_mM=1, **base,
                        notes="Kinetic experiment; Qe from pseudo-second-order fit (Table 1); 48 h plateau (Fig. S1)")
            b.pt(eid, 0, c0=5.0, qe=q, qe_unit="ug/g", value_qualifier="approximate", source="table",
                 source_location="Table 1 (PSO Qe); C0 'approximately 5 ug/L'")
    for (m, bg), vals in FIG5.items():
        for p, r in zip(ORDER, vals):
            if bg == "clean":
                kw = dict(matrix="synthetic_background", na_mM=1, cl_mM=1, doc_mg_L=0.0, dom_type="none")
            else:
                kw = dict(matrix="synthetic_background", na_mM=3.33, hco3_mM=3.33, ca_mM=3.33, cl_mM=6.66, mg_mM=3.33,
                          so4_mM=3.33, ionic_strength_mM=26.64, doc_mg_L=0.5, dom_type="humic_acid")
            eid = b.exp(sid, aid[m], p, f"{aid[m]}_mix8_{bg}", system="mixture", n_pfas_in_mixture=8, **kw, **base,
                        notes="Fig. 5; artificial groundwater = 3.33 mM each NaHCO3, CaCl2, MgSO4 + 1 mg/L HA "
                              "(DOC assumed 0.5 mg C/L)" if bg == "agw" else "Fig. 5 clean background (1 mM NaCl)")
            q = "upper_bound" if r == 0 else "approximate"
            b.pt(eid, 0, c0=0.2, removal_pct=r, value_qualifier=q, source="figure_digitized",
                 source_location="Fig. 5, read by eye", notes="no bar visible (0 %)" if r == 0 else None)
    for (salt, c), r in FIG3_DF.items():
        ions = (dict(na_mM=c, cl_mM=c) if salt == "NaCl" else dict(ca_mM=c, cl_mM=2 * c) if salt == "CaCl2" else
                dict(na_mM=0, cl_mM=0))
        eid = b.exp(sid, df, "PFOS", f"{df}_PFOS_{salt}{c}", system="single_solute",
                    matrix="deionized" if salt == "none" else "synthetic_background", **ions, **base,
                    notes="Fig. 3 salt series")
        b.pt(eid, 0, c0=500.0, removal_pct=r, value_qualifier="approximate", source="figure_digitized",
             source_location="Fig. 3, read by eye")
    for m, d in FIG4.items():
        for ha, r in d.items():
            eid = b.exp(sid, aid[m], "PFOS", f"{aid[m]}_PFOS_HA{ha}", system="single_solute", matrix="synthetic_background",
                        na_mM=1, cl_mM=1, doc_mg_L=ha * 0.5, dom_type="humic_acid" if ha else "none", **base,
                        notes="Fig. 4 HA series in 1 mM NaCl; DOC = 0.5 x HA (assumed)")
            b.pt(eid, 0, c0=500.0, removal_pct=r, value_qualifier="approximate", source="figure_digitized",
                 source_location="Fig. 4, read by eye")
    b.note(sid, "excluded", "PFOS kinetic Qe = 25.0 +/- 0 ug/g with k2 ~1e11 for both biochars (= 50 % of the 5 ug/L spike) "
                            "could not be interpreted as equilibrium uptake; not entered. PFBA absent from Table 1.")
    b.note(sid, "excluded", "Commercial biochar in Fig. 3 removed >99 % PFOS at all salt levels -> censored, not entered.")
    b.note(sid, "pending", "PFOS isotherms (Fig. 2, 10-4000 ug/L): Langmuir Qm 42.3 / 4.97 mg/g and Freundlich n 1.59 / 2.18 "
                           "given in text but KF and KL are not; digitise Fig. 2.")
    b.note(sid, "caution", "Artificial groundwater changes Ca/Mg, carbonate, sulfate and HA together - confounded for H3.")
