# Clarté Index — Programmatic SEO Medical Aesthetics Directory MVP

A zero-dependency static site generator (`build.py`) for an honest, clinical-luxury medical aesthetics directory launching in **Montreal, QC**. Adding Ottawa, Toronto, or Vancouver later requires editing JSON files and rebuilding.

## Mission

Medical aesthetics is a glamorous industry. But beneath the glamour, transparency matters more — because these treatments don't act on a surface, they act on something deeply personal and individual: your body.

Clarté Index puts every treatment under a microscope. We examine exactly what each clinic is offering — the device and its generation, the hands operating it, the protocol, the price — and what that treatment will actually do to the body, so anyone can decide with clarity before anyone touches their skin.

## Project Structure

```text
cliniqueindex-mvp/
├── data/
│   ├── cities.json      # Active & coming-soon Canadian cities
│   ├── services.json    # Core services, evaluation criteria, and FAQs
│   ├── rubric.json      # Public 100-point weighted scoring rubric
│   └── clinics.json     # Clinic records (clearly labeled templates pending verification)
├── build.py             # Zero-dependency Python 3 static site generator
├── dist/                # Generated deploy-ready static site (HTML/CSS/JS/XML/TXT)
└── README.md
```

## Build Locally

Requires Python 3.9+ (no external packages):

```bash
python3 build.py
```

Override the canonical base URL for production:

```bash
SITE_URL=https://yourdomain.ca python3 build.py
```

The output in `dist/` includes:
- `index.html` (Homepage)
- `methodology/index.html` (Public rubric & zero-pay-to-rank policy)
- `montreal/<service-slug>/index.html` (5 Service × City pSEO landing pages with filtering, sorting, JSON-LD `ItemList`, `FAQPage`, `BreadcrumbList`)
- `clinics/<clinic-slug>/index.html` (Individual clinic profile pages with rubric breakdown bars)
- `sitemap.xml` and `robots.txt` (friendly to search engines and AI answer crawlers)
- `_headers` (Cloudflare Pages / Netlify) and `vercel.json` (clean URLs)

## Deploy (Free Tiers)

- **Cloudflare Pages:** Connect repo → Build command `python3 build.py` → Output directory `dist`. Or drag-and-drop `dist/` in the Cloudflare Pages dashboard.
- **Vercel:** Import repo → Build command `python3 build.py` → Output directory `dist`.
- **Netlify:** Connect repo → Build command `python3 build.py` → Publish directory `dist`.

## Adding Data

### 1. Add a real verified clinic
Append an object to `data/clinics.json` with `is_sample: false`, `verified_status: "Verified"`, actual `devices`, `credentials`, `pricing_notes`, `skin_tone_notes`, and numeric `0–100` dimension values inside `scores`. Keep `is_sponsored: false` for organic listings.

### 2. Activate a new city (e.g., Ottawa)
1. In `data/cities.json`, set `"is_active": true` and `"status": "active"` for `ottawa`.
2. Add clinic entries in `data/clinics.json` with `"city": "ottawa"`.
3. Run `python3 build.py` — all `/ottawa/<service>/` pages, clinic profiles, breadcrumbs, JSON-LD, and `sitemap.xml` entries generate automatically.

### 3. Add a new service
Append a service object to `data/services.json` with `slug`, `name`, `name_fr`, `evaluation_criteria`, and `faqs`, tag relevant clinics with that `slug`, and rebuild.

## Bilingual EN/FR Expansion

Every generated page includes `<link rel="alternate" hreflang="en-CA">`, `hreflang="fr-CA"`, and `x-default` placeholders. Both `cities.json` and `services.json` already store French titles (`name_fr`) ready for a `/fr/` build pass.

## Data Integrity & YMYL Note

This MVP intentionally ships with **no fabricated reviews, ratings, prices, or device claims** for real Montreal clinics. Keep `Educational & Regulatory Notice (Québec / CMQ & YMYL)` visible in the footer and service banners.
