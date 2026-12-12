#!/usr/bin/env python3
"""Build the Data#3 Security Hardening Guides static site.

Usage:  python3 build.py
Needs:  pandoc (https://pandoc.org) on PATH. No other dependencies.
Input:  content/*.md (Markdown with a YAML front-matter block)
Output: site/ (upload the whole folder to any static web host)
"""
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

import hashlib

import sitefinder

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
ASSETS = ROOT / "assets"
OUT = ROOT / "site"
DEPLOY = ROOT / "deploy"
# Server config files that sit in the web root (Apache, IIS). deploy/nginx.conf goes in nginx's own config.
WEBROOT_CONFIGS = [".htaccess", "web.config"]
PANDOC_MIN = (3, 1, 6)  # earlier versions have CVE-2023-35936 / CVE-2023-38745 (only with --extract-media, unused here)
TEMPLATE = (ROOT / "template.html").read_text(encoding="utf-8")

SITE_NAME = "Data#3 Security Hardening Guides"
EDITION = "December 2026 edition"

# Sidebar, organised by Data#3 practice: (group label, [(page slug, nav label), ...])
# Pages that don't exist yet are skipped, so the nav can be ahead of the content.
NAV_GROUPS = [
    ("Start here", [
        ("index", "Home"),
        ("current-threats-cisco", "Current threats: Cisco"),
        ("current-threats-microsoft", "Current threats: Microsoft"),
        ("current-threats-paloalto", "Current threats: Palo Alto"),
    ]),
    ("Networking", [
        ("networking-cisco", "Cisco"),
        ("networking-paloalto", "Palo Alto Networks"),
    ]),
    ("Hybrid Cloud", [
        ("hybrid-cloud-cisco", "Cisco"),
        ("hybrid-cloud-microsoft", "Microsoft"),
    ]),
    ("Cybersecurity", [
        ("cybersecurity-cisco", "Cisco"),
        ("cybersecurity-microsoft-identity", "Microsoft identity"),
        ("cybersecurity-microsoft-secops", "Microsoft security operations"),
        ("cybersecurity-paloalto", "Palo Alto network security"),
        ("cybersecurity-paloalto-cortex", "Palo Alto Cortex"),
    ]),
    ("Collaboration", [
        ("collaboration-cisco", "Cisco"),
        ("collaboration-microsoft", "Microsoft"),
    ]),
    ("End User Computing", [
        ("end-user-computing-microsoft", "Microsoft"),
    ]),
    ("Reference", [
        ("add-ons-cisco", "Cisco security add-ons"),
        ("add-ons-microsoft", "Microsoft licensing"),
        ("add-ons-paloalto", "Palo Alto subscriptions"),
        ("sources", "Sources"),
        ("glossary", "Glossary"),
    ]),
]


# Anything that could run script or load other content. Pages are built from Markdown only.
UNSAFE_HTML = re.compile(
    r"<\s*(script|iframe|frame|object|embed|applet|form|input|button|link|meta|base|style|svg|math)\b"
    r"|\son[a-z]+\s*=|(?:href|src|action)\s*=\s*[\"']?\s*(?:javascript|vbscript|data):", re.I)


def parse_front_matter(text):
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        block = text[3:end]
        for line in block.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"').strip("'")
        text = text[end + 4:]
    return meta, text


def pandoc(markdown):
    res = subprocess.run(
        ["pandoc", "--sandbox", "-f", "markdown+smart", "-t", "html5", "--wrap=none"],
        input=markdown, capture_output=True, text=True, check=False,
    )
    if res.returncode != 0:
        sys.exit(f"pandoc failed:\n{res.stderr}")
    # --sandbox stops pandoc reading its translation files; that warning is expected
    noise = ("translations/en.yaml", "has no translation defined", "Could not load translations")
    warnings = [l for l in res.stderr.splitlines() if l.strip() and not any(n in l for n in noise)]
    if warnings:
        print("\n".join(warnings), file=sys.stderr)
    return res.stdout


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def collect_sources(nav_order, raw):
    """Build Markdown listing every link in each page's ::: sources blocks, per page and section."""
    out = []
    for slug in nav_order:
        if slug not in raw or slug in ("index", "sources", "glossary"):
            continue
        meta, text = raw[slug]
        section, seen, blocks = None, set(), []
        lines = text.splitlines()
        i = 0
        while i < len(lines):
            line = lines[i]
            m = re.match(r"^##\s+(.+?)\s*(\{#([\w-]+)\})?\s*$", line)
            if m:
                section = (m.group(1), m.group(3))
            if line.strip().startswith("::: sources"):
                j = i + 1
                chunk = []
                while j < len(lines) and not lines[j].strip().startswith(":::"):
                    chunk.append(lines[j]); j += 1
                links = re.findall(r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", "\n".join(chunk))
                links = [(t, u) for t, u in links if u not in seen]
                seen.update(u for _, u in links)
                if links:
                    blocks.append((section, links))
                i = j
            i += 1
        if not blocks:
            continue
        file = f"{slug}.html"
        out.append(f"## {meta.get('title', slug)} {{#src-{slug}}}\n")
        for sec, links in blocks:
            if sec:
                name, anchor = sec
                target = f"{file}#{anchor}" if anchor else file
                out.append(f"**[{name}]({target})**\n")
            for t, u in links:
                out.append(f"- [{t}]({u})")
            out.append("")
    return "\n".join(out)


def main():
    if shutil.which("pandoc") is None:
        sys.exit("pandoc is not installed. See https://pandoc.org/installing.html")
    ver = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?", subprocess.run(["pandoc", "--version"], capture_output=True, text=True).stdout)
    if ver and tuple(int(x or 0) for x in ver.groups()) < PANDOC_MIN:
        print(f"  warning: pandoc {ver.group(0)} is older than {'.'.join(map(str, PANDOC_MIN))}; please upgrade", file=sys.stderr)

    raw = {}
    for md in sorted(CONTENT.glob("*.md")):
        raw[md.stem] = parse_front_matter(md.read_text(encoding="utf-8"))

    nav_order = [s for _, items in NAV_GROUPS for s, _ in items]
    order = [s for s in nav_order if s in raw]
    unlisted = sorted(s for s in raw if s not in nav_order)
    if unlisted:
        print(f"  not in navigation (not built): {', '.join(unlisted)}", file=sys.stderr)

    pages = {}
    for slug in order:
        meta, body_md = raw[slug]
        if "<!-- SOURCES -->" in body_md:
            body_md = body_md.replace("<!-- SOURCES -->", collect_sources(nav_order, raw))
        body = pandoc(body_md)
        # Cells holding several controls separated by <br> become bullet lists
        def cell_list(m):
            parts = [x.strip() for x in re.split(r"<br\s*/?>", m.group(2)) if x.strip()]
            if len(parts) < 2:
                return m.group(0)
            items = "".join(f"<li>{x}</li>" for x in parts)
            return f'{m.group(1)}<ul class="cell-list">{items}</ul></td>'
        body = re.sub(r"(<td[^>]*>)(.*?)</td>", cell_list, body, flags=re.S)
        body = body.replace("<table", '<div class="table-wrap"><table').replace("</table>", "</table></div>")
        body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener noreferrer"', body)
        # Column widths as classes, not inline styles, so the CSP can forbid inline styles
        body = re.sub(r'<col style="width: (\d+)%" />', r'<col class="w-\1">', body)
        unsafe = UNSAFE_HTML.search(body)
        if unsafe:
            sys.exit(f"{slug}.md: unsafe HTML in output ({unsafe.group(0)!r}). Content may only use Markdown and <br>.")
        group = next(g for g, items in NAV_GROUPS for s_, _ in items if s_ == slug)
        practice, vendor = sitefinder.page_facets(slug, group)
        if practice:
            kind = "checklist"
            body = sitefinder.number_controls(body)
        elif slug == "glossary":
            kind = "glossary"
        elif slug.startswith(("current-threats", "add-ons")):
            kind = "reference"
        else:
            kind = ""
        h2s = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body, flags=re.S)
        pages[slug] = {
            "practice": practice, "vendor": vendor, "kind": kind,
            "layout": meta.get("layout", ""),
            "slug": slug,
            "file": "index.html" if slug == "index" else f"{slug}.html",
            "title": meta.get("title", slug),
            "short": meta.get("short", meta.get("title", slug)),
            "description": meta.get("description", ""),
            "eyebrow": meta.get("eyebrow", ""),
            "toc": meta.get("toc", "true").lower() != "false",
            "body": body,
            "h2s": [(i, strip_tags(t)) for i, t in h2s],
        }

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ASSETS, OUT / "assets")
    copy_server_configs()
    widths = sorted({int(w) for p in pages.values() for w in re.findall(r'<col class="w-(\d+)">', p["body"])})
    with open(OUT / "assets" / "style.css", "a", encoding="utf-8") as css:
        css.write("\n/* Table column widths (generated by build.py) */\n")
        css.write("".join(f".w-{w} {{ width: {w}%; }}\n" for w in widths))

    # Search index and the home page finder
    entries = []
    for slug in order:
        if pages[slug]["kind"]:
            entries += sitefinder.index_page(pages[slug])
    sitefinder.write_index(entries, OUT / "assets" / "search-index.js")
    threat_pages = [(v, pages[f"current-threats-{v}"]["file"]) for v, _ in sitefinder.VENDORS if f"current-threats-{v}" in pages]
    for p in pages.values():
        if "<!-- FINDER -->" in p["body"]:
            p["body"] = p["body"].replace("<!-- FINDER -->", sitefinder.finder_html(entries, threat_pages))

    labels = {s: (g, l) for g, items in NAV_GROUPS for s, l in items}

    for idx, slug in enumerate(order):
        p = pages[slug]
        nav = []
        for group, items in NAV_GROUPS:
            items = [(s, l) for s, l in items if s in pages]
            if not items:
                continue
            nav.append(f'<p class="nav-group">{html.escape(group)}</p><ul>')
            for s, label in items:
                q = pages[s]
                cur = ' aria-current="page"' if s == slug else ""
                nav.append(f'<li><a href="{q["file"]}"{cur}>{html.escape(label)}</a>')
                if s == slug and q["h2s"] and slug != "index":
                    nav.append('<ul class="nav-sub">')
                    for hid, text in q["h2s"]:
                        nav.append(f'<li><a href="#{hid}">{html.escape(text)}</a></li>')
                    nav.append("</ul>")
                nav.append("</li>")
            nav.append("</ul>")
        onpage = ""
        if p["toc"] and len(p["h2s"]) > 2 and p["layout"] != "home":
            items = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in p["h2s"])
            onpage = ('<nav class="on-page" aria-label="On this page"><p class="on-page__label">On this page</p>'
                      f"<ul>{items}</ul></nav>")

        def pager_label(s):
            g, l = labels[s]
            return l if g in ("Start here", "Reference") else f"{g}: {l}"
        pager = []
        if idx > 0:
            q = order[idx - 1]
            pager.append(f'<a class="prev" href="{pages[q]["file"]}"><small>Previous</small>{html.escape(pager_label(q))}</a>')
        if idx < len(order) - 1:
            q = order[idx + 1]
            pager.append(f'<a class="next" href="{pages[q]["file"]}"><small>Next</small>{html.escape(pager_label(q))}</a>')

        if p["layout"] == "home":
            pagehead = ""
        else:
            pagehead = (f'<div class="page-head"><p class="eyebrow">{html.escape(p["eyebrow"] or SITE_NAME)}</p>'
                        f'<h1>{html.escape(p["title"])}</h1><p class="lede">{html.escape(p["description"])}</p></div>')
        fills = {
            "bodyclass": "home" if p["layout"] == "home" else "page",
            "pagehead": pagehead,
            "site": html.escape(SITE_NAME),
            "title": html.escape(p["title"]),
            "description": html.escape(p["description"]),
            "eyebrow": html.escape(p["eyebrow"] or SITE_NAME),
            "edition": html.escape(EDITION),
            "nav": "".join(nav),
            "onpage": onpage,
            "body": p["body"],
            "pager": "".join(pager),
        }
        # Single pass, so text inside a page can never be read as a placeholder
        out = re.sub(r"\{\{(\w+)\}\}", lambda m: fills[m.group(1)], TEMPLATE)
        out = version_assets(out)
        (OUT / p["file"]).write_text(out, encoding="utf-8")

    check_links(pages)
    print(f"Built {len(order)} pages into {OUT} ({len(entries)} search entries)")


_versions = {}


def version_assets(page):
    """Add ?v=<content hash> to asset links so servers can cache assets for a long time."""
    def add(m):
        name = m.group(2)
        if name not in _versions:
            _versions[name] = hashlib.sha256((OUT / "assets" / name).read_bytes()).hexdigest()[:10]
        return f'{m.group(1)}{name}?v={_versions[name]}"'
    return re.sub(r'((?:src|href)="assets/)([^"?#]+)"', add, page)


def copy_server_configs():
    """Copy web-root server configs into the site, and check every config uses the template's CSP."""
    csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', TEMPLATE).group(1)
    expected = f"{csp}; frame-ancestors 'none'"
    for f in sorted(DEPLOY.glob("*")) + sorted(DEPLOY.glob(".*")):
        text = html.unescape(f.read_text(encoding="utf-8"))  # web.config escapes quotes
        if expected not in text:
            print(f"  warning: {f.name} Content-Security-Policy doesn't match template.html "
                  f"(expected the template's policy plus frame-ancestors 'none')", file=sys.stderr)
    for name in WEBROOT_CONFIGS:
        if (DEPLOY / name).exists():
            shutil.copy(DEPLOY / name, OUT / name)


def check_links(pages):
    """Warn about internal links to pages or anchors that don't exist."""
    ids = {p["file"]: set(re.findall(r'id="([^"]+)"', p["body"])) for p in pages.values()}
    problems = 0
    for p in pages.values():
        for f, anchor in re.findall(r'href="([^"#:]*\.html)?(#[^"]*)?"', p["body"]):
            f = f or p["file"]
            if f not in ids:
                print(f"  broken link in {p['file']}: {f}{anchor}", file=sys.stderr)
                problems += 1
            elif anchor and anchor[1:] not in ids[f]:
                print(f"  missing anchor in {p['file']}: {f}{anchor}", file=sys.stderr)
                problems += 1
    if problems:
        print(f"{problems} link problem(s) found", file=sys.stderr)


if __name__ == "__main__":
    main()
