# Clarté Index — New Service Clinic Mapping Audit Trail

**Date:** 2026-12-31 (America/Toronto)  
**Scope:** Evidence-only mapping of the **15** published Montreal clinics in `data/clinics.json` across the **6** newly added services in `data/services.json`:
1. `dermal-fillers`
2. `non-surgical-skin-tightening`
3. `laser-skin-resurfacing`
4. `non-surgical-body-contouring`
5. `collagen-biostimulators`
6. `medical-microneedling`

**Mapping Standard (Strict Evidence-Only):**
- A new service slug is added to a clinic's `services` array **only** when a file already present in `research/` explicitly names the relevant modality, device, or product for that specific clinic.
- Aggregate Top-5 statements (e.g., `seo-gap-analysis.md` noting "5/5 Top-5" without naming a specific device/product for a given clinic), RF-only microneedling (already mapped to `rf-microneedling`), skinbooster-only micro-injections without volumetric dermal fillers, surgical/subdermal plasma devices, or ambiguous devices are **not** mapped ("when in doubt, do not map").
- Total decisions logged below: **90** (15 clinics × 6 new services).

---

## Summary Counts by New Service (Enumerated)

### 1. `dermal-fillers` — **11 clinics mapped**
1. PEAU Esthétique Médicale (`peau-esthetique-medicale`)
2. Clinique Face MD (`clinique-face-md`)
3. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)
4. Dermapure Montreal — Westmount (formerly MunkMD) (`dermapure-montreal-westmount`)
5. Station L Médispa (`station-l-medispa`)
6. SKN MD — Montréal (`skn-md-montreal`)
7. Elle Clinique Esthétique Montréal (`elle-clinique-esthetique`)
8. Dr. Arie Benchetrit — Cosmedica (`dr-arie-benchetrit-cosmedica`)
9. Centre Esthétique Montréal (`centre-esthetique-montreal`)
10. Mediluxe (`mediluxe-montreal`)
11. Clinique NovoMédic (`clinique-novomedic`)

### 2. `non-surgical-skin-tightening` — **5 clinics mapped**
1. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)
2. SKN MD — Montréal (`skn-md-montreal`)
3. Elle Clinique Esthétique Montréal (`elle-clinique-esthetique`)
4. Dr. Arie Benchetrit — Cosmedica (`dr-arie-benchetrit-cosmedica`)
5. Belle Clinique Esthétique (`belle-clinique-esthetique`)

### 3. `laser-skin-resurfacing` — **7 clinics mapped**
1. PEAU Esthétique Médicale (`peau-esthetique-medicale`)
2. Clinique Face MD (`clinique-face-md`)
3. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)
4. Dermapure Montreal — Westmount (formerly MunkMD) (`dermapure-montreal-westmount`)
5. Station L Médispa (`station-l-medispa`)
6. Dr. Arie Benchetrit — Cosmedica (`dr-arie-benchetrit-cosmedica`)
7. Mediluxe (`mediluxe-montreal`)

### 4. `non-surgical-body-contouring` — **6 clinics mapped**
1. Clinique Face MD (`clinique-face-md`)
2. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)
3. Station L Médispa (`station-l-medispa`)
4. SKN MD — Montréal (`skn-md-montreal`)
5. Mediluxe (`mediluxe-montreal`)
6. Clinique NovoMédic (`clinique-novomedic`)

### 5. `collagen-biostimulators` — **10 clinics mapped**
1. Clinique Face MD (`clinique-face-md`)
2. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)
3. Dermapure Montreal — Westmount (formerly MunkMD) (`dermapure-montreal-westmount`)
4. Station L Médispa (`station-l-medispa`)
5. SKN MD — Montréal (`skn-md-montreal`)
6. Elle Clinique Esthétique Montréal (`elle-clinique-esthetique`)
7. Dr. Arie Benchetrit — Cosmedica (`dr-arie-benchetrit-cosmedica`)
8. Centre Esthétique Montréal (`centre-esthetique-montreal`)
9. Mediluxe (`mediluxe-montreal`)
10. Clinique NovoMédic (`clinique-novomedic`)

### 6. `medical-microneedling` — **3 clinics mapped**
1. Clinique Face MD (`clinique-face-md`)
2. SKN MD — Montréal (`skn-md-montreal`)
3. Centre Esthétique Montréal (`centre-esthetique-montreal`)

---

## Full Decision Matrix (15 Clinics × 6 New Services = 90 Decisions)

### 1. PEAU Esthétique Médicale (`peau-esthetique-medicale`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"Dermal fillers start at $700 (https://www.peaumontreal.com/dermal-fillers/)"` | `research/clinics-candidates.json` (`pricing_notes`); `research/clinics-injectables-neuromodulators.md` L31, L37 |
| `non-surgical-skin-tightening` | **not mapped** | No transcutaneous ultrasound/HIFU or non-invasive RF tightening device named for PEAU (INTRAcel™ is RF microneedling). | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `laser-skin-resurfacing` | **mapped** | `"Fraxel re:store™ and Fraxel re:pair (https://www.peaumontreal.com/, accessed 2026-12-31)"` | `research/clinics-candidates.json` (`devices`); `research/clinics-laser-hair-removal.md` L33 |
| `non-surgical-body-contouring` | **not mapped** | No non-surgical fat reduction or body contouring modality/device named for PEAU. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `collagen-biostimulators` | **not mapped** | No Sculptra/PLLA or Radiesse/CaHA collagen biostimulator named (Bellafill for acne scars is a PMMA permanent filler, not categorized as PLLA/CaHA biostimulator; omitted per conservative rule). | `research/clinics-injectables-neuromodulators.md` L31; `research/clinics-candidates.json` |
| `medical-microneedling` | **not mapped** | Only INTRAcel™ fractional RF microneedling (`rf-microneedling`) is evidenced; no standalone mechanical microneedling named. | `research/clinics-candidates.json` (`devices`); `research/clinics-rf-microneedling.md` L27 |

### 2. Clinique Face MD (`clinique-face-md`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"HA dermal fillers $700/syringe (nurse) or $750/syringe (physician), liquid facelift 5 syringes from $2,975"` | `research/clinics-candidates.json` (`pricing_notes`); `research/clinics-injectables-neuromodulators.md` L67, L76–L78 |
| `non-surgical-skin-tightening` | **not mapped** | No specific transcutaneous ultrasound/RF tightening device (Ultherapy, Sofwave, Thermage, XERF, Exilis) is named for Clinique Face MD (aggregate 5/5 Top-5 mention in `seo-gap-analysis.md` does not name a specific platform; Morpheus8 is RF microneedling). | Checked across `research/clinics-candidates.json`, dossiers, `research/market-top10-treatments-women.md`, `research/seo-gap-analysis.md` |
| `laser-skin-resurfacing` | **mapped** | `"CoolPeel CO₂"` and `"[Clinique Face MD]: CoolPeel fractional CO2 $800 (face) / $950 (face+neck), full ablative CO2 $2,970 (full face)"` | `research/clinics-candidates.json` (`devices`); `research/market-top10-treatments-women.md` L111 |
| `non-surgical-body-contouring` | **mapped** | `"[Clinique Face MD](https://cliniquefacemd.com/prices/) (Emsculpt Neo): $850–$1,000/session"` | `research/market-top10-treatments-women.md` L125 |
| `collagen-biostimulators` | **mapped** | `"Hyaluronic acid gels, calcium hydroxylapatite, and poly-L-lactic acid fillers"` and `"[Clinique Face MD]: $950 per PLLA vial / CaHA syringe"` | `research/clinics-injectables-neuromodulators.md` L67; `research/market-top10-treatments-women.md` L138 |
| `medical-microneedling` | **mapped** | `"Standard medical microneedling: ... [Clinique Face MD](https://cliniquefacemd.com/prices/): $450 (NCTF booster), $600 (+exosomes)"` | `research/market-top10-treatments-women.md` L168 |

### 3. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"Juvéderm, Restylane ... Dermal fillers from $600"` | `research/clinics-candidates.json` (`devices`, `pricing_notes`); `research/clinics-injectables-neuromodulators.md` L107, L114 |
| `non-surgical-skin-tightening` | **mapped** | `"[Victoria Park Medispa](https://vicpark.com/) (Ultherapy): from $1,275 upper face, $2,475 lower face, $3,175 full face"` and `"Ultherapy PRIME, Sofwave"` | `research/market-top10-treatments-women.md` L82; `research/seo-gap-analysis.md` L60 |
| `laser-skin-resurfacing` | **mapped** | `"itemized device names (BBL HERO, Halo, Moxi, Ultherapy PRIME, Sofwave, CoolSculpting Elite, Emsculpt Neo)"` | `research/seo-gap-analysis.md` L60 |
| `non-surgical-body-contouring` | **mapped** | `"itemized device names (BBL HERO, Halo, Moxi, Ultherapy PRIME, Sofwave, CoolSculpting Elite, Emsculpt Neo)"` | `research/seo-gap-analysis.md` L60 |
| `collagen-biostimulators` | **mapped** | `"Calcium hydroxylapatite (CaHA), Poly-L-lactic acid (PLLA-SCA), and HArmonyCa hybrid filler"` | `research/clinics-candidates.json` (`devices`); `research/clinics-injectables-neuromodulators.md` L107 |
| `medical-microneedling` | **not mapped** | Only RF microneedling platforms (Morpheus8, Sylfirm X™, Potenza™, Infini™) are explicitly named for Victoria Park; no standalone non-RF mechanical microneedling device/product is named in `research/`. | `research/clinics-candidates.json` (`devices`); `research/clinics-rf-microneedling.md` L101–L106 |

### 4. Dermapure Montreal — Westmount (formerly MunkMD) (`dermapure-montreal-westmount`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"Hyaluronic acid dermal fillers (cheeks, chin, jawline, facial fillers at /westmount/dermal-fillers...)"` | `research/clinics-candidates.json` (`devices`); `research/clinics-injectables-neuromodulators.md` L142 |
| `non-surgical-skin-tightening` | **not mapped** | No transcutaneous ultrasound/HIFU or non-invasive RF skin tightening platform is named for the Westmount clinic (and `seo-gap-analysis.md` L65 notes equipment varies across branches). | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `laser-skin-resurfacing` | **mapped** | `"Clear + Brilliant & Perméa, CO₂ laser (https://www.dermapure.com/clinics/montreal/westmount...)"` | `research/clinics-candidates.json` (`devices`); `research/clinics-laser-hair-removal.md` L153 |
| `non-surgical-body-contouring` | **not mapped** | No non-surgical fat reduction or body contouring modality/device named for Dermapure Westmount. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `collagen-biostimulators` | **mapped** | `"poly-L-lactic acid injections (https://www.dermapure.com/clinics/montreal/westmount, accessed 2026-12-31)"` | `research/clinics-candidates.json` (`devices`); `research/clinics-injectables-neuromodulators.md` L142 |
| `medical-microneedling` | **not mapped** | Only Morpheus8 fractional RF microneedling (`rf-microneedling`) is evidenced at Westmount; no standalone mechanical microneedling named. | `research/clinics-candidates.json` (`devices`); `research/clinics-rf-microneedling.md` L137 |

### 5. Station L Médispa (`station-l-medispa`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"Dermal Fillers ... Dermal fillers from $400 (https://www.stationlmtl.com/medispa-treatments/dermal-fillers)"` | `research/clinics-candidates.json` (`devices`, `pricing_notes`); `research/clinics-injectables-neuromodulators.md` L177, L184 |
| `non-surgical-skin-tightening` | **not mapped** | No transcutaneous ultrasound/RF skin tightening platform named (J-Plasma/Renuvion in `clinics-laser-hair-removal.md` L191 is minimally invasive subdermal/surgical plasma, not transcutaneous non-surgical tightening). | `research/clinics-laser-hair-removal.md` L191; `research/clinics-candidates.json` |
| `laser-skin-resurfacing` | **mapped** | `"Sciton HALO™, Sciton ProFractional™, Fraxel®, Clear + Brilliant®"` and `"[Station L] Halo hybrid fractional: $1,250–$1,600+"` | `research/clinics-candidates.json` (`devices`); `research/clinics-laser-hair-removal.md` L191; `research/market-top10-treatments-women.md` L111 |
| `non-surgical-body-contouring` | **mapped** | `"Dermal Fillers & Biostimulators: Dermal fillers ..., Sculptra® collagen stimulator, NCTF® skin booster, Belkyra, PRF therapy"` | `research/clinics-injectables-neuromodulators.md` L177 |
| `collagen-biostimulators` | **mapped** | `"Sculptra®"` (`"Sculptra® collagen stimulator"`) | `research/clinics-candidates.json` (`devices`); `research/clinics-injectables-neuromodulators.md` L177 |
| `medical-microneedling` | **not mapped** | Only Sylfirm X™ bipolar RF microneedling (`rf-microneedling`) is evidenced; no standalone non-RF mechanical microneedling named. | `research/clinics-candidates.json` (`devices`); `research/clinics-rf-microneedling.md` L169 |

### 6. SKN MD — Montréal (`skn-md-montreal`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"Reversible hyaluronic acid dermal fillers ... HA Dermal fillers from $550/syringe"` | `research/clinics-candidates.json` (`devices`, `pricing_notes`); `research/clinics-injectables-neuromodulators.md` L212, L220 |
| `non-surgical-skin-tightening` | **mapped** | `"needle-free XERF RF skin tightening"` and `"[SKN MD] (XERF RF): $450 double chin, $750 lower face or neck, $1,200 full face, $1,550 face+neck"` | `research/clinics-candidates.json` (`devices`); `research/market-top10-treatments-women.md` L82 |
| `laser-skin-resurfacing` | **not mapped** | No laser skin resurfacing device or service evidenced (`market-top5-clinics.md` L58 confirms narrow non-laser service menu). | `research/clinics-candidates.json`; `research/market-top5-clinics.md` L58 |
| `non-surgical-body-contouring` | **mapped** | `"[SKN MD](https://sknmd.ca/tarifs/) (fat-dissolving injections): $450/session (4 for $1,650)"` and `"deoxycholic acid"` service hub | `research/market-top10-treatments-women.md` L125; `research/market-top5-clinics.md` L58 |
| `collagen-biostimulators` | **mapped** | `"Sculptra®, Radiesse®"` and `"[SKN MD] (Sculptra / Radiesse): $700 (1 vial), $1,350 (2 vials), $2,600 (4 vials)"` | `research/clinics-candidates.json` (`devices`); `research/market-top10-treatments-women.md` L138 |
| `medical-microneedling` | **mapped** | `"Non-RF medical microneedling (https://sknmd.ca/medical-microneedling-montreal/, /tarifs/)"` and `"[SKN MD]: $250 (1 session), $675 (3 sessions), $550 (+PRP)"` | `research/clinics-candidates.json` (`devices`); `research/market-top10-treatments-women.md` L168; `research/coverage.md` L70 |

### 7. Elle Clinique Esthétique Montréal (`elle-clinique-esthetique`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"Cosmetic injections, dermal fillers, biostimulators, PRP, and Beauty Booster V2 Injector with Teoxane Redensity mesotherapy are listed across https://elle.clinic/procedure/cosmetic-injections/"` | `research/clinics-injectables-neuromodulators.md` L253; `research/clinics-candidates.json` (`devices`) |
| `non-surgical-skin-tightening` | **mapped** | `"InMode Forma"` and `"[Elle Clinic Montreal](https://elle.clinic/) (Thermage FLX): $1,800–$3,450"` | `research/clinics-candidates.json` (`devices`); `research/market-top10-treatments-women.md` L82 |
| `laser-skin-resurfacing` | **not mapped** | No fractional non-ablative or ablative resurfacing laser (Fraxel, Halo, Clear+Brilliant, CO2, Er:YAG, ResurFX) is explicitly named (PicoWay/PicoSure are picosecond pigment lasers, Vbeam is pulsed-dye vascular, M22 is documented as IPL/modular without naming ResurFX). | `research/clinics-candidates.json` (`devices`); `research/clinics-bbl-ipl-photofacial.md` L175 |
| `non-surgical-body-contouring` | **not mapped** | No non-surgical fat reduction or body contouring modality (CoolSculpting, Emsculpt, Belkyra, truSculpt) named (Morpheus8 Body is RF microneedling). | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `collagen-biostimulators` | **mapped** | `"Cosmetic injections, dermal fillers, biostimulators, PRP ... are listed across https://elle.clinic/procedure/cosmetic-injections/"` | `research/clinics-injectables-neuromodulators.md` L253 |
| `medical-microneedling` | **not mapped** | Only InMode Morpheus8 fractional RF microneedling (`rf-microneedling`) is evidenced; no standalone mechanical microneedling named. | `research/clinics-candidates.json` (`devices`); `research/clinics-rf-microneedling.md` L206 |

### 8. Dr. Arie Benchetrit — Cosmedica (`dr-arie-benchetrit-cosmedica`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"JUVÉDERM®, Restylane® (noted as reversible HA fillers)"` | `research/clinics-candidates.json` (`devices`); `research/clinics-injectables-neuromodulators.md` L288 |
| `non-surgical-skin-tightening` | **mapped** | `"Other named devices on clinic site: ... Fraxel, Thermage, Ultherapy at https://www.plasticsurgerymontreal.com/, accessed 2026-12-31"` | `research/clinics-laser-hair-removal.md` L271, L287 |
| `laser-skin-resurfacing` | **mapped** | `"Other named devices on clinic site: ... Fraxel, Thermage, Ultherapy at https://www.plasticsurgerymontreal.com/, accessed 2026-12-31"` | `research/clinics-laser-hair-removal.md` L271, L287 |
| `non-surgical-body-contouring` | **not mapped** | No non-surgical fat reduction or body contouring device or injectable named in `research/`. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `collagen-biostimulators` | **mapped** | `"Sculptra® (PLLA), Radiesse® (CaHA)"` | `research/clinics-candidates.json` (`devices`); `research/clinics-injectables-neuromodulators.md` L288 |
| `medical-microneedling` | **not mapped** | Only InMode Morpheus8 fractional RF microneedling (`rf-microneedling`) is evidenced; no standalone mechanical microneedling named. | `research/clinics-candidates.json` (`devices`); `research/clinics-rf-microneedling.md` L241 |

### 9. Belle Clinique Esthétique (`belle-clinique-esthetique`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **not mapped** | Only `"Skinboosters: Restylane® Skinboosters and Redensity I hyaluronic-acid micro-injections"` are evidenced; volumetric dermal fillers / lip augmentation are not documented — omitted per conservative mapping rule. | `research/clinics-candidates.json` (`devices`); `research/clinics-injectables-neuromodulators.md` L323 |
| `non-surgical-skin-tightening` | **mapped** | `"PicoWay®, Thermage®, Ultherapy®, TempSure® (https://belleclinic.ca/en/picoway/, /thermage/, /ultherapy/, /tempsure/, accessed 2026-12-31)"` | `research/clinics-candidates.json` (`devices`); `research/clinics-laser-hair-removal.md` L309 |
| `laser-skin-resurfacing` | **not mapped** | Only PicoWay® (picosecond pigment/toning laser) and GentleMax Pro® (LHR) are named; no fractional non-ablative or ablative resurfacing laser evidenced. | `research/clinics-candidates.json` (`devices`); `research/clinics-laser-hair-removal.md` L309 |
| `non-surgical-body-contouring` | **not mapped** | No non-surgical fat reduction or body contouring modality/device named in `research/`. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `collagen-biostimulators` | **not mapped** | No PLLA/CaHA collagen biostimulator (Sculptra, Radiesse, HArmonyCa) named in `research/`. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `medical-microneedling` | **not mapped** | No mechanical medical microneedling device/service named in `research/`. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |

### 10. ML Aesthetic Clinic (`ml-aesthetic-clinic`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **not mapped** | No dermal fillers evidenced; clinic lists Cutera Nd:YAG LHR, HydraFacial MD, and ME LINE / Mandelic peels only. | `research/clinics-candidates.json`; `research/clinics-laser-hair-removal.md` L345 |
| `non-surgical-skin-tightening` | **not mapped** | No non-surgical ultrasound/RF skin tightening platform evidenced. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `laser-skin-resurfacing` | **not mapped** | No laser skin resurfacing device evidenced (HydraFacial MD and ME LINE/Mandelic peels map to `medical-facials-peels`). | `research/clinics-medical-facials-peels.md` L354, L365 |
| `non-surgical-body-contouring` | **not mapped** | No non-surgical fat reduction or body contouring modality evidenced. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `collagen-biostimulators` | **not mapped** | No collagen biostimulator injectables evidenced. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `medical-microneedling` | **not mapped** | No mechanical medical microneedling evidenced. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |

### 11. Illuminate Laser Clinic (`illuminate-laser-clinic`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **not mapped** | `"Private single-modality laser hair removal studio ... exclusively operating the triple-wavelength Alma Soprano ICE Platinum"` | `research/clinics-candidates.json` (`summary`, `devices`) |
| `non-surgical-skin-tightening` | **not mapped** | Sole platform is Alma Soprano ICE Platinum for laser hair removal; no tightening modality evidenced. | `research/clinics-candidates.json` (`devices`) |
| `laser-skin-resurfacing` | **not mapped** | Sole platform is Alma Soprano ICE Platinum for laser hair removal; no laser resurfacing evidenced. | `research/clinics-candidates.json` (`devices`) |
| `non-surgical-body-contouring` | **not mapped** | Sole platform is Alma Soprano ICE Platinum for laser hair removal; no body contouring evidenced. | `research/clinics-candidates.json` (`devices`) |
| `collagen-biostimulators` | **not mapped** | Sole platform is Alma Soprano ICE Platinum for laser hair removal; no biostimulators evidenced. | `research/clinics-candidates.json` (`devices`) |
| `medical-microneedling` | **not mapped** | Sole platform is Alma Soprano ICE Platinum for laser hair removal; no microneedling evidenced. | `research/clinics-candidates.json` (`devices`) |

### 12. Centre Esthétique Montréal (`centre-esthetique-montreal`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"HA dermal/lip fillers ... Lip/dermal fillers $395 (½ syr), $550 (¾ syr), $675 (full syr)"` | `research/clinics-candidates.json` (`devices`, `pricing_notes`); `research/clinics-injectables-neuromodulators.md` L357, L364 |
| `non-surgical-skin-tightening` | **not mapped** | No transcutaneous ultrasound/HIFU or non-invasive RF tightening platform named in `research/`. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `laser-skin-resurfacing` | **not mapped** | Only Candela GentleMax Pro (LHR + 755nm Alexandrite laser pigmentation) is named; no fractional/ablative resurfacing laser evidenced. | `research/clinics-candidates.json` (`devices`, `skin_tone_notes`) |
| `non-surgical-body-contouring` | **not mapped** | No non-surgical fat reduction or body contouring modality named in `research/`. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `collagen-biostimulators` | **mapped** | `"collagen biostimulators"` and `"Collagen Biostimulation: $800 (1-vial maintenance); $1,600 (Package of 3)"` | `research/clinics-candidates.json` (`devices`); `research/clinics-injectables-neuromodulators.md` L357, L365 |
| `medical-microneedling` | **mapped** | `"e-Derma Stamp / Twist mechanical microneedling (non-RF; excluded from rf-microneedling launch category; https://www.centreesthetiquemontreal.ca/services/microneedling)"` | `research/clinics-candidates.json` (`devices`); `research/clinics-rf-microneedling.md` L5; `research/coverage.md` L70 |

### 13. Aime-toi (M-TOI) (`aime-toi-m-toi`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **not mapped** | Aesthetic salon operating InMode Triton LHR and InMode Lumecca IPL only; no injectables/fillers evidenced. | `research/clinics-candidates.json` (`summary`, `devices`) |
| `non-surgical-skin-tightening` | **not mapped** | Only InMode Triton LHR and InMode Lumecca IPL evidenced; no skin tightening platform named. | `research/clinics-candidates.json` (`devices`) |
| `laser-skin-resurfacing` | **not mapped** | Only InMode Triton LHR and InMode Lumecca IPL evidenced; no laser resurfacing platform named. | `research/clinics-candidates.json` (`devices`) |
| `non-surgical-body-contouring` | **not mapped** | Only InMode Triton LHR and InMode Lumecca IPL evidenced; no body contouring modality named. | `research/clinics-candidates.json` (`devices`) |
| `collagen-biostimulators` | **not mapped** | Aesthetic salon with no injectable modalities evidenced. | `research/clinics-candidates.json` (`devices`, `credentials`) |
| `medical-microneedling` | **not mapped** | Only InMode Triton LHR and InMode Lumecca IPL evidenced; no microneedling named. | `research/clinics-candidates.json` (`devices`) |

### 14. Mediluxe (`mediluxe-montreal`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"Facial dermal fillers $600 + tx / syringe (https://www.mediluxe.ca/services/agents-de-comblement)"` | `research/clinics-candidates.json` (`devices`, `pricing_notes`); `research/clinics-injectables-neuromodulators.md` L392, L400 |
| `non-surgical-skin-tightening` | **not mapped** | Elite iQ 5D laser lifting, APTOS threads, EnerJet 2.0, and RF microneedling are named, but no transcutaneous ultrasound/HIFU or non-invasive RF tightening platform (Ultherapy, Sofwave, Thermage, XERF, Exilis) is evidenced — omitted per conservative mapping rule. | `research/clinics-candidates.json` (`devices`); `research/clinics-laser-hair-removal.md` L507 |
| `laser-skin-resurfacing` | **mapped** | `"Other named platforms: ... EnerJet 2.0, CoolSculpting, EMSCULPT, CO₂ laser"` | `research/clinics-laser-hair-removal.md` L507 |
| `non-surgical-body-contouring` | **mapped** | `"CoolSculpting, EMSCULPT"` and `"deoxycholic acid"` | `research/clinics-laser-hair-removal.md` L507; `research/clinics-injectables-neuromodulators.md` L392 |
| `collagen-biostimulators` | **mapped** | `"collagen biostimulators (https://www.mediluxe.ca/services/biostimulateurs)"` | `research/clinics-candidates.json` (`devices`, `consumables_protocols`); `research/clinics-injectables-neuromodulators.md` L392 |
| `medical-microneedling` | **not mapped** | Only RF microneedling (`/services/microneedling-rf`) is evidenced (`rf-microneedling`); no standalone mechanical medical microneedling named. | `research/clinics-candidates.json` (`devices`, `pricing_notes`) |

### 15. Clinique NovoMédic (`clinique-novomedic`)

| New Service | Decision | One-Line Evidence Quote / Rationale | Research Source |
| :--- | :--- | :--- | :--- |
| `dermal-fillers` | **mapped** | `"6 Health Canada–licensed fillers/biostimulators: Juvéderm®, Restylane®, Teosyal®, Amalian®, Sculptra®, Radiesse® ... HA dermal fillers (face) $500 (0.5 ml), $850 (1 ml), $1,600 (2 ml)"` | `research/clinics-candidates.json` (`devices`, `pricing_notes`); `research/clinics-injectables-neuromodulators.md` L429, L440 |
| `non-surgical-skin-tightening` | **not mapped** | No transcutaneous ultrasound/HIFU or non-invasive RF tightening platform named in `research/`. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `laser-skin-resurfacing` | **not mapped** | No fractional or ablative laser resurfacing platform named in `research/`. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
| `non-surgical-body-contouring` | **mapped** | `"Other named products: ... truSculpt® iD; EMSCULPT®, accessed 2026-12-31"` | `research/clinics-laser-hair-removal.md` L545 |
| `collagen-biostimulators` | **mapped** | `"Sculptra®, Radiesse®"` and `"Sculptra® / Radiesse®: Price confirmed in writing at consultation"` | `research/clinics-candidates.json` (`devices`, `pricing_notes`); `research/clinics-injectables-neuromodulators.md` L429, L441 |
| `medical-microneedling` | **not mapped** | No mechanical medical microneedling device or service evidenced in `research/`. | Checked across `research/clinics-candidates.json` and all `research/*.md` dossiers |
