"""Menus that a site drew in the browser from its own XML data files with XSL style sheets (egypt.usaid.gov).

The Wayback Machine holds the data files but none of the style sheets, so the same entries are written into the page
here, in the markup that the site's own CSS and scripts expect. The data files, and the captures they came from, are
in tsr/extra/<site>/:
  HomePageXML.xml  captured February 16, 2013, 14:11:02 UTC  (top menu, side menu, programs list)
  footer.xml       captured February 16, 2013, 14:10:22 UTC  (footer links)
"""
import os, re
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

EXTRA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extra")
CALL = re.compile(r"^\s*draw(TopMenu|SideNav|Programs|Footer)\(\);?\s*$")
HOME = "/en/pages/default.aspx"


def load(key, name):
    with open(os.path.join(EXTRA, key, name), encoding="utf-8-sig") as fh:
        return ET.fromstring(fh.read().encode("utf-8"))


def item(soup, title, href=None, cls=None):
    li = soup.new_tag("li")
    if cls:
        li["class"] = cls
    a = soup.new_tag("a", href=(href or "#").strip())
    a.string = title.strip()
    li.append(a)
    return li


def draw(soup, key, url):
    for s in soup.find_all("script"):
        if not s.get("src") and CALL.match(s.get_text()):
            s.decompose()
    home = load(key, "HomePageXML.xml")
    path = urlsplit(url).path.lower()
    menus = home.find("SiteMap").findall("MenuHeader")

    def inside(menu):
        return any(urlsplit(x.get("URL", "").strip()).path.lower() == path for x in menu.findall("SubMenu"))

    def folder(menu):
        return {urlsplit(x.get("URL", "")).path.lower().split("/")[2] for x in menu.findall("SubMenu")
                if urlsplit(x.get("URL", "")).path.count("/") > 2} - {"pages"}

    current = next((m for m in menus if inside(m)), None)
    if current is None and path != HOME:
        current = next((m for m in menus if any("/%s/" % f in path for f in folder(m))), None)

    top = soup.find(id="navigationArea")
    if top is not None:
        ul = soup.new_tag("ul", id="Menu1")
        ul["class"] = "MM"
        ul.append(item(soup, "Home", HOME, "current" if path == HOME else None))
        for m in menus:
            li = item(soup, m.get("Title"), m.get("URL"), "current" if m is current else None)
            sub = soup.new_tag("ul")
            for x in m.findall("SubMenu"):
                sub.append(item(soup, x.get("Title"), x.get("URL")))
            li.append(sub)
            ul.append(li)
        top.clear()
        top.append(ul)
        top.append("\n")          # c_smartmenus.js waits to start until something follows the list

    side = soup.find(id="sideNavList")
    if side is not None and current is not None:
        ul = soup.new_tag("ul")
        for x in current.findall("SubMenu"):
            here = urlsplit(x.get("URL", "").strip()).path.lower() == path
            ul.append(item(soup, x.get("Title"), x.get("URL"), "selected" if here else None))
        side.clear()
        side.append(ul)
        head = soup.find(id="sideNavTTL")
        if head is not None:
            head.string = current.get("Title").strip()

    progs = soup.find(id="programsCarousel")
    if progs is not None:
        ul = soup.new_tag("ul", id="mycarousel")
        ul["class"] = "jcarousel-skin-tango"
        for p in home.find("Programs").findall("Program"):
            li = soup.new_tag("li")
            link = p.get("ItemURL", "#").strip()
            # the "no photo" placeholder was never saved; leave the picture out rather than show a broken one
            if p.get("ImageURL") and "NoPhotoAvailable" not in p.get("ImageURL"):
                li.append(soup.new_tag("img", src=p.get("ImageURL").strip(), alt=""))
            box = soup.new_tag("div")
            h = soup.new_tag("h6")
            a = soup.new_tag("a", href=link)
            a.string = p.get("Title", "").strip()
            h.append(a)
            box.append(h)
            text = soup.new_tag("p")
            text.string = p.get("Summary", "").strip()
            box.append(text)
            li.append(box)
            ul.append(li)
        progs.clear()
        progs.append(ul)

    foot = soup.find(id="footerArea")
    if foot is not None:
        foot.clear()
        for group in load(key, "footer.xml").findall("Parent"):
            ul = soup.new_tag("ul")
            for c in group.findall("Child"):
                ul.append(item(soup, c.get("Title"), c.get("URL"), c.get("class")))
            foot.append(ul)
