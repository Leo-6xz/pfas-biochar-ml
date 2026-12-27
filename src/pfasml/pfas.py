"""PFAS descriptor reference table.

Molecular weights are computed from formulas (neutral acid form) so they cannot drift from
hand-typed values. CAS numbers should be checked against EPA CompTox before submission.
Physicochemical descriptors that differ by source (log Kow, pKa, molar volume) are left
as columns to be filled from ONE consistent source (e.g. EPA CompTox / OPERA or COSMOtherm),
and the source recorded in `descriptor_source`.

Chain-length classes follow the OECD convention:
    PFCA  short-chain if total carbons <= 7  (PFBA..PFHpA)
    PFSA  short-chain if total carbons <= 5  (PFBS, PFPeS)
Note that under this convention PFHxS (C6 sulfonate) is LONG-chain, even though it has the
same carbon count as PFHxA. Report results under this convention and, as a sensitivity
analysis, under a fluorinated-carbon cut-off (n_CF <= 5).
"""
from __future__ import annotations

import re

import pandas as pd

ATOMIC = {"C": 12.011, "H": 1.008, "F": 18.998403, "O": 15.999, "S": 32.06, "N": 14.007, "Cl": 35.45}


def mw(formula: str) -> float:
    total = 0.0
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        total += ATOMIC[el] * (int(n) if n else 1)
    return round(total, 2)


def _pfca(n):  # CnHF(2n-1)O2
    return f"C{n}HF{2 * n - 1}O2"


def _pfsa(n):  # CnHF(2n+1)SO3
    return f"C{n}HF{2 * n + 1}SO3"


_ROWS = [
    # abbrev, name, family, n_C, n_CF (perfluorinated carbons), formula, CAS (verify)
    ("TFA", "trifluoroacetic acid (ultrashort)", "PFCA", 2, 1, _pfca(2), "76-05-1"),
    ("PFPrA", "perfluoropropanoic acid (ultrashort)", "PFCA", 3, 2, _pfca(3), "422-64-0"),
    ("PFBA", "perfluorobutanoic acid", "PFCA", 4, 3, _pfca(4), "375-22-4"),
    ("PFPeA", "perfluoropentanoic acid", "PFCA", 5, 4, _pfca(5), "2706-90-3"),
    ("PFHxA", "perfluorohexanoic acid", "PFCA", 6, 5, _pfca(6), "307-24-4"),
    ("PFHpA", "perfluoroheptanoic acid", "PFCA", 7, 6, _pfca(7), "375-85-9"),
    ("PFOA", "perfluorooctanoic acid", "PFCA", 8, 7, _pfca(8), "335-67-1"),
    ("PFNA", "perfluorononanoic acid", "PFCA", 9, 8, _pfca(9), "375-95-1"),
    ("PFDA", "perfluorodecanoic acid", "PFCA", 10, 9, _pfca(10), "335-76-2"),
    ("PFUnDA", "perfluoroundecanoic acid", "PFCA", 11, 10, _pfca(11), "2058-94-8"),
    ("PFDoDA", "perfluorododecanoic acid", "PFCA", 12, 11, _pfca(12), "307-55-1"),
    ("PFTeDA", "perfluorotetradecanoic acid", "PFCA", 14, 13, _pfca(14), "376-06-7"),
    ("PFBS", "perfluorobutanesulfonic acid", "PFSA", 4, 4, _pfsa(4), "375-73-5"),
    ("PFPeS", "perfluoropentanesulfonic acid", "PFSA", 5, 5, _pfsa(5), "2706-91-4"),
    ("PFHxS", "perfluorohexanesulfonic acid", "PFSA", 6, 6, _pfsa(6), "355-46-4"),
    ("PFHpS", "perfluoroheptanesulfonic acid", "PFSA", 7, 7, _pfsa(7), "375-92-8"),
    ("PFOS", "perfluorooctanesulfonic acid", "PFSA", 8, 8, _pfsa(8), "1763-23-1"),
    ("PFNS", "perfluorononanesulfonic acid", "PFSA", 9, 9, _pfsa(9), "68259-12-1"),
    ("PFDS", "perfluorodecanesulfonic acid", "PFSA", 10, 10, _pfsa(10), "335-77-3"),
    ("HFPO-DA", "hexafluoropropylene oxide dimer acid (GenX)", "ether_PFCA", 6, 5, "C6HF11O3", "13252-13-6"),
    ("6:2 FTS", "6:2 fluorotelomer sulfonic acid", "FTS", 8, 6, "C8H5F13SO3", "27619-97-2"),
    ("8:2 FTS", "8:2 fluorotelomer sulfonic acid", "FTS", 10, 8, "C10H5F17SO3", "39108-34-4"),
    ("6:2 FTCA", "6:2 fluorotelomer carboxylic acid (2H,2H-perfluorooctanoic acid)", "FTCA", 8, 6, "C8H3F13O2", "53826-12-3"),
    ("6:2 Cl-PFESA", "6:2 chlorinated polyfluoroalkyl ether sulfonic acid (F-53B major component)", "ether_PFSA", 8, 8,
     "C8HClF16O4S", "756426-58-1"),
]


def descriptor_table() -> pd.DataFrame:
    df = pd.DataFrame(_ROWS, columns=["pfas", "name", "family", "n_C", "n_CF", "formula", "cas_verify"])
    df["mw_g_mol"] = df["formula"].map(mw)
    df["head_group"] = df["family"].map({"PFCA": "carboxylate", "ether_PFCA": "carboxylate",
                                         "PFSA": "sulfonate", "FTS": "sulfonate",
                                         "FTCA": "carboxylate", "ether_PFSA": "sulfonate"})
    short = ((df.family.isin(["PFCA", "ether_PFCA", "FTCA"]) & (df.n_C <= 7)) |
             (df.family.isin(["PFSA", "FTS", "ether_PFSA"]) & (df.n_C <= 5)))
    df["chain_class_oecd"] = short.map({True: "short", False: "long"})
    df["chain_class_ncf"] = (df.n_CF <= 5).map({True: "short", False: "long"})
    for c in ("log_kow", "log_dow_pH7", "pka", "molar_volume_cm3_mol", "descriptor_source"):
        df[c] = pd.NA
    return df
