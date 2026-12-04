"""Build the static site for one rebuild from the copies tsr.fetch kept.

    python -m tsr.build <site>

Reads data/<site>/manifest.json and raw/; writes public (or $TSR_PUBLIC) as the whole site, then makes its search index
with Pagefind. Needs TSR_BASE (default /<site>/) to be the path the site is served under.
"""
import collections, hashlib, html, json, os, re, shutil, subprocess, sys, time
from urllib.parse import quote, urljoin, urlsplit
from bs4 import BeautifulSoup
from . import rebuilt_strip
from .core import DATA, HERE, TARGET, day, host_of, load_index, norm, utc
from .sites import SITES

WB = "https://web.archive.org/web/{ts}/{url}"
PUBLIC_HOST = "https://wayback-labs.sf.archive.org"
DROP_SCRIPTS = re.compile(r"googletagmanager|google-analytics|gtag\(|dap\.digitalgov|Universal-Federated-Analytics|siteimproveanalytics|go-mpulse|BOOMR|"
                          r"facebook\.net|fbq\(|hotjar|clarity\.ms|linkedin\.com/px|platform\.twitter|translate\.google|googleapis\.com/maps|recaptcha|"
                          r"addthis|sharethis|doubleclick", re.I)
DROP_LINK_REL = {"canonical", "shortlink", "alternate", "editURI", "wlwmanifest", "prev", "next", "dns-prefetch", "preconnect", "pingback", "https://api.w.org/", "profile"}
CSSURL = re.compile(r"""url\(\s*['"]?([^'")]+?)['"]?\s*\)""")
CSSIMPORT = re.compile(r"""(@import\s+)(['"])([^'"]+)\2""")
A11Y = ("The pages we wrote (About, Files, Search, Sitemap and the lists built by us) meet WCAG 2.2 Level AA accessibility, checked December 3, 2026 by automated tests and manual review. "
        "Pages copied from the Wayback Machine are archived copies of the original sites and were not edited for accessibility.")   # re-date after each passing re-run
UPDATED = time.strftime("%B ") + str(time.localtime().tm_mday) + time.strftime(", %Y, %H:%M ") + time.strftime("%Z")


def e(s):
    return html.escape(str(s), quote=True)


CSS = """
#tsr-banner,#tsr-banner *,#tsr-foot,#tsr-foot *{all:revert;box-sizing:border-box}
#tsr-banner{display:block;background:#1d1f24;color:#eceef2;font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;padding:10px 16px}
#tsr-banner .in,#tsr-foot .in{max-width:1180px;margin:0 auto}
#tsr-banner p{margin:0 0 6px;color:#eceef2}
#tsr-banner b{color:#fff}
#tsr-banner a,#tsr-foot a{color:#9cc2ff;text-decoration:underline}
#tsr-banner .nav{margin:0;display:flex;flex-wrap:wrap;gap:4px 16px}
#tsr-banner a:focus-visible,#tsr-foot a:focus-visible{outline:3px solid #fff;outline-offset:2px}
#tsr-foot{display:block;background:#1d1f24;color:#eceef2;font:14px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;padding:14px 16px;margin-top:24px;clear:both}
#tsr-foot .in{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center}
#tsr-foot p{margin:0;color:#eceef2}
#tsr-foot img{width:34px;height:34px;display:block}
"""


def css_tag():
    return '<style id="tsr-css">' + CSS.replace("\n", "") + "</style>"


class Site:
    def __init__(self, key):
        self.cfg = SITES[key]
        self.key = key
        self.base = os.environ.get("TSR_BASE", "/%s/" % key)
        self.public = os.environ.get("TSR_PUBLIC") or os.path.join(DATA, key, "public")
        self.dir = os.path.join(DATA, key)
        self.man = json.load(open(os.path.join(self.dir, "manifest.json")))
        self.refs = self.man["refs"]
        self.editions = {ed["name"]: ed for ed in self.cfg["editions"]}
        self.cut = max(ed["cut"] for ed in self.cfg["editions"])
        self.family = tuple(self.cfg["own_hosts"])
        self.held = collections.defaultdict(dict)          # edition -> norm address -> page record
        for rec in self.man["pages"].values():
            self.held[rec["edition"]][norm(rec["url"])] = rec
        self.missing = {}                                  # norm address -> dict(url, from=set of pages)
        self.idx_norm = None

    # ---------------------------------------------------------------- addresses
    def is_own(self, host):
        return any(host == d or host.endswith("." + d) for d in self.family)

    def wayback(self, url, ts=None):
        return WB.format(ts=ts or self.cut, url=url)

    def page_href(self, ed, rec):
        p = rec["path"]
        if p.endswith("index.html"):
            p = p[: -len("index.html")]
        return self.base + ed["prefix"] + p

    def lookup_page(self, ed, n):
        for order in ([ed["name"]] + [x for x in self.editions if x != ed["name"] and self.editions[x]["hosts"] == ed["hosts"]]):
            rec = self.held[order].get(n)
            if rec is None and "?" in n:
                rec = self.held[order].get(n.split("?")[0])
            if rec is not None:
                return self.editions[order], rec
        return None, None

    def rewrite(self, u, base_url, ed, page_key=None):
        u = (u or "").strip()
        if not u or u.startswith(("#", "mailto:", "tel:", "javascript:", "data:", "sms:")):
            return u
        full = urljoin(base_url, u)
        frag = ("#" + full.split("#", 1)[1]) if "#" in full else ""
        full = full.split("#")[0]
        sp = urlsplit(full)
        if sp.scheme not in ("http", "https"):
            return u
        n = norm(full)
        h = host_of(full)
        p = self.refs.get(n)
        if p:
            return self.base + p + frag
        if not self.is_own(h):
            return self.wayback(full) + frag
        if re.search(r"[?&]s=", sp.query):
            return self.base + "_archive/search/"
        ed2, rec = self.lookup_page(ed, n)
        if rec is not None:
            return self.page_href(ed2, rec) + frag
        if n in self.refs:                       # an image, style sheet or document we looked for and do not hold
            return self.wayback(full) + frag
        self.missing.setdefault(n, dict(url=full, pages=set()))["pages"].add(page_key or "")
        return self.wayback(full) + frag

    # ---------------------------------------------------------------- one captured page
    def banner(self, ed, rec):
        c = self.cfg
        nm = e(c["name"])
        parts = ["<p><b>Archived copy, read-only.</b> %s was %s. %s</p>" % (nm, e(c["what"]), e(self.ended_text()))]
        sent = ["This page is the copy captured %s" % e(utc(rec["ts"]))]
        if ed["label"]:
            sent.append("from %s" % e(ed["label"]))
        if rec.get("first_after"):
            sent.append("(no earlier good copy of this page exists, so this is the earliest, captured after January 19, 2025)")
        elif ed["cut"] > TARGET:
            sent.append("(the newest good copy captured on or before January 19, 2025)")
        parts.append("<p>%s.</p>" % " ".join(sent))
        lc = rec.get("later")
        if lc:
            parts.append('<p>A later copy captured %s %s; <a href="%s">view that copy in the Wayback Machine</a>.</p>' % (
                e(utc(lc["ts"])), "reads differently" if lc["differs"] else "reads the same", e(self.wayback(rec["url"], lc["ts"]))))
        from .wwu import page_note
        extra = page_note(self, ed, rec)
        if extra:
            parts.append("<p>%s</p>" % extra)
        parts.append('<p class="nav"><a href="%s">View this copy in the Wayback Machine</a> <a href="%s_archive/about/">About this archive</a> '
                     '<a href="%s_archive/files/">Files in this archive</a> <a href="%s_archive/search/">Search</a>%s</p>' % (
                         e(self.wayback(rec["url"], rec["ts"])), self.base, self.base, self.base,
                         self.edition_links(ed)))
        return '<div id="tsr-banner" data-pagefind-ignore><div class="in">%s</div></div>' % "".join(parts)

    def edition_links(self, ed):
        """links between the editions of a site that has more than one"""
        out = ""
        for name, other in self.editions.items():
            if name == ed["name"]:
                continue
            home = [r for r in self.man["pages"].values() if r["edition"] == name and r["path"] == "index.html"]
            if home:
                out += ' <a href="%s">%s</a>' % (self.base + other["prefix"], "Main site" if name == "main" else "Earlier edition" if self.key == "childreninadversity" else "Earlier address (workwithusaid.org)")
        return out

    def footer(self):
        return ('<footer id="tsr-foot" data-pagefind-ignore><div class="in"><a href="https://archive.org/"><img src="%s_archive/internet-archive.png" alt="Internet Archive"></a>'
                '<p>A Wayback Machine Labs experiment, Internet Archive.</p>'
                '<p>Feedback? <a href="mailto:info@archive.org?subject=%s">Email us</a></p>'
                '<p><a href="%s_archive/about/">About this archive</a> &middot; <a href="%s_archive/files/">Files</a> &middot; <a href="%s_archive/search/">Search</a> &middot; <a href="%s_archive/sitemap/">Sitemap</a></p>'
                '<p>Updated %s.</p></div></footer>') % (self.base, quote(self.cfg["title"]), self.base, self.base, self.base, self.base, e(UPDATED))

    def ended_text(self):
        ts, what = self.cfg["ended"]
        if self.key == "workwithusaid":
            return "The Wayback Machine's last capture of a page on this site is from %s; it holds no notice or error page after that." % utc("20250203121256")
        return "From %s the Wayback Machine holds, at this site's home page, only a notice from USAID saying the site is undergoing maintenance." % utc(ts)

    def rewrite_page(self, rec, ed):
        src = os.path.join(self.dir, "raw", "pages", ed["name"], rec["path"])
        soup = BeautifulSoup(open(src, "rb").read(), "html.parser")
        url = rec["url"]
        pk = ed["name"] + "|" + rec["key"]
        for t in soup.find_all("base"):
            t.decompose()
        for t in soup.find_all("meta"):
            if t.get("charset") or (t.get("http-equiv") or "").lower() in ("content-type", "refresh"):
                t.decompose()
        for t in soup.find_all("link"):
            rel = t.get("rel") or []
            if any(r in DROP_LINK_REL for r in rel) or DROP_SCRIPTS.search(t.get("href") or ""):
                t.decompose()
        for s in soup.find_all("script"):
            if self.cfg["scripts"] == "none":
                s.decompose()
                continue
            sr = s.get("src")
            if sr:
                n = norm(urljoin(url, sr))
                if DROP_SCRIPTS.search(sr) or not self.refs.get(n):
                    s.decompose()
            elif DROP_SCRIPTS.search(s.get_text()) or s.get("type") == "application/ld+json":
                s.decompose()
        for t in soup.find_all("noscript"):
            if t.find("iframe") or DROP_SCRIPTS.search(str(t)):
                t.decompose()
        for t in soup.find_all("iframe"):
            if urlsplit(urljoin(url, t.get("src") or "")).scheme in ("http", "https"):
                a = soup.new_tag("a", href=self.rewrite(t["src"], url, ed, pk))
                a.string = "Open the embedded content (%s)" % (t.get("title") or "frame")
                t.replace_with(a)
        for t in soup.find_all(True):
            for a in ("href", "src", "data-src", "data-lazy-src", "data-original", "poster", "action", "data-bg", "data-bg-url"):
                if t.get(a):
                    t[a] = self.rewrite(t[a], url, ed, pk)
            for a in ("srcset", "data-srcset"):
                if t.get(a):
                    parts = []
                    for part in t[a].split(","):
                        bits = part.strip().split()
                        if bits:
                            parts.append(" ".join([self.rewrite(bits[0], url, ed, pk)] + bits[1:]))
                    t[a] = ", ".join(parts)
            if t.get("style"):
                t["style"] = CSSURL.sub(lambda m: "url(%s)" % self.rewrite(m.group(1), url, ed, pk), t["style"])
        for st in soup.find_all("style"):
            if st.string:
                st.string = CSSURL.sub(lambda m: "url(%s)" % self.rewrite(m.group(1), url, ed, pk), st.string)
        for form in soup.find_all("form"):
            if form.find("input", attrs={"name": "s"}):
                form["action"] = self.base + "_archive/search/"
                form["method"] = "get"
                for i in form.find_all("input", attrs={"name": "s"}):
                    i["name"] = "q"
            else:
                form["action"] = ""
                form["method"] = "get"
        main = soup.find("main") or soup.find(id="content") or soup.find(id="main") or soup.find(attrs={"role": "main"})
        if main is not None:
            main["data-pagefind-body"] = ""
        elif soup.body:
            soup.body["data-pagefind-body"] = ""
        if soup.head is None:
            soup.html.insert(0, soup.new_tag("head")) if soup.html else None
        if soup.head is not None:
            soup.head.insert(0, BeautifulSoup('<meta charset="utf-8">', "html.parser"))
            soup.head.append(BeautifulSoup(rebuilt_strip.css_tag() + css_tag(), "html.parser"))
        if soup.body:
            soup.body.insert(0, BeautifulSoup(self.banner(ed, rec), "html.parser"))
            soup.body.insert(0, BeautifulSoup(rebuilt_strip.html(self.key), "html.parser"))
            soup.body.append(BeautifulSoup(self.footer(), "html.parser"))
        out = str(soup)
        pat = re.compile(r"(https?://web\.archive\.org/web/\d+[a-z_]*/)?(https?:(?:\\?/){2}(?:[\w-]+\.)?(?:%s)(?:[^\s\"'()<>\\]|\\/)*)" % "|".join(re.escape(d) for d in self.family), re.I)

        def fix(m):
            if m.group(1):
                return m.group(0)
            u2 = m.group(2)
            esc = "\\/" in u2
            r = self.rewrite(html.unescape(u2.replace("\\/", "/")), url, ed, pk)
            return r.replace("/", "\\/") if esc else r
        return pat.sub(fix, out), soup


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main(key):
    S = Site(key)
    nxt = S.public + ".next"
    shutil.rmtree(nxt, ignore_errors=True)
    os.makedirs(nxt)
    n_pages = 0
    titles = {}
    for pk, rec in sorted(S.man["pages"].items()):
        ed = S.editions[rec["edition"]]
        out, soup = S.rewrite_page(rec, ed)
        write(os.path.join(nxt, ed["prefix"] + rec["path"]), out)
        rec["title"] = (soup.title.get_text().strip() if soup.title else "") or rec["key"]
        n_pages += 1
    for p, rec in S.man["files"].items():
        dst = os.path.join(nxt, p)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        src = os.path.join(S.dir, "raw", "files", p)
        if p.endswith(".css"):
            css = open(src, encoding="utf-8", errors="replace").read()
            css = CSSURL.sub(lambda m: "url(%s)" % S.rewrite(m.group(1), rec["url"], S.editions["main"]), css)
            css = CSSIMPORT.sub(lambda m: "%s%s%s%s" % (m.group(1), m.group(2), S.rewrite(m.group(3), rec["url"], S.editions["main"]), m.group(2)), css)
            write(dst, css)
        else:
            shutil.copyfile(src, dst)
    json.dump(S.man, open(os.path.join(S.dir, "manifest.json"), "w"))
    from .pages import generate
    generate(S, nxt)
    subprocess.run([sys.executable, "-m", "pagefind", "--site", nxt, "--exclude-selectors", "#tsr-banner", "--exclude-selectors", "#tsr-foot",
                    "--exclude-selectors", "#ur-strip", "--force-language", "en"], check=True)
    if os.path.exists(S.public):
        shutil.rmtree(S.public + ".old", ignore_errors=True)
        os.rename(S.public, S.public + ".old")
    os.rename(nxt, S.public)
    shutil.rmtree(S.public + ".old", ignore_errors=True)
    print("built", n_pages, "pages,", len(S.man["files"]), "files ->", S.public)


if __name__ == "__main__":
    main(sys.argv[1])
