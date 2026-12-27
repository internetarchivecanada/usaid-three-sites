"""Build the static site for one rebuild from the copies tsr.fetch kept.

    python -m tsr.build <site>

Reads data/<site>/manifest.json and raw/; writes public (or $TSR_PUBLIC) as the whole site, then makes its search index
with Pagefind. Needs TSR_BASE (default /<site>/) to be the path the site is served under.
"""
import codecs, collections, hashlib, html, json, os, re, shutil, subprocess, sys, time
from urllib.parse import parse_qsl, quote, urlsplit
from urllib.parse import urljoin as _urljoin


def urljoin(base, u, *a, **k):
    try:
        return _urljoin(base, u, *a, **k)
    except ValueError:
        return ""
from bs4 import BeautifulSoup, Doctype
from bs4.dammit import EncodingDetector
from . import a11y, rebuilt_strip, xmlmenus
from .core import DATA, HERE, TARGET, css_sub, day, host_of, load_index, norm, strip_sess, utc
from .sites import SITES

WB = "https://web.archive.org/web/{ts}/{url}"
PUBLIC_HOST = "https://wayback-labs.sf.archive.org"
DROP_SCRIPTS = re.compile(r"googletagmanager|google-analytics|gtag\(|dap\.digitalgov|Universal-Federated-Analytics|siteimproveanalytics|go-mpulse|BOOMR|"
                          r"facebook\.net|fbq\(|hotjar|clarity\.ms|linkedin\.com/px|platform\.twitter|translate\.google|googleapis\.com/maps|recaptcha|"
                          r"addthis|sharethis|doubleclick", re.I)
DROP_LINK_REL = {"canonical", "shortlink", "alternate", "editURI", "wlwmanifest", "prev", "next", "dns-prefetch", "preconnect", "pingback", "https://api.w.org/", "profile"}
# The five sites added in December 2026 kept visitor counting, sharing, cookie-notice and newsletter pop-up scripts among their
# own files (Drupal's google_tag module, for one, which then fetches a dozen outside scripts). None of them belongs in an
# archive copy: they are left out, and the policy below stops a page from fetching anything from any other company.
DROP_MORE = re.compile(r"google_tag|googletagmanager|/gtm[.\-]|/gtag[.\-]|gdpr_compliance|eu_cookie_compliance|cookie-?(consent|notice|law|bar|banner)|crazyegg|chimpstatic|"
                       r"mailchimp|mc4wp|gtranslate|matomo|piwik|addtoany|add-to-any|shareaholic|disqus|cdn-cgi/|monsterinsights|google-site-kit|pubdlcnt|statcounter|"
                       r"newrelic|nr-data|hs-scripts|hubspot|siteimprove|silktide|userway|pardot|bugherd|crisp\\.chat|/extlink/|/statistics/", re.I)   # extlink: Drupal's "this link leaves the site" icons
DROP_MORE_INLINE = re.compile(r"crazyegg|chimpstatic|list-manage\.com|gtranslate|_paq\.push|shareaholic|a2a_config|NREUM|newrelic|_hsq|hbspt|GoogleAnalyticsObject|dataLayer\.push", re.I)
CSP = ("default-src 'self' data: blob: https://web.archive.org; script-src 'self' 'unsafe-inline' 'unsafe-eval' https://apollo.archive.org; "
       "style-src 'self' 'unsafe-inline' https://web.archive.org; img-src 'self' data: blob: https://web.archive.org https://apollo.archive.org; "
       "media-src 'self' data: blob: https://web.archive.org; font-src 'self' data:; connect-src 'self' https://apollo.archive.org; "
       "frame-src 'self' https://web.archive.org; worker-src 'self' blob:; form-action 'self'; base-uri 'self'")
LINKTAG = re.compile(rb"<link\b[^>]*>", re.I)
AGGR = re.compile(r"/files/css/css_[^/]+\.css$", re.I)        # Drupal's combined style sheets
TRACKING = re.compile(r"^(utm_\w+|fbclid|gclid|hootpostid|mc_cid|mc_eid|_ga|_hsenc|_hsmi|share|ref|source|cid)$")      # query parts that only say where a visitor came from
CSSIMPORT = re.compile(r"""(@import\s+)(['"])([^'"]+)\2""")
UTF8_LETTER = re.compile(rb"[\xc3-\xc5][\x80-\xbf]|\xe2\x80[\x90-\xbf]")      # an accented Latin letter, dash or quote mark in UTF-8
codecs.register_error("tsr-western", lambda err: ("".join(bytes([b]).decode("cp1252" if b not in (0x81, 0x8d, 0x8f, 0x90, 0x9d) else "latin-1")
                                                          for b in err.object[err.start:err.end]), err.end))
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
#tsr-banner svg,#tsr-foot svg{display:none}#gdpr-popup,.gdpr-popup,#sliding-popup,.eu-cookie-compliance-banner,.cookie-consent,#cookie-notice,#cookie-banner{display:none !important}#tsr-banner a::after,#tsr-foot a::after,#tsr-banner a::before,#tsr-foot a::before{content:none !important;display:none !important}#tsr-banner a,#tsr-foot a{background-image:none !important;padding-right:0 !important}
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
        self.old_home = None
        if self.cfg.get("home"):
            # the bare address only forwarded to the home page (resiliencelinks.org -> /home): the copy of that page is the
            # front page here, and the older page once captured at the bare address is left out (the About page says so)
            self.old_home = self.man["pages"].pop("main|" + self.cfg["editions"][0]["keyroot"] + "/", None)
        self.refs = self.man["refs"]
        self.editions = {ed["name"]: ed for ed in self.cfg["editions"]}
        self.cut = max(ed["cut"] for ed in self.cfg["editions"])
        self.family = tuple(self.cfg["own_hosts"])
        self.held = collections.defaultdict(dict)          # edition -> norm address -> page record
        for rec in self.man["pages"].values():
            self.held[rec["edition"]][norm(rec["url"])] = rec
        self.missing = {}                                  # norm address -> dict(url, from=set of pages)
        self.donors = None
        self.keepq = re.compile(self.cfg["keep_query"]) if self.cfg.get("keep_query") else None
        self.search_path = re.compile(self.cfg["search_path"], re.I) if self.cfg.get("search_path") else None
        self.search_inputs = tuple(self.cfg.get("search_inputs", ("s",)))
        self.idx_norm = None

    # ---------------------------------------------------------------- combined style sheets that were never captured
    def css_links(self, b, url):
        """the combined style sheets (Drupal's css_<name>.css files) a page asks for: [(address, media)]"""
        out = []
        for m in LINKTAG.finditer(b[:600000]):
            t = m.group(0).decode("utf-8", "replace")
            if "stylesheet" not in t.lower():
                continue
            h = re.search(r"""href=["']([^"']+)""", t)
            if not h:
                continue
            u = urljoin(url, html.unescape(h.group(1)))
            if self.is_own(host_of(u)) and AGGR.search(urlsplit(u).path):
                md = re.search(r"""media=["']([^"']+)""", t)
                out.append((u, md.group(1) if md else "all"))
        return out

    def css_donor(self, ts):
        """the combined style sheets of the page copy nearest in time whose own are all held: (its capture time, [(path, media)])"""
        if self.donors is None:
            self.donors = []
            for rec in self.man["pages"].values():
                b = open(os.path.join(self.dir, "raw", "pages", rec["edition"], rec["path"]), "rb").read()
                links = self.css_links(b, rec["url"])
                if links and all(self.refs.get(norm(u)) for u, _ in links):
                    self.donors.append((rec["ts"], [(self.refs[norm(u)], md) for u, md in links]))
            self.donors.sort()
        if not self.donors:
            return None
        day = lambda t: time.mktime(time.strptime(t[:8], "%Y%m%d")) / 86400
        return min(self.donors, key=lambda d: abs(day(d[0]) - day(ts)))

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
        p = self.refs.get(n) or self.man.get("sessrefs", {}).get(norm(strip_sess(full)))
        if p:
            return self.base + p + frag
        if not self.is_own(h):
            return self.wayback(full) + frag
        if re.search(r"[?&]s=", sp.query) or (self.search_path and self.search_path.match(sp.path)):
            return self.base + "_archive/search/"
        if self.keepq and sp.query and self.keepq.match("&".join(sorted(p.lower() for p in sp.query.split("&") if p))):
            # a numbered list page ("?page=3"): only the copy of that very page will do, never the first page in its place
            rec = self.held[ed["name"]].get(n)
            if rec is not None:
                return self.page_href(ed, rec) + frag
            self.missing.setdefault(n, dict(url=full, pages=set()))["pages"].add(page_key or "")
            return self.wayback(full) + frag
        if self.cfg.get("strict_pages") and sp.query and self.held[ed["name"]].get(n) is None:
            names = [p.split("=")[0].lower() for p in sp.query.split("&") if p]
            if any(not TRACKING.match(x) for x in names):
                # a filtered list, a sorted list or a search result: the first page of the unfiltered list is not the same
                # thing, so this goes to the Wayback Machine, which may or may not have a copy
                self.missing.setdefault(n, dict(url=full, pages=set()))["pages"].add(page_key or "")
                return self.wayback(full) + frag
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
        if rec.get("styles_from"):
            parts.append("<p>The style sheets this copy asked for were never captured, so it is shown with the site's style sheets as captured %s; its layout may differ a little from the original.</p>" % e(day(rec["styles_from"])))
        from .wwu import page_note
        extra = page_note(self, ed, rec)
        if extra:
            parts.append("<p>%s</p>" % extra)
        parts.append('<p class="nav"><a href="%s">View this copy in the Wayback Machine</a> <a href="%s_archive/about/">About this archive</a> '
                     '<a href="%s_archive/files/">Files in this archive</a> <a href="%s_archive/search/">Search</a>%s</p>' % (
                         e(self.wayback(rec["url"], rec["ts"])), self.base, self.base, self.base,
                         self.edition_links(ed)))
        return '<div id="tsr-banner" data-pagefind-ignore><div class="in">%s</div></div>' % "".join(parts)

    def search_title(self, soup, body):
        """the title a search result shows, for sites whose pages all carry the same first heading (cfg title_from)"""
        if body is None:
            return
        for selector in self.cfg.get("title_from", ()):
            for t in soup.select(selector):
                text = " ".join(t.get_text(" ", strip=True).split())
                text = re.sub(self.cfg.get("title_strip", r"(?!)"), "", text).strip()
                if text and "\u00bb" not in text and not text.startswith(("You are Here", "Connect with us")):
                    span = soup.new_tag("span", hidden="")
                    span["data-pagefind-meta"] = "title"
                    span.string = text
                    body.insert(0, span)
                    return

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
        if self.cfg.get("ended_text"):
            return self.cfg["ended_text"]
        if self.key == "workwithusaid":
            return "The Wayback Machine's last capture of a page on this site is from %s; it holds no notice or error page after that." % utc("20250203121256")
        return "This copy uses captures from before %s." % utc(ts)

    @staticmethod
    def whole(soup):
        """Some old pages have no <head> or no <body>, and our bar and notice would have nowhere to go. Give those a
        skeleton: head material stays in front, everything else becomes the body. Complete pages are left as they are."""
        stray = soup.html is not None and any(getattr(c, "name", None) not in (None, "head", "body") for c in soup.html.children)
        if soup.find("frameset") or (soup.head is not None and soup.body is not None and not stray):
            return soup
        new = BeautifulSoup("<!DOCTYPE html><html><head></head><body></body></html>", "html.parser")
        def take(node):
            for child in list(node.children):
                name = getattr(child, "name", None)
                if isinstance(child, Doctype):
                    continue
                if name in ("html", "head"):
                    take(child)
                elif name == "body":
                    new.body.attrs.update(child.attrs)
                    take(child)
                elif name in ("title", "meta", "link", "style", "base") and not new.body.find(True):
                    new.head.append(child.extract())
                else:
                    new.body.append(child.extract())
        take(soup)
        return new

    def rewrite_page(self, rec, ed):
        src = os.path.join(self.dir, "raw", "pages", ed["name"], rec["path"])
        with open(src, "rb") as fh:
            soup = self.whole(BeautifulSoup(as_text(fh.read()), "html.parser"))
        url = rec["url"]
        pk = ed["name"] + "|" + rec["key"]
        for t in soup.find_all("base"):
            t.decompose()
        for selector in self.cfg.get("drop", ()):      # parts of a page that third parties wrote into
            for t in soup.select(selector):
                t.decompose()
        for t in soup.find_all("meta"):
            if t.get("charset") or (t.get("http-equiv") or "").lower() in ("content-type", "refresh"):
                t.decompose()
        strict = bool(self.cfg.get("strict_pages"))
        rec.pop("styles_from", None)
        if strict:
            mine = [t for t in soup.find_all("link") if "stylesheet" in (t.get("rel") or []) and t.get("href")
                    and self.is_own(host_of(urljoin(url, t["href"]))) and AGGR.search(urlsplit(urljoin(url, t["href"])).path)]
            if mine and not all(self.refs.get(norm(urljoin(url, t["href"]))) for t in mine):
                donor = self.css_donor(rec["ts"])
                if donor:
                    for path, media in donor[1]:
                        tag = soup.new_tag("link", rel="stylesheet", href=self.base + path, media=media)
                        tag["data-tsr-kept"] = "1"
                        mine[0].insert_before(tag)
                    for t in mine:
                        t.decompose()
                    rec["styles_from"] = donor[0]
        for t in soup.find_all("link"):
            rel = t.get("rel") or []
            href = t.get("href") or ""
            if any(r in DROP_LINK_REL for r in rel) or DROP_SCRIPTS.search(href):
                t.decompose()
            elif strict and "stylesheet" in rel and href and not self.is_own(host_of(urljoin(url, href))) and not self.refs.get(norm(urljoin(url, href))):
                t.decompose()                # another company's style sheet (web fonts, mostly) that we hold no copy of
            elif strict and DROP_MORE.search(href) and ("stylesheet" in rel or "preload" in rel):
                t.decompose()
        for s in soup.find_all("script"):
            if self.cfg["scripts"] == "none":
                s.decompose()
                continue
            sr = s.get("src")
            if sr:
                n = norm(urljoin(url, sr))
                if DROP_SCRIPTS.search(sr) or (strict and DROP_MORE.search(sr)) or not self.refs.get(n):
                    s.decompose()
            elif DROP_SCRIPTS.search(s.get_text()) or s.get("type") == "application/ld+json" or (strict and DROP_MORE_INLINE.search(s.get_text()) and s.get("type") != "application/json"):
                s.decompose()
        for t in soup.find_all("noscript"):
            if t.find("iframe") or DROP_SCRIPTS.search(str(t)):
                t.decompose()
        for t in soup.find_all("iframe"):
            if t.get("src") and urlsplit(urljoin(url, t.get("src") or "")).scheme in ("http", "https"):
                src = urljoin(url, t["src"])
                sp = urlsplit(src)
                label = "Open the embedded content (%s)" % (t.get("title") or "frame")
                yt = sp.netloc.lower().replace("www.", "") in ("youtube.com", "youtube-nocookie.com") and sp.path.startswith("/embed/")
                if yt and sp.path.rstrip("/").endswith("/videoseries") and "list=" in sp.query:
                    # an embedded playlist cannot play from a copy; the saved copy of the playlist page itself can be read
                    pl = [v for k, v in parse_qsl(sp.query) if k == "list"][0]
                    src = "https://www.youtube.com/playlist?list=" + pl
                    label = "Open the YouTube playlist (saved copy of its page; the videos may not play)"
                elif yt:
                    label = "Open the YouTube video (saved copy; it may not play)"
                a = soup.new_tag("a", href=self.rewrite(src, url, ed, pk))
                a["data-tsr-kept"] = "1"  # already rewritten; the pass below must not wrap it a second time
                a.string = label
                t.replace_with(a)
        if self.cfg.get("xml_menus"):
            xmlmenus.draw(soup, self.key, url)
        for t in soup.find_all(True):
            if t.get("data-tsr-kept"):
                del t["data-tsr-kept"]
                continue
            for a in ("href", "src", "data-src", "data-lazy-src", "data-lazyload", "data-original", "poster", "action", "data-bg", "data-bg-url"):
                if t.get(a) and not t[a].startswith("p:"):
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
                t["style"] = css_sub(t["style"], lambda u: self.rewrite(u, url, ed, pk))
        for st in soup.find_all("style"):
            if st.string:
                css = css_sub(st.string, lambda u: self.rewrite(u, url, ed, pk))
                st.string = CSSIMPORT.sub(lambda m: "%s%s%s%s" % (m.group(1), m.group(2), self.rewrite(m.group(3), url, ed, pk), m.group(2)), css)
        if self.cfg.get("strict_pages"):
            cf_emails(soup)
        if self.cfg.get("strict_pages"):
            lazy_to_plain(soup)
        for form in soup.find_all("form"):
            box = [i for i in form.find_all("input") if i.get("name") in self.search_inputs and (i.get("type") or "text").lower() in ("text", "search")]
            # ASP.NET wraps the whole page in one form, however short the page is
            wide = len(form.get_text(" ", strip=True)) > 2000 or form.find("input", attrs={"name": "__VIEWSTATE"}) is not None
            if box and wide:
                form.name = "div"          # page-wide form (ASP.NET): Pagefind skips the inside of a form tag
                for a in ("action", "method", "enctype"):
                    form.attrs.pop(a, None)
                for i in box:
                    i["name"] = "q"
                    nf = soup.new_tag("form", action=self.base + "_archive/search/", method="get")
                    i.wrap(nf)
                for i in form.find_all("input", attrs={"type": "hidden"}):
                    i.decompose()
                continue
            if box:
                form["action"] = self.base + "_archive/search/"
                form["method"] = "get"
                for i in box:
                    i["name"] = "q"
                for i in form.find_all("input", attrs={"type": "hidden"}):
                    i.decompose()
            else:
                if wide:
                    form.name = "div"      # a page-wide form (ASP.NET): Pagefind skips the inside of a form tag
                    for a in ("action", "method", "enctype"):
                        form.attrs.pop(a, None)
                    continue
                form["action"] = ""
                form["method"] = "get"
        main = soup.find("main") or soup.find(id="content") or soup.find(id="main") or soup.find(attrs={"role": "main"})
        if main is not None and len(main.get_text(" ", strip=True).split()) < 30:
            main = None          # an empty anchor or box named "main": Pagefind would find nothing to index in it
        if main is not None:
            main["data-pagefind-body"] = ""
        elif soup.body:
            soup.body["data-pagefind-body"] = ""
        lang = a11y.fix(soup) if self.cfg.get("repair_access") else None
        self.search_title(soup, main or soup.body)
        if soup.head is None:
            soup.html.insert(0, soup.new_tag("head")) if soup.html else None
        if soup.head is not None:
            if strict:
                soup.head.insert(0, BeautifulSoup('<meta http-equiv="Content-Security-Policy" content="%s">' % CSP, "html.parser"))
            soup.head.insert(0, BeautifulSoup('<meta charset="utf-8">', "html.parser"))
            soup.head.append(BeautifulSoup(rebuilt_strip.css_tag() + css_tag(), "html.parser"))
            if self.cfg.get("page_css"):
                soup.head.append(BeautifulSoup("<style>%s</style>" % self.cfg["page_css"], "html.parser"))
        if soup.body and self.cfg.get("strict_pages"):
            # headers that the original site placed with "position:absolute; top:0" would sit on top of our notice: put the
            # original page in a box that starts below the notice, so such positions count from there
            wrap = soup.new_tag("div", id="tsr-page", style="position:relative")
            for child in list(soup.body.children):
                wrap.append(child.extract())
            soup.body.append(wrap)
            if self.cfg.get("fix_height"):
                # pages laid out entirely with absolute positions have no height of their own: give the box the height of what is in it
                soup.body.append(BeautifulSoup("<script>(function(){function f(){var w=document.getElementById('tsr-page');if(!w)return;var t=w.getBoundingClientRect().top+window.scrollY,m=0;w.querySelectorAll('*').forEach(function(e){var b=e.getBoundingClientRect().bottom+window.scrollY;if(b>m)m=b});w.style.minHeight=Math.ceil(m-t)+'px'}window.addEventListener('load',f);window.addEventListener('resize',f)})();</script>", "html.parser"))
        if soup.body:
            added = [BeautifulSoup(rebuilt_strip.html(self.key), "html.parser"), BeautifulSoup(self.banner(ed, rec), "html.parser"),
                     BeautifulSoup(self.footer(), "html.parser")]
            if lang and not lang.lower().startswith("en"):
                for part in added:                 # our own bar, notice and footer are in English
                    for t in part.find_all(True, recursive=False):
                        t["lang"] = "en"
            soup.body.insert(0, added[1])
            soup.body.insert(0, added[0])
            soup.body.append(added[2])
        out = str(soup)
        if strict:
            # a few pages carry a second "</head>" further down (land-links.org's home page holds a whole second document);
            # the studio's web server adds the Labs visitor counter before every one it finds, so only the first is kept
            first = re.search(r"(?i)</head\s*>", out)
            if first:
                out = out[:first.end()] + re.sub(r"(?i)</head\s*>", "", out[first.end():])
        pat = re.compile(r"(https?://web\.archive\.org/web/\d+[a-z_]*/)?(https?:(?:\\?/){2}(?:[\w-]+\.)?(?:%s)(?:[^\s\"'()<>\\]|\\/)*)" % "|".join(re.escape(d) for d in self.family), re.I)

        def fix(m):
            if m.group(1):
                return m.group(0)
            u2 = m.group(2)
            esc = "\\/" in u2
            r = self.rewrite(html.unescape(u2.replace("\\/", "/")), url, ed, pk)
            return r.replace("/", "\\/") if esc else r
        return pat.sub(fix, out), soup


def lazy_to_plain(soup):
    """pictures that a script (lazysizes) was meant to fill in later: with the script gone, use their own addresses straight away"""
    for t in soup.find_all(["img", "source"]):
        for a, b in (("data-src", "src"), ("data-lazyload", "src"), ("data-srcset", "srcset")):
            v = t.get(a)
            if v and (a != "data-src" or not t.get("src") or str(t.get("src")).startswith("data:")):
                t[b] = v
        cls = [c for c in (t.get("class") or []) if c not in ("lazyload", "lazy", "lazyloading", "b-lazy", "js-lazy")]
        if t.get("class") is not None:
            t["class"] = cls
    for t in soup.find_all(["iframe"]):
        if t.get("data-src") and not t.get("src"):
            t["src"] = t["data-src"]


def cf_decode(hexs):
    """the address Cloudflare hid in a page ("[email protected]"); its script, which we do not keep, did this in the browser"""
    try:
        raw = bytes.fromhex(hexs)
        return bytes(c ^ raw[0] for c in raw[1:]).decode("utf-8")
    except Exception:
        return None


def cf_emails(soup):
    for t in soup.find_all(attrs={"data-cfemail": True}):
        addr = cf_decode(t["data-cfemail"])
        if addr:
            t.replace_with(addr)
    for a in soup.find_all("a", href=True):
        m = re.search(r"/cdn-cgi/l/email-protection#([0-9a-fA-F]+)", a["href"])
        if m:
            addr = cf_decode(m.group(1))
            if addr:
                a["href"] = "mailto:" + addr


def as_text(data):
    """albania.usaid.gov sent UTF-8 and named iso-8859-1 in the page, which garbles accented letters; some of its pages
    mix the two, a UTF-8 menu around Windows-1252 text. Wholly valid UTF-8 is read as UTF-8. A page that names a Western
    set and holds some UTF-8 is read byte by byte: UTF-8 where it is, Windows-1252 elsewhere. Anything else is left
    for BeautifulSoup to work out from what the page says."""
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        declared = (EncodingDetector.find_declared_encoding(data, is_html=True) or "").lower()
        if declared in ("iso-8859-1", "windows-1252") and UTF8_LETTER.search(data):
            return data.decode("utf-8-sig", "tsr-western")
        return data


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def index_each_text_once(root):
    """Keep one of each set of pages with the same text in the search index (the same article reached by several
    addresses of the site's own). The other pages stay in the archive; they only lose Pagefind's mark."""
    mark = ' data-pagefind-body=""'
    seen = set()
    pages = [os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs if f.lower().endswith((".html", ".htm", ".aspx"))]
    for path in sorted(pages, key=lambda x: (len(x), x)):
        with open(path, encoding="utf-8", errors="surrogateescape") as fh:
            text = fh.read()
        if mark not in text:
            continue
        body = BeautifulSoup(text, "html.parser").find(attrs={"data-pagefind-body": True})
        if body is None:
            continue
        for t in body.select("#tsr-banner, #tsr-foot, #ur-strip, script, style"):
            t.decompose()
        words = " ".join(body.get_text(" ").split())
        if words in seen:
            with open(path, "w", encoding="utf-8", errors="surrogateescape") as fh:
                fh.write(text.replace(mark, "", 1))
        seen.add(words)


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
        try:
            write(os.path.join(nxt, ed["prefix"] + rec["path"]), out)
        except OSError:
            print("skipped (address clashes with a file or folder):", rec["path"])
            continue
        rec["title"] = (soup.title.get_text().strip() if soup.title else "") or rec["key"]
        n_pages += 1
    for p, rec in S.man["files"].items():
        dst = os.path.join(nxt, p)
        src = os.path.join(S.dir, "raw", "files", p)
        try:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
        except OSError:
            print("skipped file (address clashes with a page or file):", p)
            continue
        if os.path.isdir(dst):
            print("skipped file (address clashes with a folder):", p)
            continue
        if p.endswith(".css"):
            css = open(src, encoding="utf-8", errors="replace").read()
            css = css_sub(css, lambda u: S.rewrite(u, rec["url"], S.editions["main"]))
            css = CSSIMPORT.sub(lambda m: "%s%s%s%s" % (m.group(1), m.group(2), S.rewrite(m.group(3), rec["url"], S.editions["main"]), m.group(2)), css)
            write(dst, css)
        else:
            try:
                os.link(src, dst)            # the same file, not a second copy of it
            except OSError:
                try:
                    shutil.copyfile(src, dst)
                except shutil.SameFileError:
                    pass
    if S.cfg.get("home"):
        hk = "main|" + S.cfg["home"]
        if hk in S.man["pages"]:
            shutil.copyfile(os.path.join(nxt, S.man["pages"][hk]["path"]), os.path.join(nxt, "index.html"))
    if S.old_home is None:
        json.dump(S.man, open(os.path.join(S.dir, "manifest.json"), "w"))
    else:           # keep the record of the page left out in the manifest on disk
        json.dump(dict(S.man, pages=dict(S.man["pages"], **{"main|" + S.cfg["editions"][0]["keyroot"] + "/": S.old_home})), open(os.path.join(S.dir, "manifest.json"), "w"))
    from .pages import generate
    generate(S, nxt)
    if not os.path.exists(os.path.join(nxt, "index.html")):
        # no home page was ever saved: the list of everything held is the front page
        shutil.copyfile(os.path.join(nxt, "_archive", "files", "index.html"), os.path.join(nxt, "index.html"))
    if S.cfg.get("search_once"):
        index_each_text_once(nxt)
    subprocess.run([sys.executable, "-m", "pagefind", "--site", nxt, "--exclude-selectors", "#tsr-banner", "--exclude-selectors", "#tsr-foot",
                    "--exclude-selectors", "#ur-strip", "--force-language", "en", "--glob", S.cfg.get("search_glob", "**/*.{html,htm,HTML,HTM}")], check=True)
    if os.path.exists(S.public):
        shutil.rmtree(S.public + ".old", ignore_errors=True)
        os.rename(S.public, S.public + ".old")
    os.rename(nxt, S.public)
    shutil.rmtree(S.public + ".old", ignore_errors=True)
    print("built", n_pages, "pages,", len(S.man["files"]), "files ->", S.public)


if __name__ == "__main__":
    main(sys.argv[1])
