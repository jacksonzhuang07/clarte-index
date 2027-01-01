# Montreal Verified Clinic Dossiers — Laser Hair Removal (`laser-hair-removal`)

**Access date:** 2026-12-31 (America/Toronto)  
**Scope:** Real Montreal, QC (Island of Montreal) clinics offering laser/light hair removal, verified strictly from primary official clinic websites.  
**Registry note (applies to all clinics below):** Automated lookup on the CMQ Bottin des médecins (`https://www.cmq.org/fr/bottin-des-medecins`) encountered a CAPTCHA gate, and the OIIQ public verification portal (`https://www.oiiq.org/verifier-le-droit-d-exercice`) redirects to an interactive web application not directly queryable via static HTTP. Accordingly, physician and nurse licence statuses are marked **unverified** pending manual CMQ/OIIQ verification by Muse, and `provider_credentials` is scored `null` across all entries. Reviews, star ratings, and review counts are excluded entirely.

**Clinics covered in this dossier (14):**
1. PEAU Esthétique Médicale (`peau-esthetique-medicale`)
2. Clinique Face MD (`clinique-face-md`)
3. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)
4. Dermapure Montreal — Westmount (`dermapure-montreal-westmount`)
5. Station L Médispa (`station-l-medispa`) *(Note: offers BroadBand Light [BBL] hair removal rather than a single-wavelength medical laser — flagged explicitly)*
6. Elle Clinique Esthétique Montréal (`elle-clinique-esthetique`)
7. Dr. Arie Benchetrit — Cosmedica (`dr-arie-benchetrit-cosmedica`)
8. Belle Clinique Esthétique (`belle-clinique-esthetique`)
9. ML Aesthetic Clinic (`ml-aesthetic-clinic`)
10. Illuminate Laser Clinic (`illuminate-laser-clinic`)
11. Centre Esthétique Montréal (`centre-esthetique-montreal`)
12. Aime-toi (M-TOI) (`aime-toi-m-toi`)
13. Mediluxe (`mediluxe-montreal`)
14. Clinique NovoMédic (`clinique-novomedic`)

---

## 1. PEAU Esthétique Médicale (`peau-esthetique-medicale`)

- **Neighbourhood & Address (VERIFIED):** Shaughnessy Village / Côte-des-Neiges — 3550 Côte-des-Neiges Rd, Suite 540, Montreal, QC H3H 1V4; secondary Island of Montreal location at Complexe Pointe-Claire, Pointe-Claire, QC H9R 5M9. Source: https://www.peaumontreal.com/contact/ (accessed 2026-12-31).
- **Official Website:** https://www.peaumontreal.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). English site at https://www.peaumontreal.com/ and French homepage at https://www.peaumontreal.com/accueil/?lang=fr (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (Laser Hair Removal):**
  - **Pending verification — exact laser hair removal device model not named on clinic website.** The clinic's laser hair removal page (https://www.peaumontreal.com/laser-hair-removal/, accessed 2026-12-31) refers to "the laser system that is best suited to your skin tone" but does not name a specific manufacturer, model, or wavelength (e.g., 755nm / 810nm / 1064nm).
  - *(Other named devices on clinic site: Jeisys INTRAcel™ RF microneedling at https://www.peaumontreal.com/intracel-skin/, Sciton BroadBand Light BBL® HERO™ at https://www.peaumontreal.com/photorejuvenation-bbl-hero/, Fraxel re:store™ and Fraxel re:pair at https://www.peaumontreal.com/, all accessed 2026-12-31.)*
- **Credentials:**
  - **Medical Director (site-published):** Dr. Manish Khanna, MD, FRCPC — Founder and Medical Director; site states dermatologist, Director of Dermatology-Oncology and Director of Dermatologic Surgery at McGill University / MUHC, Assistant Professor of Medicine, Division of Dermatology. Source: https://www.peaumontreal.com/dr-khanna/ (accessed 2026-12-31).
  - **Operators (site-published):** Laser hair removal page refers to "Your laser hair removal specialist at PEAU" with "decades of experience" (specific operator names/certifications not listed). Source: https://www.peaumontreal.com/laser-hair-removal/ (accessed 2026-12-31).
  - **Registry check:** CMQ licence status for Dr. Manish Khanna **unverified** (CMQ Bottin CAPTCHA-gated as of 2026-12-31).
- **Pricing (VERIFIED):**
  - Laser hair removal: **"Starts at $50"** (CAD; unit/area not specified beyond starting price). Source: https://www.peaumontreal.com/laser-hair-removal/ (accessed 2026-12-31).
  - Laser hair removal consultation: **"free laser hair removal consultation"**. Source: https://www.peaumontreal.com/laser-hair-removal/ (accessed 2026-12-31).
  - *(Other published starting prices on clinic site: INTRAcel™ starts at $750; Neuromodulator starts at $300; Dermal fillers start at $700; BBL HERO starts at $400; Chemical peels: no price published on https://www.peaumontreal.com/chemical-peels/, accessed 2026-12-31.)*
- **Skin-Tone / Fitzpatrick Notes:**
  - Clinic states: "to provide you with the best results with the laser system that is best suited to your skin tone." Source: https://www.peaumontreal.com/laser-hair-removal/ (accessed 2026-12-31). No explicit mention of 1064nm Nd:YAG, Fitzpatrick IV–VI suitability, or melasma/PIH screening on the laser hair removal page.
  - **`fitzpatrick_iv_vi_ready`:** `false` (no primary-sourced evidence of a specific Fitzpatrick IV–VI-safe wavelength or insulated RF tip documented on the website).
- **Consultation, Protocol & Follow-Up Notes:**
  - Free laser hair removal consultation offered by phone ("Call now to schedule your free laser hair removal consultation 514-989-7328"; "Easy and without obligations"). Source: https://www.peaumontreal.com/laser-hair-removal/ (accessed 2026-12-31).
  - Site emphasizes that Dr. Khanna's cosmetic consultations are "unhurried and comprehensive" and realistically describe achievable results. Source: https://www.peaumontreal.com/dr-khanna/ (accessed 2026-12-31).
  - Patch testing, parameter charting, cooling mechanism for LHR, and post-treatment follow-up timelines are not published on the LHR page.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `null` — Clinic names Sciton BBL HERO and INTRAcel™ for other services, but does not name its laser hair removal platform or wavelengths on https://www.peaumontreal.com/laser-hair-removal/ (missing evidence: exact LHR device model and wavelengths).
  - `provider_credentials`: `null` — Site names Dr. Manish Khanna (MD, FRCPC dermatologist) as Founder & Medical Director, but CMQ active licence verification and LHR operator credentials are unverified.
  - `technique_protocol`: `null` — Missing published evidence on patch testing, parameter logging, LHR cooling, and emergency protocols.
  - `skin_tone_safety`: `null` — Only generic mention of matching laser to skin tone; missing explicit Fitzpatrick I–VI wavelength mapping and contraindication disclosures.
  - `price_transparency`: `55` — Publishes starting prices across most services (LHR from $50, BBL from $400, neuromodulators from $300, fillers from $700, INTRAcel from $750) and free LHR consultation, but lacks per-area LHR menu, per-unit neuromodulator rates, and chemical peel pricing.
  - `consultation_followup`: `50` — Publishes free no-obligation LHR consultation and unhurried physician consultation standard (https://www.peaumontreal.com/dr-khanna/), but lacks published post-procedure follow-up windows and written aftercare details.
- **Missing Evidence:**
  - Exact laser hair removal device platform(s), wavelength(s) (755nm/810nm/1064nm), and epidermal cooling system.
  - CMQ licence verification for Dr. Manish Khanna and named credentials/training of laser technicians.
  - Full per-area LHR price schedule, package rates, and chemical peel pricing.
  - Published Fitzpatrick IV–VI suitability, patch-testing, and post-treatment follow-up protocols.

---

## 2. Clinique Face MD (`clinique-face-md`)

- **Neighbourhood & Address (VERIFIED):** Saint-Henri — 3451 Saint-Jacques Street, Montréal, QC H4C 1H2. Sources: https://cliniquefacemd.com/ and https://cliniquefacemd.com/hours-directions/ (accessed 2026-12-31).
- **Official Website:** https://cliniquefacemd.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). Full English site (https://cliniquefacemd.com/) and French version (https://cliniquefacemd.com/fr/, https://cliniquefacemd.com/fr/prices/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (Laser Hair Removal):**
  - **Diode laser with built-in cooling (exact manufacturer/model not named):** Site states "At Clinique Face MD on Saint-Jacques Street in Montreal, it is done with a diode laser by trained technicians under our physicians' supervision" and "built-in cooling protects the skin." Source: https://cliniquefacemd.com/laser-hair-removal-montreal/ (accessed 2026-12-31). *(Note: The page also mentions in general educational context that Dr. Sami Moubayed explains Alexandrite is generally used for lighter skin and Nd:YAG for darker skin, while specifying the clinic's own LHR service uses a diode laser.)*
  - *(Other named platforms on clinic site: InMode Morpheus8 at https://cliniquefacemd.com/morpheus8-radiofrequency-microneedling-montreal/, Sciton BBL at https://cliniquefacemd.com/broadband-light-montreal/, HydraFacial at https://cliniquefacemd.com/hydrafacial-montreal/, Vbeam, CoolPeel CO₂, VECTRA 3D skin analysis at https://cliniquefacemd.com/, all accessed 2026-12-31.)*
- **Credentials:**
  - **Medical Supervision / Physicians (site-published):** Dr. Sami Moubayed, Dr. Emily Deane, Dr. Frédérick Laliberté (otolaryngologists–head and neck surgeons practicing facial plastic surgery, Royal College–certified); Dr. Marie-Laure Desroches, Dr. Elisabeth Guay, Dr. Nagi El Sabbagh (general practitioners in aesthetic medicine). Site states physicians are members of the Collège des médecins du Québec. Source: https://cliniquefacemd.com/ and https://cliniquefacemd.com/laser-hair-removal-montreal/ (accessed 2026-12-31).
  - **Operators (site-published):** "trained technicians under our physicians' supervision" and "nurses and technicians trained in the clinic's protocols." Source: https://cliniquefacemd.com/laser-hair-removal-montreal/ (accessed 2026-12-31).
  - **Registry check:** CMQ/OIIQ active licence status **unverified** (CMQ Bottin CAPTCHA-gated as of 2026-12-31).
- **Pricing (VERIFIED):**
  - Laser hair removal: **"From $50 per session"** (CAD, taxes extra; final price confirmed in writing after consultation). Source: https://cliniquefacemd.com/laser-hair-removal-montreal/ (accessed 2026-12-31).
  - Consultation fees: 30-minute discovery call is **free**; Cosmetic consultation (Technician) **$75**; Cosmetic consultation (Surgeons) **$195** (CAD, taxes extra). Source: https://cliniquefacemd.com/laser-skin-care-prices-montreal/ (accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - Clinic explicitly states: "With the right settings, the diode laser can treat skin types I to VI, including African, South Asian, Middle Eastern and Mediterranean skin. The risk on darker skin is heating the skin's own pigment; it is reduced with conservative settings, cooling and a patch test before the first session. Laser hair removal also helps chronic razor bumps (pseudofolliculitis)." Source: https://cliniquefacemd.com/laser-hair-removal-montreal/ (accessed 2026-12-31).
  - Explicitly states contraindications: postponed during pregnancy, after recent tanning (2 weeks no sun/self-tanner) or recent isotretinoin use; works poorly on blond, red, white or grey hair. Explicitly warns of paradoxical hypertrichosis risk on the face. Source: https://cliniquefacemd.com/laser-hair-removal-montreal/ (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (supported by explicit Fitzpatrick I–VI diode protocol with mandatory patch test and conservative settings, plus Morpheus8 RF microneedling with physician-prescribed post-inflammatory hyperpigmentation prevention regimen for skin types IV–V at https://cliniquefacemd.com/morpheus8-radiofrequency-microneedling-montreal/, and explicit BBL refusal for melasma and very dark skin tones at https://cliniquefacemd.com/broadband-light-montreal/, accessed 2026-12-31).
- **Consultation, Protocol & Follow-Up Notes:**
  - Every LHR plan starts with an **assessment and patch test**, shaving 1 day prior, no waxing/tweezing/threading for 4 weeks, no sun/self-tanner for 2 weeks; settings adjusted to skin and hair at each session; 6–8 sessions typical. Source: https://cliniquefacemd.com/laser-hair-removal-montreal/ (accessed 2026-12-31).
  - Written quote provided after consultation; clinic also lists hyaluronidase availability and ultrasound-guided injections on https://cliniquefacemd.com/ and 2-week follow-up window for neuromodulators on https://cliniquefacemd.com/neuromodulator-montreal/ (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `80` — Names current Health Canada–recognized platforms across core services (InMode Morpheus8, Sciton BBL, HydraFacial, Vbeam, VECTRA 3D), though LHR specifies "diode laser" without naming the manufacturer/model.
  - `provider_credentials`: `null` — Names 6 physicians (3 ORL–head & neck surgeons, 3 GPs) plus nurses/technicians, but active CMQ/OIIQ registry verification is pending.
  - `technique_protocol`: `88` — Explicitly documents LHR assessment + patch test, per-session parameter adjustment, paradoxical hypertrichosis warning, cold-sore prophylaxis, hyaluronidase availability, ultrasound-guided injections, and topical anesthetic for Morpheus8.
  - `skin_tone_safety`: `85` — Explicitly details Fitzpatrick I–VI diode protocol with patch testing, Morpheus8 PIH-prevention regimen for Asian and Fitzpatrick IV–V patients, and explicit BBL exclusion for melasma and very dark skin tones (notes diode rather than 1064nm Nd:YAG for LHR).
  - `price_transparency`: `92` — Publishes detailed CAD prices across all 5 services (LHR from $50, Morpheus8 $975/$1,175, neuromodulators $12.50–$15/unit, fillers $700–$750/syringe, BBL $288–$835, peels from $175, HydraFacial $350) plus explicit consultation fee schedule ($0 discovery call, $75 technician, $195 surgeon) and written quotes.
  - `consultation_followup`: `85` — Offers free 30-min discovery call, structured written quotes, detailed pre/post-care guidance, and documented 2-week follow-up / seasonal follow-up policies.
- **Missing Evidence:**
  - Exact manufacturer and model name of the diode laser used for LHR (and whether a 1064nm Nd:YAG is on-site).
  - Active CMQ/OIIQ licence verification for named physicians and nurse injectors.
  - Full per-area LHR price table (only starting price "$50 per session" extracted from LHR page text).

---

## 3. Victoria Park Medispa — Montreal (`victoria-park-medispa-montreal`)

- **Neighbourhood & Address (VERIFIED):** Multiple Island of Montreal locations — Westmount (376 Victoria Avenue #400, Westmount, QC), Downtown Montreal (2105 rue de la Montagne, Montreal, QC), Old Montreal (781 rue William, suite 500, Montreal, QC), plus Montreal East (7275 Sherbrooke East, Suite 325), Mount Royal, and Pointe-Claire. Sources: https://vicpark.com/clinics/ and https://vicpark.com/about/victoria-park/ (accessed 2026-12-31).
- **Official Website:** https://vicpark.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). Full English site (https://vicpark.com/) and French site (https://vicpark.com/fr/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (Laser Hair Removal):**
  - Network-wide published LHR platforms (clinic explicitly notes technology varies by location and recommends confirming availability per clinic):
    - **Alma Soprano** platforms
    - **Candela GentleMax Pro** and ELOS platforms
    - **Cynosure Elite, Icon, Vectus, and Apogee** platforms
    - **InMode Triton** platform
    - **Sciton Bare HR** platform
    - **Lumenis LightSheer** platform
  - Source: https://vicpark.com/treatment/body-treatments/laser-hair-removal/ and https://vicpark.com/promotion/smooth-plus-laser-hair-removal-membership/ (accessed 2026-12-31).
- **Credentials:**
  - **Medical Team (site-published):** Site states "Our medical team is made up of the country's top board-certified plastic surgeons and dermatologists. These experts are supported by a team of dedicated registered nurses." Montreal private dermatology page confirms dermatology services at Westmount, Downtown Montreal, and other Montreal sites; dermal filler page names Dr. Yara Asbar. Sources: https://vicpark.com/about/victoria-park/, https://vicpark.com/montreal/private-dermatology/, https://vicpark.com/treatment/cosmetic-injections/dermal-fillers/ (accessed 2026-12-31).
  - **Operators (site-published):** LHR performed by "medical aesthetician" / "technician"; injectables by doctors and registered nurses (RN/NP/RPN/LPN roles listed on https://vicpark.com/experts/). Source: https://vicpark.com/treatment/body-treatments/laser-hair-removal/ (accessed 2026-12-31).
  - **Registry check:** Specific Westmount/Downtown Montreal medical director name not isolated to a single named individual on the general clinic pages; CMQ/OIIQ licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Laser hair removal starting prices (CAD; varies by technology, area, and clinic): **Underarms starting at $84**, **Bikini starting at $108**, **Half legs starting at $199**. Source: https://vicpark.com/treatment/body-treatments/laser-hair-removal/ (accessed 2026-12-31).
  - **Smooth+ Membership:** up to 20% off 6-session packs + 2 complimentary touch-up sessions within 18 months + 20% off medical-grade facials (participating Montreal locations include Westmount, Downtown Montreal, Old Montreal, Montreal East, Mount Royal, Pointe-Claire). Source: https://vicpark.com/promotion/smooth-plus-laser-hair-removal-membership/ (accessed 2026-12-31).
  - LHR consultation: **Complimentary ("Book your free consultation")**. Doctor consultation fees are separate and **not deducted** from treatment price. Sources: https://vicpark.com/treatment/body-treatments/laser-hair-removal/ and https://vicpark.com/customer-service/faq/ (accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - Smooth+ page states: "Yes. Almost all of our clinics are equipped with advanced laser technology that allows us to safely and effectively treat all skin phototypes, including deeper skin tones." Source: https://vicpark.com/promotion/smooth-plus-laser-hair-removal-membership/ (accessed 2026-12-31).
  - LHR page adds explicit caution: "The procedure may present additional risks for very dark skin tones, as the skin may absorb some of the laser energy, increasing the risk of burns. Your medical aesthetician will determine whether you are an appropriate candidate during your consultation." Requires avoiding sun/self-tanner for at least 2 weeks; postpones on heavily tanned skin. Source: https://vicpark.com/treatment/body-treatments/laser-hair-removal/ (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (network offers Nd:YAG-capable platforms including Candela GentleMax Pro, InMode Triton, Alma Soprano, Cynosure Elite; also offers Mandelic peels and Sylfirm X / Infini insulated-needle RF microneedling, and explicitly excludes melasma from BBL HERO at https://vicpark.com/treatment/body-treatments/photorejuvenation-bbl-hero/, accessed 2026-12-31 — patients should confirm exact device at their specific Montreal branch).
- **Consultation, Protocol & Follow-Up Notes:**
  - Mandatory consultation prior to laser treatments; first LHR appointment instructs leaving a "$2 coin" unshaved patch to assess hair type, density, and pigmentation before customizing settings; integrated cooling on devices; age minimum 16+ with guardian consent for LHR (18+ for other lasers). Sources: https://vicpark.com/treatment/body-treatments/laser-hair-removal/ and https://vicpark.com/customer-service/faq/ (accessed 2026-12-31).
  - Explicit adverse-reaction policy: free follow-up appointment and immediate provider contact via 514-488-8668 if any reaction occurs; pro-rata package refund policy published. Source: https://vicpark.com/customer-service/faq/ (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `85` — Deploys top-tier named platforms across all 5 services (GentleMax Pro, Triton, Soprano, LightSheer; Morpheus8/Sylfirm X/Potenza/Infini; Sciton BBL HERO; HydraFacial/Bela MD/JetPeel), slightly tempered by network-wide variation requiring branch-level confirmation.
  - `provider_credentials`: `null` — Multidisciplinary network with dermatologists, plastic surgeons, and registered nurses, but specific per-branch Montreal medical directors and active CMQ/OIIQ licence checks are unverified.
  - `technique_protocol`: `82` — Documents unshaved hair-assessment zone, sun/tan postponement, topical numbing for RF microneedling, integrated cooling, age/consent policy, and explicit free reaction follow-up pathway.
  - `skin_tone_safety`: `82` — Explicitly addresses all phototypes via Nd:YAG-capable LHR platforms while honestly warning of burn risk on very dark skin tones, excludes melasma from BBL HERO, and offers mandelic peels and insulated-needle RF.
  - `price_transparency`: `82` — Publishes starting prices across all 5 services (LHR $84/$108/$199, RF $750–$1,200, neurotoxins from $9–$11/unit, fillers from $600, BBL HERO from $510 / 4-pack $1,685, peels $150–$650, HydraFacial from $250) plus explicit non-deductible doctor consultation fee policy and package refund policy.
  - `consultation_followup`: `85` — Complimentary LHR/peel consultations, explicit free adverse-reaction follow-up with immediate provider contact, 1-week neurotoxin follow-up option, and published cancellation/package refund terms.
- **Missing Evidence:**
  - Exact mapping of which specific LHR and RF microneedling devices are housed at Westmount vs. Downtown vs. Old Montreal branches.
  - Named Montreal medical director(s) and CMQ/OIIQ active licence verification.
  - Exact doctor consultation fee dollar amount (site states it is separate/non-deductible but does not list the dollar figure on the FAQ page).

---

## 4. Dermapure Montreal — Westmount (formerly MunkMD) (`dermapure-montreal-westmount`)

- **Neighbourhood & Address (VERIFIED):** Golden Square Mile / Westmount border — 410 - 1538 Sherbrooke St W, Montreal, QC H3G 1L5 ("MunkMD becomes Dermapure Westmount!"). Sources: https://www.dermapure.com/clinics/montreal/westmount and https://www.dermapure.com/fr/cliniques/montreal/westmount (accessed 2026-12-31). *(Note: Dermapure also operates Montreal Outremont at 6100 Av. du Boisé #114, Old Montreal at 200-506 McGill St, and Pointe-Claire at 813-1 Holiday Ave; this entry tracks the Westmount/MunkMD clinic.)*
- **Official Website:** https://www.dermapure.com/clinics/montreal/westmount (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). English site at https://www.dermapure.com/clinics/montreal/westmount and French site at https://www.dermapure.com/fr/cliniques/montreal/westmount (accessed 2026-12-31).
- **Verified Services Offered (Westmount clinic pages):** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `medical-facials-peels`. *(Note: Dermapure offers IPL at Montreal-level and Old Montreal pages, e.g. https://www.dermapure.com/clinics/montreal/old/ipl, but `/clinics/montreal/westmount/ipl` and `/westmount/bbl` returned HTTP 404 on 2026-12-31, so `bbl-ipl-photofacial` is excluded for the Westmount location.)*
- **Exact Devices (Laser Hair Removal):**
  - **Diode laser (exact manufacturer/model not named):** Montreal LHR page specifies "a concentrated beam of light from a diode laser" (https://www.dermapure.com/clinics/montreal/laser-hair-removal, accessed 2026-12-31); Westmount LHR page (https://www.dermapure.com/clinics/montreal/westmount/laser-hair-removal, accessed 2026-12-31) describes melanin-targeting laser hair removal without naming a specific device model or wavelength.
  - *(Other named devices at Westmount: Morpheus8 at https://www.dermapure.com/clinics/montreal/westmount/morpheus8, BELA MD at https://www.dermapure.com/clinics/montreal/westmount/bela-md, JetPeel at https://www.dermapure.com/clinics/montreal/westmount/jetpeel, Clear + Brilliant & Perméa, CO₂ laser at https://www.dermapure.com/clinics/montreal/westmount, accessed 2026-12-31.)*
- **Credentials:**
  - **Medical Director (site-published):** Dr. Roni Munk — Medical Director | Cosmetic Dermatologist (MD McGill University; specialization in aesthetic & laser dermatology, University of Ottawa; Allergan MD Codes trainer). Sources: https://www.dermapure.com/clinics/montreal/westmount and https://www.dermapure.com/dermatologist-montreal (accessed 2026-12-31).
  - **Physicians & Operators (site-published):** Dr. Beatrice Copps (board-certified Medical & Cosmetic Dermatologist, FRCPC/ABD, McGill MD, U of T Chief Resident) at Westmount; technicians perform LHR and facials/peels; physicians or specialized nurses perform injectables. Sources: https://www.dermapure.com/clinics/montreal/westmount, https://www.dermapure.com/dermatologist-montreal, https://www.dermapure.com/clinics/montreal/westmount/botox (accessed 2026-12-31).
  - **Registry check:** CMQ/OIIQ licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - **No published pricing found on clinic website as of 2026-12-31.** Neither Westmount service pages nor Montreal clinic pages list session, per-unit, package, or consultation fee figures (site notes private dermatology consultations are not covered by RAMQ and fees are patient responsibility at https://www.dermapure.com/dermatologist-montreal, accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - Westmount LHR page states: "your technician considers several factors, including the treatment area, your phototype (skin colour) and the texture and colour of your hair. This is why a patch test is done a few days before your first full session: the technician tests a few pulses to identify suitable settings for you." Source: https://www.dermapure.com/clinics/montreal/westmount/laser-hair-removal (accessed 2026-12-31).
  - Montreal dermatologists page explicitly states: "Yes. Our dermatologists are trained to safely treat all skin types, including Black, medium and mixed skin tones" and "extensive experience in treating rosacea and melasma." Source: https://www.dermapure.com/dermatologist-montreal (accessed 2026-12-31). Glycolic peel page explicitly warns: "Particular attention is necessary for individuals with very sensitive skin and naturally darker skin types V and VI." Source: https://www.dermapure.com/clinics/montreal/westmount/glycolic-acid-peel (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (supported by explicit dermatologist training for Black, medium, and mixed skin tones, Morpheus8 RF microneedling, JetPeel/Bela MD safe for all skin types, and mandatory LHR patch testing; note exact LHR wavelength/Nd:YAG availability is not explicitly stated).
- **Consultation, Protocol & Follow-Up Notes:**
  - LHR protocol documents pre-shaving, white cosmetic pencil grid outlining to prevent overlapping passes, and a **mandatory patch test a few days before the first full session**. Source: https://www.dermapure.com/clinics/montreal/westmount/laser-hair-removal (accessed 2026-12-31).
  - Personalized 360 Consultation offered; no medical referral required for private dermatology consultations. Sources: https://www.dermapure.com/clinics/montreal/westmount and https://www.dermapure.com/dermatologist-montreal (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `78` — Names Morpheus8, BELA MD, JetPeel, Clear + Brilliant/Perméa, and SkinCeuticals/Functionalab peels, but LHR only states "diode laser" without specifying manufacturer/model.
  - `provider_credentials`: `null` — Names two dermatologists (Dr. Roni Munk, Medical Director; Dr. Beatrice Copps, FRCPC/ABD), but CMQ/OIIQ licence checks are pending.
  - `technique_protocol`: `84` — Strong documented protocols: LHR white-pencil grid marking + pre-session patch test, timed peel neutralization + protective petroleum jelly/eye protection, numbing cream for Morpheus8, pre/post photo documentation for fillers.
  - `skin_tone_safety`: `80` — Explicitly states dermatologists treat Black, medium, and mixed skin tones and melasma, flags Fitzpatrick V–VI caution for glycolic peels, and uses LHR patch testing; deducts slightly because exact LHR wavelength (1064nm vs 810nm) is unspecified.
  - `price_transparency`: `20` — No published pricing found on clinic website as of 2026-12-31 (no starting prices, per-unit rates, or consultation fees disclosed publicly).
  - `consultation_followup`: `72` — Documents personalized 360 consultation, no-referral private dermatology access, and maintenance/follow-up schedules, though consultation fee and two-week post-injectable check-in policy are unpublished.
- **Missing Evidence:**
  - Exact LHR laser brand/model and wavelengths (whether 1064nm Nd:YAG is available at Westmount).
  - Published pricing for all services and consultation fees.
  - CMQ/OIIQ active licence verification for Dr. Roni Munk, Dr. Beatrice Copps, and nurse injectors.
  - Confirmation of whether IPL/BBL is offered on-site at the Westmount location.

---

## 5. Station L Médispa (`station-l-medispa`)

- **Neighbourhood & Address (VERIFIED):** Westmount — 1304 Greene Ave., Westmount, QC H3Z 2B1 ("L'ancien bureau de poste"). Sources: https://www.stationlmtl.com/ and https://www.stationlmtl.com/en/about-us (accessed 2026-12-31).
- **Official Website:** https://www.stationlmtl.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["FR", "EN"]` (`bilingual: true`). French default homepage (https://www.stationlmtl.com/) and full English pages (https://www.stationlmtl.com/en/about-us, `/medispa-treatments/...`) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal` *(BBL broad-spectrum light hair removal — see device note)*, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (Hair Removal):**
  - **Sciton BBL™ (BroadBand Light) — Advanced Hair Removal (BBL):** Site explicitly states: "Our advanced hair removal technology uses BBL™ (BroadBand Light) to target hair follicles with precision and speed — offering long-term hair reduction." Source: https://www.stationlmtl.com/medispa-treatments/advanced-hair-removal-bbl (accessed 2026-12-31).
  - **Technical note (rubric alignment):** Per `data/services.json`, BBL is broad-spectrum pulsed light rather than a single-wavelength coherent medical laser (755nm Alexandrite / 810nm Diode / 1064nm Nd:YAG). No dedicated 1064nm Nd:YAG or diode hair-removal laser is named on the site.
  - *(Other named devices on clinic site: Sylfirm X™ RF microneedling, Sciton BBL Forever Clear™, Sciton HALO™, Sciton ProFractional™, Fraxel®, Clear + Brilliant®, Sciton Diva™, J-Plasma/Renuvion at https://www.stationlmtl.com/ and `/medispa-treatments/...`, accessed 2026-12-31.)*
- **Credentials:**
  - **Physicians (site-published):** Dr. Ali Izadpanah, MD, FRCSC (plastic surgeon, McGill MD, UdeM professor of surgery, Director of Regional Burn Center); Dr. Arash Izadpanah, MD, FRCSC (board-certified plastic surgeon specializing in aesthetic surgery & laser techniques); Dr. Sandra Davar, MD, FRCPC (board-certified dermatologist, UdeM); Dr. Céline Zelhof, MD, FRCSC (plastic surgeon). Site also notes specialized nurses and an anesthesiologist with 25 years of experience. Sources: https://www.stationlmtl.com/en/about-us and https://www.stationlmtl.com/ (accessed 2026-12-31).
  - **Registry check:** CMQ/OIIQ licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Advanced Hair Removal (BBL): **"Prices vary by area, starting at $50. Packages available for multiple zones or full-body treatments."** (CAD). Source: https://www.stationlmtl.com/medispa-treatments/advanced-hair-removal-bbl (accessed 2026-12-31).
  - *(Other published starting prices: Sylfirm X™ from $875; Neuromodulators from $13/unit; Dermal fillers from $400; BBL Forever Clear™ from $300; Chemical peel from $220; Customized facials from $160 — all verified on respective `/medispa-treatments/` pages, accessed 2026-12-31.)*
- **Skin-Tone / Fitzpatrick Notes:**
  - Hair removal page does NOT state Fitzpatrick skin-type limits or suitability for Fitzpatrick IV–VI. Because BBL is broad-spectrum light, deeper skin tones carry elevated thermal/pigment risk compared to 1064nm Nd:YAG.
  - Sylfirm X™ page explicitly lists **"Melasma and stubborn pigmentation"** as treated concerns using pulsed-wave/bipolar RF microneedling. Source: https://www.stationlmtl.com/medispa-treatments/sylfirm-x-tm-microneedling (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` *(for RF microneedling via Sylfirm X™ pulsed-wave RF — NOT verified for Fitzpatrick V–VI hair removal since only BBL hair removal is published; explicitly caveated in `skin_tone_notes`)*.
- **Consultation, Protocol & Follow-Up Notes:**
  - Every treatment page includes consultation booking and notes personalized quotes are provided during consultation; customized facials begin with a professional skin analysis; downtime/redness expectations noted per treatment. Sources: https://www.stationlmtl.com/en/contact-us and `/medispa-treatments/` pages (accessed 2026-12-31).
  - Consultation fee policy, patch-testing policy, and post-treatment follow-up timelines are not published on the website.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `82` — Strong named Sciton/Sylfirm X/Fraxel device suite (Sylfirm X™, BBL Forever Clear™, HALO™, ProFractional™, Fraxel®), tempered for LHR specifically because hair removal uses BBL broad-spectrum light rather than a single-wavelength medical laser.
  - `provider_credentials`: `null` — Names 3 FRCSC plastic surgeons and 1 FRCPC dermatologist (Dr. Sandra Davar) plus nurses/anesthesiologist, but CMQ/OIIQ registry checks are pending.
  - `technique_protocol`: `null` — Minimal published protocol specifics (no patch-test, parameter-logging, numbing, cooling, or emergency hyaluronidase protocol details found on website).
  - `skin_tone_safety`: `60` — Offers melasma-suited Sylfirm X™ RF microneedling, but lacks explicit Fitzpatrick I–VI guidance and does not disclose BBL hair-removal skin-tone contraindications on its BBL pages.
  - `price_transparency`: `75` — Publishes clear CAD starting prices across all 5 service pages (BBL hair removal from $50, Sylfirm X from $875, neuromodulators from $13/unit, fillers from $400, BBL Forever Clear from $300, peel from $220, facials from $160), though consultation fees and full area/package menus are not published.
  - `consultation_followup`: `null` — Confirms consultation intake and team follow-up on inquiry, but does not publish consultation fee policy, aftercare instructions, or post-treatment follow-up windows.
- **Missing Evidence:**
  - Whether a true single-wavelength laser (e.g., 1064nm Nd:YAG) is available for hair removal on Fitzpatrick IV–VI skin.
  - Consultation fee policy, patch-testing protocol, emergency/aftercare protocols, and post-treatment follow-up schedule.
  - Explicit Fitzpatrick I–VI and contraindication disclosures on BBL and chemical peel pages.
  - Active CMQ/OIIQ registry verification for all named physicians and nurses.

---

## 6. Elle Clinique Esthétique Montréal (`elle-clinique-esthetique`)

- **Neighbourhood & Address (VERIFIED):** Downtown Montreal / Golden Square Mile — 1312 St. Catherine W, 2nd Floor, Montreal, QC H3G 1P6 *(also operates a Brossard South Shore branch; this profile evaluates the Downtown Montreal location)*. Source: https://elle.clinic/contact/ (accessed 2026-12-31).
- **Official Website:** https://elle.clinic/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). Full English site (https://elle.clinic/) and French site (https://elle.clinic/fr/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (Laser Hair Removal):**
  - **InMode Triton** (multi-wavelength laser hair removal platform): Explicitly named on https://elle.clinic/procedure/laser-hair-removal/ (accessed 2026-12-31), describing "longer wavelengths used with pulsed technology" to target hair follicles deeply.
  - *(Other named devices on https://elle.clinic/our-devices/ and https://elle.clinic/our-price-list/: InMode Morpheus8, InMode Lumecca, Lumenis M22™, HydraFacial MD, Candela PicoWay, PicoSure, Vbeam® Perfecta, InMode Forma, Lutronic HEALITE II LED, VISIA® Skin Analysis, accessed 2026-12-31.)*
- **Credentials:**
  - **Lead Physician / Injector (site-published):** Dr. Yoel Moyal — site states MD (McGill University / Laval University), post-doctoral diploma in dermatology medicine (Cardiff University), over 20 years of injection experience. Source: https://elle.clinic/dr-yoel-moyal/ (accessed 2026-12-31).
  - **Team / Operators (site-published):** Jian (Registered Nurse), Irene (Laser Aesthetician), plus Senior Aestheticians (Mia, Jamie, Yan, Oli, Ting, Irina) and Junior Aesthetician (Noorani). Source: https://elle.clinic/our-team/ (accessed 2026-12-31).
  - **Registry check:** CMQ licence status for Dr. Yoel Moyal and OIIQ status for Registered Nurse Jian **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Published Regular / Trial per-session CAD prices on https://elle.clinic/our-price-list/ (accessed 2026-12-31):
    - Upper Lip / Chin / Finger: **$80 regular / $60 trial**
    - Underarm: **$85 regular / $64 trial**
    - Bikini Line: **$160 regular / $120 trial**
    - Half Legs: **$200 regular / $150 trial**
    - Full Leg: **$300 regular / $225 trial**
  - VISIA Skin Analysis: **$85** (regular price). Source: https://elle.clinic/our-price-list/ (accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - LHR page states: "Elle Montréal Clinique excels in laser hair removal techniques with state-of-the-art technologies safe for all skin types." Source: https://elle.clinic/procedure/laser-hair-removal/ (accessed 2026-12-31).
  - Team page notes Senior Aesthetician Jamie specializes in Asian skin; chemical peel and resurfacing pages address post-inflammatory hyperpigmentation. Sources: https://elle.clinic/our-team/, https://elle.clinic/procedure/chemical-peel/, https://elle.clinic/procedure/skin-resurfacing/ (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (supported by InMode Triton multi-wavelength platform explicitly marketed as safe for all skin types + InMode Morpheus8 RF microneedling; note clinic does not publish explicit contraindications/Fitzpatrick V–VI warnings for Lumecca/M22 IPL).
- **Consultation, Protocol & Follow-Up Notes:**
  - Offers digital **VISIA® Skin Analysis** ($85) to assess surface and subsurface pigmentation, texture, and pores; Dr. Moyal's page states "no pressure to undergo any treatment" and comprehensive explanations prior to consent. Sources: https://elle.clinic/ and https://elle.clinic/dr-yoel-moyal/ (accessed 2026-12-31).
  - LHR patch testing, cooling specifics, and post-treatment follow-up timelines are not published on the website.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `90` — Publishes a comprehensive current-generation medical-grade device inventory across all 5 services: InMode Triton, InMode Morpheus8, InMode Lumecca, Lumenis M22™, HydraFacial MD, Candela PicoWay, PicoSure, Vbeam Perfecta, VISIA®.
  - `provider_credentials`: `null` — Names Dr. Yoel Moyal, RN Jian, and Laser Aesthetician Irene, but CMQ/OIIQ active licence status and explicit medical-director oversight structure for laser operators are unverified.
  - `technique_protocol`: `65` — Offers VISIA® digital skin analysis and non-pressured physician explanations, but lacks published LHR patch-testing, cooling, contraindication, or emergency hyaluronidase protocols.
  - `skin_tone_safety`: `68` — Deploys multi-wavelength Triton and Morpheus8 with explicit "all skin types" positioning and PIH focus, but lacks published Fitzpatrick V–VI / melasma contraindication warnings on IPL/pigmentation pages.
  - `price_transparency`: `84` — Publishes an extensive Regular & Trial CAD price menu covering LHR zones, Morpheus8 ($900/$675), Lumecca ($300/$199), M22 ($380/$249), peels ($200/$150), HydraFacial ($280–$380), and VISIA ($85); missing injectable per-unit/per-syringe prices on `/our-price-list/`.
  - `consultation_followup`: `60` — Publishes unpressured physician consultation ethos and VISIA skin analysis option, but lacks published general consultation fee policy, written aftercare, and follow-up schedules.
- **Missing Evidence:**
  - Explicit mention of whether the 1064nm Nd:YAG Triton handpiece is stocked on-site (Triton is modular; clinic states "safe for all skin types" and "longer wavelengths").
  - Published injectable (neuromodulator/filler) pricing and consultation fee policy.
  - Published LHR patch testing, contraindication screening (melasma/sun exposure), and post-procedure follow-up protocols.
  - Active CMQ/OIIQ registry verification for Dr. Yoel Moyal and RN Jian.

---

## 7. Dr. Arie Benchetrit — Cosmedica (`dr-arie-benchetrit-cosmedica`)

- **Neighbourhood & Address (VERIFIED):** Two Island of Montreal locations — Côte-des-Neiges / Outremont border (6100 Avenue du Boisé, Montréal, QC H3S 2V2) and West Island / Pointe-Claire (1 Rue Holiday, Suite 813, Pointe-Claire, QC H9R 5N3). Sources: https://www.plasticsurgerymontreal.com/ and https://www.plasticsurgerymontreal.com/contact/ (accessed 2026-12-31).
- **Official Website:** https://www.plasticsurgerymontreal.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). English site (https://www.plasticsurgerymontreal.com/) with French toggle/version referenced in site header (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (Laser Hair Removal):**
  - **Lumenis LightSheer DUET** (diode laser with dual large/small spot-size handpieces): Explicitly named on https://www.plasticsurgerymontreal.com/non-surgical/body/laser-hair-removal/ (accessed 2026-12-31).
  - *(Other named devices on clinic site: InMode Morpheus8 at https://www.plasticsurgerymontreal.com/non-surgical/morpheus8/, Sciton BBL at https://www.plasticsurgerymontreal.com/non-surgical/facial/hyperpigmentation-ipl/, Hydrafacial™ at https://www.plasticsurgerymontreal.com/non-surgical/facial/facial-peels-silkpeel/, Fraxel, Thermage, Ultherapy at https://www.plasticsurgerymontreal.com/, accessed 2026-12-31.)*
- **Credentials:**
  - **Medical Director / Lead Surgeon (site-published):** Dr. Arie Benchetrit, MD, FRCSC — Plastic Surgeon, 30+ years experience; Undergraduate McGill, Medical School Université de Montréal, General Surgery & Plastic Surgery Residencies McGill University; member of QAPS, CSPS, ASPS, ASAPS. Sources: https://www.plasticsurgerymontreal.com/doctor-benchetrit/ and https://www.plasticsurgerymontreal.com/non-surgical/morpheus8/ (accessed 2026-12-31).
  - **Operators (site-published):** "laser technicians" perform LHR; "nurses and medical estheticians" perform Morpheus8, injectables (with Dr. Benchetrit, 20+ years combined filler experience), IPL, and skin care. Sources: `/non-surgical/body/laser-hair-removal/`, `/non-surgical/morpheus8/`, `/non-surgical/facial/facial-fillers/` (accessed 2026-12-31).
  - **Registry check:** CMQ licence status for Dr. Arie Benchetrit and OIIQ licence status for nursing staff **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - **No published pricing found on clinic website as of 2026-12-31** for non-surgical aesthetic treatments (laser hair removal, Morpheus8, neuromodulators, dermal fillers, IPL, peels/HydraFacial). The fees page (https://www.plasticsurgerymontreal.com/our-practice/fees-financing-payments/, accessed 2026-12-31) publishes only general surgical price ranges ($450–$3,500 local anesthesia; $3,500–$22,000 general anesthesia) and states quotes are valid for 1 year.
  - Non-surgical consultations (Morpheus8, neuromodulators, fillers, IPL, skin care): **Free** ("schedule a free consultation"). Sources: `/non-surgical/morpheus8/`, `/non-surgical/facial/neuromodulators/`, `/non-surgical/facial/hyperpigmentation-ipl/`, `/non-surgical/facial/facial-peels-silkpeel/` (accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - LHR page notes best candidates have medium brown or darker hair and white hair is not picked up; results depend on hair colour, thickness, and skin tone, evaluated at consultation. No explicit 1064nm Nd:YAG or Fitzpatrick V–VI LHR offering stated (LightSheer DUET is an 805nm diode platform). Source: https://www.plasticsurgerymontreal.com/non-surgical/body/laser-hair-removal/ (accessed 2026-12-31).
  - Morpheus8 page explicitly states: "Thanks to its unique color blind technology, Morpheus8 is safe for all skin types — including darker skin tones." Source: https://www.plasticsurgerymontreal.com/non-surgical/morpheus8/ (accessed 2026-12-31).
  - IPL page explicitly lists contraindications: **"Have darker skin tones that increase the risk of burns and unwanted pigmentation changes"**, **"Have melasma, which may worsen with light and heat"**, and **"Have a recent tan or sunburn"**. Source: https://www.plasticsurgerymontreal.com/non-surgical/facial/hyperpigmentation-ipl/ (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (supported by Morpheus8 "safe for all skin types — including darker skin tones" and transparent IPL contraindications for darker skin/melasma; note LHR uses LightSheer DUET diode rather than 1064nm Nd:YAG).
- **Consultation, Protocol & Follow-Up Notes:**
  - Free consultations across non-surgical treatments; quotes valid for 1 year; LHR sets realistic 4–8 session expectation plus occasional maintenance; Morpheus8 uses topical anesthetic ointment and covers preparation, recovery, and rare complications during consultation. Sources: `/non-surgical/body/laser-hair-removal/`, `/non-surgical/morpheus8/`, `/our-practice/fees-financing-payments/` (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `86` — Deploys verifiable flagship platforms across all 5 services: Lumenis LightSheer DUET, InMode Morpheus8, Sciton BBL, Hydrafacial™, plus Fraxel/Thermage/Ultherapy and named Health Canada–licensed fillers (Juvéderm, Restylane, Sculptra, Radiesse).
  - `provider_credentials`: `null` — Names FRCSC plastic surgeon Dr. Arie Benchetrit (30+ yrs experience) + nurses/medical estheticians, but CMQ/OIIQ active licence status is unverified.
  - `technique_protocol`: `76` — Documents topical anesthesia for Morpheus8 and optional for BBL, pre-conditioning with Hydrafacial before laser/injections, realistic 4–8 session LHR planning, and pre-procedure risk education; lacks published patch-test and hyaluronidase/lot-charting disclosures.
  - `skin_tone_safety`: `78` — Strong honesty on IPL contraindications (explicitly excludes darker skin tones, melasma, and recent tans) and confirms Morpheus8 safety for darker skin tones; deducts slightly for LHR because LightSheer DUET is diode-only (no 1064nm Nd:YAG mentioned).
  - `price_transparency`: `25` — Publishes free non-surgical consultations and 1-year quote validity, plus surgical ranges, but no published pricing found on clinic website as of 2026-12-31 for any of the 5 non-surgical services.
  - `consultation_followup`: `74` — Free consultations with clear pre-care/risk/recovery education and 1-year written quote validity; missing explicit two-week post-injectable follow-up window.
- **Missing Evidence:**
  - Published pricing for all 5 non-surgical services.
  - Whether a 1064nm Nd:YAG laser is available for Fitzpatrick V–VI hair removal.
  - Named nurse injectors and CMQ/OIIQ active licence checks.
  - Documented LHR patch-testing and injectable emergency hyaluronidase protocols.

---

## 8. Belle Clinique Esthétique (`belle-clinique-esthetique`)

- **Neighbourhood & Address (VERIFIED):** Westmount — 1331 Avenue Greene, Suite 215, Westmount, QC H3Z 2A5. Sources: https://belleclinic.ca/ and https://belleclinic.ca/en/gentlemax-pro-laser-hair-removal/ (accessed 2026-12-31).
- **Official Website:** https://belleclinic.ca/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["FR", "EN", "ZH"]` (`bilingual: true`). Website published in French (https://belleclinic.ca/), English (https://belleclinic.ca/en/), and Chinese/Mandarin (`/zh/`), and explicitly states team welcomes patients in English, French, and Mandarin (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `injectables-neuromodulators`, `medical-facials-peels`. *(Also offers PicoWay, Thermage, Ultherapy, TempSure, Skinbooster, medical weight loss; does NOT list RF microneedling or BBL/IPL photofacial.)*
- **Exact Devices (Laser Hair Removal):**
  - **Candela GentleMax Pro®** (dual-wavelength 755nm Alexandrite and 1064nm Nd:YAG with integrated cooling system): Explicitly named on https://belleclinic.ca/en/gentlemax-pro-laser-hair-removal/ (accessed 2026-12-31).
  - *(Other named platforms: Bela MD Facial at https://belleclinic.ca/en/bela-md/, Intraceuticals® Oxygen Facial at https://belleclinic.ca/en/intraceuticals-oxygen-facial/, PicoWay®, Thermage®, Ultherapy®, TempSure®, Botox®/Dysport®, Restylane®/Redensity I, accessed 2026-12-31.)*
- **Credentials:**
  - **Medical Director (site-published):** Dr. Andrew Mok — Medical Director (Montréal) · Fertility Specialist. Sources: https://belleclinic.ca/ and https://belleclinic.ca/en/ (accessed 2026-12-31).
  - **Operators (site-published):** McGill- and UBC-credentialed Registered Nurses / Aesthetic Injectors (social handles `@cosmetic.nurse.abby`, `@nurse.injector.nora`, `@cosmeticnurse.alessia` listed on homepage; full legal surnames not published); "Certified Technicians" operating PicoWay and GentleMax Pro. Sources: https://belleclinic.ca/ and https://belleclinic.ca/en/ (accessed 2026-12-31).
  - **Registry check:** CMQ licence status for Dr. Andrew Mok and OIIQ registration for nurse injectors **unverified** as of 2026-12-31 (note also that the Medical Director's published specialty is fertility rather than dermatology/plastic surgery).
- **Pricing (VERIFIED):**
  - **No published pricing found on clinic website as of 2026-12-31.** Service pages and homepage publish no per-session, per-unit, package, or consultation fee figures (only a seasonal skincare order promotion on homepage).
- **Skin-Tone / Fitzpatrick Notes:**
  - Clinic explicitly states on https://belleclinic.ca/en/ (accessed 2026-12-31): **"Safe, fast and effective laser hair removal for all skin types (I–VI)."**
  - LHR page confirms: **"GentleMax Pro® is a dual-wavelength laser platform (alexandrite and Nd:YAG) used for hair reduction, with a cooling system for comfort."** Source: https://belleclinic.ca/en/gentlemax-pro-laser-hair-removal/ (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (supported by verified Candela GentleMax Pro® dual-wavelength Alexandrite + Nd:YAG platform and explicit Fitzpatrick I–VI claim).
- **Consultation, Protocol & Follow-Up Notes:**
  - Clinic states: "every treatment starts with a consultation and medical assessment. Our team, under the direction of our Medical Director, reviews your health history, medications and goals... We also explain possible side effects, contraindications and aftercare." Source: https://belleclinic.ca/en/gentlemax-pro-laser-hair-removal/ (accessed 2026-12-31).
  - Consultation fee policy, patch-testing policy, and post-treatment follow-up timelines are not published.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `88` — Deploys verifiable medical-grade flagship devices across its core services: Candela GentleMax Pro® (Alexandrite + Nd:YAG), Bela MD, Intraceuticals®, Botox®/Dysport®, Restylane®/Redensity I, PicoWay®.
  - `provider_credentials`: `null` — Names Medical Director Dr. Andrew Mok (fertility specialist) and registered nurses (first names/handles only) + certified technicians, but CMQ/OIIQ active licence status is unverified.
  - `technique_protocol`: `null` — Notes medical assessment, contraindication/aftercare discussion, and GentleMax Pro cooling, but lacks specific protocol documentation (patch testing, parameter charting, hyaluronidase availability, topical numbing).
  - `skin_tone_safety`: `82` — Verifiably offers dual-wavelength GentleMax Pro (Alexandrite + Nd:YAG) explicitly stated for Fitzpatrick I–VI, though detailed contraindication/melasma/PIH screening policies are not published.
  - `price_transparency`: `15` — No published pricing found on clinic website as of 2026-12-31 (no session, unit, package, or consultation fee disclosures).
  - `consultation_followup`: `null` — States every treatment starts with a consultation and medical assessment, but consultation fee policy and post-treatment follow-up windows are missing.
- **Missing Evidence:**
  - Published pricing for all treatments and consultations.
  - Full legal names of Registered Nurse injectors and active CMQ/OIIQ registry checks.
  - Documented LHR patch-test, parameter logging, emergency hyaluronidase, and post-treatment follow-up policies.

---

## 9. ML Aesthetic Clinic (`ml-aesthetic-clinic`)

- **Neighbourhood & Address (VERIFIED):** Côte-des-Neiges — 5858 Chemin de la Côte-des-Neiges, Suite 217, Montréal, QC H3S 1Z1. Sources: https://mlaesthetic.ca/pages/contact and https://mlaesthetic.ca/pages/laser-hair-removal (accessed 2026-12-31).
- **Official Website:** https://mlaesthetic.ca/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). English site with French product/page support and Quebec address formatting (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `medical-facials-peels`. *(Specializes in acne, dark spots, Cutera Nd:YAG laser hair removal, HydraFacial MD, and chemical peels; does NOT list RF microneedling, injectables, or BBL/IPL photofacial.)*
- **Exact Devices (Laser Hair Removal):**
  - **Cutera Nd:YAG 1064 nm laser:** Explicitly named on https://mlaesthetic.ca/pages/laser-hair-removal (accessed 2026-12-31): "we offer Cutera Nd:YAG laser hair removal... Our Cutera Nd:YAG laser uses a 1064 nm wavelength and can be an option for deeper skin tones, including Fitzpatrick skin types IV–VI." *(Exact Cutera model — e.g., Excel HR / CoolGlide / Xeo — is not specified on the page.)*
  - *(Other named platforms/peels: HydraFacial MD at https://mlaesthetic.ca/pages/hydrafacialmd, ME LINE hyperpigmentation peel / Mandelic acid peel at https://mlaesthetic.ca/pages/advanced-lightning-peel, accessed 2026-12-31.)*
- **Credentials:**
  - **Medical Director (site-published):** None named on website. Homepage mentions "Treatment plans are created by Board Certified Aesthetic Practitoner, Medical professionals and Wellness Coach" without naming a CMQ-licensed medical director. Source: https://mlaesthetic.ca/ (accessed 2026-12-31).
  - **Founder / Operators (site-published):** Leïla Morisset — President & Founder, described as a certified medical aesthetician (health, assistance and nursing program 2018; medical aesthetics 2019; member of Canadian Board of Aesthetic Medicine). Source: https://mlaesthetic.ca/pages/about-us (accessed 2026-12-31).
  - **Registry check:** No CMQ physician named; OIIQ/OIIAQ status for Leïla Morisset **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Regular per-area LHR price list is NOT published (`https://mlaesthetic.ca/pages/pricing` returned HTTP 404 on 2026-12-31; LHR page states "Pricing depends on the treatment area and your plan. Ask us about current rates and package options during your consultation").
  - Promotional holiday LHR package rates published on homepage (https://mlaesthetic.ca/, accessed 2026-12-31, CAD):
    - **Full Legs + Full Bikini + Underarms:** **$270** (Regularly **$380**)
    - **Full Bikini + Underarms:** **$160** (Regularly **$190**)
  - Free facial consultation advertised on https://mlaesthetic.ca/pages/facial-treatment-in-montreal-qc (accessed 2026-12-31); LHR consultation fee policy not stated on `/pages/laser-hair-removal`.
- **Skin-Tone / Fitzpatrick Notes:**
  - Strong explicit melanin-rich skin focus on https://mlaesthetic.ca/pages/laser-hair-removal (accessed 2026-12-31): **"with particular attention to darker and melanin-rich skin. Our Cutera Nd:YAG laser uses a 1064 nm wavelength and can be an option for deeper skin tones, including Fitzpatrick skin types IV–VI."** Reviews sun exposure response and history of dark marks (PIH) after irritation; explicitly notes pseudofolliculitis/razor bumps and lists burn/pigment-change risks.
  - Peel page explicitly offers **Mandelic acid** and **ME LINE** depigmentation protocol suitable for a range of skin tones. Source: https://mlaesthetic.ca/pages/advanced-lightning-peel (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (explicit 1064nm Cutera Nd:YAG laser for Fitzpatrick IV–VI + mandelic acid / melanin-targeted peel protocol).
- **Consultation, Protocol & Follow-Up Notes:**
  - Consultation reviews goals, health history, skin response to sun, history of dark marks, hair colour/thickness, and provides written/verbal estimate plus prep (shaving, stopping waxing/plucking, reporting tanning/medications) and sun-protection aftercare. Source: https://mlaesthetic.ca/pages/laser-hair-removal (accessed 2026-12-31).
  - Comprehensive ME LINE peel aftercare regime (gentle wash, barrier creams, sunscreen, ME LINE home products after 3 days, 4-week repeat check). Source: https://mlaesthetic.ca/pages/advanced-lightning-peel (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `76` — Names Cutera Nd:YAG 1064nm laser, HydraFacial MD, and ME LINE/mandelic peel system; deducts slightly because exact Cutera model (e.g., CoolGlide/Excel HR) is unspecified.
  - `provider_credentials`: `null` — Names aesthetician founder Leïla Morisset, but no CMQ medical director is named and no provincial licensing (CMQ/OIIQ/OIIAQ) is verified.
  - `technique_protocol`: `70` — Documents sun/tanning/medication screening, PIH history review, pre-shave/no-wax prep, risk disclosure, and structured ME LINE peel aftercare; missing patch-test and cooling-method details for LHR.
  - `skin_tone_safety`: `90` — Dedicated melanin-rich skin focus with explicit 1064nm Cutera Nd:YAG for Fitzpatrick IV–VI, PIH/razor-bump screening, and mandelic acid / ME LINE depigmentation protocols.
  - `price_transparency`: `45` — Publishes two LHR package prices (regular and promo) on homepage, but `/pages/pricing` returns 404 and individual LHR zone, peel, and HydraFacial prices are not publicly listed.
  - `consultation_followup`: `68` — Offers free facial consultations, structured LHR consultation expectations, and detailed peel aftercare/4-week repeat schedule; LHR consultation fee and post-LHR follow-up policy not specified.
- **Missing Evidence:**
  - Exact Cutera Nd:YAG platform model and epidermal cooling mechanism.
  - Named CMQ-licensed medical director (if any) and verification of operator credentials.
  - Working public price menu (`/pages/pricing` returned 404 as of 2026-12-31).
  - LHR patch-testing protocol and LHR consultation fee disclosure.

---

## 10. Illuminate Laser Clinic (`illuminate-laser-clinic`)

- **Neighbourhood & Address (VERIFIED):** Saint-Henri — 4020 Rue Saint-Ambroise, Montreal, QC H4C 2C7. Sources: https://illuminatelaser.ca/ and https://illuminatelaser.ca/fr/ (accessed 2026-12-31).
- **Official Website:** https://illuminatelaser.ca/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). Full English site (https://illuminatelaser.ca/) and French site (https://illuminatelaser.ca/fr/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal` *(dedicated single-service laser hair removal clinic)*.
- **Exact Devices (Laser Hair Removal):**
  - **Alma Soprano ICE Platinum** (triple-wavelength simultaneous 755nm Alex + 810nm Speed diode + 1064nm YAG with SHR In-Motion technology and integrated contact cooling): Explicitly named as the clinic's sole platform on https://illuminatelaser.ca/ and https://illuminatelaser.ca/soprano-ice (accessed 2026-12-31).
- **Credentials:**
  - **Medical Director (site-published):** None named on website.
  - **Operators (site-published):** "certified laser technician, one client at a time" — individual technician name(s) and issuing certification body are not published. Sources: https://illuminatelaser.ca/, https://illuminatelaser.ca/contact, https://illuminatelaser.ca/services (accessed 2026-12-31).
  - **Registry check:** No CMQ physician or OIIQ nurse named; operator credentials **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Full per-session and package CAD pricing published on https://illuminatelaser.ca/ and https://illuminatelaser.ca/services (accessed 2026-12-31; all plus tax):
    - Single facial areas: **from $40 per session**; Full face bundle: **$90 per session**
    - Other single-area tiers: **$70, $90, $120, $140, $200, $250 per session**
    - Basic Full Body (underarms, full bikini/Brazilian, full arms, full legs): **$400 per session** (add face for **$30**)
    - Multi-session packages ("buy 5 and get 1 free"): **$450, $700, $900, $1,250, $1,400** (plus tax)
- **Skin-Tone / Fitzpatrick Notes:**
  - Explicitly states: "Three wavelengths (755nm, 810nm and 1064nm) let us treat the full range of skin tones... YAG 1064nm: low melanin absorption, the safe choice for darker skin tones." Also explicitly states limitations: "The exception is white, grey or red hair... Roughly 5% of people may not see the results they're hoping for." Sources: https://illuminatelaser.ca/ and https://illuminatelaser.ca/soprano-ice (accessed 2026-12-31).
  - Pre-treatment contraindications listed on https://illuminatelaser.ca/contact (accessed 2026-12-31): no sunburns or tanning beds within past 7 days; no Accutane within past 6 months. *(Note: Site claims Soprano ICE Platinum treats tanned skin, while contact page requires no sunburns/tanning beds within 7 days.)*
  - **`fitzpatrick_iv_vi_ready`:** `true` (verified Alma Soprano ICE Platinum featuring 1064nm Nd:YAG wavelength explicitly positioned for darker skin tones).
- **Consultation, Protocol & Follow-Up Notes:**
  - Applies cooling gel and protective eyewear before beginning; uses integrated contact cooling; notes temporary redness responds to aloe vera. Source: https://illuminatelaser.ca/ (accessed 2026-12-31).
  - Consultation fee/structure, patch-test policy, and formal medical oversight are not published on the website.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `85` — Explicitly names a single verifiable, current medical-grade triple-wavelength platform (Alma Soprano ICE Platinum: 755/810/1064nm with SHR integrated contact cooling).
  - `provider_credentials`: `null` — References a "certified laser technician" with no named practitioners, no certification issuer, and no named CMQ medical director.
  - `technique_protocol`: `68` — Documents eye protection, cooling gel, integrated contact cooling, 6-month Accutane and 7-day sunburn/tanning exclusions, and realistic non-responder disclosure (~5% / white-grey-red hair); missing patch-test and parameter-logging disclosures.
  - `skin_tone_safety`: `84` — Explicitly deploys 1064nm wavelength on Soprano ICE Platinum for darker skin tones and states hair-colour limits transparently (slight caution on tanned-skin marketing vs. standard 2-week UV avoidance).
  - `price_transparency`: `92` — Fully public per-session and 5+1 package CAD price menu published directly on homepage and `/services`.
  - `consultation_followup`: `null` — Direct text/call access to laser technician noted, but no formal consultation fee/structure or post-treatment follow-up policy is published.
- **Missing Evidence:**
  - Named operator(s), certification credentials, and whether any CMQ medical director oversees the clinic.
  - Patch-testing protocol and parameter charting policy.
  - Formal consultation structure/fee disclosure and post-treatment follow-up protocol.

---

## 11. Centre Esthétique Montréal (`centre-esthetique-montreal`)

- **Neighbourhood & Address (VERIFIED):** Two Island of Montreal locations — Old Montreal / Old Port (444 Sainte-Hélène St, Montréal, QC H2Y 2K7) and Ville-Marie / Village (1651 rue Atateken, Montréal, QC H2L 3L4). Sources: https://www.centreesthetiquemontreal.ca/ and https://www.centreesthetiquemontreal.ca/contact-us (accessed 2026-12-31).
- **Official Website:** https://www.centreesthetiquemontreal.ca/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). Full English site (https://www.centreesthetiquemontreal.ca/) and French site (https://www.centreesthetiquemontreal.ca/fr) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `injectables-neuromodulators`, `medical-facials-peels`. *(Also offers traditional microneedling with e-Derma Stamp/Twist — not RF — and Alexandrite/Nd:YAG laser pigmentation — not BBL/IPL.)*
- **Exact Devices (Laser Hair Removal):**
  - **Candela GentleMax Pro** (dual-wavelength **755 nm Alexandrite** + **1064 nm Nd:YAG** with built-in cooling): Explicitly named on https://www.centreesthetiquemontreal.ca/services/laser-hair-removal, with dedicated technology pages at https://www.centreesthetiquemontreal.ca/technology/alexandrite-laser and https://www.centreesthetiquemontreal.ca/technology/nd-yag-laser (accessed 2026-12-31).
  - *(Other named devices: Bela MD, JetPeel, Vivier chemical peels, e-Derma Stamp / Twist microneedling, Health Canada–approved medical-grade equipment, accessed 2026-12-31.)*
- **Credentials:**
  - **Physicians (site-published):** Site states "Our team of doctors, aestheticians and technicians" and that all injectable treatments (neuromodulators, fillers, skin boosters, hyperhidrosis, masseter) are **"performed exclusively by licensed physicians"** at both clinics; however, individual physician full names and CMQ numbers are not published on the fetched pages. Sources: https://www.centreesthetiquemontreal.ca/, https://www.centreesthetiquemontreal.ca/technology/neuromodulator (accessed 2026-12-31).
  - **Operators (site-published):** Certified laser therapists / medical aestheticians perform LHR and facials/peels. Source: https://www.centreesthetiquemontreal.ca/ (accessed 2026-12-31).
  - **Registry check:** No named physician/nurse identities published on site; CMQ/OIIQ licence status **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Full pay-per-session CAD price menu published on https://www.centreesthetiquemontreal.ca/prices and https://www.centreesthetiquemontreal.ca/services/laser-hair-removal (accessed 2026-12-31):
    - Upper Lip / Areola / Feet & Toes / Hands & Fingers / Abdomen Trail: **$55 / session**
    - Underarms: **$75 / session**
    - Bikini Line / Perianal: **$95 / session**
    - Full Bikini / Buttocks / Shoulders: **$125 / session**
    - Full Brazilian / 1/2 Arms / 1/2 Back / Full Chest / Full Abdomen: **$180 / session**
    - 1/2 Legs: **$235 / session**
    - Full Arms: **$290 / session**
    - Full Legs / Full Back: **$345 / session**
  - Consultation: **Free laser/aesthetic consultation** ("Book a Free Consultation"); **Physician consultation: $95**, **waived with same-day treatment**. Sources: https://www.centreesthetiquemontreal.ca/ and https://www.centreesthetiquemontreal.ca/prices (accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - Dedicated Nd:YAG page explicitly states: **"Yes, the Nd:YAG 1064nm wavelength is safe for darker skin. This technology has lower absorption by epidermal melanin, allowing energy to penetrate deeper while reducing the risk of pigmentation changes and epidermal injury."** Source: https://www.centreesthetiquemontreal.ca/technology/nd-yag-laser (accessed 2026-12-31).
  - Dedicated Alexandrite / pigmentation page honestly limits Alexandrite 755nm pigmentation treatments to lighter skin tones (**Fitzpatrick I–III**). Source: https://www.centreesthetiquemontreal.ca/services/laser-pigmentation (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (verified Candela GentleMax Pro with dedicated 1064nm Nd:YAG wavelength explicitly documented for darker skin tones, plus explicit Fitzpatrick I–III restriction on 755nm Alexandrite).
- **Consultation, Protocol & Follow-Up Notes:**
  - LHR protocol specifies shaving 24 hours prior, no waxing/plucking/threading/bleaching for 3 weeks, avoiding sun/self-tanners, pre-arrival intake forms (medications, pregnancy, sensitivities), protective eyewear, built-in cooling, and 24–48 hour post-care avoiding heat/saunas/intense exercise/sun + daily SPF. Source: https://www.centreesthetiquemontreal.ca/services/laser-hair-removal (accessed 2026-12-31).
  - Neuromodulator page notes full effect at 2 weeks and 3–6 month follow-up. Source: https://www.centreesthetiquemontreal.ca/technology/neuromodulator (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `90` — Verifiably deploys gold-standard Candela GentleMax Pro (755nm Alexandrite + 1064nm Nd:YAG) alongside Bela MD, JetPeel, and Vivier medical peels, explicitly noting Health Canada–approved equipment.
  - `provider_credentials`: `null` — Claims all injections are performed exclusively by licensed physicians and laser treatments by certified therapists, but does not name its physicians/medical director publicly; CMQ/OIIQ checks pending.
  - `technique_protocol`: `82` — Detailed pre/post-care protocols, pre-arrival medical intake forms, protective eyewear, built-in cooling, wavelength separation by skin type, and prescription medical evaluation before neuromodulators; missing explicit patch-test and hyaluronidase disclosures.
  - `skin_tone_safety`: `92` — Gold-standard dual-wavelength 755nm + 1064nm GentleMax Pro with dedicated clinical rationale for 1064nm on darker skin tones and honest Fitzpatrick I–III restriction on 755nm pigmentation treatments.
  - `price_transparency`: `95` — Exhaustive public CAD pay-per-session menu across all LHR zones, injectables ($13/unit), physician consultation ($95, waived same day), Bela MD ($170–$300), JetPeel ($170), Vivier facial ($170), and chemical peels ($180+).
  - `consultation_followup`: `80` — Free aesthetic consultations, transparent $95 physician consultation fee waived with same-day treatment, detailed pre/post-care instructions, and documented maintenance timelines.
- **Missing Evidence:**
  - Public names and CMQ licence numbers of the clinic's medical director and injecting physicians.
  - Explicit LHR patch-testing protocol and injectable emergency hyaluronidase disclosure.

---

## 12. Aime-toi (M-TOI) (`aime-toi-m-toi`)

- **Neighbourhood & Address (VERIFIED):** Centre-Sud / Plateau-Mont-Royal — 3535 Av. Papineau, local 3, Montréal, QC H2K 4J9. Sources: https://www.m-toi.com/ and https://www.m-toi.com/a-propos/ (accessed 2026-12-31).
- **Official Website:** https://www.m-toi.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["FR", "EN"]` (`bilingual: true`). Francophone-primary site (https://www.m-toi.com/) with English overview page (https://www.m-toi.com/en/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `bbl-ipl-photofacial`. *(Dedicated laser hair removal and Lumecca IPL studio; explicitly states it is an aesthetic salon, not a medical clinic.)*
- **Exact Devices (Laser Hair Removal):**
  - **InMode Triton** (triple-wavelength platform combining **755 nm Alexandrite**, **810 nm Diode**, and **1064 nm Nd:YAG** with continuous integrated cooling): Explicitly named on https://www.m-toi.com/, https://www.m-toi.com/epilation-laser/epilation-laser-montreal/, and https://www.m-toi.com/epilation-laser/epilation-laser-peau-foncee/ (accessed 2026-12-31).
  - *(Second named platform: InMode Lumecca IPL at https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/, accessed 2026-12-31.)*
- **Credentials:**
  - **Medical Director (site-published):** **None — explicitly disclosed.** Site states transparently: *"Non. Aime-toi est un salon esthétique, pas une clinique médicale. Si votre peau demande d'abord l'avis d'un dermatologue, nous vous le dirons franchement à la consultation gratuite."* Source: https://www.m-toi.com/a-propos/ (accessed 2026-12-31).
  - **Operators (site-published):** Ruslana and Julia — certified aestheticians with >7 years laser hair removal experience; site states diploma in aesthetics, Soins personnels Québec professional standard (recognized by Commission des partenaires du marché du travail), InMode Triton certified training, and laser hair removal certification (surnames not published). Source: https://www.m-toi.com/a-propos/ (accessed 2026-12-31).
  - **Registry check:** Not a CMQ/OIIQ-regulated medical clinic (aesthetic salon); operator diplomas/certificates **unverified** via external registry as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Complete public CAD per-session and multi-zone package menu published on https://www.m-toi.com/epilation-laser/prix-epilation-laser/ and https://www.m-toi.com/epilation-laser/comment-economiser-sur-epilation-laser/ (accessed 2026-12-31; "pas de prix 'sur consultation'"):
    - Zones from **$30 to $200 / session**: e.g., Upper lip / small face from **$50**, Underarms **$55**, Shoulders **$90**, Bikini line **$110**, Full Brazilian / Torso **$150**, Half legs **$160**, Full legs / Full back **$200**
    - Multi-zone packages per session: Underarms + bikini **$155** (reg. $205); Underarms + bikini + half legs **$222** (reg. $365); Underarms + bikini + full legs **$280** (reg. $405); Full body + face **$459**
    - Explicit **no skin-tone surcharge**: *"Nd:YAG pour les phototypes V–VI — même tarif, sans supplément."* Source: https://www.m-toi.com/ (accessed 2026-12-31).
    - Consultation: **Free and without obligation**, with written total-cost estimate. Source: https://www.m-toi.com/epilation-laser/prix-epilation-laser/ (accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - Dedicated dark-skin page (https://www.m-toi.com/epilation-laser/epilation-laser-peau-foncee/, accessed 2026-12-31) details **Fitzpatrick I–VI** mapping on InMode Triton: Alexandrite 755nm for light skin, Diode 810nm for medium skin, **Nd:YAG 1064nm** for dark skin (Fitzpatrick IV–VI) with lower epidermal melanin absorption; explicitly screens for keloid history, post-injury dark marks (PIH), lightening products, recent tanning (2 weeks), and photosensitizing medications.
  - On its Lumecca IPL page (https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/, accessed 2026-12-31), explicitly restricts IPL to **phototypes I–IV** (non-tanned 4 weeks) and **explicitly refuses Lumecca for Fitzpatrick V–VI, melasma, tanned skin, or undiagnosed suspicious lesions**, referring to a physician.
  - **`fitzpatrick_iv_vi_ready`:** `true` (exemplary primary-sourced 1064nm Nd:YAG Triton protocol for Fitzpatrick IV–VI with zero surcharge AND explicit refusal/redirection for IPL on Fitzpatrick V–VI and melasma).
- **Consultation, Protocol & Follow-Up Notes:**
  - Free no-obligation consultation includes Fitzpatrick evaluation, wavelength selection, **patch test on a small area when needed** (*"test sur une petite zone si nécessaire"*), and written session/price estimate; 6–8 sessions spaced 4–8 weeks; protective eyewear + integrated Triton cooling; clear 24h shave / 4-week no-wax / 2-week no-sun prep and 24–48h post-care. Sources: https://www.m-toi.com/epilation-laser/epilation-laser-montreal/ and https://www.m-toi.com/photorajeunissement/lumecca-ipl-montreal/ (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `88` — Deploys two current-generation, verifiable InMode platforms (Triton triple-wavelength 755/810/1064nm + Lumecca IPL) with integrated cooling.
  - `provider_credentials`: `null` — Transparently discloses it is an aesthetic salon with no on-site physician/medical director (run by two named certified aestheticians Ruslana & Julia); external verification of certifications pending and absence of CMQ medical director is a key structural factor for Muse to weigh under `data/rubric.json`.
  - `technique_protocol`: `84` — Exemplary transparency on Fitzpatrick assessment, patch testing (both Triton and mandatory first-session Lumecca test pulse), eyewear, 4-week no-wax / 2-week no-sun prep, keloid/PIH/medication screening, and explicit referral of undiagnosed lesions/melasma to physicians.
  - `skin_tone_safety`: `95` — Benchmark skin-tone honesty: dedicated Nd:YAG 1064nm protocol for Fitzpatrick IV–VI at zero surcharge on Triton, combined with strict refusal of Lumecca IPL on Fitzpatrick V–VI and melasma with physician referral.
  - `price_transparency`: `98` — Industry-leading transparency: complete public CAD per-session and package price tables for both Triton LHR and Lumecca IPL, 6–8 session total cost calculators, free consultation, and written quotes before payment.
  - `consultation_followup`: `82` — Free, unpressured consultations with written plans/quotes and clear pre/post-care instructions; deducts slightly because formal post-procedure follow-up check-in window is not detailed beyond ongoing session cadence.
- **Missing Evidence:**
  - Surnames and verifiable certificates of aestheticians Ruslana and Julia; no CMQ physician oversight (explicitly disclosed by clinic as an aesthetic salon).
  - Formal post-treatment adverse-event escalation / follow-up timeframe.

---

## 13. Mediluxe (`mediluxe-montreal`)

- **Neighbourhood & Address (VERIFIED):** Two Island of Montreal locations — Little Burgundy / Griffintown (2360 Rue Notre-Dame Ouest, Suite 200, Montréal, QC H3J 1N4) and Côte-Saint-Luc / Décarie (6900 Boulevard Décarie, Côte-Saint-Luc, QC H3X 2T5). Source: https://www.mediluxe.ca/nos-cliniques (accessed 2026-12-31).
- **Official Website:** https://www.mediluxe.ca/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["FR", "EN"]` (`bilingual: true`). French default site (https://www.mediluxe.ca/) and English site (https://www.mediluxe.ca/en/) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `rf-microneedling`, `injectables-neuromodulators`, `bbl-ipl-photofacial`, `medical-facials-peels`.
- **Exact Devices (Laser Hair Removal):**
  - **Elite iQ** (dual-wavelength laser platform; site states Health Canada & FDA approved, combining wavelengths for multiple skin tones including darker complexions): Explicitly named on https://www.mediluxe.ca/services/epilation-laser (accessed 2026-12-31). *(Note: Manufacturer Cynosure is implied by the Elite iQ brand name, though clinic text refers to "le laser Elite IQ".)*
  - *(Other named platforms: Viora IPL at https://www.mediluxe.ca/services/photorajeunissement-ipl, Hydrafacial at https://www.mediluxe.ca/services/facial, EnerJet 2.0, CoolSculpting, EMSCULPT, CO₂ laser; RF microneedling device model is NOT named on https://www.mediluxe.ca/services/microneedling-rf, accessed 2026-12-31.)*
- **Credentials:**
  - **Medical Directors (site-published):** Dr Alexander Nguyen ("Dr Alex") — Directeur médical Mediluxe Notre-Dame; Dr Anna Davidson — Directrice médicale Mediluxe Décarie; Dre Emilie Parenteau — Médecin généraliste. Source: https://www.mediluxe.ca/nos-cliniques (accessed 2026-12-31).
  - **Operators (site-published):** Julianna Lim (Infirmière injectrice), Trish Nguyen (Infirmière), Melissa Nguyen & Gabriela Diez Gutierrez (Esthéticiennes médicales). Clinic also runs CMQ-aligned injectable training programs for physicians, nurses, and dentists. Sources: https://www.mediluxe.ca/nos-cliniques and https://www.mediluxe.ca/formations/medecins (accessed 2026-12-31).
  - **Registry check:** CMQ licence status for Dr Alexander Nguyen, Dr Anna Davidson, Dre Emilie Parenteau and OIIQ licence status for Julianna Lim and Trish Nguyen **unverified** as of 2026-12-31.
- **Pricing (VERIFIED):**
  - Laser hair removal: **$550 pour le corps entier** (CAD, full body; individual zone prices not published on page). Source: https://www.mediluxe.ca/services/epilation-laser (accessed 2026-12-31).
  - Consultation: **Free consultation** (*"consultation gratuite"*). Source: https://www.mediluxe.ca/ (accessed 2026-12-31).
  - *(Other published CAD prices: RF microneedling $899 + tx / session; Neuromodulators $10–$13 / unit; Facial fillers $600 + tx / syringe; Chemical peels $199 / peel; Viora IPL: no price published on `/services/photorajeunissement-ipl`.)*
- **Skin-Tone / Fitzpatrick Notes:**
  - LHR page states: *"Le laser Elite IQ utilise une combinaison de longueurs d'onde adaptées à différents types de peau et de poils, ce qui permet de traiter efficacement une large gamme de patients, y compris ceux ayant des teints plus foncés ou des poils plus clairs."* Source: https://www.mediluxe.ca/services/epilation-laser (accessed 2026-12-31).
  - Viora IPL page explicitly lists **"Peau très foncée ou bronzée"** and **"Antécédents de cancer de la peau ou lésions suspectes"** as contraindications. Source: https://www.mediluxe.ca/services/photorajeunissement-ipl (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `true` (Elite iQ dual-wavelength system explicitly stated for darker skin tones + honest exclusion of very dark/tanned skin for Viora IPL; note clinic does not explicitly spell out "1064nm Nd:YAG" or "Fitzpatrick I–VI" on the LHR page).
- **Consultation, Protocol & Follow-Up Notes:**
  - Free initial consultation across services; every service page documents a 3-step Consultation → Treatment → Results & Follow-up flow; neuromodulator page notes full effects at 2 weeks with post-treatment instructions and follow-up; body filler page notes 4–6 week post-treatment follow-up. Sources: https://www.mediluxe.ca/services/epilation-laser, `/services/neuromodulateurs`, `/services/agents-de-comblement-corporels` (accessed 2026-12-31).
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `76` — Names Elite iQ (Health Canada/FDA approved), Viora IPL, and Hydrafacial, plus Botox/Dysport/Letybo; deducts because RF microneedling device model and chemical peel acid lines are unnamed on service pages.
  - `provider_credentials`: `null` — Names 3 physicians (including site-specific medical directors Dr Alexander Nguyen & Dr Anna Davidson), 2 nurses, and 2 medical aestheticians, but CMQ/OIIQ licence checks are pending.
  - `technique_protocol`: `68` — Documents contraindication lists (keloids, active skin disease, bleeding disorders, suspicious lesions), consultation assessments, and post-treatment follow-up; lacks published patch-test, cooling-calibration, numbing, and emergency hyaluronidase disclosures.
  - `skin_tone_safety`: `75` — Explicitly notes Elite iQ multi-wavelength suitability for darker skin tones and excludes very dark/tanned skin from Viora IPL; missing explicit Fitzpatrick IV–VI numbering, 1064nm confirmation, and melasma screening disclosures.
  - `price_transparency`: `78` — Publishes clear CAD pricing for most services (LHR $550 full body, RF microneedling $899+tx, neuromodulators $10–$13/unit, fillers $600+tx/syringe, peels $199) and free consultations; missing per-zone LHR breakdown and IPL/HydraFacial prices.
  - `consultation_followup`: `76` — Free consultations and documented post-treatment follow-up commitment across all service pages (including 2-week neuromodulator results check and 4–6 week filler evaluation).
- **Missing Evidence:**
  - Individual-zone LHR prices, Viora IPL prices, and HydraFacial prices.
  - Exact RF microneedling device model and needle type (insulated vs. non-insulated).
  - Explicit confirmation of 1064nm wavelength/Skintel melanin reader usage on Elite iQ and LHR patch-testing protocol.
  - Active CMQ/OIIQ licence verification for named physicians and nurses.

---

## 14. Clinique NovoMédic (`clinique-novomedic`)

- **Neighbourhood & Address (VERIFIED):** Saint-Laurent — 1605 Boulevard Marcel-Laurin, Suite 270, Saint-Laurent, QC H4R 0B7. Sources: https://www.cliniquenovomedic.com/contact and https://www.cliniquenovomedic.com/botulinum-toxin (accessed 2026-12-31).
- **Official Website:** https://www.cliniquenovomedic.com/ (accessed 2026-12-31).
- **Languages / Bilingual (VERIFIED):** `["EN", "FR"]` (`bilingual: true`). Dedicated English and French pages across the site (e.g., `/about-us` and `/a-propos-nous`, `/laser-hair-removal-montreal` and `/epilation-laser-montreal`) (accessed 2026-12-31).
- **Verified Services Offered:** `laser-hair-removal`, `injectables-neuromodulators`, `medical-facials-peels`. *(Does NOT list RF microneedling or BBL/IPL photofacial.)*
- **Exact Devices (Laser Hair Removal):**
  - **Lumenis LightSheer with ChillTip™ Technology** (diode laser with continuous pre- and intra-treatment contact cooling): Explicitly named on https://www.cliniquenovomedic.com/laser-hair-removal-montreal and https://www.cliniquenovomedic.com/epilation-laser-montreal (accessed 2026-12-31).
  - *(Other named products: Botox®, Dysport®, Xeomin®, Nuceiva®; Juvéderm®, Restylane®, Teosyal®, Amalian®, Sculptra®, Radiesse®; AlumierMD / AHA / TCA chemical peels; truSculpt® iD; EMSCULPT®, accessed 2026-12-31.)*
- **Credentials:**
  - **Medical Director (site-published):** Dr. George Kannab-Ayda — Medical Director; site states licensed physician and pediatrician practicing in Montreal who expanded into medical aesthetics; founder, owner, and instructor of Montreal Aesthetics Academy (MASA). Sources: https://www.cliniquenovomedic.com/about-us and https://www.cliniquenovomedic.com/botulinum-toxin (accessed 2026-12-31).
  - **Operators (site-published):** "A physician or a trained nurse, under Dr. Kannab-Ayda's medical direction" for injectables (LHR operator roles not specifically named on LHR page). Sources: https://www.cliniquenovomedic.com/botulinum-toxin and https://www.cliniquenovomedic.com/derma-fillers-montreal (accessed 2026-12-31).
  - **Registry check:** CMQ licence status for Dr. George Kannab-Ayda and OIIQ status for nursing staff **unverified** as of 2026-12-31 (note medical director's published base specialty is pediatrics).
- **Pricing (VERIFIED):**
  - **Laser hair removal pricing:** **No published pricing found on clinic website as of 2026-12-31** for laser hair removal or chemical peels.
  - **Published injectable & consultation pricing (CAD):** Botox® **$12/unit**, Dysport® **$4/unit**, Xeomin® **$10/unit**, Nuceiva® **$12/unit** (https://www.cliniquenovomedic.com/botox-price-montreal); Dermal fillers **$500 (0.5 ml)**, **$850 (1 ml)**, **$1,600 (2 ml)**; **Medical consultation: $150**, paid at booking and **deducted from the cost of treatment** (https://www.cliniquenovomedic.com/derma-fillers-montreal, accessed 2026-12-31).
- **Skin-Tone / Fitzpatrick Notes:**
  - LHR pages do NOT state Fitzpatrick skin-type range, darker-skin protocols, or whether a 1064nm wavelength is available (LightSheer is a diode laser platform). Sources: https://www.cliniquenovomedic.com/laser-hair-removal-montreal and https://www.cliniquenovomedic.com/epilation-laser-montreal (accessed 2026-12-31).
  - Chemical peel page mentions AHA, TCA, phenol, and AlumierMD without published Fitzpatrick IV–VI guidance. Source: https://www.cliniquenovomedic.com/chemical-peel-montreal (accessed 2026-12-31).
  - **`fitzpatrick_iv_vi_ready`:** `false` (no primary-sourced evidence of 1064nm Nd:YAG, insulated RF tips, or explicit Fitzpatrick IV–VI-safe peel protocols published on the website).
- **Consultation, Protocol & Follow-Up Notes:**
  - Every treatment starts with a medical consultation ($150, credited toward treatment) including health questionnaire, contraindication check, written treatment plan & cost before treatment, and informed consent. Patients may ask to inspect Health Canada–licensed product labels prior to filler injection. **Follow-up visit offered 2 to 4 weeks after injectable treatment.** Sources: https://www.cliniquenovomedic.com/botulinum-toxin and https://www.cliniquenovomedic.com/derma-fillers-montreal (accessed 2026-12-31).
  - LHR uses ChillTip™ continuous contact cooling; LHR patch testing and post-LHR follow-up specifics are not published.
- **Provisional Dimension Scores (Clinic-Level, Evidence-Bound):**
  - `device_generation`: `82` — Names Lumenis LightSheer (ChillTip™), 4 Health Canada–licensed neuromodulators, 6 named licensed dermal filler/biostimulator brands (with label inspection offered), and AlumierMD peels.
  - `provider_credentials`: `null` — Names Medical Director Dr. George Kannab-Ayda (physician/pediatrician), but active CMQ licence verification and operator credentials are unverified.
  - `technique_protocol`: `82` — Strong clinical governance disclosures: mandatory health questionnaire, contraindication screening, written treatment plan & informed consent before treatment, product-label inspection before injection, and ChillTip™ cooling; missing LHR patch-test and hyaluronidase disclosures.
  - `skin_tone_safety`: `null` — Missing published Fitzpatrick I–VI policy, darker-skin LHR suitability (LightSheer diode only), and melasma/PIH peel screening disclosures.
  - `price_transparency`: `74` — Transparent per-unit pricing across all 4 neuromodulator brands ($4–$12/unit), per-syringe filler pricing ($500–$1,600), and explicit $150 credited consultation fee; deducts because LHR and chemical peel prices are not published.
  - `consultation_followup`: `88` — Exemplary transparency: mandatory medical consultation ($150 credited), written quotes before consent, realistic non-guarantee disclaimers, and explicit 2–4 week follow-up visit offered after injectables.
- **Missing Evidence:**
  - Published pricing for laser hair removal and chemical peels.
  - Fitzpatrick I–VI skin-tone suitability and contraindications for LightSheer LHR and chemical peels.
  - LHR operator credentials, patch-testing protocol, and injectable emergency hyaluronidase policy.
  - Active CMQ/OIIQ registry verification for Dr. George Kannab-Ayda and nursing staff.
