"""Single source of truth for the extraction schema.

Five linked tables (one sheet each in the extraction workbook):

    studies      one row per publication
    adsorbents   one row per distinct material characterised in a study
    experiments  one row per (adsorbent x PFAS x water-chemistry condition set)
    isotherms    reported isotherm parameters for an experiment (optional)
    points       individual equilibrium / single-point observations for an experiment

`priority` drives the coverage matrix and the pilot go/no-go decision:
    core         needed for the primary response (log Kd at fixed Ce) or for grouping
    hypothesis   needed for a specific WP4 hypothesis test
    optional     useful context
"""
from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd


@dataclass(frozen=True)
class Col:
    name: str
    dtype: str  # str | float | int | bool | date
    unit: str = ""
    priority: str = "optional"
    allowed: tuple[str, ...] = field(default_factory=tuple)
    description: str = ""
    note: str = ""


# ----------------------------------------------------------------------------- vocabularies
ADSORBENT_CLASS = (
    "pristine_biochar", "activated_biochar", "modified_biochar", "biochar_composite",
    "activated_carbon_ref", "other_ref",
)
FEEDSTOCK_CLASS = (
    "wood", "crop_residue", "grass", "nutshell_husk", "manure", "sewage_sludge",
    "food_waste", "algae", "mixed", "other", "unknown",
)
ACTIVATION = (
    "none", "physical_steam", "physical_co2", "physical_air", "chemical_koh", "chemical_naoh",
    "chemical_h3po4", "chemical_zncl2", "chemical_acid_wash", "thermal_post_treatment", "other",
)
MODIFICATION_CLASS = (
    "none",
    "metal_oxide_fe", "metal_oxide_al", "metal_oxide_la_ce_zr", "metal_oxide_other",
    "amine_or_quaternary_ammonium", "cationic_surfactant", "cationic_polymer",
    "chitosan_or_biopolymer", "clay_or_mineral_composite", "carbon_nanomaterial_composite",
    "heteroatom_doping_n_s", "oxidation", "reduction_or_deoxygenation", "other",
)
MATRIX = (
    "deionized", "synthetic_background", "groundwater", "surface_water", "drinking_water",
    "wastewater_effluent", "landfill_leachate", "afff_impacted", "other",
)
DATA_SOURCE = ("table", "text", "figure_digitized", "supplementary", "author_provided", "isotherm_params")
FREUNDLICH_CONV = ("exponent_on_Ce", "n_in_1_over_n")
# exponent_on_Ce : the number entered is the power applied to Ce directly (q = KF*Ce^x),
#                  i.e. the paper tabulates "1/n" or "nF"/"n" in q = KF*Ce^n.
# n_in_1_over_n  : the paper writes q = KF*Ce^(1/n) and tabulates n itself.

# ----------------------------------------------------------------------------- tables
STUDIES = [
    Col("study_id", "str", priority="core", description="Unique ID, e.g. S001"),
    Col("doi", "str", priority="core"),
    Col("first_author", "str", priority="core"),
    Col("year", "int", priority="core", description="Publication year (online first). Used for temporal hold-out."),
    Col("journal", "str"),
    Col("title", "str"),
    Col("screen_decision", "str", priority="core", allowed=("include", "exclude", "pending")),
    Col("scope", "str", priority="core", allowed=("biochar", "ac_extension", "secondary_source"),
        description="biochar = core corpus; ac_extension = activated-carbon-only study kept for the widened-scope "
                    "sensitivity analysis; secondary_source = review/compilation used for snowballing only"),
    Col("exclusion_reason", "str", allowed=("no_quantitative_data", "not_biochar", "not_aqueous",
                                            "degradation_only", "duplicate_data", "review", "column_only",
                                            "secondary_data", "other")),
    Col("extractor", "str", priority="core", description="Initials of extractor"),
    Col("second_extractor", "str", description="Initials if this study is in the dual-extraction subset"),
    Col("q_equilibrium_verified", "int", unit="0-2", priority="core",
        description="Quality: 0 not shown, 1 stated, 2 kinetics shown reaching plateau"),
    Col("q_analytical", "int", unit="0-2", priority="core",
        description="Quality: 0 unclear method, 1 LC-MS/MS or equivalent, 2 plus isotope-labelled internal standards"),
    Col("q_controls", "int", unit="0-2", priority="core",
        description="Quality: 0 none, 1 sorbent-free controls, 2 controls plus mass-balance or recovery reported"),
    Col("q_characterisation", "int", unit="0-2", priority="core",
        description="Quality: 0 BET only or none, 1 BET+pore volume, 2 plus pore-size distribution and pHpzc/zeta"),
    Col("q_replication", "int", unit="0-2", priority="core",
        description="Quality: 0 none, 1 duplicates, 2 triplicates with error bars"),
    Col("data_availability", "str", allowed=("in_paper", "supplementary", "on_request", "repository")),
    Col("notes", "str"),
]

ADSORBENTS = [
    Col("adsorbent_id", "str", priority="core", description="Unique within study, e.g. S001_A1"),
    Col("study_id", "str", priority="core"),
    Col("name_in_paper", "str", priority="core"),
    Col("adsorbent_class", "str", priority="core", allowed=ADSORBENT_CLASS),
    Col("commercial", "bool"),
    Col("feedstock", "str", description="As stated, e.g. 'Douglas fir chips'"),
    Col("feedstock_class", "str", priority="core", allowed=FEEDSTOCK_CLASS),
    Col("pyrolysis_temp_C", "float", "degC", "core"),
    Col("residence_time_h", "float", "h"),
    Col("activation", "str", priority="core", allowed=ACTIVATION),
    Col("activation_temp_C", "float", "degC"),
    Col("modification_class", "str", priority="hypothesis", allowed=MODIFICATION_CLASS,
        description="Primary post-pyrolysis modification. Use 'none' for pristine."),
    Col("modifier_agent", "str", description="e.g. FeCl3, CTAB, PEI, La(NO3)3"),
    Col("modifier_loading_wt_pct", "float", "wt%"),
    Col("bet_m2_g", "float", "m2/g", "core", description="N2 BET specific surface area"),
    Col("co2_ssa_m2_g", "float", "m2/g", "optional", description="CO2 (273 K) surface area if reported"),
    Col("v_total_cm3_g", "float", "cm3/g", "hypothesis"),
    Col("v_micro_cm3_g", "float", "cm3/g", "hypothesis", note="Record method in pore_method"),
    Col("v_meso_cm3_g", "float", "cm3/g", "hypothesis"),
    Col("pore_diam_avg_nm", "float", "nm", "hypothesis"),
    Col("frac_pores_lt_2nm", "float", "0-1", "hypothesis", description="From PSD if given"),
    Col("pore_method", "str", allowed=("t-plot", "DFT/NLDFT", "BJH", "HK", "DR", "other", "unknown")),
    Col("ph_pzc", "float", "pH units", "hypothesis"),
    Col("zeta_mV", "float", "mV", "hypothesis"),
    Col("zeta_at_pH", "float", "pH units", "hypothesis", note="pH at which zeta was measured"),
    Col("C_wt_pct", "float", "wt%", "hypothesis"),
    Col("H_wt_pct", "float", "wt%", "hypothesis"),
    Col("O_wt_pct", "float", "wt%", "hypothesis", note="Note if O by difference in notes"),
    Col("N_wt_pct", "float", "wt%", "hypothesis"),
    Col("S_wt_pct", "float", "wt%"),
    Col("ash_wt_pct", "float", "wt%", "hypothesis"),
    Col("fe_wt_pct", "float", "wt%"),
    Col("ca_wt_pct", "float", "wt%"),
    Col("elemental_basis", "str", allowed=("dry", "dry_ash_free", "unknown")),
    Col("anion_exchange_capacity_umol_g", "float", "umol/g"),
    Col("particle_size_um", "float", "um", description="Median or midpoint of sieve range"),
    Col("notes", "str"),
]

EXPERIMENTS = [
    Col("experiment_id", "str", priority="core", description="e.g. S001_E01"),
    Col("study_id", "str", priority="core"),
    Col("adsorbent_id", "str", priority="core"),
    Col("pfas", "str", priority="core", description="Abbreviation matching data/reference/pfas_descriptors.csv"),
    Col("condition_set_id", "str", priority="hypothesis",
        description="Same value for experiments in one study that share adsorbent AND water chemistry, "
                    "differing only in PFAS. Enables within-study short-vs-long contrasts."),
    Col("system", "str", priority="core", allowed=("single_solute", "mixture")),
    Col("n_pfas_in_mixture", "int"),
    Col("matrix", "str", priority="core", allowed=MATRIX),
    Col("ph", "float", "pH units", "core", description="Equilibrium pH if reported, else initial"),
    Col("ph_is_equilibrium", "bool"),
    Col("temp_C", "float", "degC", "core"),
    Col("ionic_strength_mM", "float", "mM", "hypothesis", note="Leave blank if computing from ions"),
    Col("na_mM", "float", "mM", "hypothesis"),
    Col("k_mM", "float", "mM"),
    Col("ca_mM", "float", "mM", "hypothesis"),
    Col("mg_mM", "float", "mM", "hypothesis"),
    Col("cl_mM", "float", "mM", "hypothesis"),
    Col("so4_mM", "float", "mM", "hypothesis"),
    Col("hco3_mM", "float", "mM"),
    Col("no3_mM", "float", "mM"),
    Col("doc_mg_L", "float", "mg C/L", "hypothesis", note="If humic acid given as mg HA/L, convert with stated C content or 0.5 and flag"),
    Col("dom_type", "str", allowed=("none", "humic_acid", "fulvic_acid", "srnom", "natural", "other")),
    Col("dose_g_L", "float", "g/L", "core"),
    Col("contact_time_h", "float", "h", "core"),
    Col("equilibrium_reached", "bool", priority="core", description="Only TRUE rows enter equilibrium models"),
    Col("c0_min", "float", priority="optional", description="Lowest initial conc. in the isotherm (conc_unit)"),
    Col("c0_max", "float"),
    Col("conc_unit", "str", priority="core", allowed=("ng/L", "ug/L", "mg/L", "nmol/L", "umol/L", "mmol/L")),
    Col("notes", "str"),
]

ISOTHERMS = [
    Col("experiment_id", "str", priority="core"),
    Col("model", "str", priority="core", allowed=("freundlich", "langmuir", "linear", "hill", "other"),
        note="'hill'/'other' are recorded for completeness and not converted to Kd"),
    Col("hill_qmax", "float"),
    Col("hill_KD", "float", note="As printed; definition (Kd or Kd^nH) noted in source_location"),
    Col("hill_nH", "float"),
    Col("freundlich_KF", "float", priority="core"),
    Col("freundlich_exponent", "float", priority="core"),
    Col("freundlich_convention", "str", priority="core", allowed=FREUNDLICH_CONV,
        note="What the number in freundlich_exponent is: exponent_on_Ce if the table gives 1/n (or nF in q=KF*Ce^nF); n_in_1_over_n if the equation is q=KF*Ce^(1/n) and the table gives n"),
    Col("KF_q_unit", "str", priority="core", allowed=("ug/g", "mg/g", "ng/g", "umol/g", "mmol/g", "mg/kg", "ug/kg")),
    Col("KF_c_unit", "str", priority="core", allowed=("ng/L", "ug/L", "mg/L", "nmol/L", "umol/L", "mmol/L")),
    Col("langmuir_qmax", "float"),
    Col("langmuir_KL", "float", note="Units of 1/(KF_c_unit)"),
    Col("linear_Kd_L_kg", "float"),
    Col("r2", "float"),
    Col("ce_min", "float", note="Fitted Ce range, in KF_c_unit; needed to limit extrapolation"),
    Col("ce_max", "float"),
    Col("source", "str", priority="core", allowed=DATA_SOURCE),
    Col("source_location", "str", priority="core", description="e.g. 'Table 2', 'Fig. 4b'"),
]

POINTS = [
    Col("point_id", "str", priority="core"),
    Col("experiment_id", "str", priority="core"),
    Col("c0", "float", priority="core", description="Initial conc. (experiment conc_unit)"),
    Col("ce", "float", priority="core", description="Equilibrium conc. (experiment conc_unit)"),
    Col("qe", "float", priority="core"),
    Col("qe_unit", "str", priority="core", allowed=("ng/g", "ug/g", "mg/g", "umol/g", "mmol/g", "mg/kg", "ug/kg")),
    Col("removal_pct", "float", "%", "core"),
    Col("dose_g_L", "float", "g/L", description="Only for dose-series isotherms: overrides the experiment dose"),
    Col("below_loq", "bool", description="TRUE if Ce reported as < LOQ"),
    Col("value_qualifier", "str", priority="core", allowed=("exact", "upper_bound", "lower_bound", "approximate"),
        description="Qualifier of the reported removal/qe: e.g. '<5 %' removal -> upper_bound; 'approximate' for "
                    "values read from bar charts without digitisation"),
    Col("loq", "float", description="In experiment conc_unit"),
    Col("source", "str", priority="core", allowed=DATA_SOURCE),
    Col("source_location", "str", priority="core"),
    Col("digitized_by", "str"),
    Col("notes", "str"),
]

TABLES: dict[str, list[Col]] = {
    "studies": STUDIES,
    "adsorbents": ADSORBENTS,
    "experiments": EXPERIMENTS,
    "isotherms": ISOTHERMS,
    "points": POINTS,
}

PRIMARY_KEYS = {
    "studies": "study_id",
    "adsorbents": "adsorbent_id",
    "experiments": "experiment_id",
    "points": "point_id",
}


def dictionary_frame() -> pd.DataFrame:
    rows = []
    for t, cols in TABLES.items():
        for c in cols:
            rows.append(dict(table=t, column=c.name, dtype=c.dtype, unit=c.unit, priority=c.priority,
                             allowed_values="|".join(c.allowed), description=c.description, note=c.note))
    return pd.DataFrame(rows)


def empty_tables() -> dict[str, pd.DataFrame]:
    return {t: pd.DataFrame(columns=[c.name for c in cols]) for t, cols in TABLES.items()}


def validate(tables: dict[str, pd.DataFrame]) -> list[str]:
    """Return a list of human-readable problems (empty list = OK)."""
    problems: list[str] = []
    for t, cols in TABLES.items():
        df = tables.get(t)
        if df is None:
            problems.append(f"missing table '{t}'")
            continue
        for c in cols:
            if c.name not in df.columns:
                problems.append(f"{t}: missing column '{c.name}'")
                continue
            if c.allowed:
                bad = df[c.name].dropna().astype(str)
                bad = bad[~bad.isin(c.allowed)]
                for v in bad.unique()[:5]:
                    problems.append(f"{t}.{c.name}: value '{v}' not in vocabulary")
        pk = PRIMARY_KEYS.get(t)
        if pk and pk in df.columns and df[pk].duplicated().any():
            problems.append(f"{t}: duplicated {pk}: {df.loc[df[pk].duplicated(), pk].unique()[:5].tolist()}")
    # referential integrity
    if all(k in tables for k in ("studies", "adsorbents", "experiments")):
        s = set(tables["studies"]["study_id"])
        a = set(tables["adsorbents"]["adsorbent_id"])
        e = set(tables["experiments"]["experiment_id"])
        for v in set(tables["adsorbents"]["study_id"]) - s:
            problems.append(f"adsorbents: unknown study_id {v}")
        for v in set(tables["experiments"]["adsorbent_id"]) - a:
            problems.append(f"experiments: unknown adsorbent_id {v}")
        for t in ("isotherms", "points"):
            if t in tables:
                for v in set(tables[t]["experiment_id"]) - e:
                    problems.append(f"{t}: unknown experiment_id {v}")
    return problems
