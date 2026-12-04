"""What was observed about the five sites added on December 4, 2026, for their About pages.

Every statement is an observation of Wayback Machine captures, with the date of the capture. Dates and times are UTC.
The captures do not say who changed or closed a site, or why, and neither do these texts.
"""
from .core import day, utc


def pl(n, word):
    return "%s %s%s" % ("{:,}".format(n), word, "" if n == 1 else "s")


OLDER_LOOK = ("<li><b>More than one design.</b> A page shows the newest good copy of its address, so pages the site stopped linking to years ago are here "
              "in the design the site had when they were last captured. They are part of the same site, not a separate edition.</li>")
LISTS = ("<li><b>Filtered lists and the site's own search.</b> Lists narrowed or sorted by a filter, and search results, were made by the site for each visitor. "
         "They are not included; a link to one opens the Wayback Machine, which may or may not have a copy. The search box on each page searches this copy instead.</li>")
PAGED = ("<li><b>Numbered list pages.</b> %s of the site's numbered list pages (page 2, page 3 and so on of a list) were captured and are included; "
         "a link to a list page that was never captured opens the Wayback Machine.</li>")
SIGNIN = "<li><b>Signing in, forms and newsletters.</b> Sign-in, comment, contact and newsletter forms do not work here.</li>"
NOT_WHY = " These are observations of the captured text; the captures do not say who made the changes or why."


def paged(S):
    return sum(1 for k in S.man["pages"] if "?" in k)


def f_urban(S, n):
    return dict(
        lede="A rebuilt copy of urban-links.org, USAID's Urban Links website, made from copies the Wayback Machine saved.",
        project="Urban Links (urban-links.org) was USAID's website about its work in cities. Its home page copy of January 19, 2025 says: \"USAID works with partner countries to "
                "address the challenges and opportunities of urbanization across all of the regions in which we work\", and its menu led to About USAID's Urban Work, What We Do, "
                "Projects, Resources and News. Its earliest home page in the Wayback Machine, from December 7, 2016, is titled \"USAID is Making Cities Work\". "
                "This rebuild keeps its pages and documents readable now that the address no longer shows them. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of a working page of this site is from February 3, 2025, 04:48 UTC. Its capture of the home page on February 5, 2025, 19:25 UTC "
              "is a page titled \"Pantheon | Site Locked\" that reads \"This site is locked. Please contact the administrator for access.\" "
              "Captures of the home page from July 19, 2025 on are \"not found\" errors.",
        missing=OLDER_LOOK + LISTS + SIGNIN,
        changes=URBAN_CHANGES,
        built="The site ran on WordPress (its last pages name WordPress 6.7.1). Pages are kept as captured, with the scripts that came from the site itself and that the Wayback Machine holds; "
              "scripts from other companies (sharing buttons, visitor counting) are left out, and anything those scripts drew on a page does not appear.")


def f_land(S, n):
    return dict(
        lede="A rebuilt copy of land-links.org, USAID's LandLinks website on land tenure and property rights, made from copies the Wayback Machine saved.",
        project="LandLinks (land-links.org) described itself in the title of its home page as \"USAID's knowledge sharing platform focused on land tenure and property rights\" "
                "(home page copy of %s)" % day(home_ts(S)) + ". Its earliest home page in the Wayback Machine, from October 18, 2016, says \"LandLinks was created by E3/Land, a USAID Office "
                "dedicated to improving land and resource governance and strengthening property rights\". The site held country profiles, project pages, a document library, "
                "research publications, issue briefs, blog posts and events. This rebuild keeps them readable now that the address no longer shows them. "
                "It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of a working page of this site is from February 5, 2025, 18:55 UTC. Forty-two seconds later, at 18:56 UTC, it captured from the site "
              "(at the address of one of its images) a page titled \"Pantheon | Site Locked\" that reads \"This site is locked. Please contact the administrator for access.\"; "
              "its captures of the home page on February 24 and April 24, 2025 are that same page. Captures of the home page from February 8, 2026 on are \"not found\" errors.",
        missing=OLDER_LOOK + LISTS + SIGNIN +
                "<li><b>Pages that never closed.</b> The site's pages, as it served them, end without the usual closing tags; that is how the site was built, not a sign of a copy cut short.</li>",
        changes=LAND_CHANGES,
        built="The site ran on WordPress (its last pages name WordPress 6.7.1). Pages are kept as captured, with the scripts that came from the site itself and that the Wayback Machine holds; "
              "scripts from other companies (a mapping service, sharing buttons, visitor counting) are left out, and anything those scripts drew on a page does not appear.")


def f_edu(S, n):
    return dict(
        lede="A rebuilt copy of edu-links.org, USAID's EducationLinks website, made from copies the Wayback Machine saved.",
        project="EducationLinks (edu-links.org) described itself this way: \"Created by USAID, EducationLinks provides resources to help you design and manage better education programs\" "
                "(home page copy of January 5, 2025). Its About page says it was \"created by USAID's Center for Education\" and was \"open to everyone, but its content is tailored to those engaged "
                "in maximizing education development outcomes such as country partners, the donor community, USAID staff, implementing partners and all development practitioners\". "
                "It held a resource library, learning blogs, events, announcements and topic pages. Every page carried this line: \"The information provided on this website is not official "
                "U.S. government information and does not represent the views or positions of the U.S. Agency for International Development or the U.S. Government.\" "
                "This rebuild keeps the site readable now that the address no longer shows it. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of a working page of this site is from January 30, 2025, 15:33 UTC. Its last full copy of the home page is from January 5, 2025; its next capture "
              "of the home page, on January 29, 2025, 06:13 UTC, is a \"403 Forbidden\" error, and so are its captures of February 1, 2025. Later captures of the address are errors too "
              "(403, 401, 503 and, from May 2026, 502). <b>Before 2019 the address edu-links.org showed other, unrelated sites</b> (the Wayback Machine's captures of its home page in 2017 are "
              "a web hosting company's placeholder page); nothing captured before January 1, 2019 is used here. The Wayback Machine's earliest copy of an EducationLinks page is from May 11, 2019.",
        missing=LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN +
                "<li><b>Few captures from the last days.</b> The Wayback Machine captured only a few dozen pages of this site between January 20 and January 30, 2025, so for nearly every page the copy here is the only recent one.</li>",
        changes=EDU_CHANGES,
        built="The site ran on Drupal (its last pages name Drupal 10). Pages are kept as captured, with the scripts and style sheets that came from the site itself and that the Wayback Machine holds; "
              "scripts from other companies (visitor counting, sharing buttons, pop-ups) are left out, and anything those scripts drew on a page does not appear.")


def f_resilience(S, n):
    return dict(
        lede="A rebuilt copy of resiliencelinks.org, the ResilienceLinks website guided by USAID's Center for Resilience, made from copies the Wayback Machine saved.",
        project="ResilienceLinks (resiliencelinks.org) described itself this way: \"Resiliencelinks provides an empowering learning space for humanitarian and development professionals "
                "working to help people thrive beyond crisis\" (home page copy of December 7, 2024). Its About page says: \"The vision for ResilienceLinks is guided by USAID's Center for Resilience "
                "and managed by the Feed the Future Knowledge, Data, Learning and Training Activity.\" It held resources, events, training, and pages on countries, regions and the sources of resilience. "
                "This rebuild keeps the site readable now that the address no longer shows it. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of a working page of this site is from %s. From February 4, 2025 on, its captures of the site's pages are errors that read \"Error 502. No route known for resiliencelinks.org\"; the most recent is from October 23, 2026. "
              "The site's bare address forwarded visitors to its home page at /home, and the copy of that page is the front page here. An older home page, captured at the bare address in 2020 and 2021, "
              "is not shown here; <a href=\"https://web.archive.org/web/2021*/resiliencelinks.org/\">the Wayback Machine has it</a>. "
              "The Wayback Machine's first copy of the site's home page is from May 10, 2020." % utc(last_page(S)),
        missing=LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN,
        changes=RESILIENCE_CHANGES,
        built="The site ran on Drupal (its last pages name Drupal 10). Pages are kept as captured, with the scripts and style sheets that came from the site itself and that the Wayback Machine holds; "
              "scripts from other companies (visitor counting, sharing buttons, pop-ups) are left out, and anything those scripts drew on a page does not appear.")


def f_learninglab(S, n):
    return dict(
        lede="A rebuilt copy of usaidlearninglab.org, the USAID Learning Lab website, made from copies the Wayback Machine saved.",
        project="USAID Learning Lab (usaidlearninglab.org) described itself on its About page as a place to \"find valuable information and learn from experts and peers at any time, from anywhere, "
                "all in one place\", with \"tips, tools, and reflections from partners and donors across the development community on how to achieve better development outcomes through "
                "Collaborating, Learning and Adapting (CLA), monitoring and evaluation\". An earlier copy of that page says \"Learning Lab is USAID's platform for generating and sharing information, "
                "tools, and resources on how development practitioners can work together to integrate learning throughout USAID's Program Cycle.\" The site held three toolkits "
                "(Collaborating, Learning and Adapting; Monitoring; Evaluation), a resource library, the Lab Notes blog, events and community pages. "
                "This rebuild keeps the site readable now that the address no longer shows it. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of a working page of this site is from January 31, 2025, 08:31 UTC, and its last full copy of the home page from January 29, 2025, 06:33 UTC. "
              "At 21:30 UTC on January 31, 2025 it captured from the site a page reading \"401 Authorization Required\", and its captures of the home page from February 1, 2025 on show that page and, "
              "from March 13, 2025, a \"502\" error (most recently on October 24, 2026). The Wayback Machine's first copy of the site's home page is from February 5, 2013.",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN +
                "<li><b>Member profiles and print views.</b> The site had a profile page for each member and \"print\" and \"send by email\" versions of its pages. They are left out of this copy on purpose.</li>",
        changes=LEARNINGLAB_CHANGES,
        built="The site ran on Drupal (its last pages name Drupal 10). Pages are kept as captured, with the scripts and style sheets that came from the site itself and that the Wayback Machine holds; "
              "scripts from other companies (visitor counting, sharing buttons, pop-ups) are left out, and anything those scripts drew on a page does not appear. E-mail addresses that the site's host had hidden behind a script are written out again, as visitors saw them.")


def home_ts(S):
    """when the copy of the home page shown here was captured"""
    hk = "main|" + (S.cfg.get("home") or (S.cfg["editions"][0]["keyroot"] + "/"))
    return S.man["pages"][hk]["ts"]


def last_page(S):
    """the newest capture among the copies held and the later copies compared"""
    ts = [r["ts"] for r in S.man["pages"].values()] + [r["later"]["ts"] for r in S.man["pages"].values() if r.get("later")]
    return max(ts)


def changes_generic(S, n, home_text):
    """what the copies from January 20, 2025 on show, in general terms, plus what was seen on the home page"""
    parts = []
    total = sum(n["pages"].values())
    later = n["later_differs"] + n["later_same"]
    if later:
        parts.append("The Wayback Machine holds a copy from January 20, 2025 or later for %s of the %s here. For %s that later copy reads differently from the one shown, and for %s it reads the same. "
                     "A difference is often small: a list of recent items that moved on, a date, a count. The notice at the top of each such page links to the later copy so the two can be compared."
                     % ("{:,}".format(later), pl(total, "page"), "{:,}".format(n["later_differs"]), "{:,}".format(n["later_same"])))
    else:
        parts.append("None of the pages here has a good copy from January 20, 2025 or later to compare with.")
    if home_text:
        parts.append(home_text)
    return "<p>" + " ".join(parts) + NOT_WHY + "</p>"


# From a line-by-line comparison of each home page's copy shown here with its last good copy, and a tally of the lines
# that differ between the copies shown and the later copies across each site (December 4, 2026).
URBAN_HOME = ("The home page's last copy (February 3, 2025, 04:08 UTC) reads the same as the one shown here (January 19, 2025, 07:00 UTC).")
LAND_HOME = ("On the home page, the menu item \"About Us\" is in every capture through February 3, 2025, 03:45 UTC and in none from February 4, 2025, 14:29 UTC on; "
             "nothing else in the home page's text differs between the copy shown here (January 13, 2025) and its last copy (February 4, 2025, 21:16 UTC). "
             "On most other pages the difference is in a list of post titles that the site showed on every page, which changed as new posts were published.")
EDU_HOME = ("The home page has no copy later than the one shown here (January 5, 2025, 03:27 UTC).")
RESILIENCE_HOME = ("The home page's last copy (February 2, 2025, 00:07 UTC) differs from the one shown here (December 28, 2024, 04:04 UTC) only in the year of its copyright line. "
                   "A changed copyright year alone is not counted as reading differently.")
LEARNINGLAB_HOME = ("Between the home page copy shown here (January 16, 2025, 08:33 UTC) and its last copy (January 29, 2025, 06:33 UTC) the only differences are in its list of "
                    "newest posts, where posts dated January 15 and January 16, 2025 appear in the later copy.")


def _with_changes(f, home):
    def g(S, n):
        d = f(S, n)
        d["changes"] = changes_generic(S, n, home)
        return d
    return g


URBAN_CHANGES = LAND_CHANGES = EDU_CHANGES = RESILIENCE_CHANGES = LEARNINGLAB_CHANGES = ""
FACTS = {
    "urban-links": _with_changes(f_urban, URBAN_HOME),
    "land-links": _with_changes(f_land, LAND_HOME),
    "edu-links": _with_changes(f_edu, EDU_HOME),
    "resiliencelinks": _with_changes(f_resilience, RESILIENCE_HOME),
    "usaidlearninglab": _with_changes(f_learninglab, LEARNINGLAB_HOME),
}
