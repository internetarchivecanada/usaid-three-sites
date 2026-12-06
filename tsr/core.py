"""Shared helpers: capture-index files, cached Wayback Machine fetching, address normalising, copy checks.

Everything here uses only the Wayback Machine: its capture index (CDX) files and its copies of pages and files,
fetched as archived ("id_").
"""
import collections, gzip, hashlib, html as _html, json, os, re, threading, time
import urllib.error, urllib.request
from urllib.parse import unquote, urlsplit

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.environ.get("TSR_DATA") or os.path.join(HERE, "data")
CACHE = os.environ.get("TSR_CACHE") or os.path.join(DATA, "cache")
UA = "WaybackMachineLabs-USAIDSmallSitesRebuild/1.0 (Internet Archive)"
PAUSE = float(os.environ.get("TSR_PAUSE", "0.3"))
# A page shows its newest good copy from before this moment (January 19, 2025 and earlier); when it has none, its
# earliest good copy from after it.
TARGET = "20250120000000"

_lock = threading.Lock()
_final = None


def _finals():
    global _final
    if _final is None:
        _final = {}
        p = os.path.join(CACHE, "log.jsonl")
        if os.path.exists(p):
            for line in open(p):
                try:
                    d = json.loads(line)
                    _final[d["file"]] = d.get("final", "")
                except Exception:
                    pass
    return _final


TRIES = int(os.environ.get("TSR_TRIES", "6"))
TIMEOUT = int(os.environ.get("TSR_TIMEOUT", "180"))


def raw(ts, url, tries=None):
    """(bytes, timestamp of the copy actually served) or (None, None). Kept in CACHE, so asked for once only.

    The Wayback Machine sometimes answers a request for one capture with the nearest one it can play, so the
    timestamp returned is the one in the address it finally answered from, not always the one asked for.
    """
    h = hashlib.sha1(f"{ts} {url}".encode(), usedforsecurity=False).hexdigest()
    rel = h[:2] + "/" + h
    p = os.path.join(CACHE, rel)
    if os.path.exists(p):
        m = re.search(r"/web/(\d{14})", _finals().get(rel, ""))
        return open(p, "rb").read(), (m.group(1) if m else ts)
    if os.path.exists(p + ".miss"):
        return None, None
    wait = 15
    for i in range(tries or TRIES):
        try:
            if not re.match(r"^https?://", url):
                return None, None        # only web addresses are ever asked for
            req = urllib.request.Request(f"https://web.archive.org/web/{ts}id_/{url}", headers={"User-Agent": UA, "Accept-Encoding": "identity"})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                b = r.read()
                final = r.geturl()
            if b[:600].find(b"Temporarily Offline") >= 0:
                raise RuntimeError("temporarily offline page")
            if b[:2] == b"\x1f\x8b":
                try:
                    b = gzip.decompress(b)
                except Exception:
                    pass
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p + ".tmp", "wb") as f:
                f.write(b)
            os.replace(p + ".tmp", p)
            with _lock:
                with open(os.path.join(CACHE, "log.jsonl"), "a") as f:
                    f.write(json.dumps(dict(ts=ts, url=url, bytes=len(b), final=final, file=rel)) + "\n")
                _finals()[rel] = final
            time.sleep(PAUSE)
            m = re.search(r"/web/(\d{14})", final)
            return b, (m.group(1) if m else ts)
        except urllib.error.HTTPError as e:
            if e.code in (404, 301, 302, 303, 307, 308, 403, 451):
                # no copy to play, a chain of redirects that never ends, or a capture that may not be shown: asking again will not help
                os.makedirs(os.path.dirname(p), exist_ok=True)
                open(p + ".miss", "w").write(str(e.code))
                time.sleep(PAUSE)
                return None, None
            m = re.search(r"/web/(\d{14})", e.geturl() or "")
            if m and m.group(1) != ts[:14]:
                # the capture asked for cannot be played and the Wayback Machine went to another one, which is itself an
                # error page the site once gave (a 502, a 401): there is no copy here, and asking again will not help
                os.makedirs(os.path.dirname(p), exist_ok=True)
                open(p + ".miss", "w").write("%d via %s" % (e.code, m.group(1)))
                time.sleep(PAUSE)
                return None, None
            if e.code == 429:
                wait = max(wait, 60)
        except Exception:
            pass
        time.sleep(wait)
        wait = min(wait * 2, 240)
    return None, None


def cache_file(ts, url):
    """where raw() keeps the copy it fetched for this capture"""
    h = hashlib.sha1(f"{ts} {url}".encode(), usedforsecurity=False).hexdigest()
    return os.path.join(CACHE, h[:2], h)


def keep(dst, data, ts=None, url=None):
    """put a copy at dst: a hard link to the cached copy when that is the same bytes (one copy on disk, not two), else a new file"""
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if ts and url:
        src = cache_file(ts, url)
        try:
            if os.path.getsize(src) == len(data):
                if os.path.lexists(dst):
                    os.remove(dst)
                os.link(src, dst)
                return
        except OSError:
            pass
    with open(dst + ".tmp", "wb") as f:
        f.write(data)
    os.replace(dst + ".tmp", dst)


def load_index(paths):
    """urlkey -> capture rows (oldest first): ts, url (as captured), mime, status, digest, length (compressed)"""
    rows = collections.defaultdict(list)
    for path in paths:
        for line in open(path):
            p = line.rstrip("\n").split("\t")
            if len(p) >= 7:
                rows[p[0]].append(dict(ts=p[1], url=p[2], mime=p[3].lower(), status=p[4], digest=p[5], length=int(p[6]) if p[6].isdigit() else 0))
    for v in rows.values():
        v.sort(key=lambda r: r["ts"])
    return rows


def norm(u):
    """a comparable form of an address: host without www, lower case, no trailing slash, query parts sorted and unquoted"""
    try:
        sp = urlsplit(u.strip())
    except Exception:
        return None
    host = (sp.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    path = unquote(sp.path).lower().rstrip("/")
    q = "&".join(sorted(unquote(p).lower() for p in sp.query.split("&") if p))
    return host + path + ("?" + q if q else "")


SESS = re.compile(r"/\([sfa]\([a-z0-9]+\)\)(?=/)", re.I)


def strip_sess(u):
    """an address without ASP.NET's cookieless session code ("/(S(abc123))/"), which differs for every visitor"""
    return SESS.sub("", u)


def host_of(u):
    try:
        return (urlsplit(u).hostname or "").lower()
    except Exception:
        return ""


def safe_path(p):
    return re.sub(r"[^A-Za-z0-9._~/@+-]", "_", p)


def local_path(url, mime=""):
    """file name a captured address gets in the rebuild, without any prefix"""
    sp = urlsplit(url)
    path = unquote(sp.path) or "/"
    if sp.query:
        h = hashlib.sha1(unquote(sp.query).lower().encode(), usedforsecurity=False).hexdigest()[:10]
        root, ext = os.path.splitext(path.rstrip("/") or "/index")
        if not ext or "html" in mime:
            return safe_path((path.rstrip("/") + "/q-" + h + "/index.html").lstrip("/"))
        return safe_path((root + "-q" + h + ext).lstrip("/"))
    if path.endswith("/"):
        return safe_path((path + "index.html").lstrip("/"))
    root, ext = os.path.splitext(path)
    if not ext and ("html" in mime or not mime):
        return safe_path((path + "/index.html").lstrip("/"))
    return safe_path(path.lstrip("/"))


EXT = {"image/jpeg": ".jpg", "image/png": ".png", "image/gif": ".gif", "image/webp": ".webp", "image/svg+xml": ".svg",
       "image/x-icon": ".ico", "image/vnd.microsoft.icon": ".ico", "text/css": ".css", "application/javascript": ".js",
       "text/javascript": ".js", "application/x-javascript": ".js", "font/woff2": ".woff2", "font/woff": ".woff", "font/ttf": ".ttf",
       "application/pdf": ".pdf", "application/json": ".json"}


def file_path(url, mime=""):
    """file name a captured image, style sheet, script, font or document gets in the rebuild, without any prefix"""
    sp = urlsplit(url)
    path = unquote(sp.path) or "/index"
    root, ext = os.path.splitext(path)
    if not ext:
        ext = EXT.get(mime.split(";")[0].strip().lower(), "")
    if not ext and (sp.hostname or "").lower() == "fonts.googleapis.com":
        ext = ".css"
    if sp.query:
        h = hashlib.sha1(unquote(sp.query).lower().encode(), usedforsecurity=False).hexdigest()[:10]
        return safe_path((root + "-q" + h + ext).lstrip("/"))
    return safe_path((root + ext).lstrip("/"))


# ------------------------------------------------------------------ is this copy usable?
NOTICE = b"this website is currently undergoing maintenance"
STUB = re.compile(rb"window\.location\.href\s*=\s*'https?://www\.")
JUNK = re.compile(r"(/\.well-known/|'|%27|\"|%22|/(app-)?ads\.txt$|\]\(|%0a|\)/[&>;]|/wp-login|/wp-ssologin|/xmlrpc|/wp-admin|/sitefinity)", re.I)
DOC_EXT = re.compile(r"\.(pdf|docx?|xlsx?|pptx?|zip|csv|epub|rtf|mp3|mp4|mov|wmv)$", re.I)


def page_ok(b, strict=False):
    """'' when b is a real copy of a page, else the reason it is not.

    strict (the sites added in December 2026): also refuse a copy cut off at exactly 1 MiB or one that stops before the
    end of the page, and the sign-in and "access denied" pages some sites answered with in their last days.
    """
    if b is None:
        return "no playable copy"
    if len(b) < 1500:
        return "too small (%d bytes)" % len(b)
    if NOTICE in b:
        return "the maintenance notice"
    if STUB.search(b[:3000]) and len(b) < 4000:
        return "a forwarding page"
    if strict:
        if len(b) == 1048576:
            return "cut off at exactly 1 MiB"
        tail = b[-3000:].lower()
        if b"</html" not in tail and b"</body" not in tail and not tail.rstrip().endswith(b">"):
            # land-links.org never closed its pages (they end with a style block and a comment), so a copy that
            # ends by closing a tag or a comment counts as whole; one that stops in the middle of text does not
            return "stops before the end of the page"
        m = re.search(rb"<title[^>]*>(.*?)</title>", b[:20000], re.S | re.I)
        title = m.group(1).strip().lower() if m else b""
        if DENIED.search(title):
            return "an error or sign-in page (%s)" % title.decode("utf-8", "replace")[:60]
    return ""


DENIED = re.compile(rb"^(access denied|403 forbidden|401 |404 |page not found|log in\b|user account|just a moment|attention required|site maintenance|502 bad|503 service)", re.I)


def doc_ok(b, name=""):
    if b is None:
        return "no playable copy"
    if len(b) == 0:
        return "empty"
    if len(b) == 1048576:
        return "cut off at exactly 1 MiB"
    if name.lower().split("?")[0].endswith(".pdf") or b[:5] == b"%PDF-":
        if b[:1024].find(b"%PDF-") < 0:
            return "not a PDF"
        if b[-4096:].find(b"%%EOF") < 0:
            return "PDF has no end marker"
    return ""


MAGIC = {
    ".png": (b"\x89PNG",), ".jpg": (b"\xff\xd8",), ".jpeg": (b"\xff\xd8",), ".gif": (b"GIF8",), ".webp": (b"RIFF",),
    ".woff2": (b"wOF2",), ".woff": (b"wOFF",), ".ico": (b"\x00\x00\x01\x00", b"\x00\x00\x02\x00", b"\x89PNG"),
}


def asset_ok(b, ext):
    """an image, style sheet, script or font, not a page standing in for it"""
    if b is None or len(b) == 0:
        return "empty"
    head = b[:600].lstrip(b"\xef\xbb\xbf \t\r\n").lower()
    if ext != ".svg" and (head.startswith(b"<html") or head.startswith(b"<!doctype html") or STUB.search(b[:3000])):
        return "a page, not a file"
    m = MAGIC.get(ext)
    if m and not any(b.startswith(x) for x in m):
        return "not a %s file" % ext[1:]
    return ""


def text_lines(b):
    """the visible text of a page, one line per block, for telling whether two copies read the same"""
    t = b.decode("utf-8", "replace")
    t = re.sub(r"(?is)<(script|style|noscript|svg|template)\b.*?</\1>", " ", t)
    t = re.sub(r"(?is)<!--.*?-->", " ", t)
    t = re.sub(r"(?i)</?(p|div|li|h[1-6]|br|tr|td|th|section|article|header|footer|nav|ul|ol|a|span|button|label|option|title|figcaption|blockquote)\b[^>]*>", "\n", t)
    t = _html.unescape(re.sub(r"(?s)<[^>]+>", " ", t))
    out = []
    for line in t.split("\n"):
        line = re.sub(r"\s+", " ", line.replace("﻿", "")).strip()
        if line:
            out.append(line)
    return out


YEAR_ONLY = re.compile(r"^(©|\(c\)|copyright)?\s*(19|20)\d\d\.?$", re.I)
YEAR_IN_NOTICE = re.compile(r"(©|\(c\)|copyright)\s*(19|20)\d\d", re.I)


def reads_same(a_lines, b_lines):
    """do two copies read the same, leaving aside the year in a copyright line (it changed on every page each January)"""
    def tidy(lines):
        return [YEAR_IN_NOTICE.sub("(c) YEAR", x) for x in lines if not YEAR_ONLY.match(x)]
    return tidy(a_lines) == tidy(b_lines)


# url(...) in style sheets: quoted with " or ', or bare. A quoted address may hold parentheses (an embedded picture written
# as data:...), so the three forms are matched apart, and whatever quoting a sheet used is kept when its address is rewritten.
CSS_URL = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^'"()\s][^()\s]*))\s*\)""")


def css_urls(text):
    """the addresses a style sheet (or a style attribute) asks for, embedded data left out"""
    out = []
    for a, b, c in CSS_URL.findall(text):
        u = (a or b or c).strip()
        if u and not u.startswith(("data:", "#", "about:")):
            out.append(u)
    return out


def css_sub(text, fn):
    """text with every url(...) address passed through fn; embedded data and the quoting are left as they were"""
    def one(m):
        u = (m.group(1) or m.group(2) or m.group(3) or "").strip()
        if not u or u.startswith(("data:", "#", "about:")):
            return m.group(0)
        new = fn(u)
        q = '"' if m.group(1) is not None else "'" if m.group(2) is not None else ""
        if not q and re.search(r"""[()\s'"]""", new):
            q = '"'
        return "url(%s%s%s)" % (q, new.replace(q, "%22" if q == '"' else "%27") if q else new, q)
    return CSS_URL.sub(one, text)


def utc(ts):
    """20250131083508 -> 'January 31, 2025, 08:35 UTC'"""
    t = time.strptime(ts[:14], "%Y%m%d%H%M%S")
    return time.strftime("%B ", t) + str(t.tm_mday) + time.strftime(", %Y, %H:%M UTC", t)


def day(ts):
    t = time.strptime(ts[:8], "%Y%m%d")
    return time.strftime("%B ", t) + str(t.tm_mday) + time.strftime(", %Y", t)
