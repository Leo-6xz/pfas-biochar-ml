"""Assemble the pilot extraction into the five-table workbook."""
import sys
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))
sys.path.insert(0, str(Path(__file__).parent))
from pfasml import schema  # noqa: E402
from book import Book  # noqa: E402
import batch2, batch3, batch3b, batch4, batch6, batch7, batch8, batch9, batch10, batch11, batch12, batch13, batch14, batch15, batch16, batch17, batch18, batch19, batch20, batch21, s001, s002, s003, s004_s005, s006, s007, s008_s012  # noqa: E402

OUT = Path(__file__).resolve().parents[1]

b = Book()
s001.extract(b)
s002.extract(b)
s003.extract(b)
s004_s005.extract_s004(b)
s004_s005.extract_s005(b)
s006.extract(b)
s007.extract(b)
s008_s012.extract(b)
batch2.extract(b)
batch3.extract(b)
batch3b.extract(b)
batch4.extract(b)
batch6.extract(b)
batch7.extract(b)
batch8.extract(b)
batch9.extract(b)
batch10.extract(b)
batch11.extract(b)
batch12.extract(b)
batch13.extract(b)
batch14.extract(b)
batch15.extract(b)
batch16.extract(b)
batch17.extract(b)
batch18.extract(b)
batch19.extract(b)
batch20.extract(b)
batch21.extract(b)

tabs = b.frames()
for t, cols in schema.TABLES.items():
    df = tabs.get(t, pd.DataFrame())
    extra = [c for c in df.columns if c not in [x.name for x in cols]]
    if extra:
        raise SystemExit(f"{t}: columns not in schema: {extra}")
    tabs[t] = df.reindex(columns=[c.name for c in cols])
problems = schema.validate(tabs)
print("schema problems:", problems or "none")
OUT.mkdir(parents=True, exist_ok=True)
for t, df in tabs.items():
    df.to_csv(OUT / f"pilot_{t}.csv", index=False)
log = pd.DataFrame(b.log)
log.to_csv(OUT / "pilot_extraction_log.csv", index=False)

# fill the template workbook so dropdowns/comments are kept
wb = load_workbook(Path(__file__).resolve().parents[2] / "templates/extraction_template.xlsx")
for t, df in tabs.items():
    ws = wb[t]
    for row in df.itertuples(index=False):
        ws.append([None if (isinstance(v, float) and pd.isna(v)) or v is pd.NA else
                   (v.item() if hasattr(v, "item") else v) for v in row])
ws = wb.create_sheet("extraction_log")
ws.append(list(log.columns))
for row in log.itertuples(index=False):
    ws.append(list(row))
wb.save(OUT / "pilot.xlsx")
print({t: len(v) for t, v in tabs.items()}, "log entries:", len(log))
