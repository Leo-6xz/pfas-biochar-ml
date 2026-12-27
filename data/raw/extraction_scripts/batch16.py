"""Batch 16: B0128-B0134 (received 25 Dec 2026). B0120 was re-sent (identical file, already in batch15)."""
from batch6 import _iso_pair

EX = "exclude"


def _q(r):
    if r >= 99.5:
        return 99.5, "lower_bound"
    if r <= 2.0:
        return 2.0, "upper_bound"
    return r, "approximate"


def extract(b):
    # ======================================================== B0128 Christensen 2026 (EST) 17 waste-derived biochars
    sid = b.study(study_id="B0128", scope="biochar", doi="10.1021/acs.est.5c15517", first_author="Christensen",
                  year=2026, journal="Environmental Science & Technology",
                  title="Deciphering physicochemical principles guiding PFAS adsorption and thermal degradation on "
                        "regenerable waste-derived biochar", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=2, q_controls=2, q_characterisation=2, q_replication=1,
                  data_availability="supplementary",
                  notes="17 commercial/pilot/lab biochars + GAC. Screening: quaternary PFBA/PFBS/PFOA/PFOS 1 mg/L each, "
                        "0.5 g/L, pH 7.0, Milli-Q, 48 h, duplicate; removals digitised from Fig. 1b (vector figure, "
                        "pixel-calibrated on the 0-100 % ticks; >=99.5 % lower bound, <=2 % upper bound). Quaternary "
                        "PFOA/PFOS isotherms 0.5-20 mg/L each, up to 2 weeks (SI Table S14). Pore data t-plot (SI Table "
                        "S7); 'n.d.' micropore volumes for GF chars left blank. Gasification chars counted as "
                        "'activated' by the authors. SI Table S13 log Kd values not entered (units ambiguous vs mass "
                        "balance). Short-chain quaternary isotherm points (Fig. 5) not digitised.")
    # name: (cls, feedstock, fclass, T, activation, act_T, S, Smic, Vt, Vmic, C, H, N, S_, O, ash, note)
    A = {
        "GAC": ("activated_carbon_ref", "unknown", "unknown", None, "other", None, 649.3, .799, .232,
                (75.64, 1.22, .70, .79, 8.27), 13.4, "commercial GAC"),
        "WS-GH-BC": ("activated_biochar", "wheat straw pellets", "crop_residue", None, "other", None, 554.4, .319, .242,
                     (71.55, 1.47, .61, .15, 1.86), 24.4, "pilot gasification, high severity"),
        "WS-GL-BC": ("activated_biochar", "wheat straw pellets", "crop_residue", None, "other", None, 554.6, .264, .223,
                     (71.87, 1.45, .61, .12, 2.69), 23.3, "pilot gasification, low severity"),
        "SSR1:1KOH-BC": ("activated_biochar", "HTL sewage sludge residue", "sewage_sludge", 800.0, "chemical_koh", 800.0,
                         870.9, .830, .331, (38.91, 1.20, 1.38, .47, 12.75), 45.3,
                         "KOH 1:1, 800 C 1 h, HCl + water wash; pHpzc 3.9"),
        "WS-CO2-BC": ("activated_biochar", "wheat straw pellets", "crop_residue", 600.0, "physical_co2", 900.0, 449.1,
                      .265, .189, (68.35, .89, .89, .22, 9.72), 19.9, "WS-P-BC CO2-activated 900 C 1 h, 33 % burn-off"),
        "WS-GM-BC": ("activated_biochar", "wheat straw pellets", "crop_residue", None, "other", None, 290.0, .137, .110,
                     (68.66, 2.28, .64, .13, 10.13), 18.2, "pilot gasification, start-up (mixed residues)"),
        "SSR1:2KOH-BC": ("activated_biochar", "HTL sewage sludge residue", "sewage_sludge", 800.0, "chemical_koh", 800.0,
                         560.6, .447, .265, (22.26, 1.42, .78, .39, 9.93), 65.2, "KOH 1:2, 800 C 1 h, water wash"),
        "BW-FCP-BC": ("pristine_biochar", "beech wood timber", "wood", 710.0, "none", None, 171.2, .123, .088,
                      (82.74, 1.58, .41, .02, 7.24), 8.0, "flame-curtain pyrolysis 680-740 C"),
        "SW-P-BC": ("pristine_biochar", "spruce wood thinnings", "wood", 600.0, "none", None, 50.9, .085, .026,
                    (86.44, 1.91, .22, .01, 4.08), 7.3, "commercial pyrolysis ~600 C"),
        "CC-P-BC": ("pristine_biochar", "corn cob waste", "crop_residue", 550.0, "none", None, 77.0, .111, .051,
                    (57.90, 1.49, 1.35, .05, 22.78), 16.4, "commercial pyrolysis ~550 C, <15 min"),
        "BW-P-BC": ("pristine_biochar", "beech wood timber", "wood", 765.0, "none", None, 352.5, .176, .154,
                    (77.14, 1.47, .48, .05, 10.20), 10.7, "commercial pyrolysis 680-850 C, ~15 min"),
        "SS-P-BC": ("pristine_biochar", "secondary sewage sludge", "sewage_sludge", 650.0, "none", None, 35.3, .094, .006,
                    (26.60, .96, 2.94, .46, 5.93), 63.1, "commercial pyrolysis ~650 C, 20 min"),
        "GF-P300-BC": ("pristine_biochar", "grass fibre pulp", "grass", 300.0, "none", None, 2.9, .004, None,
                       (58.81, 5.73, 3.21, .13, 22.02), 10.1, "pilot pyrolysis 300 C; micropores n.d."),
        "GF-P800-BC": ("pristine_biochar", "grass fibre pulp", "grass", 800.0, "none", None, 12.2, .028, None,
                       (69.10, .90, 2.18, .05, 6.52), 21.2, "pilot pyrolysis 800 C; micropores n.d."),
        "HM-P-BC": ("pristine_biochar", "horse manure with deep litter", "manure", None, "none", None, 212.8, .153, .093,
                    (63.39, 1.29, 1.04, .38, 4.09), 29.8, "pilot pyrolysis, temperature not reported"),
        "GGSR-P-BC": ("pristine_biochar", "grain and grass seed residues", "crop_residue", None, "none", None, 30.1, .027,
                      .016, (69.78, 2.31, 2.86, .10, 6.27), 18.7, "commercial pyrolysis, temperature not reported"),
        "WS-P-BC": ("pristine_biochar", "wheat straw pellets", "crop_residue", 600.0, "none", None, 20.1, .036, .011,
                    (74.31, 1.53, .77, .17, 7.64), 15.6, "commercial pyrolysis ~600 C, 30 min"),
        "BW-BP-BC": ("pristine_biochar", "beech wood chips with bark", "wood", 700.0, "none", None, 17.6, .055, .010,
                     (87.59, 2.34, .34, .04, 3.97), 5.7, "lab pyrolysis 700 C 1.5 h"),
    }
    # Fig. 1b digitised removals (%): PFBA, PFBS, PFOA, PFOS
    R = {"GAC": (91.9, 99.5, 99.8, 99.8), "WS-GH-BC": (56.0, 97.4, 99.5, 99.8), "WS-GL-BC": (22.2, 87.8, 98.8, 99.8),
         "SSR1:1KOH-BC": (4.3, 51.5, 97.5, 99.8), "WS-CO2-BC": (6.4, 44.8, 94.9, 99.8),
         "WS-GM-BC": (7.7, 56.5, 79.1, 98.8), "SSR1:2KOH-BC": (2.4, 13.7, 27.3, 98.1),
         "BW-FCP-BC": (2.1, 11.9, 15.4, 92.1), "SW-P-BC": (1.9, 8.9, 15.9, 81.4), "CC-P-BC": (2.1, 11.2, 6.9, 85.9),
         "BW-P-BC": (5.2, 16.3, 5.5, 66.5), "SS-P-BC": (6.9, 8.3, 8.3, 61.9), "GF-P300-BC": (1.2, 10.0, 1.2, 63.9),
         "GF-P800-BC": (4.6, 2.2, 4.9, 59.6), "HM-P-BC": (5.0, 6.9, 11.4, 45.3), "GGSR-P-BC": (5.2, 4.9, 5.2, 29.4),
         "WS-P-BC": (6.6, 8.1, 6.6, 19.4), "BW-BP-BC": (3.6, 1.3, 4.1, 21.8)}
    S14 = {"GAC": {"PFOA": ((16.6, 33.8, .974), (13.8, .221, .990)), "PFOS": ((16.0, 78.0, .946), (34.4, .341, .954))},
           "WS-GH-BC": {"PFOA": ((8.55, 20.5, .956), (6.65, .196, .962)),
                        "PFOS": ((11.4, 18.6, .933), (11.8, .283, .944))},
           "WS-CO2-BC": {"PFOA": ((11.8, 1.68, .986), (6.13, .325, .986)),
                         "PFOS": ((15.1, 14.4, .948), (20.8, .415, .955))},
           "SSR1:1KOH-BC": {"PFOA": ((5.74, 3.39, .969), (3.66, .220, .963)),
                            "PFOS": ((24.9, 14.0, .964), (54.8, .568, .965))}}
    mix = dict(system="mixture", n_pfas_in_mixture=4, matrix="deionized", ph=7.0, temp_C=22.0, dose_g_L=.5,
               equilibrium_reached=True, conc_unit="mg/L")
    for n, (name, (cls, fs, fc, T, act, actT, s, vt, vmi, el, ash, note)) in enumerate(A.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, commercial=name in ("GAC",), feedstock=fs,
                    feedstock_class=fc, pyrolysis_temp_C=T, activation=act, activation_temp_C=actT,
                    modification_class="none", bet_m2_g=s, v_total_cm3_g=vt, v_micro_cm3_g=vmi,
                    frac_pores_lt_2nm=round(vmi / vt, 3) if vmi else None, pore_method="t-plot", C_wt_pct=el[0],
                    H_wt_pct=el[1], N_wt_pct=el[2], S_wt_pct=el[3], O_wt_pct=el[4], ash_wt_pct=ash,
                    elemental_basis="unknown", ph_pzc=3.9 if name == "SSR1:1KOH-BC" else None,
                    notes=note + "; SI Tables S2, S7-S9 (pHpzc of others 6.9-9.7, not tabulated)")
        for p, r in zip(("PFBA", "PFBS", "PFOA", "PFOS"), R[name]):
            eid = b.exp(sid, aid, p, f"{aid}_scr", contact_time_h=48.0, c0_min=1.0, c0_max=1.0, **mix)
            v, q = _q(r)
            b.pt(eid, 1, c0=1.0, removal_pct=v, dose_g_L=.5, value_qualifier=q, source="figure_digitized",
                 source_location="Fig. 1b (digitised)")
        for p, (L, F) in S14.get(name, {}).items():
            eid = b.exp(sid, aid, p, f"{aid}_iso", contact_time_h=336.0, c0_min=.5, c0_max=20.0, **mix)
            _iso_pair(b, eid, [("freundlich", F[:2], F[2]), ("langmuir", L[:2], L[2])], .5, 20.0, .5, "mg/g", "mg/L",
                      "SI Table S14 (quaternary)")
    b.note(sid, "caution", "Fig. 1b low bars (<10 %) carry ~+/-1 % digitising error; log Kd of those rows +/-0.1-0.2.")

    # ======================================================== B0129 Zhao 2026 (ChemComm) - oleic-acid carbon
    b.study(study_id="B0129", scope="biochar", doi="10.1039/d6cc03980d", first_author="Zhao", year=2026,
            journal="Chemical Communications", title="Interfacial carbonization synthesis of iron-doped carbon "
            "nanosheets for ultrafast perfluorooctanoic acid adsorption", screen_decision=EX,
            exclusion_reason="not_biochar", extractor="CL",
            notes="Fe-doped carbon nanosheets from FeCl3 + oleic acid (pure-chemical precursor); PFOA only.")

    # ======================================================== B0130 Aung 2022 (Water Res.) - columns
    b.study(study_id="B0130", scope="biochar", doi="10.1016/j.watres.2022.118146", first_author="Aung", year=2022,
            journal="Water Research", title="Leveraging DOM UV absorbance and fluorescence to accurately predict and "
            "monitor short-chain PFAS removal by fixed-bed carbon adsorbers", screen_decision=EX,
            exclusion_reason="column_only", extractor="CL",
            notes="Pilot columns and CD/PD-RSSCTs (biochar and GAC); breakthrough vs UVA/fluorescence only; no batch "
                  "partitioning data.")

    # ======================================================== B0131 Yang 2026 (EST) ZVI-loaded corn-stover biochar
    sid = b.study(study_id="B0131", scope="biochar", doi="10.1021/acs.est.6c03640", first_author="Yang", year=2026,
                  journal="Environmental Science & Technology",
                  title="Zerovalent iron-loaded biochar coupled with ball milling for perfluorooctanesulfonic acid "
                        "remediation: Synergistic capture and mechanochemical degradation", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1, q_characterisation=1,
                  q_replication=1, data_availability="supplementary",
                  notes="Corn stover +/- FeCl3 (1:1), 900 C 2 h (BC900, BC-ZVI). PFOS isotherms 40-200 umol/L (20-100 "
                        "mg/L), 1 g/L (SI Table S1, Text S6). BET 37.93 vs 388.37 m2/g; BC-ZVI pHzpc 6.0-6.5. BC900 "
                        "Langmuir did not converge.")
    for n, (name, cls, mod, agent, s, pzc, fits) in enumerate((
            ("BC900", "pristine_biochar", "none", None, 37.93, None, [("freundlich", (.03, 1.68), .97)]),
            ("BC-ZVI", "biochar_composite", "metal_oxide_fe", "FeCl3 (1:1 w/w) co-pyrolysis -> ZVI", 388.37, 6.25,
             [("freundlich", (27.53, .12), .99), ("langmuir", (56.01, .08), .92)])), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class=cls, feedstock="corn stover",
                    feedstock_class="crop_residue", pyrolysis_temp_C=900.0, residence_time_h=2.0, activation="none",
                    modification_class=mod, modifier_agent=agent, bet_m2_g=s, ph_pzc=pzc, particle_size_um=150.0,
                    notes="SI Text S1; main text (BET)")
        eid = b.exp(sid, aid, "PFOS", f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=25.0,
                    dose_g_L=1.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=20.0, c0_max=100.0)
        _iso_pair(b, eid, fits, 20.0, 100.0, 1.0, "mg/g", "mg/L", "SI Table S1")

    # ======================================================== B0132 Mai 2024 (NSE student manuscript)
    b.study(study_id="B0132", scope="biochar", doi="10.1002/nse2.20137", first_author="Mai", year=2024,
            journal="Natural Sciences Education", title="Cost effective and efficient technique for removing per- and "
            "polyfluoroalkyl substances in water", screen_decision=EX, exclusion_reason="other", extractor="CL",
            notes="Student manuscript; PFBS removal on CTAB-coated corn biochar reported without dose, initial "
                  "concentration or contact conditions ('varying amounts').")

    # ======================================================== B0133 Senofonte 2026 (New Biotechnol.)
    b.study(study_id="B0133", scope="biochar", doi="10.1016/j.nbt.2025.11.011", first_author="Senofonte", year=2026,
            journal="New Biotechnology", title="Studying biosorption materials for water PFAS removal in a "
                                                "flow-through configuration", screen_decision=EX,
            exclusion_reason="other", extractor="CL",
            notes="Pinewood gasification biochars in a recirculating flow-through column; PFOA/PFOS/PFTeDA only. "
                  "Freundlich fits (SI Table S5) reference earlier work, KF labelled L/g with no concentration range; "
                  "not usable.")

    # ======================================================== B0134 Kearns 2021 (Environ. Eng. Sci.) - columns
    b.study(study_id="B0134", scope="biochar", doi="10.1089/ees.2020.0173", first_author="Kearns", year=2021,
            journal="Environmental Engineering Science", title="Biochar water treatment for control of organic "
            "micropollutants with UVA surrogate monitoring", screen_decision=EX, exclusion_reason="column_only",
            extractor="CL",
            notes="RSSCT breakthrough of PFAS and other micropollutants on CAP/CPTA biochars and GAC; SI Table S4 "
                  "compares column vs batch use rates only (no Kd).")
