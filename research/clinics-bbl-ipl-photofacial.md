# Montreal Verified Clinic Dossiers — BBL / IPL Photofacial (`bbl-ipl-photofacial`)

**Access date:** 2026-12-31 (America/Toronto)  
**Scope:** Real Montreal, QC (Island of Montreal) clinics offering BroadBand Light (BBL) or Intense Pulsed Light (IPL) photofacial / photorejuvenation treatments, verified strictly from primary official clinic websites.  
**Modality boundary notes:**
- **Dermapure Montreal — Westmount** is excluded from this dossier because `/clinics/montreal/westmount/ipl` and `/clinics/montreal/westmount/bbl` returned HTTP 404 on 2026-12-31 (note that Dermapure lists IPL at Montreal-level and Old Montreal pages such as `https://www.dermapure.com/clinics/montreal/old/ipl`).
- **Centre Esthétique Montréal** is excluded from this dossier because its pigmentation service (`https://www.centreesthetiquemontreal.ca/services/laser-pigmentation`) uses 755nm Alexandrite and 1064nm Nd:YAG lasers rather than BBL/IPL.
**Registry note (applies to all clinics below):** Automated lookup on the CMQ Bottin des médecins (`https://www.cmq.org/fr/bottin-des-medecins`) encountered a CAPTCHA gate, and the OIIQ portal (`https://www.oiiq.org/verifier-le-droit-d-exercice`) redirects to an interactive web application. Active licence status is marked **unverified** pending manual CMQ/OIIQ checks by Muse, and `provider_credentials` is scored `null`. Reviews, star ratings, and review counts are excluded entirely.

**Clinics covered in this dossier (8):**
1. PEAU Esthétique Médicale (`peau-esthetique-medicale`)
2. Clinique Face MD (`clinique-face-md`)
3. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)
4. Station L Médispa (`station-l-medispa`)
5. Elle Clinique Esthétique Montréal (`elle-clinique-esthetique`)
6. Dr. Arie Benchetrit — Cosmedica (`dr-arie-benchetrit-cosmedica`)
7. Aime-toi (M-TOI) (`aime-toi-m-toi`)
8. Mediluxe (`mediluxe-montreal`)

---

## 1. PEAU Esthétique Médicale (`peau-esthetique-medicale`)

- **Neighbourhood & Address (VERIFIED):** Shaughnessy Village / Côte-des-Neiges — 3550 Côte-des-Neiges Rd, Suite 540, Montreal, QC H3H 1V4; secondary location at Complexe Pointe-Claire, Pointe-Claire, QC H9R 5M9. Source: https://www.peaumontreal.com/contact/ (accessed 2026-12-31).
- **Official Website:** https://www.peaumontreal.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). English (https://www.peaumontreal.com/) and French (https://www.peaumontreal.com/accueil/?lang=fr) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (BBL / IPL Photofacial):**
  - **Sciton BroadBand Light (BBL®) HERO™** with IN-MOTION technique and upgraded cooling ("4 times faster speed, 3x peak power, 2x stronger cooling"): Explicitly named on https://www.peaumontreal.com/photorejuvenation-bbl-hero/ (accessed 2026-12-31). Chemical peels page also notes same-day combination of peels with BroadBand Light™ or Laser Genesis (https://www.peaumontreal.com/chemical-peels/, accessed 2026-12-31).
- **Credentials:**
  - **Medical Director (site-published):** Dr. Manish Khanna, MD, FRCPC — Founder & Medical Director; dermatologist, Director of Dermatology-Oncology & Director of Dermatologic Surgery at McGill University / MUHC. Source: https://www.peaumontreal.com/dr-khanna/ (accessed 2026-12-31).
  - **Operators (site-published):** Specific operator role performing BBL HERO™ (dermatologist vs. nurse vs. technician) is not specified on https://www.peaumontreal.com/photorejuvenation-bbl-hero/.
  - **Registry check:** CMQ active licence status for Dr. Manish Khanna **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - BBL® HERO™ photorejuvenation: **"Starts at $400"** (CAD; full-face vs. neck/chest/body and package rates not published). Source: https://www.peaumontreal.com/photorejuvenation-bbl-hero/ (accessed 2026-12-31).
  - Consultation fee for BBL: Not published on `/photorejuvenation-bbl-hero/`.
- **Skin-Tone / Fitzpatrick Notes:**
  - `/photorejuvenation-bbl-hero/` does NOT publish Fitzpatrick skin-type restrictions (e.g., Fitzpatrick V–VI contraindication), recent-tan exclusions, or melasma screening warnings. Source: https://www.peaumontreal.com/photorejuvenation-bbl-hero/ (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `false` (no primary-sourced Fitzpatrick IV–VI protocols or melasma/BBL safety boundaries published on the clinic website).
- **Consultation, Protocol & Follow-Up Notes:**
  - Notes BBL HERO™ "2x stronger cooling = more powerful yet more comfortable and safe", no downtime, and results in 1–2 days; consultation scheduled by phone (514-989-7328). Source: https://www.peaumontreal.com/photorejuvenation-bbl-hero/ (accessed 2026-12-31).
  - Multi-filter protocol specifics, test pulses, SPF prep/aftercare, and follow-up windows are not published.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `null` — Verifiably deploys flagship Sciton BBL® HERO™ (and INTRAcel™), but clinic-wide score remains `null` because the laser hair removal platform is unnamed.
  - `provider_credentials`: `null` — Dermatology-led by Dr. Manish Khanna (MD, FRCPC), pending CMQ active licence verification and operator role disclosure.
  - `technique_protocol`: `null` — Notes BBL HERO cooling and same-day peel pairing, but lacks published melasma screening, test-pulse, sun-avoidance, and post-care protocols.
  - `skin_tone_safety`: `null` — Missing explicit Fitzpatrick restrictions and melasma contraindications for BBL HERO™.
  - `price_transparency`: `55` — Publishes starting price for BBL HERO ($400) and most services, lacking zone/package schedules and consultation fees.
  - `consultation_followup`: `50` — Emphasizes unhurried physician consultations, lacking BBL consultation fee and follow-up schedule disclosures.
- **Missing Evidence:**
  - Explicit Fitzpatrick skin-tone restrictions, melasma screening, and recent-sun/tan contraindications for BBL HERO™.
  - Per-area and package BBL pricing, consultation fee, operator credentials, and CMQ active verification for Dr. Manish Khanna.

---

## 2. Clinique Face MD (`clinique-face-md`)

- **Neighbourhood & Address (VERIFIED):** Saint-Henri — 3451 Saint-Jacques Street, Montréal, QC H4C 1H2. Sources: https://cliniquefacemd.com/ and https://cliniquefacemd.com/hours-directions/ (accessed 2026-12-31).
- **Official Website:** https://cliniquefacemd.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). English (https://cliniquefacemd.com/broadband-light-montreal/) and French (https://cliniquefacemd.com/fr/broadband-light-montreal/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (BBL / IPL Photofacial):**
  - **Sciton BBL (BroadBand Light):** Explicitly named on https://cliniquefacemd.com/broadband-light-montreal/ (accessed 2026-12-31): *"We use the Sciton BBL device. It is an IPL (intense pulsed light) device used for many skin concerns."* Notes interchangeable filters targeting brown pigment, redness, or both, and ~30-minute sessions (typical series of 2–4).
- **Credentials:**
  - **Medical Supervision / Physicians (site-published):** Dr. Sami Moubayed, Dr. Emily Deane, Dr. Frédérick Laliberté (ORL–head & neck / facial plastic surgeons); Dr. Marie-Laure Desroches, Dr. Elisabeth Guay, Dr. Nagi El Sabbagh (GPs in aesthetic medicine). Source: https://cliniquefacemd.com/ (accessed 2026-12-31).
  - **Operators (site-published):** Performed by experienced trained technicians under physician supervision. Source: https://cliniquefacemd.com/broadband-light-montreal/ (accessed 2026-12-31).
  - **Registry check:** CMQ/OIIQ active licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Complete CAD BBL price schedule (taxes extra; written quote confirmed after consultation) on https://cliniquefacemd.com/broadband-light-montreal/ and https://cliniquefacemd.com/laser-skin-care-prices-montreal/ (accessed 2026-12-31):
    - **Cheeks:** **$288**
    - **Cheeks and nose:** **$318**
    - **Full face:** **$465**
    - **Chest:** **$528**
    - **Face and neck:** **$650**
    - **Face, neck and chest:** **$835**
  - Consultation fees: 30-min discovery call **free**; Technician consultation **$75**; Surgeon consultation **$195**. Source: https://cliniquefacemd.com/laser-skin-care-prices-montreal/ (accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - Exemplary transparent contraindications on https://cliniquefacemd.com/broadband-light-montreal/ (accessed 2026-12-31):
    - **Melasma exclusion:** **"Laser and light treatments are not appropriate for melasma, as the light energy can make symptoms worse."** (Links to a dedicated melasma treatment page.)
    - **Very dark skin exclusion:** **"BBL suits many skin types and tones, but people with very dark skin tones may not be ideal candidates for this treatment, as hyperpigmentation can occur."**
    - **Tanning / UV protocol:** **"BBL is best done on skin that is not tanned. Recent sun exposure or self-tanner increases the risk of burns and pigment changes, so many patients schedule their series in fall and winter and use daily sunscreen afterward."**
  - **`fitzpatrick_iv_vi_ready`:** `true` (honestly redirects very dark skin tones and melasma away from BBL while offering Fitzpatrick I–VI diode LHR and Fitzpatrick IV–V Morpheus8 PIH protocols).
- **Consultation, Protocol & Follow-Up Notes:**
  - ~30-minute sessions, 2–4 session typical series, customizable pigment/vascular cutoff filters, seasonal fall/winter scheduling recommendation, daily SPF aftercare, and written quotes after consultation. Source: https://cliniquefacemd.com/broadband-light-montreal/ (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `80` — Verifiably deploys Sciton BBL (with multi-filter pigment/vascular capability), Morpheus8, HydraFacial, Vbeam, VECTRA 3D (unnamed LHR diode model).
  - `provider_credentials`: `null` — Names 6 physicians supervising trained technicians/nurses, pending CMQ/OIIQ registry verification.
  - `technique_protocol`: `88` — Strong clinic-wide protocols including multi-filter BBL targeting, melasma/tanning screening, LHR patch testing, Morpheus8 PIH prophylaxis, hyaluronidase, and ultrasound-guided injections.
  - `skin_tone_safety`: `85` — Explicitly excludes melasma and very dark skin tones from BBL while offering safer alternatives (and clear Fitzpatrick protocols across LHR/Morpheus8/peels).
  - `price_transparency`: `92` — Complete per-area CAD BBL pricing ($288–$835) plus full clinic-wide price tables and consultation fee disclosures.
  - `consultation_followup`: `85` — Free 30-min discovery call, written quotes, seasonal planning, and structured follow-up policies.
- **Missing Evidence:**
  - Specific Sciton BBL generation (classic BBL vs. BBL HERO / HEROic) and exact test-pulse policy on borderline Fitzpatrick IV skin.
  - Active CMQ/OIIQ licence checks for named physicians and nursing staff.

---

## 3. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)

- **Neighbourhood & Address (VERIFIED):** Multiple Island of Montreal locations — Westmount (376 Victoria Avenue #400), Downtown Montreal (2105 rue de la Montagne), Old Montreal (781 rue William, suite 500), plus Montreal East, Mount Royal, and Pointe-Claire. Sources: https://vicpark.com/clinics/ and https://vicpark.com/about/victoria-park/ (accessed 2026-12-31).
- **Official Website:** https://vicpark.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). English (https://vicpark.com/) and French (https://vicpark.com/fr/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (BBL / IPL Photofacial):**
  - **Sciton BBL HERO®** (Photorejuvenation with BBL HERO® for face, neck, chest, arms, back, legs), **Forever Young BBL™** (anti-aging maintenance program, 3–4 session protocol), and **Forever Clear BBL™** (acne therapy): Explicitly named across https://vicpark.com/treatment/body-treatments/photorejuvenation-bbl-hero/ and https://vicpark.com/treatment/lasers/skin-rejuvenation-forever-young-bbl/ (accessed 2026-12-31).
- **Credentials:**
  - **Medical Team (site-published):** Board-certified plastic surgeons and dermatologists supported by registered nurses and trained technicians; dermatology services available at Montreal branches (Westmount, Downtown Montreal, etc.). Sources: https://vicpark.com/about/victoria-park/ and https://vicpark.com/montreal/private-dermatology/ (accessed 2026-12-31).
  - **Registry check:** Branch-specific Montreal medical directors and CMQ/OIIQ active licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - **Photorejuvenation with BBL HERO®:** **"Starts at $510. Packages available for additional savings."** (CAD). Source: https://vicpark.com/treatment/body-treatments/photorejuvenation-bbl-hero/ (accessed 2026-12-31).
  - **Forever Young BBL™ Full-Face Package (4 treatments + 1 complimentary medical-grade facial):** **"starting at $1,685 ($421 per treatment)"** (CAD). Source: https://vicpark.com/treatment/lasers/skin-rejuvenation-forever-young-bbl/ (accessed 2026-12-31).
  - Consultation policy: Doctor consultations are separate and not deducted; FAQ notes pro-rata refund policy if a package is not completed (https://vicpark.com/customer-service/faq/, accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - Explicit **melasma exclusion** on BOTH BBL pages:
    - *"However, BBL HERO® is not suitable for melasma. Alternative treatments may be recommended depending on your skin type and concerns."* (https://vicpark.com/treatment/body-treatments/photorejuvenation-bbl-hero/, accessed 2026-12-31).
    - *"Unfortunately, melasma cannot be treated with BBL."* (https://vicpark.com/treatment/lasers/skin-rejuvenation-forever-young-bbl/, accessed 2026-12-31).
  - Explicitly postpones treatment for **photosensitizing medications, recent sunburn, or heavily tanned skin** (https://vicpark.com/treatment/body-treatments/photorejuvenation-bbl-hero/ and https://vicpark.com/customer-service/faq/, accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (transparently excludes melasma and tanned skin from BBL HERO while offering Fitzpatrick-appropriate alternatives: Nd:YAG LHR, insulated-needle RF, and mandelic/TCA peels for melasma).
- **Consultation, Protocol & Follow-Up Notes:**
  - Mandatory consultation prior to laser/light treatments; explains selective photothermolysis targeting melanin and oxyhemoglobin; cites peer-reviewed Forever Young BBL literature (Bitter & Pozner 2013); explicit free adverse-reaction follow-up appointment with immediate provider contact via 514-488-8668. Sources: `/treatment/body-treatments/photorejuvenation-bbl-hero/`, `/customer-service/faq/` (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `85` — Deploys current-generation Sciton BBL HERO® / Forever Young BBL™ / Forever Clear BBL™ alongside flagship LHR, RF, and facial devices.
  - `provider_credentials`: `null` — Multidisciplinary network with dermatologists/plastic surgeons/RNs, pending branch-level Montreal medical director identification and CMQ/OIIQ licence checks.
  - `technique_protocol`: `82` — Mandatory pre-laser consultation, tan/photosensitizer postponement, selective melanin/oxyhemoglobin targeting, and explicit free adverse-reaction follow-up.
  - `skin_tone_safety`: `82` — Explicit melasma exclusion on both BBL pages plus safer clinic-wide alternatives (mandelic peels, insulated RF, Nd:YAG LHR).
  - `price_transparency`: `82` — Publishes single-session BBL HERO starting price ($510) and 4-session Forever Young BBL package ($1,685 / $421 per session + facial) plus pro-rata package refund policy.
  - `consultation_followup`: `85` — Mandatory pre-treatment assessment and explicit free adverse-reaction follow-up with immediate provider callback.
- **Missing Evidence:**
  - Explicit Fitzpatrick V–VI warning wording on the BBL HERO® page (melasma and heavily tanned skin are explicitly excluded, but Fitzpatrick V–VI numbering is not explicitly stated on the BBL page).
  - Confirmation of which exact Montreal locations have BBL HERO® on-site and active CMQ/OIIQ verification for branch physicians.

---

## 4. Station L Médispa (`station-l-medispa`)

- **Neighbourhood & Address (VERIFIED):** Westmount — 1304 Greene Ave., Westmount, QC H3Z 2B1. Sources: https://www.stationlmtl.com/ and https://www.stationlmtl.com/en/about-us (accessed 2026-12-31).
- **Official Website:** https://www.stationlmtl.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["FR", "EN"]` (`bilingual: true`). French (https://www.stationlmtl.com/traitements-medispa/bbl-forever-clear) and English (https://www.stationlmtl.com/medispa-treatments/bbl-forever-clear-tm) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal` *(BBL hair removal)*, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (BBL / IPL Photofacial):**
  - **Sciton BBL Forever Clear™** (three-phase BroadBand Light protocol: blue light for acne bacteria, yellow light for inflammation/redness, infrared light for collagen/healing): Explicitly named on https://www.stationlmtl.com/medispa-treatments/bbl-forever-clear-tm (accessed 2026-12-31). *(Scope note: Station L's published BBL photofacial page specifically documents BBL Forever Clear™ for acne/redness/clarity; it does not publish a separate BBL HERO™ pigment/photorejuvenation page as of 2026-12-31.)*
- **Credentials:**
  - **Physicians (site-published):** Dr. Ali Izadpanah (MD, FRCSC plastic surgeon), Dr. Arash Izadpanah (MD, FRCSC plastic surgeon specializing in laser techniques), Dr. Sandra Davar (MD, FRCPC board-certified dermatologist), Dr. Céline Zelhof (MD, FRCSC plastic surgeon), plus specialized nurses. Source: https://www.stationlmtl.com/en/about-us (accessed 2026-12-31).
  - **Registry check:** CMQ/OIIQ active licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - **BBL Forever Clear™:** **"Starting from $300. Packages available for face and body areas."** (CAD). Source: https://www.stationlmtl.com/medispa-treatments/bbl-forever-clear-tm (accessed 2026-12-31).
  - Consultation fee policy: Not published.
- **Skin-Tone / Fitzpatrick Notes:**
  - `/medispa-treatments/bbl-forever-clear-tm` does NOT publish Fitzpatrick I–VI limits, melasma warnings, or recent-tan contraindications.
  - **`fitzpatrick_iv_vi_ready`:** `true` *(clinic-wide status reflects Sylfirm X™ RF microneedling for melasma/pigmentation, NOT BBL Forever Clear™ for Fitzpatrick V–VI)*.
- **Consultation, Protocol & Follow-Up Notes:**
  - Notes triple-phase blue/yellow/infrared light protocol and minimal-to-no downtime (mild redness for a few hours). Source: https://www.stationlmtl.com/medispa-treatments/bbl-forever-clear-tm (accessed 2026-12-31).
  - Melasma/sun screening, test pulses, consultation fees, and follow-up schedules are not published.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `82` — Verifiably deploys Sciton BBL platform (BBL Forever Clear™) alongside Sciton HALO™, ProFractional™, Fraxel®, and Sylfirm X™.
  - `provider_credentials`: `null` — Names 3 FRCSC plastic surgeons and 1 FRCPC dermatologist (Dr. Sandra Davar), pending CMQ/OIIQ verification.
  - `technique_protocol`: `null` — Describes 3-phase BBL Forever Clear mechanism, but lacks published contraindication screening, test-pulse, SPF, and follow-up protocols.
  - `skin_tone_safety`: `60` — Offers Sylfirm X™ for melasma, but omits Fitzpatrick I–VI and melasma warnings on its BBL pages.
  - `price_transparency`: `75` — Publishes starting CAD price for BBL Forever Clear™ ($300) and all other launch services, omitting consultation fees and package prices.
  - `consultation_followup`: `null` — Missing consultation fee disclosure, written aftercare, and post-treatment follow-up timelines.
- **Missing Evidence:**
  - Confirmation of whether Sciton BBL HERO / Forever Young pigment-vascular filters are offered alongside BBL Forever Clear™.
  - Explicit Fitzpatrick V–VI, tanning, and melasma contraindication policies on BBL pages.
  - Active CMQ/OIIQ verification for all named physicians and nurses.

---

## 5. Elle Clinique Esthétique Montréal (`elle-clinique-esthetique`)

- **Neighbourhood & Address (VERIFIED):** Downtown Montreal / Golden Square Mile — 1312 St. Catherine W, 2nd Floor, Montreal, QC H3G 1P6. Source: https://elle.clinic/contact/ (accessed 2026-12-31).
- **Official Website:** https://elle.clinic/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). English (https://elle.clinic/) and French (https://elle.clinic/fr/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (BBL / IPL Photofacial):**
  - **InMode Lumecca** (high-energy IPL) AND **Lumenis M22™** (modular multi-application IPL/laser platform): Both explicitly named on https://elle.clinic/our-devices/ and https://elle.clinic/our-price-list/ (accessed 2026-12-31). *(Clinic also houses Vbeam® Perfecta pulsed-dye vascular laser, Candela PicoWay, and PicoSure for vascular/pigment customization, plus VISIA® Skin Analysis.)*
- **Credentials:**
  - **Lead Physician (site-published):** Dr. Yoel Moyal (MD McGill/Laval, Cardiff post-doctoral diploma in dermatology medicine).
  - **Operators (site-published):** RN Jian, Laser Aesthetician Irene, and Senior Aestheticians (including Oli specializing in advanced lasers and Irina with 17+ years experience collaborating with dermatology specialists). Sources: https://elle.clinic/dr-yoel-moyal/ and https://elle.clinic/our-team/ (accessed 2026-12-31).
  - **Registry check:** CMQ/OIIQ active licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Published Regular / Trial per-session CAD prices on https://elle.clinic/our-price-list/ (accessed 2026-12-31):
    - **Lumecca Face:** **$300 regular / $199 trial**
    - **M22 Face:** **$380 regular / $249 trial**
    - **VISIA® Skin Analysis:** **$85**
    - *(Adjunct vascular/pigment platforms also priced: Vbeam $500/$375; PicoSure/PicoWay $600/$450.)*
- **Skin-Tone / Fitzpatrick Notes:**
  - Pigmentation page states *"state-of-the-art solutions for all skin types"* targeting dark spots, sunspots, age spots, and melanin-related pigmentation (https://elle.clinic/procedure/pigmentation-treatment/, accessed 2026-12-31), and clinic houses non-IPL pigment platforms (PicoWay, PicoSure, Vbeam) alongside Lumecca and M22. However, the site does NOT publish explicit melasma warnings or Fitzpatrick V–VI exclusions specifically for Lumecca/M22 IPL.
  - **`fitzpatrick_iv_vi_ready`:** `true` (clinic-wide status supported by InMode Triton, InMode Morpheus8, and picosecond/multi-modality options; IPL-specific Fitzpatrick V–VI boundaries remain unpublished).
- **Consultation, Protocol & Follow-Up Notes:**
  - Offers digital **VISIA® Skin Analysis** ($85) to assess surface and subsurface UV/sun damage prior to light/laser therapy. Source: https://elle.clinic/ (accessed 2026-12-31).
  - Melasma/lesion screening protocols, sun-avoidance windows, test pulses, and post-IPL follow-up policies are not published.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `90` — Dual flagship IPL platforms (**InMode Lumecca** and **Lumenis M22™**) plus Vbeam® Perfecta, PicoWay, PicoSure, Morpheus8, Triton, HydraFacial MD, and VISIA®.
  - `provider_credentials`: `null` — Names Dr. Yoel Moyal, RN Jian, and senior laser aestheticians, pending CMQ/OIIQ registry verification.
  - `technique_protocol`: `65` — Offers VISIA® digital subsurface pigment assessment, but lacks published melasma screening, test-pulse, sun-avoidance, and post-care protocols.
  - `skin_tone_safety`: `68` — Multi-device toolkit enables modality selection across skin tones, but lacks explicit Fitzpatrick V–VI / melasma contraindication warnings for Lumecca and M22 IPL.
  - `price_transparency`: `84` — Full Regular & Trial CAD pricing for Lumecca Face ($300/$199), M22 Face ($380/$249), and VISIA ($85) alongside LHR, Morpheus8, peels, and HydraFacial (missing injectable pricing).
  - `consultation_followup`: `60` — VISIA® assessment and non-pressured physician consultations noted, but lacks written aftercare and follow-up timeline disclosures.
- **Missing Evidence:**
  - Explicit melasma, tanning, and Fitzpatrick V–VI contraindication disclosures for Lumecca and M22 IPL.
  - Physician dermatoscopic/lesion-screening policy prior to IPL and active CMQ/OIIQ licence checks.

---

## 6. Dr. Arie Benchetrit — Cosmedica (`dr-arie-benchetrit-cosmedica`)

- **Neighbourhood & Address (VERIFIED):** Côte-des-Neiges / Outremont border (6100 Avenue du Boisé, Montréal, QC H3S 2V2) and West Island / Pointe-Claire (1 Rue Holiday, Suite 813, Pointe-Claire, QC H9R 5N3). Sources: https://www.plasticsurgerymontreal.com/ and https://www.plasticsurgerymontreal.com/contact/ (accessed 2026-12-31).
- **Official Website:** https://www.plasticsurgerymontreal.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). English site with French version link (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (BBL / IPL Photofacial):**
  - **Sciton BBL system:** Explicitly named on the clinic's IPL page (https://www.plasticsurgerymontreal.com/non-surgical/facial/hyperpigmentation-ipl/, accessed 2026-12-31): *"Then, one of our skin professionals will use the Sciton BBL system to target the problem areas. As the handpiece glides over your skin, it emits light at a specific wavelength."*
- **Credentials:**
  - **Medical Director / Plastic Surgeon (site-published):** Dr. Arie Benchetrit, MD, FRCSC (30+ years experience, recognized for lasers and energy-based devices).
  - **Operators (site-published):** "one of our skin professionals" (nurses and medical estheticians under Dr. Benchetrit's supervision). Sources: https://www.plasticsurgerymontreal.com/doctor-benchetrit/ and https://www.plasticsurgerymontreal.com/non-surgical/facial/hyperpigmentation-ipl/ (accessed 2026-12-31).
  - **Registry check:** CMQ/OIIQ active licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - **No published pricing found on clinic website as of 2026-12-31** for Sciton BBL / IPL treatments.
  - IPL Consultation: **Free** ("Contact Dr. Benchetrit and his staff today for a free consultation"); quotes valid for 1 year. Sources: https://www.plasticsurgerymontreal.com/non-surgical/facial/hyperpigmentation-ipl/ and https://www.plasticsurgerymontreal.com/our-practice/fees-financing-payments/ (accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - Exemplary explicit IPL contraindications published on https://www.plasticsurgerymontreal.com/non-surgical/facial/hyperpigmentation-ipl/ (accessed 2026-12-31) — advises against IPL for patients who:
    - **"Have darker skin tones that increase the risk of burns and unwanted pigmentation changes."**
    - **"Have melasma, which may worsen with light and heat."**
    - **"Have a recent tan or sunburn in the treatment area."**
  - States provider evaluates skin tone, medical history, and pigmentation during consultation to determine whether IPL or an alternative rejuvenation service is more appropriate.
  - **`fitzpatrick_iv_vi_ready`:** `true` (honestly redirects darker skin tones and melasma away from Sciton BBL/IPL while offering Morpheus8 explicitly stated as safe for darker skin tones).
- **Consultation, Protocol & Follow-Up Notes:**
  - Free IPL consultation reviewing medical history, general health, skin exam, technology explanation, preparation, procedure day, and recovery; optional topical anesthesia prior to BBL; explicitly notes rare risks (blistering/slight bleeding) and mandatory post-IPL sunscreen; team available for recovery questions. Source: https://www.plasticsurgerymontreal.com/non-surgical/facial/hyperpigmentation-ipl/ (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `86` — Verifiably deploys Sciton BBL alongside Morpheus8, LightSheer DUET, and Hydrafacial.
  - `provider_credentials`: `null` — Names FRCSC plastic surgeon Dr. Arie Benchetrit + nurses/estheticians, pending CMQ/OIIQ licence checks.
  - `technique_protocol`: `76` — Strong IPL consultation/screening, optional topical anesthesia, rare-risk disclosure, and mandatory SPF guidance.
  - `skin_tone_safety`: `78` — Transparent IPL contraindications excluding darker skin tones, melasma, and recent tans (combined with darker-skin Morpheus8 option).
  - `price_transparency`: `25` — Free consultation and 1-year written quote validity, but no published IPL/BBL pricing as of 2026-12-31.
  - `consultation_followup`: `74` — Structured free IPL consultation with pre/post recovery guidance and direct post-treatment support.
- **Missing Evidence:**
  - Published Sciton BBL / IPL pricing (single session and packages).
  - Specific Sciton BBL generation (BBL vs. BBL HERO), exact filter suite, and test-pulse policy.
  - Active CMQ/OIIQ verification for Dr. Arie Benchetrit and nursing staff.

---

## 7. Aime-toi (M-TOI) (`aime-toi-m-toi`)

- **Neighbourhood & Address (VERIFIED):** Centre-Sud / Plateau-Mont-Royal — 3535 Av. Papineau, local 3, Montréal, QC H2K 4J9. Sources: https://www.m-toi.com/ and https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/ (accessed 2026-12-31).
- **Official Website:** https://www.m-toi.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["FR", "EN"]` (`bilingual: true`). Francophone-primary site (https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/) with English overview (https://www.m-toi.com/en/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `bbl-ipl-photofacial`.
- **Exact Devices (BBL / IPL Photofacial):**
  - **InMode Lumecca IPL** (with cooled sapphire tip, 1–5 sessions spaced 3–4 weeks on face, neck, décolletage, and hands): Explicitly named on https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/ and https://www.m-toi.com/en/ (accessed 2026-12-31).
- **Credentials:**
  - **Medical Oversight Disclosure (site-published):** Explicitly discloses it is an aesthetic salon, NOT a medical clinic, and transparently delineates medical boundaries: *"En revanche, toute tache suspecte ou tout diagnostic de rosacée ou de mélasma relève d'un médecin, et nous vous y renvoyons avant de traiter."* Source: https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/ (accessed 2026-12-31).
  - **Operators (site-published):** Ruslana and Julia — certified aestheticians with 7 years light-based treatment experience, including 3+ years on Lumecca (surnames not published). Source: https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/ (accessed 2026-12-31).
  - **Registry check:** Not a CMQ/OIIQ-regulated medical clinic (aesthetic salon); operator certifications **unverified** via external registry as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Complete public CAD Lumecca IPL pricing on https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/ and https://www.m-toi.com/en/ (accessed 2026-12-31):
    - **Full face single session:** **$350**
    - **Package of 2 sessions:** **$500** ($250 / session)
    - **Package of 3 sessions:** **$630** ($210 / session)
    - **Package of 5 sessions:** **$900** ($180 / session)
    - **Consultation:** **Free and without obligation**, with written price before any session.
- **Skin-Tone / Fitzpatrick Notes:**
  - Gold-standard IPL patient-selection honesty on https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/ (accessed 2026-12-31):
    - **Eligible skin tones:** Explicitly restricted to **Fitzpatrick phototypes I–IV, non-tanned for 4 weeks**.
    - **Explicit exclusions:** **Fitzpatrick phototypes V and VI**, **melasma** (*"si vos taches sont symétriques, brun-gris, apparues avec une grossesse ou la pilule, nous ne traiterons pas et vous orienterons vers un médecin"*), recent tanning/self-tanner, photosensitizing medications (certain antibiotics, isotretinoin), pregnancy/breastfeeding, active herpes, and **any undiagnosed or changing/bleeding suspicious pigmented lesion** (*"nous ne traitons jamais une lésion non diagnostiquée"*).
    - Honestly notes rosacea is a medical condition requiring physician diagnosis/management and Lumecca only reduces visible redness/capillaries as an adjunct.
  - **`fitzpatrick_iv_vi_ready`:** `true` (transparently refuses IPL on Fitzpatrick V–VI and melasma with physician referral, while offering 1064nm Nd:YAG InMode Triton for Fitzpatrick IV–VI LHR at zero surcharge).
- **Consultation, Protocol & Follow-Up Notes:**
  - Free no-obligation consultation with written price; 20–30 minute sessions (no anesthesia needed); mandatory **eyewear for client and operator**, cooling gel, **mandatory test pulse on a small area at the first session** (*"À la première séance, nous faisons un test sur une petite surface"*); clear 3-line aftercare (no direct sun/tanning beds for ≥2 weeks, daily sunscreen, no exfoliation/scrubs until darkened spots slough naturally); advises treating hair with Triton before pigment with Lumecca if both are present on the same zone. Source: https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/ (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `88` — Verifiably deploys current-generation InMode Lumecca IPL (cooled tip) and InMode Triton laser.
  - `provider_credentials`: `null` — Explicitly an aesthetic salon with no on-site physician/dermatologist; honestly refers suspicious lesions, melasma, and rosacea diagnosis to physicians, but absence of CMQ medical director is a material rubric consideration for Muse.
  - `technique_protocol`: `84` — Mandatory first-session test pulse, eyewear, cooling gel, 4-week no-tan / 2-week post-sun avoidance, strict refusal of undiagnosed lesions/melasma, and clear sequencing of LHR vs. IPL.
  - `skin_tone_safety`: `95` — Benchmark honesty: explicitly restricts Lumecca to non-tanned Fitzpatrick I–IV and refuses Fitzpatrick V–VI and melasma with physician referral (while offering 1064nm Nd:YAG Triton at no surcharge for LHR).
  - `price_transparency`: `98` — Full public CAD single-session ($350) and 2/3/5-session package ($500/$630/$900) pricing + free consultation + written quote before payment.
  - `consultation_followup`: `82` — Free consultation with written plan/price and explicit day-by-day expectation & aftercare guide; missing formal post-session check-in window.
- **Missing Evidence:**
  - No on-site physician/dermatologist (explicitly disclosed by salon); external verification of aestheticians' diplomas/certifications.
  - Formal post-treatment adverse-event escalation timeline.

---

## 8. Mediluxe (`mediluxe-montreal`)

- **Neighbourhood & Address (VERIFIED):** Little Burgundy / Griffintown (2360 Rue Notre-Dame Ouest, Suite 200, Montréal, QC H3J 1N4) and Côte-Saint-Luc / Décarie (6900 Boulevard Décarie, Côte-Saint-Luc, QC H3X 2T5). Source: https://www.mediluxe.ca/nos-cliniques (accessed 2026-12-31).
- **Official Website:** https://www.mediluxe.ca/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["FR", "EN"]` (`bilingual: true`). French default site (https://www.mediluxe.ca/services/photorajeunissement-ipl) and English site (https://www.mediluxe.ca/en/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (BBL / IPL Photofacial):**
  - **Viora IPL:** Explicitly named on https://www.mediluxe.ca/services/photorajeunissement-ipl (accessed 2026-12-31): *"Chez Mediluxe, nous utilisons la technologie IPL de Viora, reconnue pour son efficacité et sa sécurité."* Targets sun/age spots, redness, rosacea, fine lines, uneven texture, and enlarged pores (30–45 minute sessions). *(Exact Viora platform model — e.g., V20 / V30 / V-IPL handpiece — is not specified.)*
- **Credentials:**
  - **Medical Directors (site-published):** Dr Alexander Nguyen ("Dr Alex", Directeur médical Mediluxe Notre-Dame); Dr Anna Davidson (Directrice médicale Mediluxe Décarie); Dre Emilie Parenteau (Médecin généraliste).
  - **Operators (site-published):** Nurses (Julianna Lim, Trish Nguyen) and medical aestheticians (Melissa Nguyen, Gabriela Diez Gutierrez); IPL page refers generically to "votre praticien." Sources: https://www.mediluxe.ca/nos-cliniques and https://www.mediluxe.ca/services/photorajeunissement-ipl (accessed 2026-12-31).
  - **Registry check:** CMQ/OIIQ active licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - **Viora IPL pricing:** **No published pricing found on clinic website as of 2026-12-31** for photorajeunissement IPL (unlike LHR, RF microneedling, neuromodulators, fillers, and peels, which do display prices on Mediluxe's site).
  - Consultation: **Free consultation** (*"Consultation gratuite"*). Source: https://www.mediluxe.ca/services/photorajeunissement-ipl (accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - Explicitly publishes IPL contraindications on https://www.mediluxe.ca/services/photorajeunissement-ipl (accessed 2026-12-31): **"Peau très foncée ou bronzée"** (very dark or tanned skin) and **"Antécédents de cancer de la peau ou lésions suspectes"** (history of skin cancer or suspicious lesions), plus lists temporary hyperpigmentation as a potential side effect. Does not explicitly mention melasma exclusion on the page.
  - **`fitzpatrick_iv_vi_ready`:** `true` (honestly excludes very dark/tanned skin from Viora IPL while offering Elite iQ darker-skin LHR).
- **Consultation, Protocol & Follow-Up Notes:**
  - Free initial consultation to assess needs and build a personalized Viora IPL plan; 30–45 minute sessions with tailored parameters; ongoing follow-up and maintenance sessions. Source: https://www.mediluxe.ca/services/photorajeunissement-ipl (accessed 2026-12-31).
  - Test pulses, melasma screening, cooling specifics, and exact SPF prep/aftercare windows are not published.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `76` — Names Viora IPL (model generation unspecified), Elite iQ, and Hydrafacial (unnamed RF microneedling platform).
  - `provider_credentials`: `null` — Names 3 physicians (2 site medical directors), 2 nurses, and 2 medical aestheticians, pending CMQ/OIIQ registry checks.
  - `technique_protocol`: `68` — Documents contraindication screening (very dark/tanned skin, skin cancer/suspicious lesions) and structured consultation/follow-up; lacks test-pulse and melasma screening disclosures.
  - `skin_tone_safety`: `75` — Honestly excludes very dark or tanned skin from Viora IPL and notes hyperpigmentation risk, though melasma screening is omitted.
  - `price_transparency`: `78` — Clinic-wide transparency is strong across injectables/RF/peels/full-body LHR, though Viora IPL itself lacks a published price.
  - `consultation_followup`: `76` — Free consultations and documented follow-up commitment across services.
- **Missing Evidence:**
  - Published pricing for Viora IPL photofacial.
  - Exact Viora platform/handpiece model, filter suite, cooling mechanism, test-pulse protocol, and melasma screening policy.
  - Active CMQ/OIIQ licence verification for named physicians and nurses.
