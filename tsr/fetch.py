"""Copy the newest good Wayback Machine copy of every page and file of one site.

    python -m tsr.fetch <site>            # prosperafrica | childreninadversity | workwithusaid

Needs data/index/*.cdx.tsv (the capture index files named in sites.py). Writes, under data/<site>/:
    raw/pages/<edition>/<path>   the pages, exactly as archived
    raw/files/<path>             images, style sheets, fonts, scripts and documents
    manifest.json                what each held copy is and when it was captured; every address looked up and where it went

Which copy of a page: the newest good one captured on or before January 19, 2025; when a page has none, its earliest good
one captured after. A good copy is a real page, not a forwarding page, an empty file, or USAID's maintenance notice.
Documents are checked to be whole (PDF end marker; not cut off at exactly 1 MiB) and another capture of the same address
is used when the newest is not. Every copy is kept in the cache, so a second run asks the Wayback Machine for nothing.
"""
import collections, concurrent.futures as cf, json, os, re, sys, time
from urllib.parse import parse_qs, unquote, urlsplit
from urllib.parse import urljoin as _urljoin


def urljoin(base, u, *a, **k):
    """urllib's urljoin, but an address it cannot read (a stray "[" in a link) gives "" instead of stopping the run"""
    try:
        return _urljoin(base, u, *a, **k)
    except ValueError:
        return ""
from bs4 import BeautifulSoup
from .core import (DATA, DOC_EXT, JUNK, TARGET, asset_ok, css_urls, keep, doc_ok, file_path, host_of, load_index, local_path, norm, page_ok, raw, strip_sess, reads_same, text_lines)
from .sites import SITES

WORKERS = int(os.environ.get("TSR_WORKERS", "4"))
CSSIMPORT = re.compile(r"""@import\s+['"]([^'"]+)['"]""")
IMG_EXT = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico")


SIZED = re.compile(r"(-(\d{2,4})x\d{2,4})?\.(jpe?g|png|gif|webp)$", re.I)      # WordPress names resized pictures name-300x200.jpg


def stem_of(n):
    """a picture's comparable address without its size ending: .../photo-300x200.jpg and .../photo.jpg -> .../photo.jpg"""
    return SIZED.sub(lambda m: "." + m.group(3).lower(), n)


def distinct(rows):
    seen, out = set(), []
    for r in rows:
        if r["digest"] not in seen:
            seen.add(r["digest"])
            out.append(r)
    return out


def prefer(rows):
    """the order to try copies in: newest from before the target moment first, then the earliest after it"""
    before = [r for r in rows if r["ts"] < TARGET]
    return before[::-1] + [r for r in rows if r["ts"] >= TARGET]


def is_sitefinity(b):
    return b"Sitefinity" in b[:200000] or b".axd" in b[:300000]


def save(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)


VERCSS = re.compile(r"/css/\d+/(?=[^/]+\.css$)", re.I)


class Resolver:
    """finds the capture of an image, style sheet, font, script or document that a page asks for"""

    def __init__(self, cfg, idx):
        self.cfg = cfg
        self.domains = tuple(cfg["own_hosts"])
        self.storage = tuple(cfg["storage_hosts"])
        self.extra = tuple(cfg.get("extra_hosts", ()))      # fonts, libraries and the like, taken from the Wayback Machine without the index
        self.cut = max(e["cut"] for e in cfg["editions"])
        self.since = cfg.get("since", "")        # captures before this moment belong to another site that used the address earlier
        self.skip_hosts = tuple(cfg.get("skip_hosts", ()))      # a host name under the address that served another organisation's site
        self.by_norm = collections.defaultdict(list)
        self.by_pathq = collections.defaultdict(list)
        self.by_name = collections.defaultdict(list)
        self.next_by_inner = collections.defaultdict(list)
        self.by_path = collections.defaultdict(list)
        self.by_stem = collections.defaultdict(list)      # a picture's path without its "-300x200" size ending -> every saved size of it
        self.path_fallback = bool(cfg.get("path_fallback"))
        self.by_verpath = collections.defaultdict(list)    # Sitefinity style sheets: /Css/<version number>/site.css -> every captured version of it
        self.versioned_css = bool(cfg.get("versioned_css"))
        dcut = cfg.get("domain_cuts", {})
        for rows in idx.values():
            for r in rows:
                if r["status"] != "200" or r["ts"] >= self.cut or r["length"] == 0 or r["ts"] < self.since:
                    continue
                hh = host_of(r["url"])
                if hh in self.skip_hosts:
                    continue
                if any((hh == d or hh.endswith("." + d)) and r["ts"] >= c for d, c in dcut.items()):
                    continue
                n = norm(r["url"])
                if not n:
                    continue
                self.by_norm[n].append(r)
                h = host_of(r["url"])
                if self.family(h):
                    self.by_pathq[n.split("/", 1)[1] if "/" in n else ""].append(r)
                    sp = urlsplit(r["url"])
                    if self.versioned_css and VERCSS.search(sp.path):
                        self.by_verpath[VERCSS.sub(r"/css/#/", sp.path.lower())].append(r)
                    if self.path_fallback and SIZED.search(sp.path) is not None:
                        self.by_stem[stem_of(n.split("?")[0])].append(r)
                    if self.path_fallback and "?" in n and re.search(r"\.(css|js|png|jpe?g|gif|svg|webp|woff2?|ttf|ico)$", sp.path, re.I):
                        self.by_path[(n.split("?")[0].split("/", 1)[1]) if "/" in n else ""].append(r)
                    if sp.path.endswith("/_next/image"):
                        inner = parse_qs(sp.query).get("url", [""])[0]
                        if inner:
                            self.next_by_inner[norm(urljoin(r["url"], inner))].append(r)
                elif h in self.storage:
                    self.by_name[unquote(urlsplit(r["url"]).path).rsplit("/", 1)[-1].lower()].append(r)

    def family(self, host):
        return any(host == d or host.endswith("." + d) for d in self.domains)

    def holds(self, host):
        return self.family(host) or host in self.storage or host in self.extra

    def candidates(self, u):
        if host_of(u) in self.cfg.get("mirrors", ()):
            # a hosting company's copy of the site's own files: the same path at the site's address
            p = urlsplit(u)
            i = max(p.path.find("/wp-content/"), p.path.find("/wp-includes/"))
            if i >= 0:
                own = self.candidates("https://" + self.domains[0] + p.path[i:] + ("?" + p.query if p.query else ""))
                if own:
                    return own
        n = norm(u)
        sp = urlsplit(u)
        groups = [self.by_norm.get(n, [])]
        h = host_of(u)
        if sp.path.endswith("/_next/image"):
            inner = urljoin(u, parse_qs(sp.query).get("url", [""])[0])
            ni = norm(inner)
            width = lambda r: int((parse_qs(urlsplit(r["url"]).query).get("w") or ["0"])[0] or 0)
            groups.append(sorted(self.next_by_inner.get(ni, []), key=lambda r: -width(r)))
            groups.append(self.by_norm.get(ni, []))
            groups.append(self.by_name.get(unquote(urlsplit(inner).path).rsplit("/", 1)[-1].lower(), []))
        else:
            if self.family(h):
                groups.append(self.by_pathq.get(n.split("/", 1)[1] if "/" in n else "", []))
                if self.path_fallback:
                    # the same file asked for with another query string (a version stamp, or Drupal's "include=" list)
                    bare = n.split("?")[0]
                    groups.append(self.by_norm.get(bare, []))
                    groups.append(self.by_pathq.get(bare.split("/", 1)[1] if "/" in bare else "", []))
                    groups.append(self.by_path.get(bare.split("/", 1)[1] if "/" in bare else "", []))
                    if SIZED.search(sp.path) and not any(groups):
                        # this size of the picture was never captured: another saved size of the same picture, the nearest in width
                        want = SIZED.search(sp.path).group(2)
                        want = int(want) if want else 10 ** 6
                        def width(r):
                            m = SIZED.search(urlsplit(r["url"]).path)
                            return int(m.group(2)) if m and m.group(2) else 10 ** 6
                        others = sorted(self.by_stem.get(stem_of(bare), []), key=lambda r: (width(r) < want, abs(width(r) - want), -int(r["ts"])))
                        groups.append(others)
            if self.versioned_css and self.family(h) and VERCSS.search(sp.path):
                # this version of the style sheet was never captured: the same file as captured under another version number
                groups.append(self.by_verpath.get(VERCSS.sub(r"/css/#/", sp.path.lower()), []))
            if h in self.storage:
                groups.append(self.by_name.get(unquote(sp.path).rsplit("/", 1)[-1].lower(), []))
        out, seen = [], set()
        for g in groups:
            for r in distinct(prefer(g)) if g else []:
                k = (r["ts"], r["url"])
                if k not in seen:
                    seen.add(k)
                    out.append(r)
        sibling = self.cfg.get("sibling")
        if not out and sibling and self.family(h):
            # an agency sub-site asking for one of the agency's shared files, never captured under its own name:
            # the same path at the agency's main address, nearest capture to the day before the cut
            su = "http://" + sibling + sp.path + ("?" + sp.query if sp.query else "")
            out.append(dict(ts=min(TARGET[:8], self.cut[:8]) + "000000", url=su, mime="", status="200", digest=su, length=1))
        if not out and h in self.extra:
            # not in the index files we hold: ask the Wayback Machine for its nearest capture to the day before the cut
            out.append(dict(ts=TARGET[:8] + "000000", url=u, mime="", status="200", digest=u, length=1))
        return out

    def where(self, r):
        """the path a captured file gets (own sites at the root, outside storage under _ext/)"""
        h = host_of(r["url"])
        p = file_path(r["url"], r["mime"])
        return p if self.family(h) else "_ext/" + h + "/" + p


# ------------------------------------------------------------------ pages
def page_candidates(cfg, ed, idx):
    skip = re.compile(cfg["skip_paths"], re.I)
    keepq = re.compile(cfg["keep_query"]) if cfg.get("keep_query") else None
    since = cfg.get("since", "")
    skip_hosts = tuple(cfg.get("skip_hosts", ()))
    out = {}
    for key, rows in idx.items():
        if not key.startswith(ed["keyroot"] + "/"):
            continue
        path = key.split(")", 1)[1]
        if "?" in path:
            path, query = path.split("?", 1)
            if not (keepq and keepq.match(query)) or path.strip("/") == "":
                continue                 # numbered list pages only; "/?page=3" is the home page again
        if skip.search(path) or JUNK.search(key) or DOC_EXT.search(path):
            continue
        if os.path.splitext(path)[1].lower() not in ("", ".html", ".htm", ".aspx", ".php", ".cfm", ".asp", ".shtml", ".jsp"):
            continue                 # addresses crawlers made up from script text (".../beforeactivate._change", ".../Microsoft.XMLDOM")
        good = [r for r in rows if r["status"] == "200" and "html" in r["mime"] and r["ts"] < ed["cut"] and r["length"] >= 1100 and r["ts"] >= since
                and not (skip_hosts and host_of(r["url"]) in skip_hosts)]
        if path == "/" and cfg.get("home_before"):
            good = [r for r in good if r["ts"] < cfg["home_before"]]
        if good:
            out[key] = good
    # "/a.cfm?id=1" is written into a folder "a.cfm/": the bare "/a.cfm", an empty template of the same script, would take
    # that name as a file and shut every numbered page out
    for bare in {k.split("?", 1)[0] for k in out if "?" in k}:
        out.pop(bare, None)
    return out


def one_per_file(cands):
    """Two index addresses can be written to one file ("/a" and "/a.html", or names differing only in letter case on
    this disk). Left apart, the file holds one address's copy and the banner can name the other's. Pool their
    captures under the shortest address, so that one capture is chosen for the file and named on it."""
    groups = {}
    for key, rows in cands.items():
        groups.setdefault(local_path(prefer(rows)[0]["url"], "text/html").lower(), []).append(key)
    return {min(keys, key=lambda k: (len(k), k)): sorted((r for k in keys for r in cands[k]), key=lambda r: r["ts"]) for keys in groups.values()}


def fits(ed, b):
    """does this copy belong to the edition (childreninadversity.gov has an older and a newer site at one address)"""
    if ed["which"] == "old":
        return is_sitefinity(b)
    if ed["which"] == "new":
        return not is_sitefinity(b)
    return True


def choose_page(ed, good, strict=False):
    tried = []
    for r in distinct(prefer(good))[:9]:
        b, ts = raw(r["ts"], r["url"])
        why = page_ok(b, strict)
        if not why and b"The link you just requested is no longer" in b:
            why = "a notice that the link is no longer available"
        if not why and (b"Apache2 Ubuntu Default Page" in b or b"This domain has expired" in b):
            why = "a server's default page or an expired-domain notice"
        if not why and ed.get("reject") and re.search(ed["reject"], b):
            why = "a copy carrying inserted spam links"
        if not why and ts >= ed["cut"]:
            why = "the Wayback Machine served a copy from after the cut-off"
        if not why and not fits(ed, b):
            why = "belongs to the other edition"
        tried.append([r["ts"], len(b) if b else 0, why])
        if not why:
            return b, ts, r, tried
    return None, None, None, tried


def later_copy(ed, good, chosen_ts, strict=False):
    """a good copy captured after January 19, 2025, if there is one, and whether its text reads differently"""
    if chosen_ts >= TARGET or ed["cut"] <= TARGET:
        return None
    after = [r for r in good if r["ts"] >= TARGET]
    for r in distinct(after[::-1])[:3]:
        b, ts = raw(r["ts"], r["url"])
        if not page_ok(b, strict) and ts < ed["cut"] and fits(ed, b):
            return dict(ts=ts, url=r["url"], bytes=len(b), _b=b)
    return None


def do_pages(cfg, idx, man):
    site_dir = os.path.join(DATA, cfg["key"])
    strict = bool(cfg.get("strict_pages"))
    for ed in cfg["editions"]:
        cands = one_per_file(page_candidates(cfg, ed, idx))
        print(cfg["key"], ed["name"], "page addresses to look at:", len(cands), flush=True)

        def one(item):
            key, good = item
            b, ts, r, tried = choose_page(ed, good, strict)
            if b is None:
                return key, None, tried
            path = local_path(r["url"], "text/html")
            try:
                keep(os.path.join(site_dir, "raw", "pages", ed["name"], path), b, r["ts"], r["url"])
            except OSError:
                return key, None, [[r["ts"], 0, "address clashes with another file's folder"]]
            rec = dict(edition=ed["name"], key=key, url=r["url"], ts=ts, asked=r["ts"], path=path, bytes=len(b), first_after=r["ts"] >= TARGET,
                       captures=len(good), tried=len(tried))
            lc = later_copy(ed, good, r["ts"], strict)
            if lc:
                lb = lc.pop("_b")
                a, z = text_lines(b), text_lines(lb)
                lc["differs"] = (not reads_same(a, z)) if strict else (a != z)
                rec["later"] = lc
            return key, rec, tried

        done = 0
        with cf.ThreadPoolExecutor(WORKERS) as ex:
            for key, rec, tried in ex.map(one, sorted(cands.items())):
                if rec:
                    man["pages"][ed["name"] + "|" + key] = rec
                else:
                    man["page_failures"][ed["name"] + "|" + key] = dict(edition=ed["name"], key=key, why=tried[-1][2] if tried else "nothing to try", captures=len(cands[key]))
                done += 1
                if done % 100 == 0:
                    print("  ", ed["name"], done, "of", len(cands), flush=True)
        json.dump(man, open(os.path.join(site_dir, "manifest.json"), "w"))


# ------------------------------------------------------------------ files that pages use
def refs_in_page(b, base, cfg):
    soup = BeautifulSoup(b, "html.parser")
    out = []
    for t in soup.find_all(True):
        n = t.name
        for a in ("src", "data-src", "data-lazy-src", "data-lazyload", "data-original", "poster", "data-bg", "data-bg-url"):
            v = t.get(a)
            # Slider Revolution writes background placement ("p:center top;") into data-bg; that is not an address
            if v and not v.startswith("p:") and (n in ("img", "source", "video", "audio") or a != "src"):
                out.append(urljoin(base, v.strip()))
        for a in ("srcset", "data-srcset"):
            for part in (t.get(a) or "").split(","):
                if part.strip():
                    out.append(urljoin(base, part.strip().split()[0]))
        if n == "link" and t.get("href"):
            rel = " ".join(t.get("rel") or []).lower()
            if "stylesheet" in rel or "icon" in rel or "apple-touch" in rel or (rel == "preload" and (t.get("as") or "") in ("font", "image", "style")):
                out.append(urljoin(base, t["href"].strip()))
        if n == "script" and t.get("src") and cfg["scripts"] == "local":
            out.append(urljoin(base, t["src"].strip()))
        if n == "a" and t.get("href"):
            h = urljoin(base, t["href"].strip().split("#")[0])
            sp = urlsplit(h)
            if sp.scheme in ("http", "https") and (DOC_EXT.search(sp.path) or sp.path.lower().endswith(IMG_EXT)):
                out.append(h)
        if t.get("style"):
            out += [urljoin(base, m) for m in css_urls(t["style"])]
    for st in soup.find_all("style"):
        out += refs_in_css(st.get_text(), base)
    return [u for u in out if urlsplit(u).scheme in ("http", "https")]


def refs_in_css(text, base):
    out = [urljoin(base, m) for m in css_urls(text)]
    out += [urljoin(base, m) for m in CSSIMPORT.findall(text)]
    return [u.split("#")[0] for u in out if urlsplit(u).scheme in ("http", "https")]


def do_files(cfg, idx, man):
    site_dir = os.path.join(DATA, cfg["key"])
    res = Resolver(cfg, idx)
    refs, files, fails = man["refs"], man["files"], man["file_failures"]
    held_pages = {norm(r["url"]) for r in man["pages"].values()}
    for n in [n for n, p in refs.items() if p is None]:      # failures are looked at again each run (copies are cached, so this is cheap)
        del refs[n]
        fails.pop(n, None)
    for n, p in list(refs.items()):                         # web-font style sheets once kept without a file ending: look them up again
        if p and p.startswith("_ext/fonts.googleapis.com/") and not p.endswith(".css"):
            del refs[n]
            files.pop(p, None)

    def fetch_one(u):
        """pick, check and keep the capture for address u; returns (reqkey, record or None, reason)"""
        n = norm(u)
        h = host_of(u)
        if not res.holds(h):
            return n, None, "other site"
        cands = res.candidates(u)
        if not cands:
            return n, None, "never captured"
        is_doc = bool(DOC_EXT.search(urlsplit(u).path))
        last = "not tried"
        for r in cands[:(12 if is_doc else 6)]:
            b, ts = raw(r["ts"], r["url"])
            ext = os.path.splitext(file_path(r["url"], r["mime"]))[1].lower()
            why = doc_ok(b, r["url"]) if is_doc else asset_ok(b, ext)
            if not why and ts >= res.cut:
                why = "the Wayback Machine served a copy from after the cut-off"
            if not why:
                p = res.where(r)
                try:
                    keep(os.path.join(site_dir, "raw", "files", p), b, r["ts"], r["url"])
                except OSError:
                    last = "address clashes with another file's folder"
                    continue
                return n, dict(path=p, url=r["url"], ts=ts, asked=r["ts"], bytes=len(b), mime=r["mime"], doc=is_doc, first_after=r["ts"] >= TARGET), ""
            last = why
        return n, None, last

    def pending(urls):
        out = []
        for u in urls:
            n = norm(u.split("#")[0])
            if n and n not in refs and n not in held_pages and n not in {x[0] for x in out}:
                out.append((n, u.split("#")[0]))
        return out

    queue = []
    for rec in man["pages"].values():
        b = open(os.path.join(site_dir, "raw", "pages", rec["edition"], rec["path"]), "rb").read()
        queue += refs_in_page(b, rec["url"], cfg)
    for p, rec in list(files.items()):          # style sheets already held: what they use may not have been looked up yet
        if p.endswith(".css"):
            queue += refs_in_css(open(os.path.join(site_dir, "raw", "files", p), "rb").read().decode("utf-8", "replace"), rec["url"])
    rounds = 0
    while queue and rounds < 6:
        rounds += 1
        todo = pending(queue)
        print(cfg["key"], "round", rounds, "files to look up:", len(todo), flush=True)
        queue = []
        with cf.ThreadPoolExecutor(WORKERS) as ex:
            for i, (n, rec, why) in enumerate(ex.map(lambda x: fetch_one(x[1]), todo)):
                u = todo[i][1]
                if rec:
                    refs[n] = rec["path"]
                    files[rec["path"]] = rec
                    if rec["path"].endswith(".css"):
                        try:
                            css = open(os.path.join(site_dir, "raw", "files", rec["path"]), "rb").read().decode("utf-8", "replace")
                        except OSError:
                            css = ""
                        queue += refs_in_css(css, rec["url"])
                else:
                    refs[n] = None
                    fails[n] = dict(url=u, why=why)
                if (i + 1) % 200 == 0:
                    print("  ", i + 1, "of", len(todo), flush=True)
        json.dump(man, open(os.path.join(site_dir, "manifest.json"), "w"))

    # every document the index holds an address for, whether or not a kept page links to it
    docs = []
    for rows in idx.values():
        for r in rows:
            if r["status"] == "200" and DOC_EXT.search(urlsplit(r["url"]).path) and res.holds(host_of(r["url"])) and r["ts"] < res.cut and r["ts"] >= res.since and host_of(r["url"]) not in res.skip_hosts:
                docs.append(r["url"])
                break
    todo = pending(docs)
    print(cfg["key"], "documents not yet held:", len(todo), flush=True)
    with cf.ThreadPoolExecutor(WORKERS) as ex:
        for i, (n, rec, why) in enumerate(ex.map(lambda x: fetch_one(x[1]), todo)):
            u = todo[i][1]
            if rec:
                refs[n] = rec["path"]
                files[rec["path"]] = rec
            else:
                refs[n] = None
                fails[n] = dict(url=u, why=why)
            if (i + 1) % 50 == 0:
                print("  ", i + 1, "of", len(todo), flush=True)
    json.dump(man, open(os.path.join(site_dir, "manifest.json"), "w"))


def do_pdfs(cfg, idx, man):
    """PDFs served from a handler address (Document.aspx?Id=61, /proxy/Document.93.aspx) rather than a .pdf name: the index
    labels them application/pdf. Addresses are compared without the session code; the newest whole PDF is kept under docs/."""
    site_dir = os.path.join(DATA, cfg["key"])
    res = Resolver(cfg, idx)
    sess = man.setdefault("sessrefs", {})
    groups = {}
    for rows in idx.values():
        for r in rows:
            if r["status"] == "200" and r["mime"].split(";")[0].strip().lower() == "application/pdf" and not DOC_EXT.search(urlsplit(r["url"]).path) \
                    and res.holds(host_of(r["url"])) and r["ts"] < res.cut and r["ts"] >= res.since and host_of(r["url"]) not in res.skip_hosts:
                groups.setdefault(norm(strip_sess(r["url"])), []).append(r)
    todo = [(k, sorted(v, key=lambda r: r["ts"], reverse=True)) for k, v in groups.items() if k not in sess]
    print(cfg["key"], "PDFs at handler addresses:", len(groups), "to fetch:", len(todo), flush=True)

    def one(item):
        k, rows = item
        for r in rows[:8]:
            b, ts = raw(r["ts"], r["url"])
            if b is not None and ts < res.cut and b[:1024].find(b"%PDF-") >= 0 and not doc_ok(b, "x.pdf"):
                p = "docs/" + file_path(strip_sess(r["url"]), "application/pdf").lstrip("/")
                if not p.lower().endswith(".pdf"):
                    p += ".pdf"
                keep(os.path.join(site_dir, "raw", "files", p), b, r["ts"], r["url"])
                return k, dict(path=p, url=strip_sess(r["url"]), ts=ts, asked=r["ts"], bytes=len(b), mime="application/pdf", doc=True, first_after=False), ""
        return k, None, "no whole PDF in the newest captures"
    with cf.ThreadPoolExecutor(WORKERS) as ex:
        for i, (k, rec, why) in enumerate(ex.map(one, todo)):
            if rec:
                sess[k] = rec["path"]
                man["files"][rec["path"]] = rec
            else:
                man["file_failures"][k] = dict(url="http://" + k, why=why)
            if (i + 1) % 100 == 0:
                print("  ", i + 1, "of", len(todo), flush=True)
    json.dump(man, open(os.path.join(site_dir, "manifest.json"), "w"))
    print(cfg["key"], "handler PDFs held:", len(sess), flush=True)


def main(site, phases=("pages", "files")):
    cfg = SITES[site]
    idx = load_index([os.path.join(DATA, "index", f) for f in cfg["index"]])
    mf = os.path.join(DATA, site, "manifest.json")
    man = json.load(open(mf)) if os.path.exists(mf) else dict(pages={}, page_failures={}, refs={}, files={}, file_failures={})
    os.makedirs(os.path.join(DATA, site), exist_ok=True)
    t0 = time.time()
    if "pages" in phases:
        man.update(pages={}, page_failures={})
        do_pages(cfg, idx, man)
        print("pages held:", len(man["pages"]), "no good copy:", len(man["page_failures"]), flush=True)
    if "files" in phases:
        do_files(cfg, idx, man)
        print("files held:", len(man["files"]), "not held:", len(man["file_failures"]), flush=True)
    if "pdfs" in phases:
        do_pdfs(cfg, idx, man)
    print("done in %.0f min" % ((time.time() - t0) / 60))


if __name__ == "__main__":
    main(sys.argv[1], tuple(sys.argv[2:]) or ("pages", "files"))
