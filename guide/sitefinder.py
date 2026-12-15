"""Practice / vendor finder and search index for the hardening guides site.

The site is product-centric: the home page finds products, and search returns products only.

build.py calls:
  number_controls(body_html)        -> body with an id on every checklist item
  pillar_counts(page)               -> {pillar: number of controls} for a product page (stage strip)
  index_product(page)               -> search entries for one product: the product plus each control
  finder_html(entries)              -> the home page finder (with a no-JS fallback list)
  write_index(entries, path)        -> assets/search-index.js

Search entry fields: t type (guide = product, control), ti title, s snippet, u url, g context,
p practice, v vendor, pl pillar (controls), n control count (products).
"""
import html
import json
import re

# Data#3 practice framework, as shown on the home page
PRACTICE_ROWS = [
    ("Practices", "foundation", [
        ("security", "Security"),
        ("euc", "End User Computing"),
        ("collaboration", "Collaboration"),
        ("networking", "Networking"),
        ("hybrid-cloud", "Hybrid Cloud"),
    ]),
]
PRACTICE_LABEL = {k: l for _, _, items in PRACTICE_ROWS for k, l in items}
VENDORS = [("cisco", "Cisco"), ("microsoft", "Microsoft"), ("paloalto", "Palo Alto Networks")]
VENDOR_LABEL = dict(VENDORS)

# The framework: every product page is grouped by these, in this order (## Discover … ## Validate)
PILLARS = [
    ("discover", 1, "Discover", "Know what is exposed"),
    ("prioritise", 2, "Prioritise", "Rank by risk"),
    ("patch", 3, "Patch", "Close known gaps"),
    ("harden", 4, "Harden", "Lock it down"),
    ("validate", 5, "Validate", "Test it, then watch it"),
]
PILLAR_LABEL = {k: n for k, _, n, _ in PILLARS}
PILLAR_NUMBER = {k: i for k, i, _, _ in PILLARS}


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def clip(s, n=240):
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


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


def _controls(p, base, pillar_of):
    """Entries for every checklist item; pillar_of(section id) gives the control's pillar."""
    out = []
    for sid, stitle, chunk in _sections(p["body"]):
        for lid, li in re.findall(r'<li id="([\w-]+-c\d+)">(.*?)</li>', chunk, flags=re.S):
            strong = re.match(r"\s*(?:<p>)?\s*<strong>(.*?)</strong>(.*)", li, flags=re.S)
            title = strip_tags(strong.group(1)) if strong else clip(strip_tags(li), 120)
            rest = strip_tags(strong.group(2)) if strong else ""
            where = f'{p["title"]} › {stitle}' if stitle else p["title"]
            out.append(dict(base, t="control", ti=title, s=clip(rest), u=f'{p["file"]}#{lid}', g=where, pl=pillar_of(sid)))
    return out


def pillar_counts(p):
    """Number of controls in each pillar group of a product page."""
    return {sid: len(re.findall(r'<li id="[\w-]+-c\d+">', chunk)) for sid, _, chunk in _sections(p["body"]) if sid in PILLAR_LABEL}


def index_product(p):
    """One 'guide' entry for the product, plus one entry per control (so products are found by what they contain)."""
    base = dict(p=p["practice"], v=p["vendor"])
    controls = _controls(p, base, lambda sid: sid if sid in PILLAR_LABEL else "")
    guide = dict(base, t="guide", ti=p["title"], s=clip(p["summary"]), u=p["file"], g="", n=len(controls))
    return [guide] + controls


def write_index(entries, path):
    data = json.dumps(entries, ensure_ascii=False, separators=(",", ":"))
    path.write_text("window.SEARCH_INDEX=" + data + ";\n", encoding="utf-8")


def finder_html(entries):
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
            state = f'{n} product{"s" if n != 1 else ""}' if n else "Coming soon"
            disabled = "" if n else " disabled"
            tiles.append(f'<button type="button" class="tile tile--{row_key}" data-practice="{key}" aria-pressed="false"{disabled}>'
                         f'<span class="tile__name">{esc(label)}</span><span class="tile__meta" data-meta="{key}">{state}</span></button>')
        rows.append(f'<div class="practice-row" aria-label="{esc(row_label)}">'
                    f'<div class="practice-row__tiles practice-row__tiles--{row_key}">{"".join(tiles)}</div></div>')

    chips = ['<button type="button" class="chip" data-vendor="" aria-pressed="false">All vendors</button>']
    for key, label in VENDORS:
        chips.append(f'<button type="button" class="chip" data-vendor="{key}" aria-pressed="false">{esc(label)}'
                     f' <span class="chip__count" data-vcount="{key}">{count(vendor=key)}</span></button>')
    # Static (no-JS) list: products by practice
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
                              f'<span class="guide-card__meta">{g["n"]} controls</span></a>')
            static.append("</div></section>")

    total_controls = sum(1 for e in entries if e["t"] == "control")
    return f'''
<div class="finder" id="finder" data-total-controls="{total_controls}">
  <div class="finder__hero">
    <h1 class="finder__title">Security Hardening Checklists</h1>
    <p class="finder__lede">A framework you run continuously to find, prioritise, patch, harden and validate your Cisco, Microsoft and Palo Alto Networks environments.</p>
    <div class="practices" role="group" aria-label="Filter by practice">{"".join(rows)}</div>
  </div>
  <div class="finder__controls">
    <div class="vendors" role="group" aria-label="Filter by vendor">{"".join(chips)}</div>
    <form class="search" role="search" action="index.html" method="get">
      <label class="visually-hidden" for="q">Search the products</label>
      <input id="q" name="q" type="search" autocomplete="off" placeholder="Search {len(guides)} products and {total_controls:,} controls, e.g. GlobalProtect, LAPS, SNMP">
    </form>
  </div>
  <p class="finder__status" id="finder-status" aria-live="polite"></p>
  <div class="finder__results" id="finder-results"></div>
  <noscript><div class="finder__results">{"".join(static)}</div></noscript>
</div>
<script src="assets/search-index.js"></script>
<script src="assets/finder.js"></script>
'''
