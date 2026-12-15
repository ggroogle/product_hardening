# Data#3 Security Hardening Guides: site source

A static website built from Markdown. The finished site is in `site/`.

## Publish
Copy the **contents of `site/`** to the web root on your server. No server-side code, database or build step is needed. The site works from any sub-folder, because all links are relative.

### Server security settings

`deploy/` has ready-made settings for the main web servers. Each one sets the same security headers: a Content-Security-Policy that also blocks framing (clickjacking), HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, a referrer policy and a permissions policy. Each also turns off directory listings, allows only GET and HEAD, hides the server version, and sets caching (pages always revalidate; assets are cached for 30 days, which is safe because the build adds a content hash, `?v=…`, to every asset link).

| Server | File | What to do |
|---|---|---|
| nginx | `deploy/nginx.conf` | Copy to `/etc/nginx/conf.d/`, set `server_name`, certificate paths and `root`, then `nginx -t` and reload. |
| Apache | `deploy/.htaccess` | Already in `site/` (the build copies it). Needs `AllowOverride All` and mod_headers. |
| IIS 10 | `deploy/web.config` | Already in `site/` (the build copies it). Add an HTTPS binding and turn on HSTS/redirect in IIS Manager. |

After deploying, check the headers with `curl -sI https://your-site/ | grep -i -E 'content-security|strict-transport|x-frame|x-content'`, or an online header scanner.

If you change the Content-Security-Policy in `template.html`, change it in all three files in `deploy/` too; the build warns if they differ.

The build also warns if pandoc is older than 3.1.6. Older versions have published vulnerabilities, but only in a feature this build doesn't use. To upgrade, install the latest `.deb` from https://github.com/jgm/pandoc/releases.

## Update
1. Edit the Markdown in `content/`:
   - `current-threats-cisco.md`, `current-threats-microsoft.md`: dated CVEs and fixed releases. **Review every quarter** and update the date in each `eyebrow:` line.
   - `products/<vendor>-<product>.md`: one checklist per product, one page each (e.g. `products/cisco-catalyst-standalone.md`). Front matter sets `title`, `vendor` (cisco, microsoft, paloalto), `practice` (networking, hybrid-cloud, security, collaboration, euc) and `order`.
   - `add-ons-*.md`, `current-threats-*.md`, `glossary.md`: reference pages, listed in `REFERENCE_PAGES` in `build.py`.
   - `sources.md`: the General section only. The rest of the page is generated from every `::: sources` block.
   - **To add a product:** add a file in `content/products/`. No other change is needed; it appears on the home page under its practice and vendor.
   - `topics/<pillar>-<id>.md`: one capability page per framework topic (Discover, Prioritise, Patch, Harden, Validate). Front matter sets `title`, `pillar`, `order`, `practices`, `vendors` and `service`; see `STYLE.md`.
   - `framework.md`: "How the framework works", linked from the home page pillar strip.
   - Each product also gets a printable copy, `print-<product>.html` (black on white, `template-print.html` + `assets/print.css`), opened by the Print button on the product page.
   - **To add a vendor:** add it to `VENDORS` in `sitefinder.py`.
2. Follow `STYLE.md`: control-first wording, no CVE numbers in checklists, the Live Protect note, and the Backup Assure (third-party) rules.
3. Change `EDITION` at the top of `build.py` when you publish a new edition.
4. Run `python3 build.py`. Optionally run `python3 check_external_links.py` to find dead external links (cisco.com and cisa.gov block automated checks, so check those by hand).
   The build needs [pandoc](https://pandoc.org/installing.html). It rebuilds `site/` and warns about any broken internal links or anchors.
5. Copy `site/` to the server again (including the hidden `.htaccess` file if you use Apache).

## Formatting cheatsheet
```
::: checklist          ::: note          ::: warning          ::: sources
- **Control.** Why.    Text              Text                 **Sources:** [Title](url)
:::                    :::               :::                  :::
```
Product headings need a fixed anchor, e.g. `## Catalyst Center {#catalyst-center}`. The list of anchors is in `STYLE.md`.

## Files
- `content/`: page source (Markdown)
- `template.html`: page layout
- `assets/`: stylesheet, Data#3 logo, icons
- `build.py`: the generator
- `site/`: generated output (don't edit by hand)

## Home page finder and search

The site is product-centric. The home page (`content/index.md`, `layout: home`) shows the practice tiles, vendor filters and a search box, and every result is a product. The build generates it from `<!-- FINDER -->` using `sitefinder.py`:

- **Practice tiles** come from `PRACTICE_ROWS` in `sitefinder.py`. Each product's practice comes from its front matter.
- **Vendor** comes from each product's front matter.
- **Search** runs in the browser over `site/assets/search-index.js`, which the build writes. The index holds each product and its checklist controls. A product matches on its own name or on any of its controls, and results are product cards only, each showing how many controls matched and the best match. Capability, framework, threats and glossary pages are not in search; product checklists link to them. A CVE search points to the current-threats pages.
- **Product pages** start with a stage strip (1 Discover … 5 Validate, from `PILLARS` in `sitefinder.py`) showing each stage's control count. It stays pinned while scrolling and jumps to that stage's checklist; `assets/product.js` marks the stage in view.
- Filters and searches are kept in the URL (`index.html?practice=security&vendor=microsoft&q=mfa`), so they can be bookmarked or shared. The header search box on every other page goes to the same URL.
- Without JavaScript, the home page still lists every product by practice.
