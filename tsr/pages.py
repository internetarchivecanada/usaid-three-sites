"""The pages we write ourselves: About, Files, Search, Sitemap, 404, and the search-index entry points."""
import collections, html, os, re, shutil
from urllib.parse import quote, urlsplit
from . import rebuilt_strip
from .build import A11Y, PUBLIC_HOST, UPDATED, css_tag as tsr_css, e, write
from .core import DOC_EXT, HERE, TARGET, day, host_of, load_index, norm, utc
from .core import DATA

INDEX_DATE = "December 3, 2026"      # when the Wayback Machine capture index was read for these sites

PAGE_CSS = """
:root{--ink:#1d2430;--mut:#4d5666;--bg:#fff;--card:#f6f4ef;--rule:#d9d5ca;--acc:#a8431c;--acc2:#7a2f12}
@media (prefers-color-scheme:dark){:root{--ink:#e8e6e1;--mut:#b4bbc7;--bg:#15181e;--card:#1e222a;--rule:#3a404b;--acc:#f0a37e;--acc2:#ffc4a6}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Georgia,"Iowan Old Style","Times New Roman",serif}
a{color:var(--acc)}a:hover{color:var(--acc2)}a:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.skip{position:absolute;left:-999px}.skip:focus{left:16px;top:8px;background:#fff;color:#000;padding:6px 10px;z-index:99999}
header.top{background:#1d1f24;color:#fff}
header.top .in{display:flex;align-items:center;gap:14px;flex-wrap:wrap;max-width:1120px;margin:0 auto;padding:10px 16px}
header.top img{width:38px;height:38px;display:block}
header.top .name{color:#fff;text-decoration:none;font:600 19px/1.2 system-ui,-apple-system,"Segoe UI",sans-serif}
header.top nav{margin-left:auto;display:flex;gap:18px;flex-wrap:wrap;font:15px system-ui,-apple-system,"Segoe UI",sans-serif}
header.top nav a{color:#cfe0ff}header.top nav a[aria-current]{color:#fff;font-weight:700}
header.top a:focus-visible{outline:3px solid #fff}
main{max-width:860px;margin:0 auto;padding:8px 16px 32px;overflow-wrap:anywhere}
main img{max-width:100%;height:auto}
.ans table{display:block;overflow-x:auto;max-width:100%}
.ans{overflow-x:auto}
main.wide{max-width:1120px}
h1{font-size:clamp(28px,5vw,40px);line-height:1.15;margin:26px 0 10px}
h2{font-size:24px;margin:34px 0 6px}
h3{font-size:19px;margin:22px 0 4px}
.lede{font-size:19px}
.note{background:var(--card);border-left:4px solid var(--acc);padding:10px 14px;margin:16px 0}
.tw{overflow-x:auto;margin:12px 0}
table{border-collapse:collapse;width:100%;font:15px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif}
th,td{border-bottom:1px solid var(--rule);padding:6px 8px;text-align:left;vertical-align:top}
td.u{word-break:break-all;color:var(--mut)}
th{position:sticky;top:0;background:var(--card)}
ul.cols{columns:2;column-gap:28px;padding-left:20px}
@media (max-width:640px){ul.cols{columns:1}}
.t{color:var(--mut);font:14px system-ui,-apple-system,"Segoe UI",sans-serif}
.n{font-variant-numeric:tabular-nums}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
#search label{display:block;margin:8px 0 4px;font:600 15px system-ui,sans-serif;color:var(--ink)}
"""


class Pages:
    def __init__(self, S):
        self.S = S
        self.cfg = S.cfg
        self.idx = None

    def frame(self, title, body, desc, cur, wide=False):
        S = self.S
        nav = [("", "Home", S.base), ("about", "About", S.base + "_archive/about/"), ("files", "Files", S.base + "_archive/files/"), ("search", "Search", S.base + "_archive/search/")]
        links = "".join('<a href="%s"%s>%s</a>' % (e(h), ' aria-current="page"' if k == cur else "", l) for k, l, h in nav)
        return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                '<title>%s</title><meta name="description" content="%s">%s<style>%s</style>%s</head><body>'
                '<a class="skip" href="#main">Skip to main content</a>%s'
                '<header class="top"><div class="in"><a href="https://archive.org/"><img src="%s_archive/internet-archive.png" alt="Internet Archive"></a>'
                '<a class="name" href="%s">%s</a><nav aria-label="This site">%s</nav></div></header>'
                '<main id="main" class="%s" data-pagefind-ignore>%s</main>%s</body></html>') % (
            e(title), e(desc), rebuilt_strip.css_tag(), PAGE_CSS, tsr_css(), rebuilt_strip.html(S.key), S.base, S.base, e(self.cfg["title"]), links,
            "wide" if wide else "", body, S.footer())

    # ---------------------------------------------------------------- numbers
    def numbers(self):
        S = self.S
        man = S.man
        n = {}
        n["pages"] = {ed: len([r for r in man["pages"].values() if r["edition"] == ed]) for ed in S.editions}
        ts = [r["ts"] for r in man["pages"].values()]
        n["copy_first"], n["copy_last"] = min(ts), max(ts)
        n["first_after"] = sum(1 for r in man["pages"].values() if r.get("first_after"))
        n["later_differs"] = sum(1 for r in man["pages"].values() if r.get("later") and r["later"]["differs"])
        n["later_same"] = sum(1 for r in man["pages"].values() if r.get("later") and not r["later"]["differs"])
        files = man["files"]
        docs = {p: r for p, r in files.items() if r.get("doc")}
        n["docs"] = len(docs)
        n["doc_bytes"] = sum(r["bytes"] for r in docs.values())
        n["images"] = len([p for p, r in files.items() if not r.get("doc") and (r["mime"].startswith("image/") or p.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico")))])
        n["other_files"] = len(files) - len(docs) - n["images"]
        n["files"] = len(files)
        fails = man["file_failures"]
        n["doc_fail"] = {k: v for k, v in fails.items() if DOC_EXT.search(urlsplit(v["url"]).path) and v["why"] != "other site"}
        n["doc_other"] = {k: v for k, v in fails.items() if DOC_EXT.search(urlsplit(v["url"]).path) and v["why"] == "other site"}
        n["img_fail"] = {k: v for k, v in fails.items() if k not in n["doc_fail"] and v["why"] != "other site" and re.search(r"\.(png|jpe?g|gif|svg|webp|ico)(\?|$)|/_next/image", v["url"], re.I)}
        n["css_fail"] = {k: v for k, v in fails.items() if k not in n["doc_fail"] and v["why"] != "other site" and re.search(r"\.(css)(\?|$)", v["url"], re.I)}
        n["docs_replaced"] = sum(1 for r in docs.values() if r["asked"] != r["ts"])
        return n

    # ---------------------------------------------------------------- the pages
    def about(self, n):
        S, c = self.S, self.cfg
        facts = FACTS[S.key](S, n)
        total_pages = sum(n["pages"].values())
        lines = []
        lines.append("<h1>About this archive</h1>")
        lines.append('<p class="lede">%s</p>' % e(facts["lede"]))
        lines.append("<h2>The project</h2><p>%s</p>" % facts["project"])
        lines.append("<h2>Where the material comes from</h2><p>Every page and file here is a copy that the <a href=\"https://web.archive.org/\">Wayback Machine</a> "
                     "saved from the live site while it was online. Nothing comes from anywhere else: no other archive, and nothing from the live web. "
                     "Each page names the capture it comes from and links to it.</p>")
        lines.append("<h2>Dates covered</h2><p>The copies used here were captured from %s to %s. %s</p>" % (day(n["copy_first"]), day(n["copy_last"]), facts["dates"]))
        lines.append("<h2>Which copy of each page you see</h2><p>Each page shows the newest good copy captured on or before January 19, 2025, the day before January 20, 2025. "
                     "%s %s "
                     "%s</p>" % (
                         "A good copy is a real page: not a forwarding page, an empty file, an error page or a copy cut short." if c.get("strict_pages") else
                         "A good copy is a real page: not a forwarding page, an empty file or USAID's notice.",
                         ("%s %s no good copy from that period, so %s earliest good copy, captured later, and say%s so." % (pl(n["first_after"], "page"), "has" if n["first_after"] == 1 else "have", "it shows its" if n["first_after"] == 1 else "they show their", "s" if n["first_after"] == 1 else ""))
                         if n["first_after"] else "Every page has a good copy from that period.",
                         ("For %s the Wayback Machine also holds a later copy whose text reads differently from the one shown%s; the notice at the top of such a page links to it." % (
                             pl(n["later_differs"], "page"), (", and for %s a later copy that reads the same" % pl(n["later_same"], "page")) if n["later_same"] else ""))
                         if n["later_differs"] else ("For %s the Wayback Machine holds a later copy that reads the same; the notice at the top of such a page links to it." % pl(n["later_same"], "page")) if n["later_same"] else ""))
        lines.append("<h2>What is in this archive</h2><ul>")
        for ed, cnt in n["pages"].items():
            lines.append("<li>%s pages%s.</li>" % ("{:,}".format(cnt), (": " + S.editions[ed]["label"]) if S.editions[ed]["label"] else ""))
        lines.append("<li>%s documents (%s), %s images, and %s style sheets, scripts, fonts and other files that the pages use.</li>" % (
            "{:,}".format(n["docs"]), size(n["doc_bytes"]), "{:,}".format(n["images"]), "{:,}".format(n["other_files"])))
        lines.append("</ul><p>The <a href=\"%s_archive/files/\">Files</a> page lists every page and document with its original address and its Wayback Machine copy. "
                     "Numbers are from the capture index read on %s and the copies fetched after it.</p>" % (S.base, c.get("index_date", INDEX_DATE)))
        other = ("<p>Pages here also link to %s on other websites; %s the Wayback Machine's copy of %s, which may or may not exist.</p>" % (
            pl(len(n["doc_other"]), "document"), "the link opens" if len(n["doc_other"]) == 1 else "those links open", "it" if len(n["doc_other"]) == 1 else "them")) if n["doc_other"] else ""
        df = n["doc_fail"]
        if c.get("strict_pages"):
            common = ("<li>%s that pages link to %s not held%s.</li>" % (pl(len(df), "document"), "is" if len(df) == 1 else "are", (" (%s)" % "; ".join("%s %s" % ("{:,}".format(cnt), w) for w, cnt in collections.Counter(v["why"] for v in df.values()).most_common())) if df else "")) if df else "<li>Every document that pages link to is held whole.</li>"
        else:
            common = ("<li>%s could not be held whole%s.</li>" % (pl(len(df), "document"), (" (%s)" % "; ".join("%d %s" % (c, w) for w, c in collections.Counter(v["why"] for v in df.values()).most_common())) if df else "")) if df else "<li>Every document was held whole.</li>"
        common += ("<li>%s and %s that pages ask for were never captured or could not be used; those pages show without them.</li>" % (pl(len(n["img_fail"]), "image"), pl(len(n["css_fail"]), "style sheet")))
        borrowed = sum(1 for r in S.man["pages"].values() if r.get("styles_from"))
        if borrowed:
            common += ("<li><b>Style sheets.</b> %s asked for style sheets that the Wayback Machine never captured. Each is shown with the site's own style sheets from the nearest date "
                       "that were captured, and its notice says so; its layout may differ a little from the original.</li>" % pl(borrowed, "page copy").replace("copys", "copies"))
        common += ('<li>Addresses that pages link to but that the Wayback Machine never saved are listed under "Not in this copy" on the <a href="%s_archive/files/#missing">Files</a> page.</li>' % S.base)
        if c.get("xml_menus"):
            common += ("<li><b>Menus, programs list and footer links.</b> The original site drew these in the visitor's browser from its own data files, using style "
                       "files that the Wayback Machine never saved. They are written into each page here from the data files as captured on February 16, 2013, "
                       "so their layout may differ a little from the original.</li>")
        lines.append("<h2>What is missing or cut short</h2><ul>%s%s</ul>%s" % (facts["missing"], common, other))
        lines.append("<h2>What changed in the last days</h2>%s" % facts["changes"])
        lines.append("<h2>How it was built</h2><p>A Python program reads the Wayback Machine's capture index for the site, picks and checks a copy of every page, document and "
                     "file, rewrites every link so it stays inside this rebuild (or points to the Wayback Machine's copy when we hold none), puts a notice on top of each "
                     "page, and builds a search index with Pagefind. %s Documents are checked to be whole: a PDF must end properly and must not be cut off at exactly 1 MiB; "
                     "when the newest copy fails, another capture of the same address is used.</p>" % facts["built"])
        lines.append("<h2>Made by Claude</h2><p><b>This site was made by Claude, an AI model made by Anthropic, working in Claude Code at the direction of Mark Graham "
                     "(Internet Archive).</b> Mark Graham decided what it should be and what it should cover; Claude did the research and wrote the code. "
                     "It is a Wayback Machine Labs experiment and is not affiliated with USAID.</p>")
        lines.append("<h2>Web archives are welcome</h2><p>Web archives are welcome to capture this site. If your crawler has trouble capturing it, contact "
                     "<a href=\"mailto:info@archive.org\">info@archive.org</a>.</p>")
        if A11Y and c.get("a11y", True):
            lines.append("<h2>Accessibility</h2><p>%s</p>" % A11Y)
        lines.append("<h2>Feedback</h2><p>Feedback? <a href=\"mailto:info@archive.org?subject=%s\">Email us</a>. This page was last updated %s.</p>" % (quote(c["title"]), e(UPDATED)))
        return self.frame("About this archive | %s" % c["title"], "".join(lines), "How %s was rebuilt from Wayback Machine copies, what it holds and what is missing." % c["name"], "about")

    def files(self, n):
        S, c = self.S, self.cfg
        man = S.man
        body = ['<h1>Files in this archive</h1><p>Every page and document in this copy, with the address it had on the live site and its Wayback Machine copy. '
                'Images, style sheets, scripts and fonts are on a <a href="%s_archive/files/other/">separate list</a>.</p>' % S.base]
        nav = []
        for ed_name, ed in S.editions.items():
            recs = sorted([r for r in man["pages"].values() if r["edition"] == ed_name], key=lambda r: r["url"].lower())
            nav.append('<a href="#pages-%s">Pages%s (%s)</a>' % (ed_name, (" of " + ed["label"]) if ed["label"] else "", "{:,}".format(len(recs))))
            rows = []
            for r in recs:
                rows.append('<tr><td><a href="%s">%s</a><div class="t">%s</div></td><td class="u">%s</td><td>%s</td><td><a href="%s">Wayback</a></td></tr>' % (
                    e(S.page_href(ed, r)), e(S.page_href(ed, r)[len(S.base):] or "(home page)"), e(r.get("title", "")[:140]), e(r["url"]), e(day(r["ts"])), e(S.wayback(r["url"], r["ts"]))))
            body.append('<h2 id="pages-%s">Pages%s <span class="t">%s</span></h2><div class="tw" role="region" aria-label="Pages%s" tabindex="0"><table><thead><tr><th>In this copy</th><th>Original address</th>'
                        '<th>Captured</th><th>Copy</th></tr></thead><tbody>%s</tbody></table></div>' % (ed_name, (": " + ed["label"]) if ed["label"] else "", "{:,}".format(len(recs)), (" of " + ed["label"]) if ed["label"] else "", "".join(rows)))
        docs = sorted([(p, r) for p, r in man["files"].items() if r.get("doc")], key=lambda x: x[1]["url"].lower())
        nav.append('<a href="#documents">Documents (%s)</a>' % "{:,}".format(len(docs)))
        rows = []
        for p, r in docs:
            note = "" if r["asked"] == r["ts"] else " (another capture was served)"
            rows.append('<tr><td><a href="%s%s">%s</a></td><td class="u">%s</td><td>%s%s</td><td class="n">%s</td><td><a href="%s">Wayback</a></td></tr>' % (
                S.base, e(p), e(os.path.basename(p)), e(r["url"]), e(day(r["ts"])), note, e(size(r["bytes"])), e(S.wayback(r["url"], r["ts"]))))
        body.append('<h2 id="documents">Documents <span class="t">%s</span></h2><div class="tw" role="region" aria-label="Documents" tabindex="0"><table><thead><tr><th>In this copy</th><th>Original address</th><th>Captured</th><th>Size</th><th>Copy</th></tr></thead>'
                    '<tbody>%s</tbody></table></div>' % ("{:,}".format(len(docs)), "".join(rows)))
        # not held
        rows = []
        self.nh = self.not_held(n)
        long_list = bool(c.get("strict_pages"))          # the larger sites: this list gets a page of its own and a file with every row
        for item in ([] if long_list else self.nh):
            rows.append('<tr><td class="u">%s</td><td>%s</td><td>%s</td><td><a href="%s">Wayback</a></td></tr>' % (e(item["url"]), e(item["why"]), item["count"], e(S.wayback(item["url"]))))
        nav.append('<a href="#missing">Not in this copy (%s)</a>' % "{:,}".format(len(self.nh)))
        if long_list:
            body.append('<h2 id="missing">Not in this copy <span class="t">%s</span></h2><p>Addresses that pages in this copy link to or use, for which the Wayback Machine has no good copy, '
                        'are on <a href="%s_archive/files/not-in-this-copy/">a list of their own</a>.</p>' % ("{:,}".format(len(self.nh)), S.base))
        else:
            body.append('<h2 id="missing">Not in this copy <span class="t">%s</span></h2><p>Addresses that pages in this copy link to or use, for which the Wayback Machine has no good copy. '
                    'In the pages they point to the Wayback Machine, which may or may not have something at that address. "Pages" is how many pages of this copy link to the address.</p>'
                    '<div class="tw" role="region" aria-label="Addresses not in this copy" tabindex="0"><table><thead><tr><th>Original address</th><th>Why not</th><th>Pages</th><th>Copy</th></tr></thead><tbody>%s</tbody></table></div>' % (
                        "{:,}".format(len(rows)), "".join(rows)))
        body.insert(1, '<p>%s</p>' % " &middot; ".join(nav))
        return self.frame("Files in this archive | %s" % c["title"], "".join(body), "Every page and document in the rebuilt %s, with original addresses and Wayback Machine copies." % c["name"], "files", wide=True)

    def not_in_copy(self):
        """the larger sites: the addresses not held, the most linked first, and all of them in a file to download"""
        S, c = self.S, self.cfg
        top = self.nh[:2000]
        rows = "".join('<tr><td class="u">%s</td><td>%s</td><td>%s</td><td><a href="%s">Wayback</a></td></tr>' % (e(i["url"]), e(i["why"]), i["count"], e(S.wayback(i["url"]))) for i in top)
        body = ('<h1>Not in this copy</h1><p>Addresses that pages in this copy link to or use, for which the Wayback Machine has no good copy: %s in all. In the pages they point to the Wayback Machine, '
                'which may or may not have something at that address. "Pages" is how many pages of this copy link to the address. Many are filtered lists and search results, which the site made for each visitor.</p>'
                '<p>%s <a href="%s_archive/files/not-in-this-copy/all.tsv">Download the whole list</a> (tab-separated text). <a href="%s_archive/files/">Back to the list of files</a>.</p>'
                '<div class="tw" role="region" aria-label="Addresses not in this copy" tabindex="0"><table><thead><tr><th>Original address</th><th>Why not</th><th>Pages</th><th>Copy</th></tr></thead><tbody>%s</tbody></table></div>') % (
                    "{:,}".format(len(self.nh)), ("This page shows the %s linked from the most pages." % "{:,}".format(len(top))) if len(self.nh) > len(top) else "", S.base, S.base, rows)
        tsv = "original address\twhy not\tpages linking to it\n" + "".join("%s\t%s\t%d\n" % (i["url"].replace("\t", " "), i["why"], i["count"]) for i in self.nh)
        return self.frame("Not in this copy | %s" % c["title"], body, "Addresses the rebuilt %s links to that the Wayback Machine has no good copy of." % c["name"], "files", wide=True), tsv

    def not_held(self, n):
        S = self.S
        out = []
        idx_rows = self.captured_norms()
        for nn, m in S.missing.items():
            why = "captured, but never as a good page" if nn in idx_rows else "never captured"
            out.append(dict(url=m["url"], why=why, count=len({p for p in m["pages"] if p})))
        for k, v in n["doc_fail"].items():
            out.append(dict(url=v["url"], why="document: " + v["why"], count=0))
        for k, v in n["img_fail"].items():
            pass
        out.sort(key=lambda x: (-x["count"], x["url"]))
        return out

    def captured_norms(self):
        if self.idx is None:
            self.idx = set()
            for f in self.cfg["index"]:
                for line in open(os.path.join(DATA, "index", f)):
                    p = line.rstrip("\n").split("\t")
                    if len(p) >= 7 and p[4] == "200":
                        self.idx.add(norm(p[2]))
        return self.idx

    def other_files(self):
        S, c = self.S, self.cfg
        groups = collections.OrderedDict([("Images", []), ("Style sheets", []), ("Scripts", []), ("Fonts", []), ("Other", [])])
        for p, r in sorted(S.man["files"].items()):
            if r.get("doc"):
                continue
            lp = p.lower()
            g = ("Images" if r["mime"].startswith("image/") or lp.endswith((".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico")) else "Style sheets" if lp.endswith(".css") else
                 "Scripts" if lp.endswith(".js") else "Fonts" if lp.endswith((".woff", ".woff2", ".ttf", ".eot", ".otf")) else "Other")
            groups[g].append((p, r))
        body = ['<h1>Images, style sheets, scripts and fonts</h1><p>The files the pages of this copy use. <a href="%s_archive/files/">Back to the main list of files</a>.</p>' % S.base]
        for g, items in groups.items():
            if not items:
                continue
            rows = "".join('<tr><td><a href="%s%s">%s</a></td><td class="u">%s</td><td>%s</td></tr>' % (S.base, e(p), e(p), e(r["url"]), e(day(r["ts"]))) for p, r in items)
            body.append('<h2>%s <span class="t">%s</span></h2><div class="tw" role="region" aria-label="%s" tabindex="0"><table><thead><tr><th>In this copy</th><th>Original address</th><th>Captured</th></tr></thead><tbody>%s</tbody></table></div>' % (g, "{:,}".format(len(items)), g, rows))
        return self.frame("Images, style sheets, scripts and fonts | %s" % c["title"], "".join(body), "The images, style sheets, scripts and fonts of the rebuilt %s." % c["name"], "files", wide=True)

    def search(self, n):
        S, c = self.S, self.cfg
        body = ('<h1>Search this archive</h1><p>Search the text of the %s pages of this copy of %s.</p><div id="search"></div>'
                '<link href="%spagefind/pagefind-ui.css" rel="stylesheet"><script src="%spagefind/pagefind-ui.js"></script>'
                '<div id="search-status" class="sr" role="status" aria-live="polite"></div>'
                '<script>window.addEventListener("DOMContentLoaded",function(){var ui=new PagefindUI({element:"#search",showSubResults:true,showImages:false});'
                'var inp=document.querySelector("#search input");if(inp){inp.id="search-input";var f=inp.closest("form")||inp.parentNode;var l=document.createElement("label");l.htmlFor="search-input";l.textContent="Search the text of this archive";f.parentNode.insertBefore(l,f);}'
                'var st=document.getElementById("search-status");new MutationObserver(function(){var m=document.querySelector("#search .pagefind-ui__message");st.textContent=m?m.textContent:"";}).observe(document.getElementById("search"),{childList:true,subtree:true,characterData:true});'
                'var q=new URLSearchParams(location.search).get("q");if(q)ui.triggerSearch(q);});</script>') % ("{:,}".format(sum(n["pages"].values())), e(c["name"]), S.base, S.base)
        return self.frame("Search | %s" % c["title"], body, "Search the text of the rebuilt %s." % c["name"], "search")

    def sitemap_html(self):
        S, c = self.S, self.cfg
        body = ["<h1>Sitemap</h1><p>Every page in this copy.</p>"]
        for ed_name, ed in S.editions.items():
            recs = sorted([r for r in S.man["pages"].values() if r["edition"] == ed_name], key=lambda r: S.page_href(ed, r))
            body.append("<h2>Pages%s</h2><ul class=\"cols\">%s</ul>" % ((": " + ed["label"]) if ed["label"] else "", "".join(
                '<li><a href="%s">%s</a></li>' % (e(S.page_href(ed, r)), e((r.get("title") or r["key"])[:90])) for r in recs)))
        return self.frame("Sitemap | %s" % c["title"], "".join(body), "Every page of the rebuilt %s." % c["name"], "")

    def notfound(self):
        S, c = self.S, self.cfg
        body = ('<h1>This address is not in this copy</h1><p>This rebuild holds only what the Wayback Machine saved from %s. Try the <a href="%s">home page</a>, '
                'the <a href="%s_archive/search/">search</a> or the <a href="%s_archive/files/">list of files</a>.</p>') % (e(c["name"]), S.base, S.base, S.base)
        return self.frame("Not in this copy | %s" % c["title"], body, "This address is not in the rebuilt %s." % c["name"], "")


def pl(n, word):
    """'1 page', '3 pages'"""
    return "%s %s%s" % ("{:,}".format(n), word, "" if n == 1 else "s")


def size(b):
    return ("%.1f GB" % (b / 1e9)) if b >= 1e9 else ("%.1f MB" % (b / 1e6)) if b >= 1e6 else ("%d KB" % round(b / 1e3)) if b >= 1e3 else "%d bytes" % b


# ------------------------------------------------------------------ what is specific to each site (observed in the captures)
def f_prosperafrica(S, n):
    df = n["doc_fail"]
    cut1 = [v for v in df.values() if v["why"].startswith("cut off")]
    return dict(
        lede="A rebuilt copy of prosperafrica.gov, the website of Prosper Africa, made from copies the Wayback Machine saved.",
        project="prosperafrica.gov described itself as \"a U.S. Government initiative that connects U.S. and African businesses with new buyers, suppliers, and investment opportunities\" "
                "(home page copy of January 31, 2025). It was a WordPress site with news, events, resources, a blog, services and a toolkit. This rebuild keeps those pages readable "
                "after the site went offline. It is not the live site and USAID did not make it.",
        dates="The home page was last captured in full on January 31, 2025, 08:35 UTC. From February 1, 2025, 01:52 UTC the Wayback Machine's captures of the home page show a notice from USAID: "
              "\"In order to be consistent with the President's Executive Orders, this website is currently undergoing maintenance as we expeditiously and thoroughly review all of the content.\" "
              "The notice was last captured on June 23, 2025.",
        missing="<li>French: the site had French pages, but the Wayback Machine saved only the French home page (2022) and one French blog post; its other French pages were saved as empty files.</li>",
        changes="<p>The copies from January 20, 2025 on read the same as the earlier ones except the home page. Through January 21, 2025, 03:06 UTC its text said \"Prosper Africa brings together services from across the U.S. Government "
                "to help companies and investors do business in U.S. and African markets\", with \"1852 deals\" and \"$86 billion\". From January 22, 2025, 03:30 UTC it showed \"2688 deals\" and \"$130.8 billion\", "
                "and from January 25, 2025, 07:02 UTC it said \"Launched by the Trump administration in 2019, Prosper Africa is a Presidential-level national security initiative…\". "
                "These are observations of the captured text; the captures do not say who made the changes or why.</p>",
        built="The site ran on WordPress; its pages are kept as captured, with scripts that came from the site itself and nothing from outside.")


def f_childreninadversity(S, n):
    df = n["doc_fail"]
    return dict(
        lede="A rebuilt copy of childreninadversity.gov, made from copies the Wayback Machine saved. Two different websites used this address.",
        project="childreninadversity.gov was the U.S. Government's site for its international assistance to children in adversity. The Wayback Machine captured two different sites at this address. "
                "The older one, captured from 2014 to March 2021, was titled \"Children in Adversity\" and carried the strategy, the earlier action plan, Public Law 109-95, annual reports and news; "
                "its About page names it \"Advancing Protection and Care for Children in Adversity: A U.S. Government Strategy for International Assistance\". "
                "The newer one, captured from November 2021, was a WordPress site whose home page says \"APCCA guides a whole of government approach to investing in the development, care, dignity, and safety of the world's most-vulnerable children and their families\". "
                "This rebuild shows the newer site as its main pages and the older site as a separate, labelled earlier edition under <a href=\"%s2014-2021/\">2014-2021</a>." % S.base,
        dates="The older site was captured from May 2014 to March 2021, the newer from November 2021 to January 2025. No home page was captured between March 18 and November 23, 2021, so the day one site replaced the other is not known. "
              "The newer site's home page was last captured in full on January 29, 2025, 23:21 UTC; from February 1, 2025, 01:09 UTC the home page captures show a USAID notice that the site is undergoing maintenance, last captured on July 8, 2025.",
        missing="<li>Calendar views and list pages of the newer site, and a few old news items, were captured only as redirects or errors.</li>"
                "<li>Pages of the older edition may look slightly different, because some of its style sheets were never captured.</li>",
        changes="<p>Only the home page has a copy from January 20, 2025 or later. Between the captures of January 17, 2025, 22:23 UTC and January 29, 2025, 07:22 UTC (the page's own modified stamp reads January 22, 2025, 11:33 Eastern), "
                "a list of seven statistics (it began \"Each year, an estimated 5.4 million children globally die before their fifth birthday\") and two closing sentences were removed, "
                "and \"The U.S. Government will…\" became \"The U.S. government will…\" in eight sentences. These are observations of the captured text; the captures do not say who made the changes or why.</p>",
        built="The older site was built with Sitefinity and the newer with WordPress; both are kept as captured, with scripts that came from the sites themselves and nothing from outside.")


def f_workwithusaid(S, n):
    df = n["doc_fail"]
    return dict(
        lede="A rebuilt copy of workwithusaid.gov, made from copies the Wayback Machine saved. It was a web application, so some of what it did could not be saved.",
        project="WorkwithUSAID.gov described itself as \"a free resource hub that provides the knowledge and networks for organizations of all kinds to navigate how to partner with USAID\" (home page copy of February 3, 2025). "
                "It offered a partnership checklist, a pre-engagement assessment, a resource library, a blog, frequently asked questions, a partner directory, events and funding pages, in English, French, Spanish, Arabic and Portuguese. "
                "Before November 2023 the same site was at workwithusaid.org; its copies from that period are kept as a separate, labelled <a href=\"%searlier-address/\">earlier address</a>." % S.base,
        dates="The site's pages were captured on workwithusaid.gov from November 2023 to February 3, 2025 (before that, the .gov name showed only a placeholder page), and on workwithusaid.org from December 2020 to October 2023. "
              "The last capture of a page on workwithusaid.gov is from February 3, 2025, 12:12 UTC; the Wayback Machine holds no notice or error page from the site after that.",
        missing="<li><b>The partner directory list.</b> The directory was a searchable list of organizations with a profile page each. The Wayback Machine saved %s but never the list: none of its 64 good captures of the listing page "
                "contains a single entry, because the browser filled the list in from a data service that was not saved. The size of the directory cannot be told from the captures, and the profile pages saved are only those that crawlers reached through links. "
                "The list page <a href=\"%s_archive/directory/\">in this archive</a> is built by us from the profiles that were saved.</li>"
                "<li><b>Other lists and tools.</b> The full blog, resource library and event lists, the funding feed, sub-opportunities, search, sign-in, registration, \"my submissions\" and the results of the pre-engagement assessment ran through the same service. They do not work here. "
                "Lists we build from the pages that were saved are labelled as ours.</li>" % (
                    pl(len([r for r in S.man["pages"].values() if r["edition"] == "main" and ("/partner-directory/" in r["key"])]), "profile page"), S.base),
        changes="<p>The \"Find Funding\" menu (Funding Essentials, Funding Feed, Sub-Opportunities, USAID Business Forecast) is on the home page in every capture through January 22, 2025, 18:17 UTC, and in none from January 31, 2025, 20:56 UTC on. "
                "The Funding Essentials, Funding Feed and Sub-Opportunities pages answered normally on January 23, 2025 and with a temporary redirect from January 31, 2025. "
                "The home page of January 11, 2025 listed the event \"Navigating a New Administration: What Your Organization Needs to Know\" (January 15, 2025) and the blog post \"January 2025 USAID Funding Opportunities: Mark Your Calendars\"; "
                "the home page of February 3, 2025 lists neither. These are observations of the captured text; the captures do not say who made the changes or why.</p>",
        built="The site was a Next.js application whose pages arrived finished but whose lists and forms were filled in by the browser from a data service. Here the site's scripts are removed, because the service they call no longer exists, "
              "so menus, filters, sign-in and forms do not work. The frequently asked questions page is written out from the 614 questions and answers saved inside the January 31, 2025 capture of that page.")


def f_from_config(S, n):
    """the sites added in December 2026 keep what was observed about them in facts.py"""
    from .facts import FACTS as F
    return F[S.key](S, n)


FACTS = collections.defaultdict(lambda: f_from_config, {"prosperafrica": f_prosperafrica, "childreninadversity": f_childreninadversity, "workwithusaid": f_workwithusaid})


def generate(S, nxt):
    P = Pages(S)
    n = P.numbers()
    a = os.path.join(nxt, "_archive")
    shutil.copyfile(os.path.join(HERE, "static", "internet-archive.png"), os.path.join(os.makedirs(a, exist_ok=True) or a, "internet-archive.png"))
    write(os.path.join(a, "about", "index.html"), P.about(n))
    write(os.path.join(a, "files", "index.html"), P.files(n))
    write(os.path.join(a, "files", "other", "index.html"), P.other_files())
    more_urls = []
    if S.cfg.get("strict_pages"):
        page, tsv = P.not_in_copy()
        write(os.path.join(a, "files", "not-in-this-copy", "index.html"), page)
        write(os.path.join(a, "files", "not-in-this-copy", "all.tsv"), tsv)
        more_urls.append(S.base + "_archive/files/not-in-this-copy/")
    write(os.path.join(a, "search", "index.html"), P.search(n))
    write(os.path.join(a, "sitemap", "index.html"), P.sitemap_html())
    write(os.path.join(nxt, "404.html"), P.notfound())
    hook = EXTRA.get(S.key)
    extra_urls = []
    if hook:
        extra_urls = hook(S, P, nxt) or []
    urls = [S.base, S.base + "_archive/about/", S.base + "_archive/files/", S.base + "_archive/files/other/", S.base + "_archive/search/", S.base + "_archive/sitemap/"] + extra_urls + more_urls
    for ed_name, ed in S.editions.items():
        for r in S.man["pages"].values():
            if r["edition"] == ed_name:
                urls.append(S.page_href(ed, r))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in sorted(set(urls)):
        xml.append("<url><loc>%s%s</loc></url>" % (PUBLIC_HOST, quote(u, safe="/:@+~-._")))
    xml.append("</urlset>\n")
    write(os.path.join(nxt, "sitemap.xml"), "\n".join(xml))
    print("generated pages; not in this copy:", len(P.not_held(n)), "| held pages:", sum(n["pages"].values()), "| files:", n["files"], "| documents:", n["docs"])


EXTRA = {}


from . import wwu as _wwu  # noqa: E402  (registers the extra pages of workwithusaid.gov)
_wwu.register()
