# Data#3 Security Hardening Guides

Customer-facing hardening checklists for Cisco, Microsoft and Palo Alto Networks, organised by Data#3 practice, with a searchable home page.

- `guide/content/`: the guides, in Markdown (edit these)
- `guide/site/`: the built static site, ready to host (generated; don't edit by hand)
- `guide/build.py`, `guide/sitefinder.py`, `guide/template.html`, `guide/assets/`: the site generator
- `guide/STYLE.md`: writing rules for the guides
- `review/`: fact-check logs (each change with its evidence link) and the security review

Build: `cd guide && python3 build.py` (needs Python 3 and pandoc). See `guide/README.md` for publishing and updating.
