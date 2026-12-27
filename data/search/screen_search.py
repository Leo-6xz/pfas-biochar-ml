"""Merge, deduplicate and rule-based pre-screen the search records; rank for retrieval."""
import re, sys
import pandas as pd

raw, lst, studies_xlsx, snow, out_csv, out_xlsx = sys.argv[1:7]
a = pd.read_csv(raw, dtype=str).fillna("")
b = pd.read_csv(lst, dtype=str).fillna("")
for c in a.columns:
    if c not in b.columns:
        b[c] = ""
df = pd.concat([a, b[a.columns]], ignore_index=True)
n_identified = len(df)
by_db = df.database.str.replace(r"^EBSCO .*", "Engineering Source (EBSCO)", regex=True).replace(
    {"Engineering Source": "Engineering Source (EBSCO)", "EBSCO (pdf)": "Engineering Source (EBSCO)"}).value_counts()


def norm_doi(x):
    x = x.strip().lower()
    x = re.sub(r"^https?://(dx\.)?doi\.org/", "", x)
    return x.rstrip(".").strip()


def norm_title(t):
    t = re.sub(r"<[^>]+>", "", t.lower())
    return re.sub(r"[^a-z0-9]+", "", t)[:120]


df["doi_n"] = df.doi.map(norm_doi)
df["title_n"] = df.title.map(norm_title)
df = df[df.title_n.str.len() > 10].copy()
# richness: prefer records with abstract and DOI
df["_rich"] = (df.abstract.str.len() > 50).astype(int) * 2 + (df.doi_n != "").astype(int)
df = df.sort_values("_rich", ascending=False)
df["key"] = df.doi_n.where(df.doi_n != "", "T:" + df.title_n)
# merge title-only rows into DOI rows with same title
t2doi = df[df.doi_n != ""].drop_duplicates("title_n").set_index("title_n").doi_n.to_dict()
df.loc[df.doi_n == "", "key"] = df.loc[df.doi_n == "", "title_n"].map(lambda t: t2doi.get(t, "T:" + t))
found_in = df.groupby("key").database.agg(lambda s: "; ".join(sorted(set(s))))
dedup = df.drop_duplicates("key").copy()
dedup["found_in"] = dedup.key.map(found_in)
n_dupes = n_identified - len(dedup)

# ---------- already handled?
st = pd.read_excel(studies_xlsx, sheet_name="studies", dtype=str).fillna("")
st_doi = {norm_doi(d): r.study_id for d, r in zip(st.doi, st.itertuples())}
st_tit = {norm_title(t): r.study_id for t, r in zip(st.title, st.itertuples())}
dedup["already_have"] = [st_doi.get(d) or st_tit.get(t) or "" for d, t in zip(dedup.doi_n, dedup.title_n)]

# ---------- rules
txt = (dedup.title + " " + dedup.abstract + " " + dedup.keywords).str.lower()
ttl = dedup.title.str.lower()
R = lambda p: txt.str.contains(p, regex=True)
T = lambda p: ttl.str.contains(p, regex=True)
pfas = R(r"pfas|perfluoro|polyfluoro|\bpfoa|\bpfos|\bpfba|\bpfbs|\bpfhx|genx|hfpo|fluoroalkyl|\bpfaa|\bpfca|\bpfsa|fluorotelomer|perfluorinated")
char = R(r"biochar|\bchar\b|chars\b|pyrogenic|pyroly[sz]|hydrochar|carboni[sz]ed|bio-?char|charcoal|biocarbon|carbonaceous")
sorp = R(r"adsor|sorption|sorb|removal|isotherm|partition|uptake|retention")
review = (dedup.doc_type.str.lower().str.contains("review") | T(r"\breview|state of the art|perspective|critical assessment|overview|meta-analysis|bibliometric|advances in|progress|recent development|mini-review")) & ~T(r"^(batch|adsorption of|sorption of)")
soil = R(r"\bsoil|sediment|plant uptake|crop|lettuce|leach") & ~R(r"aqueous|water|solution")
degr = R(r"degrad|destruction|defluorin|persulfate|peroxymonosulfate|photocatal|ozon|advanced oxidation|electrochemical oxid|sonolys|plasma|hydrothermal liquefaction|incinerat") & ~R(r"isotherm|adsorption capacity|sorption coefficient")
thermal = R(r"pyrolysis of (biosolids|sludge)|fate of pfas during|thermal treatment|pfas (removal|fate) during pyrolysis|in biochar produced")
analyt = R(r"solid[- ]phase extraction|extraction of per|determination of|detection|sensor|analytical method|quantif")
other_sorb = T(r"metal[- ]organic framework|\bmof\b|resin|cyclodextrin|ion exchange|graphene oxide|zeolite|clay|polymer network|covalent organic") & ~T(r"biochar")
ac_only = R(r"activated carbon|\bgac\b|\bpac\b") & ~R(r"biochar|hydrochar|\bchar\b|pyrogenic|chars\b")
column_only = R(r"column|rssct|breakthrough|bed volume") & ~R(r"batch|isotherm|equilibrium")

dedup["pfas"] = pfas; dedup["char"] = char
reason = pd.Series("", index=dedup.index)
reason[~pfas] = "no PFAS"
reason[(reason == "") & ~char & ~ac_only] = "no biochar/char"
reason[(reason == "") & review] = "review"
reason[(reason == "") & ~sorp] = "not sorption"
reason[(reason == "") & thermal] = "PFAS fate in pyrolysis/thermal"
reason[(reason == "") & degr] = "degradation"
reason[(reason == "") & analyt] = "analytical method"
reason[(reason == "") & other_sorb] = "other sorbent (MOF/resin/clay/...)"
reason[(reason == "") & soil] = "soil/plant system"
dedup["screen_reason"] = reason

# ---------- decision & priority
short = R(r"short[- ]chain|\bpfba\b|\bpfpea\b|\bpfhxa\b|\bpfbs\b|\bpfhxs\b|genx|hfpo-da|perfluorobut|perfluoropent|perfluorohex")
pzc = R(r"pzc|point of zero charge|zeta|isoelectric|surface charge")
micro = R(r"micropor|subnano|pore size distribution|pore[- ]size|t-plot|\bdft\b|ultramicro|nld?ft|co2 adsorption|pore volume")
cation = R(r"ca2\+|calcium|mg2\+|magnesium|divalent|cation bridg|ionic strength|hardness")
iso = R(r"isotherm|freundlich|langmuir|\bkd\b|log ?k ?d|partition(ing)? coefficient|distribution coefficient|sorption coefficient")
dom = R(r"dissolved organic|humic|\bdom\b|\bnom\b|\bdoc\b|natural organic")

dedup["has_short"] = short; dedup["has_pzc"] = pzc; dedup["has_micro"] = micro
dedup["has_cation"] = cation; dedup["has_isotherm"] = iso; dedup["has_dom"] = dom
dedup["ac_only"] = ac_only & (reason == ""); dedup["column_only"] = column_only & (reason == "")
score = short * 3 + pzc * 2 + micro * 2 + cation * 1 + iso * 1 + dom * 0.5
score = score - dedup["ac_only"] * 2 - dedup["column_only"] * 2
dedup["priority_score"] = score.astype(float)

dec = pd.Series("", index=dedup.index)
dec[reason != ""] = "exclude"
keep = reason == ""
dec[keep & dedup.ac_only] = "AC extension (if tables)"
dec[keep & dedup.column_only & ~dedup.ac_only] = "maybe (column - check for batch data)"
dec[keep & (dec == "")] = "retrieve"
dec[dedup.already_have != ""] = "already in workbook"
dedup["decision"] = dec
tier = pd.Series("", index=dedup.index)
r = dec == "retrieve"
tier[r & short & (pzc | micro)] = "1 short-chain + pHpzc/micropore"
tier[r & (tier == "") & short] = "2 short-chain"
tier[r & (tier == "") & (pzc | micro)] = "3 long-chain + pHpzc/micropore"
tier[r & (tier == "")] = "4 other"
dedup["tier"] = tier
dedup["doi_link"] = dedup.doi_n.map(lambda d: f"https://doi.org/{d}" if d else "")

cols = ["decision", "tier", "priority_score", "already_have", "screen_reason", "title", "year", "journal", "authors",
        "doi_link", "found_in", "has_short", "has_pzc", "has_micro", "has_cation", "has_isotherm", "has_dom", "ac_only",
        "column_only", "doc_type", "abstract"]
res = dedup[cols].sort_values(["decision", "tier", "priority_score", "year"], ascending=[True, True, False, False])
res.insert(0, "record_id", [f"R{i:04d}" for i in range(1, len(res) + 1)])
res.insert(1, "assign_id", "")
res.insert(2, "your_decision", "")
res.to_csv(out_csv, index=False)

prisma = {"identified (all exports)": n_identified, **{f"  {k}": v for k, v in by_db.items()},
          "duplicates removed": n_dupes, "unique records screened": len(res)}
for k, v in res.decision.value_counts().items():
    prisma[f"decision: {k}"] = v
for k, v in res[res.decision == "exclude"].screen_reason.value_counts().items():
    prisma[f"  excluded - {k}"] = v
for k, v in res[res.decision == "retrieve"].tier.value_counts().sort_index().items():
    prisma[f"  retrieve tier {k}"] = v
pr = pd.DataFrame(list(prisma.items()), columns=["step", "n"])
with pd.ExcelWriter(out_xlsx) as w:
    res.to_excel(w, sheet_name="screening", index=False)
    pr.to_excel(w, sheet_name="prisma_counts", index=False)
print(pr.to_string(index=False))
