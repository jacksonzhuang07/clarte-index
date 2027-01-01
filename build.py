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

LANG_LABELS = {
    "EN": "English",
    "FR": "French",
    "ZH": "Chinese",
}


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
    parts = re.split(r"(?<!\bvs)\.\s+(?=[A-Z])", clean, maxsplit=1)
    first = parts[0].strip()
    if first and not first.endswith("."):
        first += "."
    return first


def extract_published_price_range(svc: dict[str, Any]) -> str | None:
    explicit = svc.get("published_price_range")
    if explicit:
        return str(explicit).strip()
    summary = str(svc.get("summary", ""))
    match = re.search(r"\(published Montreal ranges?:\s*([^)]+)\)", summary)
    if match:
        return match.group(1).strip()
    match = re.search(r"published Montreal pricing\s*\(([^)]+)\)", summary)
    if match:
        return match.group(1).strip()
    return None


def latest_reviewed_date(clinics: list[dict[str, Any]]) -> str | None:
    dates = [
        str(c["last_reviewed"]).strip()
        for c in clinics
        if re.match(r"^\d{4}-\d{2}-\d{2}$", str(c.get("last_reviewed", "")).strip())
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


def render_score_badge(score: float | None) -> str:
    if score is not None:
        return f"""
            <div class="score-box is-scored">
              <div class="score-value">{score:.1f}<span class="score-denom">/100</span></div>
              <div class="score-label">Overall Score</div>
            </div>"""
    return """
            <div class="score-box is-pending">
              <div class="score-status">Pending Verification</div>
              <div class="score-label">Rubric Score</div>
            </div>"""


def render_dimension_rows(clinic: dict[str, Any], rubric: dict[str, Any], compact: bool = False) -> str:
    rows = []
    for dim in rubric["dimensions"]:
        val = clinic["scores"].get(dim["key"])
        pct_width = max(0, min(100, float(val))) if val is not None else 0
        val_label = f"{val:g}/100" if val is not None else "Pending"
        val_cls = "dim-val" if val is not None else "dim-val is-pending"
        weight_html = f'<span class="dim-weight">{dim["weight_pct"]}%</span>'
        rows.append(f"""
          <div class="dim-row">
            <div class="dim-meta">
              <span class="dim-label">{esc(dim['label'])}</span>
              {weight_html}
            </div>
            <div class="rubric-bar-track" aria-hidden="true">
              <div class="rubric-bar-fill" style="width:{pct_width}%;"></div>
            </div>
            <div class="{val_cls}">{val_label}</div>
          </div>""")
    grid_cls = "scorecard-dims is-compact" if compact else "scorecard-dims"
    return f'<div class="{grid_cls}">{"".join(rows)}</div>'


def render_clinic_expanders(clinic: dict[str, Any]) -> str:
    devices_li = "".join(f"<li>{esc(d)}</li>" for d in clinic["devices"])
    proto_li = "".join(f"<li>{esc(p)}</li>" for p in clinic["consumables_protocols"])

    protocol_body = f"""
      <div class="detail-sublabel">Devices &amp; Platforms</div>
      <ul>{devices_li}</ul>
      <div class="detail-sublabel">Consumables &amp; Protocols</div>
      <ul>{proto_li}</ul>
      <div class="detail-sublabel">Credentials &amp; Oversight</div>
      <p><strong>Medical Director:</strong> {esc(clinic['credentials']['medical_director'])}</p>
      <p><strong>Operators:</strong> {esc(clinic['credentials']['operators'])}</p>
      <p><strong>Oversight:</strong> {esc(clinic['credentials']['oversight_note'])}</p>"""

    return f"""
        <div class="expander-group">
          {render_expander("Devices & protocol detail", protocol_body)}
          {render_expander("Pricing notes", f"<p>{esc(clinic['pricing_notes'])}</p>")}
          {render_expander("Skin-tone & safety notes", f"<p>{esc(clinic['skin_tone_notes'])}</p>")}
          {render_expander("Consultation & follow-up", f"<p>{esc(clinic['consultation_notes'])}</p>")}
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
      countEl.textContent =
        visible.length === cards.length
          ? `Showing ${visible.length} clinics`
          : `Showing ${visible.length} of ${cards.length} clinics`;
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
          <p style="margin: 8px 0 0;">Independent medical aesthetics directory framework launching in Montreal, QC. Organic rankings cannot be purchased.</p>
        </div>
        <div>
          <div class="tech-item-label">Montreal Core Services</div>
          <div class="footer-links">
            <a href="/montreal/laser-hair-removal/">Laser Hair Removal</a>
            <a href="/montreal/rf-microneedling/">RF Microneedling</a>
            <a href="/montreal/injectables-neuromodulators/">Injectables &amp; Neuromodulators</a>
            <a href="/montreal/bbl-ipl-photofacial/">BBL / IPL Photofacial</a>
            <a href="/montreal/medical-facials-peels/">Medical Facials &amp; Peels</a>
          </div>
        </div>
        <div>
          <div class="tech-item-label">Integrity &amp; Expansion</div>
          <div class="footer-links">
            <a href="/methodology/">Public Scoring Rubric</a>
            <span>Ottawa, ON (Coming Soon)</span>
            <span>Toronto, ON (Coming Soon)</span>
            <span>Vancouver, BC (Coming Soon)</span>
          </div>
        </div>
      </div>
      <div class="footer-disclaimer">
        <strong>Educational &amp; Regulatory Notice (Québec / CMQ &amp; YMYL):</strong> Information on Clarté Index is provided strictly for educational and comparative purposes and does not constitute medical advice, diagnosis, or treatment recommendations. In Québec, regulated medical aesthetic procedures are overseen by licensed professionals registered with the Collège des médecins du Québec (CMQ) and Ordre des infirmières et infirmiers du Québec (OIIQ). Clinic profiles pending primary verification are clearly labeled—no fabricated reviews, prices, or ratings are published. Build date: {BUILD_DATE}.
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
          {'<a href="/montreal/laser-hair-removal/" class="card-link">Explore Montreal →</a>' if c['is_active'] else f'<span style="font-size:0.82rem; color:var(--ink-soft); margin-top:auto;">Planned: {esc(c["launch_quarter"])}</span>'}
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
            <p class="section-desc">Five launch categories evaluated on device generation, credentials, protocol depth, and skin-tone safety.</p>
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
    )
    write_file("index.html", page)


def build_methodology(rubric):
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
        score_num = score if score is not None else -1
        devices_li = "".join(f"<li>{esc(d)}</li>" for d in c["devices"])

        cards_html.append(f"""
        <article class="clinic-card" data-order="{idx}" data-name="{esc(c['name'])}" data-neighborhood="{esc(c['neighborhood'])}" data-bilingual="{'true' if c['bilingual'] else 'false'}" data-fitzpatrick="{'true' if c['fitzpatrick_iv_vi_ready'] else 'false'}" data-score="{score_num}">
          <div class="clinic-top">
            <div class="clinic-title-block">
              <div class="clinic-tags">
                <span class="badge badge-sample">{esc(c['verified_status'])}</span>
                <span class="badge badge-accent">{'Bilingual EN / FR' if c['bilingual'] else ' / '.join(c['languages'])}</span>
                <span class="badge badge-sample">{esc(c['neighborhood'])}</span>
              </div>
              <h3><a href="/clinics/{esc(c['slug'])}/">{esc(c['name'])}</a></h3>
              <p class="clinic-summary">{esc(c['summary'])}</p>
            </div>
            {render_score_badge(score)}
          </div>

          <div class="scorecard-block">
            <div class="tech-item-label" style="margin-bottom:10px;">Rubric Breakdown</div>
            {render_dimension_rows(c, rubric, compact=True)}
          </div>

          <div class="glance-grid">
            <div>
              <div class="tech-item-label">Devices Listed</div>
              <ul class="device-pills">{devices_li}</ul>
            </div>
            <div>
              <div class="tech-item-label">At a Glance</div>
              <div class="tech-item-val">
                <strong>Fitzpatrick IV–VI:</strong> {'Flagged ready (verify)' if c['fitzpatrick_iv_vi_ready'] else 'Pending / verify alternative'}
              </div>
              <div class="tech-item-val" style="margin-top:4px;">
                <strong>Oversight:</strong> {esc(c['credentials']['medical_director'])}
              </div>
            </div>
          </div>

          {render_clinic_expanders(c)}

          <div class="clinic-actions">
            <span style="font-size:0.76rem; font-family:var(--mono); color:var(--ink-soft);">Last reviewed: {esc(c['last_reviewed'])}</span>
            <a href="/clinics/{esc(c['slug'])}/" class="btn btn-secondary btn-sm">Open Clinic Profile →</a>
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
          <p style="margin:0 0 12px; font-size:0.88rem; color:var(--ink-muted);">{esc(sp['summary'])}</p>
          <a href="/clinics/{esc(sp['slug'])}/" rel="sponsored" class="btn btn-secondary btn-sm">View Slot Disclosure →</a>
        </div>"""

    crit = svc["evaluation_criteria"]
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
        for f in svc["faqs"]
    )

    canonical_path = f"/{city['slug']}/{svc['slug']}/"

    capsule_one_line = extract_one_line_summary(svc["summary"])
    capsule_price_range = extract_published_price_range(svc)
    capsule_last_reviewed = latest_reviewed_date(organic)

    capsule_rows = [
        ("Treatment (EN / FR)", f"{svc['name']} / {svc['name_fr']}"),
        ("What it covers", capsule_one_line),
        (f"{city['name']} clinics listed", f"{len(organic)} clinics"),
    ]
    if capsule_price_range:
        capsule_rows.append((f"Published {city['name']} price range", capsule_price_range))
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

    body = f"""
    <div class="container">
      <div class="breadcrumbs">
        <a href="/">Home</a> <span>/</span>
        <span>{esc(city['name'])}, {esc(city['province'])}</span> <span>/</span>
        <span>{esc(svc['name'])}</span>
      </div>
    </div>

    <section class="hero hero-compact">
      <div class="container">
        <div class="eyebrow"><span class="eyebrow-dot"></span> {esc(city['name'])}, {esc(city['province'])} · {esc(svc['name_fr'])}</div>
        <h1>{esc(svc['name'])} in {esc(city['name'])}</h1>
        <p class="lead">{esc(svc['summary'])}</p>
        <aside class="answer-capsule" aria-label="Factual summary">
          <div class="answer-capsule-title">At-a-Glance Summary · {esc(city['name'])}, {esc(city['province'])}</div>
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
        <div class="eval-card">
          <div class="eval-header">
            <div>
              <div class="card-meta" style="margin-bottom:6px;">
                <span>Treatment Evaluation · {esc(svc['category'])}</span>
              </div>
              <h2 style="margin:0;">{esc(svc['short_label'])} Evaluation Criteria</h2>
            </div>
            <a href="/methodology/" class="btn btn-secondary btn-sm">Full Rubric →</a>
          </div>
          <p class="eval-verdict">{esc(svc['summary'])}</p>
          <div class="criteria-rows">
            {criteria_rows_html}
          </div>
          <div class="expander-group">
            {render_expander("Full evaluation criteria", criteria_full_html)}
            {render_expander(f"Common questions ({len(svc['faqs'])})", faqs_body_html)}
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2>{esc(city['name'])} Clinic Scorecards</h2>
          </div>
        </div>

        <div class="filters-bar" role="region" aria-label="Filter and sort clinics">
          <div class="filter-group">
            <label for="sort-clinics">Sort:</label>
            <select id="sort-clinics">
              <option value="default">Default Order</option>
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
          <span id="visible-clinic-count" class="filter-count">Showing {len(organic)} clinics</span>
        </div>

        <div id="organic-clinic-list" class="clinic-list">
          {''.join(cards_html)}
        </div>

        {sponsored_html}
      </div>
    </section>
    """

    ld: list[dict[str, Any]] = [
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
            "name": f"{svc['name']} Clinics in {city['name']}",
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
    if svc.get("faqs"):
        ld.append(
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
            }
        )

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

    svc_links = "".join(
        f'<a class="badge badge-accent" href="/{esc(clinic["city"])}/{esc(s)}/">{esc(services_map[s]["name"])}</a>'
        for s in clinic["services"] if s in services_map
    )

    devices_li = "".join(f"<li>{esc(d)}</li>" for d in clinic["devices"])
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
    if clinic.get("is_sample") or clinic.get("is_sponsored"):
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": f"{clinic['name']} — Technical Profile | Clarté Index",
                "url": f"{SITE_URL}{canonical_path}",
                "description": clinic["summary"],
            }
        )
    else:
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
    )
    write_file(f"clinics/{clinic['slug']}/index.html", page)


def build_llms_txt(
    cities: list[dict[str, Any]],
    services: list[dict[str, Any]],
    rubric: dict[str, Any],
    clinics: list[dict[str, Any]],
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
            f"- [Home]({SITE_URL}/): Clarté Index directory overview and active city benchmarks.",
            f"- [Methodology]({SITE_URL}/methodology/): Public {rubric['scoring_scale']['max']}-point weighted scoring rubric and zero-pay-to-rank policy.",
        ]
    )

    for city in active_cities:
        lines.extend(
            [
                "",
                f"## {city['name']} Service Pages ({len(services)} services)",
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

    build_llms_txt(cities, services, rubric, clinics)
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
