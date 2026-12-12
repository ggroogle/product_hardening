#!/usr/bin/env python3
"""Check every external link in content/*.md and report the ones that don't load.

Usage: python3 check_external_links.py
Some sites (e.g. cisa.gov, media.defense.gov) block automated requests and return 403;
check those by hand in a browser.
"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CONTENT = Path(__file__).resolve().parent / "content"


def status(url):
    res = subprocess.run(
        ["curl", "-s", "-o", "/dev/null", "-L", "--proto", "=https,http", "--proto-redir", "=https,http", "--max-time", "25", "-A",
         "Mozilla/5.0 (X11; Linux x86_64) link-check", "-w", "%{http_code}", url],
        capture_output=True, text=True,
    )
    return res.stdout.strip() or "ERR"


def main():
    where = {}
    for md in sorted(CONTENT.rglob("*.md")):
        for url in re.findall(r"\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", md.read_text(encoding="utf-8")):
            where.setdefault(url, set()).add(md.name)
    with ThreadPoolExecutor(max_workers=12) as pool:
        results = dict(zip(where, pool.map(status, where)))
    blocked = [u for u, s in results.items() if s == "403"]
    bad = {u: s for u, s in results.items() if s not in ("200", "403")}
    for u, s in sorted(bad.items(), key=lambda x: x[1]):
        print(f"{s}  {u}  ({', '.join(sorted(where[u]))})")
    print(f"{len(results)} links checked: {len(bad)} broken, {len(blocked)} blocked automated "
          f"checking (403, mostly cisco.com and cisa.gov; check by hand)", file=sys.stderr)


if __name__ == "__main__":
    main()
