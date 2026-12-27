"""Batch 20: B0155, B0177-B0181, B0183, B0187, B0189, B0196 (received 25 Dec 2026).
B0184 (Zenodo dataset) is held back: the CSVs code the 7 sorbents as A-D/X-Z without a key."""
from batch6 import _iso_pair
from batch18 import _ex


def extract(b):
    # ======================================================== B0189 Kupryianchyk 2016 (Chemosphere) MW / PMW biochars
    sid = b.study(study_id="B0189", scope="biochar", doi="10.1016/j.chemosphere.2015.04.085",
                  first_author="Kupryianchyk", year=2016, journal="Chemosphere",
                  title="Treatment of sites contaminated with perfluorinated compounds using biochar amendment",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=2, q_controls=1,
                  q_characterisation=2, q_replication=1, data_availability="supplementary",
                  notes="Mixed-wood biochar (Pyreg, 700 C) and paper-mill-waste biochar (500 C, 30 min), ground <100 "
                        "um. Single-solute PFOS, PFOA, PFHxS isotherms at 0.1-10 ug/L: 0.1 g in 0.5 L (0.2 g/L) "
                        "deionised water + 100 mg/L NaN3, 14 d (SI Table S2; KF (ug/kg)/(ug/L)^n converted to ug/g). "
                        "Micropore volume = CO2 DFT pore volume (Table 1); N2 pore volume is smaller than the CO2 value "
                        "for MW as printed. Coal AC: all Ce < LOD (log KF > 5.60), not entered. Soil Kd data not "
                        "entered (soil-amendment matrix).")
    t1 = {"MW": ("mixed wood", "wood", 700.0, (53.2, .78, .27, 2.50), 4.93, 404.0, .140, .019,
                 {"PFOS": (4.61, .87), "PFOA": (3.02, .90), "PFHxS": (3.21, .88)}),
          "PMW": ("paper mill waste", "other", 500.0, (19.2, .50, .07, 9.40), 57.5, 13.2, .010, .091,
                  {"PFOS": (4.41, .64), "PFOA": (3.01, .73), "PFHxS": (3.18, .71)})}
    for n, (name, (fs, fc, T, el, ash, s, vco2, vn2, iso)) in enumerate(t1.items(), start=1):
        aid = b.ads(sid, n, name_in_paper=name, adsorbent_class="pristine_biochar", commercial=name == "MW",
                    feedstock=fs, feedstock_class=fc, pyrolysis_temp_C=T, residence_time_h=.5 if name == "PMW" else None,
                    activation="none", modification_class="none", bet_m2_g=s, v_micro_cm3_g=vco2,
                    v_total_cm3_g=vn2, pore_method="DFT/NLDFT", C_wt_pct=el[0], H_wt_pct=el[1], N_wt_pct=el[2],
                    O_wt_pct=el[3], ash_wt_pct=ash, elemental_basis="unknown", particle_size_um=100.0,
                    notes="Table 1 (biochar pH ~9.5; CO2-DFT micropore volume; N2 BET area and pore volume)")
        for p, (lk, nf) in iso.items():
            eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=20.0,
                        dose_g_L=.2, contact_time_h=336.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=.1,
                        c0_max=10.0, notes="100 mg/L NaN3")
            _iso_pair(b, eid, [("freundlich", (10 ** lk / 1000.0, nf), None)], .1, 10.0, .2, "ug/g", "ug/L",
                      "SI Table S2", ce_floor=.010)

    # ======================================================== exclusions
    for r in (
        ("B0155", "10.1016/j.jece.2026.122508", "Sforza", 2026, "Journal of Environmental Chemical Engineering",
         "Microalgal-based carbon encapsulated iron nanoparticles as novel adsorbents for PFAS removal: From dye "
         "proxies to target compounds", "not_biochar",
         "Hydrothermal carbonisation (225 C) of microalgae with iron: hydrochar-Fe composite, not pyrolysed."),
        ("B0177", "10.1016/j.jece.2026.126335", "Wang", 2027, "Journal of Environmental Chemical Engineering",
         "Predicting and exploring PFAS adsorption by biochar using interpretable machine learning coupled with "
         "crested porcupine optimizer", "secondary_data", "ML on literature data; comparator for this study."),
        ("B0178", "10.1016/j.seppur.2025.132089", "Jiang", 2025, "Separation and Purification Technology",
         "Prediction of perfluorooctanoic acid adsorption properties of porous carbon materials based on machine "
         "learning", "secondary_data", "ML + DFT on literature PFOA data; comparator."),
        ("B0179", "10.1016/j.wroa.2026.100587", "Fabregat-Palau", 2026, "Water Research X",
         "Distribution coefficients of PFAS in activated carbon: Literature evaluation and comparison of sorption data",
         "secondary_data", "Literature evaluation of AC Kd values; methodological reference for Kd harmonisation."),
        ("B0180", "10.1016/j.envres.2022.114286", "Karbassiyazdi", 2022, "Environmental Research",
         "XGBoost model as an efficient machine learning approach for PFAS removal: Effects of material "
         "characteristics and operation conditions", "secondary_data", "ML on literature data; comparator."),
        ("B0181", "10.1016/j.biortech.2026.134618", "Nosratabad", 2026, "Bioresource Technology",
         "Biomass-based adsorbents for PFAS remediation: From functionalization to disposal", "review", "Review."),
        ("B0183", "10.1016/j.eti.2017.11.005", "Omo-Okoro", 2018, "Environmental Technology & Innovation",
         "A review of the application of agricultural wastes as precursor materials for the adsorption of per- and "
         "polyfluoroalkyl substances", "review", "Review."),
        ("B0187", "10.1039/d6ra07028k", "Mohammadi", 2026, "RSC Advances",
         "Surface functionalization of coconut-shell-derived activated carbon with amine and surfactant groups for "
         "selective short-chain PFAS removal", "not_biochar",
         "Commercial coconut AC +/- amine/surfactant; PFBA/PFHxA data (AC-extension candidate)."),
        ("B0196", "10.1016/j.heliyon.2024.e25130", "Sadia", 2024, "Heliyon",
         "Sorption of per- and poly-fluoroalkyl substances and their precursors on activated carbon under realistic "
         "drinking water conditions", "not_biochar", "Commercial and reactivated GACs."),
    ):
        _ex(b, *r)
