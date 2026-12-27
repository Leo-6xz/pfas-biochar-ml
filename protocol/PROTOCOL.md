# Review and extraction protocol (draft v0.1, for OSF pre-registration)

Project: *Why are short-chain PFAS difficult to adsorb? Literature-derived interpretable ML of biochar
surface chemistry, pore structure and water chemistry.*

Register this file and the analysis plan in §6 on OSF **before full screening starts**. Record any
deviation afterwards in a dated changelog at the bottom.

---

## 1. Search strategy

Run on the same day in every database and record the date, the hit count and the exported file name in
`protocol/search_log.csv`.

**Web of Science Core Collection** (Topic field)

```
TS=("PFAS" OR "PFASs" OR "per- and polyfluoroalkyl*" OR perfluoroalkyl* OR polyfluoroalkyl*
    OR perfluorocarbox* OR perfluorosulfon* OR perfluorosulphon*
    OR PFBA OR PFPeA OR PFHxA OR PFHpA OR PFOA OR PFNA OR PFDA
    OR PFBS OR PFPeS OR PFHxS OR PFOS OR GenX OR "HFPO-DA"
    OR "perfluorobutan*" OR "perfluoropentan*" OR "perfluorohexan*" OR "perfluorooctan*")
AND TS=(biochar* OR "bio-char*" OR "pyrogenic carbon*" OR "pyrogenic carbonaceous"
    OR "charcoal" OR "carbonized biomass" OR "carbonised biomass" OR "sludge-derived char*")
AND TS=(adsor* OR sorb* OR sorption OR removal OR isotherm* OR "distribution coefficient*" OR "partition*")
Document types: Article, Early Access. Language: English. Timespan: all years.
```

**Scopus**

```
TITLE-ABS-KEY( ( "PFAS" OR "per- and polyfluoroalkyl*" OR perfluoroalkyl* OR polyfluoroalkyl*
  OR pfba OR pfpea OR pfhxa OR pfhpa OR pfoa OR pfna OR pfbs OR pfhxs OR pfos OR genx OR "HFPO-DA" )
  AND ( biochar* OR "bio-char*" OR "pyrogenic carbon*" OR charcoal OR "carbonized biomass" )
  AND ( adsor* OR sorb* OR sorption OR removal OR isotherm* OR "distribution coefficient*" ) )
AND ( LIMIT-TO ( DOCTYPE , "ar" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

**Supplementary sources**

- Google Scholar: first 200 results of `biochar PFAS adsorption isotherm`, then of `biochar PFBA PFBS sorption`.
- Backward snowballing through the reference lists of the compilations in `data/seed_studies.csv`
  (role = `snowball_source`), particularly the 37-paper dataset in the RSC Advances 2025 SI (Text S5)
  and the Kd compilation from the Wageningen group.
- Forward citation search (Scopus "cited by") on every included study, run once at the end.
- **Temporal hold-out:** studies published after the training cut-off (default: 2025) are extracted
  but not looked at during model development.

Deduplicate by DOI, then by title similarity, using Zotero, Rayyan or ASReview.

## 2. Eligibility

| | Include | Exclude |
|---|---|---|
| Sorbent | Biochar (pristine, activated, modified) or a composite in which biochar is the main carbon phase. Activated carbon, if tested in the same study, is kept as a reference class. | Hydrochar (separate sensitivity analysis only), graphene/CNT without a biochar phase, resins, MOFs, soils |
| Sorbate | ≥1 PFCA, PFSA, PFECA or FTS with a defined structure | Total organic fluorine only; AFFF reported as a sum only |
| System | Aqueous batch equilibrium (isotherm or single point) | Columns without batch data*, soil or sediment amendments with no aqueous Kd, degradation-only studies |
| Data | qe, Ce, removal %, Kd, or isotherm parameters, with units and dose recoverable | Only kinetic curves with no equilibrium value; only qualitative figures |

\* Column studies go in a separate list for a possible dynamic-performance extension.

Screening: two reviewers screen 20% of titles and abstracts independently. Report Cohen's κ, resolve
conflicts by discussion, then a single reviewer screens the rest. Full texts follow the same rule.
Report the flow in a PRISMA 2020 diagram.

## 3. Extraction rules

Use the workbook built by `scripts/make_template.py` (sheets: studies, adsorbents, experiments,
isotherms, points, dictionary, vocabularies). The rules that change results most:

1. **One experiment row = one adsorbent × one PFAS × one water-chemistry condition.** Rows that differ
   only in PFAS share a `condition_set_id`. This field makes the within-study analysis possible, so
   never leave it blank when several PFAS were tested under identical conditions.
2. **Equilibrium only.** `equilibrium_reached = TRUE` only if the contact time is at or beyond the
   plateau shown in the paper's own kinetics, or the authors state that equilibrium was reached.
   Otherwise enter FALSE; those rows stay in the database but leave the equilibrium models.
3. **Isotherm points over parameters.** If the isotherm is shown as a figure, digitise the points
   (WebPlotDigitizer, recording the axis-calibration points) *and* enter the reported parameters. The
   pipeline prefers its own fit and uses the reported parameters to check it.
4. **Freundlich convention.** Enter the exponent as printed and say what it is in `freundlich_convention`:
   `exponent_on_Ce` when the number is the power on Ce (a "1/n" column, or nF in q = KF·Ce^nF);
   `n_in_1_over_n` when the equation is q = KF·Ce^(1/n) and the table gives n.
   Check the units of K_F: they are often (mg/g)(L/mg)^n and sometimes misreported. If the reported
   parameters cannot reproduce the plotted points, note it and trust the points.
5. **Units are entered as printed.** Never convert by hand. The pipeline converts.
6. **Missing is not zero.** Leave a cell blank if the value is not reported. The one exception is a
   deionised-water matrix with no added salt: ions and DOC may be left blank and the pipeline sets
   them to 0.
7. **pHpzc vs IEP.** Enter the pH-drift / mass-titration point of zero charge in `ph_pzc`. Zeta-based
   isoelectric points go in `notes` with the measured zeta and its pH.
8. **Pore data.** Record the method (`pore_method`). A t-plot micropore volume and an NLDFT micropore
   volume are not interchangeable; the method becomes a covariate in the sensitivity analysis.
9. **Humic acid as mg/L HA.** Enter it in `doc_mg_L` after multiplying by the stated carbon content
   (default 0.5 if not given) and note the assumption.
10. **Mixtures.** Enter each PFAS as its own experiment with `system = mixture` and `n_pfas_in_mixture`.
11. **Duplicated data.** If the same data appear in a thesis and a paper, extract the peer-reviewed
    version only.

**Dual extraction:** a second person independently extracts ≥20% of included studies, stratified by year
and data type. Report an ICC for the numeric fields (target ≥ 0.9) and Cohen's κ for the categorical
fields (target ≥ 0.8). Also report the digitisation error: re-digitise 10 figures and give the median
absolute difference in log units.

## 4. Quality score (0–10, five items scored 0–2)

Equilibrium verified · analytical method (LC-MS/MS; isotope-labelled internal standards) · controls
(sorbent-free blanks, mass balance) · characterisation depth · replication. The score is used as
(a) a covariate, (b) a weight in a sensitivity analysis, and (c) a filter (score ≥ 5) in a second
sensitivity analysis. It is never used to drop studies from the main analysis.

## 5. Pilot and go/no-go (first 15 studies)

Extract 15 studies (the `pilot` priority in `data/seed_studies.csv`, plus a random sample of the
search results) and run:

```
python scripts/run_pipeline.py --data data/raw/pilot.xlsx --out outputs/pilot
```

Read `go_no_go.csv` and `coverage_matrix.csv`. Then extrapolate to the full corpus using the
pilot-rows-per-study ratio × the number of included studies.

| Analysis | Minimum projected short-chain complete cases | Minimum studies | If not met |
|---|---|---|---|
| Primary response (log Kd at the reference Ce) | 300 | 20 | Widen scope to biochar + activated carbon with a class indicator |
| H1 micropores vs BET | 100 | 10 | Report H1 as exploratory; describe a minimum-reporting standard |
| H2 surface charge | 100 | 10 | as above |
| H3 divalent cations | 60 | 6 | Narrative synthesis + within-study contrasts only |
| Within-study chain sensitivity | 40 condition sets | 10 | Drop; rely on mixed models |

The pilot also fixes the reference Ce. Literature isotherms are mostly run at µg/L–mg/L, so the
low reference (0.005 µmol/L, about 1–2.5 µg/L) may require extrapolation for many studies. Choose the
reference that keeps the most short-chain rows non-extrapolated (the run log prints this) and report
the other one as a sensitivity analysis.

## 6. Analysis plan (pre-registered)

- **Primary target:** log10 Kd (L/kg) at the chosen molar reference Ce, derived as in `harmonize.py`.
- **Secondary targets:** log10 qe and removal % with C0, dose and Ce as features. These serve
  prediction only; no mechanistic claims are drawn from them.
- **Models:** mean baseline, ridge with median imputation and missingness indicators, RF, XGBoost,
  LightGBM. SVR and ExtraTrees appear in the SI only.
- **Validation:** nested; outer GroupKFold by study is the primary result. Also reported: leave one PFAS
  out, leave one modification class out, and a temporal hold-out; a random 5-fold split shows the
  inflation. 90% group-conformal prediction intervals; kNN applicability domain.
- **Weights:** 1/(rows per study), multiplied by inverse variance of the derived log Kd (τ = 0.3).
- **Interpretation:** grouped permutation importance on held-out studies, evaluated separately on
  short- and long-chain rows; grouped |SHAP|; SHAP interactions with n_CF; ALE plots stratified by
  chain class; stability across 3 seeds.
- **Confirmatory tests (H1–H4):** linear mixed models with a random study intercept, on complete
  cases, as specified in `hypotheses.py`. Inference rests on the `is_short × property` interaction
  terms, with Holm correction across H1–H3.
- **Within-study analysis:** chain-length sensitivity β_CF per condition set, meta-regressed on
  material and water descriptors with study-clustered SEs.
- **Sensitivity analyses:** exclude single-point Kd; exclude extrapolated values; quality score ≥ 5;
  fluorinated-carbon cut-off instead of the OECD chain class; mass-basis instead of molar-basis
  reference; t-plot vs DFT micropore subsets; mixtures excluded.

## Changelog

- v0.1 — initial draft.
- v0.2 (2026-12-23, after pilot of S001–S012) — primary reference Ce set to 0.2 µmol/L (≈40–100 µg/L) because it
  keeps the most non-extrapolated short-chain rows (scan in `outputs/pilot/ce_ref_scan.csv`); 0.005 µmol/L is
  the sensitivity reference. Freundlich convention vocabulary changed to `exponent_on_Ce` / `n_in_1_over_n`.
  Points gained `value_qualifier` (exact / approximate / upper_bound / lower_bound) and an optional per-point dose
  for dose-series isotherms. Reported Freundlich exponents outside 0.05–1.5 and refits with r² < 0.5 are rejected.
- v0.3 (2026-12-23, after batch 2) — studies gained `scope` (biochar / ac_extension / secondary_source); the pipeline's
  `--scope biochar` (default) now also drops activated-carbon and other reference sorbents inside biochar studies.
  New candidate primary target `--target mid`: log Kd at the geometric midpoint of each experiment's own Ce range,
  with log Ce as a covariate, so no value is ever extrapolated (literature Ce spans ~6 orders of magnitude, so any
  single reference Ce excludes either the ng/L or the mg/L studies). Decide between `ref` and `mid` before the full
  extraction and pre-register the choice.
