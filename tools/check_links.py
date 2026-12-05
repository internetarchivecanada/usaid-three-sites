"""Check a built site: does every link and file a page uses inside the site exist?

    python tools/check_links.py <public dir> <base path, e.g. /prosperafrica/>

Prints the numbers and the first broken examples. Addresses that leave the site (the Wayback Machine, mailto:) are counted, not followed.
"""
import collections, os, re, sys
from urllib.parse import unquote, urlsplit
from bs4 import BeautifulSoup

root, base = sys.argv[1], sys.argv[2]
pages = 0
broken = collections.Counter()
examples = {}
outside = collections.Counter()
for dp, dn, fn in os.walk(root):
    if "/pagefind" in dp:
        continue
    for f in fn:
        if not f.lower().endswith((".html", ".htm")):
            continue
        path = os.path.join(dp, f)
        pages += 1
        soup = BeautifulSoup(open(path, "rb").read(), "html.parser")
        for t in soup.find_all(True):
            for a in ("href", "src", "poster", "data-src"):
                v = t.get(a)
                if not v or v.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
                    continue
                try:
                    sp = urlsplit(v)
                except ValueError:
                    continue
                if sp.scheme in ("http", "https"):
                    outside[sp.hostname] += 1
                    continue
                p = unquote(sp.path)
                if not p.startswith(base):
                    if p.startswith("/"):
                        outside["(site root, other)"] += 1
                        continue
                    p = os.path.normpath(os.path.join(os.path.dirname("/" + os.path.relpath(path, root)), p))
                    p = base.rstrip("/") + p
                rel = p[len(base):]
                target = os.path.join(root, rel)
                ok = os.path.isfile(target) or (os.path.isdir(target) and os.path.isfile(os.path.join(target, "index.html")))
                if not ok:
                    broken[a] += 1
                    examples.setdefault(rel, os.path.relpath(path, root))
print("pages checked:", pages)
print("broken inside the site, by attribute:", dict(broken))
for rel, src in list(examples.items())[:15]:
    print("   ", rel[:100], "<-", src[:70])
print("leaving the site:", sum(outside.values()), "to", len(outside), "hosts; top:", outside.most_common(6))
