"""Batch 21: B0197-B0204, B0206 (received 25 Dec 2026). All commercial activated carbons; all excluded."""
from batch18 import _ex

ROWS = [
    ("B0197", "10.1016/j.chemosphere.2024.143320", "Han", 2024, "Chemosphere",
     "Causative mechanisms limiting the removal efficiency of short-chain per- and polyfluoroalkyl substances (PFAS) "
     "by activated carbon", "not_biochar", "Sigma-Aldrich activated charcoal; short- vs long-chain mechanisms."),
    ("B0198", "10.1016/j.jece.2026.124700", "Fabregat-Palau", 2026, "Journal of Environmental Chemical Engineering",
     "Kinetic and isotherm insights on PFAS sorption to commercial colloidal and powdered activated carbons",
     "not_biochar", "Commercial colloidal and powdered ACs; PFBA/PFPeA/PFHxA/PFBS isotherms (AC-extension candidate)."),
    ("B0199", "10.1016/j.envpol.2026.129452", "Wang", 2026, "Environmental Pollution",
     "Interfacial polarity matching governs chain-length-dependent adsorption of perfluoroalkyl carboxylic acids on "
     "activated carbon", "not_biochar", "Commercial powdered AC + polydopamine/alkylamine coatings."),
    ("B0200", "10.1016/j.cej.2026.178076", "Pranic", 2026, "Chemical Engineering Journal",
     "Which natural organic matter components limit PFAS removal by activated carbon?", "not_biochar",
     "Chemviron SRD GAC with NOM fractions (H3b-relevant AC-extension candidate)."),
    ("B0201", "10.1016/j.jece.2024.112082", "Zhang", 2024, "Journal of Environmental Chemical Engineering",
     "The influence of nitrogen-containing functional groups and pore structure on the adsorption of per- and "
     "polyfluoroalkyl substances in ultrapure and real water", "not_biochar",
     "Thermally N-modified commercial AC (AC400/600/800)."),
    ("B0202", "10.1016/j.chemosphere.2024.143889", "Pranic", 2025, "Chemosphere",
     "Kinetic and isotherm study for the adsorption of per- and polyfluoroalkyl substances (PFAS) on activated "
     "carbon in the low ng/L range", "not_biochar",
     "Commercial coconut-shell (Jacobi) and reagglomerated (Chemviron SRD) GACs at ng/L; AC-extension candidate."),
    ("B0203", "10.1016/j.watres.2024.121919", "Huang", 2024, "Water Research",
     "Comparison of perfluoroalkyl substance adsorption performance by inorganic and organic silicon modified "
     "activated carbon", "not_biochar", "Si-modified commercial GAC."),
    ("B0204", "10.1016/j.jwpe.2024.105585", "Sim", 2024, "Journal of Water Process Engineering",
     "Amplified efficacy of short-chain perfluoroalkyl substances removal with nanofiltration-magnetic activated "
     "carbon integration", "not_biochar", "Magnetic commercial PAC + nanofiltration."),
    ("B0206", "10.1016/j.jwpe.2024.105703", "Shahrokhi", 2024, "Journal of Water Process Engineering",
     "Comparative assessment of activated carbon and anion exchange resin for short- and long-chain per- and "
     "poly-fluoroalkyl substances sorption: Insight into performance and mechanism", "not_biochar",
     "Commercial PAC vs A520E resin; PFBA/PFBS (AC-extension candidate)."),
]


def extract(b):
    for r in ROWS:
        _ex(b, *r)
