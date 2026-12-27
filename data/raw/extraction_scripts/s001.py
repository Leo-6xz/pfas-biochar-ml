"""S001 Liu, Wu, Lyu, Li (2021) Sci Total Environ 798:149191. Reed-straw biochar (RESCA)."""


def extract(b):
    sid = b.study(study_id="S001", scope="biochar", doi="10.1016/j.scitotenv.2021.149191", first_author="Liu", year=2021,
                  journal="Science of the Total Environment",
                  title="Efficient adsorptive removal of short-chain perfluoroalkyl acids using reed straw-derived biochar (RESCA)",
                  screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=1, q_replication=2,
                  data_availability="supplementary",
                  notes="Batch isotherm Freundlich params Table S4; single-point removals Figs 1-2 (bar charts, read "
                        "by eye). Text and figure values disagree for GAC at 100 ug/L and RESCA at 1 ug/L.")
    common_ads = dict(activation="none", modification_class="none", pore_method="DFT/NLDFT",
                      particle_size_um=140.0, elemental_basis="unknown")
    a900 = b.ads(sid, 1, name_in_paper="RESCA-900", adsorbent_class="pristine_biochar", feedstock="reed straw (Phragmites australis)",
                 feedstock_class="grass", pyrolysis_temp_C=900, residence_time_h=5, bet_m2_g=731, v_total_cm3_g=0.262,
                 v_micro_cm3_g=0.22, v_meso_cm3_g=0.042, zeta_mV=-50, zeta_at_pH=7.0,
                 notes="Table S5. Zeta ~ -50 mV between pH 4 and 11 (Fig. 4d). AEC below detection.", **common_ads)
    a700 = b.ads(sid, 2, name_in_paper="RESCA-700", adsorbent_class="pristine_biochar", feedstock="reed straw",
                 feedstock_class="grass", pyrolysis_temp_C=700, residence_time_h=5, bet_m2_g=387, v_total_cm3_g=0.132,
                 v_micro_cm3_g=0.12, v_meso_cm3_g=0.012, notes="Table S5; residence time 5 h assumed from Fig. 1b context", **common_ads)
    a500 = b.ads(sid, 3, name_in_paper="RESCA-500", adsorbent_class="pristine_biochar", feedstock="reed straw",
                 feedstock_class="grass", pyrolysis_temp_C=500, residence_time_h=5, bet_m2_g=280, v_total_cm3_g=0.094,
                 v_micro_cm3_g=0.067, v_meso_cm3_g=0.027, notes="Table S5; residence time 5 h assumed", **common_ads)
    gac = b.ads(sid, 4, name_in_paper="GAC Calgon Filtrasorb 820", adsorbent_class="activated_carbon_ref", commercial=True,
                feedstock="unknown", feedstock_class="unknown", activation="other", modification_class="none",
                bet_m2_g=1120, v_total_cm3_g=0.463, v_micro_cm3_g=0.407, v_meso_cm3_g=0.056, pore_method="DFT/NLDFT",
                particle_size_um=150.0, notes="Table S5. Sieved 0.1-0.6 mm.")
    a3h = b.ads(sid, 5, name_in_paper="RESCA 900 C, 3 h", adsorbent_class="pristine_biochar", feedstock="reed straw",
                feedstock_class="grass", pyrolysis_temp_C=900, residence_time_h=3, notes="Fig. 1c only, not characterised", **common_ads)
    a6h = b.ads(sid, 6, name_in_paper="RESCA 900 C, 6 h", adsorbent_class="pristine_biochar", feedstock="reed straw",
                feedstock_class="grass", pyrolysis_temp_C=900, residence_time_h=6, notes="Fig. 1c only, not characterised", **common_ads)
    feed = {}
    for n, (nm, fc) in enumerate([("corn cob", "crop_residue"), ("aspen chip", "wood"), ("soybean dreg", "food_waste")], start=7):
        feed[nm] = b.ads(sid, n, name_in_paper=f"{nm} biochar", adsorbent_class="pristine_biochar", feedstock=nm,
                         feedstock_class=fc, activation="none", modification_class="none", particle_size_um=140.0,
                         notes="Fig. 1a only; pyrolysis conditions of the feedstock screen not stated (likely 900 C, 5 h)")

    cond = dict(system="single_solute", matrix="deionized", temp_C=24.0, dose_g_L=0.2, contact_time_h=24.0,
                equilibrium_reached=True, conc_unit="ug/L",
                notes="Milli-Q water, pH not adjusted/not reported. Equilibrium 24 h from kinetics (Fig. 3).")
    MDL = {"PFBA": 0.08, "PFBS": 0.04, "PFHxA": 0.08, "PFHxS": 0.05, "PFOA": 0.03, "PFOS": 0.06}  # ug/L

    # Freundlich parameters, Table S4: q[mg/g] = KF * Ce[mg/L]^(1/n)
    fr = {a900: {"PFBA": (2.05, .35, .98), "PFBS": (6.02, .22, .96), "PFHxA": (3.75, .42, .99), "PFHxS": (7.36, .21, .92),
                 "PFOA": (8.41, .27, .95), "PFOS": (11.43, .30, .92)},
          gac: {"PFBA": (0.34, .59, .97), "PFBS": (0.66, .49, .98), "PFHxA": (0.81, .69, .97), "PFHxS": (1.73, .48, .90),
                "PFOA": (4.09, .44, .95), "PFOS": (5.55, .51, .93)}}
    # Approximate Ce range (mg/L) read from Fig. S1 (linear axes; lowest points ~0.1 mg/L, unresolvable)
    cemax = {a900: {"PFBA": 31, "PFBS": 29, "PFHxA": 13, "PFHxS": 45, "PFOA": 16, "PFOS": 38},
             gac: {"PFBA": 44, "PFBS": 46, "PFHxA": 15.5, "PFHxS": 53, "PFOA": 24, "PFOS": 68}}
    # Single-point removals (%), C0 = 1 and 100 ug/L, read from Fig. 2 bars (approximate)
    rem1 = {a900: {"PFBA": 92, "PFBS": 93, "PFHxA": 92, "PFHxS": None, "PFOA": None, "PFOS": None},
            gac: {"PFBA": 52, "PFBS": 75, "PFHxA": 67, "PFHxS": 80, "PFOA": 87, "PFOS": 87}}
    rem100 = {a900: {"PFBA": 85, "PFBS": 90, "PFHxA": 97, "PFHxS": None, "PFOA": None, "PFOS": None},
              gac: {"PFBA": 18, "PFBS": 43, "PFHxA": 38, "PFHxS": 76, "PFOA": 75, "PFOS": 89}}
    src1 = {a900: ("table", "Table S2 (short chains); Fig. 2a red triangles = below MDL"),
            gac: ("figure_digitized", "Fig. 2a, read by eye")}
    src100 = {a900: ("figure_digitized", "Fig. 2b, read by eye; text says 80-89 %"),
              gac: ("text", "Sec. 3.1 text; Fig. 2b bars differ (PFBA ~9, PFOA ~97)")}
    for aid in (a900, gac):
        for p in MDL:
            eid = b.exp(sid, aid, p, f"{aid}_DI", **cond)
            KF, inv_n, r2 = fr[aid][p]
            b.iso(eid, model="freundlich", freundlich_KF=KF, freundlich_exponent=inv_n,
                  freundlich_convention="exponent_on_Ce", KF_q_unit="mg/g", KF_c_unit="mg/L", r2=r2,
                  ce_min=0.1, ce_max=cemax[aid][p], source="supplementary", source_location="Table S4; Ce range from Fig. S1")
            for k, (c0, rem, src) in enumerate(((1.0, rem1[aid][p], src1[aid]), (100.0, rem100[aid][p], src100[aid]))):
                if rem is None:   # below MDL after adsorption
                    b.pt(eid, k, c0=c0, ce=MDL[p], below_loq=True, loq=MDL[p], value_qualifier="lower_bound",
                         source=src[0], source_location=src[1], notes="Ce < MDL; removal > (1 - MDL/C0)")
                else:
                    b.pt(eid, k, c0=c0, removal_pct=rem, below_loq=False,
                         value_qualifier="exact" if src[0] in ("table", "text") else "approximate",
                         source=src[0], source_location=src[1])
    # Fig. 1 screen, C0 = 100 ug/L, PFBA & PFOA, read by eye
    fig1 = {a500: (1, 60), a700: (1, 94), a3h: (2, 83), a6h: (57, 99),
            feed["corn cob"]: (65, 100), feed["aspen chip"]: (8, 100), feed["soybean dreg"]: (3, None)}
    for aid, (pfba, pfoa) in fig1.items():
        for p, r in (("PFBA", pfba), ("PFOA", pfoa)):
            if r is None:
                continue
            eid = b.exp(sid, aid, p, f"{aid}_DI", **cond)
            q = "upper_bound" if r <= 5 else "approximate"
            b.pt(eid, 0, c0=100.0, removal_pct=r, below_loq=False, value_qualifier=q, source="figure_digitized",
                 source_location="Fig. 1a-c, read by eye", notes="'<5 %' in text" if r <= 5 else None)
    b.note(sid, "decision", "Langmuir parameters not used: Eq. 1 is written Qe = Qm Ce/(Kd + Ce), so tabulated 'KL' "
                            "is ambiguous (half-saturation constant vs affinity).")
    b.note(sid, "decision", "Isotherm figure has linear axes with low-Ce points crowded at zero; not digitised. "
                            "Reported Freundlich parameters used; Ce range ~0.1 mg/L to the max read from Fig. S1.")
    b.note(sid, "inconsistency", "GAC at 100 ug/L: text gives PFBA 18, PFOA 75, PFOS 89 %; Fig. 2b bars show ~9, ~97, ~97 %. "
                                 "Text values entered. RESCA-900 at 100 ug/L: text '80-89 %', bars 85/90/97 %.")
    b.note(sid, "excluded", "Mini-filter (column) and groundwater tests excluded (flow-through, not batch equilibrium). "
                            "pH series (Fig. 4c) and bisolute series (Fig. S4) need digitisation.")
    b.note(sid, "to_digitise", "Fig. 4c (PFBA removal vs pH 3-12, RESCA-900 and GAC); Fig. S4 (bisolute PFBA/PFOA).")
