"""
Step 3 — Locate careers pages, contact pages, and email channels.

For each organization:
  1. Try common career/contact path suffixes on their website
  2. Extract all emails matching HR/careers/apply/info patterns
  3. Populate: Careers Page, Contact Page, Apply Email, Info Email, HR Email
"""

import re
import time
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

from utils.logger import log


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; IT-Prospecting-Pipeline/1.0; "
        "educational research project)"
    )
}

# Path suffixes to try, in priority order
CAREER_PATHS  = ["/careers", "/jobs", "/hiring", "/join-us",
                 "/join", "/work-with-us", "/opportunities"]
CONTACT_PATHS = ["/contact", "/contact-us", "/about/contact",
                 "/about", "/team", "/people"]

# Email prefix patterns, from most to least specific
HR_PREFIXES      = ["hr", "humanresources", "people", "talent", "recruitment"]
APPLY_PREFIXES   = ["apply", "jobs", "careers", "hiring", "applications"]
INFO_PREFIXES    = ["info", "hello", "contact", "general", "enquiries",
                    "enquiry", "mail", "support"]

EMAIL_REGEX = re.compile(
    r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
)


def normalise_url(website: str) -> str:
    """Ensure the website has a scheme."""
    website = str(website).strip().rstrip("/")
    if not website.startswith("http"):
        website = "https://" + website
    return website


def safe_get(url: str, timeout: int = 8) -> requests.Response | None:
    """GET with error suppression."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=timeout,
                            allow_redirects=True)
        return resp if resp.status_code < 400 else None
    except requests.RequestException:
        return None


def extract_emails_from_html(html: str) -> list[str]:
    """Find all email addresses in raw HTML / text."""
    emails = EMAIL_REGEX.findall(html)
    # Filter garbage (image names, etc.)
    return [e.lower() for e in emails
            if "." in e.split("@")[1]
            and not e.endswith((".png", ".jpg", ".gif", ".svg", ".css", ".js"))]


def classify_emails(emails: list[str]) -> dict:
    """
    Sort emails into hr_email, apply_email, info_email buckets.
    Returns {"hr": str, "apply": str, "info": str}
    """
    result = {"hr": "", "apply": "", "info": ""}
    for email in emails:
        prefix = email.split("@")[0].lower()
        if not result["hr"] and any(p in prefix for p in HR_PREFIXES):
            result["hr"] = email
        elif not result["apply"] and any(p in prefix for p in APPLY_PREFIXES):
            result["apply"] = email
        elif not result["info"] and any(p in prefix for p in INFO_PREFIXES):
            result["info"] = email
    return result


def find_page(base_url: str, paths: list[str]) -> tuple[str, str]:
    """
    Try each path in order; return (found_url, html) for the first 200 response.
    """
    for path in paths:
        url  = urljoin(base_url + "/", path.lstrip("/"))
        resp = safe_get(url)
        if resp and resp.status_code == 200:
            return url, resp.text
    return "", ""


def process_organization(website: str) -> dict:
    """
    Crawl an organization's website to find careers/contact URLs and emails.
    Returns a dict with keys: careers_page, contact_page,
                               apply_email, info_email, hr_email
    """
    base = normalise_url(website)
    result = {
        "careers_page": "",
        "contact_page": "",
        "apply_email":  "",
        "info_email":   "",
        "hr_email":     "",
    }

    all_emails: list[str] = []

    # ── Careers page ────────────────────────────────────────────────────
    careers_url, careers_html = find_page(base, CAREER_PATHS)
    if careers_url:
        result["careers_page"] = careers_url
        all_emails.extend(extract_emails_from_html(careers_html))

    # ── Contact page ────────────────────────────────────────────────────
    contact_url, contact_html = find_page(base, CONTACT_PATHS)
    if contact_url:
        result["contact_page"] = contact_url
        all_emails.extend(extract_emails_from_html(contact_html))

    # ── Home page (fallback) ─────────────────────────────────────────────
    if not all_emails:
        resp = safe_get(base)
        if resp:
            all_emails.extend(extract_emails_from_html(resp.text))

    # ── Classify emails ─────────────────────────────────────────────────
    classified = classify_emails(list(set(all_emails)))
    result["hr_email"]    = classified["hr"]
    result["apply_email"] = classified["apply"]
    result["info_email"]  = classified["info"]

    return result


# ── Main step function ───────────────────────────────────────────────────────

def locate_email_channels(df: pd.DataFrame, delay: float = 1.5) -> pd.DataFrame:
    """
    Iterate over all rows that have a Website but are missing email data.
    Update in-place and return the DataFrame.
    """
    df = df.copy()
    needs_crawl = df[
        df["Website"].notna() & (df["Website"] != "") &
        (df["Apply Email"].fillna("") == "") &
        (df["HR Email"].fillna("") == "")
    ].index.tolist()

    log("emails", f"{len(needs_crawl)} organizations to crawl")

    for i, idx in enumerate(needs_crawl, 1):
        row     = df.loc[idx]
        website = str(row["Website"]).strip()
        org     = str(row["Organization Name"])
        log("emails", f"[{i}/{len(needs_crawl)}] {org} ({website})")

        data = process_organization(website)

        if data["careers_page"] and not df.at[idx, "Careers Page"]:
            df.at[idx, "Careers Page"] = data["careers_page"]
        if data["contact_page"] and not df.at[idx, "Contact Page"]:
            df.at[idx, "Contact Page"] = data["contact_page"]
        if data["apply_email"]:
            df.at[idx, "Apply Email"] = data["apply_email"]
        if data["info_email"]:
            df.at[idx, "Info Email"]  = data["info_email"]
        if data["hr_email"]:
            df.at[idx, "HR Email"]    = data["hr_email"]

        # Mark progress
        has_email = any([data["apply_email"], data["hr_email"], data["info_email"]])
        if df.at[idx, "Application Status"] == "Not started" and has_email:
            df.at[idx, "Application Status"] = "Researching"

        time.sleep(delay)

    found = (
        (df["Apply Email"].fillna("") != "") |
        (df["HR Email"].fillna("") != "") |
        (df["Info Email"].fillna("") != "")
    ).sum()
    log("emails", f"Email channels found for {found} organizations")
    return df
