"""
config.py — Central configuration for the IT Prospecting Pipeline.

Edit the sections below to customize:
  - Your personal details (APPLICANT_*)
  - Seed organizations per vertical
  - Org-specific cover-letter customization rules
  - Vertical-level default rules
"""

# ── Applicant details ────────────────────────────────────────────────────────
# Update these before running Step 5

APPLICANT_NAME  = "Abdul Faheem"
APPLICANT_ROLE  = "Software Engineer / IT Professional"
APPLICANT_SKILLS = [
    "Python", "REST APIs", "SQL", "Git", "Problem Solving",
    "Communication", "Agile/Scrum",
]


# ── Sheet schema ─────────────────────────────────────────────────────────────

SCHEMA_COLUMNS = [
    "Vertical",
    "Organization Name",
    "Website",
    "Careers Page",
    "Contact Page",
    "Apply Email",
    "Info Email",
    "HR Email",
    "Source URL",
    "Country",
    "Notes",
    "Custom Requirement",
    "Application Status",
]


# ── IT Verticals ─────────────────────────────────────────────────────────────

VERTICALS = [
    "Finance / FinTech",
    "Healthcare / HealthTech",
    "Travel & Hospitality",
    "E-Commerce & Retail",
    "Media & Entertainment",
    "Marketing & Advertising",
    "Aviation & Logistics",
    "Food & Agriculture",
    "Education & Training",
    "Construction & Manufacturing",
    "GovTech",
    "GreenTech",
    "Cybersecurity",
    "AI & Data Science",
]


# ── Seed organizations ───────────────────────────────────────────────────────
# These are included in every discovery run as a reliable baseline.
# Add more organizations by following the same dict structure.

SEED_ORGANIZATIONS: dict[str, list[dict]] = {
    "Finance / FinTech": [
        {"name": "Stripe",       "website": "stripe.com",        "careers": "stripe.com/jobs",      "country": "USA",      "notes": "API-first payments"},
        {"name": "Klarna",       "website": "klarna.com",        "careers": "klarna.com/careers",   "country": "Sweden",   "notes": "BNPL leader"},
        {"name": "Faysal Bank",  "website": "faysalbank.com",    "careers": "faysalbank.com/careers","country": "Pakistan", "notes": "Islamic banking"},
        {"name": "HBL",          "website": "hbl.com",           "careers": "hbl.com/careers",      "country": "Pakistan", "notes": "Largest bank in PK"},
        {"name": "SadaPay",      "website": "sadapay.pk",        "careers": "sadapay.pk/careers",   "country": "Pakistan", "notes": "Digital neobank"},
    ],
    "Healthcare / HealthTech": [
        {"name": "Sehat Kahani", "website": "sehatkahani.com",   "careers": "sehatkahani.com/jobs",  "country": "Pakistan", "notes": "Telehealth platform"},
        {"name": "Nabta Health", "website": "nabtahealth.com",   "careers": "nabtahealth.com/careers","country": "UAE",     "notes": "Women's digital health"},
        {"name": "Shifa4U",      "website": "shifa4u.com",       "careers": "shifa4u.com/careers",   "country": "Pakistan", "notes": "Online clinic PK"},
        {"name": "Epic Systems", "website": "epic.com",          "careers": "epic.com/careers",      "country": "USA",      "notes": "Largest EHR system"},
    ],
    "Travel & Hospitality": [
        {"name": "Booking.com",  "website": "booking.com",       "careers": "careers.booking.com",   "country": "Netherlands", "notes": ""},
        {"name": "Airbnb",       "website": "airbnb.com",        "careers": "careers.airbnb.com",    "country": "USA",          "notes": ""},
        {"name": "Sastaticket",  "website": "sastaticket.pk",    "careers": "sastaticket.pk/careers","country": "Pakistan",     "notes": "Travel OTA PK"},
    ],
    "E-Commerce & Retail": [
        {"name": "Daraz",        "website": "daraz.pk",          "careers": "daraz.pk/careers",      "country": "Pakistan", "notes": "Alibaba subsidiary"},
        {"name": "Shopify",      "website": "shopify.com",       "careers": "shopify.com/careers",   "country": "Canada",   "notes": ""},
        {"name": "Markhor",      "website": "markhor.com",       "careers": "markhor.com/jobs",      "country": "Pakistan", "notes": "Artisan goods brand"},
        {"name": "Goto.com.pk",  "website": "goto.com.pk",       "careers": "goto.com.pk/careers",   "country": "Pakistan", "notes": "Local e-commerce"},
    ],
    "Media & Entertainment": [
        {"name": "Spotify",      "website": "spotify.com",       "careers": "spotifyjobs.com",       "country": "Sweden",   "notes": ""},
        {"name": "ARY Digital",  "website": "ary.tv",            "careers": "ary.tv/careers",        "country": "Pakistan", "notes": "Largest PK media group"},
        {"name": "Geo TV",       "website": "geo.tv",            "careers": "geo.tv/careers",        "country": "Pakistan", "notes": ""},
    ],
    "Marketing & Advertising": [
        {"name": "Publicis",     "website": "publicisgroupe.com","careers": "publicisgroupe.com/en/careers","country": "France", "notes": ""},
        {"name": "Brainchild",   "website": "brainchild.co",     "careers": "brainchild.co/careers", "country": "Pakistan", "notes": "Digital agency PK"},
        {"name": "Digital Eggheads","website":"digitaleggheads.com","careers":"digitaleggheads.com/careers","country":"Pakistan","notes":"SEO/SEM agency"},
    ],
    "Aviation & Logistics": [
        {"name": "Pakistan Airlines","website":"piac.com.pk",    "careers": "piac.com.pk/careers",   "country": "Pakistan", "notes": "National carrier"},
        {"name": "TCS",          "website": "tcs.com.pk",        "careers": "tcs.com.pk/careers",    "country": "Pakistan", "notes": "Courier & logistics"},
        {"name": "Leopard Courier","website":"leopardscourier.com","careers":"leopardscourier.com/careers","country":"Pakistan","notes":""},
    ],
    "Food & Agriculture": [
        {"name": "Airlift (Grocery)","website":"airlift.pk",     "careers": "airlift.pk/careers",    "country": "Pakistan", "notes": "Quick commerce"},
        {"name": "Farmdar",      "website": "farmdar.com",       "careers": "farmdar.com/careers",   "country": "Pakistan", "notes": "AgriTech — satellite crop monitoring"},
    ],
    "Education & Training": [
        {"name": "Coursera",     "website": "coursera.org",      "careers": "coursera.org/about/careers","country": "USA",   "notes": ""},
        {"name": "Sabaq Foundation","website":"sabaq.pk",        "careers": "sabaq.pk/careers",      "country": "Pakistan", "notes": "Free Urdu education"},
        {"name": "Taleemabad",   "website": "taleemabad.com",    "careers": "taleemabad.com/careers","country": "Pakistan",  "notes": "EdTech startup"},
        {"name": "Ilmversity",   "website": "ilmversity.com",    "careers": "ilmversity.com/careers","country": "Pakistan",  "notes": "Online university"},
    ],
    "Construction & Manufacturing": [
        {"name": "Nespak",       "website": "nespak.com.pk",     "careers": "nespak.com.pk/careers", "country": "Pakistan", "notes": "Engineering consultancy"},
        {"name": "DHA Bahawalpur","website":"dhabahawalpur.com", "careers": "dhabahawalpur.com/careers","country":"Pakistan","notes":"Real estate / infra"},
        {"name": "Descon",       "website": "descon.com",        "careers": "descon.com/careers",    "country": "Pakistan", "notes": "Engineering & construction"},
    ],
    "GovTech": [
        {"name": "NITB Pakistan","website": "nitb.gov.pk",       "careers": "nitb.gov.pk/careers",   "country": "Pakistan", "notes": "National IT Board"},
        {"name": "e-ROZGAAR",    "website": "erozgaar.punjab.gov.pk","careers":"erozgaar.punjab.gov.pk","country":"Pakistan","notes":"Govt freelancing program"},
        {"name": "STZA",         "website": "stza.gov.pk",       "careers": "stza.gov.pk/careers",   "country": "Pakistan", "notes": "Special Tech Zones Authority"},
    ],
    "GreenTech": [
        {"name": "Oikolab",      "website": "oikolab.com",       "careers": "oikolab.com/careers",   "country": "Global",   "notes": "Climate data API"},
        {"name": "Reon Energy",  "website": "reonenergy.com",    "careers": "reonenergy.com/careers","country": "Pakistan",  "notes": "Solar energy provider"},
        {"name": "Loom Solar",   "website": "loomsolar.com",     "careers": "loomsolar.com/careers", "country": "India",    "notes": "Solar panels"},
    ],
    "Cybersecurity": [
        {"name": "Systems Limited","website":"systemsltd.com",   "careers": "systemsltd.com/careers","country": "Pakistan",  "notes": "Largest IT co in PK; CMMI L5"},
        {"name": "CrowdStrike",  "website": "crowdstrike.com",   "careers": "crowdstrike.com/careers","country": "USA",      "notes": "Falcon platform"},
        {"name": "NETSOL Technologies","website":"netsoltech.com","careers":"netsoltech.com/careers","country":"Pakistan",   "notes": "Listed on NASDAQ"},
        {"name": "Trillo Cyber", "website": "trillocyber.com",   "careers": "trillocyber.com/careers","country": "Pakistan", "notes": ""},
    ],
    "AI & Data Science": [
        {"name": "Anthropic",    "website": "anthropic.com",     "careers": "anthropic.com/jobs",    "country": "USA",      "notes": "Safety-focused AI lab"},
        {"name": "Arbisoft",     "website": "arbisoft.com",      "careers": "arbisoft.com/careers",  "country": "Pakistan", "notes": "Django/React/ML shop"},
        {"name": "Folio3",       "website": "folio3.com",        "careers": "folio3.com/careers",    "country": "Pakistan", "notes": "AI & enterprise software"},
        {"name": "10Pearls",     "website": "10pearls.com",      "careers": "10pearls.com/careers",  "country": "Pakistan", "notes": "Product engineering"},
        {"name": "Convex Interactive","website":"convexinteractive.com","careers":"convexinteractive.com/careers","country":"Pakistan","notes":"AI+mobile"},
    ],
}


# ── Org-specific cover-letter customization rules ────────────────────────────
# Keys are matched by substring — add your own orgs here.

ORG_CUSTOM_RULES: dict[str, str] = {
    "Stripe":          "Emphasize API integration projects and developer tooling experience",
    "Klarna":          "Highlight any BNPL, payments, or fintech domain knowledge",
    "SadaPay":         "Mention knowledge of SBP regulations and neobank UX",
    "HBL":             "Stress reliability, security awareness, and banking domain",
    "Sehat Kahani":    "Highlight Python/ML skills; mention telehealth or social impact",
    "Shifa4U":         "Focus on patient-facing UX and healthcare data sensitivity",
    "Daraz":           "Reference large-scale e-commerce, Alibaba ecosystem, logistics APIs",
    "Shopify":         "Mention merchant success, Rails/Go experience, distributed systems",
    "Sabaq Foundation":"Emphasize mission-driven work, Urdu content, social impact",
    "Arbisoft":        "Highlight Django + React stack; mention open-source contributions",
    "Systems Limited": "Reference CMMI/ISO standards; highlight enterprise/banking projects",
    "NETSOL":          "Mention leasing/fleet domain; stress Java/Oracle or .NET skills",
    "CrowdStrike":     "Stress threat intelligence, cloud security, Falcon platform knowledge",
    "Anthropic":       "Align strongly with responsible AI values and safety research",
    "Folio3":          "Emphasize AI/ML project delivery; mention cloud (AWS/Azure) experience",
    "10Pearls":        "Highlight product engineering mindset and cross-functional teamwork",
    "NITB":            "Use formal tone; reference e-governance and public-sector IT",
    "Reon Energy":     "Mention sustainability values; any IoT or embedded experience",
    "Farmdar":         "Mention remote sensing, GIS, or satellite data if applicable",
    "TCS":             "Stress logistics optimization, route planning, or last-mile delivery",
    "ARY":             "Mention streaming, content delivery, or broadcast technology",
}


# ── Vertical-level default rules ─────────────────────────────────────────────
# Used when no org-specific rule is found.

VERTICAL_DEFAULT_RULES: dict[str, str] = {
    "Finance":          "Mention compliance awareness, data integrity, and security consciousness",
    "Healthcare":       "Stress data privacy (HIPAA awareness), reliability, and patient safety",
    "Travel":           "Highlight real-time systems, booking APIs, or customer experience",
    "E-Commerce":       "Emphasize scalability, payment integration, and conversion optimization",
    "Media":            "Mention streaming protocols, CDN knowledge, or content management",
    "Marketing":        "Reference analytics, A/B testing, or campaign automation experience",
    "Aviation":         "Stress reliability, real-time data processing, and safety-critical systems",
    "Food":             "Highlight supply-chain optimization or IoT/sensor data experience",
    "Education":        "Emphasize accessibility, learning outcomes, and content delivery",
    "Construction":     "Mention project management tools, BIM, or engineering software",
    "GovTech":          "Use formal tone; reference transparency, citizen services, public impact",
    "GreenTech":        "Lead with sustainability values; mention energy data or IoT",
    "Cybersecurity":    "Highlight security fundamentals, threat modeling, or incident response",
    "AI":               "Mention specific ML frameworks (PyTorch/TF/sklearn); show curiosity",
}
