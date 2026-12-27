"""Batch 10: B0076-B0086 (received 25 Dec 2026). B0085 moved to batch11 (full PDF re-sent)."""
from batch6 import _iso_pair

EX = "exclude"


def _q(v, hi=99.5):
    return (hi, "lower_bound") if v >= hi else (v, "exact")


def extract(b):
    # ======================================================== B0076 Rodrigo 2022 (Chemosphere) Douglas fir biochar + Fe3O4
    sid = b.study(study_id="B0076", scope="biochar", doi="10.1016/j.chemosphere.2022.136155", first_author="Rodrigo",
                  year=2022, journal="Chemosphere", title="Batch and fixed bed sorption of low to moderate concentrations "
                  "of aqueous per- and poly-fluoroalkyl substances (PFAS) on Douglas fir biochar and its Fe3O4 hybrids",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="supplementary",
                  notes="Commercial gasification biochar (Biochar Supreme, 900-1000 C, 1-10 s). Short-chain only as removal % "
                        "in Fig. 4g (PFBS, GenX; C0 1000 ug/L, 1 g/L, 25 C, 3 h); methods text says 1 ug/L for these tests "
                        "but caption and results say 1000 ug/L - 1000 used. Fig. 4h (IRMM-428 at 3.6-9.6 ng/L) not entered: "
                        "C0 below the stated LODs (15-20 ng/L), removal not quantifiable. Sips isotherms (Table S3) not "
                        "usable; PFOS/PFOA kinetic end points (Table S2) entered.")
    a1 = b.ads(sid, 1, name_in_paper="BC", adsorbent_class="pristine_biochar", commercial=True, feedstock="Douglas fir",
               feedstock_class="wood", pyrolysis_temp_C=950.0, activation="none", modification_class="none",
               bet_m2_g=700.0, v_total_cm3_g=.25, ph_pzc=9.2, C_wt_pct=81.5, H_wt_pct=2.1, N_wt_pct=1.2, O_wt_pct=13.0,
               ash_wt_pct=2.3, fe_wt_pct=.07, elemental_basis="unknown", particle_size_um=200.0,
               notes="Section 2.1 (~700 m2/g, porosity ~0.25 cm3/g; PZC from Karunanayake 2018)")
    a2 = b.ads(sid, 2, name_in_paper="Fe3O4/BC", adsorbent_class="biochar_composite", commercial=False,
               feedstock="Douglas fir", feedstock_class="wood", pyrolysis_temp_C=950.0, activation="none",
               modification_class="metal_oxide_fe", modifier_agent="FeCl3 + FeSO4 co-precipitation (Fe3O4)",
               bet_m2_g=310.0, v_total_cm3_g=.125, ph_pzc=6.5, C_wt_pct=46.7, H_wt_pct=1.5, N_wt_pct=.9, O_wt_pct=13.0,
               ash_wt_pct=30.5, fe_wt_pct=29.2, elemental_basis="unknown", particle_size_um=200.0, notes="Section 2.1")
    for aid, vals in ((a1, {"PFBS": 72.8, "HFPO-DA": 91.3}), (a2, {"PFBS": 82.2, "HFPO-DA": 72.8})):
        for p, r in vals.items():
            eid = b.exp(sid, aid, p, f"{aid}_1000", system="single_solute", matrix="deionized", ph=7.0, temp_C=25.0,
                        dose_g_L=1.0, contact_time_h=3.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=1000.0,
                        c0_max=1000.0, notes="C0 ambiguous (1 vs 1000 ug/L in methods vs caption); 1000 used")
            b.pt(eid, 1, c0=1000.0, removal_pct=r, dose_g_L=1.0, value_qualifier="approximate", source="figure_digitized",
                 source_location="Fig. 4g (digitised; median bar top across the bar width)")
    s2 = {a1: {"PFOS": [(1, .26), (500, 83.65), (1000, 179.77)], "PFOA": [(1, .05), (500, 128.96), (1000, 101.67)]},
          a2: {"PFOS": [(1, .09), (500, 329.6), (1000, 668.99)], "PFOA": [(500, 33.11), (1000, 107.34)]}}
    for aid, d in s2.items():
        for p, pts in d.items():
            eid = b.exp(sid, aid, p, f"{aid}_kin", system="single_solute", matrix="deionized", ph=7.0, temp_C=25.0,
                        dose_g_L=1.0, contact_time_h=3.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=1.0,
                        c0_max=1000.0, notes="0.5 g in 500 mL; final concentration after 180 min")
            for k, (c0, ce) in enumerate(pts, start=1):
                b.pt(eid, k, c0=float(c0), ce=ce, qe=round(c0 - ce, 2), qe_unit="ug/g", dose_g_L=1.0,
                     value_qualifier="exact", source="supplementary",
                     source_location="SI Table S2 (final concentration); qe by mass balance at 1 g/L")
    b.note(sid, "caution", "Fe3O4/BC PFOS at 500/1000 ug/L: Table S2 qexp (189/283 ug/g) vs mass balance (170/331) "
                           "differ by up to 17 %; mass balance used.")

    # ======================================================== B0077 Lu 2026 (Molecules) KOH bamboo biochars
    sid = b.study(study_id="B0077", scope="biochar", doi="10.3390/molecules31030568", first_author="Lu", year=2026,
                  journal="Molecules", title="Alkali-modified biochar derived from waste bamboo for PFOA adsorption",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="in_paper",
                  notes="PFOA only. Bamboo 500 C, KOH 1:4, activation 700/800/900 C 1.5 h, HCl washed. Isotherms 10 mg in "
                        "40 mL (0.25 g/L), C0 5-120 mg/L, 48 h, 25/35/45 C; pH of isotherms not stated (kinetics pH 3, "
                        "optimum pH 3) - pH 3 assumed. Langmuir qm (488 mg/g) slightly above the 480 mg/g mass-balance "
                        "maximum. pHpzc ~3.2 (KBC-900).")
    T1 = {700: (2398.6, .842, .468, 1.31, 2.3194), 800: (2896.7, .978, .521, 1.499, 2.4294),
          900: (2924.7, 1.0258, .554, 1.5798, 2.7626)}
    fits = {700: ((419.79, .354, .984), (113.053, .415, .988)), 800: ((456.04, .668, .983), (159.511, .414, .987)),
            900: ((487.89, 1.389, .982), (233.053, .422, .988))}
    for n, (T, (s, vmi, vme, vt, d)) in enumerate(T1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=f"KBC-{T}", adsorbent_class="activated_biochar", feedstock="waste bamboo",
                    feedstock_class="grass", pyrolysis_temp_C=500.0, residence_time_h=1.5, activation="chemical_koh",
                    activation_temp_C=float(T), modification_class="none", bet_m2_g=s, v_micro_cm3_g=vmi,
                    v_meso_cm3_g=vme, v_total_cm3_g=vt, pore_diam_avg_nm=d, frac_pores_lt_2nm=round(vmi / vt, 3),
                    pore_method="HK", ph_pzc=3.2 if T == 900 else None, notes="Table 1 (HK micropores, NLDFT total)")
        (qm, KL, r2L), (KF, nF, r2F) = fits[T]
        eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=3.0, temp_C=25.0,
                    dose_g_L=.25, contact_time_h=48.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=5.0,
                    c0_max=120.0, notes="isotherm pH assumed 3 (kinetics/optimum pH)")
        _iso_pair(b, eid, [("langmuir", (qm, KL), r2L), ("freundlich", (KF, nF), r2F)], 5.0, 120.0, .25, "mg/g", "mg/L",
                  "Table 3 (298 K)")

    # ======================================================== B0078 Skjennum 2024 (STOTEN) 23 sludge and wood biochars
    sid = b.study(study_id="B0078", scope="biochar", doi="10.1016/j.scitotenv.2024.177191", first_author="Skjennum",
                  year=2024, journal="Science of the Total Environment", title="The impact of biochar's physicochemical "
                  "properties on sorption of perfluorooctanoic acid (PFOA)", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=1, q_analytical=2, q_controls=1, q_characterisation=1, q_replication=0,
                  data_availability="in_paper",
                  notes="PFOA only, 5-point isotherms C0 1-5000 ug/L, 100 mg in 50 mL (2 g/L), MilliQ, 20 C, 14 d, no "
                        "pH control (biochar pH 7.5-12.1). Freundlich log KF in (ug/kg)/(ug/L)^nF (Table 2). CWC-600, "
                        "WT-600 and GW-MAP excluded (<=3 valid points, as by the authors). Pore volumes (CO2 <1.5 nm, N2 "
                        ">1.5 nm, DFT) only in Fig. 3 - not entered. LOQ 0.3 ng/L.")
    rows = [  # name, feedstock, class, T, logKF, nF, r2, ash, Ctot, N, H, Fe g/kg, Al g/kg, pH, zeta
        ("DSS-1-600", "digested sewage sludge + food waste", "sewage_sludge", 600, 3.27, .68, .96, 75.2, 13.1, 1.1, 1.6, 167, 57.0, 8.1, -19.3),
        ("DSS-1-700", "digested sewage sludge + food waste", "sewage_sludge", 700, 4.30, .65, .98, 93.4, 13.5, .8, 1.0, 180, 63.0, 10.4, -18.8),
        ("DSS-1-MAP", "digested sewage sludge + food waste", "sewage_sludge", 600, 3.36, .58, .88, 90.7, 20.7, .9, 1.7, 127, 58.0, 7.5, -15.6),
        ("DSS-2-500", "digested sewage sludge", "sewage_sludge", 500, 2.61, .84, 1.00, 65.6, 30.0, 2.5, 1.4, 66, 120.0, 8.1, -20.4),
        ("DSS-2-600", "digested sewage sludge", "sewage_sludge", 600, 4.28, .61, .99, 70.6, 28.0, 1.6, 1.7, 74.3, 136.7, 9.1, -24.1),
        ("DSS-2-700", "digested sewage sludge", "sewage_sludge", 700, 4.69, .65, .96, 73.4, 28.1, 1.3, 1.4, 76.0, 140.0, 8.7, -22.3),
        ("DSS-2-800", "digested sewage sludge", "sewage_sludge", 800, 5.69, .79, .97, 76.9, 27.7, .9, 1.3, 81.3, 150.0, 8.7, -23.2),
        ("LSS-600", "limed sewage sludge", "sewage_sludge", 600, 2.56, .89, .99, 75.6, 15.7, .9, 1.1, 26.0, 38.3, 10.7, -10.8),
        ("DWSS-600", "de-watered sewage sludge", "sewage_sludge", 600, 4.10, .60, .95, 65.4, 31.7, 1.6, 1.4, 20.0, 150.0, 9.7, -25.5),
        ("DWSS-700", "de-watered sewage sludge", "sewage_sludge", 700, 5.62, .76, .94, 69.8, 29.6, 1.1, 1.2, 23.0, 150.0, 9.1, -20.2),
        ("DWSS-800", "de-watered sewage sludge", "sewage_sludge", 800, 6.72, .89, .97, 69.9, 31.0, .8, 1.3, 35.0, 160.0, 8.9, -23.3),
        ("FWR-800", "food waste reject", "food_waste", 800, 3.35, .69, .98, 69.3, 32.0, .7, 1.1, 20.0, 39.7, 12.1, -13.6),
        ("CWC-700", "commercial softwood chips", "wood", 700, 3.84, .51, .86, 3.7, 91.0, .7, 1.0, .1, .2, 9.8, -18.5),
        ("CWC-750", "commercial softwood chips", "wood", 750, 4.54, .59, .92, 3.4, 90.0, .8, .7, .1, .1, 10.1, -17.7),
        ("WT-700", "waste timber", "wood", 700, 3.85, .55, .91, 11.3, 85.4, 1.5, 1.6, 5.1, 3.9, 11.4, -26.8),
        ("WT-800", "waste timber", "wood", 800, 4.13, .58, .92, 15.5, 85.0, 1.4, 1.5, 5.0, 4.1, 11.8, -16.3),
        ("WT-MAP", "waste timber", "wood", 600, 1.50, 1.07, .99, 22.9, 72.8, 2.5, 2.4, 10.4, 9.2, 9.2, -26.4),
        ("GW-500", "garden waste", "mixed", 500, 1.66, 1.08, .99, 40.2, 55.4, .9, 2.2, 17.3, 12.0, 9.6, -23.8),
        ("GW-600", "garden waste", "mixed", 600, 2.48, .73, .99, 34.8, 60.2, .8, 1.4, 19.7, 14.7, 11.4, -24.5),
        ("GW-800", "garden waste", "mixed", 800, 4.56, .60, .91, 33.8, 67.0, .8, 1.1, 15.0, 8.3, 12.1, -19.3)]
    for n, (nm, fs, fc, T, lk, nF, r2, ash, C, N, H, fe, al, ph, z) in enumerate(rows, start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar", feedstock=fs, feedstock_class=fc,
                    pyrolysis_temp_C=float(T), activation="none", modification_class="none", C_wt_pct=C, H_wt_pct=H,
                    N_wt_pct=N, ash_wt_pct=ash, fe_wt_pct=round(fe / 10, 2), elemental_basis="dry",
                    notes=f"Tables 1/3; biochar pH {ph}; zeta {z} mV (DI water); Al {al} g/kg; "
                          + ("microwave-assisted pyrolysis (MAP)" if "MAP" in nm else "Biogreen pyrolysis"))
        eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=20.0,
                    dose_g_L=2.0, contact_time_h=336.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=1.0,
                    c0_max=5000.0, notes=f"unbuffered; biochar pH {ph}")
        _iso_pair(b, eid, [("freundlich", (10 ** lk / 1000.0, nF), r2)], 1.0, 5000.0, 2.0, "ug/g", "ug/L",
                  "Table 2 (KF converted from ug/kg to ug/g)", ce_floor=.0003)
    for nm in ("CWC-600", "WT-600", "GW-MAP"):
        b.note(sid, "not_entered", f"{nm}: isotherm with <=3 valid points (Cw > Ci), excluded by the authors.")

    # ======================================================== B0079 Li 2026 (Environ Res) Zn/Fe/La sludge biochars, PFOS
    sid = b.study(study_id="B0079", scope="biochar", doi="10.1016/j.envres.2026.123801", first_author="Li", year=2026,
                  journal="Environmental Research", title="Optimized one-step pyrolysis synthesis of zinc-modified sludge "
                  "biochar for enhanced perfluorooctane sulfonate removal from water", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=1,
                  q_replication=1, data_availability="supplementary",
                  notes="PFOS only. Metal-chloride impregnated sewage sludge, one-step pyrolysis 500 C. Isotherms 1 g/L, "
                        "C0 0.1-100 mg/L, 8 h, room T; pH not stated for isotherms (pH-effect tests at 7.0). SI Table S4 "
                        "(Zn/Fe/La-SBC Langmuir) and Table S7 (SBC, 26%Zn/SBC). LOD <1 ug/L -> Ce floor 0.001 mg/L. "
                        "pHpzc 4.7 (SBC), 8.1 (26%Zn/SBC).")
    sb = [("SBC", "pristine_biochar", "none", None, 5.14, .016, 9.30, 4.7, [("langmuir", (11.94, .086), .957), ("freundlich", (.638, .818), .769)]),
          ("26%Zn/SBC", "modified_biochar", "metal_oxide_other", "ZnCl2 (26 wt% Zn)", 261.33, .202, 2.69, 8.1,
           [("langmuir", (60.14, 1.89), .928), ("freundlich", (10.43, .54), .862)]),
          ("Fe/SBC", "modified_biochar", "metal_oxide_fe", "FeCl3", 174.19, .170, 3.90, None, [("langmuir", (49.68, 1.31), .943)]),
          ("La/SBC", "modified_biochar", "metal_oxide_la_ce_zr", "LaCl3", 79.61, .081, 4.08, None, [("langmuir", (45.93, .91), .996)])]
    for n, (nm, cls, mod, ag, s, vt, d, pzc, ft) in enumerate(sb, start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, feedstock="municipal sewage sludge",
                    feedstock_class="sewage_sludge", pyrolysis_temp_C=500.0, activation="none", modification_class=mod,
                    modifier_agent=ag, bet_m2_g=s, v_total_cm3_g=vt, pore_diam_avg_nm=d, ph_pzc=pzc,
                    notes="SI Table S3; Zn/SBC row = 26 wt% Zn")
        eid = b.exp(sid, aid, "PFOS", f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=25.0,
                    dose_g_L=1.0, contact_time_h=8.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=.1, c0_max=100.0,
                    notes="pH not stated (other tests pH 7.0); room temperature")
        _iso_pair(b, eid, ft, .1, 100.0, 1.0, "mg/g", "mg/L", "SI Table S4/S7", ce_floor=.001)

    # ======================================================== B0080 Liu 2026 (Environ Res) Fe-N rice straw biochar, PFOS
    sid = b.study(study_id="B0080", scope="biochar", doi="10.1016/j.envres.2026.124799", first_author="Liu", year=2026,
                  journal="Environmental Research", title="Fe-N co-doped biochar: enhanced removal efficiency of PFOS",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=1, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="in_paper",
                  notes="PFOS only. Rice straw 600/800 C 2 h; K2FeO4 + melamine co-pyrolysis. Isotherm Fe/N-BC8 only, "
                        "15 mg in 30 mL (0.5 g/L), C0 0.2-1.5 mg/L, no pH adjustment. Langmuir KL = 133.94 L/ug "
                        "(Table 4) is implausible (saturation at any measurable Ce; inconsistent with the Freundlich fit) "
                        "-> rejected; Freundlich kept. PZC 7.75 (BC8), 7.59 (Fe/N-BC8).")
    b.ads(sid, 1, name_in_paper="BC8", adsorbent_class="pristine_biochar", feedstock="rice straw",
          feedstock_class="crop_residue", pyrolysis_temp_C=800.0, residence_time_h=2.0, activation="none",
          modification_class="none", bet_m2_g=12.95, ph_pzc=7.75, notes="Table 1 (pore volume 0.0002 cm3/g as printed)")
    a = b.ads(sid, 2, name_in_paper="Fe/N-BC8", adsorbent_class="modified_biochar", feedstock="rice straw",
              feedstock_class="crop_residue", pyrolysis_temp_C=800.0, residence_time_h=2.0, activation="none",
              modification_class="metal_oxide_fe", modifier_agent="K2FeO4 + melamine (Fe-N co-doping)", bet_m2_g=290.76,
              v_total_cm3_g=.126, pore_diam_avg_nm=1.739, ph_pzc=7.59, notes="Table 1")
    eid = b.exp(sid, a, "PFOS", f"{a}_iso", system="single_solute", matrix="deionized", temp_C=25.0, dose_g_L=.5,
                contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=200.0, c0_max=1500.0,
                notes="no pH adjustment; contact time assumed from kinetics (not restated)")
    _iso_pair(b, eid, [("freundlich", (374.22, .33), .942)], 200.0, 1500.0, .5, "ug/g", "ug/L",
              "Table 4 (Langmuir rejected, KL implausible)")

    # ======================================================== B0081 Mainali 2026 (JEM) 12 agricultural biochars, PFBA/PFBS
    sid = b.study(study_id="B0081", scope="biochar", doi="10.1016/j.jenvman.2026.129926", first_author="Mainali",
                  year=2026, journal="Journal of Environmental Management", title="Physicochemical properties of "
                  "agricultural biochar for the removal of perfluoroalkyl substances (PFAS) from aqueous solutions",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=2, q_controls=1,
                  q_characterisation=1, q_replication=2, data_availability="supplementary",
                  notes="4-PFAS mixture (PFBA 266, PFBS 333, PFOA 250, PFOS 320 ug/L), 0.01 g in 50 mL (0.2 g/L), "
                        "24 h, 21 C, no pH adjustment. Removal % in SI Table S3 (NS = not significant). -0 fast "
                        "pyrolysis ~500 C (cocoa shell slow pyrolysis); -1 KOH 1:3 at 800 C 2 h; -2 = -1 acid washed "
                        "(0.1 M HCl). Pore volume is total (NLDFT); no micropore volume.")
    sm = {"Willow": ("willow", "wood", (9.3, .010, .751), (169.0, .094, .573), (1085.5, .431, .579)),
          "Soy straw": ("soybean straw", "crop_residue", (19.5, .004, 2.020), (241.2, .092, 2.210), (1011.5, .397, .573)),
          "Switchgrass": ("switchgrass", "grass", (19.5, .027, 2.647), (45.0, .017, 2.211), (1258.7, .515, .600)),
          "Cocoa shell": ("cocoa shell", "nutshell_husk", (8.7, .018, 1.688), (39.4, .034, .704), (726.7, .289, .328))}
    ash = {"Willow": (7.8, 42.8, 3.6), "Soy straw": (10.7, 39.1, 5.5), "Switchgrass": (31.8, 60.5, 23.0),
           "Cocoa shell": (21.4, 43.5, 10.3)}
    chno = {"Willow": ((65.6, 5.6, 1.4, 19.6), (39.9, 1.4, 1.3, 14.6), (67.9, 2.5, 1.0, 25.1)),
            "Soy straw": ((57.3, 3.5, 1.0, 27.7), (48.1, 1.1, 1.1, 9.5), (73.9, 1.6, 1.0, 18.2)),
            "Switchgrass": ((52.1, 2.6, 1.0, 12.5), (24.7, 1.3, 1.0, 12.6), (52.8, 2.5, .4, 21.2)),
            "Cocoa shell": ((56.6, 2.2, 2.6, 11.3), (44.4, 1.2, 2.0, 8.8), (69.9, 2.0, 1.4, 16.4))}
    zeta = {"Willow": (-25.1, -41.5, -37.7), "Soy straw": (-28.7, -36.0, -32.2), "Switchgrass": (-25.1, -35.9, -16.8),
            "Cocoa shell": (-41.2, -28.8, -24.4)}
    S3 = {"Willow": ((2.4, 3.3, 2.5, None), (34.8, 11.0, 2.3, None), (99.5, 98.4, 44.2, 3.1)),
          "Soy straw": ((1.4, .4, .7, None), (24.2, 11.7, 3.3, None), (98.8, 98.0, 29.6, 3.8)),
          "Switchgrass": ((3.25, .7, 1.3, None), (94.8, 68.6, 2.6, None), (99.5, 99.3, 48.5, 3.1)),
          "Cocoa shell": ((3.4, .3, .2, None), (13.8, 1.1, 1.2, None), (98.3, 90.6, 22.7, 5.4))}
    c0s = {"PFOS": 320.0, "PFOA": 250.0, "PFBS": 333.0, "PFBA": 266.0}
    n = 0
    for fsn, (fs, fc, *tex) in sm.items():
        for k in range(3):
            n += 1
            s, vt, w = tex[k]
            C, H, N, O = chno[fsn][k]
            aid = b.ads(sid, n, name_in_paper=f"{fsn}-{k}", adsorbent_class="pristine_biochar" if k == 0 else
                        "activated_biochar", feedstock=fs, feedstock_class=fc,
                        pyrolysis_temp_C=500.0 if fsn != "Cocoa shell" else None,
                        activation="none" if k == 0 else "chemical_koh", activation_temp_C=None if k == 0 else 800.0,
                        modification_class="none", bet_m2_g=s, v_total_cm3_g=vt, pore_diam_avg_nm=w,
                        pore_method="DFT/NLDFT", zeta_mV=zeta[fsn][k], C_wt_pct=C, H_wt_pct=H, N_wt_pct=N, O_wt_pct=O,
                        ash_wt_pct=ash[fsn][k], elemental_basis="dry",
                        notes="Tables 1-2, 4; SI Table S2 (O by difference)" + ("; -2 = KOH + 0.1 M HCl wash" if k == 2 else ""))
            for p, r in zip(("PFOS", "PFOA", "PFBS", "PFBA"), S3[fsn][k]):
                eid = b.exp(sid, aid, p, f"{aid}_mix", system="mixture", n_pfas_in_mixture=4, matrix="deionized",
                            temp_C=21.0, dose_g_L=.2, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L",
                            c0_min=c0s[p], c0_max=c0s[p], notes="no pH adjustment")
                if r is None:
                    b.pt(eid, 1, c0=c0s[p], removal_pct=2.0, dose_g_L=.2, value_qualifier="upper_bound",
                         source="supplementary", source_location="SI Table S3 ('NS' - not significant; <= 2 % assumed)")
                else:
                    v, q = _q(r)
                    b.pt(eid, 1, c0=c0s[p], removal_pct=v, dose_g_L=.2, value_qualifier=q, source="supplementary",
                         source_location="SI Table S3")
    n += 1
    aid = b.ads(sid, n, name_in_paper="Activated Carbon", adsorbent_class="activated_carbon_ref", commercial=True,
                feedstock="unknown", feedstock_class="unknown", activation="other", modification_class="none",
                notes="commercial AC reference; not characterised")
    for p, r in zip(("PFOS", "PFOA", "PFBS", "PFBA"), (99.1, 97.9, 86.3, 10.7)):
        eid = b.exp(sid, aid, p, f"{aid}_mix", system="mixture", n_pfas_in_mixture=4, matrix="deionized", temp_C=21.0,
                    dose_g_L=.2, contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=c0s[p],
                    c0_max=c0s[p], notes="no pH adjustment")
        v, q = _q(r)
        b.pt(eid, 1, c0=c0s[p], removal_pct=v, dose_g_L=.2, value_qualifier=q, source="supplementary",
             source_location="SI Table S3")
    b.note(sid, "caution", "Switchgrass-0 has the same BET/DFT surface areas as Soy straw-0 (19.5/29.9 m2/g) and the "
                           "same zeta potential as Willow-0 (-25.1 mV); values entered as reported.")

    # ======================================================== B0082 Aljomard 2026 (Cleaner Water) shrimp-waste biochar, PFOA
    sid = b.study(study_id="B0082", scope="biochar", doi="10.1016/j.clwat.2026.100248", first_author="Aljomard",
                  year=2026, journal="Cleaner Water", title="PFAS remediation using engineered shrimp waste biochar: rapid "
                  "PFOA removal with mechanistic validation in synthetic and real wastewater", screen_decision="include",
                  extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1, q_characterisation=1,
                  q_replication=1, data_availability="in_paper",
                  notes="PFOA only. Shrimp waste 500 C 2 h, acid treated (M-BC). Isotherm 0.5 g/L, C0 1-100 mg/L, pH 5, "
                        "22 C, 150 rpm. Table 2 (Freundlich KF 33.9, nF 2.05 -> exponent 0.488). pHpzc 3.2 (BC), 3.0 "
                        "(M-BC).")
    b.ads(sid, 1, name_in_paper="BC", adsorbent_class="pristine_biochar", feedstock="shrimp shell waste",
          feedstock_class="food_waste", pyrolysis_temp_C=500.0, residence_time_h=2.0, activation="none",
          modification_class="none", bet_m2_g=6.1, v_total_cm3_g=.028, ph_pzc=3.2, notes="Table 1")
    a = b.ads(sid, 2, name_in_paper="M-BC", adsorbent_class="activated_biochar", feedstock="shrimp shell waste",
              feedstock_class="food_waste", pyrolysis_temp_C=500.0, residence_time_h=2.0, activation="chemical_acid_wash",
              modification_class="none", bet_m2_g=73.7, v_total_cm3_g=.308, ph_pzc=3.0, notes="Table 1; acid-treated")
    eid = b.exp(sid, a, "PFOA", f"{a}_iso", system="single_solute", matrix="deionized", ph=5.0, temp_C=22.0,
                dose_g_L=.5, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=1.0, c0_max=100.0,
                notes="contact time 24 h (final pH measured after 24 h)")
    _iso_pair(b, eid, [("freundlich", (33.9, round(1 / 2.05, 4)), .996), ("langmuir", (192.2, .138), .988)],
              1.0, 100.0, .5, "mg/g", "mg/L", "Table 2")

    # ======================================================== B0083 Ouyang 2026 (WASP) DADMAC bamboo biochar, PFOA
    sid = b.study(study_id="B0083", scope="biochar", doi="10.1007/s11270-026-09772-y", first_author="Ouyang", year=2026,
                  journal="Water, Air, & Soil Pollution", title="Study on adsorption performance and mechanism of diallyl "
                  "dimethyl ammonium chloride-modified moso bamboo biochar for perfluorooctanoic acid (PFOA)",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="in_paper",
                  notes="PFOA only. BBC 500 C; KBBC KOH 1:3 at 900 C; DBBC = KBBC + DADMAC. Isotherm DBBC only, 0.1 g/L, "
                        "C0 1-40 mg/L, pH 7.0, 15/25/35 C, 24 h. Table 3 Freundlich n (q = KF Ce^(1/n)). pHpzc ~4 (KBBC), "
                        "~8 (DBBC).")
    for n, (nm, cls, act, mod, C, O, N, s, v, d, pzc) in enumerate(
            [("BBC", "pristine_biochar", "none", "none", 92.6, 7.3, .1, 470.10, .0556, 2.6299, None),
             ("KBBC", "activated_biochar", "chemical_koh", "none", 87.2, 12.5, .2, 1250.04, .3416, 2.9291, 4.0),
             ("DBBC", "modified_biochar", "chemical_koh", "cationic_polymer", 85.0, 14.7, 1.2, 1067.68, .2792, 2.7737, 8.0)],
            start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class=cls, feedstock="moso bamboo", feedstock_class="grass",
                    pyrolysis_temp_C=500.0, activation=act, activation_temp_C=900.0 if act != "none" else None,
                    modification_class=mod, modifier_agent="DADMAC" if nm == "DBBC" else None, bet_m2_g=s,
                    v_total_cm3_g=v, pore_diam_avg_nm=d, pore_method="BJH", ph_pzc=pzc, C_wt_pct=C, O_wt_pct=O,
                    N_wt_pct=N, elemental_basis="unknown", notes="Table 1 (XPS/EDS composition; BJH pore volume)")
    eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=7.0, temp_C=25.0,
                dose_g_L=.1, contact_time_h=24.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=1.0, c0_max=40.0)
    _iso_pair(b, eid, [("langmuir", (115.2556, .9181), .9704), ("freundlich", (48.9039, round(1 / 3.5853, 4)), .8086)],
              1.0, 40.0, .1, "mg/g", "mg/L", "Table 3 (25 C)")

    # ======================================================== B0084 Wang 2025 (CEJ) Fe-amended bonechar, 7 PFAS
    sid = b.study(study_id="B0084", scope="biochar", doi="10.1016/j.cej.2025.165650", first_author="Wang", year=2025,
                  journal="Chemical Engineering Journal", title="Strong adsorption of anionic PFAS by iron-amended "
                  "graphitized bonechar: electrostatic bonding to iron oxide", screen_decision="include", extractor="CL",
                  q_equilibrium_verified=2, q_analytical=1, q_controls=2, q_characterisation=1, q_replication=1,
                  data_availability="supplementary",
                  notes="7-PFAS mixture, C0 2-250 ug/L each, 1 mL of 1 g/L suspension in 20 mL (0.0476 g/L), 48 h, "
                        "25 C, no pH adjustment. Linear log Kd (Table 2) and Freundlich (SI Table S7, KF (ug/kg)/(ug/L)^n). "
                        "Single-solute PFOA/PFBA/PFBS on BM-Fe (20-100 ug/L). BN 850 C bone meal + HCl; BM-Fe = HCl bone "
                        "meal + FeCl3, 850 C; BN-Fe = BN + FeCl3, 850 C; BD-Fe = commercial digestate biochar + HCl + "
                        "FeCl3, 850 C. pHpzc only in Fig. 6b (not entered). BN PFPeA log Kd 4.29 (R2 0.85); 3.9 for "
                        "2-100 ug/L.")
    T1 = {"BN": (65.3, 1.6, 19.0, 8.8, None, 626, 460, 4.3, "none", None),
          "BM-Fe": (42.0, 1.1, 18.3, 5.0, 17.3, 8.2, 60.9, 6.9, "metal_oxide_fe", "FeCl3 (alpha-Fe2O3 nanorods)"),
          "BN-Fe": (54.2, 1.2, 15.7, 5.6, 13.5, 186, 210, 5.1, "metal_oxide_fe", "FeCl3"),
          "BD-Fe": (53.4, .9, 13.0, 1.0, 8.2, 7.4, 72.6, 7.4, "metal_oxide_fe", "FeCl3")}
    ca = {"BN": .40, "BN-Fe": .65, "BM-Fe": .37, "BD-Fe": .84}
    logkd = {"BN": (3.36, 4.27, 4.29, 4.08, 4.31, 4.54, 5.02), "BM-Fe": (4.19, 4.67, 4.33, 4.39, 5.01, 5.15, 5.37),
             "BN-Fe": (4.28, 5.02, 4.51, 4.72, 5.15, 5.15, 5.21), "BD-Fe": (3.49, 4.23, 3.54, 4.08, 4.32, 4.40, 4.94)}
    r2kd = {"BN": (.90, .97, .85, .96, .98, .98, .88), "BM-Fe": (.95, .99, .96, .99, .97, .96, .98),
            "BN-Fe": (.98, .98, .99, .96, .97, .95, .96), "BD-Fe": (.97, .95, .97, .96, .96, .95, .98)}
    fr = {"BN": ((7.96e3, .65, .77), (3.79e4, .81, .98), (7.66e3, 1.01, .70), (2.76e4, .74, .91), (1.13e5, .63, .95), (8.39e4, .82, .97), (9.67e4, .98, .97)),
          "BM-Fe": ((1.09e4, 1.03, .99), (1.56e5, .74, .93), (5.27e4, .74, .94), (1.22e5, .66, .99), (2.02e5, .84, .96), (1.81e5, .96, .96), (2.69e5, .92, .98)),
          "BN-Fe": ((4.57e4, .79, .99), (1.96e5, .85, .98), (1.87e5, .57, .96), (2.68e5, .63, .99), (1.87e5, .93, .94), (2.38e5, .87, .94), (1.45e5, .95, .97)),
          "BD-Fe": ((7.39e3, .84, .97), (4.36e4, .74, .93), (2.27e4, .60, .90), (6.39e4, .58, .91), (1.40e5, .59, .98), (1.00e5, .75, .96), (7.99e4, 1.04, .96))}
    pf = ("PFBA", "PFBS", "PFPeA", "PFHxA", "PFOA", "6:2 FTS", "PFOS")
    dose = round(1 / 21, 4)
    for n, (nm, (C, H, O, N, fe, sn2, sco2, pn2, mod, ag)) in enumerate(T1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar" if mod == "none" else "biochar_composite",
                    feedstock="biogas digestate (commercial biochar)" if nm == "BD-Fe" else "bone meal",
                    feedstock_class="other" if nm != "BD-Fe" else "mixed", commercial=nm == "BD-Fe",
                    pyrolysis_temp_C=850.0, residence_time_h=1.0, activation="chemical_acid_wash", modification_class=mod,
                    modifier_agent=ag, bet_m2_g=float(sn2), co2_ssa_m2_g=sco2, pore_diam_avg_nm=pn2, C_wt_pct=C,
                    H_wt_pct=H, O_wt_pct=O, N_wt_pct=N, fe_wt_pct=fe, ca_wt_pct=ca[nm], elemental_basis="unknown",
                    notes="Table 1; SI Table S5")
        for i, p in enumerate(pf):
            eid = b.exp(sid, aid, p, f"{aid}_mix", system="mixture", n_pfas_in_mixture=7, matrix="deionized",
                        temp_C=25.0, dose_g_L=dose, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L",
                        c0_min=2.0, c0_max=250.0, notes="1 mL of 1 g/L suspension in 20 mL; no pH adjustment")
            KF, nn, r2f = fr[nm][i]
            _iso_pair(b, eid, [("linear", (10 ** logkd[nm][i] / 1000.0,), r2kd[nm][i]),
                               ("freundlich", (KF / 1000.0, nn), r2f)], 2.0, 250.0, dose, "ug/g", "ug/L",
                      "Table 2 / SI Table S7 (KF converted from ug/kg to ug/g)")
    a = f"{sid}_A2"
    for p, lk, r2 in (("PFOA", 5.06, .95), ("PFBA", 4.25, .99), ("PFBS", 4.88, .98)):
        eid = b.exp(sid, a, p, f"{a}_single", system="single_solute", matrix="deionized", temp_C=25.0, dose_g_L=dose,
                    contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=20.0, c0_max=100.0)
        _iso_pair(b, eid, [("linear", (10 ** lk / 1000.0,), r2)], 20.0, 100.0, dose, "ug/g", "ug/L", "Table 2 (single solute)")

    # B0085 Hu 2027: full PDF re-sent 25 Dec 2026 -> extracted in batch11.py

    # ======================================================== B0086 Nguyen 2026 (CEJ) custard apple seed biochars
    sid = b.study(study_id="B0086", scope="biochar", doi="10.1016/j.cej.2026.174172", first_author="Nguyen", year=2026,
                  journal="Chemical Engineering Journal", title="Optimization of custard apple (Annona squamosa L.) seed "
                  "biochar for PFOA adsorption: effects of acid, base, and metal salt modification",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=0, q_controls=1,
                  q_characterisation=1, q_replication=1, data_availability="supplementary",
                  notes="Seeds impregnated 1:3 with KOH/H3PO4/ZnCl2, 600 C, 2 M HCl wash. Isotherms 50 mg/L (0.05 g/L), "
                        "C0 2-40 mg/L, pH 4, 25 C, 2 h (Table 2). PFBA vs PFOA at 10 mg/L, 0.05 g/L, 40 mL, 2 h (Fig. S11 "
                        "/ section 3.8; pH not stated). PFOA quantified by fluorescence (LOQ 0.078 mg/L). pHpzc 9.4 "
                        "(ZCB; positively charged below pH 9.4).")
    S2 = {"CB": ("none", 3.01, 5.40, .6, .002, 14.71, 80.10, 2.79, 13.10, 4.01, None, ((60.7, .14, .990), (13.7, .377, .913))),
          "KCB": ("chemical_koh", 54.37, 5.54, 7.9, .046, 23.14, 11.34, 2.09, 86.30, .27, None, ((83.4, .19, .966), (22.5, .340, .843))),
          "PCB": ("chemical_h3po4", 1.74, 5.50, 689.2, .680, 3.40, 82.09, 3.77, 12.66, 1.48, None, ((134.8, .23, .991), (39.6, .330, .944))),
          "ZCB": ("chemical_zncl2", .63, 5.32, 825.7, .645, 3.12, 85.45, 2.01, 11.19, 1.35, 9.4, ((259.1, 1.55, .901), (133.7, .235, .912)))}
    pfba = {"CB": (41.5, 32.0), "KCB": (59.7, 35.2), "PCB": (77.1, 52.5), "ZCB": (100.0, 96.5)}
    for n, (nm, (act, ash, ph_, s, v, d, C, H, O, N, pzc, (L, F))) in enumerate(S2.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=nm, adsorbent_class="pristine_biochar" if act == "none" else "activated_biochar",
                    feedstock="custard apple seed", feedstock_class="food_waste", pyrolysis_temp_C=600.0,
                    activation=act, activation_temp_C=600.0 if act != "none" else None, modification_class="none",
                    bet_m2_g=s, v_total_cm3_g=v, pore_diam_avg_nm=d, ph_pzc=pzc, C_wt_pct=C, H_wt_pct=H, O_wt_pct=O,
                    N_wt_pct=N, ash_wt_pct=ash, elemental_basis="unknown", notes=f"SI Table S2; biochar pH {ph_}")
        eid = b.exp(sid, aid, "PFOA", f"{aid}_iso", system="single_solute", matrix="deionized", ph=4.0, temp_C=25.0,
                    dose_g_L=.05, contact_time_h=2.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=2.0, c0_max=40.0,
                    notes="initial pH 4")
        _iso_pair(b, eid, [("langmuir", L[:2], L[2]), ("freundlich", F[:2], F[2])], 2.0, 40.0, .05, "mg/g", "mg/L",
                  "Table 2", ce_floor=.078)
        for p, r in zip(("PFOA", "PFBA"), pfba[nm]):
            eid = b.exp(sid, aid, p, f"{aid}_10", system="single_solute", matrix="deionized", temp_C=25.0, dose_g_L=.05,
                        contact_time_h=2.0, equilibrium_reached=True, conc_unit="mg/L", c0_min=10.0, c0_max=10.0,
                        notes="pH not stated")
            v_, q_ = _q(r)
            b.pt(eid, 1, c0=10.0, removal_pct=v_, dose_g_L=.05, value_qualifier=q_, source="text",
                 source_location="Section 3.8 / SI Fig. S11")
    b.note(sid, "caution", "ZCB PFBA 96.5 % at 10 mg/L and 0.05 g/L implies q 193 mg/g and log Kd ~5.7 - exceptional for "
                           "PFBA; analytical method (fluorescence) unvalidated for PFBA. Keep, but flag for sensitivity.")
