"""Batch 2: S0012-S0018 (received 23 Dec 2026)."""
from pathlib import Path

import pandas as pd

SRC = Path(__file__).resolve().parents[1] / "source_tables"


def extract(b):
    # ---------------------------------------------------------------- S0012 Pranic 2025 (AC; widened scope only)
    sid = b.study(study_id="S0012", scope="ac_extension", doi="10.1021/acsestwater.5c00343", first_author="Pranic",
                  year=2025, journal="ACS ES&T Water", title="Temperature impacts PFAS Adsorption on Activated Carbon",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=2, q_analytical=1, q_controls=1,
                  q_characterisation=0, q_replication=1, data_availability="supplementary",
                  notes="Activated carbon only -> scope 'ac_extension' (used only with --scope all). 8-PFAS mixture "
                        "(~1000 ng/L each), GAC 1-30 mg/L, 60 d, 10/20/30 C, phosphate buffer pH 7.2. Raw qe/Ce points "
                        "from the SI Excel file (data/raw/source_tables/S0012_Pranic_2025_equilibrium.csv).")
    aid = b.ads(sid, 1, name_in_paper="Chemviron SRD (reagglomerated bituminous GAC)", adsorbent_class="activated_carbon_ref",
                commercial=True, feedstock="bituminous coal", feedstock_class="other", activation="physical_steam",
                modification_class="none", particle_size_um=725.0,
                notes="Thermally activated, 0.60-0.85 mm; BET/pHpzc not reported in this paper ('similar to F400')")
    eq = pd.read_csv(SRC / "S0012_Pranic_2025_equilibrium.csv")
    for (p, T), g in eq.groupby(["pfas", "temp_C"]):
        if p == "FOSA":
            continue
        eid = b.exp(sid, aid, "HFPO-DA" if p == "GenX" else p, f"{aid}_T{int(T)}", system="mixture", n_pfas_in_mixture=8,
                    matrix="synthetic_background", ph=7.2, ph_is_equilibrium=True, temp_C=float(T), na_mM=10.0, k_mM=5.0,
                    ionic_strength_mM=20.0, doc_mg_L=0.0, dom_type="none", contact_time_h=60 * 24.0,
                    equilibrium_reached=True, conc_unit="ng/L",
                    notes="5 mM Na2HPO4 + 5 mM KH2PO4 (I ~20 mM). Dose varies 1-30 mg/L per point (not given per point); "
                          "qe and Ce measured directly.")
        for k, r in enumerate(g.itertuples()):
            b.pt(eid, k, ce=r.ce_ng_L, qe=r.qe_ng_mg, qe_unit="ug/g", value_qualifier="exact", source="supplementary",
                 source_location="SI Excel 'Equilibrium data' (Fig. 1 points); qeq in ng/mg = ug/g")
    b.note(sid, "excluded", "FOSA points not entered (neutral sulfonamide; not in the PFAS descriptor table).")
    b.note(sid, "scope", "Only enters models with --scope all (widened-scope sensitivity analysis).")

    # ---------------------------------------------------------------- screened out / secondary sources
    b.study(study_id="S0013", scope="secondary_source", doi="10.1039/d5ra07898a", first_author="Lu", year=2025,
            journal="RSC Advances", title="Machine learning-based prediction and mechanistic insight into PFAS adsorption on "
            "carbon-based materials", screen_decision="exclude", exclusion_reason="secondary_data", extractor="CL",
            notes="Closest prior ML study (37 papers, 605 entries, random 80/20 split). Its SI reference list was used for "
                  "snowballing (data/snowball_candidates.csv).")
    b.study(study_id="S0014", scope="secondary_source", doi="10.1016/j.cej.2024.155456", first_author="Saeidi", year=2024,
            journal="Chemical Engineering Journal", title="A FAIR comparison of activated carbon, biochar, cyclodextrins, "
            "polymers, resins, and metal organic frameworks for the adsorption of per- and polyfluorinated substances",
            screen_decision="exclude", exclusion_reason="secondary_data", extractor="CL",
            notes="Compiled Kd at Ce = 1 +/- 0.3 ug/L for 44 PFAS (Table 2ES AC+BC). Biochar rows are mostly Krahn 2023 "
                  "(= S006). Use as an external benchmark for log Kd magnitudes, not as primary data. "
                  "Molecular-descriptor table (SI3) is a candidate consistent source for log D / molar volume.")
    b.study(study_id="S0015", scope="secondary_source", doi="10.1016/j.chemosphere.2024.142088", first_author="Behnami",
            year=2024, journal="Chemosphere", title="Treatment of aqueous per- and poly-fluoroalkyl substances: A review of "
            "biochar adsorbent preparation methods", screen_decision="exclude", exclusion_reason="review", extractor="CL",
            notes="Review; Tables 2-4 mined for primary biochar studies.")
    b.study(study_id="S0016", scope="secondary_source", doi="10.1007/s42773-024-00410-6", first_author="Wang", year=2025,
            journal="Biochar", title="Environmental behavior of per- and polyfluoroalkyl substances (PFASs) and the potential "
            "role of biochar for its remediation: a review", screen_decision="exclude", exclusion_reason="review",
            extractor="CL", notes="Review; Table 2 (original and modified biochars) mined for primary studies.")
    b.study(study_id="S0017", scope="biochar", doi="10.1016/j.cej.2025.160192", first_author="Ilango", year=2025,
            journal="Chemical Engineering Journal", title="Enhanced removal of PFAS in water using activated ZIF-8 carbons: "
            "High adsorption efficiency, repeatable regenerability and reusability", screen_decision="exclude",
            exclusion_reason="not_biochar", extractor="CL",
            notes="MOF (ZIF-8)-derived porous carbons; neither biochar nor conventional activated carbon.")
    b.study(study_id="S0018", scope="biochar", doi="10.1016/j.chemosphere.2021.131622", first_author="Vo", year=2022,
            journal="Chemosphere", title="Biochar sorption of perfluoroalkyl substances (PFASs) in aqueous film-forming "
                                         "foams-impacted groundwater: Effects of PFASs properties and groundwater chemistry",
            screen_decision="exclude", exclusion_reason="column_only", extractor="CL",
            notes="Sugarcane-bagasse biochar in RSSCT columns; log Kd from breakthrough at 8 h (near-equilibrium), 19 PFAS, "
                  "4 AFFF groundwaters with DOM/SUVA/pH/salinity. Batch data 'not shown'. Highly relevant to H3/DOC -> "
                  "kept on the column-study list for a possible dynamic extension.")
    b.note("S0018", "column_list", "Candidate for a sensitivity analysis treating column-derived Kd as equilibrium Kd.")
    b.note("S004", "update", "S004 identified via S0013 SI ref. [14]: Zhang D, He Q, Wang M, et al., Environ. Technol. 2021, "
                             "42(12), 1798-1809 (online 2019; DOI 10.1080/09593330.2019.1680744 per S0014 Table 2ES).")
