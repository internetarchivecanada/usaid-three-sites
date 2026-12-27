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
DRG_CHANGES = GENDER_CHANGES = HMLINKS_CHANGES = ""


def f_drglinks(S, n):
    return dict(
        lede="A rebuilt copy of drglinks.org, USAID's DRGLinks website on democracy, human rights and governance, made from copies the Wayback Machine saved.",
        project="DRGLinks (drglinks.org) described itself this way: \"Our mission is to share good practices in democracy, human rights and governance programming around the world. USAID's DRGLinks is a resource for all democracy, human rights, governance and anti-corruption practitioners to learn, share knowledge, and create and implement successful, effective programs\" (About page copy). "
                "It held a resource library, articles, topics, events, training and the \"Facty Friday\" and learning-digest series. Every page said that its content was \"not official U.S. government information\". "
                "This rebuild keeps the site readable now that the address no longer answers. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of a working page of this site is from February 11, 2025, 09:41 UTC, and its last copy of the home page from February 7, 2025, 15:39 UTC; it holds no capture of the home page after that. "
              "A public name server returned no address for www.drglinks.org when checked on December 4, 2026.",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN,
        changes=DRG_CHANGES,
        built=BUILT_DRUPAL)


def f_genderlinks(S, n):
    return dict(
        lede="A rebuilt copy of genderlinks.org, USAID's GenderLinks website on gender equality, made from copies the Wayback Machine saved.",
        project="GenderLinks (genderlinks.org) described itself as \"a website developed for the Office of Gender Development (GenDev) within USAID\" and said it \"aims to increase knowledge sharing among USAID staff and the broader gender equality community in international development and humanitarian assistance\" (home page copy of January 19, 2025). "
                "It held a resource library, updates and events, and pages on USAID's sectors and its Gender Equality Policy. "
                "This rebuild keeps the site readable now that the address no longer shows it. It is not the live site and USAID did not make it.",
        dates="From February 1, 2025, 05:39 UTC to February 7, 2025 the Wayback Machine's captures of the home page are \"Access denied\" errors (HTTP 403). Its captures of May 13, 2025, 16:19 UTC onward are working copies again, and its last copy of a working page is from May 13, 2025, 17:12 UTC. "
              "Its home page captures from June 27, 2025 are very small pages (about 1 KB), the bare address showed a page titled \"Index of /\" in the copy of November 15, 2025, and its 2026 captures are redirects.",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN,
        changes=GENDER_CHANGES,
        built=BUILT_DRUPAL)


def f_healthmarketlinks(S, n):
    return dict(
        lede="A rebuilt copy of healthmarketlinks.org, the HEALTHMARKETlinks website for health market development, made from copies the Wayback Machine saved.",
        project="HEALTHMARKETlinks (healthmarketlinks.org) described itself this way: \"a platform created for like-minded stakeholders to encourage learning and knowledge sharing to evolve health market development dialogue and its impact on health outcomes\" and \"a USAID-hosted, program-managed site developed to be sustained beyond the life of any individual project\" (home page copy of January 18, 2025). "
                "It held pages on FHM Engage and the Healthy Markets Community of Practice, highlights and a resource library. "
                "This rebuild keeps it readable. It is not the live site and USAID did not make it.",
        dates="<b>The address now shows another organisation's website.</b> The Wayback Machine's copy of the home page of March 31, 2025, 00:04 UTC is the HEALTHMARKETlinks home page; its copy of April 24, 2025, 02:38 UTC is titled \"Home | ARNEC\", and it still read that way in the copy of April 14, 2026. "
              "In 2024 the www address (www.healthmarketlinks.org) also served pages of that other site, so no copy from the www address is used here. Nothing captured before January 1, 2024 is used. "
              "Pages captured after March 31, 2025 are not used.",
        missing=LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN,
        changes=HMLINKS_CHANGES,
        built=BUILT_DRUPAL)


BUILT_DRUPAL = ("The site ran on Drupal. Pages are kept as captured, with the scripts and style sheets that came from the site itself and that the Wayback Machine holds; "
                "scripts from other companies (visitor counting, sharing buttons, pop-ups) are left out, and anything those scripts drew on a page does not appear.")
DRG_HOME = ("The home page's text differs between the copy of January 17, 2025, 22:09 UTC and the next copy, January 20, 2025, 09:55 UTC: the topic \"Gender and Inclusive Development\" and an upcoming event (\"DRG E&L Talk Series: Canvassing the Gatekeepers - Increasing Women Voters' Turnout\", February 25, 2025) are in the first and not in the second. "
            "In the copy of January 31, 2025, 21:15 UTC the \"Training\" menu item is gone and the events area reads \"There are no upcoming events\". The home page text is the same in every copy from then to the last, February 7, 2025.")
GENDER_HOME = ("The home page text in the copy of May 13, 2025 reads the same as the one shown here (January 19, 2025).")
HM_HOME = ("The menu item \"Past USAID private sector efforts\" and \"About our projects\" appear in the home page copy shown here (January 18, 2025) and not in the later copy (March 31, 2025), where a \"Feedback\" item appears.")


def f_marketlinks(S, n):
    return dict(
        lede="A rebuilt copy of marketlinks.org, USAID's Marketlinks website on market systems development, made from copies the Wayback Machine saved.",
        project="Marketlinks (marketlinks.org) described itself as \"Sharing good practices for market systems development\" and its About page says: \"Our mission is to share good practice in market systems development around the world\". "
                "It held a blog, a resource library, events, announcements and a Value Chain Development Wiki. Every page said its content was \"not official U.S. government information\". "
                "This rebuild keeps the site readable now that the address no longer shows it. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of the home page of this site is from February 15, 2025, 20:52 UTC. From February 19, 2025 most of its captures of the site are \"503\" errors. "
              "From September 30, 2025 its home page captures are a page titled \"MarketLinks.org \u2014 We'll be back soon\" (read in the copy of November 5, 2025). "
              "Nothing captured before January 1, 2018 is used here: the captures before that belong to an older, different site.",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN,
        changes=None,
        built=BUILT_DRUPAL)


ML_HOME = ("The home page copy shown here (January 4, 2025) and its last copy (February 15, 2025) differ in the posts they list: newer posts (dated January 14, 2025) appear in the later copy and some older ones (December 2024 and January 2, 2025) no longer do.")


def f_globalwaters(S, n):
    return dict(
        lede="A rebuilt copy of globalwaters.org, USAID's Globalwaters.org water knowledge portal, made from copies the Wayback Machine saved.",
        project="Globalwaters.org described itself as \"USAID's global water security, sanitation, and hygiene knowledge portal\" (home page copy of January 11, 2025). Its pages say it was \"supported by the USAID Water Team, with the aim of fostering global knowledge and collaboration for sustainable water, sanitation, and hygiene access for all\". "
                "It held a library of resources, stories, events, pages on USAID's water activities and partners, and country pages. Every page said its content was \"not official U.S. government information\". "
                "This rebuild keeps the site readable. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of a working page of this site is from February 3, 2025; its last copy of the home page is from February 1, 2025, 11:00 UTC. From February 5, 2025 its captures of site pages are mostly \"not found\" errors, and its home page captures from February 19, 2025 are very small pages (a few hundred bytes). "
              "Its home page copy of January 15, 2026 is titled \"Best Real Money Casino Apps & Cash App Casinos for Fast Payouts 2026\", which is not USAID's site. When checked on December 4, 2026 the address answered a Cloudflare page titled \"Attention Required\" (HTTP 403). "
              "Nothing captured before August 1, 2017 is used here: before that the address showed a parked \"under construction\" page.",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN,
        changes=None,
        built=BUILT_DRUPAL + " The site also had a \"translate this page\" menu; it does not work here.")


def f_agrilinks(S, n):
    return dict(
        lede="A rebuilt copy of agrilinks.org, USAID's Agrilinks website on agriculture and food security, made from copies the Wayback Machine saved.",
        project="Agrilinks (agrilinks.org) described itself as \"an online community for food security and agricultural development practitioners\" (home page copy of January 24, 2025). "
                "It held blog posts, events, an activities database, collections, newsletter archives and member profile pages. Every page said its content was \"not official U.S. government information\". "
                "This rebuild keeps the site readable now that the address no longer answers. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of the home page is from February 3, 2025, 05:18 UTC. From February 3, 2025 many of its captures of the site are \"504\" gateway errors, and its captures of the home page from February 6, 2025 are redirects or \"504\" errors, most recently on November 10, 2026. "
              "When checked on December 4, 2026 the address answered \"504\".",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN +
                "<li><b>Member and comment pages.</b> The site had a profile page for each member, comment pages and \"print\" versions of its pages. They are left out of this copy on purpose.</li>",
        changes=None,
        built=BUILT_DRUPAL)


GW_HOME = ("The home page text differs between the copy shown here (January 11, 2025) and its last copy (February 1, 2025, 11:00 UTC) in one place only: a date, \"01/10/2025\" in the first and \"01/31/2025\" in the second.")
AG_HOME = ("The home page's last copy (February 3, 2025, 05:18 UTC) has none of the menu and footer text that the copy shown here (January 24, 2025, 22:02 UTC) lists (About, Topics, Events, Activities, Tools & Training, Members, Accessibility, Contact, Help, Privacy Policy, Terms of Use); nothing in its main text is new.")


def f_climatelinks(S, n):
    return dict(
        lede="A rebuilt copy of climatelinks.org, USAID's Climatelinks knowledge portal on climate and development, made from copies the Wayback Machine saved.",
        project="Climatelinks described itself as \"A Global Knowledge Portal for Climate and Development Practitioners\" (home page copy of January 3, 2025). "
                "It held a blog, a resource library, events, tools and trainings, a photo gallery and photo contest, project pages and the sites of two USAID programmes (Green Invest Asia and EC-LEDS). Every page said its content was \"not official U.S. government information\". "
                "This rebuild keeps the site readable now that the address no longer shows it. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of the home page is from February 3, 2025, 19:14 UTC. From February 11, 2025 its captures of the home page are \"not found\" errors or redirects, and so are its captures through October 2026. "
              "About 1.7 million of the addresses the Wayback Machine lists for this site are combinations of filters (for example blog posts filtered by author, country and date), not pages; they are not included. "
              "Nothing captured before January 1, 2017 is used.",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN +
                "<li><b>The sites of Green Invest Asia and EC-LEDS</b> were kept inside Climatelinks as folders of older pages; they are included as the Wayback Machine saved them, in their own older designs.</li>",
        changes=None,
        built=BUILT_DRUPAL)


def f_biodiversitylinks(S, n):
    return dict(
        lede="A rebuilt copy of biodiversitylinks.org, USAID's BiodiversityLinks website, made from copies the Wayback Machine saved.",
        project="BiodiversityLinks (\"USAID BiodiversityLinks\") said on its home page: \"Conservation is development. USAID works in more than 60 countries to conserve biodiversity, leverage private sector funds, fight conservation crime, and support sustainable fisheries\" and \"BiodiversityLinks showcases the most recent products, projects, and news from USAID's work around the world\" (home page copy of January 18, 2025). "
                "It held a library of publications, project pages, stories, and a learning and evidence section with guides on monitoring, evaluation and learning. "
                "This rebuild keeps the site readable now that the address no longer shows it. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of the home page is from February 2, 2025, 23:17 UTC; its captures of the home page from February 16, 2025 are redirects and \"401 Unauthorized\" errors. "
              "Nothing captured before January 1, 2021 is used. The site ran on Plone and answered several addresses for one item (a \"/view\" address, a full-screen picture address); only the item's own address is kept.",
        missing=OLDER_LOOK + LISTS + SIGNIN,
        changes=None,
        built="The site ran on Plone. Pages are kept as captured, with the scripts and style sheets that came from the site itself and that the Wayback Machine holds; "
              "scripts from other companies (visitor counting, sharing buttons, pop-ups) are left out, and anything those scripts drew on a page does not appear.")


CL_HOME = ("The home page text differs between the copy shown here (January 3, 2025) and its last copy (February 3, 2025, 19:14 UTC): the lists of featured blog posts and resources differ, and the menu item \"Climate Strategy Implementation\" in the first appears as \"Climate Programming Implementation\" in the second.")
BL_HOME = ("The home page's last copy (February 2, 2025, 23:17 UTC) does not have the items the copy shown here (January 18, 2025) lists below the opening text: \"USAID Launches 2024 Biodiversity Policy\", \"Where We Work\", the \"HEARTH StoryMap\" and \"New Translations of Key Resources on Parks and Protected Areas Safeguards\".")


def f_healthpolicyplus(S, n):
    return dict(
        lede="A rebuilt copy of healthpolicyplus.com, the website of Health Policy Plus (HP+), made from copies the Wayback Machine saved.",
        project="Health Policy Plus described itself this way: \"Health Policy Plus: Better Policy for Better Health - strengthens and advances global, national, and subnational health policy priorities; and aims to improve the enabling environment for equitable and sustainable health services, supplies, and delivery systems through policy design, implementation, and financing\". "
                "Its footer says HP+ was \"a seven-year cooperative agreement funded by the U.S. Agency for International Development\" implemented by Palladium. The site held publications, models, news, viewpoints and webinars, and many of its pages were written in ColdFusion (addresses ending .cfm). "
                "This rebuild keeps the site readable. It is not the live site and neither USAID nor Palladium made it.",
        dates="The Wayback Machine's last copy of the project's own home page is from January 26, 2026, 13:57 UTC. Its copies of March 18, 2026 and later show a page titled \"Best Bitcoin Casinos Nigeria 2026 - Top Crypto Casino Sites\", which is not the project's site, and from October 8, 2026 its captures are \"403\" errors. "
              "Copies captured after March 1, 2026 are not used.",
        missing=OLDER_LOOK + SIGNIN,
        changes=None, built="Pages are kept as captured, with the scripts and style sheets that came from the site itself and that the Wayback Machine holds; scripts from other companies are left out.")


def f_usaidgems(S, n):
    return dict(
        lede="A rebuilt copy of usaidgems.org, the website of the Global Environmental Management Support Project (GEMS), made from copies the Wayback Machine saved.",
        project="The home page copy shown here says: \"The Global Environmental Management Support Project (GEMS) provides on-demand environmental compliance, management, capacity-building and sound design support to USAID's Environmental Officers, to USAID Missions and other operating units, and to their projects and programs\", and also: \"The Global Environmental Management Support Project (GEMS) program has ended and has been replaced by USAID's Environmental Compliance Support (ECOS) program. For the most up-to-date information and guidance documents ... please visit the USAID Environmental Procedures Hub.\" "
                "The site held guidance on environmental compliance procedures (including Initial Environmental Examinations and the FAA 118/119 country analyses), sector guidelines, workshops and French-language resources. "
                "This rebuild keeps the site readable. It is not the live site and USAID did not make it.",
        dates="The pages shown are the newest copies captured before June 1, 2024; the latest is from May 29, 2024. The Wayback Machine's copies of the home page from September 1, 2024 to January 30, 2025 are a page titled \"Usaidgems.org\" that says \"usaidgems.org expired on 06/05/2024 and is pending renewal or deletion\"; "
              "copies from 2025 and 2026 show other pages (one titled \"GEMS: Home\" from August 2025), which this archive does not use because we cannot tell who ran them.",
        missing=OLDER_LOOK + "<li><b>Case of names.</b> A few addresses that differ only in capital letters were saved by the Wayback Machine as separate pages; where they would overwrite each other here, one of them is shown.</li>" + SIGNIN,
        changes=None, built="The pages were plain hand-written HTML (addresses ending .htm). They are kept as captured.")


def f_allchildrenreading(S, n):
    return dict(
        lede="A rebuilt copy of allchildrenreading.org, the website of All Children Reading: A Grand Challenge for Development, made from copies the Wayback Machine saved.",
        project="The site described itself as \"Advancing EdTech innovation and research to improve reading outcomes for marginalized children in low-resource contexts\" (home page copy of January 16, 2025). "
                "It held a solutions hub, guides and toolkits, research, competitions, innovators, news and events. Its footer gives the contact acrgcd@worldvision.org. "
                "This rebuild keeps the site readable. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of the site's home page is from October 17, 2025, 08:18 UTC. From January 9, 2026 its captures are \"401 Authorization Required\" errors, and its capture of November 29, 2026 is a different page. Copies captured after January 1, 2026 are not used.",
        missing=OLDER_LOOK + LISTS + SIGNIN,
        changes=None, built="The site ran on WordPress. Pages are kept as captured, with the scripts and style sheets that came from the site itself and that the Wayback Machine holds; scripts from other companies are left out.")


HPP_HOME = ("The home page text of the copy shown here (December 7, 2024) and of its last copy (January 26, 2026) differs only in the footer line giving the hosting year (2016 and 2026).")
ACR_HOME = ("The home page text of the copy shown here (January 16, 2025) reads the same as its copy of October 16, 2025.")


def f_k4health(S, n):
    return dict(
        lede="A rebuilt copy of k4health.org, the Knowledge for Health (K4Health) website, made from copies the Wayback Machine saved.",
        project="The About page says: \"This is the world that the Knowledge for Health (K4Health) Project works to achieve. We envision a knowledge sharing revolution, in which health program managers and service providers at all levels around the world collaborate\" and share evidence-based health information. "
                "The site held toolkits (the largest part of it), a blog, resources and pages in several languages. This rebuild keeps the site readable now that the address no longer shows it. It is not the live site and USAID did not make it.",
        dates="<b>The address stopped showing K4Health content before 2020.</b> The pages shown are the newest copies captured before June 1, 2020, almost all from 2019. "
              "The Wayback Machine's copies of the home page from 2024 are titled \"K4health.org\" and list unrelated categories, one of March 22, 2025 is titled \"Welcome to nginx!\", and from July 8, 2025 its captures are redirects. "
              "These are not K4Health pages and are not used. Pages on other host names under k4health.org (info., archive., blog. and others) are not included.",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN,
        changes=None, built=BUILT_DRUPAL)


def f_advancingnutrition(S, n):
    return dict(
        lede="A rebuilt copy of advancingnutrition.org, the website of USAID Advancing Nutrition, made from copies the Wayback Machine saved.",
        project="The home page copy shown here says: \"USAID Advancing Nutrition was the Agency's flagship multi-sectoral nutrition project from 2018\u20132024. This site serves as the project archive.\" Its footer says the contents were the responsibility of JSI Research & Training Institute. "
                "The site held resources (the largest part), news, pages on what the project did and where, and French-language pages. This rebuild keeps it readable. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of the home page is from May 14, 2025; from June 30, 2025 its captures of the home page are \"not found\" errors, most recently on October 11, 2026. "
              "Pages on the host iycf.advancingnutrition.org are not included. Numbered list pages (page 2, page 3 and so on) are not included.",
        missing=OLDER_LOOK + LISTS + SIGNIN,
        changes=None, built=BUILT_DRUPAL)


def f_spring(S, n):
    return dict(
        lede="A rebuilt copy of spring-nutrition.org, the website of the SPRING project, made from copies the Wayback Machine saved.",
        project="The home page copy shown here says: \"The SPRING Project ended in September 2018. This website provides an archive of SPRING's publications, tools, news, and other materials\", and \"The project has closed operations; however, we continue to monitor our email address.\" "
                "Its footer says the site was supported by USAID under Cooperative Agreement AID-OAA-A-11-00031 and managed by JSI Research & Training Institute. It held publications (the largest part), news, activities, countries and technical areas. "
                "This rebuild keeps it readable. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of the home page is from October 11, 2026, 11:28 UTC; its captures of October 18, 2026 and later are redirects and, from November 4, 2026, a \"403\" error. "
              "A later home page copy (February 27, 2026) is titled \"SPRING | A USAID-Funded Legacy in Combating Undernutrition\" and has a different design; the notice on each page links to the later copy where there is one. Pages on iycf.spring-nutrition.org are not included.",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN,
        changes=None, built=BUILT_DRUPAL)


def f_fsn(S, n):
    return dict(
        lede="A rebuilt copy of fsnnetwork.org, the website of the Food Security and Nutrition (FSN) Network, made from copies the Wayback Machine saved.",
        project="The site described itself this way: \"We are a global community of food security & nutrition practitioners. Welcome to the Food Security and Nutrition (FSN) Network where you can access resources, events, and opportunities that help improve food security for the most vulnerable.\" "
                "It held a resource library (the largest part), events, grants, task forces and discussion forums, with French and Spanish pages. Every page said its content was \"not official U.S. Government information\". "
                "This rebuild keeps it readable. It is not the live site and USAID did not make it.",
        dates="The Wayback Machine's last copy of the home page is from October 10, 2026, 03:04 UTC; its capture of October 12, 2026 is a redirect. Pages on the host names fr. and es. are included only where they were captured under fsnnetwork.org itself.",
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) + SIGNIN + "<li><b>Member profiles.</b> The site had a profile page for each member; they are left out of this copy on purpose.</li>",
        changes=None, built=BUILT_DRUPAL)


K4_HOME = ("The home page of the copy shown here is from before June 1, 2020; no later copy shows the K4Health site.")
AN_HOME = ("The home page text differs between the copy shown here (January 17, 2025) and its last copy (May 14, 2025): the lists of featured resources and collections changed.")
SP_HOME = ("The home page of the copy shown here (January 17, 2025) is the site archive page; the copy of February 27, 2026 is a different page with a different design and title.")
FSN_HOME = ("The home page text differs between the copy shown here (January 15, 2025) and its last copy (October 10, 2026): the topic menu (Collections, Adaptive Management, COVID-19, Monitoring and Evaluation and others) is replaced by one with Themes such as Markets and Livelihoods, Resilient Agriculture and Seed Systems.")


def _index_home(S):
    """(date of the last good capture of the home page, [(status, count)] of its later captures, first and last later date), from the capture index"""
    import collections, os
    from .core import DATA
    rows = []
    kr = S.cfg["editions"][0]["keyroot"] + "/"
    for f in S.cfg["index"]:
        for line in open(os.path.join(DATA, "index", f)):
            q = line.rstrip("\n").split("\t")
            if len(q) >= 7 and q[0] == kr:
                rows.append((q[1], q[4], q[6]))
    rows.sort()
    good = [r for r in rows if r[1] == "200" and r[2].isdigit() and int(r[2]) > 3000 and r[0] < S.cut]
    last = good[-1][0] if good else None
    after = [r for r in rows if last and r[0] > last]
    return last, collections.Counter(r[1] for r in after).most_common(3), (after[0][0] if after else None, after[-1][0] if after else None)


def _home_title(S):
    import os, re, html as _h
    rec = S.man["pages"].get("main|" + S.cfg["editions"][0]["keyroot"] + "/")
    if not rec:
        return None, None, None
    b = open(os.path.join(S.dir, "raw", "pages", "main", rec["path"]), "rb").read(60000).decode("utf-8", "replace")
    t = re.search(r"<title[^>]*>(.*?)</title>", b, re.S | re.I)
    d = re.search(r"""<meta[^>]+name=["']description["'][^>]+content=["']([^"']*)""", b, re.I)
    clean = lambda x: re.sub(r"\s+", " ", _h.unescape(x)).strip() if x else None
    return clean(t.group(1) if t else None), clean(d.group(1) if d else None), rec["ts"]


def f_usaid_host(S, n):
    c = S.cfg
    last, later, (a, z) = _index_home(S)
    title, desc, home_ts = _home_title(S)
    bits = []
    if title:
        bits.append("The home page copy shown here (%s) is titled \"%s\"%s." % (day(home_ts), title.replace('"', "'")[:140], (" and describes itself: \"%s\"" % desc.replace('"', "'")[:240]) if desc else ""))
    later_txt = ""
    if later:
        kinds = ", ".join("%s (%d)" % (st if st != "-" else "repeat", ct) for st, ct in later)
        later_txt = " Its later captures of the home page are %s, from %s to %s." % (kinds, day(a), day(z))
    return dict(
        lede="A rebuilt copy of %s, %s, made from copies the Wayback Machine saved." % (c["domain"], c["what"].split(" (")[0]),
        project="%s was %s. %s It is not the live site and USAID did not make it." % (c["name"], c["what"], " ".join(bits)),
        dates="The Wayback Machine's last good copy of the home page of this site is from %s.%s%s" % (
            utc(last) if last else "an unknown date", later_txt,
            " Pages on other host names under usaid.gov are not included."),
        missing=OLDER_LOOK + LISTS + (PAGED % "{:,}".format(paged(S))) +
                "<li><b>Calendars, date archives and filtered lists.</b> Addresses that carry a query string are followed only for the kinds that hold article content on this site; event calendars, archives by date and filtered lists are left out.</li>" + SIGNIN,
        changes=None,
        built="Pages are kept as captured, with the scripts and style sheets that came from the site itself and that the Wayback Machine holds; scripts from other companies are left out" +
              (", and this site's own scripts are left out because they only worked with a server that no longer exists." if c.get("scripts") == "none" else "."))


def _home(f, h):
    def g(S, n):
        d = f(S, n); d["changes"] = changes_generic(S, n, h); return d
    return g


FACTS = {
    "drglinks": _home(f_drglinks, DRG_HOME),
    "genderlinks": _home(f_genderlinks, GENDER_HOME),
    "healthmarketlinks": _home(f_healthmarketlinks, HM_HOME),
    "marketlinks": _home(f_marketlinks, ML_HOME),
    "globalwaters": _home(f_globalwaters, GW_HOME),
    "agrilinks": _home(f_agrilinks, AG_HOME),
    **{k: _home(f_usaid_host, "") for k in ("albania", "ukraine", "georgia", "moldova", "kenya", "sa", "haiti", "philippines", "afghanistan", "belarus", "partnerships", "aidsfree", "procurement", "senegal", "centralasia", "russia", "indonesia", "romania", "brazil", "timor-leste", "bulgaria", "colombia", "armenia", "vietnam", "eastafrica", "macedonia", "egypt", "elsalvador", "nepal")},
    "healthpolicyplus": _home(f_healthpolicyplus, HPP_HOME),
    "k4health": _home(f_k4health, K4_HOME),
    "advancingnutrition": _home(f_advancingnutrition, AN_HOME),
    "spring-nutrition": _home(f_spring, SP_HOME),
    "fsnnetwork": _home(f_fsn, FSN_HOME),
    "usaidgems": _home(f_usaidgems, ""),
    "allchildrenreading": _home(f_allchildrenreading, ACR_HOME),
    "climatelinks": _home(f_climatelinks, CL_HOME),
    "biodiversitylinks": _home(f_biodiversitylinks, BL_HOME),
    "urban-links": _with_changes(f_urban, URBAN_HOME),
    "land-links": _with_changes(f_land, LAND_HOME),
    "edu-links": _with_changes(f_edu, EDU_HOME),
    "resiliencelinks": _with_changes(f_resilience, RESILIENCE_HOME),
    "usaidlearninglab": _with_changes(f_learninglab, LEARNINGLAB_HOME),
}


# ------------------------------------------------------------------ ten more sites, added December 24, 2026
def f_next(S, n):
    d = f_usaid_host(S, n)
    d["dates"] = S.cfg["ended_text"]
    return d


FACTS.update({k: _home(f_next, "") for k in ("rmportal", "igwg", "mcsprogram", "advancingpartners", "nutritioninnovationlab", "hciproject", "encapafrica", "frameweb", "egateg", "ethiopia")})


# ------------------------------------------------------------------ the next ten, added December 25, 2026
FACTS.update({k: _home(f_next, "") for k in ("transition", "frontiers", "microlinks", "e2aproject", "leafasia", "usaidrdw", "phrplus", "postabortioncare", "africairs", "rtachesn")})


# ------------------------------------------------------------------ twenty more, added December 25, 2026
FACTS.update({k: _home(f_next, "") for k in ("mongolia", "nicaragua", "iraq", "paraguay", "ecuador", "nigeria", "serbia", "cambodia", "liberia", "azerbaijan", "jordan", "jamaica",
                                            "satradehub", "policyproject", "eatradehub", "ehproject", "usaidlandtenure", "actntdswest", "c-changeprogram", "qaproject")})


# thirty more, added December 25, 2026
FACTS.update({k: _home(f_next, "") for k in ('srilanka', 'bolivia', 'madagascar', 'peru', 'mali', 'bosnia', 'tanzania', 'ghana', 'zambia', 'croatia', 'lebanon', 'uganda', 'rwanda', 'rcsa', 'projects-albania', 'pvo', 'trainethelp', 'africastories', 'africaphotos', 'ict', 'forward', '50th', 'hurricane', 'ghiqc', '5thbday', 'africanstrategies4health', 'stoppingassuccess', 'swpwater', 'usaidlea', 'ccmcentral')})


# seventy more, added December 25, 2026
FACTS.update({k: _home(f_next, "") for k in ('healthcommcapacity', 'healthpolicyproject', 'respond-project', 'iuwashplus', 'ingenaes', 'meas', 'ipmil', 'evidenceproject', 'sbccimplementationkits', 'ghfp', 'globalreadingnetwork', 'usaidprojectstarter', 'bteggplant', 'speed-program', 'partneringforinnovation', 'ngoconnect', 'globalhealthknowledge', 'usaideasttimor', 'usaid-eg', 'usaid-mk', 'usaid-ni', 'usaid-ba', 'usaid-kiev', 'usaid-ecoasia', 'usaid-ge', 'usaid-am', 'usaidbolivia', 'usaidethiopia', 'usaid-sn', 'usaidbiz', 'dbe-usaid', 'usaidredso', 'flexfund', 'allianceforresilientcoffee', 'policylinkglobal', 'populationreports', 'wvb-nobojatra', 'ccrdproject', 'usaidmomentum', 'shouhardo', 'westafricatradehub', 'capacityproject', 'theliftproject', 'usaid-acceso', 'gaia-info', 'namibia', 'montenegro', 'libraryguides', 'qesdb', 'ethiopia-transition', 'mexico', 'odw', 'wlid', 'evalweb', 'pacificislands', 'fantaproject', 'fistulacare', 'shopsplusproject', 'thehealthcompass', 'usaidassist', 'sari-energy', 'oneocean', 'prime-ethiopia', 'lmgforhealth', 'livestocklab', 'ovcsupport', 'hrh2030', 'usaid-tlp', 'foodaidquality', 'knowledge')})


# added December 26, 2026
FACTS.update({k: _home(f_next, "") for k in ('serbia-montenegro', 'gaia', 'explorer', 'scms', 'origin', 'map', 'staffcare', 'pages', 'extra', 'eads', 'partners', 'action', 'mrr', 'tcb', 'hawkeye-info', 'panama', 'cdie', 'commons', 'java', 'universityengagement', 'portfolio', 'mfwd', 'extranet', 'trainetweb', 'trainet-vcs', 'sbmart', 'bloguat', 'uatweb-2021', 'www-2021', '2017-2020-uat', '2012-2017-uat', 'ideadev', 'explorerdev', 'mrrdev', 'tcbdev', 'tcbuat', 'eadsdev', 'gh-usersguide-staging', 'dectest')})


# the large hosts, added December 27, 2026
FACTS.update({k: _home(f_next, "") for k in ("usaid-info", "www-origin", "uatweb", "oig", "forums-info", "gemini-info", "library-info", "apps1-info", "roadmapsuat")})
