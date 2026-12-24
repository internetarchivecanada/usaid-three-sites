"""Accessibility repairs to captured pages, for sites with repair_access=True.

Only what can be said truthfully from the page itself: its language, names for controls and icons whose purpose is
known. Photos the original left without a description stay that way; we do not invent descriptions.
"""

import re

ES = {"de", "la", "el", "los", "las", "para", "con", "una", "por", "del", "que", "en"}
EN = {"the", "of", "and", "to", "for", "with", "is", "on", "that", "are", "this", "by"}

# image file name -> (English, Spanish)
ICONS = {
    "font-increase.png": ("Increase text size", "Aumentar el tamaño del texto"),
    "font-decrease.png": ("Decrease text size", "Reducir el tamaño del texto"),
    "logo-usaid-elsalvador.png": ("USAID/El Salvador", "USAID/El Salvador"),
    "logo-usaid-elsalvador-es.png": ("USAID/El Salvador", "USAID/El Salvador"),
    "download_acrobat.gif": ("Download Adobe Acrobat Reader", "Descargar Adobe Acrobat Reader"),
    "icpdf.gif": ("PDF file", "Archivo PDF"),
    "icgen.gif": ("File", "Archivo"),
    "facebook.png": ("Share on Facebook", "Compartir en Facebook"),
    "facebookicon.jpg": ("Facebook", "Facebook"),
    "linkedin.png": ("Share on LinkedIn", "Compartir en LinkedIn"),
    "mixx.png": ("Share on Mixx", "Compartir en Mixx"),
    "myspace.png": ("Share on Myspace", "Compartir en Myspace"),
    "live.png": ("Share on Windows Live", "Compartir en Windows Live"),
    "icio.png": ("Share on Delicious", "Compartir en Delicious"),
    "del.png": ("Share on Delicious", "Compartir en Delicious"),
    "digg.png": ("Share on Digg", "Compartir en Digg"),
    "reddit.png": ("Share on Reddit", "Compartir en Reddit"),
    "yahoo.png": ("Share on Yahoo", "Compartir en Yahoo"),
    "google.png": ("Share on Google", "Compartir en Google"),
}
# field name -> (English, Spanish)
FIELDS = {
    "thekeyword": ("Search this site", "Buscar en este sitio"),
    "searchword": ("Search this site", "Buscar en este sitio"),
    "q": ("Search this site", "Buscar en este sitio"),
    "limit": ("Number of items per page", "Elementos por página"),
    "filter": ("Filter by title", "Filtrar por título"),
    "month": ("Month", "Mes"),
    "year": ("Year", "Año"),
}


def language(soup):
    """en, es or ar, judged from the words on the page."""
    body = soup.body or soup
    text = " ".join(s for s in body.find_all(string=True) if s.parent.name not in ("script", "style"))
    arabic = len(re.findall(r"[\u0600-\u06ff]", text))
    if arabic > len(re.findall(r"[A-Za-z]", text)):
        return "ar"
    words = re.findall(r"[a-záéíóúñ]+", text.lower())
    return "es" if sum(w in ES for w in words) > sum(w in EN for w in words) else "en"


def fix(soup):
    """Repair the page in place and return its language."""
    lang = (soup.html.get("lang") or "").strip() if soup.html else ""
    if not lang:
        lang = language(soup)
        if soup.html:
            soup.html["lang"] = lang
    i = 1 if lang.lower().startswith("es") else 0
    for img in soup.find_all("img"):
        name = (img.get("src") or "").split("?")[0].rsplit("/", 1)[-1].lower()
        if name not in ICONS:
            continue
        link = img.find_parent("a")
        beside = link is not None and link.get_text(strip=True)      # the link's own words already name it
        if not (img.get("alt") or "").strip():
            img["alt"] = "" if beside else ICONS[name][i]
    labelled = {t.get("for") for t in soup.find_all("label")}
    for f in soup.find_all(["input", "select", "textarea"]):
        if (f.get("type") or "text").lower() in ("hidden", "submit", "button", "image", "reset"):
            continue
        if f.get("aria-label") or f.get("aria-labelledby") or f.get("title") or f.find_parent("label"):
            continue
        if f.get("id") and f["id"] in labelled:
            continue
        if f.get("name") in FIELDS:
            f["aria-label"] = FIELDS[f["name"]][i]
    return lang
