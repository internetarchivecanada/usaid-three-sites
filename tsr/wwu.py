"""What is particular to workwithusaid.gov: it filled its lists in with scripts from a data service that was not saved.

We write, from the pages that were saved:
  _archive/faqs/       all 614 questions and answers, from the data inside the capture of its FAQ page
  _archive/directory/  the partner profiles that were saved (the site's own list of partners was never saved)
  _archive/blog/       the blog posts that were saved
  _archive/events/     the events that were saved
  _archive/resources/  the resource library pages that were saved
Each says plainly that we wrote it and what it is made from.
"""
import collections, html, json, os, re
from urllib.parse import urljoin
from bs4 import BeautifulSoup

LANG = {"": "English", "en": "English", "fr": "French", "es": "Spanish", "ar": "Arabic", "pt": "Portuguese"}


def e(s):
    return html.escape(str(s), quote=True)


def nextdata(b):
    m = re.search(rb'<script id="__NEXT_DATA__" type="application/json"[^>]*>(.*?)</script>', b, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1)).get("props", {}).get("pageProps", {}).get("initialData", {})
    except Exception:
        return None


def split_key(key):
    """gov,workwithusaid)/fr/blog/x -> ('fr', ['blog', 'x'])"""
    parts = key.split(")", 1)[1].strip("/").split("/")
    if parts and parts[0] in LANG and parts[0]:
        return parts[0], parts[1:]
    return "", parts


def page_note(S, ed, rec):
    """a line for the notice on pages whose lists did not survive"""
    if S.key != "workwithusaid":
        return ""
    base = S.base
    if ed["name"] == "org":
        return ""
    lang, parts = split_key(rec["key"])
    note = ["Scripts were removed from this copy, so menus, filters, search, sign-in and forms do not work."]
    if parts == ["partner-directory"]:
        note.append('The list of partners was filled in by a script and was never saved; the <a href="%s_archive/directory/">partner profiles that were saved</a> are listed here, built by us.' % base)
    elif parts == ["blog"]:
        note.append('This page showed only the newest posts; the <a href="%s_archive/blog/">blog posts that were saved</a> are listed here, built by us.' % base)
    elif parts == ["events"]:
        note.append('The <a href="%s_archive/events/">events that were saved</a> are listed here, built by us.' % base)
    elif parts == ["resource-library"]:
        note.append('The <a href="%s_archive/resources/">resource library pages that were saved</a> are listed here, built by us.' % base)
    elif parts == ["faqs"]:
        note.append('The questions were filled in by a script. <a href="%s_archive/faqs/">All 614 questions and answers</a> are written out here from the data saved inside this capture.' % base)
    return " ".join(note)


def clean(S, htm, base):
    soup = BeautifulSoup(htm or "", "html.parser")
    for t in soup.find_all(["script", "style", "iframe", "object", "embed", "form"]):
        t.decompose()
    for t in soup.find_all(True):
        for a in list(t.attrs):
            if a.lower().startswith("on") or a == "style":
                del t.attrs[a]
        if t.name == "a" and t.get("href") and not re.match(r"^(https?:|mailto:|tel:|/|#)", t["href"].strip()):
            del t.attrs["href"]            # a bare word, not an address
        elif t.name == "a" and t.get("href"):
            t["href"] = S.rewrite(t["href"], base, S.editions["main"])
        if t.name == "img":
            t["src"] = S.rewrite(t.get("src", ""), base, S.editions["main"])
    return str(soup)


def load(S, rec):
    return open(os.path.join(S.dir, "raw", "pages", rec["edition"], rec["path"]), "rb").read()


def extra(S, P, nxt):
    from .build import write
    ed = S.editions["main"]
    recs = [r for r in S.man["pages"].values() if r["edition"] == "main"]
    out = []
    base = S.base

    # ------------------------------------------------------------ FAQ
    faq = [r for r in recs if r["key"] == "gov,workwithusaid)/faqs"]
    if faq:
        d = nextdata(load(S, faq[0])) or {}
        items = (d.get("faqs") or {}).get("searchFaqs", {}).get("items") or []
        groups = collections.OrderedDict()
        for it in items:
            lab = ((((it.get("subCategory") or {}).get("data") or {}).get("attributes")) or {}).get("label") or "Other"
            groups.setdefault(lab, []).append(it)
        toc = " &middot; ".join('<a href="#g-%d">%s (%d)</a>' % (i, e(k), len(v)) for i, (k, v) in enumerate(sorted(groups.items())))
        body = ['<h1>Frequently asked questions</h1><div class="note"><p><b>We wrote this page.</b> The site\'s own FAQ page filled its questions in with a script, so the saved page shows none. '
                'This page is written out from the %d questions and answers saved inside the Wayback Machine\'s capture of %s, '
                '<a href="%s">view that capture</a>. The answers are the site\'s own words.</p></div><p>%s</p>' % (
                    len(items), e(__import__("tsr.core", fromlist=["utc"]).utc(faq[0]["ts"])), e(S.wayback(faq[0]["url"], faq[0]["ts"])), toc)]
        for i, (lab, its) in enumerate(sorted(groups.items())):
            body.append('<h2 id="g-%d">%s</h2>' % (i, e(lab)))
            for it in its:
                body.append('<h3 id="%s">%s</h3><div class="ans">%s</div>' % (e(it.get("slug") or ""), e(it.get("question") or ""), clean(S, it.get("answer"), faq[0]["url"])))
        write(os.path.join(nxt, "_archive", "faqs", "index.html"), P.frame("Frequently asked questions | %s" % S.cfg["title"], "".join(body), "The 614 questions and answers saved inside the Wayback Machine's capture of the WorkwithUSAID.gov FAQ page.", ""))
        out.append(base + "_archive/faqs/")

    # ------------------------------------------------------------ lists
    def listing(kind, title, intro, pick, row, slug_url, newest_first=True):
        items = collections.defaultdict(list)
        for r in recs:
            lang, parts = split_key(r["key"])
            if len(parts) == 2 and parts[0] == kind:
                d = nextdata(load(S, r)) or {}
                try:
                    it = pick(d, r)
                except Exception:
                    it = None
                if it:
                    items[lang or "en"].append((r, it))
        total = sum(len(v) for v in items.values())
        body = ['<h1>%s</h1><div class="note"><p><b>We built this list.</b> %s It is made from the %d pages of this kind that the Wayback Machine saved, so it is <b>not</b> the site\'s own complete list.</p></div>' % (e(title), intro, total)]
        for lang in ["en", "fr", "es", "ar", "pt"]:
            if lang not in items:
                continue
            seen, rows = set(), []
            for r, it in sorted(items[lang], key=lambda x: x[1].get("_sort", ""), reverse=newest_first):
                if parts_slug(r) in seen:
                    continue
                seen.add(parts_slug(r))
                rows.append("<li>%s</li>" % row(r, it))
            body.append("<h2>%s <span class=\"t\">%d</span></h2><ul>%s</ul>" % (LANG[lang], len(rows), "".join(rows)))
        write(os.path.join(nxt, "_archive", slug_url, "index.html"), P.frame("%s | %s" % (title, S.cfg["title"]), "".join(body), "%s, built from the pages the Wayback Machine saved." % title, ""))
        out.append(base + "_archive/%s/" % slug_url)

    def parts_slug(r):
        return split_key(r["key"])[1][-1]

    def link(r):
        return '<a href="%s">%s</a>' % (e(S.page_href(ed, r)), e(r.get("title", "").split("|")[0].strip() or parts_slug(r)))

    def p_blog(d, r):
        a = (((d.get("blogArticles") or {}).get("data") or [None])[0] or {}).get("attributes") or {}
        return dict(title=a.get("title"), date=(a.get("publishedAt") or "")[:10], text=a.get("excerpt") or "", _sort=a.get("publishedAt") or "") if a else None

    def r_blog(r, it):
        return '%s <span class="t">%s</span><div class="t">%s</div>' % (link(r), e(it["date"]), e(it["text"][:240]))

    listing("blog", "Blog posts that were saved", "The blog was WorkwithUSAID.gov's news and insights.", p_blog, r_blog, "blog")

    def p_event(d, r):
        a = (((d.get("events") or {}).get("data") or [None])[0] or {}).get("attributes") or {}
        return dict(title=a.get("title"), date=a.get("startDate") or "", text=a.get("excerpt") or "", where=a.get("location") or a.get("locationType") or "", _sort=a.get("start") or "") if a else None

    def r_event(r, it):
        return '%s <span class="t">%s &middot; %s</span><div class="t">%s</div>' % (link(r), e(it["date"]), e(it["where"]), e(it["text"][:240]))

    listing("events", "Events that were saved", "Events were webinars and meetings about working with USAID.", p_event, r_event, "events")

    def p_res(d, r):
        a = (((d.get("resources") or {}).get("data") or [None])[0] or {}).get("attributes") or {}
        return dict(title=a.get("title"), text=(a.get("description") or ""), _sort=a.get("title") or "") if a else None

    def r_res(r, it):
        return '%s<div class="t">%s</div>' % (link(r), e(re.sub(r"\s+", " ", it["text"])[:240]))

    listing("resource-library", "Resource library pages that were saved", "The resource library held guides, policies and templates about working with USAID.", p_res, r_res, "resources")

    def p_partner(d, r):
        a = d.get("partner") or {}
        if not a:
            return None
        hq = a.get("headquarter") or {}
        return dict(title=a.get("legalName"), city=hq.get("city") or "", country=((hq.get("country") or {}).get("label") or ""), sectors=[s["label"] for s in a.get("sectors") or []],
                    typ=[t["label"] for t in a.get("type") or []], _sort=(a.get("legalName") or "").lower())

    def r_partner(r, it):
        place = ", ".join(x for x in (it["city"], it["country"]) if x)
        return '<a href="%s">%s</a> <span class="t">%s</span><div class="t">%s</div>' % (e(S.page_href(ed, r)), e(it["title"] or parts_slug(r)), e(place), e("; ".join(it["typ"] + it["sectors"])))

    listing("partner-directory", "Partner profiles that were saved", "The Partner Directory was a searchable list of organizations that wanted to work with USAID; each had a profile page. The list itself was never saved.",
            p_partner, r_partner, "directory", newest_first=False)
    return out


def register():
    from . import pages
    pages.EXTRA["workwithusaid"] = extra
