#!/usr/bin/env python3
"""
Build script: generates the static site from chapter and topic data.
Run: python3 scripts/build.py
Outputs: index.html, topics/<slug>.html, assets/search-index.json
"""

import os
import sys
import json
import re
import importlib
import pathlib

ROOT = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from chapters import CHAPTERS, TOPIC_TITLES, all_topic_slugs

CONTENT = {}

CONTENT_MODULES = [
    "content_foundations",
    "content_networking",
    "content_databases",
    "content_scaling",
    "content_caching",
    "content_messaging",
    "content_microservices",
    "content_reliability",
    "content_security",
    "content_observability",
    "content_case_studies",
]

for mod_name in CONTENT_MODULES:
    try:
        mod = importlib.import_module(mod_name)
        if hasattr(mod, "TOPICS"):
            CONTENT.update(mod.TOPICS)
    except ImportError as e:
        print(f"  ! could not import {mod_name}: {e}")


# ============= HEADER / FOOTER =============

def head_html(title, description, base="", extra=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="article">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/style.css">
{extra}
</head>"""


def header_html(base=""):
    return f"""<header class="site-header">
  <nav class="nav">
    <a class="brand" href="{base}index.html">
      <span class="brand-mark">SD</span>
      <span>System Design <span style="color:var(--text-faint);font-weight:500;">by DevNinja</span></span>
    </a>
    <div class="nav-links">
      <a href="{base}index.html">Home</a>
      <a href="{base}index.html#chapters">Chapters</a>
      <a href="{base}topics/what-is-system-design.html">Start Reading</a>
      <button class="theme-toggle" onclick="toggleTheme()" title="Toggle theme">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>
      </button>
    </div>
  </nav>
</header>"""


def footer_html(base=""):
    return f"""<footer class="site-footer">
  <div class="footer-brand">System Design by DevNinja</div>
  <div>A senior architect's guide to building systems that scale.</div>
  <div style="margin-top:12px;font-size:13px;">
    <a href="https://devninja.in" target="_blank">devninja.in</a> &nbsp;·&nbsp;
    <a href="{base}index.html">All chapters</a>
  </div>
</footer>"""


# ============= HOMEPAGE =============

def render_index():
    chapters_html = []
    for c in CHAPTERS:
        items = "\n".join(
            f'      <li><a href="topics/{slug}.html">{TOPIC_TITLES.get(slug, slug)}</a></li>'
            for slug in c["topics"][:5]
        )
        more = ""
        if len(c["topics"]) > 5:
            more = f'<span class="more">+{len(c["topics"]) - 5} more topics →</span>'
        chapters_html.append(f"""<div class="chapter-card" id="ch-{c['slug']}">
  <div class="ch-num">CHAPTER {c['num']}</div>
  <h3>{c['title']}</h3>
  <p>{c['intro']}</p>
  <ul>
{items}
  </ul>
  {more}
</div>""")

    total_topics = sum(len(c["topics"]) for c in CHAPTERS)

    return f"""{head_html("System Design by DevNinja - A Senior Architect's Guide", "Learn system design from a senior architect. Comprehensive deep dives on databases, scaling, caching, microservices, and real interview problems with diagrams.")}
<body data-base="">
{header_html()}

<section class="hero">
  <span class="hero-pill">A senior architect's guide for beginners</span>
  <h1>Master <span class="grad">System Design</span><br>one diagram at a time</h1>
  <p class="lede">No hand-waving. No buzzword bingo. Each topic explained the way a real architect would walk a junior engineer through it on a whiteboard, with diagrams, trade-offs, and real-world examples.</p>
  <div class="hero-cta">
    <a class="btn btn-primary" href="topics/what-is-system-design.html">Start with the basics →</a>
    <a class="btn btn-ghost" href="#chapters">Browse all chapters</a>
  </div>
  <div class="hero-stats">
    <div class="hero-stat"><div class="num">{len(CHAPTERS)}</div><div class="lbl">Chapters</div></div>
    <div class="hero-stat"><div class="num">{total_topics}</div><div class="lbl">Topics</div></div>
    <div class="hero-stat"><div class="num">100+</div><div class="lbl">SVG diagrams</div></div>
    <div class="hero-stat"><div class="num">7</div><div class="lbl">Case studies</div></div>
  </div>
</section>

<div class="search-wrap">
  <svg class="search-icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
  <input id="search-input" class="search-input" placeholder="Search topics... (e.g. sharding, kafka, rate limiting)">
  <div id="search-results" class="search-results"></div>
</div>

<section class="features">
  <div class="feature">
    <div class="icon-wrap"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg></div>
    <h4>Built layer by layer</h4>
    <p>Concepts stack on top of each other. By the end you can design Twitter or WhatsApp from scratch.</p>
  </div>
  <div class="feature">
    <div class="icon-wrap"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg></div>
    <h4>Diagram first</h4>
    <p>Every concept comes with a hand-drawn architecture diagram. See it before you read the words.</p>
  </div>
  <div class="feature">
    <div class="icon-wrap"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg></div>
    <h4>Real trade-offs</h4>
    <p>Senior engineers do not say "use X". They say "use X if Y, else Z". Every decision is contextual.</p>
  </div>
  <div class="feature">
    <div class="icon-wrap"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg></div>
    <h4>Interview ready</h4>
    <p>End with case studies that walk through real interview questions step by step.</p>
  </div>
</section>

<section class="chapters" id="chapters">
  <h2 class="section-title">All Chapters</h2>
  <p class="section-sub">Read in order or jump to whichever topic you need.</p>
  <div class="chapter-grid">
{chr(10).join(chapters_html)}
  </div>
</section>

{footer_html()}
<script src="assets/script.js"></script>
</body>
</html>"""


# ============= TOPIC PAGE =============

def slug_index(slug):
    flat = []
    for c in CHAPTERS:
        for t in c["topics"]:
            flat.append((c, t))
    for i, (c, t) in enumerate(flat):
        if t == slug:
            prev = flat[i - 1] if i > 0 else None
            nxt = flat[i + 1] if i < len(flat) - 1 else None
            return c, prev, nxt
    return None, None, None


def extract_headings(html):
    """Extract h2/h3 with ids for TOC. Adds ids if missing."""
    pattern = re.compile(r'<(h[23])([^>]*)>(.+?)</\1>', re.DOTALL)
    headings = []
    def add_id(m):
        tag, attrs, text = m.group(1), m.group(2), m.group(3)
        plain = re.sub(r'<[^>]+>', '', text).strip()
        if 'id=' not in attrs:
            slug = re.sub(r'[^a-z0-9]+', '-', plain.lower()).strip('-')
            attrs += f' id="{slug}"'
            headings.append((tag, slug, plain))
        else:
            id_match = re.search(r'id="([^"]+)"', attrs)
            if id_match:
                headings.append((tag, id_match.group(1), plain))
        return f'<{tag}{attrs}>{text}</{tag}>'
    new_html = pattern.sub(add_id, html)
    return new_html, headings


def render_sidebar(active_slug, base="../"):
    parts = []
    for c in CHAPTERS:
        parts.append(f'<div class="sidebar-section"><div class="sidebar-title">{c["num"]} — {c["title"]}</div>')
        for t in c["topics"]:
            cls = "active" if t == active_slug else ""
            parts.append(f'<a class="{cls}" href="{base}topics/{t}.html">{TOPIC_TITLES.get(t, t)}</a>')
        parts.append('</div>')
    return f'<aside class="sidebar">{"".join(parts)}</aside>'


def render_toc(headings):
    if not headings:
        return ""
    items = []
    for tag, hid, text in headings:
        cls = "h3" if tag == "h3" else "h2"
        items.append(f'<li class="toc-{cls}"><a href="#{hid}">{text}</a></li>')
    return f"""<aside class="toc-rail">
  <div class="toc-title">On this page</div>
  <ul>{"".join(items)}</ul>
</aside>"""


def render_topic(slug):
    chap, prev, nxt = slug_index(slug)
    if not chap:
        print(f"  ! topic {slug} not in any chapter")
        return None
    title = TOPIC_TITLES.get(slug, slug)
    raw = CONTENT.get(slug)
    if not raw:
        print(f"  ! no content for {slug}")
        return None
    summary = raw.get("summary", "")
    body_html = raw.get("body", "")
    body_html, headings = extract_headings(body_html)

    base = "../"
    breadcrumb = f'<a href="{base}index.html">Home</a><span class="sep">/</span><a href="{base}index.html#ch-{chap["slug"]}">{chap["title"]}</a><span class="sep">/</span><span>{title}</span>'

    prev_html = ""
    next_html = ""
    if prev:
        pc, pt = prev
        prev_html = f'<a href="{pt}.html"><div class="label">← Previous</div><div class="title">{TOPIC_TITLES.get(pt, pt)}</div></a>'
    else:
        prev_html = '<div></div>'
    if nxt:
        nc, nt = nxt
        next_html = f'<a class="right" href="{nt}.html"><div class="label">Next →</div><div class="title">{TOPIC_TITLES.get(nt, nt)}</div></a>'
    else:
        next_html = '<div></div>'

    return f"""{head_html(f"{title} | System Design by DevNinja", summary, base=base)}
<body data-base="{base}">
{header_html(base=base)}

<div class="layout">
  {render_sidebar(slug, base=base)}
  <main class="article">
    <div class="breadcrumb">{breadcrumb}</div>
    <h1>{title}</h1>
    <div class="article-meta">Chapter {chap["num"]} · {chap["title"]}</div>
    <p class="lede">{summary}</p>
    {body_html}
    <div class="prev-next">
      {prev_html}
      {next_html}
    </div>
  </main>
  {render_toc(headings)}
</div>

{footer_html(base=base)}
<script src="{base}assets/script.js"></script>
</body>
</html>"""


def build_search_index():
    items = []
    for c in CHAPTERS:
        for slug in c["topics"]:
            raw = CONTENT.get(slug, {})
            items.append({
                "slug": slug,
                "title": TOPIC_TITLES.get(slug, slug),
                "chapter": f"Chapter {c['num']} — {c['title']}",
                "summary": raw.get("summary", "")[:200],
                "keywords": raw.get("keywords", ""),
            })
    return items


# ============= MAIN =============

def main():
    out_root = ROOT
    topics_dir = out_root / "topics"
    topics_dir.mkdir(exist_ok=True)

    print("Building homepage...")
    (out_root / "index.html").write_text(render_index(), encoding="utf-8")

    print(f"Building {len(all_topic_slugs())} topic pages...")
    built = 0
    missing = []
    for c, slug in all_topic_slugs():
        html = render_topic(slug)
        if html is None:
            missing.append(slug)
            continue
        (topics_dir / f"{slug}.html").write_text(html, encoding="utf-8")
        built += 1

    print(f"  built: {built}")
    if missing:
        print(f"  missing content for: {', '.join(missing)}")

    print("Writing search index...")
    idx = build_search_index()
    (out_root / "assets" / "search-index.json").write_text(json.dumps(idx, indent=2), encoding="utf-8")

    print("Done.")


if __name__ == "__main__":
    main()
