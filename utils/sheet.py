"""utils/sheet.py — CSV sheet load/save helpers."""

import pandas as pd
from pathlib import Path
from config import SCHEMA_COLUMNS


def load_sheet(path: Path | str) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Sheet not found: {path}\n"
            "Run  python pipeline.py --verticals  first."
        )
    df = pd.read_csv(path, dtype=str).fillna("")
    # Add any missing columns (forward-compatible)
    for col in SCHEMA_COLUMNS:
        if col not in df.columns:
            df[col] = ""
    return df[SCHEMA_COLUMNS]


def save_sheet(df: pd.DataFrame, path: Path | str) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding="utf-8-sig")
