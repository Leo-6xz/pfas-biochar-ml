"""Screened-out studies S008, S009, S0011, S0012 (recorded for the PRISMA flow)."""


def extract(b):
    b.study(study_id="S008", scope="biochar", doi="10.1016/j.scitotenv.2020.144034", first_author="Sormo", year=2021,
            journal="Science of the Total Environment", title="Stabilization of PFAS-contaminated soil with activated biochar",
            screen_decision="exclude", exclusion_reason="not_aqueous", extractor="CL",
            notes="Soil-biochar batch leaching tests; biochar KF derived in the presence of soil with an assumed nF = 0.7. "
                  "No biochar-water batch data. Eight steam/CO2-activated waste-timber biochars are well characterised - "
                  "useful context for the activation discussion.")
    b.study(study_id="S009", scope="biochar", doi="10.1016/j.scitotenv.2024.170971", first_author="Sormo", year=2024,
            journal="Science of the Total Environment",
            title="Stabilization of PFAS-contaminated soil with sewage sludge- and wood-based biochar sorbents",
            screen_decision="exclude", exclusion_reason="not_aqueous", extractor="CL",
            notes="Up-flow soil column percolation tests. Clean-biochar Kd values are taken from Krahn et al. (2023) = S006, "
                  "so they would duplicate S006 (duplicate_data as a second reason).")
    b.study(study_id="S0011", scope="ac_extension", doi="10.1021/acsestwater.3c00507", first_author="Ilango", year=2023,
            journal="ACS ES&T Water", title="Enhanced Adsorption of Mixtures of Per- and Polyfluoroalkyl Substances in Water "
            "by Chemically Modified Activated Carbon", screen_decision="exclude", exclusion_reason="not_biochar",
            extractor="CL", notes="Goethite-coated GAC/PAC only, no biochar. Isotherms reported for total PFAS (sum of 13), "
                                  "per-compound data only in figures. Re-screen only if the scope widens to activated carbon.")
