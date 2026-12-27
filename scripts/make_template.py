#!/usr/bin/env python3
"""Build the extraction workbook (dropdowns from the controlled vocabularies) and the data dictionary.

    python scripts/make_template.py            -> data/templates/extraction_template.xlsx
                                                  protocol/data_dictionary.csv
                                                  data/reference/pfas_descriptors.csv
"""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pfasml import schema  # noqa: E402
from pfasml.pfas import descriptor_table  # noqa: E402

HEAD = PatternFill("solid", fgColor="DCE8F7")
CORE = PatternFill("solid", fgColor="FDE7D6")


def main():
    dd = schema.dictionary_frame()
    (ROOT / "protocol").mkdir(exist_ok=True)
    dd.to_csv(ROOT / "protocol/data_dictionary.csv", index=False)
    ref = descriptor_table()
    (ROOT / "data/reference").mkdir(parents=True, exist_ok=True)
    ref.to_csv(ROOT / "data/reference/pfas_descriptors.csv", index=False)

    wb = Workbook()
    wb.remove(wb.active)
    # vocab sheet first so validations can reference it
    voc = wb.create_sheet("vocabularies")
    vocab_cols = {}
    k = 1
    for t, cols in schema.TABLES.items():
        for c in cols:
            vals = list(c.allowed) if c.allowed else (["TRUE", "FALSE"] if c.dtype == "bool" else None)
            if c.name == "pfas":
                vals = ref.pfas.tolist()
            if not vals:
                continue
            key = (c.name, tuple(vals))
            if key in vocab_cols:
                continue
            L = get_column_letter(k)
            voc[f"{L}1"] = c.name
            voc[f"{L}1"].font = Font(bold=True)
            for i, v in enumerate(vals, start=2):
                voc[f"{L}{i}"] = v
            vocab_cols[key] = f"vocabularies!${L}$2:${L}${len(vals) + 1}"
            voc.column_dimensions[L].width = max(14, max(len(str(v)) for v in vals) + 2)
            k += 1

    for t, cols in schema.TABLES.items():
        ws = wb.create_sheet(t, index=list(schema.TABLES).index(t))
        for j, c in enumerate(cols, start=1):
            cell = ws.cell(row=1, column=j, value=c.name)
            cell.font = Font(bold=True)
            cell.fill = CORE if c.priority == "core" else HEAD
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            ws.column_dimensions[get_column_letter(j)].width = max(12, len(c.name) + 2)
            tip = " | ".join(x for x in (c.unit and f"unit: {c.unit}", c.priority, c.description, c.note) if x)
            from openpyxl.comments import Comment
            cell.comment = Comment(tip[:600], "schema")
            vals = list(c.allowed) if c.allowed else (["TRUE", "FALSE"] if c.dtype == "bool" else None)
            if c.name == "pfas":
                vals = ref.pfas.tolist()
            if vals:
                rng = vocab_cols[(c.name, tuple(vals))]
                dv = DataValidation(type="list", formula1=f"={rng}", allow_blank=True, showErrorMessage=True)
                ws.add_data_validation(dv)
                L = get_column_letter(j)
                dv.add(f"{L}2:{L}5000")
            elif c.dtype in ("float", "int"):
                dv = DataValidation(type="decimal", operator="greaterThanOrEqual" if c.name != "zeta_mV" else "between",
                                    formula1="0" if c.name != "zeta_mV" else "-200",
                                    formula2=None if c.name != "zeta_mV" else "200", allow_blank=True)
                ws.add_data_validation(dv)
                L = get_column_letter(j)
                dv.add(f"{L}2:{L}5000")
        ws.freeze_panes = "B2"

    d = wb.create_sheet("dictionary")
    d.append(list(dd.columns))
    for r in dd.itertuples(index=False):
        d.append(list(r))
    for j in range(1, len(dd.columns) + 1):
        d.cell(row=1, column=j).font = Font(bold=True)
        d.column_dimensions[get_column_letter(j)].width = [12, 26, 8, 12, 11, 40, 60, 50][j - 1]
    p = wb.create_sheet("pfas_reference")
    p.append(list(ref.columns))
    for r in ref.astype(object).where(ref.notna(), None).itertuples(index=False):
        p.append(list(r))
    out = ROOT / "data/templates/extraction_template.xlsx"
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
