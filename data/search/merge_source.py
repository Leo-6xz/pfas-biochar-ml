"""Merge a newly screened source (e.g. ScienceDirect) into the master screening table.

Records already in the master get the new database added to `found_in`; new records are appended with fresh
record_ids. Usage: python merge_source.py master.csv new_screen.csv SOURCE_LABEL
"""
import re, sys
import pandas as pd

master_p, new_p, label = sys.argv[1:4]
m = pd.read_csv(master_p, dtype=str).fillna("")
n = pd.read_csv(new_p, dtype=str).fillna("")


def nd(x):
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", x.strip().lower()).rstrip(".")


def nt(t):
    return re.sub(r"[^a-z0-9]+", "", re.sub(r"<[^>]+>", "", t.lower()))[:120]


m_doi = {nd(d): i for i, d in zip(m.index, m.doi_link) if nd(d)}
m_tit = {nt(t): i for i, t in zip(m.index, m.title)}
hit_idx, new_rows = [], []
for _, r in n.iterrows():
    i = m_doi.get(nd(r.doi_link)) if nd(r.doi_link) else None
    if i is None:
        i = m_tit.get(nt(r.title))
    if i is not None:
        hit_idx.append(i)
    else:
        new_rows.append(r)
for i in set(hit_idx):
    if label not in m.at[i, "found_in"]:
        m.at[i, "found_in"] = (m.at[i, "found_in"] + "; " + label).strip("; ")
new = pd.DataFrame(new_rows)
start = max(int(x[1:]) for x in m.record_id) + 1
new["record_id"] = [f"R{k:04d}" for k in range(start, start + len(new))]
new["assign_id"] = ""; new["your_decision"] = ""; new["manual"] = ""
new["found_in"] = label
new["added_from"] = label
m["added_from"] = m.get("added_from", "")
out = pd.concat([m, new[m.columns.intersection(new.columns).tolist() + [c for c in m.columns if c not in new.columns]]],
                ignore_index=True).fillna("")
out.to_csv(master_p, index=False)
print(f"{label}: {len(n)} unique records; {len(set(hit_idx))} already in master; {len(new)} new appended")
print(new.decision.value_counts().to_string())
