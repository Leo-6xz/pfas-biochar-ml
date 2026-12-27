# Short-chain PFAS on biochar: literature-derived dataset and interpretable machine learning

Data and code for the manuscript:

> Akindoye, S.B., Ogar, E.E., Agabi, E., Chandran, R., Prasertcharoensuk, P. *Why are short-chain PFAS difficult to adsorb on biochar? Literature-derived interpretable machine learning of pore structure, surface chemistry and water chemistry.* Manuscript submitted for publication.

The repository contains:

- the harmonized dataset of 1,564 solid–water distribution coefficients (log K<sub>d</sub>) for 23 PFAS on 440 biochar-based adsorbents from 95 studies;
- the screening records behind the PRISMA flow;
- the extraction scripts that build the dataset from the source articles;
- the analysis pipeline;
- every output reported in the paper.

## Frozen dataset

| File | Content |
|---|---|
| `data/final/PFAS_biochar_dataset_v1.0.xlsx` | Analysis dataset. It has five linked sheets (studies, adsorbents, experiments, isotherms, points) plus the data dictionary, the PFAS reference table and the extraction log. |
| `data/final/SHA256.txt` | SHA-256 checksum of the file above |
| `protocol/data_dictionary.csv` | Every field, with its unit, priority and allowed values (Table S2 of the paper). |
| `outputs/final_mid_biochar/model_frame.csv` | The modeling table derived from the frozen dataset (one row per log K<sub>d</sub>, with all 42 predictors). |

Every extracted value records its source location (table, figure, text or Supplementary Information) in the source article. Values digitized from figures are flagged.

Version 1.0 is the dataset frozen on 25 December 2026 for the analysis, with two kinds of edit made before release:

- free-text notes in four study records and eight extraction-log entries were reworded neutrally;
- placeholder DOIs of six excluded records were removed or completed.

All numerical content is identical to the frozen file, so every output in `outputs/` reproduces from this version. The DOIs of three excluded records (S0011, B0011, B0036) are unverified, and three others (B008, B0016, B0027) are missing.

## Repository layout

```
protocol/            PROTOCOL.md (search, eligibility, extraction rules, analysis plan) and data dictionary
data/search/         search description, screening scripts, screening records (bibliographic metadata only)
data/raw/            extraction_scripts/ (one script per batch of articles; build.py assembles them),
                     the assembled workbook (pilot.xlsx; same content as data/final) and its CSV tables
data/final/          frozen dataset and checksum
data/reference/      PFAS descriptor table
src/pfasml/          harmonization, features, validation, interpretation, hypothesis tests
scripts/             pipeline and figure scripts
tests/               unit tests for unit conversions and isotherm maths
outputs/             results of every run reported in the paper (see below)
```

## Reproducing the analysis

Tested with Python 3.12, scikit-learn 1.9, XGBoost 3.4, LightGBM 4.7, SHAP 0.54 and statsmodels 0.15.

```bash
pip install -r requirements.txt
python -m pytest -q tests

D=data/final/PFAS_biochar_dataset_v1.0.xlsx
# primary analysis (about 35 min on 2 CPU cores)
python scripts/run_pipeline.py --data $D --target mid --n-iter 12 --seed 0 --out outputs/final_mid_biochar
# sensitivity analyses
python scripts/run_pipeline.py --data $D --target mid --n-iter 12 --seed 1 --out outputs/final_sens_seed1
python scripts/run_pipeline.py --data $D --target mid --n-iter 12 --exclude-single-point --out outputs/final_sens_nosp
python scripts/run_pipeline.py --data $D --target ref --n-iter 12 --out outputs/final_sens_ref
# leave-biochar-out validation and exploratory DOC model
python scripts/run_lobo.py outputs/final_mid_biochar outputs/final_lobo
python scripts/h3b_doc_model.py outputs/final_mid_biochar outputs/figure_data/h3b_doc_model.csv
# figures (written to the folder given as the last argument)
python scripts/make_manuscript_figures.py figures
python scripts/make_manuscript_figures_v2.py outputs/final_mid_biochar outputs/final_lobo \
    figures/h1_leave_one_study_out.csv outputs/figure_data/h3b_doc_model.csv figures
python scripts/make_figures_v3.py outputs/final_mid_biochar outputs/final_lobo outputs/figure_data/h3b_doc_model.csv figures
```

Figures are not included in this repository (they belong to the published article), but the scripts above regenerate them from the archived outputs. `outputs/figure_data/` holds the tables and numbers they plot that are not stored elsewhere.

To rebuild the dataset from the extraction scripts, run `python data/raw/extraction_scripts/build.py`. It writes `data/raw/pilot.xlsx`, whose sheets are identical in content to the frozen file (the file checksum differs only because of workbook timestamps). The source articles themselves are not redistributed.

## Outputs

| Folder | Run |
|---|---|
| `final_mid_biochar` | Primary analysis: log K<sub>d</sub> at each experiment's mid-range C<sub>e</sub>; biochar scope; seed 0 |
| `final_sens_seed1`, `final_sens_nosp`, `final_sens_ref` | Second seed; single-point K<sub>d</sub> excluded; K<sub>d</sub> at C<sub>e</sub> = 0.2 µmol L<sup>−1</sup> |
| `final_lobo` | Leave-biochar-out validation (five folds grouped by adsorbent) |
| `figure_data` | Leave-one-study-out and DOC model tables, and the numbers quoted from the figures |

Key files in each run folder:

| File | Content |
|---|---|
| `cv_summary.csv`, `cv_predictions.csv` | Performance metrics and out-of-fold predictions |
| `importance_blocks_*.csv` | Block importance |
| `shap_*.csv`, `shap_values.npy` | SHAP results |
| `ale_*.csv` | Accumulated local effects |
| `hypotheses_mixed_models.csv` | Mixed models for H1–H4 |
| `chain_sensitivity*.csv` | Within-study chain-length test |
| `go_no_go.csv` | Data-sufficiency checks |

## Notes and limitations

- The screening records list bibliographic metadata only. Abstracts, source articles, figures from the article and manuscript files are not redistributed.
- Study and adsorbent identifiers (for example `B0128`, `B0128_A3`) link the dataset, the screening records and Supplementary Table S3 of the paper.
- Results are associations in pooled observational data, not causal effects. See the paper for the validation design and its limits.

## Licenses

- Code: MIT License (`LICENSE`).
- Data (everything under `data/` and `outputs/`): Creative Commons Attribution 4.0 International (`LICENSE-DATA`).

## Citation

Please cite the article (once published) and the archived release (Zenodo DOI to be added). Citation metadata are in `CITATION.cff`.
