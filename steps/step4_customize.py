"""
Step 4 — Apply organization-specific customization rules.

Rules are matched by:
  1. Exact org name match
  2. Domain keyword match
  3. Vertical-level default rules

The resulting rule string is stored in the "Custom Requirement" column
and used by Step 5 when generating the cover-letter prompt.
"""

import pandas as pd
from config import VERTICAL_DEFAULT_RULES, ORG_CUSTOM_RULES
from utils.logger import log


def match_org_rule(org_name: str, website: str) -> str:
    """
    Look up an org-specific rule. Falls back to domain keyword matching.
    Returns rule string or "" if none found.
    """
    # Exact match (case-insensitive)
    for key, rule in ORG_CUSTOM_RULES.items():
        if key.lower() in org_name.lower():
            return rule

    # Domain keyword match
    domain = str(website).lower()
    for key, rule in ORG_CUSTOM_RULES.items():
        if key.lower().replace(" ", "") in domain.replace("-", ""):
            return rule

    return ""


def apply_customization_rules(df: pd.DataFrame) -> pd.DataFrame:
    """
    Populate the Custom Requirement column for every row.
    Org-specific rules take priority; vertical defaults fill the rest.
    """
    df = df.copy()
    updated = 0

    for idx, row in df.iterrows():
        org      = str(row.get("Organization Name", ""))
        website  = str(row.get("Website", ""))
        vertical = str(row.get("Vertical", ""))
        existing = str(row.get("Custom Requirement", "")).strip()

        if existing:          # already has a rule — don't overwrite
            continue

        # 1. Org-specific rule
        rule = match_org_rule(org, website)

        # 2. Vertical default fallback
        if not rule:
            for v_key, v_rule in VERTICAL_DEFAULT_RULES.items():
                if v_key.lower() in vertical.lower():
                    rule = v_rule
                    break

        if rule:
            df.at[idx, "Custom Requirement"] = rule
            updated += 1

    log("customize", f"Customization rules applied to {updated} rows")
    return df
