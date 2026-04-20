"""
Step 2 — Discover organizations operating in each IT vertical.

Strategy (no paid API required):
  1. Use DuckDuckGo HTML search (no key needed) for "{vertical} companies hiring"
  2. Parse result titles + URLs to extract company names and websites
  3. Append new rows to the DataFrame (one row per organization)
  4. Seed data for common verticals is also bundled as a reliable fallback

Rate-limiting: a configurable delay is inserted between requests to be polite.
"""

import time
import re
import pandas as pd
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, quote_plus

from config   import VERTICALS, SCHEMA_COLUMNS, SEED_ORGANIZATIONS
from utils.logger import log


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; IT-Prospecting-Pipeline/1.0; "
        "educational research project)"
    )
}


# ── DuckDuckGo HTML search (no API key) ─────────────────────────────────────

def ddg_search(query: str, num_results: int = 8) -> list[dict]:
    """
    Scrape DuckDuckGo HTML results for a query.
    Returns list of {"title": ..., "url": ..., "snippet": ...}
    """
    url = f"https://html.duckduckgo.com/html/?q={quote_plus(query)}"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as e:
        log("discover", f"Search failed for '{query}': {e}")
        return []

    soup = BeautifulSoup(resp.text, "html.parser")
    results = []
    for r in soup.select(".result__body")[:num_results]:
        title_el = r.select_one(".result__title")
        url_el   = r.select_one(".result__url")
        snip_el  = r.select_one(".result__snippet")
        if title_el and url_el:
            raw_url = url_el.get_text(strip=True)
            if not raw_url.startswith("http"):
                raw_url = "https://" + raw_url
            results.append({
                "title":   title_el.get_text(strip=True),
                "url":     raw_url,
                "snippet": snip_el.get_text(strip=True) if snip_el else "",
            })
    return results


def extract_domain(url: str) -> str:
    """Strip www. and return just the domain."""
    try:
        parsed = urlparse(url)
        host = parsed.netloc or parsed.path
        return re.sub(r"^www\.", "", host).strip("/")
    except Exception:
        return url


def infer_org_name(title: str, domain: str) -> str:
    """
    Best-effort company name from search result title.
    E.g. 'Careers at Stripe | Jobs' → 'Stripe'
    """
    # Remove common suffixes
    for noise in [" - Jobs", " | Jobs", " Careers", "| Careers", "- Careers",
                  " - Hiring", "| Hiring", " Jobs", " | Apply"]:
        title = title.replace(noise, "")
    # Take first meaningful segment
    parts = re.split(r"[|\-–—]", title)
    name = parts[0].strip()
    # Fallback to domain root
    if not name or len(name) > 60:
        name = domain.split(".")[0].title()
    return name


def infer_country(url: str, snippet: str) -> str:
    """Rough country hint from TLD or snippet keywords."""
    tld_map = {".pk": "Pakistan", ".uk": "UK", ".de": "Germany",
               ".ae": "UAE", ".in": "India", ".au": "Australia",
               ".ca": "Canada", ".sg": "Singapore"}
    for tld, country in tld_map.items():
        if tld in url:
            return country
    pk_hints = ["pakistan", "karachi", "lahore", "islamabad", "rawalpindi"]
    for h in pk_hints:
        if h in snippet.lower():
            return "Pakistan"
    return "Global"


# ── Main discovery function ──────────────────────────────────────────────────

def discover_organizations(df: pd.DataFrame, delay: float = 1.5) -> pd.DataFrame:
    """
    For each vertical, search for companies and append rows to the DataFrame.
    Seed data is always included; web search adds extra discoveries.
    """
    new_rows = []
    existing_domains = set(
        str(r).strip().lower() for r in df["Website"] if r
    )

    for vertical in VERTICALS:
        log("discover", f"Vertical: {vertical}")

        # ── 1. Seed organizations (reliable baseline) ────────────────────
        for org in SEED_ORGANIZATIONS.get(vertical, []):
            domain = org["website"]
            if domain in existing_domains:
                continue
            existing_domains.add(domain)
            new_rows.append({
                "Vertical":           vertical,
                "Organization Name":  org["name"],
                "Website":            domain,
                "Careers Page":       org.get("careers", ""),
                "Contact Page":       "",
                "Apply Email":        "",
                "Info Email":         "",
                "HR Email":           "",
                "Source URL":         "seed_data",
                "Country":            org.get("country", ""),
                "Notes":              org.get("notes", ""),
                "Custom Requirement": "",
                "Application Status": "Not started",
            })

        # ── 2. Web search for additional orgs ───────────────────────────
        queries = [
            f"{vertical} companies careers 2024",
            f"top {vertical} startups hiring",
        ]
        for query in queries:
            results = ddg_search(query, num_results=5)
            for r in results:
                domain = extract_domain(r["url"])
                if not domain or domain in existing_domains:
                    continue
                # Skip generic job boards
                if any(x in domain for x in ["linkedin", "indeed", "glassdoor",
                                              "rozee", "naukri", "monster",
                                              "wikipedia", "youtube"]):
                    continue
                existing_domains.add(domain)
                org_name = infer_org_name(r["title"], domain)
                country  = infer_country(r["url"], r["snippet"])
                new_rows.append({
                    "Vertical":           vertical,
                    "Organization Name":  org_name,
                    "Website":            domain,
                    "Careers Page":       "",
                    "Contact Page":       "",
                    "Apply Email":        "",
                    "Info Email":         "",
                    "HR Email":           "",
                    "Source URL":         r["url"],
                    "Country":            country,
                    "Notes":              r["snippet"][:120],
                    "Custom Requirement": "",
                    "Application Status": "Not started",
                })

            time.sleep(delay)

    # Remove seed placeholder rows (org name = "")
    df = df[df["Organization Name"] != ""].copy()

    new_df  = pd.DataFrame(new_rows, columns=SCHEMA_COLUMNS)
    result  = pd.concat([df, new_df], ignore_index=True)
    result  = result.drop_duplicates(subset=["Website"], keep="first")
    result  = result[result["Organization Name"] != ""].reset_index(drop=True)

    log("discover", f"Total organizations: {len(result)}")
    return result
