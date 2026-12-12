"""Practice / vendor finder and search index for the hardening guides site.

build.py calls:
  page_facets(slug, nav_group)      -> (practice_key, vendor_key) for a page
  number_controls(body_html)        -> body with an id on every checklist item
  index_page(page)                  -> search entries for one built page
  finder_html(pages, entries)       -> the home page finder (with a no-JS fallback list)
  write_index(entries, path)        -> assets/search-index.js
"""
import html
import json
import re

# Data#3 practice framework, as shown on the home page
PRACTICE_ROWS = [
    ("Digital Innovation", "innovation", [
        ("data-ai", "Data & AI"),
        ("security", "Security"),
        ("apps", "Applications & Automation"),
    ]),
    ("Digital Foundation", "foundation", [
        ("euc", "End User Computing"),
        ("collaboration", "Collaboration"),
        ("networking", "Networking"),
        ("hybrid-cloud", "Hybrid Cloud"),
    ]),
]
PRACTICE_LABEL = {k: l for _, _, items in PRACTICE_ROWS for k, l in items}
NAV_GROUP_TO_PRACTICE = {
    "Networking": "networking",
    "Hybrid Cloud": "hybrid-cloud",
    "Cybersecurity": "security",
    "Collaboration": "collaboration",
    "End User Computing": "euc",
}
VENDORS = [("cisco", "Cisco"), ("microsoft", "Microsoft"), ("paloalto", "Palo Alto Networks")]
VENDOR_LABEL = dict(VENDORS)
SKIP_SECTIONS = {"at-a-glance", "add-ons"}


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def clip(s, n=240):
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def page_facets(slug, nav_group):
    vendor = next((v for v, _ in VENDORS if v in slug), "")
    return NAV_GROUP_TO_PRACTICE.get(nav_group, ""), vendor


def number_controls(body):
    """Give each checklist item an id like 'entra-id-c7', unique within the page."""
    out, section, counters = [], "top", {}
    pos = 0
    for m in re.finditer(r'<h2 id="([^"]+)"|<div class="checklist">(.*?)</div>', body, flags=re.S):
        out.append(body[pos:m.start()])
        if m.group(1):
            section = m.group(1)
            out.append(m.group(0))
        else:
            def tag(li):
                counters[section] = counters.get(section, 0) + 1
                return f'<li id="{section}-c{counters[section]}">'
            out.append('<div class="checklist">' + re.sub(r"<li>", tag, m.group(2)) + "</div>")
        pos = m.end()
    out.append(body[pos:])
    return "".join(out)


def _sections(body):
    """Split a page body into (h2 id, h2 title, html) chunks."""
    parts = re.split(r'(<h2 id="[^"]+"[^>]*>.*?</h2>)', body, flags=re.S)
    chunks = [("", "", parts[0])]
    for i in range(1, len(parts), 2):
        m = re.match(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', parts[i], flags=re.S)
        chunks.append((m.group(1), strip_tags(m.group(2)), parts[i + 1] if i + 1 < len(parts) else ""))
    return chunks


def index_page(p):
    """Search entries for a page. p has slug, file, title, short, practice, vendor, body, kind."""
    entries = []
    base = dict(p=p["practice"], v=p["vendor"])
    if p["kind"] == "checklist":
        for sid, stitle, chunk in _sections(p["body"]):
            if not sid or sid in SKIP_SECTIONS:
                continue
            intro = re.search(r"<p>(.*?)</p>", chunk, flags=re.S)
            n = len(re.findall(r'<li id="' + re.escape(sid) + r'-c\d+"', chunk))
            entries.append(dict(base, t="guide", ti=stitle, s=clip(strip_tags(intro.group(1))) if intro else "",
                                u=f'{p["file"]}#{sid}', g=p["title"], n=n))
            for lid, li in re.findall(r'<li id="(' + re.escape(sid) + r'-c\d+)">(.*?)</li>', chunk, flags=re.S):
                strong = re.match(r"\s*(?:<p>)?\s*<strong>(.*?)</strong>(.*)", li, flags=re.S)
                title = strip_tags(strong.group(1)) if strong else clip(strip_tags(li), 120)
                rest = strip_tags(strong.group(2)) if strong else ""
                entries.append(dict(base, t="control", ti=title, s=clip(rest), u=f'{p["file"]}#{lid}',
                                    g=f'{p["short"]} › {stitle}'))
    elif p["kind"] == "glossary":
        for row in re.findall(r"<tr>(.*?)</tr>", p["body"], flags=re.S):
            cells = re.findall(r"<td[^>]*>(.*?)</td>", row, flags=re.S)
            if len(cells) >= 2:
                entries.append(dict(t="term", p="", v="", ti=strip_tags(cells[0]), s=clip(strip_tags(cells[1])),
                                    u=p["file"], g="Glossary"))
    elif p["kind"] == "reference":
        # Headings, table rows and list items, each linked to the nearest heading
        entries.append(dict(base, t="ref", ti=p["title"], s=clip(p.get("description", "")), u=p["file"], g="Reference"))
        anchor, anchor_title = "", p["title"]
        for m in re.finditer(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>|<tr>(.*?)</tr>|<li>(.*?)</li>', p["body"], flags=re.S):
            if m.group(2):
                anchor, anchor_title = m.group(2), strip_tags(m.group(3))
                entries.append(dict(base, t="ref", ti=anchor_title, s="", u=f'{p["file"]}#{anchor}', g=p["title"]))
            else:
                text = strip_tags(m.group(4) or m.group(5) or "")
                if len(text) < 12 or text.upper() == text:
                    continue
                entries.append(dict(base, t="ref", ti=clip(text, 110), s=clip(text, 300) if len(text) > 110 else "",
                                    u=f'{p["file"]}#{anchor}' if anchor else p["file"], g=f'{p["title"]} › {anchor_title}'))
    return entries


def write_index(entries, path):
    data = json.dumps(entries, ensure_ascii=False, separators=(",", ":"))
    path.write_text("window.SEARCH_INDEX=" + data + ";\n", encoding="utf-8")


def finder_html(entries, threat_pages):
    """The home page finder. The guide list is rendered statically so it works without JavaScript."""
    guides = [e for e in entries if e["t"] == "guide"]
    esc = html.escape

    def count(practice=None, vendor=None):
        return sum(1 for g in guides if (practice is None or g["p"] == practice) and (vendor is None or g["v"] == vendor))

    rows = []
    for row_label, row_key, items in PRACTICE_ROWS:
        tiles = []
        for key, label in items:
            n = count(key)
            state = f'{n} guide{"s" if n != 1 else ""}' if n else "Guides coming soon"
            disabled = "" if n else " disabled"
            tiles.append(f'<button type="button" class="tile tile--{row_key}" data-practice="{key}" aria-pressed="false"{disabled}>'
                         f'<span class="tile__name">{esc(label)}</span><span class="tile__meta" data-meta="{key}">{state}</span></button>')
        rows.append(f'<div class="practice-row"><p class="practice-row__label">{esc(row_label)}</p>'
                    f'<div class="practice-row__tiles practice-row__tiles--{row_key}">{"".join(tiles)}</div></div>')

    chips = ['<button type="button" class="chip" data-vendor="" aria-pressed="true">All vendors</button>']
    for key, label in VENDORS:
        chips.append(f'<button type="button" class="chip" data-vendor="{key}" aria-pressed="false">{esc(label)}'
                     f' <span class="chip__count" data-vcount="{key}">{count(vendor=key)}</span></button>')

    threats = " · ".join(f'<a href="{f}" data-threat-vendor="{v}">{esc(VENDOR_LABEL[v])}</a>' for v, f in threat_pages)

    # Static (no-JS) list: guides grouped by practice, then vendor
    static = []
    for _, _, items in PRACTICE_ROWS:
        for key, label in items:
            gs = [g for g in guides if g["p"] == key]
            if not gs:
                continue
            static.append(f'<section class="result-group"><h2 class="result-group__title">{esc(label)}</h2><div class="guide-grid">')
            for g in gs:
                static.append(f'<a class="guide-card" href="{g["u"]}"><span class="badge badge--{g["v"]}">{esc(VENDOR_LABEL.get(g["v"], ""))}</span>'
                              f'<span class="guide-card__title">{esc(g["ti"])}</span>'
                              f'<span class="guide-card__meta">{g["n"]} controls · {esc(g["g"])}</span></a>')
            static.append("</div></section>")

    total_controls = sum(1 for e in entries if e["t"] == "control")
    return f'''
<div class="finder" id="finder" data-total-controls="{total_controls}">
  <div class="finder__hero">
    <h1 class="finder__title">Security Hardening Guides</h1>
    <p class="finder__lede">Practical checklists to secure your Cisco, Microsoft and Palo Alto Networks environments, organised by Data#3 practice.</p>
    <div class="practices" role="group" aria-label="Filter by practice">{"".join(rows)}</div>
  </div>
  <div class="finder__controls">
    <div class="vendors" role="group" aria-label="Filter by vendor">{"".join(chips)}</div>
    <form class="search" role="search" action="index.html" method="get">
      <label class="visually-hidden" for="q">Search the guides</label>
      <input id="q" name="q" type="search" autocomplete="off" placeholder="Search {total_controls:,} controls, guides and advisories, e.g. GlobalProtect, LAPS, CVE-2024-3400">
    </form>
    <p class="finder__threats"><strong>Current threats:</strong> <span class="finder__threat-links">{threats}</span></p>
  </div>
  <p class="finder__status" id="finder-status" aria-live="polite"></p>
  <div class="finder__results" id="finder-results">{"".join(static)}</div>
</div>
<script src="assets/search-index.js"></script>
<script src="assets/finder.js"></script>
'''
