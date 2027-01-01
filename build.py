#!/usr/bin/env python3
"""
Clarté Index — Zero-Dependency Static Site Generator (MVP)
Reads JSON data from ./data and builds a deploy-ready static site in ./dist
for Cloudflare Pages, Vercel, or Netlify.

Usage:
    python3 build.py
    SITE_URL=https://yourdomain.ca python3 build.py
"""

from __future__ import annotations

import html
import json
import os
import re
import shutil
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
DIST_DIR = ROOT / "dist"
SITE_URL = os.environ.get("SITE_URL", "https://clarteindex.ca").rstrip("/")
BUILD_DATE = date.today().isoformat()

MISSION_ONE_LINE = (
    "Clarté Index puts every treatment under a microscope. We examine exactly what each clinic "
    "is offering — the device and its generation, the hands operating it, the protocol, the price — "
    "and what that treatment will actually do to the body, so anyone can decide with clarity "
    "before anyone touches their skin."
)

MISSION_ONE_LINE_FR = (
    "Clarté Index passe chaque traitement au microscope. Nous examinons exactement ce que chaque "
    "clinique propose — l'appareil et sa génération, les mains qui l'utilisent, le protocole, le prix — "
    "ainsi que l'effet réel du traitement sur le corps, afin que chacun puisse décider avec clarté "
    "avant que quiconque ne touche à sa peau."
)

MONTREAL_REGULATORY_NOTE_FR = (
    "Au Québec, les titres de compétence des praticiens sont régis par le Collège des médecins du "
    "Québec (CMQ) et l'Ordre des infirmières et infirmiers du Québec (OIIQ). Ce répertoire est "
    "fourni strictement à des fins de comparaison éducative et ne constitue pas un avis médical."
)

RUBRIC_POLICY_FR = (
    "Les classements organiques sur Clarté Index ne peuvent être achetés, accélérés ni influencés "
    "par la publicité, les partenariats d'affiliation ou les commandites de cliniques. Les "
    "emplacements commandités optionnels sont visiblement séparés des résultats organiques et "
    "clairement identifiés comme Placement payant."
)

RUBRIC_DIM_FR = {
    "device_generation": {
        "label": "Appareil et génération",
        "description": "Évalue si la clinique déploie des plateformes médicales actuelles homologuées par Santé Canada avec consommables d'origine (OEM) vérifiables plutôt que des équipements dépassés ou ambigus.",
    },
    "provider_credentials": {
        "label": "Qualifications des praticiens",
        "description": "Vérifie le statut actif du permis du praticien traitant et du directeur médical (CMQ / OIIQ au Québec), la structure de supervision clinique et la divulgation des formations spécialisées.",
    },
    "technique_protocol": {
        "label": "Technique et profondeur des protocoles",
        "description": "Évalue les protocoles documentés : consignation des paramètres, personnalisation de la profondeur ou des longueurs d'onde par zone, tests cutanés, consentement éclairé et préparation aux urgences.",
    },
    "skin_tone_safety": {
        "label": "Sécurité et phototypes",
        "description": "Évalue la disponibilité d'options sécuritaires pour les phototypes Fitzpatrick I à VI (p. ex. Nd:YAG 1064 nm, embouts RF isolés, peelings doux pour la mélanine) et la communication honnête des contre-indications.",
    },
    "price_transparency": {
        "label": "Transparence des prix",
        "description": "Mesure si des tarifs de départ clairs, des fourchettes de forfaits ou des politiques sur les frais de consultation sont publiés publiquement avant la prise de rendez-vous.",
    },
    "consultation_followup": {
        "label": "Consultation et suivi",
        "description": "Évalue la rigueur de l'évaluation préalable, l'éducation sans pression, les consignes documentées de soins post-traitement et l'accessibilité du suivi à deux semaines ou après l'intervention.",
    },
}

LANG_LABELS = {
    "EN": "English",
    "FR": "French",
    "ZH": "Chinese",
}

COMPARE_SERVICE_SLUGS = [
    "injectables-neuromodulators",
    "dermal-fillers",
    "laser-hair-removal",
    "rf-microneedling",
]

DEVICE_PAGES_SPEC: list[dict[str, Any]] = [
    {
        "slug": "gentlemax-pro-vs-triton-vs-soprano-ice",
        "path": "/montreal/devices/gentlemax-pro-vs-triton-vs-soprano-ice/",
        "service_slug": "laser-hair-removal",
        "title": "GentleMax Pro vs. InMode Triton vs. Alma Soprano ICE in Montreal | Clarté Index",
        "h1": "Candela GentleMax Pro vs. InMode Triton vs. Alma Soprano ICE Platinum in Montreal",
        "description": "Compare Candela GentleMax Pro, InMode Triton, and Alma Soprano / Soprano ICE Platinum across verified Montreal laser hair removal clinics — wavelengths stated in clinic data, Fitzpatrick IV–VI notes, and published CAD pricing.",
        "lead": (
            "Comparing the three multi-clinic laser hair removal platforms verified in Montreal clinic data — "
            "Candela GentleMax Pro, InMode Triton, and Alma Soprano / Soprano ICE Platinum — paired directly "
            "with the Montreal clinics listing each platform, skin-tone disclosures, and published CAD rates."
        ),
        "platforms": [
            {
                "name": "Candela GentleMax Pro",
                "pattern": r"gentlemax\s+pro",
                "playbook_attrs": "Playbook Section 3 wavelength enumeration: 755nm Alexandrite + 1064nm Nd:YAG.",
            },
            {
                "name": "InMode Triton",
                "pattern": r"\btriton\b",
                "playbook_attrs": "Playbook Section 3 wavelength enumeration: 755nm Alexandrite, 810nm Diode, 1064nm Nd:YAG.",
            },
            {
                "name": "Alma Soprano / Soprano ICE Platinum",
                "pattern": r"\bsoprano\b",
                "playbook_attrs": "Playbook Section 3 wavelength enumeration: 755nm Alexandrite, 810nm Diode, 1064nm Nd:YAG.",
            },
        ],
    },
    {
        "slug": "morpheus8-vs-sylfirm-x-vs-potenza",
        "path": "/montreal/devices/morpheus8-vs-sylfirm-x-vs-potenza/",
        "service_slug": "rf-microneedling",
        "title": "Morpheus8 vs. Sylfirm X vs. Potenza (INTRAcel & Infini) in Montreal | Clarté Index",
        "h1": "InMode Morpheus8 vs. Sylfirm X vs. Potenza (with INTRAcel & Infini) in Montreal",
        "description": "Compare InMode Morpheus8, Sylfirm X, Potenza, INTRAcel, and Infini across verified Montreal RF microneedling clinics — platform details stated in clinic data, skin-tone/melasma notes, and published CAD session pricing.",
        "lead": (
            "Comparing all five named RF microneedling platforms verified in Montreal clinic data — "
            "InMode Morpheus8, Sylfirm X™, Potenza™, INTRAcel™, and Infini™ — showing which Montreal clinics "
            "list each system, platform attributes stated in clinic records, skin-tone disclosures, and published CAD rates."
        ),
        "platforms": [
            {
                "name": "InMode Morpheus8",
                "pattern": r"morpheus8",
                "playbook_attrs": None,
            },
            {
                "name": "Sylfirm X™",
                "pattern": r"sylfirm\s*x",
                "playbook_attrs": None,
            },
            {
                "name": "Potenza™",
                "pattern": r"potenza",
                "playbook_attrs": None,
            },
            {
                "name": "INTRAcel™",
                "pattern": r"intracel",
                "playbook_attrs": None,
            },
            {
                "name": "Infini™",
                "pattern": r"\binfini\b",
                "playbook_attrs": None,
            },
        ],
    },
]

SERVICE_TO_DEVICE_PAGE = {
    spec["service_slug"]: spec for spec in DEVICE_PAGES_SPEC
}


def strip_urls_for_matching(text: str) -> str:
    return re.sub(r"https?://[^\s,)\]]+|/[a-z0-9/_-]+", " ", text, flags=re.I)


def split_outside_parens(text: str, delim: str = ";") -> list[str]:
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    for ch in text:
        if ch == "(":
            depth += 1
            buf.append(ch)
        elif ch == ")":
            depth = max(0, depth - 1)
            buf.append(ch)
        elif depth == 0 and ch == delim:
            seg = "".join(buf).strip()
            if seg:
                parts.append(seg)
            buf = []
        else:
            buf.append(ch)
    tail = "".join(buf).strip()
    if tail:
        parts.append(tail)
    return parts


def split_sentences_outside_parens(text: str) -> list[str]:
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    n = len(text)
    i = 0
    while i < n:
        ch = text[i]
        if ch == "(":
            depth += 1
            buf.append(ch)
        elif ch == ")":
            depth = max(0, depth - 1)
            buf.append(ch)
        elif (
            depth == 0
            and ch == "."
            and i + 2 < n
            and text[i + 1] == " "
            and text[i + 2].isupper()
            and not "".join(buf[-3:]).endswith("Dr")
            and not "".join(buf[-4:]).endswith("Dre")
        ):
            buf.append(ch)
            seg = "".join(buf).strip()
            if seg:
                parts.append(seg)
            buf = []
            i += 1
        else:
            buf.append(ch)
        i += 1
    tail = "".join(buf).strip()
    if tail:
        parts.append(tail)
    return parts


def count_non_null_scores(clinic: dict[str, Any], rubric: dict[str, Any]) -> int:
    scores = clinic.get("scores", {})
    return sum(1 for dim in rubric["dimensions"] if scores.get(dim["key"]) is not None)


def clinic_data_tier(clinic: dict[str, Any], rubric: dict[str, Any]) -> str:
    return "A" if count_non_null_scores(clinic, rubric) >= 4 else "B"


def sort_clinics_by_tier_and_name(
    clinics: list[dict[str, Any]], rubric: dict[str, Any]
) -> list[dict[str, Any]]:
    return sorted(
        clinics,
        key=lambda c: (0 if clinic_data_tier(c, rubric) == "A" else 1, c["name"].lower()),
    )


def split_pricing_clauses(text: str) -> list[str]:
    raw_parts: list[str] = []
    for semi in split_outside_parens(text, ";"):
        for sent in split_sentences_outside_parens(semi):
            m = re.match(r"^([^$]*?\)):\s+(.*)$", sent)
            if m:
                raw_parts.append(m.group(2).strip())
            else:
                raw_parts.append(sent.strip())
    return [p for p in raw_parts if p]


SVC_PRICE_PATTERNS: dict[str, list[str]] = {
    "injectables-neuromodulators": [
        r"\bneuromodulator",
        r"\bbotox\b",
        r"\bdysport\b",
        r"\bxeomin\b",
        r"\bnuceiva\b",
        r"\bboey\b",
        r"\bmasseter\b",
    ],
    "dermal-fillers": [
        r"\bdermal\s+filler",
        r"\bha\s+dermal\s+filler",
        r"\blip/dermal\s+filler",
        r"\bfacial\s+dermal\s+filler",
        r"\bfillers?\b",
        r"\bliquid\s+facelift\b",
    ],
    "laser-hair-removal": [
        r"\blaser\s+hair\s+removal\b",
        r"\blhr\b",
        r"\badvanced\s+hair\s+removal\b",
        r"\btriton\s+lhr\b",
        r"\bunderarms?\b",
        r"\bbikini\b",
        r"\bbrazilian\b",
        r"\bfull\s+body\b",
        r"\bfull\s+legs?\b",
        r"\bsingle\s+facial\s+areas\b",
        r"\bsingle-area\s+tiers\b",
        r"\bbuy\s+5\s+get\s+1\s+free\b",
        r"\bzero\s+surcharge\s+for\s+nd:yag\b",
    ],
    "rf-microneedling": [
        r"\brf\s+microneedling\b",
        r"\bmorpheus8\b",
        r"\bsylfirm\s*x",
        r"\bintracel\b",
        r"\bpotenza\b",
        r"\binfini\b",
    ],
}


def extract_service_price(clinic: dict[str, Any], svc_slug: str) -> str:
    notes = (clinic.get("pricing_notes") or "").strip()
    if not notes or re.match(r"^No published pricing found", notes, re.I):
        return "Not published"
    if clinic.get("services") == [svc_slug]:
        clauses = split_pricing_clauses(notes)
        matched = [c for c in clauses if "$" in c]
        return "; ".join(matched) if matched else "Not published"

    clauses = split_pricing_clauses(notes)
    pats = SVC_PRICE_PATTERNS.get(svc_slug, [])
    matched: list[str] = []
    is_regular_trial = bool(re.search(r"Regular\s*/\s*Trial", notes, re.I))
    for cl in clauses:
        has_dollar = "$" in cl
        is_surcharge_note = (
            svc_slug == "laser-hair-removal"
            and bool(re.search(r"zero\s+surcharge\s+for\s+nd:yag", cl, re.I))
        )
        if not has_dollar and not is_surcharge_note:
            continue
        if re.match(
            r"^(Consultations?|Medical consultation|Physician consultation|Nurse Aesthetic Consultation|Post-treatment|Complimentary|VISIA)",
            cl,
            re.I,
        ):
            continue
        if svc_slug == "injectables-neuromodulators" and "Dermal fillers" in cl and "Neuromodulators" in cl:
            cl = cl.split(", Dermal fillers")[0].strip()
        elif svc_slug == "dermal-fillers" and "Dermal fillers" in cl and "Neuromodulators" in cl:
            cl = cl[cl.index("Dermal fillers"):].strip()
        if (
            svc_slug == "laser-hair-removal"
            and re.search(
                r"\b(lumecca|bbl\s+hero|bbl\s+forever|morpheus8|peels?|hydrafacial|skinceuticals|m22)\b",
                cl,
                re.I,
            )
            and not re.search(r"\b(hair\s+removal|lhr)\b", cl, re.I)
        ):
            continue
        if (
            svc_slug == "dermal-fillers"
            and re.search(r"\b(botox|neuromodulator)\b", cl, re.I)
            and not re.search(r"\bfiller", cl, re.I)
        ):
            continue
        if any(re.search(p, cl, re.I) for p in pats):
            matched.append(cl)
    if not matched:
        return "Not published"
    out = "; ".join(matched)
    if is_regular_trial and "/" in out and "Regular / Trial" not in out:
        out = f"Regular / Trial: {out}"
    return out


def extract_service_devices(clinic: dict[str, Any], svc_slug: str) -> tuple[bool, list[str]]:
    """Return (is_model_unnamed, verbatim_matching_device_entries)."""
    devs = clinic.get("devices", [])
    hits: list[str] = []
    if svc_slug == "laser-hair-removal":
        pat = r"(laser\s+hair\s+removal|hair\s+removal|gentlemax|triton|soprano|lightsheer|cutera\s+nd:yag|elite\s+iq|diode\s+laser)"
    elif svc_slug == "rf-microneedling":
        pat = r"(rf\s+microneedling|morpheus8|sylfirm\s*x|intracel|potenza|infini|microneedling-rf)"
    elif svc_slug == "injectables-neuromodulators":
        pat = r"(neuromodulator|botulinum\s+toxin|botox|dysport|xeomin|nuceiva|letybo|boey)"
    elif svc_slug == "dermal-fillers":
        pat = r"(dermal\s+filler|dermal/lip\s+filler|ha\s+filler|fillers/biostimulators|juv[eé]derm|restylane|teosyal|amalian)"
    else:
        pat = r"$^"

    for d in devs:
        d_clean = strip_urls_for_matching(d)
        if svc_slug == "rf-microneedling" and "excluded from rf-microneedling" in d.lower():
            continue
        if re.search(pat, d_clean, re.I):
            hits.append(d)

    if not hits:
        return (True, [])

    joined_clean = strip_urls_for_matching(" ".join(hits)).lower()
    unnamed = False
    if svc_slug == "laser-hair-removal":
        if any(
            k in joined_clean
            for k in ["manufacturer/model unnamed", "not named", "exact cutera model unnamed"]
        ):
            unnamed = True
    elif svc_slug == "rf-microneedling":
        if "not named" in joined_clean or "unnamed" in joined_clean:
            unnamed = True
    elif svc_slug == "injectables-neuromodulators":
        if not re.search(r"\b(botox|dysport|xeomin|nuceiva|letybo|boey)\b", joined_clean, re.I):
            unnamed = True
    elif svc_slug == "dermal-fillers":
        if not re.search(r"\b(juv[eé]derm|restylane|teosyal|amalian)\b", joined_clean, re.I):
            unnamed = True
    return (unnamed, hits)


def extract_credentials_info(clinic: dict[str, Any]) -> dict[str, Any]:
    creds = clinic.get("credentials", {})
    md = (creds.get("medical_director") or "").strip()
    ops = (creds.get("operators") or "").strip()
    over = (creds.get("oversight_note") or "").strip()
    combined = f"{md} {ops} {over}".lower()
    pending_licence = bool(
        re.search(r"(unverified|pending\s+verification|no\s+cmq-licensed|none\s+—)", combined)
        or clinic.get("scores", {}).get("provider_credentials") is None
    )
    return {
        "medical_director": md or "Not stated in clinic data",
        "operators": ops or "Not stated in clinic data",
        "oversight_note": over or "Not stated in clinic data",
        "pending_licence": pending_licence,
    }


def extract_service_skin_tone(clinic: dict[str, Any], svc_slug: str) -> tuple[str, str]:
    flag_raw = clinic.get("fitzpatrick_iv_vi_ready")
    if flag_raw is True:
        flag = "Yes"
    elif flag_raw is False:
        flag = "No"
    else:
        flag = "Not stated"

    notes = (clinic.get("skin_tone_notes") or "").strip()
    if not notes:
        return (flag, "Not stated in clinic data")
    if notes.lower().startswith("pending verification"):
        return (flag, notes)
    if clinic.get("services") == [svc_slug]:
        return (flag, notes)

    sents = split_sentences_outside_parens(notes)
    if svc_slug == "laser-hair-removal":
        pat = r"(laser|lhr|nd:yag|1064|alexandrite|diode|gentlemax|triton|soprano|lightsheer|cutera|elite\s+iq|bbl|hair\s+removal|all\s+skin\s+types|phototypes|darker\s+skin|pending\s+verification)"
    elif svc_slug == "rf-microneedling":
        pat = r"(morpheus8|sylfirm|intracel|potenza|infini|rf\b|insulated|melasma|pih|all\s+skin\s+types|phototypes|pending\s+verification)"
    else:
        pat = r"(all\s+skin\s+types|phototypes|keloid|pih|darker\s+skin|melasma|pending\s+verification)"

    matched = [s for s in sents if re.search(pat, strip_urls_for_matching(s), re.I)]
    if svc_slug == "laser-hair-removal":
        matched = [
            s
            for s in matched
            if not (
                re.search(
                    r"\b(morpheus8|infini|sylfirm|peels?|bela\s+md|jetpeel|hydrafacial|lumecca|viora|biostimulators?)\b",
                    strip_urls_for_matching(s),
                    re.I,
                )
                and not re.search(
                    r"\b(lhr|laser\s+hair|hair\s+removal|triton|gentlemax|soprano|lightsheer|diode|1064|nd:yag|elite\s+iq)\b",
                    strip_urls_for_matching(s),
                    re.I,
                )
            )
            and not (
                re.search(r"\bbbl\b", strip_urls_for_matching(s), re.I)
                and not re.search(r"hair\s+removal", strip_urls_for_matching(s), re.I)
            )
        ]
    elif svc_slug == "rf-microneedling":
        matched = [
            s
            for s in matched
            if not (
                re.search(
                    r"\b(lhr|laser\s+hair|hair\s+removal|peels?|bela\s+md|jetpeel|bbl|ipl|lightsheer|viora|biostimulators?)\b",
                    strip_urls_for_matching(s),
                    re.I,
                )
                and not re.search(
                    r"\b(morpheus8|sylfirm|intracel|potenza|infini|rf\b)",
                    strip_urls_for_matching(s),
                    re.I,
                )
            )
        ]
    elif svc_slug in ("injectables-neuromodulators", "dermal-fillers"):
        matched = [
            s
            for s in matched
            if not re.search(
                r"\b(lhr|laser\s+hair|hair\s+removal|morpheus8|sylfirm|intracel|infini|bbl|ipl|peels?|hydrafacial|bela\s+md|jetpeel|lightsheer|triton|gentlemax|soprano|cutera|elite\s+iq|lumecca|viora|biostimulators?)\b",
                strip_urls_for_matching(s),
                re.I,
            )
        ]
    if not matched:
        return (flag, "No service-specific skin-tone caveat stated in clinic data")
    return (flag, " ".join(matched))


def render_table_dimension_scores(clinic: dict[str, Any], rubric: dict[str, Any]) -> str:
    scores = clinic.get("scores", {})
    items = []
    for dim in rubric["dimensions"]:
        val = scores.get(dim["key"])
        if val is not None:
            val_html = f'<dd class="dim-score-val">{val:g}/100</dd>'
        else:
            val_html = '<dd class="dim-score-val is-pending">Pending</dd>'
        items.append(
            f'<div class="dim-score-item"><dt>{esc(dim["label"])}</dt>{val_html}</div>'
        )
    return f'<dl class="dim-score-list">{"".join(items)}</dl>'


def load_json(name: str) -> Any:
    with open(DATA_DIR / name, "r", encoding="utf-8") as f:
        return json.load(f)


def compute_weighted_score(clinic: dict[str, Any], rubric: dict[str, Any]) -> float | None:
    scores = clinic.get("scores", {})
    total = 0.0
    for dim in rubric["dimensions"]:
        val = scores.get(dim["key"])
        if val is None:
            return None
        total += float(val) * float(dim["weight"])
    return round(total, 1)


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def truncate_text(text: str, max_len: int = 110) -> str:
    clean = " ".join(str(text).split())
    if len(clean) <= max_len:
        return clean
    cut = clean[:max_len].rsplit(" ", 1)[0].rstrip(",;:-–— ")
    return f"{cut}…"


def extract_one_line_summary(summary: str) -> str:
    clean = " ".join(str(summary).split())
    parts = re.split(r"(?<!\bvs)(?<!\bp)(?<!\bex)\.\s+(?=[A-ZÀ-ÖØ-Þ])", clean, maxsplit=1)
    first = parts[0].strip()
    if first and not first.endswith("."):
        first += "."
    return first


def extract_published_price_range(svc: dict[str, Any], lang: str = "en") -> str | None:
    key = "published_price_range_fr" if lang == "fr" else "published_price_range"
    explicit = svc.get(key)
    if explicit:
        return str(explicit).strip()
    return None


def valid_iso_date(val: Any) -> str | None:
    s = str(val or "").strip()
    return s if re.match(r"^\d{4}-\d{2}-\d{2}$", s) else None


def latest_reviewed_date(clinics: list[dict[str, Any]]) -> str | None:
    dates = [
        d for c in clinics
        if (d := valid_iso_date(c.get("last_reviewed"))) is not None
    ]
    return max(dates) if dates else None


def render_expander(title: str, body_html: str, extra_class: str = "") -> str:
    cls = f"expander {extra_class}".strip()
    return f"""
        <details class="{cls}">
          <summary>
            <span class="expander-title">{esc(title)}</span>
            <span class="expander-icon" aria-hidden="true"></span>
          </summary>
          <div class="expander-body">
            {body_html}
          </div>
        </details>"""


def render_score_badge(score: float | None, lang: str = "en") -> str:
    if score is not None:
        label = "Score global" if lang == "fr" else "Overall Score"
        return f"""
            <div class="score-box is-scored">
              <div class="score-value">{score:.1f}<span class="score-denom">/100</span></div>
              <div class="score-label">{label}</div>
            </div>"""
    status = "Vérification en attente" if lang == "fr" else "Pending Verification"
    label = "Score de la grille" if lang == "fr" else "Rubric Score"
    return f"""
            <div class="score-box is-pending">
              <div class="score-status">{status}</div>
              <div class="score-label">{label}</div>
            </div>"""


def render_dimension_rows(
    clinic: dict[str, Any],
    rubric: dict[str, Any],
    compact: bool = False,
    lang: str = "en",
) -> str:
    rows = []
    pending_text = "En attente" if lang == "fr" else "Pending"
    for dim in rubric["dimensions"]:
        val = clinic["scores"].get(dim["key"])
        pct_width = max(0, min(100, float(val))) if val is not None else 0
        val_label = f"{val:g}/100" if val is not None else pending_text
        val_cls = "dim-val" if val is not None else "dim-val is-pending"
        weight_html = f'<span class="dim-weight">{dim["weight_pct"]}%</span>'
        dim_label = (
            RUBRIC_DIM_FR.get(dim["key"], {}).get("label", dim["label"])
            if lang == "fr"
            else dim["label"]
        )
        rows.append(f"""
          <div class="dim-row">
            <div class="dim-meta">
              <span class="dim-label">{esc(dim_label)}</span>
              {weight_html}
            </div>
            <div class="rubric-bar-track" aria-hidden="true">
              <div class="rubric-bar-fill" style="width:{pct_width}%;"></div>
            </div>
            <div class="{val_cls}">{val_label}</div>
          </div>""")
    grid_cls = "scorecard-dims is-compact" if compact else "scorecard-dims"
    return f'<div class="{grid_cls}">{"".join(rows)}</div>'


def render_clinic_expanders(clinic: dict[str, Any], lang: str = "en") -> str:
    devices_li = "".join(f"<li>{esc(d)}</li>" for d in clinic["devices"])
    proto_li = "".join(f"<li>{esc(p)}</li>" for p in clinic["consumables_protocols"])

    if lang == "fr":
        lbl_devices = "Appareils et plateformes"
        lbl_proto = "Consommables et protocoles"
        lbl_creds = "Qualifications et supervision"
        lbl_md = "Directeur médical :"
        lbl_ops = "Praticiens :"
        lbl_over = "Supervision :"
        exp_proto = "Appareils et protocole détaillé"
        exp_price = "Notes sur les tarifs"
        exp_skin = "Notes sur les phototypes et la sécurité"
        exp_consult = "Consultation et suivi"
    else:
        lbl_devices = "Devices &amp; Platforms"
        lbl_proto = "Consumables &amp; Protocols"
        lbl_creds = "Credentials &amp; Oversight"
        lbl_md = "Medical Director:"
        lbl_ops = "Operators:"
        lbl_over = "Oversight:"
        exp_proto = "Devices & protocol detail"
        exp_price = "Pricing notes"
        exp_skin = "Skin-tone & safety notes"
        exp_consult = "Consultation & follow-up"

    protocol_body = f"""
      <div class="detail-sublabel">{lbl_devices}</div>
      <ul>{devices_li}</ul>
      <div class="detail-sublabel">{lbl_proto}</div>
      <ul>{proto_li}</ul>
      <div class="detail-sublabel">{lbl_creds}</div>
      <p><strong>{lbl_md}</strong> {esc(clinic['credentials']['medical_director'])}</p>
      <p><strong>{lbl_ops}</strong> {esc(clinic['credentials']['operators'])}</p>
      <p><strong>{lbl_over}</strong> {esc(clinic['credentials']['oversight_note'])}</p>"""

    return f"""
        <div class="expander-group">
          {render_expander(exp_proto, protocol_body)}
          {render_expander(exp_price, f"<p>{esc(clinic['pricing_notes'])}</p>")}
          {render_expander(exp_skin, f"<p>{esc(clinic['skin_tone_notes'])}</p>")}
          {render_expander(exp_consult, f"<p>{esc(clinic['consultation_notes'])}</p>")}
        </div>"""


def write_file(rel_path: str, content: str) -> None:
    out = DIST_DIR / rel_path.lstrip("/")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")


def generate_styles() -> str:
    return """/* Clarté Index — Modern Minimal Evaluation Design System */
:root {
  --bg: #FAF9F6;
  --surface: #FFFFFF;
  --surface-tint: #F2F0EC;
  --ink: #161B1A;
  --ink-muted: #525B59;
  --ink-soft: #747D7A;
  --accent: #1F4A42;
  --accent-light: #EAF1EF;
  --brass: #9C7A3C;
  --brass-light: #F7F2E7;
  --border: #E3DFD8;
  --border-strong: #CEC8BE;
  --radius: 12px;
  --radius-sm: 8px;
  --shadow: 0 1px 3px rgba(22, 27, 26, 0.04);
  --shadow-hover: 0 8px 24px rgba(22, 27, 26, 0.06);
  --serif: "Newsreader", "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}

*, *::before, *::after { box-sizing: border-box; }

html {
  scroll-behavior: smooth;
  overflow-x: clip;
}

body {
  margin: 0;
  font-family: var(--sans);
  background: var(--bg);
  color: var(--ink);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
  overflow-x: clip;
}

a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }

code {
  font-family: var(--mono);
  font-size: 0.85em;
  background: var(--surface-tint);
  padding: 2px 6px;
  border-radius: 4px;
}

.container {
  width: 100%;
  max-width: 1040px;
  margin: 0 auto;
  padding: 0 24px;
}

/* Header */
.site-header {
  position: sticky;
  top: 0;
  z-index: 40;
  background: rgba(250, 249, 246, 0.94);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--border);
}

.header-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 64px;
  padding: 10px 0;
  gap: 16px;
  flex-wrap: wrap;
}

.brand {
  display: inline-flex;
  align-items: baseline;
  gap: 8px;
  font-family: var(--serif);
  font-size: 1.35rem;
  font-weight: 500;
  letter-spacing: -0.02em;
  color: var(--ink);
  text-decoration: none;
}

.brand:hover { text-decoration: none; }

.brand-sub {
  font-family: var(--sans);
  font-size: 0.7rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--ink-soft);
}

.site-nav {
  display: flex;
  align-items: center;
  gap: 18px;
  flex-wrap: wrap;
}

.site-nav a {
  font-size: 0.88rem;
  color: var(--ink-muted);
  font-weight: 500;
  text-decoration: none;
  transition: color 0.15s ease;
}

.site-nav a:hover,
.site-nav a.active {
  color: var(--accent);
}

.nav-pill {
  font-size: 0.72rem;
  font-family: var(--mono);
  padding: 4px 10px;
  border-radius: 999px;
  background: var(--accent-light);
  color: var(--accent);
  border: 1px solid rgba(31, 74, 66, 0.16);
}

/* Breadcrumbs */
.breadcrumbs {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.8rem;
  color: var(--ink-soft);
  padding: 20px 0 4px;
  flex-wrap: wrap;
}

.breadcrumbs a { color: var(--ink-muted); }

/* Typography */
h1, h2, h3 {
  font-family: var(--serif);
  font-weight: 400;
  letter-spacing: -0.02em;
  color: var(--ink);
  margin: 0 0 12px;
}

h1 { font-size: clamp(2rem, 4vw, 3.1rem); line-height: 1.12; }
h2 { font-size: clamp(1.45rem, 2.4vw, 1.95rem); line-height: 1.22; }
h3 { font-size: 1.2rem; line-height: 1.3; }

.eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-family: var(--mono);
  font-size: 0.72rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 14px;
}

.eyebrow-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--accent);
  flex-shrink: 0;
}

.lead {
  font-size: 1.05rem;
  color: var(--ink-muted);
  max-width: 64ch;
  margin: 0 0 24px;
}

/* Hero */
.hero {
  padding: 56px 0 44px;
  border-bottom: 1px solid var(--border);
}

.hero-compact {
  padding: 28px 0 36px;
}

.hero-actions {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  align-items: center;
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px 18px;
  border-radius: var(--radius-sm);
  font-size: 0.88rem;
  font-weight: 500;
  cursor: pointer;
  border: 1px solid transparent;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
  text-decoration: none;
}

.btn:hover { text-decoration: none; }

.btn-primary {
  background: var(--accent);
  color: #FFFFFF;
}

.btn-primary:hover { background: #163731; }

.btn-secondary {
  background: var(--surface);
  color: var(--ink);
  border-color: var(--border-strong);
}

.btn-secondary:hover {
  border-color: var(--accent);
  color: var(--accent);
}

.btn-sm {
  padding: 7px 14px;
  font-size: 0.82rem;
}

/* Notice Strip */
.notice-strip {
  margin-top: 24px;
  padding: 12px 16px;
  background: var(--surface-tint);
  border-left: 3px solid var(--accent);
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  font-size: 0.84rem;
  color: var(--ink-muted);
}

/* Factual Answer Capsule (Service Pages) */
.answer-capsule {
  margin-top: 20px;
  padding: 18px 20px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
}

.answer-capsule-title {
  font-family: var(--mono);
  font-size: 0.7rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent);
  margin: 0 0 12px;
}

.answer-capsule-list {
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.answer-capsule-row {
  display: grid;
  grid-template-columns: minmax(150px, 210px) 1fr;
  gap: 8px 14px;
  align-items: baseline;
  padding-top: 8px;
  border-top: 1px solid var(--border);
  font-size: 0.88rem;
}

.answer-capsule-row:first-child {
  padding-top: 0;
  border-top: none;
}

.answer-capsule-row dt {
  font-weight: 600;
  color: var(--ink);
  margin: 0;
}

.answer-capsule-row dd {
  margin: 0;
  color: var(--ink-muted);
  min-width: 0;
}

/* Sections */
.section {
  padding: 48px 0;
  border-bottom: 1px solid var(--border);
}

.section:last-of-type { border-bottom: none; }

.section-header {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 24px;
  flex-wrap: wrap;
}

.section-desc {
  color: var(--ink-muted);
  max-width: 66ch;
  margin: 0;
  font-size: 0.96rem;
}

.mission-copy {
  max-width: 68ch;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

/* Grids (mobile-safe, zero overflow at 390px) */
.grid-3 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 270px), 1fr));
  gap: 18px;
}

.grid-2 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr));
  gap: 18px;
}

.grid-4 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 210px), 1fr));
  gap: 16px;
}

/* Cards */
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 24px;
  box-shadow: var(--shadow);
  display: flex;
  flex-direction: column;
  gap: 10px;
  min-width: 0;
  transition: box-shadow 0.2s ease, border-color 0.2s ease;
}

a.card:hover {
  text-decoration: none;
  box-shadow: var(--shadow-hover);
  border-color: var(--border-strong);
}

.card-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-family: var(--mono);
  font-size: 0.7rem;
  color: var(--ink-soft);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  flex-wrap: wrap;
}

.card p {
  margin: 0;
  color: var(--ink-muted);
  font-size: 0.9rem;
}

.card-link {
  margin-top: auto;
  padding-top: 6px;
  font-size: 0.84rem;
  font-weight: 500;
  color: var(--accent);
}

/* Badges */
.badge {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 3px 9px;
  border-radius: 999px;
  font-size: 0.71rem;
  font-weight: 500;
  font-family: var(--mono);
  letter-spacing: 0.02em;
  white-space: nowrap;
}

.badge-sample {
  background: var(--surface-tint);
  color: var(--ink-muted);
  border: 1px solid var(--border);
}

.badge-accent {
  background: var(--accent-light);
  color: var(--accent);
  border: 1px solid rgba(31, 74, 66, 0.2);
}

.badge-sponsored {
  background: var(--brass-light);
  color: var(--brass);
  border: 1px solid rgba(156, 122, 60, 0.3);
}

/* Native Expandable Sections (<details>/<summary>) */
.expander-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-top: 16px;
}

details.expander {
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  overflow: hidden;
  transition: border-color 0.15s ease;
}

details.expander:hover,
details.expander[open] {
  border-color: var(--border-strong);
}

details.expander.is-surface {
  background: var(--surface);
}

details.expander > summary {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 13px 16px;
  cursor: pointer;
  list-style: none;
  font-size: 0.88rem;
  font-weight: 500;
  color: var(--ink);
  user-select: none;
}

details.expander > summary::-webkit-details-marker {
  display: none;
}

details.expander > summary:hover {
  background: var(--surface-tint);
}

.expander-title {
  min-width: 0;
}

.expander-icon {
  position: relative;
  width: 16px;
  height: 16px;
  flex-shrink: 0;
  color: var(--accent);
}

.expander-icon::before,
.expander-icon::after {
  content: "";
  position: absolute;
  top: 50%;
  left: 50%;
  background: currentColor;
  border-radius: 1px;
  transition: transform 0.18s ease, opacity 0.18s ease;
}

.expander-icon::before {
  width: 10px;
  height: 1.5px;
  transform: translate(-50%, -50%);
}

.expander-icon::after {
  width: 1.5px;
  height: 10px;
  transform: translate(-50%, -50%);
}

details.expander[open] > summary .expander-icon::after {
  transform: translate(-50%, -50%) rotate(90deg);
  opacity: 0;
}

.expander-body {
  padding: 14px 16px 16px;
  border-top: 1px solid var(--border);
  font-size: 0.88rem;
  color: var(--ink-muted);
  background: var(--surface);
}

.expander-body p {
  margin: 0 0 10px;
  color: var(--ink-muted);
}

.expander-body p:last-child {
  margin-bottom: 0;
}

.expander-body ul {
  margin: 4px 0 12px;
  padding-left: 18px;
}

.expander-body ul:last-child {
  margin-bottom: 0;
}

.expander-body li {
  margin-bottom: 4px;
}

.detail-sublabel {
  font-family: var(--mono);
  font-size: 0.69rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink-soft);
  margin: 12px 0 4px;
}

.detail-sublabel:first-child {
  margin-top: 0;
}

/* Filters bar */
.filters-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  align-items: center;
  padding: 14px 16px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  margin-bottom: 20px;
}

.filter-group {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.84rem;
  color: var(--ink-muted);
}

.filter-group select {
  font-family: var(--sans);
  font-size: 0.84rem;
  padding: 7px 10px;
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  background: var(--bg);
  color: var(--ink);
  max-width: 100%;
}

.filter-toggle {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 0.83rem;
  color: var(--ink);
  cursor: pointer;
  padding: 6px 10px;
  border-radius: var(--radius-sm);
  background: var(--bg);
  border: 1px solid var(--border);
}

.filter-count {
  margin-left: auto;
  font-family: var(--mono);
  font-size: 0.76rem;
  color: var(--ink-soft);
}

/* RTINGS-style Treatment Evaluation Card */
.eval-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 24px;
  box-shadow: var(--shadow);
}

.eval-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--border);
}

.eval-verdict {
  margin: 14px 0 18px;
  font-size: 0.94rem;
  color: var(--ink-muted);
  max-width: 72ch;
}

.criteria-rows {
  display: flex;
  flex-direction: column;
  border-top: 1px solid var(--border);
}

.criteria-row {
  display: grid;
  grid-template-columns: minmax(170px, 220px) 1fr;
  gap: 14px;
  align-items: baseline;
  padding: 12px 0;
  border-bottom: 1px solid var(--border);
}

.criteria-row-label {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--ink);
}

.criteria-row-summary {
  font-size: 0.86rem;
  color: var(--ink-muted);
  min-width: 0;
}

.criteria-full-item {
  padding: 10px 0;
  border-bottom: 1px solid var(--border);
}

.criteria-full-item:first-child { padding-top: 0; }
.criteria-full-item:last-child { padding-bottom: 0; border-bottom: none; }

.faq-entry {
  padding: 12px 0;
  border-bottom: 1px solid var(--border);
}

.faq-entry:first-child { padding-top: 0; }
.faq-entry:last-child { padding-bottom: 0; border-bottom: none; }

.faq-q {
  font-weight: 600;
  color: var(--ink);
  font-size: 0.9rem;
  margin-bottom: 6px;
}

/* RTINGS-style Clinic Scorecard */
.clinic-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.clinic-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 24px;
  box-shadow: var(--shadow);
}

.clinic-top {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 20px;
  flex-wrap: wrap;
}

.clinic-title-block {
  flex: 1 1 260px;
  min-width: 0;
}

.clinic-title-block h3 {
  margin: 0 0 6px;
}

.clinic-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 10px;
}

.clinic-summary {
  margin: 0;
  font-size: 0.9rem;
  color: var(--ink-muted);
}

.score-box {
  min-width: 148px;
  text-align: center;
  padding: 14px 16px;
  background: var(--surface-tint);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  flex-shrink: 0;
}

.score-box.is-scored {
  background: var(--accent-light);
  border-color: rgba(31, 74, 66, 0.25);
}

.score-value {
  font-family: var(--serif);
  font-size: 2rem;
  font-weight: 500;
  line-height: 1.05;
  color: var(--accent);
}

.score-denom {
  font-family: var(--mono);
  font-size: 0.78rem;
  color: var(--ink-soft);
  margin-left: 2px;
}

.score-status {
  font-family: var(--mono);
  font-size: 0.8rem;
  font-weight: 500;
  line-height: 1.25;
  color: var(--ink);
}

.score-label {
  font-family: var(--mono);
  font-size: 0.66rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink-soft);
  margin-top: 5px;
}

/* Per-dimension score rows */
.scorecard-block {
  margin-top: 18px;
  padding-top: 16px;
  border-top: 1px solid var(--border);
}

.scorecard-dims {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.scorecard-dims.is-compact {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr));
  gap: 10px 24px;
}

.dim-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 88px 62px;
  gap: 10px;
  align-items: center;
}

.dim-meta {
  display: flex;
  align-items: baseline;
  gap: 6px;
  min-width: 0;
  flex-wrap: wrap;
}

.dim-label {
  font-size: 0.84rem;
  font-weight: 500;
  color: var(--ink);
}

.dim-weight {
  font-family: var(--mono);
  font-size: 0.7rem;
  color: var(--ink-soft);
}

.dim-val {
  font-family: var(--mono);
  font-size: 0.8rem;
  font-weight: 500;
  text-align: right;
  color: var(--ink);
  white-space: nowrap;
}

.dim-val.is-pending {
  color: var(--ink-soft);
  font-weight: 400;
}

.rubric-bar-track {
  height: 8px;
  background: var(--surface-tint);
  border-radius: 999px;
  overflow: hidden;
  border: 1px solid var(--border);
}

.rubric-bar-fill {
  height: 100%;
  background: var(--accent);
  border-radius: 999px;
}

/* At-a-glance strip inside clinic card */
.glance-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr));
  gap: 14px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid var(--border);
}

.tech-item-label {
  font-family: var(--mono);
  font-size: 0.69rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink-soft);
  margin-bottom: 4px;
}

.tech-item-val {
  font-size: 0.86rem;
  color: var(--ink);
}

.device-pills {
  margin: 0;
  padding-left: 16px;
  font-size: 0.84rem;
  color: var(--ink-muted);
}

.device-pills li {
  margin-bottom: 3px;
}

.clinic-actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-top: 16px;
  padding-top: 14px;
  border-top: 1px solid var(--border);
  flex-wrap: wrap;
}

/* Rubric weight bars (Homepage & Methodology) */
.rubric-row {
  display: grid;
  grid-template-columns: minmax(170px, 240px) 1fr 56px;
  gap: 14px;
  align-items: center;
  padding: 11px 0;
  border-bottom: 1px solid var(--border);
}

.rubric-row:last-child { border-bottom: none; }

.rubric-label {
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--ink);
}

.rubric-pct {
  font-family: var(--mono);
  font-size: 0.82rem;
  text-align: right;
  color: var(--ink);
}

/* Sponsored Slot Separation */
.sponsored-section {
  margin: 24px 0 4px;
  padding: 18px 20px;
  background: var(--brass-light);
  border: 1px dashed rgba(156, 122, 60, 0.5);
  border-radius: var(--radius);
}

.sponsored-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 10px;
  flex-wrap: wrap;
}

/* Profile Hero Scorecard Layout */
.profile-hero-grid {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 24px;
  flex-wrap: wrap;
}

.profile-hero-main {
  flex: 1 1 320px;
  min-width: 0;
}

/* Footer */
.site-footer {
  margin-top: 48px;
  padding: 36px 0;
  background: var(--surface-tint);
  border-top: 1px solid var(--border);
  font-size: 0.84rem;
  color: var(--ink-muted);
}

.footer-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 200px), 1fr));
  gap: 24px;
  margin-bottom: 24px;
}

.footer-links {
  display: flex;
  flex-direction: column;
  gap: 5px;
  margin: 6px 0 0;
}

.footer-disclaimer {
  padding-top: 20px;
  border-top: 1px solid var(--border-strong);
  font-size: 0.79rem;
  color: var(--ink-soft);
  max-width: 90ch;
}

/* Mobile-first responsiveness (390px clean, zero overflow) */
/* Deep comparison & criteria tables (never collapsed inside <details>) */
.table-scroll {
  width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
}

.compare-table {
  width: 100%;
  min-width: 960px;
  border-collapse: collapse;
  font-size: 0.84rem;
  line-height: 1.5;
}

.compare-table.is-compact {
  min-width: 780px;
}

.compare-table thead th {
  text-align: left;
  vertical-align: bottom;
  padding: 13px 14px;
  background: var(--surface-tint);
  border-bottom: 2px solid var(--border-strong);
  font-family: var(--mono);
  font-size: 0.69rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink);
  white-space: nowrap;
}

.compare-table tbody td {
  vertical-align: top;
  padding: 14px;
  border-bottom: 1px solid var(--border);
  color: var(--ink-muted);
}

.compare-table tbody tr:last-child td {
  border-bottom: none;
}

.compare-table tbody tr.is-partial {
  background: #FCFBF8;
}

.cell-clinic-name {
  font-family: var(--serif);
  font-size: 1.02rem;
  font-weight: 500;
  color: var(--ink);
  margin: 0 0 6px;
}

.cell-clinic-name a {
  color: var(--accent);
}

.cell-meta-stack {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
  margin-top: 6px;
}

.badge-partial {
  background: var(--brass-light);
  color: var(--brass);
  border: 1px solid rgba(156, 122, 60, 0.32);
}

.cell-list {
  margin: 0;
  padding-left: 16px;
}

.cell-list li {
  margin-bottom: 4px;
}

.cell-list li:last-child {
  margin-bottom: 0;
}

.cell-flag {
  display: inline-block;
  font-family: var(--mono);
  font-size: 0.72rem;
  font-weight: 500;
  padding: 2px 8px;
  border-radius: 999px;
  margin-bottom: 6px;
}

.cell-flag.is-yes {
  background: var(--accent-light);
  color: var(--accent);
  border: 1px solid rgba(31, 74, 66, 0.2);
}

.cell-flag.is-no {
  background: var(--surface-tint);
  color: var(--ink-muted);
  border: 1px solid var(--border-strong);
}

.cell-flag.is-warn {
  background: var(--brass-light);
  color: var(--brass);
  border: 1px solid rgba(156, 122, 60, 0.35);
}

.cred-block p {
  margin: 0 0 6px;
}

.cred-block p:last-child {
  margin-bottom: 0;
}

.dim-score-list {
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 4px;
  min-width: 195px;
}

.dim-score-item {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
  padding-bottom: 3px;
  border-bottom: 1px dashed var(--border);
  font-size: 0.77rem;
}

.dim-score-item:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.dim-score-item dt {
  color: var(--ink);
  font-weight: 500;
}

.dim-score-val {
  margin: 0;
  font-family: var(--mono);
  font-size: 0.74rem;
  color: var(--accent);
  white-space: nowrap;
}

.dim-score-val.is-pending {
  color: var(--ink-soft);
}

.compare-cta-strip {
  margin-top: 18px;
  padding: 16px 20px;
  background: var(--accent-light);
  border: 1px solid rgba(31, 74, 66, 0.22);
  border-radius: var(--radius);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  flex-wrap: wrap;
}

.compare-cta-strip p {
  margin: 0;
  font-size: 0.9rem;
  color: var(--ink);
}

.compare-cta-actions {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

@media (max-width: 680px) {
  .container { padding: 0 16px; }
  .hero { padding: 36px 0 32px; }
  .section { padding: 36px 0; }
  .card, .clinic-card, .eval-card { padding: 18px; }
  .rubric-row { grid-template-columns: 1fr 52px; gap: 6px 10px; }
  .rubric-row .rubric-bar-track { grid-column: 1 / -1; order: 3; }
  .criteria-row { grid-template-columns: 1fr; gap: 4px; }
  .answer-capsule { padding: 16px; }
  .answer-capsule-row { grid-template-columns: 1fr; gap: 2px; }
  .dim-row { grid-template-columns: minmax(0, 1fr) 64px 56px; gap: 8px; }
  .filter-count { margin-left: 0; width: 100%; }
  .score-box { width: 100%; }
}
"""


def generate_js() -> str:
    return """// Clarté Index — Lightweight Progressive Filtering & Sorting
document.addEventListener("DOMContentLoaded", () => {
  const listEl = document.getElementById("organic-clinic-list");
  if (!listEl) return;

  const sortSel = document.getElementById("sort-clinics");
  const hoodSel = document.getElementById("filter-neighborhood");
  const bilingualCb = document.getElementById("filter-bilingual");
  const fitzCb = document.getElementById("filter-fitzpatrick");
  const countEl = document.getElementById("visible-clinic-count");

  const cards = Array.from(listEl.querySelectorAll(".clinic-card"));

  function applyFilters() {
    const hood = hoodSel ? hoodSel.value : "all";
    const needBi = bilingualCb ? bilingualCb.checked : false;
    const needFitz = fitzCb ? fitzCb.checked : false;
    const sortBy = sortSel ? sortSel.value : "default";

    let visible = cards.filter(card => {
      if (hood !== "all" && card.dataset.neighborhood !== hood) return false;
      if (needBi && card.dataset.bilingual !== "true") return false;
      if (needFitz && card.dataset.fitzpatrick !== "true") return false;
      return true;
    });

    visible.sort((a, b) => {
      if (sortBy === "name") {
        return a.dataset.name.localeCompare(b.dataset.name);
      }
      if (sortBy === "score") {
        return parseFloat(b.dataset.score || "-1") - parseFloat(a.dataset.score || "-1");
      }
      return parseInt(a.dataset.order || "0", 10) - parseInt(b.dataset.order || "0", 10);
    });

    cards.forEach(c => (c.style.display = "none"));
    visible.forEach(c => {
      c.style.display = "block";
      listEl.appendChild(c);
    });

    if (countEl) {
      const isFr = (document.documentElement.lang || "").toLowerCase().startsWith("fr");
      if (isFr) {
        countEl.textContent =
          visible.length === cards.length
            ? `${visible.length} cliniques affichées`
            : `${visible.length} sur ${cards.length} cliniques affichées`;
      } else {
        countEl.textContent =
          visible.length === cards.length
            ? `Showing ${visible.length} clinics`
            : `Showing ${visible.length} of ${cards.length} clinics`;
      }
    }
  }

  [sortSel, hoodSel, bilingualCb, fitzCb].forEach(el => {
    if (el) el.addEventListener("change", applyFilters);
  });

  applyFilters();
});
"""


def render_layout(
    *,
    title: str,
    description: str,
    canonical_path: str,
    body_html: str,
    json_ld_blocks: list[dict[str, Any]],
    services: list[dict[str, Any]],
    active_nav: str = "",
    lang: str = "en",
    alt_en_path: str | None = None,
    alt_fr_path: str | None = None,
    robots_meta: str | None = None,
) -> str:
    canonical_url = f"{SITE_URL}{canonical_path}"
    html_lang = "fr-CA" if lang == "fr" else "en-CA"

    robots_tag = f'\n  <meta name="robots" content="{esc(robots_meta)}">' if robots_meta else ""

    hreflang_tags = ""
    if alt_en_path and alt_fr_path:
        en_url = f"{SITE_URL}{alt_en_path}"
        fr_url = f"{SITE_URL}{alt_fr_path}"
        hreflang_tags = (
            f'\n  <link rel="alternate" hreflang="en-CA" href="{esc(en_url)}">'
            f'\n  <link rel="alternate" hreflang="fr-CA" href="{esc(fr_url)}">'
            f'\n  <link rel="alternate" hreflang="x-default" href="{esc(en_url)}">'
        )

    ld_scripts = "\n".join(
        f'  <script type="application/ld+json">\n{json.dumps(block, indent=2, ensure_ascii=False)}\n  </script>'
        for block in json_ld_blocks
    )

    en_service_links = "\n            ".join(
        f'<a href="/montreal/{esc(s["slug"])}/">{esc(s["name"])}</a>'
        for s in services
    )
    fr_service_links = "\n            ".join(
        f'<a href="/fr/montreal/{esc(s["slug_fr"])}/">{esc(s["name_fr"])}</a>'
        for s in services
    )

    if lang == "fr":
        brand_href = "/fr/"
        nav_aria = "Navigation principale"
        nav_services_href = "/fr/montreal/epilation-laser/"
        nav_services_label = "Services à Montréal"
        nav_method_label = "Méthodologie (EN)"
        switch_href = alt_en_path or "/"
        switch_label = "English"
        switch_lang = "en-CA"
        footer_blurb = (
            "Répertoire indépendant en médecine esthétique lancé à Montréal, QC. "
            "Les classements organiques ne peuvent être achetés."
        )
        footer_col_1_title = f"Services Montréal — FR ({len(services)})"
        footer_col_1_links = fr_service_links
        footer_col_2_title = f"Montreal Services — EN ({len(services)})"
        footer_col_2_links = en_service_links
        footer_col_3_title = "Intégrité et expansion"
        footer_col_3_links = (
            '<a href="/fr/">Accueil (FR)</a>\n'
            '            <a href="/">Home (EN)</a>\n'
            '            <a href="/methodology/">Grille d\'évaluation (EN)</a>\n'
            '            <span>Ottawa, ON (Bientôt)</span>\n'
            '            <span>Toronto, ON (Bientôt)</span>\n'
            '            <span>Vancouver, BC (Bientôt)</span>'
        )
        footer_disclaimer = (
            "<strong>Avis éducatif et réglementaire (Québec / CMQ et YMYL) :</strong> "
            "Les renseignements publiés sur Clarté Index sont fournis strictement à des fins éducatives "
            "et comparatives et ne constituent pas un avis médical, un diagnostic ni une recommandation "
            "de traitement. Au Québec, les actes médico-esthétiques réglementés sont encadrés par des "
            "professionnels titulaires d'un permis d'exercice inscrits au Collège des médecins du Québec "
            "(CMQ) et à l'Ordre des infirmières et infirmiers du Québec (OIIQ). Les fiches de cliniques "
            "en attente de vérification primaire sont clairement identifiées — aucun avis, tarif ni score "
            f"n'est inventé. Date de génération : {BUILD_DATE}."
        )
    else:
        brand_href = "/"
        nav_aria = "Primary navigation"
        nav_services_href = "/montreal/laser-hair-removal/"
        nav_services_label = "Montreal Services"
        nav_method_label = "Methodology"
        switch_href = alt_fr_path or "/fr/"
        switch_label = "Français"
        switch_lang = "fr-CA"
        footer_blurb = (
            "Independent medical aesthetics directory framework launching in Montreal, QC. "
            "Organic rankings cannot be purchased."
        )
        footer_col_1_title = f"Montreal Services — EN ({len(services)})"
        footer_col_1_links = en_service_links
        footer_col_2_title = f"Services Montréal — FR ({len(services)})"
        footer_col_2_links = fr_service_links
        footer_col_3_title = "Integrity & Expansion"
        footer_col_3_links = (
            '<a href="/methodology/">Public Scoring Rubric</a>\n'
            '            <a href="/montreal/westmount/">Westmount Clinics Hub</a>\n'
            '            <a href="/fr/">Version française (Montréal)</a>\n'
            '            <span>Ottawa, ON (Coming Soon)</span>\n'
            '            <span>Toronto, ON (Coming Soon)</span>\n'
            '            <span>Vancouver, BC (Coming Soon)</span>'
        )
        footer_disclaimer = (
            "<strong>Educational &amp; Regulatory Notice (Québec / CMQ &amp; YMYL):</strong> "
            "Information on Clarté Index is provided strictly for educational and comparative purposes "
            "and does not constitute medical advice, diagnosis, or treatment recommendations. In Québec, "
            "regulated medical aesthetic procedures are overseen by licensed professionals registered "
            "with the Collège des médecins du Québec (CMQ) and Ordre des infirmières et infirmiers du "
            "Québec (OIIQ). Clinic profiles pending primary verification are clearly labeled—no fabricated "
            f"reviews, prices, or ratings are published. Build date: {BUILD_DATE}."
        )

    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">{robots_tag}
  <link rel="canonical" href="{esc(canonical_url)}">{hreflang_tags}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Clarté Index">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical_url)}">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/styles.css">
{ld_scripts}
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <a href="{brand_href}" class="brand">Clarté Index <span class="brand-sub">Canada</span></a>
      <nav class="site-nav" aria-label="{esc(nav_aria)}">
        <a href="{nav_services_href}" class="{ 'active' if active_nav == 'services' else '' }">{esc(nav_services_label)}</a>
        <a href="/methodology/" class="{ 'active' if active_nav == 'methodology' else '' }">{esc(nav_method_label)}</a>
        <a href="{esc(switch_href)}" class="nav-pill" hreflang="{switch_lang}">{esc(switch_label)}</a>
      </nav>
    </div>
  </header>

  <main>
{body_html}
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <strong style="font-family: var(--serif); font-size: 1.1rem; color: var(--ink);">Clarté Index</strong>
          <p style="margin: 8px 0 0;">{esc(footer_blurb)}</p>
        </div>
        <div>
          <div class="tech-item-label">{esc(footer_col_1_title)}</div>
          <div class="footer-links">
            {footer_col_1_links}
          </div>
        </div>
        <div>
          <div class="tech-item-label">{esc(footer_col_2_title)}</div>
          <div class="footer-links">
            {footer_col_2_links}
          </div>
        </div>
        <div>
          <div class="tech-item-label">{esc(footer_col_3_title)}</div>
          <div class="footer-links">
            {footer_col_3_links}
          </div>
        </div>
      </div>
      <div class="footer-disclaimer">
        {footer_disclaimer}
      </div>
    </div>
  </footer>
  <script src="/assets/app.js" defer></script>
</body>
</html>
"""


def build_home(cities, services, rubric, clinics):
    montreal = next(c for c in cities if c["is_active"])
    service_cards = []
    for svc in services:
        count = sum(
            1 for cl in clinics
            if cl["city"] == "montreal" and not cl["is_sponsored"] and svc["slug"] in cl["services"]
        )
        service_cards.append(f"""
        <a class="card" href="/montreal/{esc(svc['slug'])}/">
          <div class="card-meta">
            <span>{esc(svc['category'])}</span>
            <span>{count} clinics</span>
          </div>
          <h3>{esc(svc['name'])}</h3>
          <p>{esc(truncate_text(svc['summary'], 125))}</p>
          <div class="card-link">View benchmark →</div>
        </a>""")

    rubric_preview = "".join(
        f"""
        <div class="rubric-row">
          <div class="rubric-label">{esc(d['label'])}</div>
          <div class="rubric-bar-track" aria-hidden="true"><div class="rubric-bar-fill" style="width:{d['weight_pct']*3}%;"></div></div>
          <div class="rubric-pct">{d['weight_pct']}%</div>
        </div>"""
        for d in rubric["dimensions"]
    )

    rubric_defs_html = "".join(
        f"""
        <div class="criteria-full-item">
          <div class="detail-sublabel">{esc(d['label'])} ({d['weight_pct']}%)</div>
          <p>{esc(d['description'])}</p>
        </div>"""
        for d in rubric["dimensions"]
    )

    city_cards = "".join(
        f"""
        <div class="card">
          <div class="card-meta">
            <span>{esc(c['province'])}, {esc(c['country'])}</span>
            <span class="badge {'badge-accent' if c['is_active'] else 'badge-sample'}">{'Active MVP' if c['is_active'] else 'Coming Soon'}</span>
          </div>
          <h3>{esc(c['name'])}</h3>
          {'<a href="/montreal/laser-hair-removal/" class="card-link">Explore Montreal →</a><a href="/montreal/westmount/" class="card-link" style="margin-top:0; padding-top:2px;">Westmount Clinics Hub →</a>' if c['is_active'] else f'<span style="font-size:0.82rem; color:var(--ink-soft); margin-top:auto;">Planned: {esc(c["launch_quarter"])}</span>'}
        </div>"""
        for c in cities
    )

    body = f"""
    <section class="hero">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> Montreal, QC · Zero-Pay-to-Rank MVP</div>
        <h1>{esc(montreal['hero_tagline'])}</h1>
        <p class="lead">{esc(montreal['hero_subtitle'])}</p>
        <div class="hero-actions">
          <a href="/montreal/laser-hair-removal/" class="btn btn-primary">Explore Montreal Services</a>
          <a href="/methodology/" class="btn btn-secondary">Read the Scoring Rubric</a>
        </div>
        <div class="notice-strip">
          <strong>Data Integrity Notice:</strong> Clinic profiles display their current verification status based on publicly verifiable sources. No reviews, prices, ratings, or device claims are fabricated.
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Why Clarté Exists</h2>
        <div class="mission-copy">
          <p class="section-desc">Medical aesthetics is a glamorous industry. But beneath the glamour, transparency matters more — because these treatments don't act on a surface, they act on something deeply personal and individual: your body.</p>
          <p class="section-desc">Clarté Index puts every treatment under a microscope. We examine exactly what each clinic is offering — the device and its generation, the hands operating it, the protocol, the price — and what that treatment will actually do to the body, so anyone can decide with clarity before anyone touches their skin.</p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Montreal Benchmarks</h2>
            <p class="section-desc">{len(services)} treatment categories evaluated on device generation, credentials, protocol depth, and skin-tone safety.</p>
          </div>
        </div>
        <div class="grid-3">
          {''.join(service_cards)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>How We Rank (No Pay-to-Play)</h2>
            <p class="section-desc">{esc(rubric['policy_statement'])}</p>
          </div>
          <a href="/methodology/" class="btn btn-secondary btn-sm">Full Methodology →</a>
        </div>
        <div class="card">
          <div>{rubric_preview}</div>
          <div class="expander-group" style="margin-top:8px;">
            {render_expander("Dimension definitions", rubric_defs_html)}
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Canadian Directory Roadmap</h2>
          </div>
        </div>
        <div class="grid-4">
          {city_cards}
        </div>
      </div>
    </section>
    """

    ld = [
        {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "Clarté Index",
            "url": f"{SITE_URL}/",
            "description": "Independent medical aesthetics directory benchmarking clinics on device generation, provider credentials, protocol depth, and skin-tone safety.",
        },
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Clarté Index",
            "url": f"{SITE_URL}/",
            "description": "Independent medical aesthetics directory benchmarking clinics on device generation, provider credentials, protocol depth, and skin-tone safety.",
            "inLanguage": ["en-CA", "fr-CA"],
            "publisher": {
                "@type": "Organization",
                "name": "Clarté Index",
                "url": f"{SITE_URL}/",
            },
        },
    ]

    page = render_layout(
        title="Clarté Index — Independent Medical Aesthetics Directory | Montreal, QC",
        description="Compare Montreal medical aesthetics clinics on device generation, CMQ/OIIQ credentials, protocol depth, and Fitzpatrick skin-tone safety. Zero pay-to-rank.",
        canonical_path="/",
        body_html=body,
        json_ld_blocks=ld,
        services=services,
        lang="en",
        alt_en_path="/",
        alt_fr_path="/fr/",
    )
    write_file("index.html", page)


def build_home_fr(cities, services, rubric, clinics):
    service_cards = []
    for svc in services:
        count = sum(
            1 for cl in clinics
            if cl["city"] == "montreal" and not cl["is_sponsored"] and svc["slug"] in cl["services"]
        )
        service_cards.append(f"""
        <a class="card" href="/fr/montreal/{esc(svc['slug_fr'])}/">
          <div class="card-meta">
            <span>{esc(svc['category_fr'])}</span>
            <span>{count} cliniques</span>
          </div>
          <h3>{esc(svc['name_fr'])}</h3>
          <p>{esc(truncate_text(svc['summary_fr'], 125))}</p>
          <div class="card-link">Voir le repère →</div>
        </a>""")

    rubric_preview = "".join(
        f"""
        <div class="rubric-row">
          <div class="rubric-label">{esc(RUBRIC_DIM_FR.get(d['key'], {}).get('label', d['label']))}</div>
          <div class="rubric-bar-track" aria-hidden="true"><div class="rubric-bar-fill" style="width:{d['weight_pct']*3}%;"></div></div>
          <div class="rubric-pct">{d['weight_pct']}%</div>
        </div>"""
        for d in rubric["dimensions"]
    )

    rubric_defs_html = "".join(
        f"""
        <div class="criteria-full-item">
          <div class="detail-sublabel">{esc(RUBRIC_DIM_FR.get(d['key'], {}).get('label', d['label']))} ({d['weight_pct']}%)</div>
          <p>{esc(RUBRIC_DIM_FR.get(d['key'], {}).get('description', d['description']))}</p>
        </div>"""
        for d in rubric["dimensions"]
    )

    city_cards = "".join(
        f"""
        <div class="card">
          <div class="card-meta">
            <span>{esc(c['province'])}, {esc(c['country'])}</span>
            <span class="badge {'badge-accent' if c['is_active'] else 'badge-sample'}">{'Actif' if c['is_active'] else 'Bientôt disponible'}</span>
          </div>
          <h3>{esc(c['name_fr'])}</h3>
          {'<a href="/fr/montreal/epilation-laser/" class="card-link">Explorer Montréal →</a>' if c['is_active'] else f'<span style="font-size:0.82rem; color:var(--ink-soft); margin-top:auto;">Prévu : {esc(c["launch_quarter"])}</span>'}
        </div>"""
        for c in cities
    )

    body = f"""
    <section class="hero">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> Montréal, QC · Répertoire indépendant sans paiement pour le classement</div>
        <h1>Repères indépendants en médecine esthétique à Montréal.</h1>
        <p class="lead">Évaluation des cliniques de l'île de Montréal selon la génération des appareils, les qualifications des praticiens, la profondeur des protocoles et la sécurité pour les phototypes de Fitzpatrick — sans jamais vendre le classement.</p>
        <div class="hero-actions">
          <a href="#services" class="btn btn-primary">Explorer les {len(services)} services à Montréal</a>
          <a href="/methodology/" class="btn btn-secondary">Lire la grille d'évaluation (EN)</a>
        </div>
        <div class="notice-strip">
          <strong>Avis d'intégrité des données :</strong> Les fiches de cliniques affichent leur statut de vérification actuel à partir de sources publiquement vérifiables. Aucun avis, tarif, score ni affirmation sur les appareils n'est inventé.
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Pourquoi Clarté existe</h2>
        <div class="mission-copy">
          <p class="section-desc">La médecine esthétique est une industrie glamour. Mais sous le glamour, la transparence compte encore davantage — parce que ces traitements n'agissent pas sur une simple surface, mais sur quelque chose de profondément personnel et unique : votre corps.</p>
          <p class="section-desc">{esc(MISSION_ONE_LINE_FR)}</p>
        </div>
      </div>
    </section>

    <section class="section" id="services">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Repères à Montréal</h2>
            <p class="section-desc">{len(services)} catégories de traitements évaluées selon la génération des appareils, les qualifications, la profondeur des protocoles et la sécurité pour tous les phototypes.</p>
          </div>
        </div>
        <div class="grid-3">
          {''.join(service_cards)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Comment nous évaluons (sans paiement pour le classement)</h2>
            <p class="section-desc">{esc(RUBRIC_POLICY_FR)}</p>
          </div>
          <a href="/methodology/" class="btn btn-secondary btn-sm">Méthodologie complète (EN) →</a>
        </div>
        <div class="card">
          <div>{rubric_preview}</div>
          <div class="expander-group" style="margin-top:8px;">
            {render_expander("Définitions des critères", rubric_defs_html)}
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Feuille de route canadienne</h2>
          </div>
        </div>
        <div class="grid-4">
          {city_cards}
        </div>
      </div>
    </section>
    """

    ld = [
        {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "Clarté Index",
            "url": f"{SITE_URL}/",
            "description": "Répertoire indépendant en médecine esthétique évaluant les cliniques selon la génération des appareils, les titres de compétence des praticiens, la profondeur des protocoles et la sécurité pour tous les phototypes.",
        },
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Clarté Index",
            "url": f"{SITE_URL}/fr/",
            "description": "Répertoire indépendant en médecine esthétique évaluant les cliniques de Montréal selon la génération des appareils, les titres de compétence CMQ/OIIQ, les protocoles et la sécurité des phototypes.",
            "inLanguage": ["fr-CA", "en-CA"],
            "publisher": {
                "@type": "Organization",
                "name": "Clarté Index",
                "url": f"{SITE_URL}/",
            },
        },
    ]

    page = render_layout(
        title="Clarté Index — Répertoire indépendant en médecine esthétique | Montréal, QC",
        description="Comparez les cliniques médico-esthétiques de Montréal selon la génération des appareils, les permis CMQ/OIIQ, les protocoles et la sécurité pour les phototypes de Fitzpatrick.",
        canonical_path="/fr/",
        body_html=body,
        json_ld_blocks=ld,
        services=services,
        lang="fr",
        alt_en_path="/",
        alt_fr_path="/fr/",
    )
    write_file("fr/index.html", page)


def build_methodology(rubric, services):
    rows = "".join(
        f"""
        <div class="rubric-row">
          <div class="rubric-label">{esc(d['label'])}</div>
          <div class="rubric-bar-track" aria-hidden="true"><div class="rubric-bar-fill" style="width:{d['weight_pct']*3}%;"></div></div>
          <div class="rubric-pct">{d['weight_pct']}%</div>
        </div>"""
        for d in rubric["dimensions"]
    )

    dim_details_html = "".join(
        f"""
        <div class="criteria-full-item">
          <div class="detail-sublabel">{esc(d['label'])} ({d['weight_pct']}%)</div>
          <p>{esc(d['description'])}</p>
        </div>"""
        for d in rubric["dimensions"]
    )

    principles_html = "<ul>" + "".join(
        f"<li>{esc(p.replace('Unverified or template entries', 'Unverified or placeholder entries'))}</li>"
        for p in rubric["editorial_principles"]
    ) + "</ul>"

    sponsored_policy_html = (
        '<p>Optional Sponsored Spotlight cards are visibly separated from organic listings, '
        'carry a <code>Paid Placement</code> badge, use <code>rel="sponsored"</code> outbound links, '
        'and never contribute to organic rank order or weighted scores.</p>'
    )

    body = f"""
    <div class="container">
      <div class="breadcrumbs"><a href="/">Home</a> <span>/</span> <span>Methodology</span></div>
    </div>
    <section class="hero hero-compact">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> Public Rubric v{esc(rubric['version'])}</div>
        <h1>Methodology &amp; Editorial Integrity</h1>
        <p class="lead">{esc(rubric['policy_statement'])}</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Our Mission</h2>
        <div class="mission-copy">
          <p class="section-desc">Medical aesthetics is a glamorous industry. But beneath the glamour, transparency matters more — because these treatments don't act on a surface, they act on something deeply personal and individual: your body.</p>
          <p class="section-desc">Clarté Index puts every treatment under a microscope. We examine exactly what each clinic is offering — the device and its generation, the hands operating it, the protocol, the price — and what that treatment will actually do to the body, so anyone can decide with clarity before anyone touches their skin.</p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Weighted Technical Scoring Rubric (100 Points)</h2>
        <p class="section-desc" style="margin-bottom:20px;">Clinics are scored only once primary data (device models, public licensing, and published fee policies) is verified. Unverified clinic entries display <em>Pending Verification</em> instead of synthetic scores.</p>
        <div class="card">
          <div>{rows}</div>
          <div class="expander-group" style="margin-top:8px;">
            {render_expander("Detailed dimension criteria", dim_details_html)}
            {render_expander("Core editorial safeguards", principles_html)}
            {render_expander("Sponsored placement separation", sponsored_policy_html)}
          </div>
        </div>
      </div>
    </section>
    """

    ld = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": "Methodology", "item": f"{SITE_URL}/methodology/"},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "AboutPage",
            "name": "Methodology & Editorial Integrity | Clarté Index",
            "url": f"{SITE_URL}/methodology/",
            "description": rubric["policy_statement"],
            "inLanguage": "en-CA",
            "dateModified": rubric["last_updated"],
            "isPartOf": {
                "@type": "WebSite",
                "name": "Clarté Index",
                "url": f"{SITE_URL}/",
            },
        },
    ]

    page = render_layout(
        title="Methodology & Zero Pay-to-Rank Policy | Clarté Index",
        description="Read the public 100-point weighted scoring rubric covering device generation (25%), provider credentials (25%), protocol depth (20%), safety, pricing, and follow-up.",
        canonical_path="/methodology/",
        body_html=body,
        json_ld_blocks=ld,
        services=services,
        active_nav="methodology",
    )
    write_file("methodology/index.html", page)


def build_service_city_page(city, svc, clinics, rubric, services, lang: str = "en"):
    is_fr = lang == "fr"
    organic = [
        c for c in clinics
        if c["city"] == city["slug"] and not c["is_sponsored"] and svc["slug"] in c["services"]
    ]
    sponsored = [
        c for c in clinics
        if c["city"] == city["slug"] and c["is_sponsored"] and svc["slug"] in c["services"]
    ]
    neighborhoods = sorted({c["neighborhood"] for c in organic})
    all_hoods_label = "Tous les secteurs" if is_fr else "All neighborhoods"
    hood_options = f'<option value="all">{all_hoods_label}</option>' + "".join(
        f'<option value="{esc(h)}">{esc(h)}</option>' for h in neighborhoods
    )

    cards_html = []
    for idx, c in enumerate(organic):
        score = compute_weighted_score(c, rubric)
        score_num = score if score is not None else -1
        devices_li = "".join(f"<li>{esc(d)}</li>" for d in c["devices"])

        bilingual_badge = (
            ("Bilingue FR / EN" if c["bilingual"] else " / ".join(c["languages"]))
            if is_fr
            else ("Bilingual EN / FR" if c["bilingual"] else " / ".join(c["languages"]))
        )
        rubric_heading = "Détail de la grille d'évaluation" if is_fr else "Rubric Breakdown"
        devices_heading = "Appareils répertoriés" if is_fr else "Devices Listed"
        glance_heading = "En bref" if is_fr else "At a Glance"
        fitz_label = "Fitzpatrick IV–VI :" if is_fr else "Fitzpatrick IV–VI:"
        fitz_val = (
            ("Signalé prêt (à vérifier)" if c["fitzpatrick_iv_vi_ready"] else "En attente / vérifier les alternatives")
            if is_fr
            else ("Flagged ready (verify)" if c["fitzpatrick_iv_vi_ready"] else "Pending / verify alternative")
        )
        oversight_label = "Supervision :" if is_fr else "Oversight:"
        reviewed_label = "Dernière révision :" if is_fr else "Last reviewed:"
        profile_btn = "Ouvrir la fiche clinique (EN) →" if is_fr else "Open Clinic Profile →"

        cards_html.append(f"""
        <article class="clinic-card" data-order="{idx}" data-name="{esc(c['name'])}" data-neighborhood="{esc(c['neighborhood'])}" data-bilingual="{'true' if c['bilingual'] else 'false'}" data-fitzpatrick="{'true' if c['fitzpatrick_iv_vi_ready'] else 'false'}" data-score="{score_num}">
          <div class="clinic-top">
            <div class="clinic-title-block">
              <div class="clinic-tags">
                <span class="badge badge-sample">{esc(c['verified_status'])}</span>
                <span class="badge badge-accent">{esc(bilingual_badge)}</span>
                <span class="badge badge-sample">{esc(c['neighborhood'])}</span>
              </div>
              <h3><a href="/clinics/{esc(c['slug'])}/">{esc(c['name'])}</a></h3>
              <p class="clinic-summary">{esc(c['summary'])}</p>
            </div>
            {render_score_badge(score, lang=lang)}
          </div>

          <div class="scorecard-block">
            <div class="tech-item-label" style="margin-bottom:10px;">{esc(rubric_heading)}</div>
            {render_dimension_rows(c, rubric, compact=True, lang=lang)}
          </div>

          <div class="glance-grid">
            <div>
              <div class="tech-item-label">{esc(devices_heading)}</div>
              <ul class="device-pills">{devices_li}</ul>
            </div>
            <div>
              <div class="tech-item-label">{esc(glance_heading)}</div>
              <div class="tech-item-val">
                <strong>{esc(fitz_label)}</strong> {esc(fitz_val)}
              </div>
              <div class="tech-item-val" style="margin-top:4px;">
                <strong>{esc(oversight_label)}</strong> {esc(c['credentials']['medical_director'])}
              </div>
            </div>
          </div>

          {render_clinic_expanders(c, lang=lang)}

          <div class="clinic-actions">
            <span style="font-size:0.76rem; font-family:var(--mono); color:var(--ink-soft);">{esc(reviewed_label)} {esc(c['last_reviewed'])}</span>
            <a href="/clinics/{esc(c['slug'])}/" class="btn btn-secondary btn-sm">{esc(profile_btn)}</a>
          </div>
        </article>""")

    sponsored_html = ""
    if sponsored:
        sp = sponsored[0]
        if is_fr:
            sp_aria = "Emplacement commandité"
            sp_badge = "Placement payant · Emplacement optionnel"
            sp_note = "Séparé du classement organique — n'influence aucun score de la grille"
            sp_btn = "Voir la divulgation de l'emplacement →"
        else:
            sp_aria = "Sponsored Spotlight"
            sp_badge = "Paid Placement · Optional Slot"
            sp_note = "Separated from organic rankings — does not affect rubric scores"
            sp_btn = "View Slot Disclosure →"
        sponsored_html = f"""
        <div class="sponsored-section" aria-label="{esc(sp_aria)}">
          <div class="sponsored-header">
            <span class="badge badge-sponsored">{esc(sp_badge)}</span>
            <span style="font-size:0.78rem; color:var(--ink-soft);">{esc(sp_note)}</span>
          </div>
          <h3 style="margin-bottom:6px;">{esc(sp['name'])}</h3>
          <p style="margin:0 0 12px; font-size:0.88rem; color:var(--ink-muted);">{esc(sp['summary'])}</p>
          <a href="/clinics/{esc(sp['slug'])}/" rel="sponsored" class="btn btn-secondary btn-sm">{esc(sp_btn)}</a>
        </div>"""

    svc_name = svc["name_fr"] if is_fr else svc["name"]
    svc_short = svc["short_label_fr"] if is_fr else svc["short_label"]
    svc_category = svc["category_fr"] if is_fr else svc["category"]
    svc_summary = svc["summary_fr"] if is_fr else svc["summary"]
    crit = svc["evaluation_criteria_fr"] if is_fr else svc["evaluation_criteria"]
    faqs = svc["faqs_fr"] if is_fr else svc["faqs"]
    city_name = city["name_fr"] if is_fr else city["name"]

    if is_fr:
        criteria_spec = [
            ("Appareil et génération", crit["device_generation"]),
            ("Couverture Fitzpatrick", crit["fitzpatrick_coverage"]),
            ("Attentes sur les qualifications", crit["credential_expectations"]),
            ("Indicateurs de protocole", crit["protocol_indicators"]),
        ]
    else:
        criteria_spec = [
            ("Device & Generation", crit["device_generation"]),
            ("Fitzpatrick Coverage", crit["fitzpatrick_coverage"]),
            ("Credential Expectations", crit["credential_expectations"]),
            ("Protocol Indicators", crit["protocol_indicators"]),
        ]

    criteria_rows_html = "".join(
        f"""
        <div class="criteria-row">
          <div class="criteria-row-label">{esc(label)}</div>
          <div class="criteria-row-summary">{esc(truncate_text(text, 105))}</div>
        </div>"""
        for label, text in criteria_spec
    )

    criteria_full_html = "".join(
        f"""
        <div class="criteria-full-item">
          <div class="detail-sublabel">{esc(label)}</div>
          <p>{esc(text)}</p>
        </div>"""
        for label, text in criteria_spec
    )

    faqs_body_html = "".join(
        f"""
        <div class="faq-entry">
          <div class="faq-q">{esc(f['q'])}</div>
          <p>{esc(f['a'])}</p>
        </div>"""
        for f in faqs
    )

    en_path = f"/{city['slug']}/{svc['slug']}/"
    fr_path = f"/fr/{city['slug']}/{svc['slug_fr']}/"
    canonical_path = fr_path if is_fr else en_path

    capsule_one_line = extract_one_line_summary(svc_summary)
    capsule_price_range = extract_published_price_range(svc, lang=lang)
    capsule_last_reviewed = latest_reviewed_date(organic)
    schema_date_modified = capsule_last_reviewed or BUILD_DATE

    if is_fr:
        capsule_rows = [
            ("Traitement (FR / EN)", f"{svc['name_fr']} / {svc['name']}"),
            ("Ce qui est évalué", capsule_one_line),
            (f"Cliniques à {city_name} répertoriées", f"{len(organic)} cliniques"),
        ]
        if capsule_price_range:
            capsule_rows.append((f"Fourchette de prix publiée à {city_name}", capsule_price_range))
        if capsule_last_reviewed:
            capsule_rows.append(("Dernière révision", capsule_last_reviewed))
    else:
        capsule_rows = [
            ("Treatment (EN / FR)", f"{svc['name']} / {svc['name_fr']}"),
            ("What it covers", capsule_one_line),
            (f"{city_name} clinics listed", f"{len(organic)} clinics"),
        ]
        if capsule_price_range:
            capsule_rows.append((f"Published {city_name} price range", capsule_price_range))
        if capsule_last_reviewed:
            capsule_rows.append(("Last reviewed", capsule_last_reviewed))

    capsule_rows_html = "".join(
        f"""
            <div class="answer-capsule-row">
              <dt>{esc(label)}</dt>
              <dd>{esc(val)}</dd>
            </div>"""
        for label, val in capsule_rows
    )

    if is_fr:
        bc_home_href = "/fr/"
        bc_home_label = "Accueil"
        eyebrow_right = svc["name"]
        h1_text = f"{svc_name} à {city_name}"
        capsule_aria = "Résumé factuel"
        capsule_title = f"Résumé en bref · {city_name}, {city['province']}"
        notice_prefix = "Comparaison éducative seulement :"
        notice_text = MONTREAL_REGULATORY_NOTE_FR if city["slug"] == "montreal" else city["regulatory_note"]
        eval_meta = f"Évaluation du traitement · {svc_category}"
        eval_h2 = f"Critères d'évaluation — {svc_short}"
        rubric_btn = "Grille complète (EN) →"
        exp_criteria_title = "Critères d'évaluation complets"
        exp_faq_title = f"Questions fréquentes ({len(faqs)})"
        scorecards_h2 = f"Fiches d'évaluation des cliniques à {city_name}"
        filter_aria = "Filtrer et trier les cliniques"
        sort_label = "Trier :"
        sort_default = "Ordre par défaut"
        sort_score = "Score pondéré de la grille"
        sort_name = "Nom de la clinique (A–Z)"
        area_label = "Secteur :"
        toggle_bi = "Bilingue EN/FR"
        toggle_fitz = "Fitzpatrick IV–VI signalé"
        count_initial = f"{len(organic)} cliniques affichées"
        page_title = f"{svc_name} à {city_name} — Répertoire technique | Clarté Index"
        page_desc = (
            f"Comparez les cliniques de {svc_name.lower()} à {city_name}, QC selon la génération "
            "des appareils, les permis CMQ/OIIQ, les protocoles et la sécurité pour les phototypes de Fitzpatrick."
        )
        list_name = f"Cliniques de {svc_name} à {city_name}"
        out_file = f"fr/{city['slug']}/{svc['slug_fr']}/index.html"
    else:
        bc_home_href = "/"
        bc_home_label = "Home"
        eyebrow_right = svc["name_fr"]
        h1_text = f"{svc_name} in {city_name}"
        capsule_aria = "Factual summary"
        capsule_title = f"At-a-Glance Summary · {city_name}, {city['province']}"
        notice_prefix = "Educational Comparison Only:"
        notice_text = city["regulatory_note"]
        eval_meta = f"Treatment Evaluation · {svc_category}"
        eval_h2 = f"{svc_short} Evaluation Criteria"
        rubric_btn = "Full Rubric →"
        exp_criteria_title = "Full evaluation criteria"
        exp_faq_title = f"Common questions ({len(faqs)})"
        scorecards_h2 = f"{city_name} Clinic Scorecards"
        filter_aria = "Filter and sort clinics"
        sort_label = "Sort:"
        sort_default = "Default Order"
        sort_score = "Weighted Rubric Score"
        sort_name = "Clinic Name (A–Z)"
        area_label = "Area:"
        toggle_bi = "Bilingual EN/FR"
        toggle_fitz = "Fitzpatrick IV–VI flagged"
        count_initial = f"Showing {len(organic)} clinics"
        page_title = f"Best {svc_name} in {city_name} — Technical Directory | Clarté Index"
        page_desc = (
            f"Compare {svc_name} clinics in {city_name}, QC on device generation, CMQ/OIIQ credentials, "
            "protocols, and Fitzpatrick skin-tone safety."
        )
        list_name = f"{svc_name} Clinics in {city_name}"
        out_file = f"{city['slug']}/{svc['slug']}/index.html"

    compare_cta_html = ""
    if not is_fr and city["slug"] == "montreal" and svc["slug"] in COMPARE_SERVICE_SLUGS:
        dev_spec = SERVICE_TO_DEVICE_PAGE.get(svc["slug"])
        dev_btn = (
            f'<a href="{esc(dev_spec["path"])}" class="btn btn-secondary btn-sm">Compare Devices →</a>'
            if dev_spec
            else ""
        )
        compare_cta_html = f"""
        <div class="compare-cta-strip">
          <p><strong>Side-by-side table:</strong> Compare all {len(organic)} Montreal {esc(svc['name'].lower())} clinics on devices, credentials, published CAD prices, Fitzpatrick IV–VI readiness, and per-dimension scores.</p>
          <div class="compare-cta-actions">
            <a href="/montreal/{esc(svc['slug'])}/compare/" class="btn btn-primary btn-sm">Open Side-by-Side Comparison →</a>
            {dev_btn}
          </div>
        </div>"""

    body = f"""
    <div class="container">
      <div class="breadcrumbs">
        <a href="{bc_home_href}">{esc(bc_home_label)}</a> <span>/</span>
        <span>{esc(city_name)}, {esc(city['province'])}</span> <span>/</span>
        <span>{esc(svc_name)}</span>
      </div>
    </div>

    <section class="hero hero-compact">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> {esc(city_name)}, {esc(city['province'])} · {esc(eyebrow_right)}</div>
        <h1>{esc(h1_text)}</h1>
        <p class="lead">{esc(svc_summary)}</p>
        <aside class="answer-capsule" aria-label="{esc(capsule_aria)}">
          <div class="answer-capsule-title">{esc(capsule_title)}</div>
          <dl class="answer-capsule-list">{capsule_rows_html}
          </dl>
        </aside>{compare_cta_html}
        <div class="notice-strip">
          <strong>{esc(notice_prefix)}</strong> {esc(notice_text)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="eval-card">
          <div class="eval-header">
            <div>
              <div class="card-meta" style="margin-bottom:6px;">
                <span>{esc(eval_meta)}</span>
              </div>
              <h2 style="margin:0;">{esc(eval_h2)}</h2>
            </div>
            <a href="/methodology/" class="btn btn-secondary btn-sm">{esc(rubric_btn)}</a>
          </div>
          <p class="eval-verdict">{esc(svc_summary)}</p>
          <div class="criteria-rows">
            {criteria_rows_html}
          </div>
          <div class="expander-group">
            {render_expander(exp_criteria_title, criteria_full_html)}
            {render_expander(exp_faq_title, faqs_body_html)}
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>{esc(scorecards_h2)}</h2>
          </div>
        </div>

        <div class="filters-bar" role="region" aria-label="{esc(filter_aria)}">
          <div class="filter-group">
            <label for="sort-clinics">{esc(sort_label)}</label>
            <select id="sort-clinics">
              <option value="default">{esc(sort_default)}</option>
              <option value="score">{esc(sort_score)}</option>
              <option value="name">{esc(sort_name)}</option>
            </select>
          </div>
          <div class="filter-group">
            <label for="filter-neighborhood">{esc(area_label)}</label>
            <select id="filter-neighborhood">
              {hood_options}
            </select>
          </div>
          <label class="filter-toggle">
            <input type="checkbox" id="filter-bilingual"> {esc(toggle_bi)}
          </label>
          <label class="filter-toggle">
            <input type="checkbox" id="filter-fitzpatrick"> {esc(toggle_fitz)}
          </label>
          <span id="visible-clinic-count" class="filter-count">{esc(count_initial)}</span>
        </div>

        <div id="organic-clinic-list" class="clinic-list">
          {''.join(cards_html)}
        </div>

        {sponsored_html}
      </div>
    </section>
    """

    in_language = "fr-CA" if is_fr else "en-CA"
    ld: list[dict[str, Any]] = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": bc_home_label, "item": f"{SITE_URL}{bc_home_href}"},
                {"@type": "ListItem", "position": 2, "name": h1_text, "item": f"{SITE_URL}{canonical_path}"},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": page_title,
            "url": f"{SITE_URL}{canonical_path}",
            "description": page_desc,
            "inLanguage": in_language,
            "dateModified": schema_date_modified,
            "isPartOf": {
                "@type": "WebSite",
                "name": "Clarté Index",
                "url": f"{SITE_URL}/",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": list_name,
            "numberOfItems": len(organic),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": c["name"],
                    "url": f"{SITE_URL}/clinics/{c['slug']}/",
                }
                for i, c in enumerate(organic)
            ],
        },
    ]
    if faqs:
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "inLanguage": in_language,
                "dateModified": schema_date_modified,
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": f["a"]},
                    }
                    for f in faqs
                ],
            }
        )

    page = render_layout(
        title=page_title,
        description=page_desc,
        canonical_path=canonical_path,
        body_html=body,
        json_ld_blocks=ld,
        services=services,
        active_nav="services",
        lang=lang,
        alt_en_path=en_path,
        alt_fr_path=fr_path,
    )
    write_file(out_file, page)


def build_clinic_profile(clinic, cities_map, services_map, rubric, services):
    city = cities_map[clinic["city"]]
    score = compute_weighted_score(clinic, rubric)

    svc_links = "".join(
        f'<a class="badge badge-accent" href="/{esc(clinic["city"])}/{esc(s)}/">{esc(services_map[s]["name"])}</a>'
        for s in clinic["services"] if s in services_map
    )

    devices_li = "".join(f"<li>{esc(d)}</li>" for d in clinic["devices"])
    canonical_path = f"/clinics/{clinic['slug']}/"
    rel_attr = 'rel="sponsored noopener noreferrer"' if clinic["is_sponsored"] else 'rel="noopener noreferrer"'

    westmount_hub_btn = (
        '<a href="/montreal/westmount/" class="btn btn-secondary">View Westmount Clinics Hub →</a>'
        if not clinic["is_sponsored"] and "westmount" in clinic.get("neighborhood", "").lower()
        else ""
    )

    body = f"""
    <div class="container">
      <div class="breadcrumbs">
        <a href="/">Home</a> <span>/</span>
        <span>{esc(city['name'])}</span> <span>/</span>
        <span>{esc(clinic['name'])}</span>
      </div>
    </div>

    <section class="hero hero-compact">
      <div class="container">
        <div class="profile-hero-grid">
          <div class="profile-hero-main">
            <div class="clinic-tags">
              <span class="badge {'badge-sponsored' if clinic['is_sponsored'] else 'badge-sample'}">{'Paid Placement · Sponsored' if clinic['is_sponsored'] else esc(clinic['verified_status'])}</span>
              <span class="badge badge-sample">Last reviewed: {esc(clinic['last_reviewed'])}</span>
              <span class="badge badge-accent">Languages: {' / '.join(clinic['languages'])}</span>
              <span class="badge badge-sample">{esc(clinic['neighborhood'])}, {esc(city['name'])}</span>
            </div>
            <h1>{esc(clinic['name'])}</h1>
            <p class="lead">{esc(clinic['summary'])}</p>
            <div class="hero-actions">
              <a href="{esc(clinic['website'])}" target="_blank" {rel_attr} class="btn btn-primary">Visit Official Website ↗</a>
              {westmount_hub_btn}
            </div>
          </div>
          {render_score_badge(score)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="card">
          <div class="card-meta">
            <span>Technical Scorecard</span>
            <a href="/methodology/">Rubric v{esc(rubric['version'])} →</a>
          </div>
          <h2 style="margin-bottom:4px;">Dimension Breakdown</h2>
          <p class="section-desc" style="margin-bottom:14px;">Dimension scores remain <em>Pending</em> until verified directly from primary clinical documentation.</p>
          {render_dimension_rows(clinic, rubric, compact=False)}

          <div class="glance-grid">
            <div>
              <div class="tech-item-label">Devices Listed</div>
              <ul class="device-pills">{devices_li}</ul>
            </div>
            <div>
              <div class="tech-item-label">Services Listed</div>
              <div style="display:flex; flex-wrap:wrap; gap:6px; margin-top:6px;">{svc_links}</div>
            </div>
          </div>

          {render_clinic_expanders(clinic)}
        </div>
      </div>
    </section>
    """

    clinic_date_modified = valid_iso_date(clinic.get("last_reviewed")) or BUILD_DATE
    is_non_indexable = bool(clinic.get("is_sample") or clinic.get("is_sponsored"))

    ld: list[dict[str, Any]] = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": clinic["name"], "item": f"{SITE_URL}{canonical_path}"},
            ],
        }
    ]
    if is_non_indexable:
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": f"{clinic['name']} — Technical Profile | Clarté Index",
                "url": f"{SITE_URL}{canonical_path}",
                "description": clinic["summary"],
                "inLanguage": "en-CA",
                "dateModified": clinic_date_modified,
            }
        )
    else:
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": f"{clinic['name']} — Technical Profile | Clarté Index",
                "url": f"{SITE_URL}{canonical_path}",
                "description": clinic["summary"],
                "inLanguage": "en-CA",
                "dateModified": clinic_date_modified,
                "isPartOf": {
                    "@type": "WebSite",
                    "name": "Clarté Index",
                    "url": f"{SITE_URL}/",
                },
            }
        )
        clinic_schema: dict[str, Any] = {
            "@context": "https://schema.org",
            "@type": "MedicalBusiness",
            "name": clinic["name"],
            "url": clinic["website"],
            "mainEntityOfPage": f"{SITE_URL}{canonical_path}",
            "description": clinic["summary"],
            "address": {
                "@type": "PostalAddress",
                "addressLocality": f"{clinic['neighborhood']}, {city['name']}",
                "addressRegion": city["province"],
                "addressCountry": city["country"],
            },
        }
        if clinic.get("languages"):
            clinic_schema["availableLanguage"] = [
                LANG_LABELS.get(lang, lang) for lang in clinic["languages"]
            ]
        ld.append(clinic_schema)

    page = render_layout(
        title=f"{clinic['name']} — Technical Profile | Clarté Index",
        description=f"Structured technical profile for {clinic['name']} in {clinic['neighborhood']}, {city['name']}. Status: {clinic['verified_status']}.",
        canonical_path=canonical_path,
        body_html=body,
        json_ld_blocks=ld,
        services=services,
        robots_meta="noindex, follow" if is_non_indexable else None,
    )
    write_file(f"clinics/{clinic['slug']}/index.html", page)


def render_compare_differentiators(
    svc: dict[str, Any],
    ordered_clinics: list[dict[str, Any]],
) -> str:
    slug = svc["slug"]

    if slug == "dermal-fillers":
        both_clinics = []
        rows_html = []
        for c in ordered_clinics:
            evidence_lines = []
            for d in c.get("devices", []):
                if re.search(r"hyaluronidase|ultrasound", d, re.I) and not re.search(
                    r"not\s+published|pending\s+verification", d, re.I
                ):
                    evidence_lines.append(d)
            for p in c.get("consumables_protocols", []):
                if re.search(r"hyaluronidase|ultrasound", p, re.I) and not re.search(
                    r"not\s+published|pending\s+verification", p, re.I
                ):
                    evidence_lines.append(p)
            combined_pos = " ".join(evidence_lines)
            has_hyal = bool(re.search(r"hyaluronidase", combined_pos, re.I))
            has_us = bool(re.search(r"ultrasound", combined_pos, re.I))
            if has_hyal and has_us:
                both_clinics.append(c)
                status_html = '<span class="cell-flag is-yes">Both stated in clinic data</span>'
                detail_html = "<ul class=\"cell-list\">" + "".join(
                    f"<li>{esc(line)}</li>" for line in evidence_lines
                ) + "</ul>"
            else:
                pending_lines = [
                    p
                    for p in c.get("consumables_protocols", [])
                    if re.search(r"hyaluronidase|ultrasound", p, re.I)
                ]
                status_html = '<span class="cell-flag is-no">Not published (both)</span>'
                if pending_lines:
                    detail_html = esc(" ".join(pending_lines))
                else:
                    detail_html = "Not stated in clinic data"
            rows_html.append(
                f"""
                <tr>
                  <td><strong><a href="/clinics/{esc(c['slug'])}/">{esc(c['name'])}</a></strong></td>
                  <td>{status_html}</td>
                  <td>{detail_html}</td>
                </tr>"""
            )
        return f"""
    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Emergency Readiness: Hyaluronidase &amp; Facial Ultrasound Disclosures</h2>
            <p class="section-desc">Among the {len(ordered_clinics)} Montreal dermal filler clinics compared, {len(both_clinics)} explicitly publish both on-site hyaluronidase reversibility and facial ultrasound imaging in current clinic data.</p>
          </div>
        </div>
        <div class="table-scroll">
          <table class="compare-table is-compact">
            <thead>
              <tr>
                <th>Clinic</th>
                <th>Hyaluronidase + Ultrasound</th>
                <th>Sourced Protocol / Device Disclosure</th>
              </tr>
            </thead>
            <tbody>
              {''.join(rows_html)}
            </tbody>
          </table>
        </div>
      </div>
    </section>"""

    if slug == "laser-hair-removal":
        non_laser_notes = []
        rows_html = []
        for c in ordered_clinics:
            is_unnamed, dev_hits = extract_service_devices(c, "laser-hair-removal")
            dev_text = " ".join(dev_hits)
            dev_clean = strip_urls_for_matching(dev_text)
            is_bbl_only = bool(
                re.search(r"broad-spectrum\s+light|not\s+a\s+single-wavelength\s+medical\s+laser", dev_clean, re.I)
            )
            if is_bbl_only:
                non_laser_notes.append((c, dev_hits))
                wl_badge = '<span class="cell-flag is-warn">Broad-spectrum light (NOT medical laser)</span>'
                wl_summary = " ".join(dev_hits)
            elif is_unnamed and not dev_hits:
                wl_badge = '<span class="cell-flag is-no">Model unnamed</span>'
                wl_summary = "Model unnamed — no laser hair removal platform named in clinic data."
            else:
                wavelengths = []
                if re.search(r"755\s*nm|alexandrite|alex\b", dev_clean, re.I):
                    wavelengths.append("755nm Alexandrite")
                if re.search(r"810\s*nm|diode|lightsheer", dev_clean, re.I):
                    wavelengths.append("810nm / Diode")
                if re.search(r"1064\s*nm|nd:yag|\byag\b", dev_clean, re.I):
                    wavelengths.append("1064nm Nd:YAG")
                if wavelengths:
                    wl_badge = f'<span class="cell-flag is-yes">{esc(" · ".join(wavelengths))}</span>'
                elif is_unnamed:
                    wl_badge = '<span class="cell-flag is-no">Model unnamed</span>'
                else:
                    wl_badge = '<span class="cell-flag is-no">Wavelengths not itemized in entry</span>'
                wl_summary = " ".join(dev_hits)
            rows_html.append(
                f"""
                <tr>
                  <td><strong><a href="/clinics/{esc(c['slug'])}/">{esc(c['name'])}</a></strong></td>
                  <td>{wl_badge}</td>
                  <td>{esc(wl_summary)}</td>
                </tr>"""
            )
        bbl_callout = ""
        if non_laser_notes:
            bbl_items = "".join(
                f"<p><strong><a href=\"/clinics/{esc(c['slug'])}/\">{esc(c['name'])}</a>:</strong> {esc(' '.join(hits))}</p>"
                for c, hits in non_laser_notes
            )
            bbl_callout = f"""
        <div class="notice-strip" style="margin-top:0; margin-bottom:20px; border-left-color:var(--brass); background:var(--brass-light);">
          <strong>Non-Laser Light Disclosure (BBL vs. Medical Laser):</strong>
          {bbl_items}
        </div>"""
        return f"""
    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Wavelength Coverage &amp; Non-Laser Light Disclosures</h2>
            <p class="section-desc">Wavelength and platform disclosures extracted directly from each clinic's sourced device list. For side-by-side platform details across multi-clinic systems, see our <a href="/montreal/devices/gentlemax-pro-vs-triton-vs-soprano-ice/">GentleMax Pro vs. Triton vs. Soprano ICE comparison</a>.</p>
          </div>
        </div>
        {bbl_callout}
        <div class="table-scroll">
          <table class="compare-table is-compact">
            <thead>
              <tr>
                <th>Clinic</th>
                <th>Stated Wavelength / Modality Class</th>
                <th>Sourced Device Entry</th>
              </tr>
            </thead>
            <tbody>
              {''.join(rows_html)}
            </tbody>
          </table>
        </div>
      </div>
    </section>"""

    if slug == "rf-microneedling":
        rf_spec = SERVICE_TO_DEVICE_PAGE["rf-microneedling"]
        platform_rows = []
        for plat in rf_spec["platforms"]:
            matched = [
                c
                for c in ordered_clinics
                if any(
                    re.search(plat["pattern"], strip_urls_for_matching(d), re.I)
                    and "excluded from rf-microneedling" not in d.lower()
                    for d in c.get("devices", [])
                )
            ]
            matched_sorted = sorted(matched, key=lambda x: x["name"].lower())
            clinic_links = (
                ", ".join(
                    f'<a href="/clinics/{esc(c["slug"])}/">{esc(c["name"])}</a>'
                    for c in matched_sorted
                )
                if matched_sorted
                else "Not stated in clinic data"
            )
            platform_rows.append(
                f"""
                <tr>
                  <td><strong>{esc(plat['name'])}</strong></td>
                  <td>{len(matched_sorted)}</td>
                  <td>{clinic_links}</td>
                </tr>"""
            )
        unnamed_clinics = [
            c for c in ordered_clinics if extract_service_devices(c, "rf-microneedling")[0]
        ]
        if unnamed_clinics:
            unnamed_links = ", ".join(
                f'<a href="/clinics/{esc(c["slug"])}/">{esc(c["name"])}</a>'
                for c in sorted(unnamed_clinics, key=lambda x: x["name"].lower())
            )
            platform_rows.append(
                f"""
                <tr>
                  <td><strong>Model unnamed</strong></td>
                  <td>{len(unnamed_clinics)}</td>
                  <td>{unnamed_links}</td>
                </tr>"""
            )
        return f"""
    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Named RF Microneedling Platforms in Montreal Clinic Data</h2>
            <p class="section-desc">Programmatic enumeration of RF microneedling platforms present in current Montreal clinic records. Compare platforms in detail on <a href="{esc(rf_spec['path'])}">Morpheus8 vs. Sylfirm X vs. Potenza (with INTRAcel &amp; Infini)</a>.</p>
          </div>
        </div>
        <div class="table-scroll">
          <table class="compare-table is-compact">
            <thead>
              <tr>
                <th>Platform</th>
                <th>Clinics Listing Platform</th>
                <th>Montreal Clinics</th>
              </tr>
            </thead>
            <tbody>
              {''.join(platform_rows)}
            </tbody>
          </table>
        </div>
      </div>
    </section>"""

    if slug == "injectables-neuromodulators":
        rows_html = []
        for c in ordered_clinics:
            is_unnamed, dev_hits = extract_service_devices(c, "injectables-neuromodulators")
            consult = (c.get("consultation_notes") or "").strip()
            has_followup = bool(
                re.search(
                    r"(2-week|two-week|10-to-14-day|10–14|2-to-4-week|1-week\s+follow-up)",
                    consult,
                    re.I,
                )
            )
            brand_cell = (
                '<span class="cell-flag is-no">Model unnamed</span>'
                if is_unnamed
                else f'<span class="cell-flag is-yes">Brand(s) named</span>'
            )
            dev_detail = " ".join(dev_hits) if dev_hits else "Model unnamed — no neuromodulator brand itemized in clinic data."
            fu_cell = (
                '<span class="cell-flag is-yes">Follow-up window stated</span>'
                if has_followup
                else '<span class="cell-flag is-no">Not stated in clinic data</span>'
            )
            rows_html.append(
                f"""
                <tr>
                  <td><strong><a href="/clinics/{esc(c['slug'])}/">{esc(c['name'])}</a></strong></td>
                  <td>{brand_cell}<div style="margin-top:4px;">{esc(dev_detail)}</div></td>
                  <td>{fu_cell}<div style="margin-top:4px;">{esc(consult) if consult else 'Not published'}</div></td>
                </tr>"""
            )
        return f"""
    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Named Neuromodulator Brands &amp; Follow-Up Disclosures</h2>
            <p class="section-desc">Comparison of which Montreal clinics itemize commercial botulinum toxin brands in sourced device lists and which publish explicit post-treatment follow-up timelines.</p>
          </div>
        </div>
        <div class="table-scroll">
          <table class="compare-table is-compact">
            <thead>
              <tr>
                <th>Clinic</th>
                <th>Neuromodulator Brand Disclosure</th>
                <th>Post-Treatment Follow-Up Disclosure</th>
              </tr>
            </thead>
            <tbody>
              {''.join(rows_html)}
            </tbody>
          </table>
        </div>
      </div>
    </section>"""

    return ""


def build_service_compare_page(
    city: dict[str, Any],
    svc: dict[str, Any],
    clinics: list[dict[str, Any]],
    rubric: dict[str, Any],
    services: list[dict[str, Any]],
) -> tuple[str, str, int]:
    organic = [
        c
        for c in clinics
        if c["city"] == city["slug"]
        and not c.get("is_sponsored")
        and not c.get("is_sample")
        and svc["slug"] in c.get("services", [])
    ]
    ordered = sort_clinics_by_tier_and_name(organic, rubric)
    tier_a = [c for c in ordered if clinic_data_tier(c, rubric) == "A"]
    tier_b = [c for c in ordered if clinic_data_tier(c, rubric) == "B"]

    canonical_path = f"/{city['slug']}/{svc['slug']}/compare/"
    parent_path = f"/{city['slug']}/{svc['slug']}/"
    last_reviewed = latest_reviewed_date(ordered)
    schema_date_modified = last_reviewed or BUILD_DATE
    published_price_range = extract_published_price_range(svc, lang="en")
    dev_spec = SERVICE_TO_DEVICE_PAGE.get(svc["slug"])

    table_rows_html = []
    for c in ordered:
        tier = clinic_data_tier(c, rubric)
        nn_count = count_non_null_scores(c, rubric)
        row_cls = ' class="is-partial"' if tier == "B" else ""
        tier_badge = (
            '<span class="badge badge-partial">Partial Data</span>'
            if tier == "B"
            else f'<span class="badge badge-accent">Tier A ({nn_count}/6 scored)</span>'
        )
        langs_badge = f'<span class="badge badge-sample">{" / ".join(c["languages"])}</span>'

        is_unnamed, dev_hits = extract_service_devices(c, svc["slug"])
        if not dev_hits:
            dev_cell_html = '<span class="cell-flag is-no">Model unnamed</span>'
        elif is_unnamed:
            dev_items = "".join(f"<li>{esc(d)}</li>" for d in dev_hits)
            dev_cell_html = (
                '<span class="cell-flag is-no">Model unnamed</span>'
                f'<ul class="cell-list">{dev_items}</ul>'
            )
        else:
            dev_items = "".join(f"<li>{esc(d)}</li>" for d in dev_hits)
            dev_cell_html = f'<ul class="cell-list">{dev_items}</ul>'

        cred = extract_credentials_info(c)
        cred_badge = (
            '<span class="cell-flag is-warn">Pending CMQ/OIIQ verification</span>'
            if cred["pending_licence"]
            else ""
        )
        cred_cell_html = f"""
          {cred_badge}
          <div class="cred-block">
            <p><strong>Medical director:</strong> {esc(cred['medical_director'])}</p>
            <p><strong>Operators:</strong> {esc(cred['operators'])}</p>
            <p><strong>Oversight:</strong> {esc(cred['oversight_note'])}</p>
          </div>"""

        price_text = extract_service_price(c, svc["slug"])
        price_cell_html = (
            '<span class="cell-flag is-no">Not published</span>'
            if price_text == "Not published"
            else esc(price_text)
        )

        fitz_flag, skin_excerpt = extract_service_skin_tone(c, svc["slug"])
        fitz_cls = "is-yes" if fitz_flag == "Yes" else "is-no"
        fitz_cell_html = (
            f'<span class="cell-flag {fitz_cls}">Fitzpatrick IV–VI: {esc(fitz_flag)}</span>'
            f'<div>{esc(skin_excerpt)}</div>'
        )

        consult_text = (c.get("consultation_notes") or "").strip() or "Not published"
        consult_cell_html = (
            '<span class="cell-flag is-no">Not published</span>'
            if consult_text == "Not published"
            else esc(consult_text)
        )

        dim_scores_html = render_table_dimension_scores(c, rubric)

        table_rows_html.append(
            f"""
            <tr{row_cls}>
              <td>
                <div class="cell-clinic-name"><a href="/clinics/{esc(c['slug'])}/">{esc(c['name'])}</a></div>
                <div>{esc(c['neighborhood'])}</div>
                <div class="cell-meta-stack">
                  {langs_badge}
                  {tier_badge}
                </div>
              </td>
              <td>{dev_cell_html}</td>
              <td>{cred_cell_html}</td>
              <td>{price_cell_html}</td>
              <td>{fitz_cell_html}</td>
              <td>{consult_cell_html}</td>
              <td>{dim_scores_html}</td>
            </tr>"""
        )

    capsule_rows = [
        ("Treatment", f"{svc['name']} ({svc['name_fr']})"),
        (
            "Montreal clinics compared",
            f"{len(ordered)} clinics ({len(tier_a)} Tier A with ≥4/6 scored dimensions; {len(tier_b)} Tier B Partial Data with 2–3/6 scored dimensions)",
        ),
    ]
    if published_price_range:
        capsule_rows.append(("Published Montreal price range", published_price_range))
    capsule_rows.append(
        (
            "Row order & scoring",
            "Ordered by data-completeness tier (Tier A, then Tier B), alphabetically by clinic name within each tier. Per-dimension scores render individually; no weighted overall score is shown while any dimension is Pending.",
        )
    )
    if last_reviewed:
        capsule_rows.append(("Last reviewed", last_reviewed))

    capsule_rows_html = "".join(
        f"""
            <div class="answer-capsule-row">
              <dt>{esc(label)}</dt>
              <dd>{esc(val)}</dd>
            </div>"""
        for label, val in capsule_rows
    )

    device_cross_btn = (
        f'<a href="{esc(dev_spec["path"])}" class="btn btn-secondary btn-sm">Compare Named Devices →</a>'
        if dev_spec
        else ""
    )

    differentiators_html = render_compare_differentiators(svc, ordered)

    summary_sentence = (
        f"Side-by-side technical comparison of {len(ordered)} Montreal clinics offering {svc['name']}, "
        f"derived strictly from sourced clinic records covering device models, credentials, published CAD prices, "
        f"Fitzpatrick IV–VI readiness, consultation terms, and individual rubric dimension scores."
    )

    body = f"""
    <div class="container">
      <div class="breadcrumbs">
        <a href="/">Home</a> <span>/</span>
        <span>{esc(city['name'])}, {esc(city['province'])}</span> <span>/</span>
        <a href="{esc(parent_path)}">{esc(svc['name'])}</a> <span>/</span>
        <span>Compare</span>
      </div>
    </div>

    <section class="hero hero-compact">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> {esc(city['name'])}, {esc(city['province'])} · Deep Clinic Comparison</div>
        <h1>{esc(svc['name'])} Clinics in {esc(city['name'])}: Side-by-Side Comparison</h1>
        <p class="lead">{esc(summary_sentence)}</p>
        <aside class="answer-capsule" aria-label="Factual comparison summary">
          <div class="answer-capsule-title">At-a-Glance Comparison Summary · {esc(city['name'])}, {esc(city['province'])}</div>
          <dl class="answer-capsule-list">{capsule_rows_html}
          </dl>
        </aside>
        <div class="hero-actions" style="margin-top:18px;">
          <a href="{esc(parent_path)}" class="btn btn-secondary btn-sm">← Back to {esc(svc['name'])} Overview</a>
          {device_cross_btn}
        </div>
        <div class="notice-strip">
          <strong>Educational Comparison Only:</strong> {esc(city['regulatory_note'])}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>{esc(city['name'])} {esc(svc['name'])} Comparison Table ({len(ordered)} Clinics)</h2>
            <p class="section-desc">Rows are grouped into Tier A (≥4 of 6 scored dimensions) followed by Tier B (2–3 of 6 scored dimensions, badged <em>Partial Data</em>), ordered alphabetically by clinic name within each tier. No clinic is ranked by score, and sponsored slots are excluded.</p>
          </div>
        </div>
        <div class="table-scroll">
          <table class="compare-table">
            <thead>
              <tr>
                <th>Clinic &amp; Area</th>
                <th>Device / Platform &amp; Generation</th>
                <th>Operator Credentials &amp; Oversight</th>
                <th>Published Price (CAD, pre-tax)</th>
                <th>Fitzpatrick IV–VI Readiness</th>
                <th>Consultation &amp; Follow-Up Terms</th>
                <th>Per-Dimension Scores</th>
              </tr>
            </thead>
            <tbody>
              {''.join(table_rows_html)}
            </tbody>
          </table>
        </div>
      </div>
    </section>
    {differentiators_html}
    """

    page_title = f"{svc['name']} Clinics in {city['name']} — Side-by-Side Comparison | Clarté Index"
    page_desc = (
        f"Compare {len(ordered)} Montreal {svc['name']} clinics side by side on named devices, "
        "CMQ/OIIQ oversight disclosures, published CAD pricing, Fitzpatrick IV–VI readiness, and individual rubric scores."
    )

    ld: list[dict[str, Any]] = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": f"{svc['name']} in {city['name']}", "item": f"{SITE_URL}{parent_path}"},
                {"@type": "ListItem", "position": 3, "name": "Compare", "item": f"{SITE_URL}{canonical_path}"},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": page_title,
            "url": f"{SITE_URL}{canonical_path}",
            "description": page_desc,
            "inLanguage": "en-CA",
            "dateModified": schema_date_modified,
            "isPartOf": {
                "@type": "WebSite",
                "name": "Clarté Index",
                "url": f"{SITE_URL}/",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": f"{svc['name']} Clinics Compared in {city['name']}",
            "numberOfItems": len(ordered),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": c["name"],
                    "url": f"{SITE_URL}/clinics/{c['slug']}/",
                }
                for i, c in enumerate(ordered)
            ],
        },
    ]

    page = render_layout(
        title=page_title,
        description=page_desc,
        canonical_path=canonical_path,
        body_html=body,
        json_ld_blocks=ld,
        services=services,
        active_nav="services",
        lang="en",
    )
    write_file(f"{city['slug']}/{svc['slug']}/compare/index.html", page)
    return (canonical_path, schema_date_modified, len(ordered))


def extract_platform_skin_tone_for_clinic(
    clinic: dict[str, Any],
    svc_slug: str,
    plat_pattern: str,
    other_platform_patterns: list[str],
) -> str | None:
    notes = (clinic.get("skin_tone_notes") or "").strip()
    if not notes:
        return None
    if notes.lower().startswith("pending verification"):
        return notes
    sents = split_sentences_outside_parens(notes)
    # First look for sentences explicitly naming this platform
    direct = [
        s for s in sents if re.search(plat_pattern, strip_urls_for_matching(s), re.I)
    ]
    if direct:
        return " ".join(direct)
    # Otherwise look for service-relevant skin-tone statements that do NOT exclusively name a different platform
    _, svc_note = extract_service_skin_tone(clinic, svc_slug)
    if svc_note in (
        "Not stated in clinic data",
        "No service-specific skin-tone caveat stated in clinic data",
    ):
        return None
    svc_sents = split_sentences_outside_parens(svc_note)
    kept = []
    for s in svc_sents:
        s_clean = strip_urls_for_matching(s)
        mentions_other = any(re.search(op, s_clean, re.I) for op in other_platform_patterns)
        mentions_this = bool(re.search(plat_pattern, s_clean, re.I))
        if mentions_other and not mentions_this:
            continue
        kept.append(s)
    return " ".join(kept) if kept else None


def build_device_comparison_page(
    city: dict[str, Any],
    spec: dict[str, Any],
    clinics: list[dict[str, Any]],
    services_map: dict[str, dict[str, Any]],
    services: list[dict[str, Any]],
) -> tuple[str, str, int, int]:
    organic_city = [
        c
        for c in clinics
        if c["city"] == city["slug"]
        and not c.get("is_sponsored")
        and not c.get("is_sample")
    ]
    svc = services_map[spec["service_slug"]]
    compare_path = f"/{city['slug']}/{svc['slug']}/compare/"
    parent_path = f"/{city['slug']}/{svc['slug']}/"
    canonical_path = spec["path"]

    all_matched_clinics: dict[str, dict[str, Any]] = {}
    rows_html = []
    all_plat_patterns = [p["pattern"] for p in spec["platforms"]]

    for plat in spec["platforms"]:
        matched_entries: list[tuple[dict[str, Any], list[str]]] = []
        for c in sorted(organic_city, key=lambda x: x["name"].lower()):
            dev_hits = [
                d
                for d in c.get("devices", [])
                if re.search(plat["pattern"], strip_urls_for_matching(d), re.I)
                and "excluded from rf-microneedling" not in d.lower()
            ]
            if dev_hits:
                matched_entries.append((c, dev_hits))
                all_matched_clinics[c["slug"]] = c

        # Column 2: Clinics listing platform
        if matched_entries:
            clinics_li = "".join(
                f'<li><a href="/clinics/{esc(c["slug"])}/"><strong>{esc(c["name"])}</strong></a> ({esc(c["neighborhood"])})</li>'
                for c, _ in matched_entries
            )
            clinics_cell = f'<ul class="cell-list">{clinics_li}</ul>'
        else:
            clinics_cell = "Not stated in clinic data"

        # Column 3: Platform Attributes (sourced strictly from clinics.json devices[] + playbook Section 3)
        attr_items = []
        if plat.get("playbook_attrs"):
            attr_items.append(f"<li>{esc(plat['playbook_attrs'])}</li>")
        for c, hits in matched_entries:
            for h in hits:
                attr_items.append(f"<li><strong>{esc(c['name'])}:</strong> {esc(h)}</li>")
        if plat["name"] == "Potenza™":
            attr_items.append(
                "<li><em>Further platform attributes (needle insulation, depth, pulse modes):</em> Not stated in clinic data.</li>"
            )
        elif plat["name"] == "InMode Morpheus8":
            attr_items.append(
                "<li><em>Needle insulation / depth specifications:</em> Not stated in clinic data.</li>"
            )
        attr_cell = (
            f'<ul class="cell-list">{"".join(attr_items)}</ul>'
            if attr_items
            else "Not stated in clinic data"
        )

        # Column 4: Fitzpatrick / Skin-Tone Notes (from clinic data only)
        other_pats = [op for op in all_plat_patterns if op != plat["pattern"]]
        skin_items = []
        for c, _ in matched_entries:
            note = extract_platform_skin_tone_for_clinic(
                c, spec["service_slug"], plat["pattern"], other_pats
            )
            if note:
                skin_items.append(
                    f"<li><strong>{esc(c['name'])}:</strong> {esc(note)}</li>"
                )
        skin_cell = (
            f'<ul class="cell-list">{"".join(skin_items)}</ul>'
            if skin_items
            else '<span class="cell-flag is-no">Not stated in clinic data</span>'
        )

        # Column 5: Published Montreal Prices (attributed per clinic; otherwise Not published)
        price_items = []
        any_published = False
        for c, hits in matched_entries:
            p_text = extract_service_price(c, spec["service_slug"])
            is_multi_fleet = any(
                re.search(r"varies\s+by\s+clinic|select\s+clinics", h, re.I)
                for h in hits
            )
            if p_text != "Not published":
                any_published = True
                if is_multi_fleet:
                    price_items.append(
                        f"<li><strong>{esc(c['name'])}:</strong> {esc(p_text)} <em>(clinic-wide range across listed platforms; platform-specific price not separately stated)</em></li>"
                    )
                else:
                    price_items.append(
                        f"<li><strong>{esc(c['name'])}:</strong> {esc(p_text)}</li>"
                    )
            else:
                price_items.append(
                    f"<li><strong>{esc(c['name'])}:</strong> Not published</li>"
                )
        price_cell = (
            f'<ul class="cell-list">{"".join(price_items)}</ul>'
            if any_published
            else '<span class="cell-flag is-no">Not published</span>'
        )

        rows_html.append(
            f"""
            <tr>
              <td>
                <div class="cell-clinic-name">{esc(plat['name'])}</div>
                <span class="badge badge-accent">{len(matched_entries)} Montreal {'clinic' if len(matched_entries) == 1 else 'clinics'}</span>
              </td>
              <td>{clinics_cell}</td>
              <td>{attr_cell}</td>
              <td>{skin_cell}</td>
              <td>{price_cell}</td>
            </tr>"""
        )

    matched_list = sorted(all_matched_clinics.values(), key=lambda x: x["name"].lower())
    last_reviewed = latest_reviewed_date(matched_list)
    schema_date_modified = last_reviewed or BUILD_DATE

    capsule_rows = [
        ("Platforms compared", ", ".join(p["name"] for p in spec["platforms"])),
        ("Related service", f"{svc['name']} ({svc['name_fr']})"),
        (
            "Montreal clinics listing these platforms",
            f"{len(matched_list)} unique verified clinics",
        ),
        (
            "Data sourcing policy",
            "Platform attributes, skin-tone disclosures, and CAD prices come strictly from clinic records and our Section 3 wavelength enumeration; absent attributes are marked Not stated in clinic data or Not published.",
        ),
    ]
    if last_reviewed:
        capsule_rows.append(("Last reviewed", last_reviewed))

    capsule_rows_html = "".join(
        f"""
            <div class="answer-capsule-row">
              <dt>{esc(label)}</dt>
              <dd>{esc(val)}</dd>
            </div>"""
        for label, val in capsule_rows
    )

    body = f"""
    <div class="container">
      <div class="breadcrumbs">
        <a href="/">Home</a> <span>/</span>
        <span>{esc(city['name'])}, {esc(city['province'])}</span> <span>/</span>
        <a href="{esc(parent_path)}">{esc(svc['name'])}</a> <span>/</span>
        <span>Device Comparison</span>
      </div>
    </div>

    <section class="hero hero-compact">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> {esc(city['name'])}, {esc(city['province'])} · Device &amp; Platform Comparison</div>
        <h1>{esc(spec['h1'])}</h1>
        <p class="lead">{esc(spec['lead'])}</p>
        <aside class="answer-capsule" aria-label="Device comparison summary">
          <div class="answer-capsule-title">At-a-Glance Platform Summary · {esc(city['name'])}, {esc(city['province'])}</div>
          <dl class="answer-capsule-list">{capsule_rows_html}
          </dl>
        </aside>
        <div class="hero-actions" style="margin-top:18px;">
          <a href="{esc(compare_path)}" class="btn btn-primary btn-sm">Compare All {esc(svc['name'])} Clinics →</a>
          <a href="{esc(parent_path)}" class="btn btn-secondary btn-sm">← {esc(svc['name'])} Overview</a>
        </div>
        <div class="notice-strip">
          <strong>Educational Comparison Only:</strong> {esc(city['regulatory_note'])}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Platform Criteria Table ({len(spec['platforms'])} Platforms)</h2>
            <p class="section-desc">Each row lists the verified Montreal clinics naming that platform in clinic data, along with only the attributes, Fitzpatrick / skin-tone notes, and CAD prices supported by those clinic records. Sponsored slots are excluded.</p>
          </div>
        </div>
        <div class="table-scroll">
          <table class="compare-table">
            <thead>
              <tr>
                <th>Platform</th>
                <th>Montreal Clinics Listing Platform</th>
                <th>Platform Attributes (Clinic Data)</th>
                <th>Fitzpatrick / Skin-Tone Notes (Clinic Data)</th>
                <th>Published Montreal Prices (CAD, pre-tax)</th>
              </tr>
            </thead>
            <tbody>
              {''.join(rows_html)}
            </tbody>
          </table>
        </div>
      </div>
    </section>
    """

    ld: list[dict[str, Any]] = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": f"{svc['name']} in {city['name']}", "item": f"{SITE_URL}{parent_path}"},
                {"@type": "ListItem", "position": 3, "name": spec["h1"], "item": f"{SITE_URL}{canonical_path}"},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": spec["title"],
            "url": f"{SITE_URL}{canonical_path}",
            "description": spec["description"],
            "inLanguage": "en-CA",
            "dateModified": schema_date_modified,
            "isPartOf": {
                "@type": "WebSite",
                "name": "Clarté Index",
                "url": f"{SITE_URL}/",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": f"Montreal Clinics Operating {spec['h1']}",
            "numberOfItems": len(matched_list),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": c["name"],
                    "url": f"{SITE_URL}/clinics/{c['slug']}/",
                }
                for i, c in enumerate(matched_list)
            ],
        },
    ]

    page = render_layout(
        title=spec["title"],
        description=spec["description"],
        canonical_path=canonical_path,
        body_html=body,
        json_ld_blocks=ld,
        services=services,
        active_nav="services",
        lang="en",
    )
    write_file(f"montreal/devices/{spec['slug']}/index.html", page)
    return (canonical_path, schema_date_modified, len(spec["platforms"]), len(matched_list))


def build_westmount_hub(
    city: dict[str, Any],
    clinics: list[dict[str, Any]],
    rubric: dict[str, Any],
    services_map: dict[str, dict[str, Any]],
    services: list[dict[str, Any]],
) -> tuple[str, str, int]:
    westmount_raw = [
        c
        for c in clinics
        if c["city"] == city["slug"]
        and not c.get("is_sponsored")
        and not c.get("is_sample")
        and "westmount" in (c.get("neighborhood") or "").lower()
    ]
    ordered = sort_clinics_by_tier_and_name(westmount_raw, rubric)
    tier_a = [c for c in ordered if clinic_data_tier(c, rubric) == "A"]
    tier_b = [c for c in ordered if clinic_data_tier(c, rubric) == "B"]

    canonical_path = f"/{city['slug']}/westmount/"
    last_reviewed = latest_reviewed_date(ordered)
    schema_date_modified = last_reviewed or BUILD_DATE

    table_rows_html = []
    profile_cards_html = []
    for c in ordered:
        tier = clinic_data_tier(c, rubric)
        nn_count = count_non_null_scores(c, rubric)
        row_cls = ' class="is-partial"' if tier == "B" else ""
        tier_badge = (
            '<span class="badge badge-partial">Partial Data</span>'
            if tier == "B"
            else f'<span class="badge badge-accent">Tier A ({nn_count}/6 scored)</span>'
        )
        langs_badge = f'<span class="badge badge-sample">{" / ".join(c["languages"])}</span>'

        svc_links = "".join(
            f'<a class="badge badge-accent" href="/{esc(city["slug"])}/{esc(s)}/">{esc(services_map[s]["name"])}</a>'
            for s in c.get("services", [])
            if s in services_map
        )

        cred = extract_credentials_info(c)
        cred_badge = (
            '<span class="cell-flag is-warn">Pending CMQ/OIIQ verification</span>'
            if cred["pending_licence"]
            else ""
        )
        cred_html = f"""
          {cred_badge}
          <div class="cred-block">
            <p><strong>Medical director:</strong> {esc(cred['medical_director'])}</p>
            <p><strong>Operators:</strong> {esc(cred['operators'])}</p>
          </div>"""

        raw_pricing = (c.get("pricing_notes") or "").strip()
        if not raw_pricing or re.match(r"^No published pricing found", raw_pricing, re.I):
            price_html = '<span class="cell-flag is-no">Not published</span>'
        else:
            price_html = esc(raw_pricing)

        dim_scores_html = render_table_dimension_scores(c, rubric)

        table_rows_html.append(
            f"""
            <tr{row_cls}>
              <td>
                <div class="cell-clinic-name"><a href="/clinics/{esc(c['slug'])}/">{esc(c['name'])}</a></div>
                <div>{esc(c['neighborhood'])}</div>
                <div class="cell-meta-stack">
                  {langs_badge}
                  {tier_badge}
                </div>
              </td>
              <td><div style="display:flex; flex-wrap:wrap; gap:5px;">{svc_links}</div></td>
              <td>{cred_html}</td>
              <td>{price_html}</td>
              <td>{dim_scores_html}</td>
            </tr>"""
        )

        devices_li = "".join(f"<li>{esc(d)}</li>" for d in c.get("devices", []))
        profile_cards_html.append(
            f"""
            <article class="clinic-card">
              <div class="clinic-top">
                <div class="clinic-title-block">
                  <div class="clinic-tags">
                    <span class="badge badge-sample">{esc(c['verified_status'])}</span>
                    {langs_badge}
                    <span class="badge badge-sample">{esc(c['neighborhood'])}</span>
                    {tier_badge}
                  </div>
                  <h3><a href="/clinics/{esc(c['slug'])}/">{esc(c['name'])}</a></h3>
                  <p class="clinic-summary">{esc(c['summary'])}</p>
                </div>
              </div>
              <div class="glance-grid">
                <div>
                  <div class="tech-item-label">Devices Listed</div>
                  <ul class="device-pills">{devices_li}</ul>
                </div>
                <div>
                  <div class="tech-item-label">Skin-Tone &amp; Consultation Notes</div>
                  <div class="tech-item-val"><strong>Fitzpatrick IV–VI:</strong> {'Yes' if c.get('fitzpatrick_iv_vi_ready') is True else ('No' if c.get('fitzpatrick_iv_vi_ready') is False else 'Not stated')} — {esc(c.get('skin_tone_notes') or 'Not stated in clinic data')}</div>
                  <div class="tech-item-val" style="margin-top:8px;"><strong>Consultation:</strong> {esc(c.get('consultation_notes') or 'Not published')}</div>
                </div>
              </div>
              <div class="clinic-actions">
                <span style="font-size:0.76rem; font-family:var(--mono); color:var(--ink-soft);">Last reviewed: {esc(c['last_reviewed'])}</span>
                <a href="/clinics/{esc(c['slug'])}/" class="btn btn-secondary btn-sm">Open Clinic Profile →</a>
              </div>
            </article>"""
        )

    # Programmatically find all Part 1 compare pages that include at least one Westmount clinic
    compare_cards_html = []
    for svc_slug in COMPARE_SERVICE_SLUGS:
        wm_for_svc = [c for c in ordered if svc_slug in c.get("services", [])]
        if not wm_for_svc:
            continue
        svc = services_map[svc_slug]
        wm_names = ", ".join(c["name"] for c in wm_for_svc)
        compare_cards_html.append(
            f"""
            <a class="card" href="/{esc(city['slug'])}/{esc(svc_slug)}/compare/">
              <div class="card-meta">
                <span>Side-by-Side Comparison</span>
                <span>{len(wm_for_svc)} Westmount {'clinic' if len(wm_for_svc) == 1 else 'clinics'}</span>
              </div>
              <h3>{esc(svc['name'])} Comparison</h3>
              <p>Includes {esc(wm_names)} alongside all qualifying Montreal clinics.</p>
              <div class="card-link">Open comparison table →</div>
            </a>"""
        )

    capsule_rows = [
        ("Area", "Westmount, Montreal, QC (Greene Ave / Sherbrooke W)"),
        (
            "Westmount clinics listed",
            f"{len(ordered)} verified clinics ({len(tier_a)} Tier A; {len(tier_b)} Tier B Partial Data)",
        ),
        (
            "Sponsored placement policy",
            "No sponsored or placeholder clinics appear on this hub. Ordered by data-completeness tier, then alphabetically.",
        ),
    ]
    if last_reviewed:
        capsule_rows.append(("Last reviewed", last_reviewed))

    capsule_rows_html = "".join(
        f"""
            <div class="answer-capsule-row">
              <dt>{esc(label)}</dt>
              <dd>{esc(val)}</dd>
            </div>"""
        for label, val in capsule_rows
    )

    body = f"""
    <div class="container">
      <div class="breadcrumbs">
        <a href="/">Home</a> <span>/</span>
        <span>{esc(city['name'])}, {esc(city['province'])}</span> <span>/</span>
        <span>Westmount</span>
      </div>
    </div>

    <section class="hero hero-compact">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> {esc(city['name'])}, {esc(city['province'])} · Neighborhood Hub</div>
        <h1>Medical Aesthetics Clinics in Westmount, Montreal</h1>
        <p class="lead">Directory hub for people comparing medical aesthetics clinics, medispas, neuromodulators, and dermatology-led practices in Westmount (Greene Ave / Sherbrooke W) — derived strictly from sourced Montreal clinic records.</p>
        <aside class="answer-capsule" aria-label="Westmount hub summary">
          <div class="answer-capsule-title">At-a-Glance Summary · Westmount, {esc(city['name'])}, {esc(city['province'])}</div>
          <dl class="answer-capsule-list">{capsule_rows_html}
          </dl>
        </aside>
        <div class="notice-strip">
          <strong>Educational Comparison Only:</strong> {esc(city['regulatory_note'])}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Westmount Clinics Overview ({len(ordered)} Clinics)</h2>
            <p class="section-desc">Includes every organic clinic in our Montreal dataset whose documented location mentions Westmount, with linked service offerings, medical director disclosures, published CAD pricing notes, and individual rubric dimension scores.</p>
          </div>
        </div>
        <div class="table-scroll">
          <table class="compare-table">
            <thead>
              <tr>
                <th>Clinic &amp; Location</th>
                <th>Services Offered</th>
                <th>Medical Director &amp; Operators</th>
                <th>Published Pricing Notes (CAD, pre-tax)</th>
                <th>Per-Dimension Scores</th>
              </tr>
            </thead>
            <tbody>
              {''.join(table_rows_html)}
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Service Comparisons Including Westmount Clinics</h2>
            <p class="section-desc">Compare Westmount clinics side by side against other verified Island of Montreal clinics by treatment category.</p>
          </div>
        </div>
        <div class="grid-2">
          {''.join(compare_cards_html)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Westmount Clinic Summaries</h2>
          </div>
        </div>
        <div class="clinic-list">
          {''.join(profile_cards_html)}
        </div>
      </div>
    </section>
    """

    page_title = "Medical Aesthetics Clinics in Westmount, Montreal | Clarté Index"
    page_desc = (
        f"Compare {len(ordered)} verified medical aesthetics clinics in Westmount, Montreal "
        "on services offered, named devices, medical director disclosures, published CAD pricing, and individual rubric scores."
    )

    ld: list[dict[str, Any]] = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": "Westmount, Montreal", "item": f"{SITE_URL}{canonical_path}"},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": page_title,
            "url": f"{SITE_URL}{canonical_path}",
            "description": page_desc,
            "inLanguage": "en-CA",
            "dateModified": schema_date_modified,
            "isPartOf": {
                "@type": "WebSite",
                "name": "Clarté Index",
                "url": f"{SITE_URL}/",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Medical Aesthetics Clinics in Westmount, Montreal",
            "numberOfItems": len(ordered),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": c["name"],
                    "url": f"{SITE_URL}/clinics/{c['slug']}/",
                }
                for i, c in enumerate(ordered)
            ],
        },
    ]

    page = render_layout(
        title=page_title,
        description=page_desc,
        canonical_path=canonical_path,
        body_html=body,
        json_ld_blocks=ld,
        services=services,
        active_nav="services",
        lang="en",
    )
    write_file(f"{city['slug']}/westmount/index.html", page)
    return (canonical_path, schema_date_modified, len(ordered))


def build_llms_txt(
    cities: list[dict[str, Any]],
    services: list[dict[str, Any]],
    rubric: dict[str, Any],
    clinics: list[dict[str, Any]],
    compare_meta: list[tuple[dict[str, Any], str, int]],
    device_meta: list[tuple[dict[str, Any], int, int]],
    westmount_count: int,
) -> None:
    cities_map = {c["slug"]: c for c in cities}
    active_cities = [c for c in cities if c["is_active"]]
    organic_clinics = [c for c in clinics if not c["is_sponsored"]]
    sponsored_clinics = [c for c in clinics if c["is_sponsored"]]

    lines: list[str] = [
        "# Clarté Index",
        "",
        f"> {MISSION_ONE_LINE}",
        "",
        f"Canonical URL: {SITE_URL}/",
        f"Build date: {BUILD_DATE}",
        "",
        f"## Methodology & Scoring Rubric (v{rubric['version']})",
        "",
        f"Scale: {rubric['scoring_scale']['min']}–{rubric['scoring_scale']['max']} ({rubric['scoring_scale']['label']}).",
        "",
    ]

    for dim in rubric["dimensions"]:
        lines.append(f"- **{dim['label']} ({dim['weight_pct']}%)**: {dim['description']}")

    lines.extend(
        [
            "",
            "## Editorial & Integrity Policy",
            "",
            rubric["policy_statement"],
            "",
        ]
    )
    for principle in rubric["editorial_principles"]:
        lines.append(
            f"- {principle.replace('Unverified or template entries', 'Unverified or placeholder entries')}"
        )

    lines.extend(
        [
            "- Sponsored Isolation: Optional sponsored slots are separated from organic rankings, labeled Paid Placement, use rel=\"sponsored\" links, and never influence rubric scores.",
            "- Sourced Data Only: Clinic details reflect publicly verifiable clinical sources with explicit verification status and last-reviewed dates; no reviews, ratings, or prices are invented.",
            "",
            "## Core Pages",
            "",
            f"- [Home (EN)]({SITE_URL}/): Clarté Index directory overview and active city benchmarks.",
            f"- [Accueil (FR)]({SITE_URL}/fr/): Version française du répertoire Clarté Index pour Montréal.",
            f"- [Methodology]({SITE_URL}/methodology/): Public {rubric['scoring_scale']['max']}-point weighted scoring rubric and zero-pay-to-rank policy.",
        ]
    )

    for city in active_cities:
        lines.extend(
            [
                "",
                f"## {city['name']} Service Pages — English ({len(services)} services)",
                "",
            ]
        )
        for svc in services:
            count = sum(
                1
                for cl in organic_clinics
                if cl["city"] == city["slug"] and svc["slug"] in cl["services"]
            )
            lines.append(
                f"- [{svc['name']} / {svc['name_fr']}]({SITE_URL}/{city['slug']}/{svc['slug']}/): {count} {city['name']} clinics"
            )

        lines.extend(
            [
                "",
                f"## {city['name_fr']} Service Pages — Français ({len(services)} services)",
                "",
            ]
        )
        for svc in services:
            count = sum(
                1
                for cl in organic_clinics
                if cl["city"] == city["slug"] and svc["slug"] in cl["services"]
            )
            lines.append(
                f"- [{svc['name_fr']} ({svc['name']})]({SITE_URL}/fr/{city['slug']}/{svc['slug_fr']}/): {count} cliniques à {city['name_fr']}"
            )

    lines.extend(
        [
            "",
            f"## Montreal Deep Clinic-vs-Clinic Comparisons ({len(compare_meta)} pages)",
            "",
        ]
    )
    for svc, path, row_count in compare_meta:
        lines.append(
            f"- [{svc['name']} Clinics in Montreal — Side-by-Side Comparison]({SITE_URL}{path}): {row_count} Montreal clinics compared"
        )

    lines.extend(
        [
            "",
            f"## Montreal Device & Platform Comparisons ({len(device_meta)} pages)",
            "",
        ]
    )
    for spec, plat_count, clinic_count in device_meta:
        lines.append(
            f"- [{spec['h1']}]({SITE_URL}{spec['path']}): {plat_count} platforms across {clinic_count} verified Montreal clinics"
        )

    lines.extend(
        [
            "",
            "## Montreal Neighborhood Hubs (1 page)",
            "",
            f"- [Medical Aesthetics Clinics in Westmount, Montreal]({SITE_URL}/montreal/westmount/): {westmount_count} Westmount clinics",
            "",
            f"## Clinic Profiles ({len(organic_clinics)} clinics)",
            "",
        ]
    )
    for cl in organic_clinics:
        city_name = cities_map[cl["city"]]["name"]
        lines.append(
            f"- [{cl['name']}]({SITE_URL}/clinics/{cl['slug']}/) — {cl['neighborhood']}, {city_name} | Status: {cl['verified_status']}"
        )

    if sponsored_clinics:
        lines.extend(
            [
                "",
                f"## Sponsored Slot Disclosures ({len(sponsored_clinics)} placeholder)",
                "",
            ]
        )
        for sp in sponsored_clinics:
            city_name = cities_map[sp["city"]]["name"]
            lines.append(
                f"- [{sp['name']}]({SITE_URL}/clinics/{sp['slug']}/) — {sp['neighborhood']}, {city_name} | Status: {sp['verified_status']} | Paid Placement (isolated from organic rankings)"
            )

    lines.append("")
    write_file("llms.txt", "\n".join(lines))


def build_sitemap_and_robots(entries: list[dict[str, Any]]) -> None:
    url_blocks = []
    for entry in entries:
        loc = f"{SITE_URL}{entry['path']}"
        alt_lines = ""
        if entry.get("alt_en") and entry.get("alt_fr"):
            en_href = f"{SITE_URL}{entry['alt_en']}"
            fr_href = f"{SITE_URL}{entry['alt_fr']}"
            alt_lines = (
                f'\n    <xhtml:link rel="alternate" hreflang="en-CA" href="{esc(en_href)}"/>'
                f'\n    <xhtml:link rel="alternate" hreflang="fr-CA" href="{esc(fr_href)}"/>'
                f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{esc(en_href)}"/>'
            )
        lastmod = entry.get("lastmod") or BUILD_DATE
        url_blocks.append(
            f"  <url>\n"
            f"    <loc>{esc(loc)}</loc>{alt_lines}\n"
            f"    <lastmod>{esc(lastmod)}</lastmod>\n"
            f"    <changefreq>weekly</changefreq>\n"
            f"  </url>"
        )

    url_entries = "\n".join(url_blocks)
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
{url_entries}
</urlset>
"""
    write_file("sitemap.xml", sitemap)

    robots = f"""# Clarté Index — Search & AI Answer Crawler Friendly
# LLM index: {SITE_URL}/llms.txt
User-agent: *
Allow: /
Allow: /llms.txt

User-agent: OAI-SearchBot
Allow: /
Allow: /llms.txt

User-agent: GPTBot
Allow: /
Allow: /llms.txt

User-agent: ClaudeBot
Allow: /
Allow: /llms.txt

User-agent: PerplexityBot
Allow: /
Allow: /llms.txt

Sitemap: {SITE_URL}/sitemap.xml
"""
    write_file("robots.txt", robots)


def main() -> None:
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    cities = load_json("cities.json")
    services = load_json("services.json")
    rubric = load_json("rubric.json")
    clinics = load_json("clinics.json")

    cities_map = {c["slug"]: c for c in cities}
    services_map = {s["slug"]: s for s in services}

    write_file("assets/styles.css", generate_styles())
    write_file("assets/app.js", generate_js())

    sitemap_entries: list[dict[str, Any]] = [
        {"path": "/", "alt_en": "/", "alt_fr": "/fr/"},
        {"path": "/fr/", "alt_en": "/", "alt_fr": "/fr/"},
        {"path": "/methodology/", "lastmod": valid_iso_date(rubric.get("last_updated")) or BUILD_DATE},
    ]
    build_home(cities, services, rubric, clinics)
    build_home_fr(cities, services, rubric, clinics)
    build_methodology(rubric, services)
    html_pages = 3

    compare_meta: list[tuple[dict[str, Any], str, int]] = []
    device_meta: list[tuple[dict[str, Any], int, int]] = []
    westmount_count = 0

    for city in cities:
        if not city["is_active"]:
            continue
        for svc in services:
            organic_svc = [
                c for c in clinics
                if c["city"] == city["slug"] and not c["is_sponsored"] and svc["slug"] in c["services"]
            ]
            svc_lastmod = latest_reviewed_date(organic_svc) or BUILD_DATE
            en_path = f"/{city['slug']}/{svc['slug']}/"
            fr_path = f"/fr/{city['slug']}/{svc['slug_fr']}/"

            build_service_city_page(city, svc, clinics, rubric, services, lang="en")
            build_service_city_page(city, svc, clinics, rubric, services, lang="fr")
            html_pages += 2

            sitemap_entries.append({"path": en_path, "alt_en": en_path, "alt_fr": fr_path, "lastmod": svc_lastmod})
            sitemap_entries.append({"path": fr_path, "alt_en": en_path, "alt_fr": fr_path, "lastmod": svc_lastmod})

        if city["slug"] == "montreal":
            for svc_slug in COMPARE_SERVICE_SLUGS:
                svc = services_map[svc_slug]
                cmp_path, cmp_lastmod, row_count = build_service_compare_page(
                    city, svc, clinics, rubric, services
                )
                html_pages += 1
                sitemap_entries.append({"path": cmp_path, "lastmod": cmp_lastmod})
                compare_meta.append((svc, cmp_path, row_count))

            for spec in DEVICE_PAGES_SPEC:
                dev_path, dev_lastmod, plat_count, clinic_count = build_device_comparison_page(
                    city, spec, clinics, services_map, services
                )
                html_pages += 1
                sitemap_entries.append({"path": dev_path, "lastmod": dev_lastmod})
                device_meta.append((spec, plat_count, clinic_count))

            wm_path, wm_lastmod, westmount_count = build_westmount_hub(
                city, clinics, rubric, services_map, services
            )
            html_pages += 1
            sitemap_entries.append({"path": wm_path, "lastmod": wm_lastmod})

    for clinic in clinics:
        build_clinic_profile(clinic, cities_map, services_map, rubric, services)
        html_pages += 1
        if not (clinic.get("is_sponsored") or clinic.get("is_sample")):
            sitemap_entries.append(
                {
                    "path": f"/clinics/{clinic['slug']}/",
                    "lastmod": valid_iso_date(clinic.get("last_reviewed")) or BUILD_DATE,
                }
            )

    build_llms_txt(
        cities,
        services,
        rubric,
        clinics,
        compare_meta=compare_meta,
        device_meta=device_meta,
        westmount_count=westmount_count,
    )
    build_sitemap_and_robots(sitemap_entries)

    # Hosting convenience files
    write_file(
        "_headers",
        "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n",
    )
    write_file(
        "vercel.json",
        json.dumps({"cleanUrls": True, "trailingSlash": True}, indent=2) + "\n",
    )

    print(f"Built {html_pages} HTML pages ({len(sitemap_entries)} sitemap URLs) into {DIST_DIR}")


if __name__ == "__main__":
    main()
