# IT Prospecting Pipeline

Automated discovery + structured preparation + human-reviewed submission.

## Project structure

```
it_prospecting/
├── pipeline.py          # Main entry point
├── config.py            # All verticals, seed orgs, rules — EDIT THIS
├── requirements.txt
├── steps/
│   ├── step1_init.py    # Initialize sheet schema
│   ├── step2_discover.py# Discover organizations per vertical
│   ├── step3_emails.py  # Locate careers/contact/email channels
│   ├── step4_customize.py # Apply org-specific customization rules
│   └── step5_prepare.py # Prepare payloads for human review
└── utils/
    ├── sheet.py         # CSV load/save helpers
    └── logger.py        # Timestamped console logger
```

## Setup

```bash
# 1. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Edit config.py — set your name, role, skills, add orgs, adjust rules
```

## Usage

Run steps individually or all at once:

```bash
# Step 1 — Initialize the CSV sheet with all 14 IT verticals
python pipeline.py --verticals

# Step 2 — Discover organizations for each vertical
python pipeline.py --discover

# Step 3 — Crawl org websites to find careers pages + emails
python pipeline.py --emails

# Step 4 — Apply cover-letter customization rules
python pipeline.py --customize

# Step 5 — Generate application payloads (JSON) for human review
python pipeline.py --prepare

# Run everything in one go
python pipeline.py --all

# Use a custom sheet path
python pipeline.py --all --sheet my_prospects.csv

# Slow down requests (be polite to servers)
python pipeline.py --emails --delay 2.5
```

## Output files

| File | Description |
|------|-------------|
| `prospects.csv` | Main Google Sheet–compatible spreadsheet |
| `payloads_pending_review.json` | Prepared payloads awaiting human approval |

## ⚠ Safety constraint

`payloads_pending_review.json` contains `"human_approved": false` on every record.
**No email is ever sent by this pipeline.** To submit an application:

1. Open the JSON file
2. Review and edit each payload's subject, body prompt, and recipient
3. Generate your cover letter using the `cover_letter_prompt` field
4. Send manually — or use the Gmail/Outlook API only after setting
   `"human_approved": true` in your own send script

## Customization

- **Add organizations**: edit `SEED_ORGANIZATIONS` in `config.py`
- **Add cover-letter rules**: edit `ORG_CUSTOM_RULES` in `config.py`
- **Change applicant details**: edit `APPLICANT_NAME`, `APPLICANT_ROLE`,
  `APPLICANT_SKILLS` at the top of `config.py`
- **Add a vertical**: add to the `VERTICALS` list and add a seed entry
