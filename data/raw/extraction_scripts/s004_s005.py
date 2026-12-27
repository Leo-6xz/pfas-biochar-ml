"""S004 Zhang et al. (2021) - SI only; S005 Simonetti et al. (2026) Molecules 31:1100."""


def extract_s004(b):
    b.study(study_id="S004", scope="biochar", doi="10.1080/09593330.2019.1680744", first_author="Zhang", year=2021, journal="Environmental Technology",
            title="Sorption of perfluoroalkylated substances (PFASs) onto granular activated carbon and biochar",
            screen_decision="exclude", exclusion_reason="no_quantitative_data", extractor="CL", data_availability="on_request",
            notes="Main text not accessible to the authors; the SI holds only intraparticle-diffusion kinetics and FTIR, "
                  "with no equilibrium data or characterization. Excluded.")
    b.note("S004", "caution", "Main text (Langmuir parameters, BET and doses) not accessible to the authors.")


def extract_s005(b):
    sid = b.study(study_id="S005", scope="biochar", doi="10.3390/molecules31071100", first_author="Simonetti", year=2026, journal="Molecules",
                  title="Pinewood Biochar as an Affordable Adsorbent for Short- and Medium-Chain PFAS Removal from Contaminated Water",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=0,
                  q_characterisation=1, q_replication=2, data_availability="in_paper",
                  notes="Closed-loop recirculating mini-column (20 mg sorbent, 0.6 mL/min) run to equilibrium (24 h); "
                        "solution volume and C0 not given -> dose unknown. Hill-model isotherms (Ce ~200-5000 ug/L). "
                        "Published 2026 -> temporal hold-out set.")
    A = {"PW-A1": ("pinewood gasification char, 850 C, >200 um", 850, 343, 0.383, -38, "none", None, 300.0),
         "PW-A2": ("pinewood gasification char, 850 C, <200 um", 850, 343, 0.383, -38, "none", None, 100.0),
         "PW-B": ("pinewood gasification char, 1000 C", 1000, 932, 0.915, -4.2, "none", None, None),
         "PW-C": ("PW-A2 + CTAB (cationic surfactant)", 850, None, None, 30, "cationic_surfactant", "CTAB", 100.0)}
    aid = {}
    for n, (k, (nm, T, ssa, vt, z, mod, agent, ps)) in enumerate(A.items(), start=1):
        aid[k] = b.ads(sid, n, name_in_paper=k, adsorbent_class="modified_biochar" if mod != "none" else "pristine_biochar",
                       commercial=True, feedstock="pinewood (Burkhardt GmbH)", feedstock_class="wood", pyrolysis_temp_C=T,
                       activation="none", modification_class=mod, modifier_agent=agent, bet_m2_g=ssa, v_total_cm3_g=vt,
                       zeta_mV=z, particle_size_um=ps, notes=f"{nm}; Table S4 (from ref. [7]); zeta pH not stated")
    aid["AC"] = b.ads(sid, 5, name_in_paper="AC FILTERCARB PHA", adsorbent_class="activated_carbon_ref", commercial=True,
                      feedstock="unknown", feedstock_class="unknown", activation="other", modification_class="none",
                      notes="Not characterised in this paper")
    hill = {  # Table 1 (single compound) and Table S2 (AC): (Qmax mg/g, KD, nH, R2)
        ("PFBA", "PW-A1"): (18.14, 3603, 13.18, .984), ("PFBA", "PW-A2"): (26.01, 2421, 4.111, .999),
        ("PFBA", "PW-B"): (28.60, 2538, 8.765, .976), ("PFBA", "PW-C"): (23.95, 2766, 6.848, .988),
        ("PFBS", "PW-A1"): (40.21, 2692, 2.931, .995), ("PFBS", "PW-A2"): (65.14, 961.3, 4.391, .986),
        ("PFBS", "PW-B"): (94.74, 399.4, 0.864, .983), ("PFBS", "PW-C"): (72.38, 786.4, 3.874, .976),
        ("PFHxA", "PW-A1"): (13.04, 1453, 3.065, .992), ("PFHxA", "PW-A2"): (15.48, 2696, 2.251, .997),
        ("PFHxA", "PW-B"): (28.08, 1648, 1.057, .997), ("PFHxA", "PW-C"): (26.66, 769.6, 2.039, .993),
        ("PFHxS", "PW-A1"): (101.3, 8291, 1.673, .993), ("PFHxS", "PW-A2"): (23.55, 3366, 2.081, .995),
        ("PFHxS", "PW-B"): (38.62, 1464, 2.726, .980),
        ("HFPO-DA", "PW-A1"): (51.49, 1963, 5.488, .985), ("HFPO-DA", "PW-A2"): (58.33, 953.1, 1.285, .989),
        ("HFPO-DA", "PW-B"): (72.41, 414.0, 1.184, .987), ("HFPO-DA", "PW-C"): (56.14, 1991, 3.469, .995),
        ("PFBA", "AC"): (31.68, 2367, 10.44, .981), ("PFBS", "AC"): (83.13, 572.5, 1.326, .998),
        ("PFHxA", "AC"): (22.46, 949.8, 4.263, .995), ("PFHxS", "AC"): (55.96, 2987, 1.196, .972),
    }
    fr = {("PFHxS", "PW-C"): (5.976, 1.098, .984), ("HFPO-DA", "AC"): (3.798, 0.265, .985)}
    base = dict(matrix="deionized", temp_C=22.0, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L",
                notes="Recirculating column; 'room temperature, near-neutral pH' (pH not reported); dose unknown")
    for (p, a), (qm, kd, nh, r2) in hill.items():
        eid = b.exp(sid, aid[a], p, f"{aid[a]}_single", system="single_solute", **base)
        b.iso(eid, model="hill", hill_qmax=qm, hill_KD=kd, hill_nH=nh, KF_q_unit="mg/g", KF_c_unit="ug/L", r2=r2,
              ce_min=200, ce_max=5000, source="table",
              source_location="Table 1 / Table S2; KD definition ambiguous (Eq. 2 says Kd^nH, Table 3 header gives mg/L); "
                              "Ce axis in ug/L")
    for (p, a), (kf, n, r2) in fr.items():
        eid = b.exp(sid, aid[a], p, f"{aid[a]}_single", system="single_solute", **base)
        b.iso(eid, model="freundlich", freundlich_KF=kf, freundlich_exponent=n, freundlich_convention="n_in_1_over_n",
              KF_q_unit="mg/g", KF_c_unit="mg/L", r2=r2, ce_min=0.2, ce_max=5.0, source="table",
              source_location="Table 1 / Table S2; KF units not stated - Ce in mg/L assumed (ug/L would give q >> Qmax)")
    mix_hill = {("PFBA", "PW-B"): (0.802, 68.46, 3.89, .984), ("PFBA", "PW-C"): (0.545, 92.11, 4.76, .994),
                ("PFHxA", "PW-B"): (1.66, 26.89, 2.29, .993), ("PFHxA", "PW-C"): (2.03, 48.48, 1.19, .995)}
    mix_fr = {("PFBS", "PW-B"): (0.666, 0.178, .984), ("PFBS", "PW-C"): (0.337, 0.366, .991),
              ("PFHxS", "PW-B"): (0.867, 0.131, .997), ("PFHxS", "PW-C"): (0.657, 0.192, .995)}
    for (p, a), (qm, kd, nh, r2) in mix_hill.items():
        eid = b.exp(sid, aid[a], p, f"{aid[a]}_mix4", system="mixture", n_pfas_in_mixture=4, **base)
        b.iso(eid, model="hill", hill_qmax=qm, hill_KD=kd, hill_nH=nh, KF_q_unit="mg/g", KF_c_unit="mg/L", r2=r2,
              source="table", source_location="Table 3 (KD in mg/L per header)")
    for (p, a), (kf, n, r2) in mix_fr.items():
        eid = b.exp(sid, aid[a], p, f"{aid[a]}_mix4", system="mixture", n_pfas_in_mixture=4, **base)
        b.iso(eid, model="freundlich", freundlich_KF=kf, freundlich_exponent=n, freundlich_convention="n_in_1_over_n",
              KF_q_unit="mg/g", KF_c_unit="mg/L", r2=r2, source="table",
              source_location="Table 3; n < 1 in q=KF*Ce^(1/n) gives exponent > 5 (implausible -> rejected by pipeline)")
    b.note(sid, "eligibility", "Recirculating column at equilibrium is closer to batch than flow-through; kept, but flag "
                               "the design as a covariate. Dose (g/L) cannot be computed - volume of the loop not given.")
    b.note(sid, "inconsistency", "Functionalised material: Sec. 3.1 says PW-A2 was functionalised, Sec. 3.3 says PW-A1.")
    b.note(sid, "to_digitise", "Figs 2-4 and 6 (isotherm points, Ce 0-5000 ug/L). Hill parameters are not converted to Kd "
                               "by the pipeline; digitised points would be.")
