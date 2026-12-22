#!/usr/bin/env python3
"""Build index.html from resume.json and template.html.

    python3 build.py

Content lives in resume.json; page structure in template.html; look in styles.css.
index.html is generated: edit the other files, then run this script.
Text fields accept **bold** and [label](https://link).
"""
import datetime as dt
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

ICONS = {
    "pdf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 3v5h5M8 3H6a2 2 0 00-2 2v14a2 2 0 002 2h12a2 2 0 002-2V8l-5-5H8z"/><path d="M9 13h6M9 17h4"/></svg>',
    "email": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    "github": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.48 2 2 6.58 2 12.25c0 4.53 2.87 8.37 6.84 9.73.5.1.68-.22.68-.49 0-.24-.01-.87-.01-1.71-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.11-1.5-1.11-1.5-.91-.64.07-.63.07-.63 1 .07 1.53 1.06 1.53 1.06.89 1.56 2.34 1.11 2.91.85.09-.66.35-1.11.63-1.36-2.22-.26-4.56-1.14-4.56-5.06 0-1.12.39-2.03 1.03-2.75-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05a9.34 9.34 0 015 0c1.91-1.33 2.75-1.05 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.63 1.03 2.75 0 3.93-2.34 4.79-4.57 5.05.36.32.68.94.68 1.9 0 1.37-.01 2.47-.01 2.81 0 .27.18.6.69.49A10.02 10.02 0 0022 12.25C22 6.58 17.52 2 12 2z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 11-.02 5 2.5 2.5 0 01.02-5zM3 9h4v12H3zM10 9h3.8v1.7h.05c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.4c0-1.3-.02-2.96-1.8-2.96-1.8 0-2.08 1.4-2.08 2.86V21h-4z"/></svg>',
    "link": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 01-1 1H5a1 1 0 01-1-1V7a1 1 0 011-1h5"/></svg>',
}
LINK_ICONS = {"paper": "pdf", "code": "github", "github": "github"}


def esc(text):
    return html.escape(str(text), quote=True)


def inline(text):
    """Escape text, then allow **bold** and [label](https://url)."""
    out = esc(text)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    return re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        r'<a href="\2" target="_blank" rel="noopener">\1</a>',
        out,
    )


def need(obj, key, where):
    if not obj.get(key):
        sys.exit(f"resume.json: {where} is missing '{key}'")
    return obj[key]


def dates(item):
    return " – ".join(esc(item[k]) for k in ("start", "end") if item.get(k))


def external(url):
    return url.startswith("http")


def anchor(url, inner, cls):
    target = ' target="_blank" rel="noopener"' if external(url) else ""
    return f'<a class="{cls}" href="{esc(url)}"{target}>{inner}</a>'


def entry(title, sub, item, *, card=False):
    """One row of a section: title + dates, subtitle, notes, bullets, tags, links."""
    head = f'<h3 class="entry-title">{esc(title)}</h3>'
    if dates(item):
        head += f'<span class="entry-date">{dates(item)}</span>'
    parts = [f'<div class="entry-head">{head}</div>']

    sub_html = esc(sub) if sub else ""
    if item.get("badge"):
        sub_html += f' <span class="badge">{esc(item["badge"])}</span>'
    if sub_html:
        parts.append(f'<p class="entry-sub">{sub_html.strip()}</p>')

    for note in item.get("notes", []):
        parts.append(f'<p class="entry-note">{inline(note)}</p>')

    if item.get("bullets"):
        lis = "".join(f"<li>{inline(b)}</li>" for b in item["bullets"])
        parts.append(f'<ul class="entry-points">{lis}</ul>')

    foot = ""
    if item.get("tags"):
        foot += '<ul class="tags">' + "".join(f"<li>{esc(t)}</li>" for t in item["tags"]) + "</ul>"
    if item.get("links"):
        links = []
        for link in item["links"]:
            label = need(link, "label", f"a link in '{title}'")
            icon = ICONS[LINK_ICONS.get(label.lower(), "link")]
            links.append(anchor(need(link, "url", f"link '{label}'"), f"{icon}<span>{esc(label)}</span>", "entry-link"))
        foot += '<div class="entry-links">' + "".join(links) + "</div>"
    if foot:
        parts.append(f'<div class="entry-foot">{foot}</div>')

    cls = "entry card" if card else "entry"
    return f'<article class="{cls}">{"".join(parts)}</article>'


def section(sid, title, body):
    return (
        f'<section class="section" id="{sid}" aria-labelledby="{sid}-title">'
        f'<h2 class="section-title" id="{sid}-title">{esc(title)}</h2>{body}</section>'
    )


def build(data):
    contact = data.get("contact", {})
    email, github, linkedin = contact.get("email"), contact.get("github"), contact.get("linkedin")
    website = contact.get("website", "").rstrip("/") + "/"

    sections = []  # (id, nav label, html)

    about = "".join(f'<p class="lead">{inline(p)}</p>' for p in data.get("about", []))
    edu = "".join(
        entry(need(e, "school", "an education entry"), " · ".join(x for x in (e.get("degree"), e.get("location")) if x), e)
        for e in data.get("education", [])
    )
    if edu:
        about += f'<h3 class="subhead">Education</h3><div class="entries">{edu}</div>'
    if about:
        sections.append(("about", "About", about))

    for key, label in (("research", "Research"), ("projects", "Projects")):
        cards = "".join(entry(need(p, "title", f"a {key} entry"), p.get("context"), p, card=True) for p in data.get(key, []))
        if cards:
            sections.append((key, label, f'<div class="cards">{cards}</div>'))

    jobs = "".join(
        entry(need(j, "role", "an experience entry"), " · ".join(x for x in (j.get("org"), j.get("location")) if x), j)
        for j in data.get("experience", [])
    )
    if jobs:
        sections.append(("experience", "Experience", f'<div class="entries">{jobs}</div>'))

    skills = "".join(
        f'<div class="skill-row"><h3 class="skill-label">{esc(need(g, "label", "a skill group"))}</h3>'
        f'<ul class="chips">{"".join(f"<li>{esc(s)}</li>" for s in g.get("items", []))}</ul></div>'
        for g in data.get("skills", [])
    )
    if skills:
        sections.append(("skills", "Skills", f'<div class="skills">{skills}</div>'))

    cards = []
    if email:
        cards.append(anchor(f"mailto:{email}", f'{ICONS["email"]}<span>Email<small>{esc(email)}</small></span>', "contact-card"))
    if github:
        cards.append(anchor(f"https://github.com/{github}", f'{ICONS["github"]}<span>GitHub<small>@{esc(github)}</small></span>', "contact-card"))
    if linkedin:
        cards.append(anchor(f"https://www.linkedin.com/in/{linkedin}/", f'{ICONS["linkedin"]}<span>LinkedIn<small>in/{esc(linkedin)}</small></span>', "contact-card"))
    if cards:
        lead = '<p class="lead">I welcome inquiries about research collaborations and AI/ML engineering roles. Email is the most reliable way to reach me.</p>'
        sections.append(("contact", "Contact", f'{lead}<div class="contact-row">{"".join(cards)}</div>'))

    cta = []
    pdf = data.get("resume_pdf")
    if pdf:
        if not (ROOT / pdf).exists():
            print(f"warning: {pdf} not found; the Résumé button will be a broken link", file=sys.stderr)
        cta.append(anchor(pdf, f'{ICONS["pdf"]}Résumé', "btn primary"))
    if email:
        cta.append(anchor(f"mailto:{email}", f'{ICONS["email"]}Email', "btn"))
    if github:
        cta.append(anchor(f"https://github.com/{github}", f'{ICONS["github"]}GitHub', "btn"))
    if linkedin:
        cta.append(anchor(f"https://www.linkedin.com/in/{linkedin}/", f'{ICONS["linkedin"]}LinkedIn', "btn"))

    today = dt.date.today()
    name = need(data, "name", "the top level")
    values = {
        "generated_notice": "<!-- Generated by build.py from resume.json and template.html. Edit those, then run: python3 build.py -->",
        "name": esc(name),
        "headline": esc(data.get("headline", "")),
        "summary": inline(data.get("summary", "")),
        "description": esc(f'{name}: {data.get("headline", "")}. {data.get("summary", "")}'.strip()),
        "website": esc(website),
        "headshot": esc(data.get("headshot", "")),
        "nav_links": "\n        ".join(f'<a class="navlink" href="#{sid}">{esc(label)}</a>' for sid, label, _ in sections),
        "cta": "\n          ".join(cta),
        "sections": "\n\n    ".join(section(sid, label, body) for sid, label, body in sections),
        "year": str(today.year),
        "updated": today.strftime("%B %Y"),
    }

    page = (ROOT / "template.html").read_text(encoding="utf-8")
    page = re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], page)
    return page


def main():
    try:
        data = json.loads((ROOT / "resume.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        sys.exit(f"resume.json is not valid JSON: {err}")
    (ROOT / "index.html").write_text(build(data), encoding="utf-8")
    print("Built index.html")


if __name__ == "__main__":
    main()
