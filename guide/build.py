#!/usr/bin/env python3
"""Build the Data#3 Security Hardening Guides static site.

Usage:  python3 build.py
Needs:  pandoc (https://pandoc.org) on PATH. No other dependencies.
Input:  content/products/*.md (one per product), content/topics/*.md (one per framework capability),
        content/*.md (home, framework and reference pages)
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
PRINT_TEMPLATE = (ROOT / "template-print.html").read_text(encoding="utf-8")

SITE_NAME = "Security Hardening Checklists"
EDITION = "December 2026 edition"
PRODUCTS = CONTENT / "products"
TOPICS = CONTENT / "topics"   # capability pages, one per framework topic

# Pages that aren't products: (slug, label). Products come from content/products/*.md.
REFERENCE_PAGES = [
    ("index", "Home"),
    ("framework", "How the framework works"),
    ("current-threats-cisco", "Current threats: Cisco"),
    ("current-threats-microsoft", "Current threats: Microsoft"),
    ("current-threats-paloalto", "Current threats: Palo Alto"),
    ("add-ons-cisco", "Cisco security add-ons"),
    ("add-ons-microsoft", "Microsoft licensing"),
    ("add-ons-paloalto", "Palo Alto subscriptions"),
    ("sources", "Sources"),
    ("glossary", "Glossary"),
]

# Anything that could run script or load other content. Pages are built from Markdown only.
UNSAFE_HTML = re.compile(
    r"<\s*(script|iframe|frame|object|embed|applet|form|input|button|link|meta|base|style|svg|math)\b"
    r"|\son[a-z]+\s*=|(?:href|src|action)\s*=\s*[\"']?\s*(?:javascript|vbscript|data):", re.I)
LINK_RE = r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)"


def parse_front_matter(text):
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        for line in text[3:end].splitlines():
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
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def render(name, markdown):
    """Markdown to safe HTML fragment."""
    body = pandoc(markdown)
    # Cells holding several items separated by <br> become bullet lists
    def cell_list(m):
        parts = [x.strip() for x in re.split(r"<br\s*/?>", m.group(2)) if x.strip()]
        if len(parts) < 2:
            return m.group(0)
        return m.group(1) + '<ul class="cell-list">' + "".join(f"<li>{x}</li>" for x in parts) + "</ul></td>"
    body = re.sub(r"(<td[^>]*>)(.*?)</td>", cell_list, body, flags=re.S)
    body = body.replace("<table", '<div class="table-wrap"><table').replace("</table>", "</table></div>")
    body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener noreferrer"', body)
    # Column widths as classes, not inline styles, so the CSP can forbid inline styles
    body = re.sub(r'<col style="width: (\d+)%" />', r'<col class="w-\1">', body)
    # Equal widths say nothing; drop them so the default table styling applies
    body = re.sub(r"<colgroup>(.*?)</colgroup>\s*",
                  lambda m: "" if len(set(re.findall(r'w-(\d+)', m.group(1)))) <= 1 else m.group(0), body, flags=re.S)
    unsafe = UNSAFE_HTML.search(body)
    if unsafe:
        sys.exit(f"{name}: unsafe HTML in output ({unsafe.group(0)!r}). Content may only use Markdown and <br>.")
    return body


def sources_links(markdown):
    links = []
    for block in re.findall(r"(?ms)^::: sources\n(.*?)^:::", markdown):
        links += [l for l in re.findall(LINK_RE, block) if l not in links]
    return links


def listval(meta, key):
    """Comma-separated front-matter list."""
    return [x.strip() for x in meta.get(key, "").split(",") if x.strip()]


def collect_sources(products, refs, topics=()):
    """Markdown listing every ::: sources link: capabilities, then per vendor and product, then reference pages."""
    out = []
    items = [t for t in topics if t["sources"]]
    if items:
        out.append("## Framework capabilities {#src-framework}\n")
        for t in items:
            out.append(f"**[{t['title']}]({t['file']})**\n")
            out += [f"- [{x}]({u})" for x, u in t["sources"]] + [""]
    for vendor, vlabel in sitefinder.VENDORS:
        items = [p for p in products if p["vendor"] == vendor and p["sources"]]
        if not items:
            continue
        out.append(f"## {vlabel} {{#src-{vendor}}}\n")
        for p in items:
            out.append(f"**[{p['title']}]({p['file']})**\n")
            out += [f"- [{t}]({u})" for t, u in p["sources"]] + [""]
    items = [r for r in refs if r["sources"]]
    if items:
        out.append("## Threats and licensing {#src-reference}\n")
        for r in items:
            out.append(f"**[{r['title']}]({r['file']})**\n")
            out += [f"- [{t}]({u})" for t, u in r["sources"]] + [""]
    return "\n".join(out)


def crumbs(*parts):
    """parts: (label, href or None) pairs."""
    items = [f'<a href="{h}">{html.escape(l)}</a>' if h else html.escape(l) for l, h in parts]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">›</span> '.join(items) + "</nav>"


def main():
    if shutil.which("pandoc") is None:
        sys.exit("pandoc is not installed. See https://pandoc.org/installing.html")
    ver = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?", subprocess.run(["pandoc", "--version"], capture_output=True, text=True).stdout)
    if ver and tuple(int(x or 0) for x in ver.groups()) < PANDOC_MIN:
        print(f"  warning: pandoc {ver.group(0)} is older than {'.'.join(map(str, PANDOC_MIN))}; please upgrade", file=sys.stderr)

    # ---- Products: one page each
    products, missing_pillars = [], []
    for md in PRODUCTS.glob("*.md"):
        meta, text = parse_front_matter(md.read_text(encoding="utf-8"))
        for key in ("title", "vendor", "practice"):
            if not meta.get(key):
                sys.exit(f"{md.name}: front matter needs '{key}'")
        if meta["vendor"] not in sitefinder.VENDOR_LABEL or meta["practice"] not in sitefinder.PRACTICE_LABEL:
            sys.exit(f"{md.name}: unknown vendor or practice ({meta['vendor']}, {meta['practice']})")
        body = sitefinder.number_controls(render(md.name, text))
        groups = re.findall(r'<h2 id="([^"]+)"', body)
        order = [k for k, *_ in sitefinder.PILLARS]
        if any(g not in order for g in groups) or groups != sorted(groups, key=order.index):
            sys.exit(f"{md.name}: groups must be ## Discover, ## Prioritise, ## Patch, ## Harden, ## Validate in that order "
                     f"(found {', '.join(groups)})")
        missing_pillars += [f"{md.stem} ({', '.join(k for k in order if k not in groups)})"] if set(order) - set(groups) else []
        first = re.search(r"<p>(.*?)</p>", body, flags=re.S)
        products.append({
            "kind": "product", "slug": md.stem, "file": f"{md.stem}.html", "title": meta["title"],
            "vendor": meta["vendor"], "practice": meta["practice"], "order": int(meta.get("order", 999)),
            "summary": strip_tags(first.group(1)) if first else "", "body": body,
            "sources": sources_links(text),
        })
    products.sort(key=lambda p: (p["order"], p["title"]))
    if missing_pillars:
        print(f"  {len(missing_pillars)} product pages lack some pillars: {'; '.join(missing_pillars[:4])}"
              f"{' …' if len(missing_pillars) > 4 else ''}", file=sys.stderr)

    # ---- Capability pages (framework topics): one page each
    topics = []
    for md in sorted(TOPICS.glob("*.md")) if TOPICS.exists() else []:
        meta, text = parse_front_matter(md.read_text(encoding="utf-8"))
        for key in ("title", "pillar", "service"):
            if not meta.get(key):
                sys.exit(f"{md.name}: front matter needs '{key}'")
        pr, vs = listval(meta, "practices"), listval(meta, "vendors")
        if meta["pillar"] not in sitefinder.PILLAR_LABEL or not set(pr) <= set(sitefinder.PRACTICE_LABEL) \
                or not set(vs) <= set(sitefinder.VENDOR_LABEL):
            sys.exit(f"{md.name}: unknown pillar, practice or vendor ({meta['pillar']}; {pr}; {vs})")
        body = sitefinder.number_controls(render(md.name, text))
        body += f'\n<p class="service-line">Data#3 can help: {html.escape(meta["service"].rstrip("."))}.</p>\n'
        first = re.search(r"<p>(.*?)</p>", body, flags=re.S)
        topics.append({
            "kind": "topic", "slug": md.stem, "file": f"{md.stem}.html", "title": meta["title"],
            "pillar": meta["pillar"], "practices": pr, "vendors": vs, "order": int(meta.get("order", 999)),
            "summary": strip_tags(first.group(1)) if first else "", "body": body, "sources": sources_links(text),
        })
    topics.sort(key=lambda t: (sitefinder.PILLAR_NUMBER[t["pillar"]], t["order"], t["title"]))

    # ---- Reference pages (home, threats, licensing, sources, glossary)
    refs, raw = [], {}
    for slug, label in REFERENCE_PAGES:
        md = CONTENT / f"{slug}.md"
        if not md.exists():
            print(f"  missing page: {md.name}", file=sys.stderr)
            continue
        meta, text = raw[slug] = parse_front_matter(md.read_text(encoding="utf-8"))
        refs.append({
            "kind": "glossary" if slug == "glossary" else "reference" if slug.startswith(("current-threats", "add-ons")) else "",
            "slug": slug, "label": label, "file": "index.html" if slug == "index" else f"{slug}.html",
            "title": meta.get("title", label), "description": meta.get("description", ""),
            "layout": meta.get("layout", ""), "toc": meta.get("toc", "true").lower() != "false",
            "vendor": next((v for v, _ in sitefinder.VENDORS if v in slug), ""), "practice": "",
            "sources": sources_links(text),
        })
    for r in refs:
        text = raw[r["slug"]][1]
        if "<!-- SOURCES -->" in text:
            text = text.replace("<!-- SOURCES -->", collect_sources(products, refs, topics))
        r["body"] = render(f"{r['slug']}.md", text)
        r["h2s"] = [(i, strip_tags(t)) for i, t in re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', r["body"], flags=re.S)]

    pages = products + topics + refs

    # ---- Output folder, assets, server configs
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ASSETS, OUT / "assets")
    copy_server_configs()
    widths = sorted({int(w) for p in pages for w in re.findall(r'<col class="w-(\d+)">', p["body"])})
    with open(OUT / "assets" / "style.css", "a", encoding="utf-8") as css:
        css.write("\n/* Table column widths (generated by build.py) */\n")
        css.write("".join(f".w-{w} {{ width: {w}%; }}\n" for w in widths))

    # ---- Search index and home page finder
    # Product-centric: the index holds products and their controls only
    entries = []
    for p in products:
        entries += sitefinder.index_product(p)
    sitefinder.write_index(entries, OUT / "assets" / "search-index.js")
    for r in refs:
        r["body"] = r["body"].replace("<!-- FINDER -->", sitefinder.finder_html(entries))

    # ---- Write pages
    for p in pages:
        home = p.get("layout") == "home"
        onpage, body = "", p["body"]
        if p["kind"] == "product":
            practice_label = sitefinder.PRACTICE_LABEL[p["practice"]]
            head = crumbs(("Home", "index.html"), (practice_label, f"index.html?practice={p['practice']}"),
                          (sitefinder.VENDOR_LABEL[p["vendor"]], f"index.html?practice={p['practice']}&amp;vendor={p['vendor']}"),
                          (p["title"], None))
            pagehead = (f'<div class="page-head">{head}<div class="page-head__row"><h1>{html.escape(p["title"])}</h1>'
                        f'<a class="print-link" href="print-{p["file"]}" target="_blank" rel="noopener">Print</a></div></div>')
            description = p["summary"]
            onpage = stage_strip(p)
            body += '\n<script src="assets/product.js"></script>\n'
            write_print_page(p, f'{practice_label} › {sitefinder.VENDOR_LABEL[p["vendor"]]}')
        elif p["kind"] == "topic":
            num, name = sitefinder.PILLAR_NUMBER[p["pillar"]], sitefinder.PILLAR_LABEL[p["pillar"]]
            head = crumbs(("Home", "index.html"), ("How the framework works", "framework.html"), (p["title"], None))
            pagehead = (f'<div class="page-head">{head}<div class="page-head__row"><h1>{html.escape(p["title"])}</h1>'
                        f'<a class="print-link" href="print-{p["file"]}" target="_blank" rel="noopener">Print</a></div></div>')
            description = p["summary"]
            write_print_page(p, f"Framework step {num}: {name}")
        else:
            if p["toc"] and len(p["h2s"]) > 1 and not home:
                items = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in p["h2s"])
                onpage = f'<nav class="jump" aria-label="On this page"><ul>{items}</ul></nav>'
            head = crumbs(("Home", "index.html"), (p["title"], None))
            pagehead = "" if home else (f'<div class="page-head">{head}<h1>{html.escape(p["title"])}</h1>'
                                        f'<p class="lede">{html.escape(p["description"])}</p></div>')
            description = p["description"]
        fills = {
            "bodyclass": "home" if home else f"page page--{p['kind'] or 'other'}",
            "pagehead": pagehead,
            "site": html.escape(SITE_NAME),
            "title": html.escape(p["title"]),
            "description": html.escape(description),
            "edition": html.escape(EDITION),
            "onpage": onpage,
            "body": body,
        }
        # Single pass, so text inside a page can never be read as a placeholder
        out = re.sub(r"\{\{(\w+)\}\}", lambda m: fills[m.group(1)], TEMPLATE)
        (OUT / p["file"]).write_text(version_assets(out), encoding="utf-8")

    check_links(pages, extra_files=[f"print-{p['file']}" for p in products + topics])
    controls = sum(1 for e in entries if e["t"] == "control")
    print(f"Built {len(pages)} pages ({len(products)} products with {controls} controls, {len(topics)} capabilities) into {OUT}")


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


def stage_strip(p):
    """The five framework stages across the top of a product page, each jumping to its checklist."""
    counts = sitefinder.pillar_counts(p)
    tiles = "".join(
        f'<a class="stage" href="#{key}"><span class="stage__num">{num}</span><span class="stage__name">{html.escape(name)}</span>'
        f'<span class="stage__tag">{html.escape(tag)}</span>'
        f'<span class="stage__count">{counts.get(key, 0)} control{"s" if counts.get(key, 0) != 1 else ""}</span></a>'
        for key, num, name, tag in sitefinder.PILLARS)
    return (f'<nav class="stages" aria-label="Stages">{tiles}</nav>'
            '<p class="stages__more"><a href="framework.html">How the five stages work</a></p>')


def write_print_page(p, meta):
    """Plain black-on-white copy of a product or capability checklist, opened in a new tab for printing."""
    fills = {
        "site": html.escape(SITE_NAME),
        "edition": html.escape(EDITION),
        "title": html.escape(p["title"]),
        "meta": html.escape(meta),
        "body": p["body"],
    }
    out = re.sub(r"\{\{(\w+)\}\}", lambda m: fills[m.group(1)], PRINT_TEMPLATE)
    (OUT / f"print-{p['file']}").write_text(version_assets(out), encoding="utf-8")


def check_links(pages, extra_files=()):
    """Warn about internal links to pages or anchors that don't exist."""
    ids = {p["file"]: set(re.findall(r'id="([^"]+)"', p["body"])) for p in pages}
    ids.update({f: set() for f in extra_files})
    problems = 0
    for p in pages:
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
