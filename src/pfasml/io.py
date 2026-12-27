"""Read/write the five extraction tables from an .xlsx workbook or a folder of CSVs."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from . import schema


def read_tables(path: str | Path) -> dict[str, pd.DataFrame]:
    path = Path(path)
    if path.is_dir():
        tabs = {t: pd.read_csv(path / f"{t}.csv") for t in schema.TABLES if (path / f"{t}.csv").exists()}
    else:
        xl = pd.read_excel(path, sheet_name=None)
        tabs = {t: xl[t] for t in schema.TABLES if t in xl}
    for t in schema.TABLES:
        tabs.setdefault(t, pd.DataFrame(columns=[c.name for c in schema.TABLES[t]]))
        # add any missing schema columns so downstream code can rely on them
        for c in schema.TABLES[t]:
            if c.name not in tabs[t].columns:
                tabs[t][c.name] = pd.NA
    return tabs


def write_tables(tables: dict[str, pd.DataFrame], folder: str | Path) -> None:
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for t, df in tables.items():
        df.to_csv(folder / f"{t}.csv", index=False)
