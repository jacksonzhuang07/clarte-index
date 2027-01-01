# Clarté Index — Montreal Bilingual Keyword Map (EN / FR)

**Prepared:** 2026-12-31  
**Scope:** All **11** live Montreal service pages in [`data/services.json`](../data/services.json), grounded strictly in the **15** organic Montreal clinics in [`data/clinics.json`](../data/clinics.json) (excluding `sample-sponsored-spotlight`, which is flagged `is_sponsored: true, is_sample: true`) and existing `research/` files.  
**Data & Demand Integrity Standard:**
- **No fabricated search volumes.** No monthly keyword-volume numbers are invented.
- Every demand claim is labeled either **`VERIFIED`** (citing an exact named source and reporting/access date) or **`INFERRED`** (synthesized from verified treatment-popularity benchmarks in `research/market-top10-treatments-women.md`, Montreal clinic menu prevalence, and Québec linguistic demographics).
- Every device/platform query in cluster `(b)` includes **only devices actually present in `data/clinics.json` (`devices[]`) for clinics mapped to that service**. Where a clinic is mapped to a new service in `data/clinics.json` (`services[]`) but the corresponding device is not yet backfilled into `data/clinics.json` (`devices[]`), that gap is flagged explicitly rather than silently assumed.
- Every count below is derived programmatically from `data/services.json`, `data/clinics.json`, and `dist/` on `2026-12-31` and enumerated before counting.

---

## 1. Demand & Bilingual Context (Montreal, QC)

### Verified Demographic & Market Signals (`VERIFIED`)
1. **Montreal CMA Population:** **4,597,837** as of July 1, 2025 (up from 4,572,813 on July 1, 2024) — **Source:** Statistics Canada, Annual Demographic Estimates for Subprovincial Areas (2021 Census boundaries), accessed `2026-12-31`.
2. **Montreal Linguistic Split (Why Québec French Is Non-Negotiable):** In the Montréal CMA, **~71%–72%** of residents report **French** as their First Official Language Spoken (FOLS), **~22%** report **English** FOLS (~80% of all English FOLS speakers in Québec live in Greater Montréal), **~3%–4%** report both, and **~1.5%–2%** report neither — **Source:** Statistics Canada, 2021 Census of Population (FOLS), accessed `2026-12-31`.
3. **Female Share of Non-Surgical Aesthetics:** Women represent **~85%–86%** of non-surgical aesthetic procedures globally (ISAPS Global Survey 2024, published June 2025) and minimally invasive procedures represent **>90%** (~28.5M) of US aesthetic volume (ASPS 2024 Plastic Surgery Statistics Report, published 2025) — **Source:** `research/market-top10-treatments-women.md` (verified `2026-12-31`).
4. **Current Bilingual Build Gap (`VERIFIED` via repo audit `2026-12-31`):** All **29** URLs generated in `dist/` emit `<link rel="alternate" hreflang="fr-CA" href="https://clarteindex.ca/fr/...">`, yet `dist/fr/` does not exist (0 live French pages). As a result, Clarté Index currently captures **0%** of Montreal's ~71%–72% Francophone search market and serves broken `hreflang="fr-CA"` targets.

### Service Inventory & Repo-Derived Counts (Enumerated Before Counting)

Enumerated from `data/services.json` (**11 services**) and `data/clinics.json` (**15 organic clinics**, excluding 1 sponsored placeholder):

| # | Service Slug (`data/services.json`) | Part B Top-10 Rank | Organic Clinics Mapped in `clinics.json` | Fitzpatrick IV–VI Flagged Clinics | Named Service-Specific Platforms in `clinics.json` `devices[]` | Live Page Status |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| 1 | `injectables-neuromodulators` | #1 | **12** | 10 | **6** brands (`Botox®`, `Dysport®`, `Xeomin®`, `Nuceiva®`, `Letybo`, `BOEY`) | `/montreal/injectables-neuromodulators/` |
| 2 | `dermal-fillers` | #2 | **11** | 9 | **4** HA lines (`Juvéderm®`, `Restylane®`, `Teosyal®`/`Redensity`, `Amalian®`) + `Hyaluronidase` & `Facial Ultrasound` | `/montreal/dermal-fillers/` |
| 3 | `laser-hair-removal` | #3 | **14** | 12 | **10** named systems (`Candela GentleMax Pro`, `Candela ELOS`, `Alma Soprano` / `Soprano ICE Platinum`, `InMode Triton`, `Lumenis LightSheer` / `LightSheer DUET`, `Cynosure Elite iQ` / `Elite/Icon/Vectus/Apogee`, `Sciton Bare HR`, `Cutera Nd:YAG 1064 nm`, plus `Sciton BBL™` flagged as non-laser light) | `/montreal/laser-hair-removal/` |
| 4 | `non-surgical-skin-tightening` | #4 | **5** | 5 | **5** named platforms in `devices[]` (`Ultherapy®`, `Thermage®`, `TempSure®`, `XERF RF`, `InMode Forma`) *(backfill needed for Victoria Park's Ultherapy PRIME/Sofwave, Cosmedica's Ultherapy/Thermage, Elle's Thermage FLX)* | `/montreal/non-surgical-skin-tightening/` |
| 5 | `medical-facials-peels` | #5 | **13** | 11 | **4** facial devices (`HydraFacial`, `Bela MD`, `JetPeel`, `Intraceuticals®`) + **7** peel lines/acids (`SkinCeuticals`, `AlumierMD`, `Vivier`, `ME LINE`, `Functionalab`, `ZO®`, `MD Formula`; glycolic/salicylic/lactic/mandelic/Jessner/TCA) | `/montreal/medical-facials-peels/` |
| 6 | `laser-skin-resurfacing` | #6 | **7** | 6 | **6** named platforms in `devices[]` (`Fraxel re:store™`/`re:pair`/`Fraxel®`, `Clear + Brilliant®`/`Perméa`, `CoolPeel CO₂`, `CO₂ laser`, `Sciton HALO™`, `Sciton ProFractional™`) *(backfill needed for Victoria Park's Halo/Moxi, Cosmedica's Fraxel, Mediluxe's CO₂)* | `/montreal/laser-skin-resurfacing/` |
| 7 | `non-surgical-body-contouring` | #7 | **6** | 5 | **0** named platforms currently in `clinics.json` `devices[]` *(all 6 clinics were mapped from `research/new-service-clinic-mapping.md`, which documents CoolSculpting, Emsculpt NEO, truSculpt iD, Belkyra — backfill required before device pages)* | `/montreal/non-surgical-body-contouring/` |
| 8 | `collagen-biostimulators` | #8 | **10** | 9 | **3** named formulations (`Sculptra®`/PLLA, `Radiesse®`/CaHA, `HArmonyCa`) | `/montreal/collagen-biostimulators/` |
| 9 | `bbl-ipl-photofacial` | #9 | **8** | 7 | **4** named platforms (`Sciton BBL` / `BBL HERO™` / `Forever Young` / `Forever Clear`, `InMode Lumecca IPL`, `Lumenis M22™`, `Viora IPL`) | `/montreal/bbl-ipl-photofacial/` |
| 10 | `rf-microneedling` | #10 (RF) | **8** | 7 | **5** named platforms (`InMode Morpheus8`, `Sylfirm X™`, `INTRAcel™`, `Potenza™`, `Infini™`) | `/montreal/rf-microneedling/` |
| 11 | `medical-microneedling` | #10 (Std) | **3** | 3 | **1** named pen (`e-Derma Stamp / Twist`) + generic `Non-RF medical microneedling` *(backfill needed for Face MD's pen model)* | `/montreal/medical-microneedling/` |

### Disposition Legend Used Across All 11 Services
- **`EXISTING_SERVICE_PAGE`**: Served directly by the current `/montreal/<service-slug>/` page (with title/H2/copy alignment).
- **`DEDICATED_PAGE`** *(proposed slug)*: Warrants a standalone URL (clinic comparison table, device-vs-device comparison, native French `/fr/montreal/...` service page, or safety/cost deep-dive) because intent differs sharply from a directory listing.
- **`SECTION_OR_FAQ`** *(target page)*: Best served by adding a structured section, comparison callout, or FAQ entry inside an existing page to avoid keyword cannibalization and thin pages.

---

## 2. Service-by-Service Bilingual Keyword Map (All 11 Services, Ordered by Top-10 Demand)

---

### Service 1: Injectables & Neuromodulators (`injectables-neuromodulators`)
- **FR Name:** Injections de neuromodulateurs / Botox Montréal
- **Clinics in `data/clinics.json` (12):** `peau-esthetique-medicale`, `clinique-face-md`, `victoria-park-medispa-montreal`, `dermapure-montreal-westmount`, `station-l-medispa`, `skn-md-montreal`, `elle-clinique-esthetique`, `dr-arie-benchetrit-cosmedica`, `belle-clinique-esthetique`, `centre-esthetique-montreal`, `mediluxe-montreal`, `clinique-novomedic`.
- **Devices/Products Verified in `data/clinics.json`:** `Botox®` (Station L, SKN MD, Cosmedica, Belle Clinique, Mediluxe, NovoMédic; Dermapure mentions botulinum toxin without naming brand), `Dysport®` (Station L, SKN MD, Belle Clinique, Mediluxe, NovoMédic), `Xeomin®` (Station L, NovoMédic), `Nuceiva®` (SKN MD, NovoMédic), `Letybo` (Mediluxe), `BOEY` botulinum toxin type E (Victoria Park).
- **Demand Evidence:** **`VERIFIED` category #1** — ISAPS 2024 #1 globally (7,887,955 total; 6,205,393 women), ASPS 2024 #1 US (9,883,711), 12/12 Montreal Part A menus (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 1 — Highest Demand)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `botox montreal` / `best botox clinic montreal` | EN | `INFERRED` (Tier 1; #1 global & Montreal modality `VERIFIED`) | `EXISTING_SERVICE_PAGE` (`/montreal/injectables-neuromodulators/`) |
| **Head (FR)** | `botox montréal` / `injection neuromodulateur montréal` | FR | `INFERRED` (Tier 1; 71–72% FR CMA `VERIFIED` StatCan 2021) | `DEDICATED_PAGE` (`/fr/montreal/injectables-neuromodulateurs/`) |
| **(a) Price/Cost** | `botox price per unit montreal` | EN | `INFERRED` (High commercial intent; published $10–$15/unit `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/injectables-neuromodulators/compare/` — price-per-unit clinic comparison table) |
| **(a) Price/Cost** | `how much is botox in montreal forehead` | EN | `INFERRED` (High; SKN MD $10/u, Face MD $12.50–$15/u, NovoMédic $12/u `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/injectables-neuromodulators/` — add per-zone unit/cost table) |
| **(a) Price/Cost** | `masseter botox cost montreal` | EN | `INFERRED` (Centre Esthétique publishes masseter $13/unit `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/injectables-neuromodulators/` — zone pricing & consultation FAQ) |
| **(b) Device/Brand** | `dysport montreal clinic` / `dysport price per unit montreal` | EN | `INFERRED` (5 clinics in `clinics.json`; NovoMédic $4/u Dysport `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/devices/botox-vs-dysport-vs-nuceiva-xeomin/`) |
| **(b) Device/Brand** | `nuceiva montreal` / `xeomin montreal` | EN | `INFERRED` (2 clinics each in `clinics.json`: SKN MD, NovoMédic, Station L) | `DEDICATED_PAGE` (`/montreal/devices/botox-vs-dysport-vs-nuceiva-xeomin/`) |
| **(b) Device/Brand** | `letybo montreal` / `boey neurotoxin montreal` | EN | `INFERRED` (Mediluxe lists Letybo; Victoria Park lists BOEY $9/unit `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/devices/botox-vs-dysport-vs-nuceiva-xeomin/` — newer Health Canada options section) |
| **(c) Comparison** | `botox vs dysport montreal` | EN | `INFERRED` (High comparison intent; unit-ratio confusion) | `DEDICATED_PAGE` (`/montreal/devices/botox-vs-dysport-vs-nuceiva-xeomin/`) |
| **(c) Comparison** | `best botox doctor vs nurse injector montreal` | EN | `INFERRED` (Face MD $12.50 nurse vs $15 MD; Centre Esthétique MD-only `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/injectables-neuromodulators/compare/`) |
| **(c) Comparison** | `clinique face md vs skn md vs victoria park botox` | EN | `INFERRED` (High-intent branded comparison of top transparent clinics) | `DEDICATED_PAGE` (`/montreal/injectables-neuromodulators/compare/`) |
| **(c) Comparison** | `botox clinic near me westmount` / `botox downtown montreal` | EN | `INFERRED` (4 Westmount / 3 Downtown clinics in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/westmount/` & `/montreal/downtown-golden-square-mile/`) |
| **(d) Safety/Reg** | `who can legally inject botox in quebec cmq oiiq` | EN | `INFERRED` (High YMYL trust query; Québec CMQ/OIIQ rules) | `SECTION_OR_FAQ` (`/montreal/injectables-neuromodulators/` — expand existing FAQ with CMQ/OIIQ registry lookup steps) |
| **(d) Safety/Reg** | `botox consultation fee and 2 week follow up montreal` | EN | `INFERRED` (SKN MD free 10–14d follow-up; NovoMédic 2–4w; Face MD 2w `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/injectables-neuromodulators/compare/` — Consultation & Follow-Up column) |
| **(d) Safety/Reg** | `botox dark skin hyperpigmentation safety` | EN | `INFERRED` (Low-risk vs lasers; anatomical assessment across diverse faces) | `SECTION_OR_FAQ` (`/montreal/injectables-neuromodulators/` — skin-tone & bruising safety FAQ) |
| **(e) Québec French** | `prix botox unité montréal` / `combien coûte le botox à montréal` | FR | `INFERRED` (Tier 1 FR commercial query) | `DEDICATED_PAGE` (`/fr/montreal/injectables-neuromodulateurs/comparatif/`) |
| **(e) Québec French** | `meilleure clinique botox montréal` / `médecin injecteur botox montréal` | FR | `INFERRED` (Tier 1 FR head/comparison query) | `DEDICATED_PAGE` (`/fr/montreal/injectables-neuromodulateurs/`) |
| **(e) Québec French** | `botox ou dysport différence montréal` | FR | `INFERRED` (Native Québec phrasing — "ou" / "différence") | `DEDICATED_PAGE` (`/fr/montreal/appareils/botox-vs-dysport-nuceiva-xeomin/`) |
| **(e) Québec French** | `qui peut injecter du botox au québec cmq oiiq` | FR | `INFERRED` (High-trust Québec regulatory query) | `SECTION_OR_FAQ` (`/fr/montreal/injectables-neuromodulateurs/`) |

---

### Service 2: Dermal Fillers & Lip Augmentation (`dermal-fillers`)
- **FR Name:** Agents de comblement et augmentation des lèvres
- **Clinics in `data/clinics.json` (11):** `peau-esthetique-medicale`, `clinique-face-md`, `victoria-park-medispa-montreal`, `dermapure-montreal-westmount`, `station-l-medispa`, `skn-md-montreal`, `elle-clinique-esthetique`, `dr-arie-benchetrit-cosmedica`, `centre-esthetique-montreal`, `mediluxe-montreal`, `clinique-novomedic`. *(Belle Clinique excluded: skinboosters only.)*
- **Devices/Products Verified in `data/clinics.json`:** `Juvéderm®` (Victoria Park, Cosmedica, NovoMédic), `Restylane®` (Victoria Park, Cosmedica, NovoMédic), `Teosyal®` (NovoMédic; `Teoxane Redensity` mesotherapy at Elle Clinique), `Amalian®` (NovoMédic), `Hyaluronidase` & `Facial Ultrasound` guidance (Clinique Face MD, SKN MD).
- **Demand Evidence:** **`VERIFIED` category #2** — ISAPS 2024 #2 globally (6,338,184 total; 4,142,775 women), ASPS 2024 #2 HA Fillers (5,331,426) + #5 Lip Augmentation (1,449,565), 12/12 Part A Montreal menus (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 1 — Highest Demand)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `lip fillers montreal` / `dermal fillers montreal` | EN | `INFERRED` (Tier 1; #2 global + ASPS #5 lip `VERIFIED`) | `EXISTING_SERVICE_PAGE` (`/montreal/dermal-fillers/`) |
| **Head (FR)** | `injection lèvres montréal` / `agents de comblement montréal` | FR | `INFERRED` (Tier 1 FR; native Québec term is "injection lèvres" & "agents de comblement") | `DEDICATED_PAGE` (`/fr/montreal/agents-de-comblement/`) |
| **(a) Price/Cost** | `lip filler cost montreal` / `dermal filler price per syringe montreal` | EN | `INFERRED` (Tier 1 commercial; published $550–$850/1 mL, half-syringe from $395 `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/dermal-fillers/compare/`) |
| **(a) Price/Cost** | `half syringe lip filler montreal price` | EN | `INFERRED` (High first-timer intent; SKN MD $395, Centre Esthétique $395, NovoMédic $500 `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/dermal-fillers/` + price column in `/montreal/dermal-fillers/compare/`) |
| **(a) Price/Cost** | `under eye tear trough filler cost montreal` | EN | `INFERRED` (High-risk/high-value zone query) | `SECTION_OR_FAQ` (`/montreal/dermal-fillers/` — zone pricing & ultrasound safety callout) |
| **(b) Device/Brand** | `juvederm vs restylane vs teosyal montreal` | EN | `INFERRED` (All 3 brands present in `clinics.json`: Victoria Park, Cosmedica, NovoMédic) | `DEDICATED_PAGE` (`/montreal/devices/juvederm-vs-restylane-vs-teosyal/`) |
| **(b) Device/Brand** | `ultrasound guided lip filler montreal` | EN | `INFERRED` (Unique differentiator — only Face MD & SKN MD publish facial ultrasound in `clinics.json` `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/dermal-fillers/compare/` — dedicated safety highlight + filterable column) |
| **(b) Device/Brand** | `amalian filler montreal` | EN | `INFERRED` (Niche brand present at Clinique NovoMédic in `clinics.json`) | `SECTION_OR_FAQ` (`/montreal/devices/juvederm-vs-restylane-vs-teosyal/`) |
| **(c) Comparison** | `best lip filler clinic montreal` / `compare dermal filler clinics montreal` | EN | `INFERRED` (Tier 1 commercial comparison) | `DEDICATED_PAGE` (`/montreal/dermal-fillers/compare/`) |
| **(c) Comparison** | `dermal fillers vs sculptra montreal` | EN | `INFERRED` (Cross-service comparison; HA reversible vs PLLA non-dissolvable) | `SECTION_OR_FAQ` (`/montreal/dermal-fillers/` cross-linking `/montreal/collagen-biostimulators/`) |
| **(c) Comparison** | `lip fillers westmount` / `lip fillers old montreal` | EN | `INFERRED` (Local neighborhood modifier; 3+ clinics each) | `DEDICATED_PAGE` (`/montreal/westmount/` & `/montreal/old-montreal-ville-marie/`) |
| **(d) Safety/Skin** | `hyaluronidase filler dissolving montreal` / `vascular occlusion filler safety` | EN | `INFERRED` (High YMYL safety intent; Face MD & SKN MD explicitly publish hyaluronidase `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/dermal-fillers/` + Safety column in `/montreal/dermal-fillers/compare/`) |
| **(d) Safety/Skin** | `dermal fillers keloid scar dark skin safety` | EN | `INFERRED` (Fitzpatrick IV–VI / keloid screening query) | `SECTION_OR_FAQ` (`/montreal/dermal-fillers/` — Fitzpatrick & keloid screening FAQ) |
| **(e) Québec French** | `prix injection lèvres acide hyaluronique montréal` | FR | `INFERRED` (Tier 1 FR commercial query) | `DEDICATED_PAGE` (`/fr/montreal/agents-de-comblement/comparatif/`) |
| **(e) Québec French** | `meilleure clinique injection lèvres montréal` | FR | `INFERRED` (Tier 1 FR comparison query) | `DEDICATED_PAGE` (`/fr/montreal/agents-de-comblement/`) |
| **(e) Québec French** | `comblement cernes acide hyaluronique montréal` / `demi-seringue lèvres prix` | FR | `INFERRED` (Native Québec phrasing — "cernes", "demi-seringue") | `SECTION_OR_FAQ` (`/fr/montreal/agents-de-comblement/`) |
| **(e) Québec French** | `dissoudre acide hyaluronique hyaluronidase montréal` | FR | `INFERRED` (High-urgency FR safety/reversal query) | `SECTION_OR_FAQ` (`/fr/montreal/agents-de-comblement/`) |

---

### Service 3: Laser Hair Removal (`laser-hair-removal`)
- **FR Name:** Épilation au laser
- **Clinics in `data/clinics.json` (14):** `peau-esthetique-medicale`, `clinique-face-md`, `victoria-park-medispa-montreal`, `dermapure-montreal-westmount`, `station-l-medispa`, `elle-clinique-esthetique`, `dr-arie-benchetrit-cosmedica`, `belle-clinique-esthetique`, `ml-aesthetic-clinic`, `illuminate-laser-clinic`, `centre-esthetique-montreal`, `aime-toi-m-toi`, `mediluxe-montreal`, `clinique-novomedic`. *(14/15 Montreal clinics — highest clinic coverage in repo!)*
- **Devices Verified in `data/clinics.json`:** `Candela GentleMax Pro` (Victoria Park, Belle Clinique, Centre Esthétique), `Candela ELOS` (Victoria Park), `InMode Triton` (Victoria Park, Elle Clinique, Aime-toi), `Alma Soprano ICE Platinum` / `Alma Soprano` (Illuminate, Victoria Park), `Lumenis LightSheer` / `LightSheer DUET` (Cosmedica, NovoMédic, Victoria Park), `Cynosure Elite iQ` (Mediluxe) & `Cynosure Elite/Icon/Vectus/Apogee` (Victoria Park), `Sciton Bare HR` (Victoria Park), `Cutera Nd:YAG 1064 nm` (ML Aesthetic), unnamed `Diode laser` (Face MD, Dermapure Westmount), `Sciton BBL™` (Station L — flagged as broad-spectrum light, not single-wavelength laser).
- **Demand Evidence:** **`VERIFIED` category #3** — ISAPS 2024 #3 globally (1,487,130 total; 962,001 women), ASPS #4 bundle (3,112,056), Québec's Épiderma network has 350,000+ clients / 3M+ treatments since 2000 (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 1 — Highest Demand)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `laser hair removal montreal` / `best laser hair removal montreal` | EN | `INFERRED` (Tier 1; #3 global + Québec Épiderma anchor `VERIFIED`) | `EXISTING_SERVICE_PAGE` (`/montreal/laser-hair-removal/`) |
| **Head (FR)** | `épilation au laser montréal` / `meilleure clinique épilation laser montréal` | FR | `INFERRED` (Tier 1 FR; likely #1 Francophone non-injectable query) | `DEDICATED_PAGE` (`/fr/montreal/epilation-laser/`) |
| **(a) Price/Cost** | `laser hair removal prices montreal` / `full body laser hair removal cost montreal` | EN | `INFERRED` (High commercial; Aime-toi $459 full body, Illuminate $400, Mediluxe $550, Centre Esthétique $55–$345/zone `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/laser-hair-removal/compare/`) |
| **(a) Price/Cost** | `brazilian laser hair removal montreal price` / `underarm laser cost montreal` | EN | `INFERRED` (Aime-toi $55 underarms / $150 Brazilian; Centre Esthétique $75 / $180; Victoria Park from $84 `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/laser-hair-removal/` — add published CAD zone-price summary + link to `/compare/`) |
| **(b) Device/Platform** | `candela gentlemax pro montreal` | EN | `INFERRED` (High brand search; 3 clinics in `clinics.json`: Victoria Park, Belle Clinique, Centre Esthétique) | `DEDICATED_PAGE` (`/montreal/devices/gentlemax-pro-vs-triton-vs-soprano-ice/`) |
| **(b) Device/Platform** | `inmode triton laser hair removal montreal` | EN | `INFERRED` (3 clinics in `clinics.json`: Victoria Park, Elle Clinique, Aime-toi) | `DEDICATED_PAGE` (`/montreal/devices/gentlemax-pro-vs-triton-vs-soprano-ice/`) |
| **(b) Device/Platform** | `soprano ice platinum montreal` | EN | `INFERRED` (2 clinics in `clinics.json`: Illuminate Laser, Victoria Park) | `DEDICATED_PAGE` (`/montreal/devices/gentlemax-pro-vs-triton-vs-soprano-ice/`) |
| **(b) Device/Platform** | `lumenis lightsheer duet montreal` / `elite iq laser montreal` / `cutera nd yag montreal` | EN | `INFERRED` (LightSheer: 3 clinics; Elite iQ: Mediluxe; Cutera Nd:YAG: ML Aesthetic in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/alexandrite-vs-diode-vs-nd-yag-laser/`) |
| **(c) Comparison** | `gentlemax pro vs soprano ice vs triton laser` | EN | `INFERRED` (High technical comparison intent; all 3 in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/gentlemax-pro-vs-triton-vs-soprano-ice/`) |
| **(c) Comparison** | `alexandrite vs diode vs nd yag laser hair removal` | EN | `INFERRED` (High educational/commercial overlap) | `DEDICATED_PAGE` (`/montreal/devices/alexandrite-vs-diode-vs-nd-yag-laser/`) |
| **(c) Comparison** | `medical laser hair removal vs ipl montreal` | EN | `INFERRED` (Station L uses BBL broad-spectrum light vs 13 laser clinics `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/laser-hair-removal/` — existing FAQ #1; expand with clinic distinction) |
| **(c) Comparison** | `laser hair removal westmount` / `laser hair removal downtown montreal` | EN | `INFERRED` (4 Westmount / 3 Downtown clinics in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/westmount/` & `/montreal/downtown-golden-square-mile/`) |
| **(d) Safety/Skin** | `laser hair removal dark skin montreal` / `nd yag 1064nm laser montreal` | EN | `INFERRED` (High-converting niche; 12/14 clinics Fitzpatrick-flagged, 4+ publish explicit 1064nm Nd:YAG, Aime-toi zero surcharge `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/laser-hair-removal/dark-skin-fitzpatrick-iv-vi/` or filterable anchor on `/montreal/devices/alexandrite-vs-diode-vs-nd-yag-laser/`) |
| **(d) Safety/Skin** | `laser hair removal black skin fitzpatrick 5 6 montreal` | EN | `INFERRED` (ML Aesthetic Cutera 1064nm, Aime-toi Triton 1064nm, Centre Esthétique & Belle GentleMax Pro `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/devices/alexandrite-vs-diode-vs-nd-yag-laser/` — dedicated Fitzpatrick IV–VI clinic matrix) |
| **(e) Québec French** | `épilation laser peau foncée montréal` / `épilation laser peau noire montréal` | FR | `INFERRED` (High underserved FR query; Aime-toi & ML Aesthetic lead here) | `DEDICATED_PAGE` (`/fr/montreal/appareils/alexandrite-vs-diode-vs-nd-yag/`) |
| **(e) Québec French** | `prix épilation laser montréal corps complet` / `tarif épilation laser maillot montréal` | FR | `INFERRED` (Tier 1 FR commercial — "maillot intégral" / "corps complet" / "tarif") | `DEDICATED_PAGE` (`/fr/montreal/epilation-laser/comparatif/`) |
| **(e) Québec French** | `gentlemax pro vs soprano ice montréal` / `laser alexandrite ou diode différence` | FR | `INFERRED` (Native Québec device comparison) | `DEDICATED_PAGE` (`/fr/montreal/appareils/gentlemax-pro-vs-triton-vs-soprano-ice/`) |
| **(e) Québec French** | `épilation laser ou lumière pulsée ipl différence` | FR | `INFERRED` (Native Québec phrasing — "lumière pulsée") | `SECTION_OR_FAQ` (`/fr/montreal/epilation-laser/`) |

---

### Service 4: Non-Surgical Skin Tightening (`non-surgical-skin-tightening`)
- **FR Name:** Raffermissement cutané non chirurgical (ultrasons et RF)
- **Clinics in `data/clinics.json` (5):** `victoria-park-medispa-montreal`, `skn-md-montreal`, `elle-clinique-esthetique`, `dr-arie-benchetrit-cosmedica`, `belle-clinique-esthetique`.
- **Devices Verified in `data/clinics.json` (`devices[]`):** `Ultherapy®`, `Thermage®`, `TempSure®` (Belle Clinique); `XERF RF` (SKN MD); `InMode Forma` (Elle Clinique). *(Data gap flagged: `research/new-service-clinic-mapping.md` also documents `Ultherapy PRIME`/`Sofwave` for Victoria Park, `Thermage FLX` for Elle Clinique, and `Thermage`/`Ultherapy` for Cosmedica, but those strings are not yet backfilled into `data/clinics.json` `devices[]`.)*
- **Demand Evidence:** **`VERIFIED` category #4** — ISAPS 2024 #4 globally (1,239,306 total), ASDS Consumer Survey #1 female consideration (~50%), 11/12 Montreal Part A menus (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 1–2 — High Ticket $450–$3,450/session)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `non surgical skin tightening montreal` / `non surgical facelift montreal` | EN | `INFERRED` (High ticket; ASDS #1 female consideration ~50% `VERIFIED`) | `EXISTING_SERVICE_PAGE` (`/montreal/non-surgical-skin-tightening/`) |
| **Head (FR)** | `raffermissement visage sans chirurgie montréal` / `lifting sans chirurgie montréal` | FR | `INFERRED` (Native Québec searchers type "lifting sans chirurgie" far more than "raffermissement cutané") | `DEDICATED_PAGE` (`/fr/montreal/raffermissement-cutane-non-chirurgical/`) |
| **(a) Price/Cost** | `ultherapy cost montreal` / `thermage price montreal` | EN | `INFERRED` (High ticket; published range $450–$3,450/session `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/non-surgical-skin-tightening/compare/`) |
| **(a) Price/Cost** | `xerf skin tightening price montreal` | EN | `INFERRED` (SKN MD publishes $450 chin, $750 lower face/neck, $1,200 face, $1,550 face+neck `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/non-surgical-skin-tightening/compare/`) |
| **(b) Device/Platform** | `ultherapy montreal` | EN | `INFERRED` (Present in `clinics.json` at Belle Clinique; backfill pending for Victoria Park & Cosmedica) | `DEDICATED_PAGE` (`/montreal/devices/ultherapy-vs-thermage-vs-xerf/`) |
| **(b) Device/Platform** | `thermage montreal` / `tempsure montreal` | EN | `INFERRED` (Present in `clinics.json` at Belle Clinique; backfill pending for Elle & Cosmedica) | `DEDICATED_PAGE` (`/montreal/devices/ultherapy-vs-thermage-vs-xerf/`) |
| **(b) Device/Platform** | `xerf rf montreal` / `inmode forma facial montreal` | EN | `INFERRED` (XERF in `clinics.json` at SKN MD; InMode Forma at Elle Clinique) | `DEDICATED_PAGE` (`/montreal/devices/ultherapy-vs-thermage-vs-xerf/`) |
| **(c) Comparison** | `ultherapy vs thermage montreal` | EN | `INFERRED` (Flagship ultrasound vs monopolar RF comparison; both in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/ultherapy-vs-thermage-vs-xerf/`) |
| **(c) Comparison** | `ultherapy vs morpheus8 for jowls` | EN | `INFERRED` (High cross-category buyer dilemma: needle-free SMAS vs RF needles) | `SECTION_OR_FAQ` (`/montreal/non-surgical-skin-tightening/` cross-linking `/montreal/rf-microneedling/`) |
| **(c) Comparison** | `best skin tightening clinic montreal` | EN | `INFERRED` (5 mapped clinics in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/non-surgical-skin-tightening/compare/`) |
| **(d) Safety/Skin** | `ultherapy dark skin safety` / `does thermage cause facial fat loss` | EN | `INFERRED` (Melanin-bypassing ultrasound/RF is generally Fitzpatrick I–VI safe; fat-atrophy concern is major objection) | `SECTION_OR_FAQ` (`/montreal/non-surgical-skin-tightening/` — expand FAQ on depth control, fat pads, and pain) |
| **(e) Québec French** | `lifting visage sans chirurgie montréal prix` | FR | `INFERRED` (Highest-intent Québec FR framing) | `DEDICATED_PAGE` (`/fr/montreal/raffermissement-cutane-non-chirurgical/comparatif/`) |
| **(e) Québec French** | `ultherapy montréal prix` / `thermage montréal prix` | FR | `INFERRED` (Direct branded FR cost queries) | `DEDICATED_PAGE` (`/fr/montreal/appareils/ultherapy-vs-thermage-vs-xerf/`) |
| **(e) Québec French** | `raffermir ovale du visage sans chirurgie montréal` | FR | `INFERRED` (Native Québec anatomy phrasing — "ovale du visage", "relâchement cutané") | `DEDICATED_PAGE` (`/fr/montreal/raffermissement-cutane-non-chirurgical/`) |

---

### Service 5: Medical Facials & Peels (`medical-facials-peels`)
- **FR Name:** Soins médico-esthétiques et peelings chimiques
- **Clinics in `data/clinics.json` (13):** `peau-esthetique-medicale`, `clinique-face-md`, `victoria-park-medispa-montreal`, `dermapure-montreal-westmount`, `station-l-medispa`, `skn-md-montreal`, `elle-clinique-esthetique`, `dr-arie-benchetrit-cosmedica`, `belle-clinique-esthetique`, `ml-aesthetic-clinic`, `centre-esthetique-montreal`, `mediluxe-montreal`, `clinique-novomedic`.
- **Devices/Products Verified in `data/clinics.json`:** `HydraFacial` / `HydraFacial MD` (Face MD, Victoria Park, Elle, Cosmedica, ML Aesthetic, Mediluxe — 6 clinics), `Bela MD` (Victoria Park, Dermapure Westmount, Belle Clinique, Centre Esthétique — 4 clinics), `JetPeel` (Victoria Park, Dermapure Westmount, Centre Esthétique — 3 clinics), `Intraceuticals®` (Belle Clinique), `SkinCeuticals` peels/facials (Dermapure Westmount, Station L, Elle), `AlumierMD` peels (Elle, NovoMédic), `Vivier` peels/facial (Centre Esthétique), `ME LINE` depigmentation peel (ML Aesthetic), `ZO®` facial (Station L), `MD Formula` peels (Victoria Park), `Functionalab` glycolic peel (Dermapure Westmount); acid types verified: glycolic, salicylic, lactic, mandelic, Jessner, TCA (including TCA 35% at SKN MD).
- **Demand Evidence:** **`VERIFIED` category #5** — ISAPS 2024 #5 globally (820,225 chemical peels; 544,163 women), core pillar of ASPS #3 Skin Resurfacing (3,703,305), ASDS #3 female consideration (~38%), 11/12 Part A Montreal menus for peels + 8/12 for medical facials (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 2 — High Repeat Entry Demand)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `chemical peel montreal` / `medical facial montreal` | EN | `INFERRED` (Tier 2; #5 global & 13/15 clinics in `clinics.json`) | `EXISTING_SERVICE_PAGE` (`/montreal/medical-facials-peels/`) |
| **Head (FR)** | `peeling chimique montréal` / `soin visage médico-esthétique montréal` | FR | `INFERRED` (Tier 2 FR; "soin du visage" / "peeling médical") | `DEDICATED_PAGE` (`/fr/montreal/soins-medico-esthetiques-peelings/`) |
| **(a) Price/Cost** | `chemical peel price montreal` / `tca peel cost montreal` | EN | `INFERRED` (SKN MD $170–$345, Face MD from $175, Centre Esthétique $180, Mediluxe $199, Elle $150–$200, Victoria Park $150–$650 `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/medical-facials-peels/compare/`) |
| **(a) Price/Cost** | `hydrafacial price montreal` / `bela md facial price montreal` | EN | `INFERRED` (HydraFacial: Victoria Park $250, Elle $199–$380, Face MD $350; Bela MD: Centre Esthétique $170–$300 `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/devices/hydrafacial-vs-bela-md-vs-jetpeel/`) |
| **(b) Device/Platform** | `hydrafacial montreal` | EN | `INFERRED` (High branded search; 6 clinics in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/hydrafacial-vs-bela-md-vs-jetpeel/`) |
| **(b) Device/Platform** | `bela md facial montreal` / `jetpeel montreal` | EN | `INFERRED` (4 clinics Bela MD, 3 clinics JetPeel in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/hydrafacial-vs-bela-md-vs-jetpeel/`) |
| **(b) Device/Platform** | `me line peel melasma montreal` / `alumiermd peel montreal` / `skinceuticals peel montreal` | EN | `INFERRED` (All 3 lines verified in `clinics.json`: ML Aesthetic, Elle/NovoMédic, Dermapure/Station L/Elle) | `SECTION_OR_FAQ` (`/montreal/medical-facials-peels/` — peel brand & acid-depth table) |
| **(c) Comparison** | `hydrafacial vs bela md vs jetpeel montreal` | EN | `INFERRED` (Strong local hardware comparison; all 3 multi-clinic in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/hydrafacial-vs-bela-md-vs-jetpeel/`) |
| **(c) Comparison** | `glycolic vs mandelic vs tca peel for hyperpigmentation` | EN | `INFERRED` (All 3 acids verified across clinics in `clinics.json`) | `SECTION_OR_FAQ` (`/montreal/medical-facials-peels/` — expand existing acid comparison) |
| **(c) Comparison** | `best chemical peel clinic montreal` | EN | `INFERRED` (13 clinics in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/medical-facials-peels/compare/`) |
| **(d) Safety/Skin** | `chemical peel for dark skin montreal` / `mandelic peel melasma montreal` | EN | `INFERRED` (ML Aesthetic ME LINE/Mandelic, Victoria Park Mandelic, SKN MD Phototypes I–VI `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/medical-facials-peels/` + Fitzpatrick column in `/compare/`) |
| **(d) Safety/Skin** | `pregnancy safe facial montreal` | EN | `INFERRED` (Victoria Park explicitly flags Bela MD pregnancy-safe `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/medical-facials-peels/` — contraindications FAQ) |
| **(e) Québec French** | `prix peeling chimique visage montréal` / `hydrafacial montréal prix` | FR | `INFERRED` (Tier 2 FR commercial) | `DEDICATED_PAGE` (`/fr/montreal/soins-medico-esthetiques-peelings/comparatif/`) |
| **(e) Québec French** | `hydrafacial ou bela md différence montréal` | FR | `INFERRED` (Native Québec device comparison) | `DEDICATED_PAGE` (`/fr/montreal/appareils/hydrafacial-vs-bela-md-vs-jetpeel/`) |
| **(e) Québec French** | `peeling taches pigmentaires peau foncée montréal` / `peeling acide mandélique montréal` | FR | `INFERRED` (Native Québec phrasing — "taches pigmentaires" / "taches brunes") | `SECTION_OR_FAQ` (`/fr/montreal/soins-medico-esthetiques-peelings/`) |

---

### Service 6: Laser Skin Resurfacing (`laser-skin-resurfacing`)
- **FR Name:** Resurfaçage cutané au laser (fractionné et CO2)
- **Clinics in `data/clinics.json` (7):** `peau-esthetique-medicale`, `clinique-face-md`, `victoria-park-medispa-montreal`, `dermapure-montreal-westmount`, `station-l-medispa`, `dr-arie-benchetrit-cosmedica`, `mediluxe-montreal`.
- **Devices Verified in `data/clinics.json` (`devices[]`):** `Fraxel re:store™` & `Fraxel re:pair` (PEAU), `Fraxel®` (Station L), `Clear + Brilliant®` & `Perméa` (Dermapure Westmount, Station L), `CoolPeel CO₂` (Face MD), `CO₂ laser` (Dermapure Westmount), `Sciton HALO™` (Station L), `Sciton ProFractional™` (Station L). *(Data gap flagged: `research/new-service-clinic-mapping.md` also documents `Halo`/`Moxi` at Victoria Park, `Fraxel` at Cosmedica, and `CO₂ laser` at Mediluxe — backfill required into `data/clinics.json` `devices[]`.)*
- **Demand Evidence:** **`VERIFIED` category #6** — ISAPS 2024 #6 globally (752,717 Full Field Ablative; 593,243 women), core pillar of ASPS #3 Skin Resurfacing (3,703,305), 10/12 Montreal Part A menus (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 2 — High-Ticket, High-Research Intent)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `laser skin resurfacing montreal` / `co2 laser resurfacing montreal` | EN | `INFERRED` (Tier 2; #6 global, $400–$2,970/session `VERIFIED`) | `EXISTING_SERVICE_PAGE` (`/montreal/laser-skin-resurfacing/`) |
| **Head (FR)** | `resurfaçage laser montréal` / `laser co2 fractionné montréal` | FR | `INFERRED` (Tier 2 FR) | `DEDICATED_PAGE` (`/fr/montreal/resurfacage-laser/`) |
| **(a) Price/Cost** | `co2 laser cost montreal` / `halo laser price montreal` / `fraxel cost montreal` | EN | `INFERRED` (Face MD CoolPeel $800 / full CO2 $2,970; Station L Halo $1,250–$1,600+; Clear+Brilliant $400–$800 `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/laser-skin-resurfacing/compare/`) |
| **(b) Device/Platform** | `fraxel laser montreal` | EN | `INFERRED` (In `clinics.json`: PEAU, Station L; Cosmedica pending backfill) | `DEDICATED_PAGE` (`/montreal/devices/fraxel-vs-halo-vs-coolpeel-co2/`) |
| **(b) Device/Platform** | `halo laser montreal` / `sciton profractional montreal` | EN | `INFERRED` (In `clinics.json`: Station L; Victoria Park Halo/Moxi pending backfill) | `DEDICATED_PAGE` (`/montreal/devices/fraxel-vs-halo-vs-coolpeel-co2/`) |
| **(b) Device/Platform** | `coolpeel co2 laser montreal` | EN | `INFERRED` (In `clinics.json`: Clinique Face MD) | `DEDICATED_PAGE` (`/montreal/devices/fraxel-vs-halo-vs-coolpeel-co2/`) |
| **(b) Device/Platform** | `clear and brilliant laser montreal` | EN | `INFERRED` (In `clinics.json`: Dermapure Westmount, Station L) | `DEDICATED_PAGE` (`/montreal/devices/fraxel-vs-halo-vs-coolpeel-co2/`) |
| **(c) Comparison** | `fraxel vs halo vs co2 laser resurfacing` | EN | `INFERRED` (High-intent clinical modality decision; all 3 in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/fraxel-vs-halo-vs-coolpeel-co2/`) |
| **(c) Comparison** | `coolpeel vs traditional co2 laser downtime` | EN | `INFERRED` (High downtime-anxiety search) | `SECTION_OR_FAQ` (`/montreal/devices/fraxel-vs-halo-vs-coolpeel-co2/`) |
| **(c) Comparison** | `best acne scar laser clinic montreal` | EN | `INFERRED` (Top clinical indication for resurfacing) | `DEDICATED_PAGE` (`/montreal/laser-skin-resurfacing/compare/`) |
| **(d) Safety/Skin** | `co2 laser dark skin fitzpatrick 4 5 risk` / `laser resurfacing melasma safety` | EN | `INFERRED` (Critical YMYL PIH/hypopigmentation query) | `SECTION_OR_FAQ` (`/montreal/laser-skin-resurfacing/` — expand Fitzpatrick IV–VI & melasma contraindication guide) |
| **(e) Québec French** | `laser cicatrices acné montréal prix` | FR | `INFERRED` (Highest-intent Québec symptom query) | `DEDICATED_PAGE` (`/fr/montreal/resurfacage-laser/comparatif/`) |
| **(e) Québec French** | `laser co2 fractionné montréal prix` / `laser fraxel montréal` | FR | `INFERRED` (Direct FR device/cost query) | `DEDICATED_PAGE` (`/fr/montreal/appareils/fraxel-vs-halo-vs-coolpeel-co2/`) |
| **(e) Québec French** | `temps de récupération laser co2 visage` | FR | `INFERRED` (Native Québec phrasing — "temps de récupération") | `SECTION_OR_FAQ` (`/fr/montreal/resurfacage-laser/`) |

---

### Service 7: Non-Surgical Fat Reduction & Body Contouring (`non-surgical-body-contouring`)
- **FR Name:** Réduction de graisse non chirurgicale et remodelage corporel
- **Clinics in `data/clinics.json` (6):** `clinique-face-md`, `victoria-park-medispa-montreal`, `station-l-medispa`, `skn-md-montreal`, `mediluxe-montreal`, `clinique-novomedic`.
- **Devices Verified in `data/clinics.json` (`devices[]`):** **0 named body-contouring devices currently appear inside `data/clinics.json` `devices[]`.** *(Critical repo audit finding: all 6 clinics were mapped in `services[]` using verified evidence in `research/new-service-clinic-mapping.md` [Emsculpt NEO at Face MD/Victoria Park/Mediluxe/NovoMédic; CoolSculpting at Victoria Park/Mediluxe; truSculpt iD at NovoMédic; Belkyra/deoxycholic acid at Station L/SKN MD/Mediluxe], but those device names have NOT yet been added to `data/clinics.json` `devices[]`. Per brief rules, cluster `(b)` below lists **zero** device-specific pages until `clinics.json` is backfilled!)*
- **Demand Evidence:** **`VERIFIED` category #7** — ISAPS 2024 #7 globally (702,836 total, +7.6% YoY; 593,657 women), ASDS #1 female concern (excess body fat ~85%, submental fat ~77%), 9/12 Montreal Part A menus (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 2 — Blocked on `devices[]` Backfill for Hardware Queries)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `non surgical fat reduction montreal` / `body contouring montreal` | EN | `INFERRED` (Tier 2; #7 global, ASDS ~85% concern `VERIFIED`) | `EXISTING_SERVICE_PAGE` (`/montreal/non-surgical-body-contouring/`) |
| **Head (FR)** | `remodelage corporel sans chirurgie montréal` / `éliminer graisse sans chirurgie montréal` | FR | `INFERRED` (Native Québec phrasing — "remodelage corporel" / "perdre du ventre sans chirurgie") | `DEDICATED_PAGE` (`/fr/montreal/remodelage-corporel-non-chirurgical/`) |
| **(a) Price/Cost** | `non surgical fat reduction cost montreal` / `double chin injection price montreal` | EN | `INFERRED` (Published range $450–$3,000+ `VERIFIED` in `services.json` & `market-top10`) | `DEDICATED_PAGE` (`/montreal/non-surgical-body-contouring/compare/` — after `devices[]` backfill) |
| **(b) Device/Platform** | *(HOLD — 0 named body-contouring devices in `data/clinics.json` `devices[]` as of `2026-12-31`)* | EN | `INFERRED` (Backfill CoolSculpting, Emsculpt NEO, truSculpt iD, Belkyra into `clinics.json` first) | `SECTION_OR_FAQ` (Hold dedicated device pages until `clinics.json` `devices[]` is populated; then unlock `/montreal/devices/coolsculpting-vs-emsculpt-neo-vs-trusculpt/`) |
| **(c) Comparison** | `best non surgical body contouring clinic montreal` | EN | `INFERRED` (6 mapped clinics in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/non-surgical-body-contouring/compare/`) |
| **(c) Comparison** | `fat freezing vs fat dissolving injections double chin` | EN | `INFERRED` (Modality-level comparison covered by `services.json` criteria) | `SECTION_OR_FAQ` (`/montreal/non-surgical-body-contouring/`) |
| **(d) Safety/Skin** | `paradoxical adipose hyperplasia cryolipolysis risk` / `double chin swelling downtime` | EN | `INFERRED` (Major YMYL safety/consent differentiator in `services.json`) | `SECTION_OR_FAQ` (`/montreal/non-surgical-body-contouring/` — expand existing FAQ #3 with consent checklist) |
| **(e) Québec French** | `traitement double menton sans chirurgie montréal prix` | FR | `INFERRED` (High-intent Québec FR submental query) | `DEDICATED_PAGE` (`/fr/montreal/remodelage-corporel-non-chirurgical/`) |
| **(e) Québec French** | `cryolipolyse montréal prix` / `clinique remodelage corporel montréal` | FR | `INFERRED` (Native Québec term — "cryolipolyse") | `DEDICATED_PAGE` (`/fr/montreal/remodelage-corporel-non-chirurgical/comparatif/`) |

---

### Service 8: Collagen Biostimulators (`collagen-biostimulators`)
- **FR Name:** Biostimulateurs de collagène (Sculptra et Radiesse)
- **Clinics in `data/clinics.json` (10):** `clinique-face-md`, `victoria-park-medispa-montreal`, `dermapure-montreal-westmount`, `station-l-medispa`, `skn-md-montreal`, `elle-clinique-esthetique`, `dr-arie-benchetrit-cosmedica`, `centre-esthetique-montreal`, `mediluxe-montreal`, `clinique-novomedic`.
- **Devices/Products Verified in `data/clinics.json`:** `Sculptra®` / `PLLA` / `PLLA-SCA` (Station L, SKN MD, Cosmedica, NovoMédic, Victoria Park, Dermapure Westmount — 6 clinics), `Radiesse®` / `CaHA` (SKN MD, Cosmedica, NovoMédic, Victoria Park — 4 clinics), `HArmonyCa` hybrid (Victoria Park — 1 clinic), unnamed `collagen biostimulators` (Centre Esthétique, Mediluxe; Face MD & Elle mapped via `research/`).
- **Demand Evidence:** **`VERIFIED` category #8 (Fastest Growing)** — ISAPS 2024 #8 PLLA (642,566; 83.5% female) + #9 CaHA (418,173, +13.7% YoY, +87.7% vs 2020) = 1,060,739 combined, 10/12 Part A Montreal menus (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 2 — Rapidly Rising, Lower Competition)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `sculptra montreal` / `collagen biostimulators montreal` | EN | `INFERRED` (High growth: CaHA +87.7% vs 2020 `VERIFIED`; 10/15 clinics) | `EXISTING_SERVICE_PAGE` (`/montreal/collagen-biostimulators/`) |
| **Head (FR)** | `sculptra montréal` / `biostimulateur de collagène montréal` | FR | `INFERRED` (Native FR searches use brand name "Sculptra" / "Radiesse" + "biostimulateur") | `DEDICATED_PAGE` (`/fr/montreal/biostimulateurs-collagene/`) |
| **(a) Price/Cost** | `sculptra cost per vial montreal` / `radiesse price montreal` | EN | `INFERRED` (SKN MD $700/vial, 2 for $1,350; Centre Esthétique $800/vial; Face MD $950 `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/collagen-biostimulators/compare/`) |
| **(b) Device/Brand** | `sculptra vs radiesse montreal` | EN | `INFERRED` (Both multi-clinic in `clinics.json`: 6 PLLA, 4 CaHA) | `DEDICATED_PAGE` (`/montreal/devices/sculptra-vs-radiesse-vs-harmonyca/`) |
| **(b) Device/Brand** | `harmonyca filler montreal` | EN | `INFERRED` (Present in `clinics.json` at Victoria Park) | `DEDICATED_PAGE` (`/montreal/devices/sculptra-vs-radiesse-vs-harmonyca/`) |
| **(c) Comparison** | `best sculptra injector montreal` | EN | `INFERRED` (High injector-skill anxiety because PLLA is non-dissolvable) | `DEDICATED_PAGE` (`/montreal/collagen-biostimulators/compare/`) |
| **(c) Comparison** | `sculptra vs dermal fillers which is better` | EN | `INFERRED` (High educational-to-commercial funnel query) | `SECTION_OR_FAQ` (`/montreal/collagen-biostimulators/` — expand existing FAQ #1) |
| **(d) Safety/Skin** | `can sculptra or radiesse be dissolved` / `sculptra nodules prevention massage` | EN | `INFERRED` (Core safety objection; non-reversibility + keloid screening) | `SECTION_OR_FAQ` (`/montreal/collagen-biostimulators/` — expand FAQ #2 & #3 with dilution/keloid protocol table) |
| **(e) Québec French** | `prix sculptra montréal fiole` / `radiesse montréal prix` | FR | `INFERRED` (Native Québec term — "fiole" / "seringue") | `DEDICATED_PAGE` (`/fr/montreal/biostimulateurs-collagene/comparatif/`) |
| **(e) Québec French** | `sculptra ou radiesse différence` / `sculptra ou acide hyaluronique` | FR | `INFERRED` (Direct FR comparison) | `DEDICATED_PAGE` (`/fr/montreal/appareils/sculptra-vs-radiesse-vs-harmonyca/`) |

---

### Service 9: BBL / IPL Photofacial (`bbl-ipl-photofacial`)
- **FR Name:** Photorajeunissement BBL / IPL
- **Clinics in `data/clinics.json` (8):** `peau-esthetique-medicale`, `clinique-face-md`, `victoria-park-medispa-montreal`, `station-l-medispa`, `elle-clinique-esthetique`, `dr-arie-benchetrit-cosmedica`, `aime-toi-m-toi`, `mediluxe-montreal`.
- **Devices Verified in `data/clinics.json`:** `Sciton BBL HERO™` / `BBL HERO®` (PEAU, Victoria Park), `Sciton BBL` (Face MD, Cosmedica), `Sciton BBL Forever Young™` (Victoria Park), `Sciton BBL Forever Clear™` (Victoria Park, Station L), `InMode Lumecca IPL` (Elle Clinique, Aime-toi), `Lumenis M22™` (Elle Clinique), `Viora IPL` (Mediluxe).
- **Demand Evidence:** **`VERIFIED` category #9** — Included in ASPS #4 Laser/Light bundle (3,112,056), ASDS skin discoloration/texture concern (~78% of women 25–44), 10/12 Montreal Part A menus (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 2 — Seasonal Fall/Winter Spike in Montreal)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `bbl photofacial montreal` / `ipl photofacial montreal` | EN | `INFERRED` (Tier 2; 8 clinics in `clinics.json`) | `EXISTING_SERVICE_PAGE` (`/montreal/bbl-ipl-photofacial/`) |
| **Head (FR)** | `photorajeunissement montréal` / `traitement ipl taches brunes montréal` | FR | `INFERRED` (Native Québec term — "photorajeunissement" & "taches brunes / couperose") | `DEDICATED_PAGE` (`/fr/montreal/photorajeunissement-bbl-ipl/`) |
| **(a) Price/Cost** | `bbl hero cost montreal` / `ipl photofacial price montreal` | EN | `INFERRED` (Elle Lumecca $199–$300 / M22 $249–$380; Aime-toi Lumecca $350; PEAU BBL HERO $400; Face MD BBL $288–$835; Victoria Park BBL HERO $510 `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/bbl-ipl-photofacial/compare/`) |
| **(b) Device/Platform** | `bbl hero montreal` / `forever young bbl montreal` / `forever clear bbl acne montreal` | EN | `INFERRED` (5 clinics with Sciton BBL variants in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/sciton-bbl-hero-vs-lumecca-ipl-vs-m22/`) |
| **(b) Device/Platform** | `lumecca ipl montreal` | EN | `INFERRED` (2 clinics in `clinics.json`: Elle Clinique, Aime-toi) | `DEDICATED_PAGE` (`/montreal/devices/sciton-bbl-hero-vs-lumecca-ipl-vs-m22/`) |
| **(b) Device/Platform** | `lumenis m22 ipl montreal` / `viora ipl montreal` | EN | `INFERRED` (Elle Clinique lists M22; Mediluxe lists Viora IPL in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/sciton-bbl-hero-vs-lumecca-ipl-vs-m22/`) |
| **(c) Comparison** | `bbl hero vs lumecca ipl` / `bbl vs ipl difference` | EN | `INFERRED` (High hardware comparison intent; both multi-clinic in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/sciton-bbl-hero-vs-lumecca-ipl-vs-m22/`) |
| **(c) Comparison** | `best rosacea broken capillaries laser clinic montreal` | EN | `INFERRED` (Core vascular indication across BBL/IPL clinics) | `DEDICATED_PAGE` (`/montreal/bbl-ipl-photofacial/compare/`) |
| **(d) Safety/Skin** | `is bbl or ipl safe for melasma` | EN | `INFERRED` (High YMYL warning: Face MD, Victoria Park, Cosmedica, Aime-toi explicitly exclude melasma `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/bbl-ipl-photofacial/` — expand existing FAQ #2 with clinic refusal table) |
| **(d) Safety/Skin** | `ipl photofacial dark skin fitzpatrick 4 5 6` | EN | `INFERRED` (Critical safety redirect to Sylfirm X / Mandelic peel / dermatologist) | `SECTION_OR_FAQ` (`/montreal/bbl-ipl-photofacial/` — expand FAQ #3 with safer alternatives in Montreal) |
| **(e) Québec French** | `photorajeunissement bbl montréal prix` / `lumecca ipl montréal prix` | FR | `INFERRED` (Direct FR brand/cost query) | `DEDICATED_PAGE` (`/fr/montreal/photorajeunissement-bbl-ipl/comparatif/`) |
| **(e) Québec French** | `enlever taches brunes visage montréal` / `traitement couperose rosacée laser montréal` | FR | `INFERRED` (Native Québec symptom phrasing — "couperose", "taches brunes") | `DEDICATED_PAGE` (`/fr/montreal/photorajeunissement-bbl-ipl/`) |
| **(e) Québec French** | `bbl hero ou lumecca ipl différence` | FR | `INFERRED` (Native Québec device comparison) | `DEDICATED_PAGE` (`/fr/montreal/appareils/bbl-hero-vs-lumecca-ipl-vs-m22/`) |

---

### Service 10: RF Microneedling (`rf-microneedling`)
- **FR Name:** Microneedling par radiofréquence (Morpheus8, Sylfirm X)
- **Clinics in `data/clinics.json` (8):** `peau-esthetique-medicale`, `clinique-face-md`, `victoria-park-medispa-montreal`, `dermapure-montreal-westmount`, `station-l-medispa`, `elle-clinique-esthetique`, `dr-arie-benchetrit-cosmedica`, `mediluxe-montreal`.
- **Devices Verified in `data/clinics.json`:** `InMode Morpheus8` (Face MD, Victoria Park, Dermapure Westmount, Elle Clinique, Cosmedica — 5 clinics), `Sylfirm X™` (Victoria Park, Station L — 2 clinics), `INTRAcel™` (PEAU — 1 clinic), `Potenza™` (Victoria Park — 1 clinic), `Infini™` 49 insulated needles (Victoria Park — 1 clinic); Mediluxe model unnamed.
- **Demand Evidence:** **`VERIFIED` category #10 (RF tier)** — Offered by **8/12** Part A Montreal clinics and **5/5** of Montreal's Top-5 clinics (`research/market-top10-treatments-women.md`, `2026-12-31`). Specific query-cluster search volumes: **`INFERRED` (Tier 1–2 for Branded Device Queries like "Morpheus8 Montreal" — High Ticket $750–$1,200/session)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `rf microneedling montreal` / `morpheus8 montreal` | EN | `INFERRED` (Very high branded intent; 5/8 clinics use Morpheus8 `VERIFIED`) | `EXISTING_SERVICE_PAGE` (`/montreal/rf-microneedling/`) |
| **Head (FR)** | `morpheus8 montréal` / `microneedling radiofréquence montréal` | FR | `INFERRED` (Native FR searchers predominantly type "Morpheus8 Montréal" or "microneedling RF") | `DEDICATED_PAGE` (`/fr/montreal/microneedling-radiofrequence/`) |
| **(a) Price/Cost** | `morpheus8 cost montreal` / `rf microneedling price montreal` | EN | `INFERRED` (Elle $675 trial/$900 reg, PEAU INTRAcel $750, Victoria Park $750–$1,200, Station L Sylfirm X $875, Mediluxe $899, Face MD Morpheus8 $975/$1,175 `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/rf-microneedling/compare/`) |
| **(a) Price/Cost** | `sylfirm x price montreal` | EN | `INFERRED` (Station L from $875; Victoria Park $750–$1,200 `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/rf-microneedling/compare/`) |
| **(b) Device/Platform** | `morpheus8 vs sylfirm x montreal` | EN | `INFERRED` (Highest-value RF device comparison; 5 Morpheus8 vs 2 Sylfirm X clinics in `clinics.json`) | `DEDICATED_PAGE` (`/montreal/devices/morpheus8-vs-sylfirm-x-vs-potenza/`) |
| **(b) Device/Platform** | `potenza rf microneedling montreal` / `infini rf montreal` / `intracel montreal` | EN | `INFERRED` (All 3 present in `clinics.json`: Victoria Park [Potenza, Infini], PEAU [INTRAcel]) | `DEDICATED_PAGE` (`/montreal/devices/morpheus8-vs-sylfirm-x-vs-potenza/`) |
| **(c) Comparison** | `best morpheus8 clinic montreal` | EN | `INFERRED` (5 Morpheus8 clinics in `clinics.json` with huge price & oversight spread) | `DEDICATED_PAGE` (`/montreal/rf-microneedling/compare/`) |
| **(c) Comparison** | `rf microneedling vs regular microneedling` | EN | `INFERRED` (Entry-level $250–$450 vs RF $750–$1,200 comparison) | `SECTION_OR_FAQ` (`/montreal/rf-microneedling/` cross-linking `/montreal/medical-microneedling/`) |
| **(d) Safety/Skin** | `morpheus8 dark skin pih risk` / `sylfirm x for melasma montreal` | EN | `INFERRED` (Face MD publishes post-Morpheus8 bleaching protocol for Asian/Fitz IV–V; Station L Sylfirm X targets melasma; Victoria Park Infini 49 insulated needles `VERIFIED`) | `DEDICATED_PAGE` (`/montreal/devices/morpheus8-vs-sylfirm-x-vs-potenza/` — insulated vs non-insulated & melasma matrix) |
| **(d) Safety/Skin** | `does morpheus8 melt facial fat` | EN | `INFERRED` (Major patient safety objection; needle-depth mapping criteria) | `SECTION_OR_FAQ` (`/montreal/rf-microneedling/` — expand existing FAQ #2) |
| **(e) Québec French** | `morpheus8 montréal prix` / `sylfirm x montréal prix` | FR | `INFERRED` (High-intent FR brand + price query) | `DEDICATED_PAGE` (`/fr/montreal/microneedling-radiofrequence/comparatif/`) |
| **(e) Québec French** | `morpheus8 ou sylfirm x différence` | FR | `INFERRED` (Native Québec device comparison) | `DEDICATED_PAGE` (`/fr/montreal/appareils/morpheus8-vs-sylfirm-x-vs-potenza/`) |
| **(e) Québec French** | `microneedling radiofréquence mélasma peau foncée` | FR | `INFERRED` (Underserved FR safety query) | `SECTION_OR_FAQ` (`/fr/montreal/microneedling-radiofrequence/`) |

---

### Service 11: Medical Microneedling (`medical-microneedling`)
- **FR Name:** Micro-aiguillage médical (microneedling)
- **Clinics in `data/clinics.json` (3):** `clinique-face-md`, `skn-md-montreal`, `centre-esthetique-montreal`.
- **Devices Verified in `data/clinics.json` (`devices[]`):** `e-Derma Stamp / Twist` (Centre Esthétique Montréal), generic `Non-RF medical microneedling` (SKN MD). *(Data gap flagged: `clinique-face-md` is mapped via `research/market-top10-treatments-women.md` pricing [$450 NCTF / $600 exosomes], but its mechanical pen model is not yet listed in `data/clinics.json` `devices[]`.)*
- **Demand Evidence:** **`VERIFIED` category #10 (Standard tier)** — Offered on **10/12** Part A Montreal clinic menus (`research/market-top10-treatments-women.md`, `2026-12-31`), though currently only **3** clinics are mapped in `data/clinics.json`. Specific query-cluster search volumes: **`INFERRED` (Tier 2–3 — Entry-Level Price $250–$450/session)**.

| Cluster | Target Query | Lang | Demand Label | Disposition & Proposed Slug / Target |
| :--- | :--- | :---: | :--- | :--- |
| **Head** | `microneedling montreal` / `medical microneedling montreal` | EN | `INFERRED` (10/12 Montreal clinic menus `VERIFIED`; 3 currently mapped in `clinics.json`) | `EXISTING_SERVICE_PAGE` (`/montreal/medical-microneedling/`) |
| **Head (FR)** | `microneedling montréal` / `micro-aiguillage visage montréal` | FR | `INFERRED` (Québec uses both "microneedling" and OQLF-aligned "micro-aiguillage") | `DEDICATED_PAGE` (`/fr/montreal/micro-aiguillage-medical/`) |
| **(a) Price/Cost** | `microneedling price montreal` / `microneedling with prp cost montreal` | EN | `INFERRED` (SKN MD $250 single / $675 3-pack / $550 +PRP; Face MD $450 NCTF / $600 exosomes `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/medical-microneedling/` — add comparison table directly on page until ≥5 clinics are mapped; then split `/compare/`) |
| **(b) Device/Platform** | `e-derma stamp microneedling montreal` | EN | `INFERRED` (Only named pen in `clinics.json` `devices[]`: Centre Esthétique Montréal; insufficient for a standalone device-vs-device page) | `SECTION_OR_FAQ` (`/montreal/medical-microneedling/` — device table; hold standalone pen comparison until ≥2 named pens are verified in `clinics.json`) |
| **(c) Comparison** | `medical microneedling vs rf microneedling montreal` | EN | `INFERRED` (High funnel query bridging $250–$450 mechanical vs $750–$1,200 RF) | `SECTION_OR_FAQ` (`/montreal/medical-microneedling/` — side-by-side summary table cross-linking `/montreal/rf-microneedling/`) |
| **(c) Comparison** | `best microneedling clinic montreal` | EN | `INFERRED` (Served by main page while count = 3 clinics) | `EXISTING_SERVICE_PAGE` (`/montreal/medical-microneedling/` — add HTML comparison table in-page) |
| **(d) Safety/Skin** | `is microneedling safe for dark skin fitzpatrick 4 5 6` | EN | `INFERRED` (Non-thermal mechanism makes it Fitzpatrick I–VI suitable; SKN MD, Face MD, Centre Esthétique all flagged ready `VERIFIED`) | `SECTION_OR_FAQ` (`/montreal/medical-microneedling/` — skin-of-color & sterile-cartridge FAQ) |
| **(e) Québec French** | `prix microneedling montréal` / `micro-aiguillage prp montréal prix` | FR | `INFERRED` (Direct FR cost query) | `DEDICATED_PAGE` (`/fr/montreal/micro-aiguillage-medical/`) |
| **(e) Québec French** | `microneedling ou microneedling rf différence` | FR | `INFERRED` (Native Québec comparison) | `SECTION_OR_FAQ` (`/fr/montreal/micro-aiguillage-medical/`) |

---

## 3. Summary Rollup of Proposed New Page Slugs (Enumerated)

To avoid thin pages or cannibalization, every `DEDICATED_PAGE` recommendation above maps into **four** disciplined URL families:

1. **Bilingual French Mirror of Core Montreal Service Pages (11 pages — Highest Uncaptured Market):**
   - `/fr/montreal/injectables-neuromodulateurs/`
   - `/fr/montreal/agents-de-comblement/`
   - `/fr/montreal/epilation-laser/`
   - `/fr/montreal/raffermissement-cutane-non-chirurgical/`
   - `/fr/montreal/soins-medico-esthetiques-peelings/`
   - `/fr/montreal/resurfacage-laser/`
   - `/fr/montreal/remodelage-corporel-non-chirurgical/`
   - `/fr/montreal/biostimulateurs-collagene/`
   - `/fr/montreal/photorajeunissement-bbl-ipl/`
   - `/fr/montreal/microneedling-radiofrequence/`
   - `/fr/montreal/micro-aiguillage-medical/`
2. **Montreal Deep Clinic-vs-Clinic Comparison Pages (10 EN + FR mirrors; `medical-microneedling` stays in-page until ≥5 clinics mapped):**
   - `/montreal/injectables-neuromodulators/compare/`
   - `/montreal/dermal-fillers/compare/`
   - `/montreal/laser-hair-removal/compare/`
   - `/montreal/non-surgical-skin-tightening/compare/`
   - `/montreal/medical-facials-peels/compare/`
   - `/montreal/laser-skin-resurfacing/compare/`
   - `/montreal/non-surgical-body-contouring/compare/` *(after `devices[]` backfill)*
   - `/montreal/collagen-biostimulators/compare/`
   - `/montreal/bbl-ipl-photofacial/compare/`
   - `/montreal/rf-microneedling/compare/`
3. **Device / Platform Comparison Pages (9 EN pages where ≥2 platforms exist in `data/clinics.json`, plus FR mirrors):**
   - `/montreal/devices/gentlemax-pro-vs-triton-vs-soprano-ice/`
   - `/montreal/devices/alexandrite-vs-diode-vs-nd-yag-laser/`
   - `/montreal/devices/morpheus8-vs-sylfirm-x-vs-potenza/`
   - `/montreal/devices/botox-vs-dysport-vs-nuceiva-xeomin/`
   - `/montreal/devices/sciton-bbl-hero-vs-lumecca-ipl-vs-m22/`
   - `/montreal/devices/fraxel-vs-halo-vs-coolpeel-co2/`
   - `/montreal/devices/ultherapy-vs-thermage-vs-xerf/` *(after `devices[]` backfill for multi-clinic depth)*
   - `/montreal/devices/sculptra-vs-radiesse-vs-harmonyca/`
   - `/montreal/devices/hydrafacial-vs-bela-md-vs-jetpeel/`
   - *(Optional secondary: `/montreal/devices/juvederm-vs-restylane-vs-teosyal/`)*
4. **Qualified Montreal Neighborhood Hubs (Evaluated in detail in `research/traffic-playbook.md` — 3–4 qualifying hubs only):**
   - `/montreal/westmount/`
   - `/montreal/downtown-golden-square-mile/`
   - `/montreal/old-montreal-ville-marie/`
   - *(Conditional #4: `/montreal/cote-des-neiges/` — evaluated in Playbook Section 4)*
