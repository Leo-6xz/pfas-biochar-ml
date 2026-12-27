"""Parse RIS / EBSCO CSV search exports into one table (one row per record)."""
import csv, re, sys, json, pathlib
import pandas as pd

src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
rows = []


def parse_ris(path):
    rec, recs, last = {}, [], None
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\n").rstrip("\r")
            m = re.match(r"^([A-Z][A-Z0-9])  - ?(.*)$", line)
            if m:
                tag, val = m.groups()
                if tag == "TY":
                    rec = {"TY": val}
                elif tag == "ER":
                    if rec:
                        recs.append(rec)
                    rec = {}
                else:
                    rec.setdefault(tag, []).append(val)
                last = tag
            elif rec and last and line.strip():
                rec[last][-1] += " " + line.strip()
    if rec:
        recs.append(rec)
    return recs


def first(r, *tags):
    for t in tags:
        if r.get(t):
            return r[t][0]
    return ""


for p in sorted(src.glob("*.ris")):
    recs = parse_ris(p)
    for r in recs:
        db = first(r, "DB") or ("Wiley" if "pericles" in p.name else "")
        rows.append(dict(source_file=p.name, database=db or "unknown", type=r.get("TY", ""),
                         doc_type=first(r, "M3"), title=first(r, "TI", "T1", "CT"),
                         authors="; ".join(r.get("AU", []) + r.get("A1", []))[:300],
                         year=(first(r, "PY", "Y1") or "")[:4], journal=first(r, "T2", "JO", "JF", "SO"),
                         doi=first(r, "DO"), abstract=first(r, "AB", "N2"),
                         keywords="; ".join(r.get("KW", [])), language=first(r, "LA")))
    print(p.name, len(recs))

for p in src.glob("EBSCO*.csv"):
    with open(p, encoding="utf-8", errors="replace") as fh:
        for r in csv.DictReader(fh):
            rows.append(dict(source_file=p.name, database="EBSCO " + r.get("longDbName", ""), type=r.get("isiType", ""),
                             doc_type=r.get("docType", ""), title=r.get("title", ""), authors=r.get("authors", "")[:300],
                             year=r.get("publicationDate", "")[:4], journal=r.get("source", ""), doi=r.get("doi", ""),
                             abstract=r.get("abstract", ""), keywords=r.get("subjects", ""), language=r.get("language", "")))
    print(p.name, "csv")

df = pd.DataFrame(rows)
df.to_csv(out, index=False)
print(len(df), df.database.value_counts().to_dict())
