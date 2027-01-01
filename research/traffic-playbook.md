# Clarté Index — Traffic Growth & Prioritized Build Playbook

**Prepared:** 2026-12-31  
**Baseline Audited:** 1 active city (`montreal`), **11** live service pages in [`data/services.json`](../data/services.json), **15** organic Montreal clinics in [`data/clinics.json`](../data/clinics.json) (excluding 1 placeholder sponsored slot `sample-sponsored-spotlight`), **29** URLs currently in [`dist/sitemap.xml`](../dist/sitemap.xml).  
**Data & Demand Standard:**
- Every clinic count, score count, device count, neighborhood count, and build-gap check was derived programmatically from `data/*.json`, `build.py`, and `dist/` on `2026-12-31` and is enumerated before counting.
- Every demand claim is labeled **`VERIFIED`** (with source + date) or **`INFERRED`**. No search volumes are fabricated.
- Companion document: [`research/keyword-map-montreal.md`](keyword-map-montreal.md).

---

## 1. Prioritized Traffic Build Backlog (In Execution Order)

Before launching new URLs, **Priority 0** fixes structural leaks already hurting the 29 live pages. Priorities 1–7 then layer the highest-traffic, highest-moat content assets in sequence.

| Priority | Backlog Wave / Page Type | Target Query Cluster (Demand Label) | Why Clarté Should Rank (Unique Data Moat vs. Incumbents) | Exact Data / Engineering Needed |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | **Sitewide Technical & AI-Citation Fixes** *(Existing 11 service pages + Home + Footer + Sitemap)* | All existing EN Montreal head queries + AI answer-engine extraction (`INFERRED`; fixes broken `hreflang="fr-CA"` and missing `<table>` markup `VERIFIED` via repo audit `2026-12-31`) | Clinics never compare rivals; Yelp/Google Maps/RealSelf aggregate unverified star ratings without device models, CAD unit prices, or Fitzpatrick IV–VI exclusions. Fixing Clarté's HTML tables, answer-capsule price rows, footer links, and `dateModified` schema immediately lifts all 11 live pages. | Fix 8 verified `build.py` / `data/` gaps listed in Section 6; complete CMQ/OIIQ human verification pass for `provider_credentials` (currently `null` on **15/15** clinics) so weighted overall scores stop rendering as "Pending Verification." |
| **P1** | **Native Québec French (`/fr/montreal/...`) Mirror of Top-5 Services + Compare Pages** *(Bilingual Service & Comparison Pages)* | `épilation au laser montréal`, `prix botox unité montréal`, `injection lèvres montréal`, `morpheus8 montréal prix`, `raffermissement visage sans chirurgie montréal` (`INFERRED` query demand; **`VERIFIED` market size:** ~71%–72% French FOLS in 4.60M Montreal CMA, StatCan 2021 Census & July 2025 estimates) | Fixes broken `hreflang="fr-CA"` tags across all 29 live pages while entering an underserved Francophone SERP dominated by single-clinic marketing pages. No independent French-language technical comparison rubric exists in Québec. | Build `/fr/` generator path in `build.py`; native Québec FR translations of `services.json`, `rubric.json`, UI chrome, and clinic summary/pricing/safety notes (not machine-literal). |
| **P2** | **Montreal Deep Clinic-vs-Clinic Comparison Pages — Tier 1 Services** *(`/montreal/<slug>/compare/` for Ranks #1, #2, #3, #10a)* | `botox price per unit montreal`, `lip filler cost montreal`, `laser hair removal prices montreal`, `morpheus8 cost montreal`, `best [treatment] clinic montreal` (`INFERRED` query demand; **`VERIFIED` procedural ranks:** #1 Neuromodulators [7.89M ISAPS], #2 HA Fillers [6.34M ISAPS], #3 LHR [1.49M ISAPS], #10a RF Microneedling [5/5 Top-5 Montreal clinics], `market-top10-treatments-women.md` `2026-12-31`) | Side-by-side HTML `<table>` uniting exact CAD prices ($10–$15/unit Botox, $395–$850 fillers, $400–$550 full-body LHR, $675–$1,200 RF microneedling), named hardware, Fitzpatrick IV–VI flags, consultation fees, and 5/6 populated dimension scores — data that no clinic, aggregator, or review site compiles in one dated table. | Zero new research required to ship Tier 1 (8–14 mapped clinics already in `clinics.json` with 4–5/6 scores); add `comparison_table` renderer in `build.py`; backfill **Medicart / Épiderma** and **Ideal Body Clinic** (Part A #1 and #4) in Wave 2 so Montreal's largest operators appear in the tables. |
| **P3** | **High-Intent Device / Platform Comparison Pages** *(`/montreal/devices/<a-vs-b>/` — Top 4 hardware clusters)* | `gentlemax pro vs soprano ice vs triton`, `alexandrite vs diode vs nd yag dark skin`, `morpheus8 vs sylfirm x montreal`, `botox vs dysport vs nuceiva xeomin`, `bbl hero vs lumecca ipl` (`INFERRED` query demand; all platforms **`VERIFIED` present in `data/clinics.json`** on `2026-12-31`) | National blogs write generic device explainers with no local clinic pricing or availability; local clinics only pitch the single machine they own. Clarté pairs wavelength/needle-insulation physics with **which verified Montreal clinics own each platform and what they charge**. | Add `data/device_comparisons.json` referencing exact clinic slugs in `data/clinics.json` so tables stay programmatically synced with clinic records. |
| **P4** | **Montreal Deep Clinic-vs-Clinic Comparison Pages — Tier 2 Services** *(`/montreal/<slug>/compare/` for Ranks #4, #5, #6, #8, #9, #7)* | `ultherapy vs thermage cost montreal`, `chemical peel price montreal`, `co2 laser cost montreal`, `sculptra cost per vial montreal`, `bbl hero cost montreal`, `coolsculpting cost montreal` (`INFERRED`; **`VERIFIED` ISAPS 2024 Ranks #4–#9**, `market-top10-treatments-women.md` `2026-12-31`) | High-ticket, high-anxiety procedures ($400–$3,450/session) where non-reversibility (Sculptra/Radiesse), downtime (CO2 vs Clear+Brilliant), melasma risk (BBL/IPL), and PAH disclosure (cryolipolysis) make Clarté's technical rubric uniquely persuasive. | Backfill `devices[]` in `data/clinics.json` from `research/new-service-clinic-mapping.md` for `non-surgical-skin-tightening` (Victoria Park Ultherapy PRIME/Sofwave, Cosmedica Ultherapy/Thermage, Elle Thermage FLX), `laser-skin-resurfacing` (Victoria Park Halo/Moxi, Cosmedica Fraxel, Mediluxe CO2), and `non-surgical-body-contouring` (all 6 clinics currently have 0 body devices in `devices[]`). |
| **P5** | **Qualified Montreal Neighborhood Hubs** *(`/montreal/westmount/`, `/montreal/downtown-golden-square-mile/`, `/montreal/old-montreal-ville-marie/`)* | `medical aesthetics clinic westmount`, `medispa downtown montreal`, `botox old montreal`, `clinique médico-esthétique westmount` (`INFERRED`; **3–4 clinics** per qualifying hub **`VERIFIED`** in `clinics.json`) | Local "near me" + affluent enclave intent; Clarté surfaces cross-service clinic tables per neighborhood with verified medical director names, published consultation fees, and bilingual status instead of unverified map pins. | Normalize `neighborhood` strings in `data/clinics.json` into a structured `neighborhoods[]` array (so multi-branch clinics like Victoria Park cleanly appear in Westmount, Downtown, and Old Montreal without string-matching hacks). |
| **P6** | **Secondary Device Comparisons + Part A Clinic Expansion** *(Remaining 5 device pages + Medicart/Épiderma, Ideal Body, Dermamode)* | `fraxel vs halo vs coolpeel co2`, `ultherapy vs thermage vs xerf`, `sculptra vs radiesse vs harmonyca`, `hydrafacial vs bela md vs jetpeel`, plus branded clinic comparisons (`INFERRED`) | Closes the top-5 Montreal market-share gap: adding **Medicart/Épiderma** (19 Metro clinics) and **Ideal Body Clinic** (3 Metro clinics, 55 treatments) ensures Clarté ranks for branded `[Clinic A] vs [Clinic B]` queries across all 5 of Montreal's largest operators (`VERIFIED` in `research/market-top5-clinics.md`). | Run clinic-verification dossiers on Medicart/Épiderma, Ideal Body Clinic, and Dermamode; backfill `devices[]` in `clinics.json` for skin tightening and resurfacing. |
| **P7** | **Multi-City Expansion: Canada (Toronto → Vancouver → Ottawa → Calgary) then US Five (NYC → LA → Miami → Dallas → Chicago)** | City × 11-service head + comparison + Fitzpatrick/price clusters (`INFERRED` query demand; **`VERIFIED` populations:** 13.73M across 4 Canadian CMAs, StatCan July 2025; 57.26M across 5 US MSAs, US Census Bureau 2025) | Repeats Clarté's Montreal technical moat across North America's largest, most price-opaque medspa markets—where state/provincial regulatory differences (CPSO/CNO, CPSBC, CPSA, and US CPOM laws) make credential verification a high-trust differentiator. | Activate each city in `data/cities.json` (add `calgary` and 5 US cities), run primary clinic-verification pipeline (minimum 10–15 verified clinics per city before launch), localize regulatory notices and currency (CAD/USD). |

---

## 2. Montreal Deep Clinic-vs-Clinic Comparison Page Specs (Ordered by Top-10 Study)

All **11** services in `data/services.json` are ordered strictly by [`research/market-top10-treatments-women.md`](market-top10-treatments-women.md).

### Universal Comparison Table Schema (Required Across All Comparison Pages)
Every `/montreal/<service-slug>/compare/` page renders a clean, server-rendered HTML `<table>` (never collapsed inside `<details>`) with these **6 standardized columns** plus Clinic Name & Neighborhood:
1. **Clinic & Area** (linked to `/clinics/<slug>/`, languages badge)
2. **Device / Platform & Generation** (exact model/brand from `data/clinics.json`, flagging unnamed models explicitly as `Model unnamed`)
3. **Operator Credentials & Oversight** (named MD/specialty + operator type; active CMQ/OIIQ status explicitly marked `Pending CMQ/OIIQ verification` until Muse completes registry lookups)
4. **Published Price (CAD, pre-tax)** (exact per-unit / per-syringe / per-session CAD figures from `pricing_notes`, or explicit `Not published`)
5. **Fitzpatrick IV–VI Readiness & Exclusions** (`fitzpatrick_iv_vi_ready` flag + service-specific pigment/melasma/keloid caveats from `skin_tone_notes`)
6. **Consultation & Follow-Up Terms** (free vs paid fee, deductible policy, 2-week follow-up / written quote disclosures from `consultation_notes`)
7. **Dimension Scores (5 Populated + Credentials Pending)** (`Dev` / `Cred` / `Prot` / `Fitz` / `Price` / `Consult` — displaying numeric values for all non-null dimensions and `Pending` for `null` rather than hiding all scores behind a blank weighted badge)

### Qualification Rule (Derived Programmatically from `data/clinics.json`)
- **All clinics mapped to a service** in `data/clinics.json` currently have at least **2/6** non-null dimension scores (and **0/15** have `provider_credentials` populated because CMQ/OIIQ portals are CAPTCHA-gated).
- **Tier A — Full Comparison Qualifiers (`≥4/6` non-null dimension scores):** Featured in the primary ranked comparison table.
- **Tier B — Partial-Data Disclosed Rows (`2–3/6` non-null dimension scores — `peau-esthetique-medicale` [2/6], `station-l-medispa` [3/6], `belle-clinique-esthetique` [3/6]):** Included in the table with explicit `Pending` cells so major Montreal clinics are not silently omitted, visually badged `Partial Data`.

---

### #1. Injectables & Neuromodulators Comparison Page
- **Proposed Slug:** `/montreal/injectables-neuromodulators/compare/` *(FR: `/fr/montreal/injectables-neuromodulateurs/comparatif/`)*
- **Top-10 Study Rank:** **#1** (`VERIFIED`: ISAPS 2024 7,887,955; ASPS 2024 9,883,711; 12/12 Montreal Part A menus)
- **Qualifying Clinics from `data/clinics.json` (12 total — 9 Tier A [≥4/6 scores], 3 Tier B [2–3/6 scores]):**
  - *Tier A (9):* `clinique-face-md` (5/6), `victoria-park-medispa-montreal` (5/6), `dermapure-montreal-westmount` (5/6), `skn-md-montreal` (5/6), `elle-clinique-esthetique` (5/6), `dr-arie-benchetrit-cosmedica` (5/6), `centre-esthetique-montreal` (5/6), `mediluxe-montreal` (5/6), `clinique-novomedic` (4/6).
  - *Tier B (3):* `station-l-medispa` (3/6), `belle-clinique-esthetique` (3/6), `peau-esthetique-medicale` (2/6).
- **Key Comparison Differentiators Already in `clinics.json`:** Published per-unit CAD spread (**$10/unit** SKN MD, Mediluxe, NovoMédic Xeomin; **$11/unit** Victoria Park [BOEY $9/u]; **$12/unit** NovoMédic Botox/Nuceiva [Dysport $4/u]; **$12.50 nurse / $15 MD** Face MD; **$13/unit** Station L, Centre Esthétique; **$300+ start** PEAU; **Not published** Dermapure, Elle, Cosmedica, Belle Clinique) + MD-only vs tiered nurse/MD injectors + 2-week follow-up transparency.
- **Data Needed Before Build:** Ready to build immediately with existing `clinics.json`; prioritize CMQ/OIIQ licence check and add Medicart/Épiderma in Wave 2.

### #2. Dermal Fillers & Lip Augmentation Comparison Page
- **Proposed Slug:** `/montreal/dermal-fillers/compare/` *(FR: `/fr/montreal/agents-de-comblement/comparatif/`)*
- **Top-10 Study Rank:** **#2** (`VERIFIED`: ISAPS 2024 6,338,184; ASPS 2024 5,331,426 HA + 1,449,565 lip; 12/12 Montreal Part A menus)
- **Qualifying Clinics from `data/clinics.json` (11 total — 9 Tier A, 2 Tier B):**
  - *Tier A (9):* `clinique-face-md` (5/6), `victoria-park-medispa-montreal` (5/6), `dermapure-montreal-westmount` (5/6), `skn-md-montreal` (5/6), `elle-clinique-esthetique` (5/6), `dr-arie-benchetrit-cosmedica` (5/6), `centre-esthetique-montreal` (5/6), `mediluxe-montreal` (5/6), `clinique-novomedic` (4/6).
  - *Tier B (2):* `station-l-medispa` (3/6), `peau-esthetique-medicale` (2/6).
- **Key Comparison Differentiators Already in `clinics.json`:** Published half-syringe & full-syringe CAD pricing (**$395** ½ syr SKN MD & Centre Esthétique; **$500** 0.5 mL NovoMédic; **$550–$850** full 1 mL syringe across SKN MD, Victoria Park, Mediluxe, Centre Esthétique, PEAU, Face MD, NovoMédic; **from $400** Station L; **Not published** Dermapure, Elle, Cosmedica) + **Emergency Readiness Sub-Column** (only **2/11** clinics — `clinique-face-md` and `skn-md-montreal` — publish BOTH on-site hyaluronidase AND facial ultrasound imaging).
- **Data Needed Before Build:** Ready to build immediately; request HA brand confirmation for unnamed-brand clinics (SKN MD, Centre Esthétique, Mediluxe, Station L, Dermapure, Elle, PEAU).

### #3. Laser Hair Removal Comparison Page
- **Proposed Slug:** `/montreal/laser-hair-removal/compare/` *(FR: `/fr/montreal/epilation-laser/comparatif/`)*
- **Top-10 Study Rank:** **#3** (`VERIFIED`: ISAPS 2024 1,487,130; Québec Épiderma 3M+ treatments; 10/12 Part A menus)
- **Qualifying Clinics from `data/clinics.json` (14 total — 11 Tier A, 3 Tier B):**
  - *Tier A (11):* `clinique-face-md` (5/6), `victoria-park-medispa-montreal` (5/6), `dermapure-montreal-westmount` (5/6), `elle-clinique-esthetique` (5/6), `dr-arie-benchetrit-cosmedica` (5/6), `ml-aesthetic-clinic` (5/6), `centre-esthetique-montreal` (5/6), `aime-toi-m-toi` (5/6), `mediluxe-montreal` (5/6), `illuminate-laser-clinic` (4/6), `clinique-novomedic` (4/6).
  - *Tier B (3):* `station-l-medispa` (3/6 — flagged explicitly as Sciton BBL broad-spectrum light, not medical laser), `belle-clinique-esthetique` (3/6), `peau-esthetique-medicale` (2/6).
- **Key Comparison Differentiators Already in `clinics.json`:** Exact wavelength coverage (755nm Alex vs 810nm Diode vs 1064nm Nd:YAG), full-body & underarm/Brazilian CAD benchmarks (Aime-toi $55 underarm / $150 Brazilian / $459 full body + zero Fitzpatrick V–VI surcharge; Illuminate $400 basic full body; Centre Esthétique $75 underarm / $180 Brazilian; Mediluxe $550 full body; Elle $64–$85 underarm; Victoria Park from $84), and aesthetician-studio vs physician-directed oversight disclosure.
- **Data Needed Before Build:** Ready to build immediately (richest dataset in the repo: 14 clinics!). Add **Épiderma** in Wave 2 to anchor Québec's #1 LHR chain.

### #4. Non-Surgical Skin Tightening Comparison Page
- **Proposed Slug:** `/montreal/non-surgical-skin-tightening/compare/` *(FR: `/fr/montreal/raffermissement-cutane-non-chirurgical/comparatif/`)*
- **Top-10 Study Rank:** **#4** (`VERIFIED`: ISAPS 2024 1,239,306; ASDS #1 female consideration ~50%; 11/12 Part A menus)
- **Qualifying Clinics from `data/clinics.json` (5 total — 4 Tier A, 1 Tier B):**
  - *Tier A (4):* `victoria-park-medispa-montreal` (5/6), `skn-md-montreal` (5/6), `elle-clinique-esthetique` (5/6), `dr-arie-benchetrit-cosmedica` (5/6).
  - *Tier B (1):* `belle-clinique-esthetique` (3/6).
- **Table Columns Specific to Modality:** Add **Target Depth & Energy** (1.5–4.5 mm HIFU/SMAS vs monopolar/multipolar RF dermal heating) and **Repeat Cadence** (12–18 mos vs 3–6 session series).
- **Data Needed Before Build (BLOCKER):** Backfill `devices[]` and `pricing_notes` in `data/clinics.json` using already-verified `research/market-top10-treatments-women.md` & `research/new-service-clinic-mapping.md` entries: Victoria Park (`Ultherapy PRIME` $1,275–$3,175, `Sofwave`), Elle Clinique (`Thermage FLX` $1,800–$3,450), Cosmedica (`Ultherapy`, `Thermage`), and SKN MD (`XERF RF` $450–$1,550 itemized pricing).

### #5. Medical Facials & Peels Comparison Page
- **Proposed Slug:** `/montreal/medical-facials-peels/compare/` *(FR: `/fr/montreal/soins-medico-esthetiques-peelings/comparatif/`)*
- **Top-10 Study Rank:** **#5** (`VERIFIED`: ISAPS 2024 820,225 peels; ASDS #3 consideration ~38%; 11/12 Part A menus)
- **Qualifying Clinics from `data/clinics.json` (13 total — 10 Tier A, 3 Tier B):**
  - *Tier A (10):* `clinique-face-md` (5/6), `victoria-park-medispa-montreal` (5/6), `dermapure-montreal-westmount` (5/6), `skn-md-montreal` (5/6), `elle-clinique-esthetique` (5/6), `dr-arie-benchetrit-cosmedica` (5/6), `ml-aesthetic-clinic` (5/6), `centre-esthetique-montreal` (5/6), `mediluxe-montreal` (5/6), `clinique-novomedic` (4/6).
  - *Tier B (3):* `station-l-medispa` (3/6), `belle-clinique-esthetique` (3/6), `peau-esthetique-medicale` (2/6).
- **Key Comparison Differentiators Already in `clinics.json`:** Separates mechanical hydradermabrasion (`HydraFacial` vs `Bela MD` vs `JetPeel`) from acid-depth peels (`Lactic`/`Mandelic`/`Salicylic` vs `Jessner` vs `TCA 35%`), with clear published CAD prices ($150–$380 facials; $150–$650 peels) and pregnancy/melasma-safe callouts (Bela MD, Mandelic/ME LINE).
- **Data Needed Before Build:** Ready to build immediately; optional enhancement to split the table into two tabs/sections (Chemical Peels vs. Medical Hydradermabrasion).

### #6. Laser Skin Resurfacing Comparison Page
- **Proposed Slug:** `/montreal/laser-skin-resurfacing/compare/` *(FR: `/fr/montreal/resurfacage-laser/comparatif/`)*
- **Top-10 Study Rank:** **#6** (`VERIFIED`: ISAPS 2024 752,717 ablative; core to ASPS #3 Skin Resurfacing 3,703,305; 10/12 Part A menus)
- **Qualifying Clinics from `data/clinics.json` (7 total — 5 Tier A, 2 Tier B):**
  - *Tier A (5):* `clinique-face-md` (5/6), `victoria-park-medispa-montreal` (5/6), `dermapure-montreal-westmount` (5/6), `dr-arie-benchetrit-cosmedica` (5/6), `mediluxe-montreal` (5/6).
  - *Tier B (2):* `station-l-medispa` (3/6), `peau-esthetique-medicale` (2/6).
- **Table Columns Specific to Modality:** Add **Resurfacing Tier & Downtime** (Gentle Non-Ablative `Clear + Brilliant` 2–5d vs Hybrid `Sciton HALO` vs Fractional/Full Ablative `CoolPeel` / `CO₂` / `Fraxel re:pair` 7–14d).
- **Data Needed Before Build:** Backfill `devices[]` and resurfacing `pricing_notes` in `data/clinics.json` for Victoria Park (`Halo`, `Moxi`), Cosmedica (`Fraxel`), Mediluxe (`CO₂ laser`), Face MD (`CoolPeel` $800 / full CO2 $2,970), and Station L (`Halo` $1,250–$1,600+) from `research/market-top10-treatments-women.md` & `research/new-service-clinic-mapping.md`.

### #7. Non-Surgical Body Contouring Comparison Page
- **Proposed Slug:** `/montreal/non-surgical-body-contouring/compare/` *(FR: `/fr/montreal/remodelage-corporel-non-chirurgical/comparatif/`)*
- **Top-10 Study Rank:** **#7** (`VERIFIED`: ISAPS 2024 702,836; ASDS ~85% body / ~77% double-chin concern; 9/12 Part A menus)
- **Qualifying Clinics from `data/clinics.json` (6 total — 5 Tier A, 1 Tier B):**
  - *Tier A (5):* `clinique-face-md` (5/6), `victoria-park-medispa-montreal` (5/6), `skn-md-montreal` (5/6), `mediluxe-montreal` (5/6), `clinique-novomedic` (4/6).
  - *Tier B (1):* `station-l-medispa` (3/6).
- **Data Needed Before Build (BLOCKER):** **0 of 6** mapped clinics currently list their body-contouring platform inside `data/clinics.json` `devices[]`! Must first backfill verified devices & pricing from `research/new-service-clinic-mapping.md` & `research/market-top10-treatments-women.md` (Face MD `Emsculpt NEO` $850–$1,000; Victoria Park `CoolSculpting Elite` + `Emsculpt NEO`; Station L `Belkyra`; SKN MD `deoxycholic acid` $450/session; Mediluxe `CoolSculpting` + `EMSCULPT` + `deoxycholic acid`; NovoMédic `truSculpt iD` + `EMSCULPT`) plus PAH consent disclosures.

### #8. Collagen Biostimulators Comparison Page
- **Proposed Slug:** `/montreal/collagen-biostimulators/compare/` *(FR: `/fr/montreal/biostimulateurs-collagene/comparatif/`)*
- **Top-10 Study Rank:** **#8** (`VERIFIED`: ISAPS 2024 #8 PLLA 642,566 + #9 CaHA 418,173 [+87.7% vs 2020] = 1,060,739 combined; 10/12 Part A menus)
- **Qualifying Clinics from `data/clinics.json` (10 total — 9 Tier A, 1 Tier B):**
  - *Tier A (9):* `clinique-face-md` (5/6), `victoria-park-medispa-montreal` (5/6), `dermapure-montreal-westmount` (5/6), `skn-md-montreal` (5/6), `elle-clinique-esthetique` (5/6), `dr-arie-benchetrit-cosmedica` (5/6), `centre-esthetique-montreal` (5/6), `mediluxe-montreal` (5/6), `clinique-novomedic` (4/6).
  - *Tier B (1):* `station-l-medispa` (3/6).
- **Key Comparison Differentiators:** Non-dissolvable product disclosure (`Sculptra`/PLLA vs `Radiesse`/CaHA vs `HArmonyCa`), published per-vial CAD prices (SKN MD $700/vial, 2 for $1,350; Centre Esthétique $800/vial, 3 for $1,600; Face MD $950/vial; NovoMédic written quote), and keloid/nodule-prevention protocol transparency.
- **Data Needed Before Build:** Backfill SKN MD's ($700/$1,350/$2,600), Face MD's ($950), and Centre Esthétique's ($800/$1,600) biostimulator prices into `clinics.json` `pricing_notes` (already verified in `research/`).

### #9. BBL / IPL Photofacial Comparison Page
- **Proposed Slug:** `/montreal/bbl-ipl-photofacial/compare/` *(FR: `/fr/montreal/photorajeunissement-bbl-ipl/comparatif/`)*
- **Top-10 Study Rank:** **#9** (`VERIFIED`: ASPS #4 bundle 3,112,056; ASDS ~78% pigment concern; 10/12 Part A menus)
- **Qualifying Clinics from `data/clinics.json` (8 total — 6 Tier A, 2 Tier B):**
  - *Tier A (6):* `clinique-face-md` (5/6), `victoria-park-medispa-montreal` (5/6), `elle-clinique-esthetique` (5/6), `dr-arie-benchetrit-cosmedica` (5/6), `aime-toi-m-toi` (5/6), `mediluxe-montreal` (5/6).
  - *Tier B (2):* `station-l-medispa` (3/6 — `BBL Forever Clear™` acne/redness only), `peau-esthetique-medicale` (2/6).
- **Key Comparison Differentiators Already in `clinics.json`:** Platform tier (`Sciton BBL HERO` vs `Sciton BBL` vs `InMode Lumecca IPL` vs `Lumenis M22` vs `Viora IPL`), full-face CAD price spread ($199 trial–$300 Elle Lumecca; $249–$380 Elle M22; $350 Aime-toi Lumecca; $400 PEAU BBL HERO; $465 Face MD BBL; $510 Victoria Park BBL HERO), and explicit **Melasma & Fitzpatrick V–VI Refusal Transparency** (published by Face MD, Victoria Park, Cosmedica, Aime-toi, Mediluxe; missing on PEAU, Station L, Elle).
- **Data Needed Before Build:** Ready to build immediately.

### #10a. RF Microneedling Comparison Page
- **Proposed Slug:** `/montreal/rf-microneedling/compare/` *(FR: `/fr/montreal/microneedling-radiofrequence/comparatif/`)*
- **Top-10 Study Rank:** **#10 (RF Tier)** (`VERIFIED`: 8/12 Part A menus & **5/5** of Top-5 Montreal clinics)
- **Qualifying Clinics from `data/clinics.json` (8 total — 6 Tier A, 2 Tier B):**
  - *Tier A (6):* `clinique-face-md` (5/6), `victoria-park-medispa-montreal` (5/6), `dermapure-montreal-westmount` (5/6), `elle-clinique-esthetique` (5/6), `dr-arie-benchetrit-cosmedica` (5/6), `mediluxe-montreal` (5/6).
  - *Tier B (2):* `station-l-medispa` (3/6), `peau-esthetique-medicale` (2/6).
- **Key Comparison Differentiators Already in `clinics.json`:** Exact RF hardware (`Morpheus8` [5], `Sylfirm X` [2], `INTRAcel` [1], `Potenza` [1], `Infini` 49 insulated needles [1], unnamed [Mediluxe]), published CAD session pricing ($675 trial/$900 reg Elle Morpheus8; $750 PEAU INTRAcel; $750–$1,200 Victoria Park; $875 Station L Sylfirm X; $899 Mediluxe; $975/$1,175 Face MD Morpheus8), and melasma/PIH protocol differences (Face MD post-Morpheus8 bleaching protocol vs Station L Sylfirm X melasma targeting vs Victoria Park Infini insulated needles).
- **Data Needed Before Build:** Ready to build immediately (one of the highest-RPM, easiest-to-rank pages in the entire backlog).

### #10b. Medical Microneedling (Mechanical) — Hold Separate `/compare/` URL Until ≥5 Clinics Mapped
- **Proposed Disposition:** **In-page HTML comparison table on `/montreal/medical-microneedling/`** (do NOT spawn a separate `/compare/` URL yet).
- **Qualifying Clinics from `data/clinics.json` (3 total — all 3 Tier A [5/6 scores]):** `clinique-face-md`, `skn-md-montreal`, `centre-esthetique-montreal`.
- **Why Hold Standalone `/compare/`:** Only 3 clinics are currently mapped (vs 10/12 on Montreal menus in Part B), and only 1 named pen (`e-Derma Stamp / Twist`) is in `clinics.json`. Adding an inline comparison table directly on `/montreal/medical-microneedling/` avoids thin/duplicate pages until at least 2 more verified clinics (e.g., Victoria Park, Dermapure, Ideal Body) are mapped.

---

## 3. Device & Platform Comparison Pages (Strict `≥2` Platforms in `data/clinics.json` Rule)

Every proposed page below is verified programmatically against `data/clinics.json` `devices[]` on `2026-12-31`. Services with `<2` named platforms in `data/clinics.json` are explicitly excluded below.

### Qualified Device Comparison Pages (`9` Pages Where `≥2` Distinct Platforms Exist in `data/clinics.json`)

| # | Proposed Slug (`/montreal/devices/...`) | Platforms Verified in `data/clinics.json` (`devices[]`) + Clinic Enumerations | Target Queries (`INFERRED`) | Build Readiness |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `/montreal/devices/gentlemax-pro-vs-triton-vs-soprano-ice/` | **3 multi-clinic LHR systems** (+ 7 others in fleet): `Candela GentleMax Pro` (Victoria Park, Belle Clinique, Centre Esthétique — **3**), `InMode Triton` (Victoria Park, Elle Clinique, Aime-toi — **3**), `Alma Soprano` / `Soprano ICE Platinum` (Victoria Park, Illuminate — **2**) | `gentlemax pro vs soprano ice`, `inmode triton vs gentlemax pro montreal`, `best laser hair removal machine montreal` | **Ready Now** |
| **2** | `/montreal/devices/alexandrite-vs-diode-vs-nd-yag-laser/` | **3 laser wavelength classes** (+ BBL non-laser contrast): `755nm Alexandrite` (GentleMax Pro [3], Triton [3], Soprano [2], Elite iQ [1]), `810nm Diode` (LightSheer [3], Triton [3], Soprano [2], unnamed diode [Face MD, Dermapure]), `1064nm Nd:YAG` (GentleMax Pro [3], Triton [3], Soprano [2], Cutera Nd:YAG [ML Aesthetic], Elite iQ [Mediluxe]), vs `Sciton BBL™` broad-spectrum light (Station L) | `alexandrite vs diode vs nd yag laser`, `best laser wavelength for dark skin montreal`, `épilation laser peau foncée nd yag montréal` | **Ready Now** |
| **3** | `/montreal/devices/morpheus8-vs-sylfirm-x-vs-potenza/` | **5 RF microneedling platforms**: `InMode Morpheus8` (Face MD, Victoria Park, Dermapure, Elle, Cosmedica — **5**), `Sylfirm X™` (Victoria Park, Station L — **2**), `INTRAcel™` (PEAU — **1**), `Potenza™` (Victoria Park — **1**), `Infini™` 49 insulated needles (Victoria Park — **1**) | `morpheus8 vs sylfirm x`, `morpheus8 vs potenza vs infini`, `best rf microneedling for melasma montreal` | **Ready Now** |
| **4** | `/montreal/devices/botox-vs-dysport-vs-nuceiva-xeomin/` | **6 Health Canada neuromodulator brands**: `Botox®` (Station L, SKN MD, Cosmedica, Belle, Mediluxe, NovoMédic — **6**), `Dysport®` (Station L, SKN MD, Belle, Mediluxe, NovoMédic — **5**), `Xeomin®` (Station L, NovoMédic — **2**), `Nuceiva®` (SKN MD, NovoMédic — **2**), `Letybo` (Mediluxe — **1**), `BOEY` type E (Victoria Park — **1**) | `botox vs dysport vs nuceiva`, `dysport unit conversion price montreal`, `botox ou dysport montréal` | **Ready Now** |
| **5** | `/montreal/devices/sciton-bbl-hero-vs-lumecca-ipl-vs-m22/` | **4 photofacial platforms**: `Sciton BBL` / `BBL HERO` / `Forever Young` / `Forever Clear` (PEAU, Face MD, Victoria Park, Station L, Cosmedica — **5**), `InMode Lumecca IPL` (Elle, Aime-toi — **2**), `Lumenis M22™` (Elle — **1**), `Viora IPL` (Mediluxe — **1**) | `bbl hero vs lumecca ipl`, `bbl vs standard ipl montreal`, `bbl hero ou lumecca différence` | **Ready Now** |
| **6** | `/montreal/devices/fraxel-vs-halo-vs-coolpeel-co2/` | **6 resurfacing platforms in `clinics.json`**: `Fraxel` (`re:store™`/`re:pair`/`Fraxel®`: PEAU, Station L — **2**), `Clear + Brilliant®`/`Perméa` (Dermapure, Station L — **2**), `CoolPeel CO₂` (Face MD — **1**), `CO₂ laser` (Dermapure — **1**), `Sciton HALO™` (Station L — **1**), `Sciton ProFractional™` (Station L — **1**) | `fraxel vs halo vs co2 laser`, `coolpeel vs clear and brilliant montreal`, `laser fractionné vs co2 ablatif` | **Ready Now** *(stronger after backfilling Victoria Park Halo/Moxi, Cosmedica Fraxel, Mediluxe CO2)* |
| **7** | `/montreal/devices/sculptra-vs-radiesse-vs-harmonyca/` | **3 collagen biostimulator classes**: `Sculptra®`/PLLA (Station L, SKN MD, Cosmedica, NovoMédic, Victoria Park PLLA-SCA, Dermapure PLLA — **6**), `Radiesse®`/CaHA (SKN MD, Cosmedica, NovoMédic, Victoria Park CaHA — **4**), `HArmonyCa` (Victoria Park — **1**) | `sculptra vs radiesse montreal`, `harmonyca vs sculptra`, `sculptra ou radiesse différence` | **Ready Now** |
| **8** | `/montreal/devices/hydrafacial-vs-bela-md-vs-jetpeel/` | **4 medical facial platforms**: `HydraFacial` (Face MD, Victoria Park, Elle, Cosmedica, ML Aesthetic, Mediluxe — **6**), `Bela MD` (Victoria Park, Dermapure, Belle, Centre Esthétique — **4**), `JetPeel` (Victoria Park, Dermapure, Centre Esthétique — **3**), `Intraceuticals®` (Belle — **1**) | `hydrafacial vs bela md montreal`, `jetpeel vs hydrafacial price`, `hydrafacial ou bela md` | **Ready Now** |
| **9** | `/montreal/devices/ultherapy-vs-thermage-vs-xerf/` | **5 tightening platforms in `clinics.json`**: `Ultherapy®`, `Thermage®`, `TempSure®` (Belle Clinique — **1** each), `XERF RF` (SKN MD — **1**), `InMode Forma` (Elle Clinique — **1**) | `ultherapy vs thermage montreal`, `xerf rf vs thermage price`, `lifting ultrasons vs radiofréquence` | **Hold for `devices[]` Backfill** *(once Victoria Park Ultherapy PRIME/Sofwave, Cosmedica Ultherapy/Thermage, and Elle Thermage FLX are backfilled, moves to multi-clinic parity)* |

*(Optional #10: `/montreal/devices/juvederm-vs-restylane-vs-teosyal/` — passes ≥2 bar [`Juvéderm` 3, `Restylane` 3 volumetric + 1 skinbooster, `Teosyal` 1 + `Redensity` 2, `Amalian` 1], lower urgency than hardware comparisons because filler choice is injector-selected rather than machine-shopped.)*

### Explicitly Excluded Services (Fail `≥2` Named Platforms in `data/clinics.json`)
1. **`non-surgical-body-contouring` — EXCLUDED (0 named platforms in `data/clinics.json` `devices[]`):** Although 6 clinics are mapped in `services[]`, none of `CoolSculpting`, `Emsculpt NEO`, `truSculpt iD`, or `Belkyra` currently appear in `data/clinics.json` `devices[]`. **Do not publish** `/montreal/devices/coolsculpting-vs-emsculpt-neo-vs-trusculpt/` until those 6 records are backfilled from `research/new-service-clinic-mapping.md`.
2. **`medical-microneedling` — EXCLUDED (1 named pen in `data/clinics.json` `devices[]`):** Only `e-Derma Stamp / Twist` (Centre Esthétique Montréal) is named; SKN MD lists generic "Non-RF medical microneedling" and Face MD omits its pen from `devices[]`. **Do not publish** a standalone mechanical-pen comparison page; instead cover mechanical-vs-RF inside `/montreal/medical-microneedling/`.

---

## 4. Montreal Neighborhood Pages Evaluation (Strict `≥2` Clinics + Distinct Query Pattern Bar)

### Complete Enumeration of `data/clinics.json` Neighborhood Values (15 Organic Clinics)
Because multi-site clinics use slash-delimited `neighborhood` strings in `data/clinics.json`, we audited **both** exact field strings and canonical Montreal area mentions programmatically on `2026-12-31`:

| Canonical Montreal Area | Clinics Mentioning Area in `data/clinics.json` (Enumerated) | Count | Exact-String Count | Distinct Local Query Pattern? | Decision & Rationale |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Westmount** | 1. `station-l-medispa` (`Westmount`)<br>2. `belle-clinique-esthetique` (`Westmount`)<br>3. `dermapure-montreal-westmount` (`Golden Square Mile / Westmount`)<br>4. `victoria-park-medispa-montreal` (`Westmount / Downtown / Old Montreal`) | **4** | 2 | **YES** — Montreal's #1 affluent medical-aesthetics enclave (Greene Ave / Sherbrooke W); distinct high-intent queries (`medispa westmount`, `botox westmount`, `dermatologist westmount`, `clinique esthétique westmount`). | **PROPOSE** — `/montreal/westmount/` *(FR: `/fr/montreal/westmount/`)* |
| **Downtown / Golden Square Mile** | 1. `elle-clinique-esthetique` (`Downtown / Golden Square Mile`)<br>2. `dermapure-montreal-westmount` (`Golden Square Mile / Westmount`)<br>3. `victoria-park-medispa-montreal` (`Westmount / Downtown / Old Montreal`) | **3** | 1 | **YES** — Office-worker / commuter hub (Peel, McGill, Sherbrooke W); distinct lunch-hour/commuter queries (`botox downtown montreal`, `laser hair removal downtown montreal`, `clinique esthétique centre-ville montréal`). | **PROPOSE** — `/montreal/downtown-golden-square-mile/` *(FR: `/fr/montreal/centre-ville-montreal/`)* |
| **Old Montreal / Ville-Marie** | 1. `skn-md-montreal` (`Old Montreal / Ville-Marie`)<br>2. `centre-esthetique-montreal` (`Old Montreal / Ville-Marie (Village)`)<br>3. `victoria-park-medispa-montreal` (`Westmount / Downtown / Old Montreal`) | **3** | 1 + 1 | **YES** — Distinct historic/boutique residential & condo hub (`botox old montreal`, `lip fillers old montreal`, `clinique esthétique vieux-montréal`); strong price-transparent anchors (SKN MD, Centre Esthétique). | **PROPOSE** — `/montreal/old-montreal-ville-marie/` *(FR: `/fr/montreal/vieux-montreal/`)* |
| **Côte-des-Neiges (incl. Shaughnessy Village border)** | 1. `peau-esthetique-medicale` (`Shaughnessy Village / Côte-des-Neiges`)<br>2. `dr-arie-benchetrit-cosmedica` (`Côte-des-Neiges / Pointe-Claire`)<br>3. `ml-aesthetic-clinic` (`Côte-des-Neiges`) | **3** | 1 | **BORDERLINE / WEAK** — Hospital corridor (Jewish General / MUHC) rather than a consumer "medispa neighborhood" search modifier; 1 of 3 clinics (`peau`) is on the Shaughnessy Village/downtown side (`3550 Côte-des-Neiges`) and 1 (`ml-aesthetic`) offers only 2 services. | **HOLD (FAILS BAR TODAY)** — Re-evaluate only after verifying Ideal Body Clinic (NDG/Monkland) to form a true West-Central (`CDN / NDG`) hub. |
| **Saint-Henri** | 1. `clinique-face-md` (`Saint-Henri`)<br>2. `illuminate-laser-clinic` (`Saint-Henri`) | **2** | 2 | **FAILS DEPTH & QUERY BAR** — Even though 2 clinics share exact string `Saint-Henri`, `illuminate-laser-clinic` offers **1 service only** (`laser-hair-removal`). Every other service has only 1 clinic (`clinique-face-md`), producing a thin 1-clinic comparison page; searchers rarely filter medspas specifically by "Saint-Henri" vs "Southwest / Griffintown." | **FAIL — DO NOT BUILD** (until ≥3 multi-service clinics exist in Southwest / Griffintown / Saint-Henri, e.g., combining Mediluxe Notre-Dame + Face MD + a 3rd Southwest clinic). |
| **Plateau-Mont-Royal / Centre-Sud** | 1. `aime-toi-m-toi` (`Centre-Sud / Plateau-Mont-Royal`) | **1** | 1 | Strong neighborhood demand (`épilation laser plateau mont-royal`), **but fails `≥2` clinic floor (1 clinic only)**. | **FAIL — DO NOT BUILD** (verify 2+ Plateau clinics first, e.g., Épiderma Rosemont/Maisonneuve or IPL Lab once accessible). |
| **Little Burgundy / Griffintown** | 1. `mediluxe-montreal` (`Little Burgundy / Griffintown & Côte-Saint-Luc`) | **1** | 1 | Growing condo market, **fails `≥2` clinic floor (1 clinic)**. | **FAIL — DO NOT BUILD** |
| **Côte-Saint-Luc** | 1. `mediluxe-montreal` (Décarie branch, Mon–Tue only) | **1** | 0 | **Fails `≥2` clinic floor (1 clinic)** and weak standalone query pattern. | **FAIL — DO NOT BUILD** |
| **Pointe-Claire / West Island** | 1. `dr-arie-benchetrit-cosmedica` (`Côte-des-Neiges / Pointe-Claire`) | **1** | 0 | Distinct suburban query pattern (`medispa west island`), **but fails `≥2` clinic floor in `clinics.json`** *(Note: Victoria Park, Dermapure, and PEAU have West Island presence noted in `research/` — once broken out as branch records, West Island will easily qualify with ≥3 clinics)*. | **FAIL — DO NOT BUILD TODAY** (unlocks after branch-level records in `clinics.json`). |
| **Saint-Laurent** | 1. `clinique-novomedic` (`Saint-Laurent`) | **1** | 1 | **Fails `≥2` clinic floor (1 clinic)**. | **FAIL — DO NOT BUILD** (add Medicart Ville Saint-Laurent in Wave 2 to hit ≥2). |
| **Outremont** | *(None — 0 clinics in `data/clinics.json`, despite being listed in `data/cities.json`)* | **0** | 0 | Strong affluent query pattern (`clinique esthétique outremont`), **fails `≥2` clinic floor (0 clinics)** — Le Clayemont was bot-blocked and Dermapure Outremont is not yet split out. | **FAIL — DO NOT BUILD** |

**Summary:** Exactly **3** Montreal neighborhood hubs qualify today (**Westmount [4]**, **Downtown / Golden Square Mile [3]**, **Old Montreal / Ville-Marie [3]**), and **8** areas explicitly fail the bar (no thin pages!).

---

## 5. City Expansion Order Rationale & Per-City Launch Page Set

### Verified Population & Demographic Anchors (`VERIFIED`)
- **Canada CMAs (July 1, 2025 population estimates — Source: Statistics Canada Annual Demographic Estimates, accessed `2026-12-31`):**
  - **Toronto CMA:** **7,105,387** (`57.0%` visible minority, StatCan 2021 Census)
  - **Montreal CMA (Active):** **4,597,837** (`71%–72%` French FOLS, StatCan 2021 Census)
  - **Vancouver CMA:** **3,088,036** (`54.5%` visible minority, StatCan 2021 Census)
  - **Calgary CMA:** **1,836,012** (`38.8%` visible minority, StatCan 2021 Census; fastest-growing of the 5 CMAs YoY: +52,351 from 2024 to 2025)
  - **Ottawa–Gatineau CMA:** **1,700,014** (`43.1%` English–French bilingual CMA / ~36.5% Ottawa proper, StatCan 2021 Census)
- **US MSAs (2025 population estimates — Source: U.S. Census Bureau Population Estimates Program, accessed `2026-12-31`):**
  - **New York–Newark–Jersey City:** **20,112,448** (ASPS Region 1; strict NY CPOM enforcement, AmSpa)
  - **Los Angeles–Long Beach–Anaheim:** **12,844,441** (ASPS Region 5 — highest-volume US sunbelt/west tier alongside Region 3; strict CA CPOM & Good Faith Exam rules, AmSpa)
  - **Chicago–Naperville–Elgin:** **9,434,123** (ASPS Region 2; strict IL Medical Practice Act delegation rules, AmSpa)
  - **Dallas–Fort Worth–Arlington:** **8,477,157** (High-growth TX market; CPOM enforced with active NP/PA supervision scrutiny, AmSpa)
  - **Miami–Fort Lauderdale–West Palm Beach:** **6,391,072** (ASPS Region 3 — South Atlantic leads US aesthetic procedure density alongside Region 5; **no traditional FL CPOM doctrine**, making Clarté's physician-oversight transparency uniquely valuable, AmSpa)

### Recommended Expansion Order (Reordering `data/cities.json` for Maximum Traffic)
*Note:* [`data/cities.json`](../data/cities.json) currently schedules `ottawa` (2027 Q1) → `toronto` (2027 Q2) → `vancouver` (2027 Q3) and omits `calgary` and the US five. Because the owner's explicit goal is **maximum search traffic**, we recommend launching **Toronto first**, ahead of Ottawa:

#### Phase A — Canada (4 Cities)
1. **Toronto, ON (Launch #1 — Traffic Giant):** **4.2×** Ottawa's population (7.11M vs 1.70M `VERIFIED`), highest concentration of medspas in Canada, and **57.0% visible minority share** (`VERIFIED` StatCan 2021) making Clarté's **Fitzpatrick IV–VI safety rubric** a massive organic differentiator. Same Ontario regulators (CPSO/CNO) that also unlock Ottawa.
2. **Vancouver, BC (Launch #2 — High-Ticket Asian/Fitzpatrick III–V & Laser Market):** **3.09M** CMA (`VERIFIED`), **54.5% visible minority share** (`VERIFIED` StatCan 2021) — disproportionately high demand (`INFERRED`) for non-ablative pigment/melasma-safe modalities (Sylfirm X, PicoWay/PicoSure, Moxi, gentle chemical peels, Ultherapy/Sofwave) and strict CPSBC/BCCNM credential lookup.
3. **Ottawa, ON (Launch #3 — Fast Bilingual Leverage):** **1.70M** CMA (`VERIFIED`), **43.1% EN/FR bilingual** (`VERIFIED` StatCan 2021). Lower total traffic ceiling than Toronto/Vancouver, but **lowest marginal launch cost**: reuses Toronto's CPSO/CNO Ontario regulatory boilerplate AND Montreal's `/fr/` bilingual templates + overlapping chains (SKN MD, Medicart, Victoria Park, Dermapure already operate in Ottawa!).
4. **Calgary, AB (Launch #4 — Fastest-Growing Western Market):** **1.84M** CMA (`VERIFIED` — now larger and faster-growing than Ottawa–Gatineau!), strong disposable income, high UV/dry-climate skin-rejuvenation demand (`INFERRED`), governed by CPSA/CRNA (Alberta). Add `calgary` to `data/cities.json`.

#### Phase B — United States Five (After Canadian Playbook & USD/US-Registry Pipeline Are Proven)
5. **New York, NY (#1 US):** **20.11M** MSA (`VERIFIED`), highest search volume and high-end injectable/laser density in North America; strict NY CPOM enforcement makes physician-ownership verification high-value.
6. **Los Angeles, CA (#2 US):** **12.84M** MSA (`VERIFIED`), ASPS Region 5 leader (`VERIFIED`), global trendsetter for biostimulators, resurfacing, and device comparisons (`INFERRED`); strict CA CPOM / Good Faith Exam rules.
7. **Miami, FL (#3 US — Outranks Dallas/Chicago on Aesthetic Intensity):** **6.39M** MSA (`VERIFIED`), sits in ASPS Region 3 (South Atlantic, co-leader in US aesthetic volume `VERIFIED`). Crucially, **Florida lacks a traditional CPOM doctrine** (`VERIFIED` AmSpa), creating extreme clinic-quality variance where Clarté's credential + device transparency moat is strongest — plus strong **ES/EN bilingual** potential (Spanish expansion unlock).
8. **Dallas–Fort Worth, TX (#4 US):** **8.48M** MSA (`VERIFIED`), fastest-expanding major US metro in the set (+133K YoY 2024–2025 `VERIFIED`), booming medspa count (`VERIFIED` AmSpa).
9. **Chicago, IL (#5 US):** **9.43M** MSA (`VERIFIED`), high repeat spend and steady Midwest demand (`VERIFIED` AmSpa), strong seasonal fall/winter laser/BBL/resurfacing cycle (`INFERRED`) mirroring Montreal and Toronto.

### Per-City Launch Page Set (Standardized Architecture + City Adjustments)
Every new city launches with **26–30 core pages** on Day 1 (minimum **10–15 verified clinics** per city to avoid thin tables):
- **11 Service Benchmark Pages** (`/<city>/<service-slug>/`, mirroring all 11 Montreal services)
- **5 Tier-1 Deep Clinic Comparison Pages** (`/<city>/<service-slug>/compare/` for #1 Neuromodulators, #2 Dermal Fillers, #3 Laser Hair Removal, #4 Skin Tightening, #10a RF Microneedling)
- **10–15 Clinic Profile Pages** (`/clinics/<clinic-slug>/`)
- **2–3 Qualified Neighborhood Hubs** (only where ≥3 verified clinics exist — e.g., Toronto: Yorkville, King West, Midtown; Vancouver: Yaletown, Kitsilano, West Vancouver; NYC: Upper East Side, SoHo, Midtown; LA: Beverly Hills, Santa Monica, West Hollywood)
- **City-Specific Service / Editorial Adjustments:**
  - **Toronto & Vancouver (`57.0%` & `54.5%` visible minority `VERIFIED`):** Promote **Fitzpatrick IV–VI & Melasma safety tables** (1064nm Nd:YAG, Sylfirm X, Mandelic peels, pigment-safe resurfacing) to top-of-page modules; evaluate adding a 12th service page (`picosecond-pigment-lasers` — PicoWay/PicoSure) once clinic supply confirms ≥6 clinics.
  - **Ottawa (`43.1%` bilingual `VERIFIED`):** Launch `/fr/ottawa/...` simultaneously with English using Montreal's FR generator.
  - **Miami & Los Angeles (`VERIFIED` ASPS Regions 3 & 5 sunbelt leaders):** Prioritize **Non-Surgical Body Contouring (#7)** and **Collagen Biostimulators (#8)** comparison tables in Wave 1 (higher year-round body/sun-exposure demand `INFERRED`, plus strict UV-season warnings on BBL/CO2 pages). Flag Miami for future `/es/miami/...` Spanish layer.
  - **US Five Regulatory Adaptation:** Replace CMQ/OIIQ with state medical/nursing boards + add a **CPOM / Medical Director Supervision & Good Faith Exam** row in the credential column (highlighting FL's non-CPOM environment vs NY/CA/TX/IL CPOM rules).

---

## 6. AI Citation Checklist & Verified Gaps in Current Build

### What Makes Each Page Type the Canonical Source Answer Engines Cite (ChatGPT Search, Perplexity, Claude, Google AI Overviews)
1. **Top-of-Page Factual Answer Capsule (40–75 words + `<dl>` spec block):** State exact treatment name (EN/FR), verified clinic count, published price range (with currency + pre-tax note), typical repeat interval, and `Last reviewed: YYYY-MM-DD` in plain HTML above the fold.
2. **Server-Rendered HTML `<table>` Comparisons (Not Collapsed `<details>`):** LLMs extract structured clinic-vs-clinic and device-vs-device claims far more reliably from semantic `<table><thead><tbody>` rows than from nested card divs or collapsed `<details>` accordions.
3. **Explicit Negative Findings & Safety Exclusions:** Answer engines preferentially cite sources that state *what a clinic does NOT publish* or *which skin tones a device excludes* (e.g., `"BBL HERO is contraindicated for active melasma; 5 of 8 Montreal BBL/IPL clinics explicitly disclose this"`).
4. **Machine-Readable Provenance & Dates:** Every page should include `datePublished` + `dateModified` in JSON-LD (`WebPage` / `CollectionPage` / `MedicalBusiness`), matching the visible `Last reviewed` date, plus verified outbound citations to clinic price/device pages.
5. **Clean AI Discovery Surface:** Keep `robots.txt` open to `OAI-SearchBot`, `GPTBot`, `ClaudeBot`, `PerplexityBot` (already done ✅) and keep `/llms.txt` synced with comparison pages, device guides, and published price ranges.

### 8 Concrete Gaps Found in the Current `build.py` / `dist/` Build (`VERIFIED` via Programmatic Audit `2026-12-31`)

| # | Severity | Verified Build Gap (`build.py` / `data/` / `dist/`) | Impact on SEO & AI Citations | Exact Fix |
| :---: | :---: | :--- | :--- | :--- |
| **1** | **Critical** | **Broken `hreflang="fr-CA"` links on all 29 live pages:** `render_layout()` outputs `<link rel="alternate" hreflang="fr-CA" href="https://clarteindex.ca/fr/...">` on every page, yet `dist/fr/` does not exist (0 French files). | Google ignores broken non-reciprocal `hreflang` directives and logs 404 crawl errors; Clarté misses ~71%–72% French FOLS Montrealers (`VERIFIED` StatCan). | Either suppress `hreflang="fr-CA"` until `/fr/` builds, or prioritize P1 (`/fr/montreal/...` generation) immediately. |
| **2** | **Critical** | **All 15/15 clinics have `provider_credentials: null`, causing 15/15 weighted scores to render `"Pending Verification"`:** `compute_weighted_score()` returns `None` if ANY dimension is `null`. | Makes the "Sort by Weighted Rubric Score" dropdown useless (all 15 tie at `-1`) and deprives AI engines of quotable scores despite 5/6 dimensions being scored on 10–11 clinics. | Complete human CMQ/OIIQ registry verification pass (blocked only by CAPTCHA), OR display a clearly labeled `"Provisional 5-Dimension Subscore (Credentials Pending)"` alongside `"Full Rubric Score: Pending"`. |
| **3** | **High** | **Zero `<table>` elements on any of the 11 service pages (`<table` count = 0 in `dist/montreal/laser-hair-removal/index.html`):** All pricing, devices, and safety notes are tucked inside collapsed `<details>` expanders inside vertical clinic cards. | Hurts both human scannability ("deep, easily digestible comparisons") and LLM table extraction / Google Featured Snippet tables. | Add a concise top-of-page HTML `<table>` summary on every service page AND build dedicated `/compare/` deep-comparison tables. |
| **4** | **High** | **4 of 11 service pages lack `"Published Montreal price range"` in their Answer Capsule:** `laser-hair-removal`, `rf-microneedling`, `bbl-ipl-photofacial`, and `medical-facials-peels` return `None` from `extract_published_price_range()` because only the 7 newer/updated summaries contain the regex pattern `(published Montreal ...)`. | The 4 original high-traffic services are missing the #1 fact answer engines quote (`price range`) in their Answer Capsule! | Add an explicit `published_price_range` field to all 11 entries in `data/services.json` (build.py already supports `svc.get("published_price_range")`!). |
| **5** | **High** | **Stale Homepage & Footer hardcoding "5 services":** `dist/index.html` still reads `"Five launch categories"` in the Montreal Benchmarks section, and the global footer on every page links only **5** of the **11** Montreal service pages. | Leaves 6 newer high-demand service pages (`dermal-fillers`, `non-surgical-skin-tightening`, `laser-skin-resurfacing`, `non-surgical-body-contouring`, `collagen-biostimulators`, `medical-microneedling`) with weaker internal PageRank and contradictory sitewide copy. | Dynamically render all active `services` in the footer and update the homepage copy to read `{len(services)}`. |
| **6** | **Medium** | **Missing `dateModified` in JSON-LD on all 11 service pages & 15 clinic profiles:** Only `/methodology/` emits `dateModified` in JSON-LD. | Weakens freshness signals for Google and Perplexity/ChatGPT citation ranking. | Add `WebPage` / `CollectionPage` JSON-LD with `"dateModified": latest_reviewed_date(...)` to service pages and `"dateModified": clinic["last_reviewed"]` to clinic profiles. |
| **7** | **Medium** | **Placeholder sponsored slot indexed in `dist/sitemap.xml`:** `https://clarteindex.ca/clinics/sample-sponsored-spotlight/` is listed in `sitemap.xml` (1 of 29 URLs) with no `noindex` meta tag. | Wastes crawl budget on a non-real placeholder page and risks embarrassing SERP appearance. | Exclude `is_sample: true` entries from `sitemap.xml` and add `<meta name="robots" content="noindex,follow">` on placeholder slots. |
| **8** | **Medium** | **Device backfill lag in `data/clinics.json` for 3 of the 6 newly mapped services:** `non-surgical-body-contouring` has **0** body devices in `devices[]`, and `non-surgical-skin-tightening` / `laser-skin-resurfacing` are missing already-researched platforms for Victoria Park, Cosmedica, Elle, and Mediluxe. | Causes clinic cards on those new service pages to display LHR/BBL/peel devices instead of the service's actual hardware. | Backfill `devices[]` and service-scoped `pricing_notes` from `research/new-service-clinic-mapping.md` & `research/market-top10-treatments-women.md` (or add a structured `service_devices` map per clinic). |

---

## 7. One-Page Executive Summary: Top 10 Pages to Build Next (In Exact Order)

*Prerequisite Sprint (Day 1, before launching new URLs):* Fix Build Gaps #4, #5, #6, #7 in `build.py` / `data/services.json` (add `published_price_range` to all 11 capsules, link all 11 services in footer, add `dateModified` JSON-LD, remove `sample-sponsored-spotlight` from `sitemap.xml`) and complete the human CMQ/OIIQ pass to unlock `provider_credentials` scores.

| Order | Proposed URL Slug | Page Type | Primary Target Query (EN / FR) & Demand Label | Qualifying Data & Why It Wins First |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `/fr/montreal/epilation-laser/` | French Core Service Page | `épilation au laser montréal`, `prix épilation laser montréal` (`INFERRED`; **#3 global** `VERIFIED` ISAPS, **71–72% FR CMA** `VERIFIED` StatCan, Québec Épiderma anchor) | **14** Montreal clinics ready today (`clinics.json`); fixes broken `hreflang="fr-CA"` on Clarté's richest service and unlocks Montreal's largest Francophone aesthetic category. |
| **2** | `/fr/montreal/injectables-neuromodulateurs/` | French Core Service Page | `botox montréal`, `prix botox unité montréal`, `meilleure clinique botox montréal` (`INFERRED`; **#1 global & Montreal** `VERIFIED` ISAPS/ASPS, **71–72% FR CMA** `VERIFIED`) | **12** Montreal clinics ready today with $10–$15/unit transparent pricing and Québec CMQ/OIIQ regulatory authority no clinic blog matches. |
| **3** | `/montreal/injectables-neuromodulators/compare/` | Deep Clinic-vs-Clinic Comparison | `botox price per unit montreal`, `best botox doctor vs nurse montreal` (`INFERRED`; **#1 category** `VERIFIED`) | **12** clinics (9 Tier A ≥4/6 scores); exposes exact per-unit CAD spread ($10–$15/u), MD vs nurse tiers, and 2-week follow-up terms in one citable HTML `<table>`. |
| **4** | `/montreal/dermal-fillers/compare/` | Deep Clinic-vs-Clinic Comparison | `lip filler cost montreal`, `dermal filler price per syringe montreal`, `ultrasound guided filler montreal` (`INFERRED`; **#2 category** `VERIFIED` ISAPS/ASPS) | **11** clinics (9 Tier A); unique safety moat showing half-syringe ($395–$500) & full-syringe ($550–$850) prices plus which 2/11 clinics publish hyaluronidase + facial ultrasound. |
| **5** | `/montreal/laser-hair-removal/compare/` | Deep Clinic-vs-Clinic Comparison | `laser hair removal prices montreal`, `full body laser hair removal cost montreal` (`INFERRED`; **#3 category** `VERIFIED`) | **14** clinics (11 Tier A); cleanest full-body ($400–$550) & per-zone CAD comparison paired with exact 755/810/1064nm wavelength verification and Station L BBL non-laser warning. |
| **6** | `/fr/montreal/agents-de-comblement/` | French Core Service Page | `injection lèvres montréal`, `agents de comblement montréal prix` (`INFERRED`; **#2 global & Montreal** `VERIFIED`, **71–72% FR CMA** `VERIFIED`) | **11** clinics ready today; captures high-converting native Québec "injection lèvres" & "demi-seringue" search intent with hyaluronidase safety guidance. |
| **7** | `/montreal/rf-microneedling/compare/` | Deep Clinic-vs-Clinic Comparison | `morpheus8 cost montreal`, `best morpheus8 clinic montreal`, `sylfirm x price montreal` (`INFERRED`; **5/5 Top-5 Montreal clinics** `VERIFIED`, $675–$1,200 ticket) | **8** clinics (6 Tier A); directly compares 5 named RF platforms (`Morpheus8`, `Sylfirm X`, `INTRAcel`, `Potenza`, `Infini`), published CAD prices, and melasma/PIH protocols. |
| **8** | `/montreal/devices/gentlemax-pro-vs-triton-vs-soprano-ice/` | Device / Platform Comparison | `gentlemax pro vs soprano ice vs triton`, `best laser hair removal machine dark skin montreal` (`INFERRED`; all **3** multi-clinic systems `VERIFIED` in `clinics.json`) | Bridges national hardware research directly to **6** unique verified Montreal clinics (8 clinic-platform listings: Victoria Park, Belle Clinique, Centre Esthétique, Elle Clinique, Aime-toi, Illuminate) operating those exact 3 systems — a local-technical hybrid neither blogs nor single-device clinics can copy. |
| **9** | `/montreal/devices/morpheus8-vs-sylfirm-x-vs-potenza/` | Device / Platform Comparison | `morpheus8 vs sylfirm x`, `best rf microneedling for melasma montreal` (`INFERRED`; all **5** RF platforms `VERIFIED` in `clinics.json`) | High-ticket, high-objection query (fat loss, melasma, insulated vs non-insulated needles) mapped directly to verified Montreal clinics and published CAD session rates. |
| **10** | `/montreal/westmount/` | Qualified Neighborhood Hub | `medispa westmount`, `botox westmount`, `best medical aesthetics clinic westmount` (`INFERRED`; **4** Westmount clinics `VERIFIED` in `clinics.json`) | Montreal's #1 affluent aesthetics enclave with **4** verified clinics (Victoria Park, Dermapure Westmount, Station L, Belle Clinique) spanning all major modalities; launches the neighborhood template cleanly with zero thin-page risk. |

*(Next immediately after Top 10: launch remaining 8 `/fr/montreal/` service mirrors + `/montreal/devices/alexandrite-vs-diode-vs-nd-yag-laser/` + `/montreal/devices/botox-vs-dysport-vs-nuceiva-xeomin/`, backfill `devices[]` for Skin Tightening / Laser Resurfacing / Body Contouring to unlock their `/compare/` pages, then begin **Toronto** clinic verification.)*
