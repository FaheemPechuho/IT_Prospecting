"""
IT Prospecting Pipeline — Main Orchestrator
============================================
Run:  python pipeline.py
Flags:
  --verticals       Step 1: initialize sheet with IT verticals
  --discover        Step 2: discover organizations per vertical
  --emails          Step 3: locate careers/contact/email channels
  --customize       Step 4: apply org-specific customization rules
  --prepare         Step 5: prepare application payloads (JSON)
  --all             Run all steps in sequence
  --sheet FILE      Path to CSV sheet (default: prospects.csv)
"""

import argparse
import sys
from pathlib import Path

from steps.step1_init       import initialize_sheet
from steps.step2_discover   import discover_organizations
from steps.step3_emails     import locate_email_channels
from steps.step4_customize  import apply_customization_rules
from steps.step5_prepare    import prepare_payloads
from utils.sheet            import load_sheet, save_sheet
from utils.logger           import log, banner


def main():
    parser = argparse.ArgumentParser(description="IT Prospecting Pipeline")
    parser.add_argument("--verticals",  action="store_true", help="Step 1: init sheet")
    parser.add_argument("--discover",   action="store_true", help="Step 2: discover orgs")
    parser.add_argument("--emails",     action="store_true", help="Step 3: locate emails")
    parser.add_argument("--customize",  action="store_true", help="Step 4: customize rules")
    parser.add_argument("--prepare",    action="store_true", help="Step 5: prepare payloads")
    parser.add_argument("--all",        action="store_true", help="Run all steps")
    parser.add_argument("--sheet",      default="prospects.csv", help="CSV sheet path")
    parser.add_argument("--delay",      type=float, default=1.5,
                        help="Seconds between HTTP requests (be polite)")
    args = parser.parse_args()

    if not any([args.verticals, args.discover, args.emails,
                args.customize, args.prepare, args.all]):
        parser.print_help()
        sys.exit(0)

    sheet_path = Path(args.sheet)
    run_all    = args.all

    banner("IT Prospecting Pipeline")

    # ── Step 1 ──────────────────────────────────────────────────────────────
    if run_all or args.verticals:
        log("Step 1", "Initializing sheet with IT verticals")
        df = initialize_sheet()
        save_sheet(df, sheet_path)
        log("Step 1", f"Sheet saved → {sheet_path}  ({len(df)} rows)")

    # ── Step 2 ──────────────────────────────────────────────────────────────
    if run_all or args.discover:
        log("Step 2", "Discovering organizations per vertical")
        df = load_sheet(sheet_path)
        df = discover_organizations(df, delay=args.delay)
        save_sheet(df, sheet_path)
        log("Step 2", f"Discovery complete → {len(df)} rows")

    # ── Step 3 ──────────────────────────────────────────────────────────────
    if run_all or args.emails:
        log("Step 3", "Locating careers & contact email channels")
        df = load_sheet(sheet_path)
        df = locate_email_channels(df, delay=args.delay)
        save_sheet(df, sheet_path)
        log("Step 3", "Email discovery complete")

    # ── Step 4 ──────────────────────────────────────────────────────────────
    if run_all or args.customize:
        log("Step 4", "Applying organization-specific customization rules")
        df = load_sheet(sheet_path)
        df = apply_customization_rules(df)
        save_sheet(df, sheet_path)
        log("Step 4", "Customization rules applied")

    # ── Step 5 ──────────────────────────────────────────────────────────────
    if run_all or args.prepare:
        log("Step 5", "Preparing application payloads for human review")
        df = load_sheet(sheet_path)
        payloads = prepare_payloads(df)
        out = Path("payloads_pending_review.json")
        import json
        out.write_text(json.dumps(payloads, indent=2, ensure_ascii=False))
        log("Step 5", f"{len(payloads)} payloads written → {out}")
        log("Step 5", "⚠  Human review required before any submission")

    banner("Pipeline complete")


if __name__ == "__main__":
    main()
