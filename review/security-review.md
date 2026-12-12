# Security review: site code (12 December 2026)

Scope: build.py, sitefinder.py, check_external_links.py, template.html, assets/finder.js, assets/site.js, assets/*.svg, all content/*.md, and the published site/ and zip.

## Fixed

| # | Severity | Issue | Fix |
|---|---|---|---|
| 1 | Medium | Search highlighting ran regex replacements over already-escaped HTML, and the search text comes from the URL (`?q=`). Fuzzing (900 hostile term pairs) found no way to run script, but crafted terms could corrupt entities and markup. | Highlighting now marks matches on the plain text and escapes each run. Tested: 900 cases, 0 problems. Query capped at 200 characters and 12 terms. |
| 2 | Medium | No Content Security Policy, and an inline script plus an inline `onsubmit` handler meant a strict one wasn't possible. | Inline script moved to `assets/site.js`, the handler moved into `finder.js`, and a CSP added to every page: `default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'self'`. |
| 3 | Low | Pandoc wrote inline `style="width: N%"` on table columns, which a strict `style-src` would block. | The build turns them into `w-N` classes and generates the CSS. |
| 4 | Low | Content is researched by agents from web pages, but nothing stopped raw HTML (script, iframe, event handlers, `javascript:` links) reaching the site. None was found. | The build now fails if any page's output contains script-capable HTML. Pandoc runs with `--sandbox` (no file or network access). |
| 5 | Low | Template placeholders were filled one after another, so text such as `{{pager}}` inside a page would be substituted. | Single-pass substitution. |
| 6 | Low | hrefs from the search index were inserted without escaping (values are build-generated, so not exploitable). | Escaped. |
| 7 | Info | The link checker follows redirects with curl. | Restricted to http/https, including redirects. |
| 8 | Info | External links had `rel="noopener"`. | Now `noopener noreferrer`, and a `strict-origin-when-cross-origin` referrer policy. |

## Checked, no issue

- No third-party scripts, fonts, styles, trackers or CDNs. Everything loads from the site itself.
- All external links in the content are HTTPS; no `target="_blank"`.
- Scripts are called with argument lists (no shell), so no command injection. Every URL the link checker fetches must start with `http(s)://`.
- Practice and vendor URL parameters are checked against fixed lists. The status line uses `textContent`.
- The search index is a separate `.js` file, so `</script>` in content cannot break out of it.
- SVG assets contain no scripts or links.
- No personal data, local paths, credentials, HTML comments or internal notes in the published site or zip. Placeholders such as `<mailbox>` are inside code formatting and render correctly.
- Pandoc 3.1.3 has known CVEs (CVE-2023-35936, CVE-2023-38745), but they need `--extract-media`, which the build doesn't use. Upgrading is still a good idea.

## Hosting (own server), added 12 December 2026

| # | Issue | Fix |
|---|---|---|
| 9 | A `<meta>` CSP can't block framing, and HSTS, `nosniff` and `X-Frame-Options` can only be sent as headers. | `guide/deploy/` has nginx, Apache (`.htaccess`) and IIS (`web.config`) settings that send all of these, plus a Permissions-Policy and Cross-Origin policies. Directory listing is off, only GET/HEAD is allowed, the server version is hidden, and hidden files and the other server's config file are not served. The build copies `.htaccess` and `web.config` into `site/` and warns if any config's CSP differs from `template.html`. |
| 10 | Assets had no cache-busting, so long caching would serve stale scripts (including the search index) after an update. | The build adds a content hash (`?v=`) to every asset link. Pages revalidate every time and assets are cached for 30 days. |
| 11 | Pandoc 3.1.3 is below the fixed version for CVE-2023-35936 / CVE-2023-38745 (not exploitable here, as `--extract-media` isn't used). | The build warns if pandoc is older than 3.1.6. Upgrading pandoc on the build machine is still to do. |
| 12 | Six icon SVGs in `assets/` were no longer used. | Removed. |

Not tested on a live server: nginx, Apache and IIS aren't installed on the build machine. `web.config` is checked as valid XML, and each file's CSP is checked by the build. Run `nginx -t` (or `apachectl configtest`) when installing, and check the headers once it's live.
