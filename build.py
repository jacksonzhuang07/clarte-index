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
import shutil
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
DIST_DIR = ROOT / "dist"
SITE_URL = os.environ.get("SITE_URL", "https://clarteindex.ca").rstrip("/")
BUILD_DATE = date.today().isoformat()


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


def write_file(rel_path: str, content: str) -> None:
    out = DIST_DIR / rel_path.lstrip("/")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")


def generate_styles() -> str:
    return """/* Clarté Index — Clinical-Luxury Design System */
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
  --radius: 10px;
  --radius-sm: 6px;
  --shadow: 0 2px 12px rgba(22, 27, 26, 0.04);
  --shadow-hover: 0 8px 24px rgba(22, 27, 26, 0.07);
  --serif: "Newsreader", "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}

*, *::before, *::after { box-sizing: border-box; }

html { scroll-behavior: smooth; }

body {
  margin: 0;
  font-family: var(--sans);
  background: var(--bg);
  color: var(--ink);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}

a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }

.container {
  width: 100%;
  max-width: 1120px;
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
  height: 68px;
  gap: 16px;
}

.brand {
  display: flex;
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
  font-size: 0.72rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--ink-soft);
}

.site-nav {
  display: flex;
  align-items: center;
  gap: 20px;
  flex-wrap: wrap;
}

.site-nav a {
  font-size: 0.88rem;
  color: var(--ink-muted);
  font-weight: 500;
  text-decoration: none;
  transition: color 0.15s ease;
}

.site-nav a:hover, .site-nav a.active {
  color: var(--accent);
}

.nav-pill {
  font-size: 0.75rem;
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
  font-size: 0.82rem;
  color: var(--ink-soft);
  padding: 20px 0 6px;
  flex-wrap: wrap;
}

.breadcrumbs a { color: var(--ink-muted); }

/* Hero */
.hero {
  padding: 64px 0 48px;
  border-bottom: 1px solid var(--border);
}

.eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-family: var(--mono);
  font-size: 0.74rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 18px;
}

.eyebrow-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--accent);
}

h1, h2, h3 {
  font-family: var(--serif);
  font-weight: 400;
  letter-spacing: -0.02em;
  color: var(--ink);
  margin: 0 0 12px;
}

h1 { font-size: clamp(2.1rem, 4vw, 3.25rem); line-height: 1.12; }
h2 { font-size: clamp(1.55rem, 2.5vw, 2.1rem); line-height: 1.2; }
h3 { font-size: 1.25rem; line-height: 1.3; }

.lead {
  font-size: 1.08rem;
  color: var(--ink-muted);
  max-width: 68ch;
  margin: 0 0 24px;
}

.hero-actions {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  align-items: center;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 11px 20px;
  border-radius: var(--radius-sm);
  font-size: 0.9rem;
  font-weight: 500;
  cursor: pointer;
  border: 1px solid transparent;
  transition: all 0.15s ease;
  text-decoration: none;
}

.btn:hover { text-decoration: none; }
.btn-primary {
  background: var(--accent);
  color: #fff;
}
.btn-primary:hover { background: #163731; }

.btn-secondary {
  background: var(--surface);
  color: var(--ink);
  border-color: var(--border-strong);
}
.btn-secondary:hover { border-color: var(--accent); color: var(--accent); }

/* Notice Strip */
.notice-strip {
  margin: 24px 0 0;
  padding: 12px 16px;
  background: var(--surface-tint);
  border-left: 3px solid var(--accent);
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  font-size: 0.84rem;
  color: var(--ink-muted);
}

/* Sections */
.section {
  padding: 52px 0;
  border-bottom: 1px solid var(--border);
}

.section:last-of-type { border-bottom: none; }

.section-header {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 28px;
  flex-wrap: wrap;
}

.section-desc {
  color: var(--ink-muted);
  max-width: 64ch;
  margin: 0;
  font-size: 0.96rem;
}

/* Grids */
.grid-3 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
  gap: 20px;
}

.grid-2 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 20px;
}

.grid-4 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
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
  gap: 12px;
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
  font-size: 0.72rem;
  color: var(--ink-soft);
  text-transform: uppercase;
  letter-spacing: 0.06em;
}

.card p { margin: 0; color: var(--ink-muted); font-size: 0.92rem; }

/* Badges */
.badge {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 3px 9px;
  border-radius: 999px;
  font-size: 0.72rem;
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

/* Filters bar */
.filters-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
  padding: 16px 20px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  margin-bottom: 24px;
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
  padding: 7px 12px;
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  background: var(--bg);
  color: var(--ink);
}

.filter-toggle {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 0.84rem;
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
  font-size: 0.78rem;
  color: var(--ink-soft);
}

/* Clinic Listing Cards */
.clinic-list {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.clinic-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 24px;
  box-shadow: var(--shadow);
}

.clinic-card.is-sponsored {
  border-color: rgba(156, 122, 60, 0.45);
  background: linear-gradient(180deg, #FDFBF7 0%, #FFFFFF 100%);
}

.clinic-top {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 20px;
  flex-wrap: wrap;
}

.clinic-title-block h3 {
  margin-bottom: 6px;
}

.clinic-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 10px;
}

.score-box {
  min-width: 118px;
  text-align: center;
  padding: 12px 14px;
  background: var(--surface-tint);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
}

.score-value {
  font-family: var(--serif);
  font-size: 1.55rem;
  line-height: 1.1;
  color: var(--ink);
}

.score-label {
  font-family: var(--mono);
  font-size: 0.68rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink-soft);
  margin-top: 4px;
}

.tech-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 14px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid var(--border);
}

.tech-item-label {
  font-family: var(--mono);
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink-soft);
  margin-bottom: 4px;
}

.tech-item-val {
  font-size: 0.86rem;
  color: var(--ink);
}

/* Expandable Details */
details.tech-drawer {
  margin-top: 14px;
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 10px 14px;
}

details.tech-drawer summary {
  cursor: pointer;
  font-size: 0.86rem;
  font-weight: 500;
  color: var(--accent);
  list-style: none;
}

details.tech-drawer summary::before {
  content: "+ ";
  font-family: var(--mono);
}

details.tech-drawer[open] summary::before {
  content: "− ";
}

.drawer-body {
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px solid var(--border);
  font-size: 0.88rem;
  color: var(--ink-muted);
}

.drawer-body ul {
  margin: 6px 0 12px;
  padding-left: 18px;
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

/* Rubric Bars */
.rubric-row {
  display: grid;
  grid-template-columns: 220px 1fr 70px;
  gap: 14px;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid var(--border);
}

.rubric-row:last-child { border-bottom: none; }

.rubric-bar-track {
  height: 10px;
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

.rubric-pct {
  font-family: var(--mono);
  font-size: 0.84rem;
  text-align: right;
  color: var(--ink);
}

/* FAQ */
.faq-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

details.faq-item {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 16px 20px;
}

details.faq-item summary {
  cursor: pointer;
  font-weight: 500;
  color: var(--ink);
  font-size: 0.96rem;
}

details.faq-item p {
  margin: 10px 0 0;
  color: var(--ink-muted);
  font-size: 0.92rem;
}

/* Sponsored Slot Separation */
.sponsored-section {
  margin: 28px 0 12px;
  padding: 18px 20px;
  background: var(--brass-light);
  border: 1px dashed rgba(156, 122, 60, 0.5);
  border-radius: var(--radius);
}

.sponsored-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 10px;
  flex-wrap: wrap;
}

/* Methodology callout */
.methodology-box {
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 4px solid var(--accent);
  border-radius: var(--radius);
  padding: 24px;
}

/* Footer */
.site-footer {
  margin-top: 64px;
  padding: 40px 0;
  background: var(--surface-tint);
  border-top: 1px solid var(--border);
  font-size: 0.85rem;
  color: var(--ink-muted);
}

.footer-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 28px;
  margin-bottom: 24px;
}

.footer-disclaimer {
  padding-top: 20px;
  border-top: 1px solid var(--border-strong);
  font-size: 0.8rem;
  color: var(--ink-soft);
  max-width: 90ch;
}

@media (max-width: 720px) {
  .rubric-row { grid-template-columns: 1fr; gap: 6px; }
  .rubric-pct { text-align: left; }
  .filter-count { margin-left: 0; }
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
      countEl.textContent = `Showing ${visible.length} of ${cards.length} template entries`;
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
    active_nav: str = "",
    has_fr_alt: bool = True,
) -> str:
    canonical_url = f"{SITE_URL}{canonical_path}"
    hreflang_tags = ""
    if has_fr_alt:
        hreflang_tags = (
            f'\n  <link rel="alternate" hreflang="en-CA" href="{esc(canonical_url)}">'
            f'\n  <link rel="alternate" hreflang="fr-CA" href="{esc(SITE_URL)}/fr{esc(canonical_path)}">'
            f'\n  <link rel="alternate" hreflang="x-default" href="{esc(canonical_url)}">'
        )

    ld_scripts = "\n".join(
        f'  <script type="application/ld+json">\n{json.dumps(block, indent=2, ensure_ascii=False)}\n  </script>'
        for block in json_ld_blocks
    )

    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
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
      <a href="/" class="brand">Clarté Index <span class="brand-sub">Canada</span></a>
      <nav class="site-nav" aria-label="Primary navigation">
        <a href="/montreal/laser-hair-removal/" class="{ 'active' if active_nav == 'services' else '' }">Montreal Services</a>
        <a href="/methodology/" class="{ 'active' if active_nav == 'methodology' else '' }">Methodology</a>
        <span class="nav-pill">EN / FR Schema</span>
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
          <p style="margin-top: 8px;">Independent medical aesthetics directory framework launching in Montreal, QC. Organic rankings cannot be purchased.</p>
        </div>
        <div>
          <div class="tech-item-label">Montreal Core Services</div>
          <p style="display:flex; flex-direction:column; gap:4px; margin:6px 0 0;">
            <a href="/montreal/laser-hair-removal/">Laser Hair Removal</a>
            <a href="/montreal/rf-microneedling/">RF Microneedling</a>
            <a href="/montreal/injectables-neuromodulators/">Injectables &amp; Neuromodulators</a>
            <a href="/montreal/bbl-ipl-photofacial/">BBL / IPL Photofacial</a>
            <a href="/montreal/medical-facials-peels/">Medical Facials &amp; Peels</a>
          </p>
        </div>
        <div>
          <div class="tech-item-label">Integrity &amp; Expansion</div>
          <p style="display:flex; flex-direction:column; gap:4px; margin:6px 0 0;">
            <a href="/methodology/">Public Scoring Rubric</a>
            <span>Ottawa, ON (Coming Soon)</span>
            <span>Toronto, ON (Coming Soon)</span>
            <span>Vancouver, BC (Coming Soon)</span>
          </p>
        </div>
      </div>
      <div class="footer-disclaimer">
        <strong>Educational &amp; Regulatory Notice (Québec / CMQ &amp; YMYL):</strong> Information on Clarté Index is provided strictly for educational and comparative purposes and does not constitute medical advice, diagnosis, or treatment recommendations. In Québec, regulated medical aesthetic procedures are overseen by licensed professionals registered with the Collège des médecins du Québec (CMQ) and Ordre des infirmières et infirmiers du Québec (OIIQ). Sample clinic entries displayed in this MVP are templates pending primary verification—no fabricated reviews, prices, or ratings are published. Build date: {BUILD_DATE}.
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
            <span>{count} template entries</span>
          </div>
          <h3>{esc(svc['name'])}</h3>
          <p>{esc(svc['summary'])}</p>
          <div style="margin-top:auto; font-size:0.84rem; font-weight:500; color:var(--accent);">View Montreal benchmark →</div>
        </a>""")

    rubric_preview = "".join(
        f"""
        <div class="rubric-row">
          <div>
            <strong>{esc(d['label'])}</strong>
            <div style="font-size:0.82rem; color:var(--ink-soft);">{esc(d['description'])}</div>
          </div>
          <div class="rubric-bar-track"><div class="rubric-bar-fill" style="width:{d['weight_pct']*3}%;"></div></div>
          <div class="rubric-pct">{d['weight_pct']}%</div>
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
          <p>{esc(c['hero_subtitle'])}</p>
          {'<a href="/montreal/laser-hair-removal/" style="font-size:0.85rem; font-weight:500; margin-top:auto;">Explore Montreal →</a>' if c['is_active'] else f'<span style="font-size:0.8rem; color:var(--ink-soft); margin-top:auto;">Planned: {esc(c["launch_quarter"])}</span>'}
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
          <strong>Data Integrity Notice:</strong> This MVP uses clearly labeled <em>Sample / Pending Verification</em> clinic templates. No reviews, prices, ratings, or device claims have been fabricated for real Montreal clinics.
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Why Clarté Exists</h2>
        <p class="section-desc">Medical aesthetics is a glamorous industry. But beneath the glamour, transparency matters more — because these treatments don't act on a surface, they act on something deeply personal and individual: your body.</p>
        <p class="section-desc" style="margin-top: 12px;">Clarté Index puts every treatment under a microscope. We examine exactly what each clinic is offering — the device and its generation, the hands operating it, the protocol, the price — and what that treatment will actually do to the body, so anyone can decide with clarity before anyone touches their skin.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Featured Montreal Categories</h2>
            <p class="section-desc">Structured evaluation benchmarks across the five core launch services, ready to scale cleanly to additional cities via JSON.</p>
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
          <a href="/methodology/" class="btn btn-secondary">Full Methodology →</a>
        </div>
        <div class="card" style="padding: 20px 28px;">
          {rubric_preview}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>Canadian Directory Roadmap</h2>
            <p class="section-desc">Multi-city architecture configured via <code>data/cities.json</code>—adding Ottawa, Toronto, or Vancouver requires flipping a single flag and supplying verified clinic rows.</p>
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
            "@type": "WebSite",
            "name": "Clarté Index",
            "url": f"{SITE_URL}/",
            "description": "Independent medical aesthetics directory benchmarking clinics on device generation, provider credentials, protocol depth, and skin-tone safety.",
            "inLanguage": ["en-CA", "fr-CA"],
        }
    ]

    page = render_layout(
        title="Clarté Index — Independent Medical Aesthetics Directory | Montreal, QC",
        description="Compare Montreal medical aesthetics clinics on device generation, CMQ/OIIQ credentials, protocol depth, and Fitzpatrick skin-tone safety. Zero pay-to-rank.",
        canonical_path="/",
        body_html=body,
        json_ld_blocks=ld,
    )
    write_file("index.html", page)


def build_methodology(rubric):
    rows = "".join(
        f"""
        <div class="rubric-row">
          <div>
            <strong>{esc(d['label'])}</strong>
            <div style="font-size:0.86rem; color:var(--ink-muted); margin-top:2px;">{esc(d['description'])}</div>
          </div>
          <div class="rubric-bar-track"><div class="rubric-bar-fill" style="width:{d['weight_pct']*3}%;"></div></div>
          <div class="rubric-pct">{d['weight_pct']}%</div>
        </div>"""
        for d in rubric["dimensions"]
    )

    principles = "".join(
        f'<div class="card"><p style="color:var(--ink); font-weight:500;">{esc(p)}</p></div>'
        for p in rubric["editorial_principles"]
    )

    body = f"""
    <div class="container">
      <div class="breadcrumbs"><a href="/">Home</a> <span>/</span> <span>Methodology</span></div>
    </div>
    <section class="hero" style="padding-top: 28px;">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> Public Rubric v{esc(rubric['version'])}</div>
        <h1>Methodology &amp; Editorial Integrity</h1>
        <p class="lead">{esc(rubric['policy_statement'])}</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Our Mission</h2>
        <p class="section-desc">Medical aesthetics is a glamorous industry. But beneath the glamour, transparency matters more — because these treatments don't act on a surface, they act on something deeply personal and individual: your body.</p>
        <p class="section-desc" style="margin-top: 12px;">Clarté Index puts every treatment under a microscope. We examine exactly what each clinic is offering — the device and its generation, the hands operating it, the protocol, the price — and what that treatment will actually do to the body, so anyone can decide with clarity before anyone touches their skin.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Weighted Technical Scoring Rubric (100 Points)</h2>
        <p class="section-desc" style="margin-bottom:20px;">Clinics are scored only once primary data (device models, public licensing, and published fee policies) is verified. Unverified template entries display <em>Pending Verification</em> instead of synthetic scores.</p>
        <div class="card" style="padding: 20px 28px;">
          {rows}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Core Editorial Safeguards</h2>
        <div class="grid-2" style="margin-top:20px;">
          {principles}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="methodology-box">
          <h3>Sponsored Placement Separation</h3>
          <p style="margin:0; color:var(--ink-muted);">Optional Sponsored Spotlight cards are visibly separated from organic listings, carry a <code>Paid Placement</code> badge, use <code>rel="sponsored"</code> outbound links, and never contribute to organic rank order or weighted scores.</p>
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
        }
    ]

    page = render_layout(
        title="Methodology & Zero Pay-to-Rank Policy | Clarté Index",
        description="Read the public 100-point weighted scoring rubric covering device generation (25%), provider credentials (25%), protocol depth (20%), safety, pricing, and follow-up.",
        canonical_path="/methodology/",
        body_html=body,
        json_ld_blocks=ld,
        active_nav="methodology",
    )
    write_file("methodology/index.html", page)


def build_service_city_page(city, svc, clinics, rubric):
    organic = [
        c for c in clinics
        if c["city"] == city["slug"] and not c["is_sponsored"] and svc["slug"] in c["services"]
    ]
    sponsored = [
        c for c in clinics
        if c["city"] == city["slug"] and c["is_sponsored"] and svc["slug"] in c["services"]
    ]
    neighborhoods = sorted({c["neighborhood"] for c in organic})
    hood_options = '<option value="all">All neighborhoods</option>' + "".join(
        f'<option value="{esc(h)}">{esc(h)}</option>' for h in neighborhoods
    )

    cards_html = []
    for idx, c in enumerate(organic):
        score = compute_weighted_score(c, rubric)
        score_disp = f"{score:.1f}" if score is not None else "Pending"
        score_num = score if score is not None else -1
        devices_li = "".join(f"<li>{esc(d)}</li>" for d in c["devices"])
        proto_li = "".join(f"<li>{esc(p)}</li>" for p in c["consumables_protocols"])

        cards_html.append(f"""
        <article class="clinic-card" data-order="{idx}" data-name="{esc(c['name'])}" data-neighborhood="{esc(c['neighborhood'])}" data-bilingual="{'true' if c['bilingual'] else 'false'}" data-fitzpatrick="{'true' if c['fitzpatrick_iv_vi_ready'] else 'false'}" data-score="{score_num}">
          <div class="clinic-top">
            <div class="clinic-title-block" style="flex:1; min-width:260px;">
              <div class="clinic-tags">
                <span class="badge badge-sample">{esc(c['verified_status'])}</span>
                <span class="badge badge-accent">{'Bilingual EN / FR' if c['bilingual'] else ' / '.join(c['languages'])}</span>
                <span class="badge badge-sample">{esc(c['neighborhood'])}</span>
              </div>
              <h3><a href="/clinics/{esc(c['slug'])}/">{esc(c['name'])}</a></h3>
              <p style="margin:0; font-size:0.9rem; color:var(--ink-muted);">{esc(c['summary'])}</p>
            </div>
            <div class="score-box">
              <div class="score-value">{score_disp}</div>
              <div class="score-label">Rubric Score</div>
            </div>
          </div>

          <div class="tech-grid">
            <div>
              <div class="tech-item-label">Provider Oversight</div>
              <div class="tech-item-val">{esc(c['credentials']['medical_director'])}</div>
            </div>
            <div>
              <div class="tech-item-label">Fitzpatrick IV–VI Note</div>
              <div class="tech-item-val">{'Template flagged ready (verify)' if c['fitzpatrick_iv_vi_ready'] else 'Pending / verify alternative'}</div>
            </div>
            <div>
              <div class="tech-item-label">Pricing Transparency</div>
              <div class="tech-item-val">{esc(c['pricing_notes'][:88])}...</div>
            </div>
          </div>

          <details class="tech-drawer">
            <summary>Expand technical evaluation notes (device, protocol, credentials, safety)</summary>
            <div class="drawer-body">
              <strong>Devices &amp; Platforms:</strong>
              <ul>{devices_li}</ul>
              <strong>Consumables &amp; Protocols:</strong>
              <ul>{proto_li}</ul>
              <strong>Skin-Tone &amp; Safety Notes:</strong>
              <p style="margin:4px 0 8px;">{esc(c['skin_tone_notes'])}</p>
              <strong>Practitioner Notes:</strong>
              <p style="margin:4px 0 0;">{esc(c['credentials']['operators'])} — {esc(c['credentials']['oversight_note'])}</p>
            </div>
          </details>

          <div class="clinic-actions">
            <span style="font-size:0.78rem; font-family:var(--mono); color:var(--ink-soft);">Status: {esc(c['last_reviewed'])}</span>
            <a href="/clinics/{esc(c['slug'])}/" class="btn btn-secondary" style="padding:7px 14px; font-size:0.84rem;">Open Clinic Profile →</a>
          </div>
        </article>""")

    sponsored_html = ""
    if sponsored:
        sp = sponsored[0]
        sponsored_html = f"""
        <div class="sponsored-section" aria-label="Sponsored Spotlight">
          <div class="sponsored-header">
            <span class="badge badge-sponsored">Paid Placement · Optional Slot</span>
            <span style="font-size:0.78rem; color:var(--ink-soft);">Separated from organic rankings — does not affect rubric scores</span>
          </div>
          <h3 style="margin-bottom:6px;">{esc(sp['name'])}</h3>
          <p style="margin:0 0 12px; font-size:0.9rem; color:var(--ink-muted);">{esc(sp['summary'])}</p>
          <a href="/clinics/{esc(sp['slug'])}/" rel="sponsored" class="btn btn-secondary" style="padding:7px 14px; font-size:0.82rem;">View Slot Disclosure →</a>
        </div>"""

    faqs_html = "".join(
        f"""
        <details class="faq-item">
          <summary>{esc(f['q'])}</summary>
          <p>{esc(f['a'])}</p>
        </details>"""
        for f in svc["faqs"]
    )

    crit = svc["evaluation_criteria"]
    canonical_path = f"/{city['slug']}/{svc['slug']}/"

    body = f"""
    <div class="container">
      <div class="breadcrumbs">
        <a href="/">Home</a> <span>/</span>
        <span>{esc(city['name'])}, {esc(city['province'])}</span> <span>/</span>
        <span>{esc(svc['name'])}</span>
      </div>
    </div>

    <section class="hero" style="padding-top: 28px;">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> {esc(city['name'])}, {esc(city['province'])} · {esc(svc['name_fr'])}</div>
        <h1>{esc(svc['name'])} in {esc(city['name'])}</h1>
        <p class="lead">{esc(svc['summary'])}</p>
        <div class="notice-strip">
          <strong>Educational Comparison Only:</strong> {esc(city['regulatory_note'])}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="filters-bar" role="region" aria-label="Filter and sort clinics">
          <div class="filter-group">
            <label for="sort-clinics">Sort:</label>
            <select id="sort-clinics">
              <option value="default">Default Template Order</option>
              <option value="score">Weighted Rubric Score</option>
              <option value="name">Clinic Name (A–Z)</option>
            </select>
          </div>
          <div class="filter-group">
            <label for="filter-neighborhood">Area:</label>
            <select id="filter-neighborhood">
              {hood_options}
            </select>
          </div>
          <label class="filter-toggle">
            <input type="checkbox" id="filter-bilingual"> Bilingual EN/FR
          </label>
          <label class="filter-toggle">
            <input type="checkbox" id="filter-fitzpatrick"> Fitzpatrick IV–VI flagged
          </label>
          <span id="visible-clinic-count" class="filter-count">Showing {len(organic)} template entries</span>
        </div>

        <div id="organic-clinic-list" class="clinic-list">
          {''.join(cards_html)}
        </div>

        {sponsored_html}
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="methodology-box">
          <div class="card-meta" style="margin-bottom:8px;">
            <span>How We Evaluate {esc(svc['short_label'])}</span>
            <a href="/methodology/">Full Rubric →</a>
          </div>
          <div class="grid-2" style="margin-top:14px;">
            <div>
              <div class="tech-item-label">Device &amp; Generation (25%)</div>
              <p style="margin:0; font-size:0.88rem; color:var(--ink-muted);">{esc(crit['device_generation'])}</p>
            </div>
            <div>
              <div class="tech-item-label">Provider Credentials (25%)</div>
              <p style="margin:0; font-size:0.88rem; color:var(--ink-muted);">{esc(crit['credential_expectations'])}</p>
            </div>
            <div>
              <div class="tech-item-label">Technique &amp; Protocol (20%)</div>
              <p style="margin:0; font-size:0.88rem; color:var(--ink-muted);">{esc(crit['protocol_indicators'])}</p>
            </div>
            <div>
              <div class="tech-item-label">Skin-Tone &amp; Safety (10%)</div>
              <p style="margin:0; font-size:0.88rem; color:var(--ink-muted);">{esc(crit['fitzpatrick_coverage'])}</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Frequently Asked Questions</h2>
        <div class="faq-list" style="margin-top:20px;">
          {faqs_html}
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
                {"@type": "ListItem", "position": 2, "name": f"{svc['name']} in {city['name']}", "item": f"{SITE_URL}{canonical_path}"},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": f"{svc['name']} Clinics in {city['name']} (Template Directory)",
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
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": f["q"],
                    "acceptedAnswer": {"@type": "Answer", "text": f["a"]},
                }
                for f in svc["faqs"]
            ],
        },
    ]

    page = render_layout(
        title=f"Best {svc['name']} in {city['name']} — Technical Directory | Clarté Index",
        description=f"Compare {svc['name']} clinics in {city['name']}, QC on device generation, CMQ/OIIQ credentials, protocols, and Fitzpatrick skin-tone safety.",
        canonical_path=canonical_path,
        body_html=body,
        json_ld_blocks=ld,
        active_nav="services",
    )
    write_file(f"{city['slug']}/{svc['slug']}/index.html", page)


def build_clinic_profile(clinic, cities_map, services_map, rubric):
    city = cities_map[clinic["city"]]
    score = compute_weighted_score(clinic, rubric)
    score_disp = f"{score:.1f} / 100" if score is not None else "Pending Verification"

    rubric_bars = []
    for dim in rubric["dimensions"]:
        val = clinic["scores"].get(dim["key"])
        pct_width = val if val is not None else 0
        val_label = f"{val}/100" if val is not None else "Pending"
        rubric_bars.append(f"""
        <div class="rubric-row">
          <div>
            <strong>{esc(dim['label'])}</strong>
            <div style="font-size:0.78rem; color:var(--ink-soft);">Weight: {dim['weight_pct']}%</div>
          </div>
          <div class="rubric-bar-track"><div class="rubric-bar-fill" style="width:{pct_width}%;"></div></div>
          <div class="rubric-pct">{val_label}</div>
        </div>""")

    svc_links = "".join(
        f'<a class="badge badge-accent" href="/{esc(clinic["city"])}/{esc(s)}/">{esc(services_map[s]["name"])}</a>'
        for s in clinic["services"] if s in services_map
    )

    devices_li = "".join(f"<li>{esc(d)}</li>" for d in clinic["devices"])
    proto_li = "".join(f"<li>{esc(p)}</li>" for p in clinic["consumables_protocols"])
    canonical_path = f"/clinics/{clinic['slug']}/"

    rel_attr = 'rel="sponsored noopener noreferrer"' if clinic["is_sponsored"] else 'rel="noopener noreferrer"'

    body = f"""
    <div class="container">
      <div class="breadcrumbs">
        <a href="/">Home</a> <span>/</span>
        <span>{esc(city['name'])}</span> <span>/</span>
        <span>{esc(clinic['name'])}</span>
      </div>
    </div>

    <section class="hero" style="padding-top: 28px;">
      <div class="container">
        <div class="clinic-tags">
          <span class="badge {'badge-sponsored' if clinic['is_sponsored'] else 'badge-sample'}">{'Paid Placement · Sponsored' if clinic['is_sponsored'] else esc(clinic['verified_status'])}</span>
          <span class="badge badge-accent">Languages: {' / '.join(clinic['languages'])}</span>
          <span class="badge badge-sample">{esc(clinic['neighborhood'])}, {esc(city['name'])}</span>
        </div>
        <h1>{esc(clinic['name'])}</h1>
        <p class="lead">{esc(clinic['summary'])}</p>
        <div class="hero-actions">
          <a href="{esc(clinic['website'])}" target="_blank" {rel_attr} class="btn btn-primary">Visit Official Website ↗</a>
          <span class="badge badge-sample" style="padding:10px 14px;">Overall Score: {score_disp}</span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Technical Rubric Breakdown</h2>
        <p class="section-desc" style="margin-bottom:18px;">Individual dimension scores remain blank (Pending) until verified directly from primary clinical documentation.</p>
        <div class="card" style="padding:20px 28px;">
          {''.join(rubric_bars)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="grid-2">
          <div class="card">
            <h3>Device &amp; Protocol Stack</h3>
            <div class="tech-item-label">Devices</div>
            <ul style="margin:4px 0 12px; padding-left:18px; color:var(--ink-muted); font-size:0.9rem;">{devices_li}</ul>
            <div class="tech-item-label">Consumables &amp; Safety Protocols</div>
            <ul style="margin:4px 0 0; padding-left:18px; color:var(--ink-muted); font-size:0.9rem;">{proto_li}</ul>
          </div>
          <div class="card">
            <h3>Credentials &amp; Patient Notes</h3>
            <div class="tech-item-label">Medical Director</div>
            <p>{esc(clinic['credentials']['medical_director'])}</p>
            <div class="tech-item-label">Operators / Injectors</div>
            <p>{esc(clinic['credentials']['operators'])}</p>
            <div class="tech-item-label">Skin-Tone / Fitzpatrick Notes</div>
            <p>{esc(clinic['skin_tone_notes'])}</p>
            <div class="tech-item-label">Pricing &amp; Consultation Notes</div>
            <p>{esc(clinic['pricing_notes'])}</p>
            <div class="tech-item-label">Services Listed</div>
            <div style="display:flex; flex-wrap:wrap; gap:6px; margin-top:4px;">{svc_links}</div>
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
                {"@type": "ListItem", "position": 2, "name": clinic["name"], "item": f"{SITE_URL}{canonical_path}"},
            ],
        }
    ]

    page = render_layout(
        title=f"{clinic['name']} — Technical Profile | Clarté Index",
        description=f"Structured technical profile for {clinic['name']} in {clinic['neighborhood']}, {city['name']}. Status: {clinic['verified_status']}.",
        canonical_path=canonical_path,
        body_html=body,
        json_ld_blocks=ld,
    )
    write_file(f"clinics/{clinic['slug']}/index.html", page)


def build_sitemap_and_robots(urls: list[str]) -> None:
    url_entries = "\n".join(
        f"  <url>\n    <loc>{esc(SITE_URL + u)}</loc>\n    <lastmod>{BUILD_DATE}</lastmod>\n    <changefreq>weekly</changefreq>\n  </url>"
        for u in urls
    )
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{url_entries}
</urlset>
"""
    write_file("sitemap.xml", sitemap)

    robots = f"""# Clarté Index — Search & AI Answer Crawler Friendly
User-agent: *
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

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

    sitemap_urls = ["/", "/methodology/"]
    build_home(cities, services, rubric, clinics)
    build_methodology(rubric)

    for city in cities:
        if not city["is_active"]:
            continue
        for svc in services:
            build_service_city_page(city, svc, clinics, rubric)
            sitemap_urls.append(f"/{city['slug']}/{svc['slug']}/")

    for clinic in clinics:
        build_clinic_profile(clinic, cities_map, services_map, rubric)
        sitemap_urls.append(f"/clinics/{clinic['slug']}/")

    build_sitemap_and_robots(sitemap_urls)

    # Hosting convenience files
    write_file(
        "_headers",
        "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n",
    )
    write_file(
        "vercel.json",
        json.dumps({"cleanUrls": True, "trailingSlash": True}, indent=2) + "\n",
    )

    print(f"Built {len(sitemap_urls)} pages into {DIST_DIR}")


if __name__ == "__main__":
    main()
