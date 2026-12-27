"""Batch 19: B0166-B0174 (received 25 Dec 2026). No biochar in any paper; all excluded."""
from batch18 import _ex

ROWS = [
    ("B0166", "10.1016/j.molliq.2026.129922", "Chu", 2026, "Journal of Molecular Liquids",
     "Temperature-dependent adsorption of perfluorobutanesulfonic acid (PFBS) on activated carbon: Comparison of "
     "isotherm models", "not_biochar", "Isotherm re-modelling of PFBS on Calgon Filtrasorb 400 (secondary data on a "
     "commercial coal AC)."),
    ("B0167", "10.1016/j.jhazmat.2023.131688", "Gorji", 2023, "Journal of Hazardous Materials",
     "Sorption affinity and mechanisms of per-and polyfluoroalkyl substances (PFASs) with commercial sorbents: "
     "Implications for passive sampling", "not_biochar",
     "11 commercial sorbents (cyclodextrin polymer, ion-exchange/HLB polymers, one coconut AC); log Kd tables in SI "
     "xlsx. Possible AC-extension source (coconut charcoal only)."),
    ("B0168", "10.1016/j.envpol.2021.118603", "Ramos", 2022, "Environmental Pollution",
     "Enhanced removal of per- and polyfluoroalkyl substances in complex matrices by polyDADMAC-coated regenerable "
     "granular activated carbon", "not_biochar", "Commercial GAC (F400) +/- polyDADMAC; AC-extension candidate."),
    ("B0169", "10.1016/j.watres.2025.123758", "Cao", 2025, "Water Research",
     "PFAS removal from reverse osmosis and nanofiltration brine by granular activated carbon: Thermodynamic "
     "insights into salinity effects", "not_biochar",
     "Bituminous coal GAC (Filtrasorb 200) in RO/NF brine; figure source data in SI xlsx. AC-extension candidate for "
     "the salinity (H3) question."),
    ("B0170", "10.1016/j.chemosphere.2025.144257", "Amirfakhri", 2025, "Chemosphere",
     "Enhanced PFBS adsorption via silver-impregnated activated carbon: Mechanistic insights and thermodynamic "
     "analysis", "not_biochar", "Commercial GAC (Thermo Fisher) +/- Ag impregnation; PFBS."),
    ("B0171", "10.1016/j.watres.2026.127210", "Seenthia", 2027, "Water Research",
     "Performance of N-functionalized activated carbons for enhanced removal of short- and ultrashort-chain PFAS",
     "not_biochar", "N-functionalised commercial F400; PFBA/PFPeA/PFBS and ultrashort-chain. AC-extension candidate."),
    ("B0172", "10.1016/j.rineng.2026.110662", "Li", 2026, "Results in Engineering",
     "Surface modification of activated carbon for enhanced PFAS adsorption and regeneration", "not_biochar",
     "Commercial GACs (Watts A9231, Calgon) +/- PDADMAC; batch and RSSCT."),
    ("B0173", "10.1016/j.jwpe.2026.111232", "Sun", 2026, "Journal of Water Process Engineering",
     "Pore structure reconstruction of residual carbon from coal gasification slag and its application on "
     "perfluorooctanoic acid removal from tap water", "not_biochar", "Coal gasification slag carbon; PFOA."),
    ("B0174", "10.1016/j.seppur.2026.140800", "Park", 2027, "Separation and Purification Technology",
     "Simultaneous removal of PFAS, PPCPs, and pesticides from aqueous solutions using PET-derived carbonaceous "
     "adsorbents", "not_biochar", "Waste-PET-derived carbons (pyrolysis +/- KOH/K2CO3); not biomass."),
]


def extract(b):
    for r in ROWS:
        _ex(b, *r)
