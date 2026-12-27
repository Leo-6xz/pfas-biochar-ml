"""S003 Ramos, Schmidt, Xuan, Ashworth (2025) Biochar 7:56. 24 biochars (4 feedstocks x 6 temperatures)."""

# Table 1: name -> (pH, CEC, N, C, H, O, SSA, PV, PD, ash)
T1 = {
    "GC 300": (8.57, 19.3, 3.42, 51.1, 5.0, 22.3, 0.93, 0.006, 24.99, 29.35),
    "GC 400": (9.6, 16.12, 3.00, 49.4, 3.2, 17.3, 2.54, 0.009, 14.15, 29.35),
    "GC 500": (10.6, 4.1, 2.72, 49.1, 2.1, 14.3, 5.97, 0.002, 9.94, 32.59),
    "GC 600": (11.0, 4.0, 2.31, 47.4, 1.3, 13.4, 6.81, 0.002, 9.48, 33.56),
    "GC 700": (11.3, 6.0, 2.36, 51.4, 0.8, 14.1, 15.14, 0.024, 6.22, 35.10),
    "GC 800": (10.8, 9.5, 2.40, 51.0, 0.7, 14.8, 9.29, 0.018, 7.88, 34.78),
    "M 300": (9.0, 18.2, 1.00, 11.8, 1.3, 14.9, 2.83, 0.015, 21.18, 81.50),
    "M 400": (9.7, 11.7, 0.63, 8.3, 0.6, 8.7, 5.55, 0.021, 15.31, 86.32),
    "M 500": (10.1, 9.0, 0.62, 8.7, 0.5, 8.3, 8.17, 0.022, 10.63, 87.36),
    "M 600": (11.3, 4.4, 0.50, 8.1, 0.4, 8.3, 21.33, 0.032, 6.03, 88.66),
    "M 700": (11.8, 3.7, 0.35, 7.6, 0.2, 6.4, 32.97, 0.038, 4.56, 88.73),
    "M 800": (11.5, 2.6, 0.29, 7.6, 0.2, 6.7, 30.89, 0.035, 4.48, 91.45),
    "WS 300": (6.8, 9.0, 0.40, 67.1, 5.1, 26.9, 1.38, 0.005, 12.89, 2.33),
    "WS 400": (8.9, 2.2, 0.33, 78.8, 3.5, 16.1, 7.26, 0.008, 4.36, 2.10),
    "WS 500": (8.7, 0.5, 0.33, 87.2, 3.0, 10.4, 118.44, 0.040, 1.34, 2.34),
    "WS 600": (8.9, 0.5, 0.30, 89.8, 2.1, 7.0, 410.96, None, 1.25, 2.40),
    "WS 700": (9.6, 1.0, 0.33, 91.8, 1.1, 5.8, 142.07, 0.005, 1.27, 2.85),
    "WS 800": (10.0, 1.3, 0.43, 91.9, 0.7, 5.7, 185.03, None, 0.85, 3.07),
    "P 300": (7.7, 0.9, 0.18, 74.6, 5.3, 20.6, 2.49, 0.003, 5.04, 0.70),
    "P 400": (7.4, 0.6, 0.18, 79.0, 4.4, 15.6, 1.18, 0.002, 5.89, 0.95),
    "P 500": (8.0, 0.4, 0.20, 87.5, 2.3, 6.8, 645.48, 0.292, 1.34, 1.04),
    "P 600": (9.0, 0.5, 0.21, 88.7, 2.3, 5.6, 457.34, 0.187, 1.64, 1.20),
    "P 700": (9.7, 0.6, 0.16, 86.8, 1.3, 4.4, 465.48, 0.250, 1.58, 1.21),
    "P 800": (9.8, 0.6, 0.24, 94.3, 0.8, 3.9, 570.22, 0.237, 1.13, 1.33),
}
# Table S5 (validation biochars): (T, feedstock, class, pH, CEC, N, C, H, O, SSA, PV, PD, ash, commercial)
TS5 = {
    "Rogue": (900, "80 % softwood, 15 % hardwood, 5 % nutshell (Oregon Biochar Solutions)", "wood",
              8.22, 135, 0.81, 84, 0.83, 5.43, 553, 0.26, 1.89, 3.2, True),
    "Date palm leaf 800": (800, "date palm leaf", "crop_residue", 10.15, 8.40, 1.90, 65, 0.96, 6.20, 70, None, None, 25.5, False),
    "Pistachio shell 800": (800, "pistachio shell", "nutshell_husk", 9.39, 7.13, 0.73, 87, 0.98, 4.11, 67, None, None, 2.6, False),
    "Rice husk 400": (400, "rice husk", "nutshell_husk", 8.91, 11, 2.23, 57, 3.72, 18.8, 5.72, None, None, 28.3, False),
}
FEED = {"GC": ("grass clippings", "grass"), "M": ("manure", "manure"), "WS": ("walnut shell", "nutshell_husk"),
        "P": ("pine wood chips", "wood")}
CHARTNAME = {"GC": "Grass Clippings", "M": "Manure", "WS": "Walnut", "P": "Pine"}
# SI chart data (values cached in the SI .docx charts; 3-PFAS mixture, C0 50 ug/L, 1 g/L, DI)
PFBS24 = {'Walnut 300': 68.74, 'Walnut 400': 9.74, 'Walnut 500': 69.88, 'Walnut 600': 69.21, 'Walnut 700': 66.2,
          'Walnut 800': 70.95, 'Manure 300': 67.94, 'Manure 400': 65.74, 'Manure 500': 70.72, 'Manure 600': 68.22,
          'Manure 700': 72.0, 'Manure 800': 13.72, 'Pine 300': 5.14, 'Pine 400': 12.0, 'Pine 500': 67.98,
          'Pine 600': 71.45, 'Pine 700': 64.07, 'Pine 800': 50.73, 'Grass Clippings 300': 66.64,
          'Grass Clippings 400': 65.45, 'Grass Clippings 500': 64.67, 'Grass Clippings 600': 68.39,
          'Grass Clippings 700': 68.15, 'Grass Clippings 800': 64.93}
PFOS24 = {'Walnut 300': 72.99, 'Walnut 400': 69.66, 'Walnut 500': 76.55, 'Walnut 600': 70.23, 'Walnut 700': 62.62,
          'Walnut 800': 63.19, 'Manure 300': 74.26, 'Manure 400': 79.79, 'Manure 500': 78.2, 'Manure 600': 89.79,
          'Manure 700': 92.68, 'Manure 800': 90.53, 'Pine 300': 88.79, 'Pine 400': 85.68, 'Pine 500': 80.09,
          'Pine 600': 94.86, 'Pine 700': 96.79, 'Pine 800': 96.79, 'Grass Clippings 300': 70.79,
          'Grass Clippings 400': 68.45, 'Grass Clippings 500': 96.11, 'Grass Clippings 600': 86.79,
          'Grass Clippings 700': 91.33, 'Grass Clippings 800': 94.32}
# Dose series, 600 C biochars, 6-PFAS mixture at 50 ug/L each (SI Figure S1 chart data)
DOSES = [0.05, 0.1, 0.5, 1, 3, 5, 10]
DOSE = {'P': {'PFHxS': [56.64, 4.49, 15.6, 15.71, 23.66, 47.35, 76.52], 'PFBA': [57.02, 0.0, 0.0, 0.0, 0.0, 17.39, 48.4], 'PFOA': [48.68, 22.48, 16.06, 16.51, 31.67, 68.45, 81.82], 'PFOS': [15.92, 93.47, 90.84, 95.21, 94.45, 92.14, 93.35], 'PFNA': [71.6, 87.57, 95.49, 98.84, 99.2, 99.61, 98.8], 'PFBS': [50.97, 0.95, 4.09, 0.88, 4.16, 41.21, 60.42]},
        'M': {'PFHxS': [53.8, 55.4, 55.34, 57.23, 62.21, 67.01, 50.19], 'PFBA': [58.76, 62.35, 61.53, 52.92, 55.86, 57.05, 66.95], 'PFOA': [55.73, 50.94, 37.96, 41.13, 71.03, 71.67, 65.57], 'PFOS': [90.58, 94.5, 86.52, 92.23, 92.32, 79.71, 92.39], 'PFNA': [74.73, 84.93, 90.18, 91.35, 97.2, 81.62, 93.98], 'PFBS': [51.54, 49.82, 52.94, 47.78, 53.01, 53.12, 50.05]},
        'GC': {'PFHxS': [52.01, 55.62, 57.62, 48.46, 83.05, 84.72, 76.28], 'PFBA': [59.88, 62.04, 64.22, 54.87, 52.24, 58.92, 60.02], 'PFOA': [48.47, 41.16, 34.78, 37.44, 72.0, 83.22, 81.09], 'PFOS': [90.21, 93.88, 67.18, 94.26, 95.49, 96.21, 85.72], 'PFNA': [29.32, 69.06, 87.8, 34.71, 92.06, 97.01, 98.24], 'PFBS': [50.71, 51.27, 49.38, 41.73, 53.69, 48.93, 50.6]},
        'WS': {'PFHxS': [58.53, 84.98, 56.39, 64.91, 56.84, 62.5, 67.25], 'PFBA': [43.65, 55.89, 48.05, 53.05, 49.57, 45.29, 55.4], 'PFOA': [44.58, 41.58, 41.06, 66.21, 59.2, 75.62, 64.98], 'PFOS': [69.6, 88.52, 88.5, 88.03, 91.23, 92.13, 93.89], 'PFNA': [71.6, 87.57, 95.49, 98.84, 99.2, 99.61, 98.8], 'PFBS': [59.69, 57.3, 58.06, 60.51, 53.36, 61.08, 60.53]}}
VALID = {"Rogue": (98, 86), "Date palm leaf 800": (81, 68), "Pistachio shell 800": (55, 71), "Rice husk 400": (65, 77)}


def extract(b):
    sid = b.study(study_id="S003", scope="biochar", doi="10.1007/s42773-025-00436-4", first_author="Ramos", year=2025, journal="Biochar",
                  title="Biochar selection for removal of perfluoroalkyl substances from reclaimed water for agricultural irrigation",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="supplementary",
                  notes="24 biochars, Table 1. Removal values taken from chart data embedded in the SI .docx (exact). "
                        "Large inconsistencies between the 3-PFAS and 6-PFAS experiments for the same biochars; see log.")
    aid = {}
    n = 0
    for name, (pH, cec, N, C, H, O, ssa, pv, pd_, ash) in T1.items():
        f, T = name.split()
        n += 1
        aid[name] = b.ads(sid, n, name_in_paper=f"{name} C", adsorbent_class="pristine_biochar", feedstock=FEED[f][0],
                          feedstock_class=FEED[f][1], pyrolysis_temp_C=float(T), activation="none", modification_class="none",
                          bet_m2_g=ssa, v_total_cm3_g=pv, pore_diam_avg_nm=pd_, C_wt_pct=C, H_wt_pct=H, O_wt_pct=O,
                          N_wt_pct=N, ash_wt_pct=ash, elemental_basis="dry", particle_size_um=90.0,
                          notes=f"Table 1; biochar pH {pH}; CEC {cec} cmol/kg; single-point BET; washed with DI; <180 um")
    for name, (T, feed, fc, pH, cec, N, C, H, O, ssa, pv, pd_, ash, com) in TS5.items():
        n += 1
        aid[name] = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar", commercial=com, feedstock=feed,
                          feedstock_class=fc, pyrolysis_temp_C=float(T), activation="none", modification_class="none",
                          bet_m2_g=ssa, v_total_cm3_g=pv, pore_diam_avg_nm=pd_, C_wt_pct=C, H_wt_pct=H, O_wt_pct=O,
                          N_wt_pct=N, ash_wt_pct=ash, elemental_basis="dry",
                          notes=f"Table S5; biochar pH {pH}; CEC {cec}; Rogue pyrolysed '>900 C' (entered 900)")
    base = dict(matrix="deionized", ph=6.8, temp_C=22.0, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L",
                notes="pH not adjusted; suspensions pH 6.5-7.1 (entered 6.8). 24 h assumed sufficient (cited), not shown. "
                      "Room temperature (22 C assumed).")
    # 3-PFAS mixture screen (PFBS, PFOS, PFOA; PFOA values not reported)
    for name in T1:
        f, T = name.split()
        key = f"{CHARTNAME[f]} {T}"
        for p, val in (("PFBS", PFBS24[key]), ("PFOS", PFOS24[key])):
            eid = b.exp(sid, aid[name], p, f"{aid[name]}_mix3", system="mixture", n_pfas_in_mixture=3, dose_g_L=1.0, **base)
            b.pt(eid, 0, c0=50.0, removal_pct=val, value_qualifier="exact", source="supplementary",
                 source_location="SI chart 'Percent PFBS/PFOS Removal' (24 biochars), cached chart values")
    for name, (pfos, pfbs) in VALID.items():
        for p, val in (("PFOS", pfos), ("PFBS", pfbs)):
            eid = b.exp(sid, aid[name], p, f"{aid[name]}_mix3", system="mixture", n_pfas_in_mixture=3, dose_g_L=1.0, **base)
            b.pt(eid, 0, c0=50.0, removal_pct=val, value_qualifier="exact", source="table", source_location="Table 2")
    # dose series (600 C), 6-PFAS mixture -> dose-series isotherm per PFAS
    for f, series in DOSE.items():
        name = f"{f} 600"
        for p, vals in series.items():
            if f == "WS" and p == "PFNA":
                b.note(sid, "excluded", "Walnut-shell PFNA dose series duplicates the pine PFNA series in the SI; not entered.")
                continue
            eid = b.exp(sid, aid[name], p, f"{aid[name]}_mix6", system="mixture", n_pfas_in_mixture=6, dose_g_L=1.0,
                        **{**base, "notes": base["notes"] + " Dose series 0.05-10 g/L; per-point dose in points.dose_g_L."})
            for k, (d, r) in enumerate(zip(DOSES, vals)):
                b.pt(eid, k, c0=50.0, removal_pct=r, dose_g_L=d, value_qualifier="exact" if r > 0 else "upper_bound",
                     source="supplementary", source_location="SI Figure S1 chart data (dose series)",
                     notes="0 % removal reported" if r == 0 else None)
    b.note(sid, "inconsistency", "Same 600 C biochars give very different PFBS removal at 1 g/L in the 6-PFAS dose series "
                                 "(pine 0.9 %) and the 3-PFAS 24-biochar screen (pine 71 %). Dose series are non-monotonic "
                                 "(e.g. pine PFBA 57 % at 0.05 g/L, 0 % at 0.1-3 g/L). Treat S003 as lower quality; "
                                 "candidate for the quality-filter sensitivity analysis.")
    b.note(sid, "to_digitise", "Fig. 2 Langmuir isotherms (PFOA, PFOS, PFBS; 4 biochars) - Table S2 gives KL only, no qmax; "
                               "Fig. 3/4 wastewater-matrix removals (5 PFAS) - wastewater composition in Table S3.")
    b.note(sid, "excluded", "Regeneration experiments (thermal reactivation) excluded.")
