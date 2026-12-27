"""Batch 18: B0142, B0152, B0154, B0157-B0159, B0161-B0165 (received 25 Dec 2026)."""
from batch6 import _iso_pair, _ce_range

EX = "exclude"


def _q(r):
    if r >= 99.5:
        return 99.5, "lower_bound"
    if r <= 2.0:
        return 2.0, "upper_bound"
    return r, "exact"


def _ex(b, sid, doi, au, yr, jr, title, reason, notes):
    b.study(study_id=sid, scope="biochar", doi=doi, first_author=au, year=yr, journal=jr, title=title,
            screen_decision=EX, exclusion_reason=reason, extractor="CL", notes=notes)


def _iso_dose(b, eid, model, p, c0, dmin, dmax, qu, cu, loc, r2=None):
    """Dose-series isotherm at fixed C0: Ce spans the high-dose (low Ce) to low-dose (high Ce) ends."""
    lo = _ce_range(model, p, c0, c0, dmax)[0]
    hi = _ce_range(model, p, c0, c0, dmin)[1]
    kw = dict(model=model, KF_q_unit=qu, KF_c_unit=cu, r2=r2, ce_min=lo, ce_max=hi, source="supplementary",
              source_location=f"{loc}; dose-series isotherm, Ce range from fit + mass balance at C0 {c0:g} and "
                              f"{dmin:g}-{dmax:g} g/L")
    if model == "freundlich":
        kw.update(freundlich_KF=p[0], freundlich_exponent=p[1], freundlich_convention="exponent_on_Ce")
    else:
        kw.update(langmuir_qmax=p[0], langmuir_KL=p[1])
    b.iso(eid, **kw)


def extract(b):
    # ======================================================== B0152 Nasrollahpour 2024 (iScience) wood / compost biochar
    sid = b.study(study_id="B0152", scope="biochar", doi="10.1016/j.isci.2024.111140", first_author="Nasrollahpour",
                  year=2024, journal="iScience",
                  title="Long-chain perfluoroalkyl carboxylic acids removal by biochar: Experimental study and "
                        "uncertainty based data-driven predictive model", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=1, q_analytical=2, q_controls=0, q_characterisation=0, q_replication=1,
                  data_availability="in_paper",
                  notes="PFNA + PFDA mixture screening: 25 mg in 25 mL (1 g/L), 125-149 um, Milli-Q, 24 h (Table 4). "
                        "Only 10 and 100 mg/L entered: removal rises with C0 to 500 mg/L (wood 47-52 %, compost "
                        "86-90 %), which implies 230-450 mg/g on unactivated biochar and likely precipitation or "
                        "aggregation near PFDA solubility. Biochar origin (supplier) not stated.")
    for n, (name, fs, T, t, el, rem) in enumerate((
            ("Wood-based biochar", "wood", 600.0, 40, (46.6, 6.39, 2.92, .6),
             {10.0: (14.73, 23.91), 100.0: (36.23, 42.53)}),
            ("Compost-based biochar", "compost", 800.0, 30, (49.8, 7.96, 1.88, .3),
             {10.0: (43.08, 62.13), 100.0: (52.03, 71.34)})), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar", feedstock=fs,
                    feedstock_class="wood" if fs == "wood" else "mixed", pyrolysis_temp_C=T, residence_time_h=t / 60,
                    activation="none", modification_class="none", C_wt_pct=el[0], H_wt_pct=el[1], N_wt_pct=el[2],
                    S_wt_pct=el[3], elemental_basis="unknown", particle_size_um=137.0, notes="Table 3")
        for c0, (r9, r10) in rem.items():
            for p, r in (("PFNA", r9), ("PFDA", r10)):
                eid = b.exp(sid, aid, p, f"{aid}_{p}_{int(c0)}", system="mixture", n_pfas_in_mixture=2,
                            matrix="deionized", temp_C=22.0, dose_g_L=1.0, contact_time_h=24.0,
                            equilibrium_reached=True, conc_unit="mg/L", c0_min=c0, c0_max=c0)
                b.pt(eid, 1, c0=c0, removal_pct=r, dose_g_L=1.0, value_qualifier="exact", source="table",
                     source_location="Table 4")

    # ======================================================== B0154 Deng 2015 (JHM) KOH bamboo GAC
    sid = b.study(study_id="B0154", scope="biochar", doi="10.1016/j.jhazmat.2014.03.045", first_author="Deng",
                  year=2015, journal="Journal of Hazardous Materials",
                  title="Enhanced adsorption of perfluorooctane sulfonate and perfluorooctanoate by bamboo-derived "
                        "granular activated carbon", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=1, q_replication=1,
                  data_availability="in_paper",
                  notes="Bamboo carbonised 500 C 1.5 h, KOH/C 4, activated 900 C 1.5 h, HCl-washed (optimum GAC). PFOS "
                        "and PFOA isotherms 20-250 mg/L, 10 mg in 100 mL (0.1 g/L), pH 5.0, 25 C, 48 h (Table 2; q "
                        "mmol/g, Ce mmol/L; Langmuir b converted from L/mol to L/mmol). SSA 2450 m2/g, mesopore volume "
                        "0.67 cm3/g (mercury intrusion); micropore volume not reported.")
    aid = b.ads(sid, 1, name_in_paper="Bamboo-derived GAC (KOH/C 4, 900 C)", adsorbent_class="activated_biochar",
                feedstock="bamboo", feedstock_class="grass", pyrolysis_temp_C=500.0, residence_time_h=1.5,
                activation="chemical_koh", activation_temp_C=900.0, modification_class="none",
                modifier_agent="KOH:C 4", bet_m2_g=2450.0, v_meso_cm3_g=.67, notes="Section 3 (text)")
    for p, c0lo, c0hi, L, F in (("PFOS", .04, .5, (2.20, .0522, .910), (3.20, 1 / 3.41, .977)),
                                ("PFOA", .0483, .604, (1.03, .1571, .869), (1.34, 1 / 5.28, .971))):
        eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", ph=5.0, temp_C=25.0,
                    dose_g_L=.1, contact_time_h=48.0, equilibrium_reached=True, conc_unit="mmol/L", c0_min=c0lo,
                    c0_max=c0hi, notes="C0 20-250 mg/L")
        _iso_pair(b, eid, [("freundlich", F[:2], F[2]), ("langmuir", L[:2], L[2])], c0lo, c0hi, .1, "mmol/g",
                  "mmol/L", "Table 2")

    # ======================================================== B0157 Clouse 2025 (Mater. Lett.) lignin/cellulose ACs
    sid = b.study(study_id="B0157", scope="biochar", doi="10.1016/j.matlet.2025.138050", first_author="Clouse",
                  year=2025, journal="Materials Letters",
                  title="Tailored activated carbons from biomass components for aqueous PFAS adsorption",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="supplementary",
                  notes="ACs from lignin / cellulose-nanocrystal / cellulose-nanofibre mixtures (protocol of an earlier "
                        "paper; K residue in XPS suggests KOH activation) and an activated commercial wood biochar "
                        "(AC-Bio). Single-solute PFBA and PFBS screening at 500 ug/L, 0.1 g/L, 1 mM NaCl, pH 7, 48 h "
                        "(SI Table S3; Qe matches mass balance); AC-8 also PFOA/PFOS (SI Table S6). Table 1 'micropore "
                        "fraction' basis not stated (kept in notes, not used as a pore-volume fraction).")
    t1 = {"AC-Bio": ("commercial wood biochar", 887, .68, (14.06, 51.99)),
          "AC-1": ("LIG-CNC-CNF 0-50-50", 790, .27, (15.01, 31.09)),
          "AC-2": ("LIG-CNC-CNF 50-0-50", 810, .44, (11.28, 46.52)),
          "AC-3": ("LIG-CNC-CNF 0-100-0", 790, .13, (20.75, 43.53)),
          "AC-4": ("LIG-CNC-CNF 100-0-0", 910, .42, (15.76, 35.34)),
          "AC-5-1": ("LIG-CNC-CNF 33-33-33 (batch 1)", 810, .41, (15.56, 47.96)),
          "AC-5-2": ("LIG-CNC-CNF 33-33-33 (batch 2)", 1110, .28, (18.37, 86.73)),
          "AC-6": ("LIG-CNC-CNF 17-17-67", 940, .54, (12.75, 43.85)),
          "AC-7": ("LIG-CNC-CNF 17-67-17", 1370, .51, (22.36, 94.60)),
          "AC-8": ("LIG-CNC-CNF 50-35-15", 1240, .58, (33.25, 98.37))}
    for n, (name, (fs, s, mf, (ra, rs))) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="activated_biochar", feedstock=fs,
                    feedstock_class="wood" if name == "AC-Bio" else "other", activation="chemical_koh",
                    modification_class="none", bet_m2_g=float(s),
                    notes=f"Table 1; micropore fraction {mf}; activation agent inferred from K in XPS")
        vals = [("PFBA", ra), ("PFBS", rs)] + ([("PFOA", 99.63), ("PFOS", 99.46)] if name == "AC-8" else [])
        for p, r in vals:
            eid = b.exp(sid, aid, p, f"{aid}_{p}", system="single_solute", matrix="synthetic_background", ph=7.0,
                        temp_C=22.0, dose_g_L=.1, contact_time_h=48.0, equilibrium_reached=True, na_mM=1.0,
                        cl_mM=1.0, conc_unit="ug/L", c0_min=500.0, c0_max=500.0, notes="1 mM NaCl")
            v, q = _q(r)
            b.pt(eid, 1, c0=500.0, removal_pct=v, dose_g_L=.1, value_qualifier=q, source="supplementary",
                 source_location="SI Table S3" if p in ("PFBA", "PFBS") else "SI Table S6")

    # ======================================================== B0158 Park 2026 (Results Eng.) steam ACs
    sid = b.study(study_id="B0158", scope="biochar", doi="10.1016/j.rineng.2026.112527", first_author="Park", year=2026,
                  journal="Results in Engineering",
                  title="Surface chemistry and pore structure effects on per- and polyfluoroalkyl substances (PFAS) "
                        "adsorption by sustainable activated carbons", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=1, q_analytical=2, q_controls=0, q_characterisation=2, q_replication=1,
                  data_availability="supplementary",
                  notes="Spent coffee grounds (CGAC), bamboo (BAC) and acid-washed waste coke (WCAC): 800 C 1 h, steam "
                        "1100 C 30 min. Single-solute dose-series isotherms at C0 100 +/- 20 ug/L, 0.001-0.01 g in "
                        "20 mL (0.05-0.5 g/L), 25 C (SI Table S5 Freundlich; RMSE only, Freundlich reported best). "
                        "PFOS rows (KF 'N.A.') and fits with 1/n > 1 not entered. Kinetic Qe values (SI Table S4) "
                        "exceed the C0/dose mass-balance maximum and are not entered. Pore data SI Table S3 (Smic > "
                        "SBET as printed).")
    S3 = {"CGAC": (1068.3, .5043, .4834, 1.4955, "spent coffee grounds", "food_waste", "activated_biochar",
                   (83.06, 11.40)),
          "BAC": (1366.5, .6661, .6280, 1.5345, "bamboo", "grass", "activated_biochar", (88.37, 10.89)),
          "WCAC": (1404.3, .6791, .6315, 1.5368, "metallurgical waste coke", "other", "activated_carbon_ref",
                   (89.95, 9.60))}
    S5 = {"CGAC": {"PFOA": (247.48, .50), "PFNA": (440.10, .46), "PFBS": (202.36, .60), "PFPeA": (43.46, .81),
                   "HFPO-DA": (114.67, .73), "PFHxS": (749.57, .42), "PFHxA": (175.13, .71)},
          "BAC": {"PFOA": (531.76, .59), "PFNA": (664.07, .53), "PFBS": (337.08, .21), "PFPeA": (116.94, .63),
                  "PFHpA": (585.83, .39), "HFPO-DA": (222.40, .60), "PFHxS": (856.51, .51), "PFHxA": (226.04, .70)},
          "WCAC": {"PFOA": (628.22, .22), "PFNA": (771.42, .21), "PFBS": (133.94, .45), "PFPeA": (213.83, .58),
                   "PFHpA": (805.54, .48), "HFPO-DA": (208.43, .38), "PFHxS": (703.90, .20), "PFHxA": (352.49, .24)}}
    for n, (name, (s, vt, vmi, d, fs, fc, cls, (C, O))) in enumerate(S3.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, feedstock=fs, feedstock_class=fc,
                    pyrolysis_temp_C=800.0, residence_time_h=1.0, activation="physical_steam",
                    activation_temp_C=1100.0, modification_class="none", bet_m2_g=s, v_total_cm3_g=vt,
                    v_micro_cm3_g=vmi, frac_pores_lt_2nm=round(vmi / vt, 3), pore_method="unknown",
                    pore_diam_avg_nm=d, C_wt_pct=C, O_wt_pct=O, elemental_basis="unknown",
                    notes="SI Table S3 (pores), Table S2 (EDX C/O)")
        for p, F in S5[name].items():
            eid = b.exp(sid, aid, p, f"{aid}_{p}", system="single_solute", matrix="deionized", temp_C=25.0,
                        dose_g_L=.05, equilibrium_reached=True, conc_unit="ug/L", c0_min=100.0, c0_max=100.0,
                        notes="dose series 0.05-0.5 g/L")
            _iso_dose(b, eid, "freundlich", F, 100.0, .05, .5, "ug/g", "ug/L", "SI Table S5")

    # ======================================================== B0159 Ardebilipour 2026 (ETI) microwave H3PO4 wood AC
    sid = b.study(study_id="B0159", scope="biochar", doi="10.1016/j.eti.2026.105048", first_author="Ardebilipour",
                  year=2026, journal="Environmental Technology & Innovation",
                  title="Microwave-assisted activated carbon from waste compressed wood for efficient PFOS removal "
                        "under neutral pH conditions", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=1, q_analytical=2, q_controls=0, q_characterisation=1, q_replication=1,
                  data_availability="supplementary",
                  notes="Waste compressed wood, 40 % H3PO4, microwave activation under N2 (optimised; 1226 m2/g). PFOS "
                        "only. Entered: the 5 h RSM runs from SI Table S4 (optimum contact 4.82 h). Isotherm fits not "
                        "entered (linear vs nonlinear Langmuir qmax 12.3 vs 60.9 mg/g; C0 range and dose not stated). "
                        "pHpzc not reported.")
    aid = b.ads(sid, 1, name_in_paper="Optimised microwave AC", adsorbent_class="activated_biochar",
                feedstock="waste compressed wood", feedstock_class="wood", activation="chemical_h3po4",
                modification_class="none", modifier_agent="40 % H3PO4, microwave", bet_m2_g=1226.0,
                pore_diam_avg_nm=2.43, notes="SI Table S3; EDS C 88.67 %, O 7.59 %")
    for k, (ph, dose, c0, r) in enumerate(((6.5, 1.1, 50.0, 47.41), (10.0, 1.1, 27.5, 47.75), (6.5, 2.0, 27.5, 65.87),
                                           (6.5, 1.1, 5.0, 70.07), (3.0, 1.1, 27.5, 84.10), (6.5, .2, 27.5, 41.48)),
                                          start=1):
        eid = b.exp(sid, aid, "PFOS", f"{aid}_r{k}", system="single_solute", matrix="deionized", ph=ph, temp_C=25.0,
                    dose_g_L=dose, contact_time_h=5.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=c0,
                    c0_max=c0)
        b.pt(eid, 1, c0=c0, removal_pct=r, dose_g_L=dose, value_qualifier="exact", source="supplementary",
             source_location="SI Table S4 (5 h runs)")

    # ======================================================== B0161 Coutinho 2025 (Biomass Bioenergy) luffa adsorbent
    sid = b.study(study_id="B0161", scope="biochar", doi="10.1016/j.biombioe.2025.108208", first_author="Coutinho",
                  year=2025, journal="Biomass and Bioenergy",
                  title="Enhanced removal of low-concentrations of PFOA from water and wastewater with a novel luffa "
                        "sponge-derived adsorbent: one-step synthesis", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=2, q_controls=1, q_characterisation=1, q_replication=1,
                  data_availability="in_paper",
                  notes="Luffa cylindrica fibres, H3PO4 (1:1) impregnation then 400 C 20 min in a charcoal-packed "
                        "(oxygen-limited) chamber (TCL1). PFOA isotherm 50-1523 ug/L, 0.4 g/L, pH 3.4, 22 C (Table 5; "
                        "Redlich-Peterson best, Freundlich/Langmuir entered). BET 487 m2/g, pore volume 0.277; pHpzc 3.4.")
    aid = b.ads(sid, 1, name_in_paper="TCL1", adsorbent_class="activated_biochar", feedstock="luffa sponge fibres",
                feedstock_class="crop_residue", pyrolysis_temp_C=400.0, residence_time_h=1 / 3,
                activation="chemical_h3po4", activation_temp_C=400.0, modification_class="none",
                modifier_agent="H3PO4 1:1", bet_m2_g=487.0, v_total_cm3_g=.277, ph_pzc=3.4, notes="Section 3.2")
    eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=3.4, temp_C=22.0,
                dose_g_L=.4, equilibrium_reached=True, conc_unit="ug/L", c0_min=50.0, c0_max=1523.0)
    _iso_pair(b, eid, [("freundlich", (133.9, .4218), .9868), ("langmuir", (2179.0, .02044), .9466)], 50.0, 1523.0,
              .4, "ug/g", "ug/L", "Table 5")

    # ======================================================== exclusions
    _ex(b, "B0142", "10.1016/j.dib.2019.104569", "Liu", 2019, "Data in Brief",
        "Data on removal kinetics of pharmaceutical compounds, artificial sweeteners, and perfluoroalkyl substances "
        "from water using a passive treatment system containing zero-valent iron and biochar", "column_only",
        "Data article for B0138 (same ZVI/biochar columns).")
    _ex(b, "B0162", "10.1016/j.envpol.2024.125237", "Pettersson", 2024, "Environmental Pollution",
        "Application of coniferous bark as sorbent material for per- and polyfluoroalkyl substances - A case study in Sweden", "column_only",
        "Raw pine/spruce bark (not biochar) in lab and field columns.")
    _ex(b, "B0163", "10.1016/j.watres.2023.120212", "Hakimabadi", 2023, "Water Research",
        "Factors affecting the adsorption of per- and polyfluoroalkyl substances (PFAS) by colloidal activated carbon",
        "not_biochar", "Commercial polymer-stabilised colloidal AC (PlumeStop); AC-extension candidate (7 PFAS "
        "including PFBA, PFPeA, PFBS).")
    _ex(b, "B0164", "10.1016/j.jhazmat.2026.141781", "Prola", 2026, "Journal of Hazardous Materials",
        "Toward improving porous carbon performance for adsorption of short-chain PFAS: Exploring the effects of S- "
        "and N-containing functional groups", "not_biochar",
        "S/N-functionalised commercial carbon black (Black Pearl 2000); PFBA/PFBS. AC-extension candidate.")
    _ex(b, "B0165", "10.1016/j.scitotenv.2023.166568", "Umeh", 2023, "Science of the Total Environment",
        "Multicomponent PFAS sorption and desorption in common commercial adsorbents", "not_biochar",
        "Commercial PAC, surface-modified organoclay and carbonaceous-clay amendment; AC-extension candidate.")
