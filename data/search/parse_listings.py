"""Pull title/DOI records out of saved search-result PDFs (PubMed, RSC, EBSCO, Google Scholar, Nature)."""
import re, sys, pathlib
import pandas as pd

d = pathlib.Path(sys.argv[1]); out = sys.argv[2]
NOISE = re.compile(r"^(\d\d/\d\d/\d\d,|https?://|Page\s|EBSCO Export)")
rows = []


def lines(name):
    return [l.rstrip() for l in (d / name).read_text(errors="replace").splitlines()]


def clean(ls):
    return [l for l in ls if l.strip() and not NOISE.match(l.strip())]


# PubMed (L10 is the 160-result list; L4 the same search with abstracts)
for name, src in (("L10.txt", "PubMed"),):
    L = clean(lines(name)); i = 0
    while i < len(L):
        m = re.match(r"^\s*(\d{1,3})\s{2,}(\S.*)$", L[i])
        if m:
            title = m.group(2).strip(); j = i + 1
            while j < len(L) and not re.search(r"\.\s*$", title):
                title += " " + L[j].strip(); j += 1
            block = " ".join(x.strip() for x in L[j:j + 4])
            doi = re.search(r"doi:\s*(10\.\S+?)\.?(\s|$)", block)
            yr = re.search(r"\b(19|20)\d\d\b", block)
            rows.append(dict(database=src, title=title.rstrip("."), doi=doi.group(1) if doi else "",
                             year=yr.group(0) if yr else "", source_file="BIOCH3.PDF", abstract="",
                             doc_type="Review" if "Review." in block else ""))
            i = j
        else:
            i += 1

# RSC result pages: title lines after "Journal articles", DOI line https://doi.org/...
for name in ("L3.txt", "L5.txt", "L6.txt", "L7.txt"):
    L = clean(lines(name)); buf = None
    for k, l in enumerate(L):
        s = l.strip()
        if s.startswith("Journal articles") or s.startswith("Review Articles") or s == "Reviews":
            buf = []; continue
        if buf is not None and s.startswith("Journal:"):
            pass
        m = re.search(r"https://doi\.org/(10\.\S+)", s)
        if m and buf is not None:
            t = " ".join(buf[:-1]) if len(buf) > 1 else " ".join(buf)
            rows.append(dict(database="RSC", title=t, doi=m.group(1), year="", source_file=name, abstract="",
                             doc_type=""))
            buf = None; continue
        if buf is not None and not s.startswith(("Journal:", "RSC Adv", "Published")) and len(buf) < 8:
            buf.append(s.replace("\uf0d7", "").strip())

# EBSCO PDF: split on "Title:" record headers
L = lines("L2.txt"); txt = "\n".join(L)
for blk in re.split(r"\nTitle:\s*", txt)[1:]:
    head = re.split(r"\n(?:Authors?|Source|Author|Document Type|Publication Date):", blk)[0]
    doi = re.search(r"\nDOI:\s*(10\.\S+)", blk)
    ab = re.search(r"\nAbstract:\s*(.+?)(?:\n[A-Z][A-Za-z ]+:|$)", blk, re.S)
    rows.append(dict(database="EBSCO (pdf)", title=re.sub(r"\s+", " ", head).strip(), doi=doi.group(1) if doi else "",
                     year="", source_file="EBSCO pdf", abstract=re.sub(r"\s+", " ", ab.group(1))[:3000] if ab else "", doc_type=""))

# Google Scholar: title block ends at author line "A Name, B Name - Journal, 2020 - Publisher"
L = clean(lines("L1.txt")); buf = []
for l in L:
    s = l.strip()
    if re.search(r" - .*\b(19|20)\d\d\b( - |$)", s) and len(s) < 160:
        if buf:
            yr = re.search(r"\b(19|20)\d\d\b", s)
            rows.append(dict(database="Google Scholar", title=" ".join(buf), doi="", year=yr.group(0), source_file="GS pdf",
                             abstract="", doc_type="", authors=s))
        buf = []; continue
    if s.startswith(("Save", "…", "[")) or "Cited by" in s or s.startswith("…"):
        buf = []; continue
    buf.append(s)
    buf = buf[-3:]

# Nature: title block, author line, then "<type> <date> <journal> Volume"
for name in ("L8.txt", "L9.txt"):
    L = clean(lines(name)); buf = []
    for s in (x.strip() for x in L):
        if re.match(r"^(Research|Reviews|Article|Review|News|Perspective|Comment|Matters Arising|Brief Communication)\b.*\b(19|20)\d\d\b", s):
            if len(buf) >= 2:
                title = []
                for x in buf[:-1]:
                    if len(" ".join(title)) > 40 and x[:1].isupper() and re.search(r"(The|This|Here|We|Phyto|Thermal) ", x[:12]):
                        break
                    title.append(x)
                rows.append(dict(database="Nature", title=" ".join(title)[:300], doi="", year=re.search(r"(19|20)\d\d", s).group(0),
                                 source_file=name, abstract="", doc_type="Review" if s.startswith("Review") else ""))
            buf = []; continue
        if s in ("Search", "Advanced search", "Journal", "All", "Article type", "Subject", "Date", "Sort by:",
                 "Update results", "Clear all filters") or s.endswith("results") or "Relevance" in s or "Date published" in s:
            buf = []; continue
        buf.append(s)

df = pd.DataFrame(rows)
df.to_csv(out, index=False)
print(df.database.value_counts().to_dict(), (df.doi != "").sum(), "with DOI")
