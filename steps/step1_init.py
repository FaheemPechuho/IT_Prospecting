"""
Step 1 — Initialize the Google Sheet / CSV with IT verticals and schema.
"""

import pandas as pd
from config import VERTICALS, SCHEMA_COLUMNS


def initialize_sheet() -> pd.DataFrame:
    """
    Create a fresh DataFrame with one seed row per IT vertical.
    All contact/email columns are empty — they'll be filled in later steps.
    """
    rows = []
    for vertical in VERTICALS:
        rows.append({
            "Vertical":             vertical,
            "Organization Name":    "",
            "Website":              "",
            "Careers Page":         "",
            "Contact Page":         "",
            "Apply Email":          "",
            "Info Email":           "",
            "HR Email":             "",
            "Source URL":           "",
            "Country":              "",
            "Notes":                "",
            "Custom Requirement":   "",
            "Application Status":   "Not started",
        })

    df = pd.DataFrame(rows, columns=SCHEMA_COLUMNS)
    return df
