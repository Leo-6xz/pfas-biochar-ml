# Literature search and screening

This file describes how the screening records in this folder were produced. The same information appears as Supplementary Table S1 of the paper.

## Searches

The main search was run on 24 December 2026, and a supplementary search on 25 December 2026. The main string was:

```
(biochar OR "pyrolyzed carbon" OR "pyrolysed carbon" OR "pyrogenic carbon" OR hydrochar OR "char")
AND (PFAS OR perfluoro* OR polyfluoro* OR PFBA OR PFBS OR PFPeA OR PFHxA OR PFHxS OR GenX OR "HFPO-DA")
AND (adsor* OR sorption OR sorb* OR removal OR isotherm*)
```

Two add-on blocks were combined with it:

- surface charge (H2): `"point of zero charge" OR pHpzc OR PZC OR "zeta potential" OR "isoelectric point"`
- pore structure (H1): `micropor* OR "pore size distribution" OR "t-plot" OR DFT OR "CO2 adsorption"`

| Source | Records |
|---|---|
| Scopus | 4,833 |
| ScienceDirect, set 1 (searches SD1–SD6) | 2,000 |
| ScienceDirect, set 2 (searches SD1–SD6) | 900 |
| Engineering Source (EBSCO) | 356 |
| Web of Science (result lists transcribed; no export licence) | 260 |
| Google Scholar (first 200 by relevance) | 200 |
| PubMed | 160 |
| Nature | 50 |
| Wiley | 20 |
| ScienceDirect, supplementary micropore (H1) search, 25 December 2026 | 3,584 |
| **Database total** | **12,363** |
| Pilot set and citation chasing | 26 |

ScienceDirect limits each field to eight Boolean connectors, so its search was split into six strings, SD1–SD6. Each of SD1, SD3 and SD4 uses 8 connectors. The exact strings are listed in the `searches` sheet of `PFAS_biochar_screening_final.xlsx`.

## Screening

- Records were de-duplicated by DOI and normalized title, leaving 8,828 unique database records (3,535 duplicates removed).
- Title/abstract screening combined rule-based flags (the `has_*` columns) with manual review of every retained record and of the exclusion groups most likely to hide relevant studies.
- 220 full texts were sought and 9 could not be retrieved.
- 94 studies were excluded at full text, each with a reason; the reasons are listed in Supplementary Table S3.
- 117 studies were included.

## Known limitations

- Scopus add-on blocks were run without the PFAS block. This inflated the record count but did not remove relevant studies.
- Google Scholar dropped the PFAS block from the query.
- Web of Science records could not be exported and were transcribed from result lists; 96% of the first 60 records were already present from other sources.
- A recall check against 25 studies known before the search retrieved 20. The five missed studies used "activated carbon" rather than "biochar" in their titles and were added from other sources.

## Scripts

`parse_search.py`, `parse_listings.py`, `screen_search.py`, `merge_source.py` and `manual_overrides.py` document the de-duplication and screening rules. The raw database exports (RIS and CSV files) are not redistributed, so these scripts serve as documentation; they cannot be rerun from this repository alone.
