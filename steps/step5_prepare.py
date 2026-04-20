"""
Step 5 — Prepare application payloads for human review.

For every organization where:
  - Application Status is "Researching" or "Ready"
  - At least one email channel is known

We generate a structured payload dict containing:
  - Recipient email (priority: HR > Apply > Info)
  - Email subject line
  - Cover letter PROMPT (not the letter itself — a human pastes this into
    their preferred tool, or a future AI step generates it)
  - All org metadata
  - Status: "Pending Human Review"

⚠  This step NEVER sends any email. It only writes a JSON file.
"""

import json
import pandas as pd
from datetime import date
from config import APPLICANT_NAME, APPLICANT_ROLE, APPLICANT_SKILLS
from utils.logger import log


READY_STATUSES = {"Researching", "Ready"}


def pick_email(row) -> str:
    """Choose best available recipient email."""
    for col in ["HR Email", "Apply Email", "Info Email"]:
        val = str(row.get(col, "")).strip()
        if val and "@" in val:
            return val
    return ""


def build_subject(org_name: str, role: str, applicant_name: str) -> str:
    return f"Application — {role} — {applicant_name} — {org_name}"


def build_cover_letter_prompt(row: pd.Series) -> str:
    """
    Build a detailed prompt that a human (or AI tool) can use to write
    a tailored cover letter. Not the letter itself.
    """
    custom = str(row.get("Custom Requirement", "")).strip()
    custom_instruction = f"\n- Custom requirement: {custom}" if custom else ""

    prompt = f"""Write a professional cover letter for the following application:

Applicant: {APPLICANT_NAME}
Applying for: {APPLICANT_ROLE} roles
Organization: {row.get('Organization Name', '')}
Vertical: {row.get('Vertical', '')}
Country: {row.get('Country', '')}
Applicant skills: {', '.join(APPLICANT_SKILLS)}{custom_instruction}

Instructions:
- Keep it to 3 short paragraphs (opening, value proposition, closing)
- Match the tone to the organization's industry and country culture
- Do NOT fabricate specific project names or metrics
- End with a clear call to action
- Date: {date.today().strftime('%B %d, %Y')}
"""
    return prompt.strip()


def prepare_payloads(df: pd.DataFrame) -> list[dict]:
    """
    Return a list of payload dicts for all actionable organizations.
    Sets Application Status = 'Pending Human Review' in the DataFrame
    (caller is responsible for saving the updated df).
    """
    payloads = []

    for idx, row in df.iterrows():
        status = str(row.get("Application Status", "")).strip()
        if status not in READY_STATUSES:
            continue

        email = pick_email(row)
        if not email:
            log("prepare", f"Skipping {row.get('Organization Name')} — no email found")
            continue

        payload = {
            "id":                 idx,
            "status":             "Pending Human Review",
            "vertical":           str(row.get("Vertical", "")),
            "organization":       str(row.get("Organization Name", "")),
            "website":            str(row.get("Website", "")),
            "careers_page":       str(row.get("Careers Page", "")),
            "recipient_email":    email,
            "subject":            build_subject(
                                    str(row.get("Organization Name", "")),
                                    APPLICANT_ROLE,
                                    APPLICANT_NAME,
                                  ),
            "cover_letter_prompt": build_cover_letter_prompt(row),
            "custom_requirement": str(row.get("Custom Requirement", "")),
            "country":            str(row.get("Country", "")),
            "notes":              str(row.get("Notes", "")),
            "human_approved":     False,   # must be set to True before sending
            "sent":               False,
        }
        payloads.append(payload)
        df.at[idx, "Application Status"] = "Pending Human Review"

    log("prepare", f"Prepared {len(payloads)} payloads")
    return payloads
