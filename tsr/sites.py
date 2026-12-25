"""The three sites and what is different about each. Everything else is shared."""

from .core import utc

WP_SKIP = (r"^/(robots\.txt|sitemap[^/]*\.xml|[^/]*sitemap[^/]*\.xml|wp-json|wp-content|wp-includes|wp-admin|wp-login\.php|feed|comments|xmlrpc\.php|cdn-cgi|search|author/admin)(/|$)"
           r"|/(feed|embed|amp|trackback)/?$|/feed/(atom|rss2?|rdf)/?$")
DRUPAL_SKIP = (r"^/(robots\.txt|sitemap\.xml|index\.php|user|users|search|core|modules|themes|sites|libraries|profiles|vendor|admin|node/add|rss\.xml|filter|cdn-cgi|print|printpdf|printmail|site-search|system|"
               r"views|media/oembed|entity_pager|simplesaml|saml_login|saml|autologout|session|batch|contextual|history|quickedit|editor|toolbar|comment|flag|forward|"
               r"403-access-denied|404-page-not-found|ajax|entity-browser|entity_reference_autocomplete|big_pipe|oembed|webform|form|cas|openid-connect|jsonapi|rest|taxonomy/term/\d+/feed)(/|$)"
               r"|/(feed|rss\.xml|edit|delete|revisions|translations|devel|ical|addtocal)/?$")

OLD_SKIP = (r"^/(robots\\.txt|sitemap[^/]*\\.xml|cdn-cgi|admin|user|users|print|rss|feed|comment|cgi-bin|wp-admin|wp-login\\.php|xmlrpc\\.php)(/|$)"
            r"|/(feed|rss|print|rss\\.xml)/?$")

OLD_SITE_END = "20211123000000"      # childreninadversity.gov: the first capture of the newer WordPress home page

SITES = {
    "prosperafrica": dict(
        key="prosperafrica",
        name="ProsperAfrica.gov",
        title="ProsperAfrica.gov, Rebuilt",
        domain="prosperafrica.gov",
        own_hosts=("prosperafrica.gov",),
        index=["prosperafrica.gov.cdx.tsv", "files_prosper_africa_assets_s3.cdx.tsv"],
        storage_hosts=("prosper-africa-assets.s3.us-gov-east-1.amazonaws.com",),
        extra_hosts=("use.typekit.net", "p.typekit.net"),
        scripts="local",
        ended=("20250201015245", "a notice from USAID replaced the home page"),
        editions=[dict(name="main", prefix="", keyroot="gov,prosperafrica)", hosts=("prosperafrica.gov",), cut="20250201015245", which=None, label="")],
        what="Prosper Africa, a U.S. Government initiative that connected U.S. and African businesses with buyers, suppliers and investors",
        skip_paths=r"^/(robots\.txt|sitemap\.xml|wp-json|wp-content|wp-includes|feed)",
    ),
    "childreninadversity": dict(
        key="childreninadversity",
        name="ChildrenInAdversity.gov",
        title="ChildrenInAdversity.gov, Rebuilt",
        domain="childreninadversity.gov",
        own_hosts=("childreninadversity.gov",),
        index=["childreninadversity.gov.cdx.tsv"],
        storage_hosts=(),
        extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "maxcdn.bootstrapcdn.com", "cdn.amcharts.com", "secure.gravatar.com", "www.childreninadversity.org", "childreninadversity.org"),
        scripts="local",
        ended=("20250201010916", "a notice from USAID replaced the home page"),
        editions=[
            dict(name="main", prefix="", keyroot="gov,childreninadversity)", hosts=("childreninadversity.gov",), cut="20250201010916", which="new", label=""),
            dict(name="old", prefix="2014-2021/", keyroot="gov,childreninadversity)", hosts=("childreninadversity.gov",), cut="20211123000000", which="old",
                 label="the earlier edition of the site, 2014 to 2021"),
        ],
        what="the U.S. Government's site for its international assistance to children in adversity",
        skip_paths=r"^/(robots\.txt|sitemap\.xml|wp-json|wp-content|wp-includes|feed|assets|resourcepackages|sitefinity|webresource)",
    ),
    "workwithusaid": dict(
        key="workwithusaid",
        name="WorkwithUSAID.gov",
        title="WorkwithUSAID.gov, Rebuilt",
        domain="workwithusaid.gov",
        own_hosts=("workwithusaid.gov", "workwithusaid.org"),
        index=["workwithusaid.gov.cdx.tsv", "workwithusaid.org.cdx.tsv", "files_wwuaprd1_blob_core_windows_net_wwua_files.cdx.tsv",
               "files_wwuadev_blob_core_windows_net_wwua_files.cdx.tsv", "files_storage_googleapis_com_strapi_media_dev.cdx.tsv"],
        storage_hosts=("wwuaprd1.blob.core.windows.net", "wwuadev.blob.core.windows.net", "storage.googleapis.com"),
        extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com"),
        scripts="none",
        ended=("20250203161000", "its last captured page"),
        editions=[
            dict(name="main", prefix="", keyroot="gov,workwithusaid)", hosts=("workwithusaid.gov",), cut="20250204000000", which=None, label=""),
            dict(name="org", prefix="earlier-address/", keyroot="org,workwithusaid)", hosts=("workwithusaid.org",), cut="20231107000000", which=None,
                 label="the same site at its earlier address, workwithusaid.org, before November 2023"),
        ],
        domain_cuts={"workwithusaid.org": "20231107000000"},
        what="a free resource hub that helped organizations of all kinds learn how to partner with USAID",
        skip_paths=r"^/(robots\.txt|sitemap\.xml|sitemap-0\.xml|_next|api|feed|feed\.xml|atom\.xml|index\.xml|feeds)",
    ),

    # ------------------------------------------------------------------ five more sites, added December 4, 2026
    # USAID's "Links" knowledge sites and its Learning Lab. One edition each; pages show the newest good copy from on
    # or before January 19, 2025, like the three sites above. What was observed about each is in facts.py.
    **{k: dict(v, key=k, scripts=("none" if v.get("scripts_off") else "local"), storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, index_date="December 4, 2026",
               own_hosts=(v["domain"],), index=[v["domain"] + ".cdx.tsv"],
               extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "use.typekit.net", "p.typekit.net", "cdnjs.cloudflare.com",
                            "cdn.jsdelivr.net", "maxcdn.bootstrapcdn.com", "stackpath.bootstrapcdn.com", "use.fontawesome.com", "code.jquery.com", "unpkg.com"),
               editions=[dict(name="main", prefix="", keyroot=v["keyroot"], hosts=(v["domain"],), cut=v["cut"], which=None, label="")],
               ended=(v["cut"], "its last captured page"))
       for k, v in {
        "urban-links": dict(
            name="Urban Links", title="Urban Links, Rebuilt", domain="urban-links.org", keyroot="org,urban-links)", cut="20250205000000",
            what="USAID's website about its work in cities (urban-links.org), with projects, resources, blog posts and news",
            ended_text="The Wayback Machine's last copy of a working page of this site is from February 3, 2025; on February 5, 2025 it captured, at the site's home page, a notice that the site is locked.",
            skip_paths=WP_SKIP, search_path=r"^/search(/|$)",
        ),
        "land-links": dict(
            name="LandLinks", title="LandLinks, Rebuilt", domain="land-links.org", keyroot="org,land-links)", cut="20250206000000",
            what="USAID's knowledge-sharing website on land tenure and property rights (land-links.org)",
            ended_text="The Wayback Machine's last copy of a working page of this site is from February 5, 2025, 18:55 UTC; from 18:56 UTC that day its captures show a notice that the site is locked.",
            skip_paths=WP_SKIP, search_path=r"^/search(/|$)",
        ),
        "edu-links": dict(
            name="EducationLinks", title="EducationLinks, Rebuilt", domain="edu-links.org", keyroot="org,edu-links)", cut="20250201000000",
            since="20190101000000",     # before 2019 the address showed other, unrelated sites (a hosting company's placeholder in 2017)
            what="a website created by USAID with resources, learning blogs, events and announcements for people who design and manage education programs (edu-links.org)",
            ended_text="The Wayback Machine's last copy of a working page of this site is from January 30, 2025; its captures of the home page from January 29, 2025 on are errors (\"403 Forbidden\").",
            skip_paths=DRUPAL_SKIP, keep_query=r"^page=\d+$", search_path=r"^/search(/|$)", search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query"),
        ),
        "resiliencelinks": dict(
            name="ResilienceLinks", title="ResilienceLinks, Rebuilt", domain="resiliencelinks.org", keyroot="org,resiliencelinks)", cut="20250205000000",
            what="a website guided by USAID's Center for Resilience, with resources, events and training for humanitarian and development professionals (resiliencelinks.org)",
            ended_text="The Wayback Machine's last copy of a working page of this site is from February 3, 2025; its captures from February 4, 2025 on are errors (\"502\").",
            skip_paths=DRUPAL_SKIP, keep_query=r"^page=\d+$", search_path=r"^/search(/|$)", search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query"),
            home="org,resiliencelinks)/home",
        ),
        "usaidlearninglab": dict(
            name="USAID Learning Lab", title="USAID Learning Lab, Rebuilt", domain="usaidlearninglab.org", keyroot="org,usaidlearninglab)", cut="20250201000000",
            what="USAID's website for sharing tools and resources on collaborating, learning and adapting, monitoring and evaluation (usaidlearninglab.org)",
            ended_text="The Wayback Machine's last copy of a working page of this site is from January 31, 2025; later that day it captured a page reading \"401 Authorization Required\", and from March 2025 \"502\" errors.",
            skip_paths=DRUPAL_SKIP, keep_query=r"^page=\d+$", search_path=r"^/search(/|$)", search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query"),
        ),
    }.items()},

    # ------------------------------------------------------------------ eight more, added December 4, 2026: the rest of USAID's "LINKS" sites
    # (its own footers listed thirteen; with these all thirteen are rebuilt). Same rules as the five above. Several of these
    # addresses now show unrelated sites, so each `cut` is the moment after which nothing is used.
    **{k: dict(v, key=k, scripts=("none" if v.get("scripts_off") else "local"), storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, index_date="December 4, 2026",
               own_hosts=(v["domain"],), index=[v["domain"] + ".cdx.tsv"],
               extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "use.typekit.net", "p.typekit.net", "cdnjs.cloudflare.com",
                            "cdn.jsdelivr.net", "maxcdn.bootstrapcdn.com", "stackpath.bootstrapcdn.com", "use.fontawesome.com", "code.jquery.com", "unpkg.com"),
               editions=[dict(name="main", prefix="", keyroot=v["keyroot"], hosts=(v["domain"],), cut=v["cut"], which=None, label="")],
               ended=(v["cut"], "its last captured page"),
               skip_paths=v.get("skip_paths", DRUPAL_SKIP), keep_query=v.get("keep_query", r"^page=\d+$"), search_path=r"^/(search|site-search)(/|$)",
               search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query", "SearchableText", "combine"))
       for k, v in {
        "globalwaters": dict(
            name="Globalwaters.org", title="Globalwaters.org, Rebuilt", domain="globalwaters.org",
            what="USAID's water, sanitation and hygiene knowledge portal (globalwaters.org), with a resource library, stories, events and country pages",
            ended_text="The Wayback Machine's last copy of a working page of this site is from February 3, 2025; from February 5, 2025 its captures are mostly errors, and in 2026 the address showed a page that is not USAID's.", keyroot="org,globalwaters)", cut="20250205000000",
            since="20170801000000",     # before August 2017 the address showed a parked "under construction" page
        ),
        "drglinks": dict(
            name="DRGLinks", title="DRGLinks, Rebuilt", domain="drglinks.org",
            what="USAID's website on democracy, human rights and governance (drglinks.org), with a resource library, articles, events and training",
            ended_text="The Wayback Machine's last copy of a working page of this site is from February 11, 2025; it holds no capture of the home page after February 7, 2025.", keyroot="org,drglinks)", cut="20250301000000",
        ),
        "genderlinks": dict(
            name="GenderLinks", title="GenderLinks, Rebuilt", domain="genderlinks.org",
            what="a website developed for USAID's Office of Gender Development to share resources on gender equality (genderlinks.org)",
            ended_text="The Wayback Machine's last copy of a working page of this site is from May 13, 2025; its captures of the home page from February 1, 2025 to February 7, 2025 are \"Access denied\" errors.", keyroot="org,genderlinks)", cut="20250601000000",
        ),
        "agrilinks": dict(
            name="Agrilinks", title="Agrilinks, Rebuilt", domain="agrilinks.org",
            what="USAID's online community for food security and agricultural development practitioners (agrilinks.org), with blog posts, events and an activities database",
            ended_text="The Wayback Machine's last copy of the home page is from February 3, 2025; from February 6, 2025 its captures of the home page are redirects or \"504\" errors.", keyroot="org,agrilinks)", cut="20250205000000",
        ),
        "marketlinks": dict(
            name="Marketlinks", title="Marketlinks, Rebuilt", domain="marketlinks.org",
            what="USAID's website on market systems development (marketlinks.org), with a blog, resource library, events and a value chain wiki",
            ended_text="The Wayback Machine's last copy of the home page is from February 15, 2025; from February 19, 2025 most of its captures are \"503\" errors.", keyroot="org,marketlinks)", cut="20250301000000",
            since="20180101000000",     # captures before 2018 are an older, different site
        ),
        "climatelinks": dict(
            name="Climatelinks", title="Climatelinks, Rebuilt", domain="climatelinks.org",
            what="USAID's knowledge portal for climate and development practitioners (climatelinks.org)",
            ended_text="The Wayback Machine's last copy of the home page is from February 3, 2025.", keyroot="org,climatelinks)", cut="20250211000000",
            since="20170101000000",
            # millions of captured addresses are filter combinations ("/blog/field_blog_author/x/field_resource_country/y/feeds/blog.xml"), not pages
            skip_paths=DRUPAL_SKIP + r"|/field_[a-z_]+/|/feeds?/|/ajax/|/views/",
        ),
        "biodiversitylinks": dict(
            name="BiodiversityLinks", title="BiodiversityLinks, Rebuilt", domain="biodiversitylinks.org",
            what="USAID's website for biodiversity conservation programming (biodiversitylinks.org), with a library, project pages and stories",
            ended_text="The Wayback Machine's last copy of the home page is from February 2, 2025; its later captures are \"401 Unauthorized\" or forwards.", keyroot="org,biodiversitylinks)", cut="20250215000000",
            since="20210101000000",
            # a Plone site: every item also answered at ".../view", ".../image_view_fullscreen" and "@@..." addresses that repeat the same page
            skip_paths=DRUPAL_SKIP + r"|/(view|image_view_fullscreen|folder_listing|folder_summary_view|sitemap|contact-info|accessibility-info|login|sendto_form)$|/@@|/\+\+|/images-delete/|/style-guide",
            keep_query="",
        ),
        "healthpolicyplus": dict(
            name="Health Policy Plus", title="Health Policy Plus, Rebuilt", domain="healthpolicyplus.com", keyroot="com,healthpolicyplus)", cut="20260301000000",
            what="the website of Health Policy Plus, a USAID-funded project on health policy (healthpolicyplus.com)",
            ended_text="The Wayback Machine's last copy of the project's own home page is from January 26, 2026; its copies of March 18, 2026 and later are titled \"Best Bitcoin Casinos Nigeria 2026\", which is not the project's site, and from October 8, 2026 its captures are \"403\" errors.",
        ),
        "usaidgems": dict(
            name="USAID GEMS", scripts_off=True, fix_height=True, title="USAID GEMS, Rebuilt", domain="usaidgems.org", keyroot="org,usaidgems)", cut="20240601000000",
            what="the GEMS website (usaidgems.org), with environmental compliance procedures and sector guidelines",
            ended_text="The Wayback Machine's last copy of this address showing the GEMS site is from November 2, 2023 (\"About GEMS\"); its copies from September 2024 are a page saying \"usaidgems.org expired on 06/05/2024 and is pending renewal or deletion\", and later copies are other pages that this archive does not use.",
        ),
        "allchildrenreading": dict(
            name="All Children Reading", title="All Children Reading, Rebuilt", domain="allchildrenreading.org", keyroot="org,allchildrenreading)", cut="20260101000000",
            what="the website of All Children Reading: A Grand Challenge for Development (allchildrenreading.org)",
            ended_text="The Wayback Machine's last copy of the site's home page is from October 17, 2025, 08:18 UTC; from January 9, 2026 its captures are \"401 Authorization Required\" errors.",
        ),
        "k4health": dict(
            name="K4Health", title="K4Health, Rebuilt", domain="k4health.org", keyroot="org,k4health)", cut="20200601000000",
            what="K4Health (k4health.org), a USAID-supported website for sharing health knowledge, with toolkits, a blog and resources",
            ended_text="The Wayback Machine's copies of K4Health pages that show the site date from 2019; its copies of the home page from 2024 and 2025 are pages titled \"K4health.org\" and \"Welcome to nginx!\", which are not K4Health content, and from July 8, 2025 its captures are redirects.",
        ),
        "advancingnutrition": dict(
            name="USAID Advancing Nutrition", title="USAID Advancing Nutrition, Rebuilt", domain="advancingnutrition.org", keyroot="org,advancingnutrition)", cut="20250601000000",
            keep_query="",
            what="the website of USAID Advancing Nutrition (advancingnutrition.org), with resources, news and country pages",
            ended_text="The Wayback Machine's last copy of the home page is from May 14, 2025; from June 30, 2025 its captures of the home page are \"not found\" errors.",
        ),
        "spring-nutrition": dict(
            name="SPRING", title="SPRING, Rebuilt", domain="spring-nutrition.org", keyroot="org,spring-nutrition)", cut="20261015000000",
            what="the website of SPRING (spring-nutrition.org), a USAID-funded nutrition project, with publications and country pages",
            ended_text="The Wayback Machine's last copy of the home page is from October 11, 2026; its captures from October 18, 2026 are redirects and, from November 4, 2026, a \"403\" error.",
        ),
        "fsnnetwork": dict(
            name="FSN Network", title="FSN Network, Rebuilt", domain="fsnnetwork.org", keyroot="org,fsnnetwork)", cut="20261011000000",
            what="the Food Security and Nutrition Network website (fsnnetwork.org), with a resource library, events and task forces",
            ended_text="The Wayback Machine's last copy of the home page is from October 10, 2026; its capture of October 12, 2026 is a redirect.",
        ),
        "healthmarketlinks": dict(
            name="HealthMarketLinks", title="HealthMarketLinks, Rebuilt", domain="healthmarketlinks.org",
            what="a USAID-hosted website for sharing learning on health market development (healthmarketlinks.org), with pages on FHM Engage, highlights and a resource library",
            ended_text="From April 2025 the Wayback Machine's captures of this address show another organisation's website (ARNEC); only copies of USAID's site from before April 1, 2025 are used.", keyroot="org,healthmarketlinks)", cut="20250401000000",
            since="20240101000000",
            skip_hosts=("www.healthmarketlinks.org",),      # in 2024 the www name served another organisation's site (ARNEC); USAID's site was on the bare name
        ),
    }.items()},

    # ------------------------------------------------------------------ thirteen more usaid.gov hosts, added December 4, 2026
    # USAID country-mission sites (retired 2013-2014), and three program sites. For the mission sites the "end" is the last good copy
    # in the Wayback Machine, not a date in 2025. Only content addresses are followed through query strings (see keep_query).
    **{k: dict(v, key=k, scripts=("none" if v.get("scripts_off") else "local"), storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, index_date="December 4, 2026",
               own_hosts=(v["domain"],), index=[v["domain"] + ".cdx.tsv"],
               extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "cdnjs.cloudflare.com", "code.jquery.com"),
               editions=[dict(name="main", prefix="", keyroot=v["keyroot"], hosts=(v["domain"],), cut=v["cut"], which=None, label="")],
               ended=(v["cut"], "its last captured page"),
               skip_paths=v.get("skip_paths", OLD_SKIP), keep_query=v.get("keep_query", r"^page=\d+$"), search_path=r"^/(search|site-search)(/|$)",
               search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query", "q", "searchtext"),
               scripts_off=v.get("scripts_off", False))
       for k, v in {
        "albania": dict(name="USAID/Albania", title="USAID/Albania, Rebuilt", domain="albania.usaid.gov", keyroot="gov,usaid,albania)", search_once=True, search_glob="**/*.{html,htm,aspx,HTML,HTM,ASPX}", cut="20130728000000",
                        what="the website of the USAID mission in Albania (albania.usaid.gov), in Albanian and English",
                        keep_query=r"^aid=\d+(&(?!.*gj=)[^&]*)*$", scripts_off=True),
        "ukraine": dict(name="USAID/Ukraine", title="USAID/Ukraine, Rebuilt", domain="ukraine.usaid.gov", keyroot="gov,usaid,ukraine)", cut="20130828000000",
                        what="the website of the USAID mission in Ukraine (ukraine.usaid.gov), in Ukrainian and English",
                        keep_query=r"^(a=\d+|p=\d+|page=\d+|focus=\d+&reg=\d+|reg=\d+&s=\d+)$"),
        "georgia": dict(name="USAID/Georgia", title="USAID/Georgia, Rebuilt", domain="georgia.usaid.gov", keyroot="gov,usaid,georgia)", cut="20130808000000",
                        what="the website of the USAID mission in Georgia (georgia.usaid.gov), in Georgian and English",
                        keep_query=r"^(detail=\d+&id=\d+|page=\d+|m=\d+|lang=\w+&m=\d+|newsid=\d+(&m=\d+)?)$"),
        "moldova": dict(name="USAID/Moldova", title="USAID/Moldova, Rebuilt", domain="moldova.usaid.gov", keyroot="gov,usaid,moldova)", cut="20131006000000",
                        what="the website of the USAID mission in Moldova (moldova.usaid.gov)",
                        keep_query=r"^(a=\d+|p=\d+|page=\d+|focus=\d+&reg=\d+|reg=\d+&s=\d+)$"),
        "kenya": dict(name="USAID/Kenya", title="USAID/Kenya, Rebuilt", domain="kenya.usaid.gov", keyroot="gov,usaid,kenya)", cut="20131013000000",
                      what="the website of the USAID mission in Kenya (kenya.usaid.gov), with program and project pages"),
        "sa": dict(name="USAID/Southern Africa", title="USAID/Southern Africa, Rebuilt", domain="sa.usaid.gov", keyroot="gov,usaid,sa)", cut="20131008000000",
                   what="the website of the USAID missions in Southern Africa and South Africa (sa.usaid.gov)"),
        "haiti": dict(name="USAID/Haiti", title="USAID/Haiti, Rebuilt", domain="haiti.usaid.gov", keyroot="gov,usaid,haiti)", cut="20130828000000",
                      what="the website of the USAID mission in Haiti (haiti.usaid.gov), with many reports as PDF files"),
        "philippines": dict(name="USAID/Philippines", title="USAID/Philippines, Rebuilt", domain="philippines.usaid.gov", keyroot="gov,usaid,philippines)", cut="20130927000000",
                            what="the website of the USAID mission in the Philippines (philippines.usaid.gov)"),
        "afghanistan": dict(name="USAID/Afghanistan", title="USAID/Afghanistan, Rebuilt", domain="afghanistan.usaid.gov", keyroot="gov,usaid,afghanistan)", home="gov,usaid,afghanistan)/en", search_once=True, title_from=("title",), title_strip=r"^USAID/Afghanistan:[\s:]*|\s*\|\s*afghanistan\.usaid\.gov$", search_glob="**/*.{html,htm,aspx,HTML,HTM,ASPX}", cut="20131012000000",
                            what="the website of the USAID mission in Afghanistan (afghanistan.usaid.gov)"),
        "belarus": dict(name="USAID/Belarus", title="USAID/Belarus, Rebuilt", domain="belarus.usaid.gov", keyroot="gov,usaid,belarus)", cut="20130921000000",
                        what="the website of the USAID mission in Belarus (belarus.usaid.gov)"),
        "partnerships": dict(name="USAID Global Partnerships", title="USAID Global Partnerships, Rebuilt", domain="partnerships.usaid.gov", keyroot="gov,usaid,partnerships)", cut="20210606000000",
                             what="USAID's Global Partnerships website (partnerships.usaid.gov), a database of partnerships"),
        "aidsfree": dict(name="AIDSFree", title="AIDSFree, Rebuilt", domain="aidsfree.usaid.gov", keyroot="gov,usaid,aidsfree)", cut="20200308000000",
                         what="the AIDSFree website (aidsfree.usaid.gov), with HIV resources and guidance"),
        "procurement": dict(name="USAID Procurement", title="USAID Procurement, Rebuilt", domain="procurement.usaid.gov", keyroot="gov,usaid,procurement)", cut="20230701000000",
                            what="USAID's procurement website (procurement.usaid.gov), with announcements and discussion forums"),
    }.items()},

    # ------------------------------------------------------------------ thirteen more mission sites, added December 6, 2026
    # Same settings as the thirteen above. "cut" is the day after the last good capture in the Wayback Machine's index (Explorer list,
    # 2026-12-06); keep_query follows only the query strings that were seen carrying page content on each host.
    **{k: dict(v, key=k, scripts=("none" if v.get("scripts_off") else "local"), storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, index_date="December 6, 2026",
               own_hosts=(v["domain"],), index=[v["domain"] + ".cdx.tsv"],
               extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "cdnjs.cloudflare.com", "code.jquery.com"),
               editions=[dict(name="main", prefix="", keyroot=v["keyroot"], hosts=(v["domain"],), cut=v["cut"], which=None, label="")],
               ended=(v["cut"], "its last captured page"),
               skip_paths=v.get("skip_paths", OLD_SKIP), keep_query=v.get("keep_query", r"^page=\d+$"), search_path=r"^/(search|site-search)(/|$)",
               search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query", "q", "searchtext"),
               scripts_off=v.get("scripts_off", False))
       for k, v in {
        "senegal": dict(name="USAID/Senegal", title="USAID/Senegal, Rebuilt", domain="senegal.usaid.gov", keyroot="gov,usaid,senegal)", cut="20130914000000",
                        what="the website of the USAID mission in Senegal (senegal.usaid.gov)"),
        "centralasia": dict(name="USAID/Central Asia", title="USAID/Central Asia, Rebuilt", domain="centralasia.usaid.gov", keyroot="gov,usaid,centralasia)", cut="20131013000000",
                            what="the website of the USAID mission in Central Asia (centralasia.usaid.gov), in English and Russian, with many reports as PDF files",
                            keep_query=r"^(page=(r_)?article-\d+|page=\d+|from_t=&page=article-\d+&start=\d+)$"),
        "russia": dict(name="USAID/Russia", title="USAID/Russia, Rebuilt", domain="russia.usaid.gov", keyroot="gov,usaid,russia)", cut="20120630000000",
                       what="the website of the USAID mission in Russia (russia.usaid.gov), in English and Russian",
                       keep_query=r"^(from=\d+&mode=\d+|partner_id=\d+|from=\d+&mode=\d+&partner_id=\d+|id=\d+&lang=\w+|id=\d+|progid=\d+&start=\d+|start=\d+|activity_id=\d+&from=\d+&mode=\d+|activity_descr=\d+&activity_id=\d+&mode=\d+)$"),
        "indonesia": dict(name="USAID/Indonesia", title="USAID/Indonesia, Rebuilt", domain="indonesia.usaid.gov", keyroot="gov,usaid,indonesia)", home="gov,usaid,indonesia)/en/home", versioned_css=True, search_once=True, title_from=("title",), title_strip=r"^USAID/Indonesia:[\s:]*|\s*\|\s*indonesia\.usaid\.gov$", search_glob="**/*.{html,htm,aspx,HTML,HTM,ASPX}", cut="20130929000000",
                          what="the website of the USAID mission in Indonesia (indonesia.usaid.gov)",
                          keep_query=r"^(id=\d+|page=\d+|tabstrip=\d+)$"),
        "romania": dict(name="USAID/Romania", title="USAID/Romania, Rebuilt", domain="romania.usaid.gov", keyroot="gov,usaid,romania)", cut="20100528000000",
                        what="the website of the USAID mission in Romania (romania.usaid.gov)"),
        "brazil": dict(name="USAID/Brazil", title="USAID/Brazil, Rebuilt", domain="brazil.usaid.gov", keyroot="gov,usaid,brazil)", cut="20131010000000",
                       what="the website of the USAID mission in Brazil (brazil.usaid.gov)"),
        "timor-leste": dict(name="USAID/Timor-Leste", title="USAID/Timor-Leste, Rebuilt", domain="timor-leste.usaid.gov", keyroot="gov,usaid,timor-leste)", cut="20130903000000",
                            what="the website of the USAID mission in Timor-Leste (timor-leste.usaid.gov)"),
        "bulgaria": dict(name="USAID/Bulgaria", title="USAID/Bulgaria, Rebuilt", domain="bulgaria.usaid.gov", keyroot="gov,usaid,bulgaria)", cut="20131013000000",
                         what="the website of the USAID mission in Bulgaria (bulgaria.usaid.gov)"),
        "colombia": dict(name="USAID/Colombia", title="USAID/Colombia, Rebuilt", domain="colombia.usaid.gov", keyroot="gov,usaid,colombia)", search_once=True, search_glob="**/*.{html,htm,aspx,HTML,HTM,ASPX}", cut="20130929000000",
                         what="the website of the USAID mission in Colombia (colombia.usaid.gov)",
                         keep_query=r"^(page=\d+|tabid=\d+)$"),
        "armenia": dict(name="USAID/Armenia", title="USAID/Armenia, Rebuilt", domain="armenia.usaid.gov", keyroot="gov,usaid,armenia)", cut="20131006000000",
                        what="the website of the USAID mission in Armenia (armenia.usaid.gov)",
                        keep_query=r"^(page=\d+|lang=\w+&pic_id=\d+|lang=\w+&loc_id=\d+&project_id=\d+)$"),
        "vietnam": dict(name="USAID/Vietnam", title="USAID/Vietnam, Rebuilt", domain="vietnam.usaid.gov", keyroot="gov,usaid,vietnam)", cut="20131013000000",
                        what="the website of the USAID mission in Vietnam (vietnam.usaid.gov)",
                        keep_query=r"^(q=node/\d+|q=taxonomy/term/\d+|page=\d+|page=\d+&q=taxonomy/term/\d+)$"),
        "eastafrica": dict(name="USAID/East Africa", title="USAID/East Africa, Rebuilt", domain="eastafrica.usaid.gov", keyroot="gov,usaid,eastafrica)", home="gov,usaid,eastafrica)/en/home", versioned_css=True, cut="20130724000000",
                           search_once=True, search_glob="**/*.{html,htm,aspx,HTML,HTM,ASPX}", title_from=("title",), title_strip=r"\s*\|\s*USAID East Africa Regional Mission$",
                           what="the website of USAID/East Africa (eastafrica.usaid.gov)"),
        "macedonia": dict(name="USAID/Macedonia", title="USAID/Macedonia, Rebuilt", domain="macedonia.usaid.gov", keyroot="gov,usaid,macedonia)", cut="20131006000000",
                          what="the website of the USAID mission in Macedonia (macedonia.usaid.gov), with many reports as PDF files"),
    }.items()},

    # ------------------------------------------------------------------ Egypt, El Salvador and Nepal missions, added December 23, 2026
    **{k: dict(v, key=k, scripts=("none" if v.get("scripts_off") else "local"), storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, index_date="December 23, 2026", since=v.get("since", ""), home=v.get("home", ""),
               own_hosts=(v["domain"],), index=[v["domain"] + ".cdx.tsv"],
               extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "cdnjs.cloudflare.com", "code.jquery.com"),
               editions=[dict(name="main", prefix="", keyroot=v["keyroot"], hosts=(v["domain"],), cut=v["cut"], which=None, label="")],
               ended=(v["cut"], "its last captured page"),
               skip_paths=v.get("skip_paths", OLD_SKIP), keep_query=v.get("keep_query", r"^page=\d+$"), search_path=r"^/(search|site-search)(/|$)",
               search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query", "q", "searchtext"),
               scripts_off=v.get("scripts_off", False))
       for k, v in {
        "egypt": dict(repair_access=True, name="USAID/Egypt", title="USAID/Egypt, Rebuilt", domain="egypt.usaid.gov", keyroot="gov,usaid,egypt)", home="gov,usaid,egypt)/en/pages/default.aspx",
                      cut="20131011000000", since="20110101000000",    # before 2011 the bare address showed a business procurement site
                      search_once=True, title_from=("title",),
                   ended_text="The Wayback Machine's captures of egypt.usaid.gov from October 26, 2013, 02:32 UTC show the address forwarding to www.usaid.gov/egypt.",
                   what="the website of the USAID mission in Egypt (egypt.usaid.gov)",
                      xml_menus=True, search_glob="**/*.{html,htm,aspx,HTML,HTM,ASPX}",
        skip_paths=OLD_SKIP + r"|/(_vti_bin|_layouts)(/|$)|/goodbye\.htm"),
        "elsalvador": dict(repair_access=True, name="USAID/El Salvador", title="USAID/El Salvador, Rebuilt", domain="elsalvador.usaid.gov", keyroot="gov,usaid,elsalvador)", cut="20130728000000",
                           fix_height=True, search_once=True, title_from=("title", "h1, h2, h3"), title_strip=r"^(USAID/El Salvador (Newsroom|Noticias)\.?|Untitled Document$)",
                   ended_text="The Wayback Machine's captures of elsalvador.usaid.gov from March 30, 2014, 22:59 UTC show the address forwarding to www.usaid.gov/el-salvador.",
                   what="the website of the USAID mission in El Salvador (elsalvador.usaid.gov), in Spanish and English",
                           keep_query=r"^(?:(?:categoria|seccion|noticia|idi|filtrar|year|contenido|album|titular|video|pagenum_rs\w+|totalrows_rs\w+)=[^&]*&?)+$"),
        "nepal": dict(repair_access=True, name="USAID/Nepal", title="USAID/Nepal, Rebuilt", domain="nepal.usaid.gov", keyroot="gov,usaid,nepal)", cut="20121205000000",
                      search_once=True, title_from=(".contentheading", ".componentheading", "h3", "title"),
                   skip_paths=OLD_SKIP + r"|/(_vti_bin|_layouts|plugins)(/|$)|(/index\.php){2,}|index\.php/.+/index\.php",
                   ended_text="The Wayback Machine's captures of nepal.usaid.gov from February 13, 2013, 22:06 UTC show the address forwarding to www.usaid.gov/where-we-work/asia/nepal.",
                   what="the website of the USAID mission in Nepal (nepal.usaid.gov)",
                      keep_query=r"^start=\d+$"),
    }.items()},
}

# ------------------------------------------------------------------ ten more sites, added December 24, 2026
# Former USAID and USAID-funded project sites whose addresses now show something else or are gone, and two usaid.gov hosts.
# Each "cut" is set from the home page's captures so that nothing captured after the address changed hands is used.
_PLONE_SKIP = (DRUPAL_SKIP + r"|/(view|image_view|image_view_fullscreen|folder_listing|folder_summary_view|login_form|join_form|sendto_form|mail_password_form|accessibility-info|contact-info)$"
               r"|/(members|group_member_info|acl_users|author|search_form)(/|$)|/@@|/\+\+")
SITES.update({
    k: dict(v, key=k, scripts=("none" if v.get("scripts_off") else "local"), storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, repair_access=True,
            index_date="December 24, 2026", since=v.get("since", ""), home=v.get("home", ""), own_hosts=(v["domain"],), index=[v["domain"] + ".cdx.tsv"],
            extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "cdnjs.cloudflare.com", "code.jquery.com", "maxcdn.bootstrapcdn.com", "use.fontawesome.com", "use.typekit.net", "p.typekit.net"),
            editions=[dict(name="main", prefix="", keyroot=v["keyroot"], hosts=(v["domain"],), cut=v["cut"], which=None, label="")],
            ended=(v["cut"], "its last captured page"), skip_paths=v.get("skip_paths", DRUPAL_SKIP), keep_query=v.get("keep_query", r"^page=\d+$"),
            search_path=r"^/(search|site-search)(/|$)", search_once=True,
            search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query", "q", "searchtext", "SearchableText"), scripts_off=v.get("scripts_off", False))
    for k, v in {
        "rmportal": dict(name="RMPortal", title="RMPortal, Rebuilt", domain="rmportal.net", keyroot="net,rmportal)", cut="20220901000000",
            what="USAID's Natural Resource Management and Development Portal (rmportal.net), with a library, training material, tools and news",
            skip_paths=_PLONE_SKIP, keep_query=r"^b_start:int=\d+$",
            # the site's own top links are placed at the top of the window, where our banner now is
            page_css="#portal-siteactions,#portal-siteactions li{position:static!important;margin:0!important}#portal-siteactions{text-align:right;padding:4px 1em!important}#portal-siteactions li{display:inline-block;padding:0 8px!important}",
            ended_text="From September 2022 the Wayback Machine's copies of this address's home page show another page (\"CSA Home — CSA IAWG\"), and its copy of September 9, 2026 is titled \"Instant Withdrawal Crypto Casinos - Best US Options\". Only copies from before September 1, 2022 are used here."),
        "igwg": dict(name="Interagency Gender Working Group", title="IGWG, Rebuilt", domain="igwg.org", keyroot="org,igwg)", cut="20250901000000",
            what="the website of the Interagency Gender Working Group (igwg.org), with resources, trainings and events on gender equity and health",
            skip_paths=WP_SKIP + r"|/events/(\d{4}-\d{2}|list|month|today|tag)(/|$)|/(tag|sitecore)/",
            ended_text="The Wayback Machine's copy of this address's home page of October 8, 2026 is titled \"Best Online Casinos in Canada: Best Picks for 2026 Guide\". Only copies from before September 1, 2025 are used here."),
        "mcsprogram": dict(name="Maternal and Child Survival Program", title="Maternal and Child Survival Program, Rebuilt", domain="mcsprogram.org", keyroot="org,mcsprogram)", cut="20250801000000",
            what="the website of the Maternal and Child Survival Program (mcsprogram.org), a USAID program that ended in December 2019",
            skip_paths=WP_SKIP + r"|/book-search/", since="20140101000000",
            # the home page video is now a link: let its box shrink to fit instead of leaving a screen of white
            page_css=".embed-container:has(>a){height:auto!important;padding:12px 20px!important;text-align:center}.embed-container>a{position:static!important;display:inline-block;height:auto!important}",
            ended_text="From August 10, 2025 the Wayback Machine's copies of this address's home page are titled only with the address, and are not the program's site. Only copies from before August 1, 2025 are used here."),
        "advancingpartners": dict(name="Advancing Partners & Communities", title="Advancing Partners & Communities, Rebuilt", domain="advancingpartners.org", keyroot="org,advancingpartners)", cut="20260701000000",
            what="the archive website of the Advancing Partners & Communities project (advancingpartners.org), which ended in December 2019",
            ended_text="The Wayback Machine's copy of this address's home page of July 17, 2026 is titled \"Gas Terus! Mainkan Situs Toto OLXTOTO...\", a betting page. Only copies from before July 1, 2026 are used here."),
        "nutritioninnovationlab": dict(name="Nutrition Innovation Lab", title="Nutrition Innovation Lab, Rebuilt", domain="nutritioninnovationlab.org", keyroot="org,nutritioninnovationlab)", cut="20260401000000",
            what="the website of the Feed the Future Innovation Lab for Nutrition (nutritioninnovationlab.org), with publications, events and country work",
            skip_paths=DRUPAL_SKIP + r"|^/index\.php",
            ended_text="When checked on December 24, 2026 this address showed a betting page. The Wayback Machine's copies of the home page through March 2026 show the lab's site; only copies from before April 1, 2026 are used here."),
        "hciproject": dict(name="Health Care Improvement Portal", title="USAID Health Care Improvement Portal, Rebuilt", domain="hciproject.org", keyroot="org,hciproject)", cut="20160401000000",
            # the 2014 home pages name a banner picture that was never saved as a picture: use the November 2013 home page
            home_before="20140101000000",
            what="the USAID Health Care Improvement Portal (hciproject.org), with improvement methods, tools and reports", since="20080101000000",
            # an /index.html saved in 2008 would otherwise take the place of the 2014 home page
            skip_paths=DRUPAL_SKIP + r"|^/index\.html$",
            ended_text="From April 18, 2016 the Wayback Machine's copies of this address's home page show other sites, including betting pages from 2019 to 2022. Only copies from before April 1, 2016 are used here."),
        "encapafrica": dict(name="ENCAP Africa", title="ENCAP Africa, Rebuilt", domain="encapafrica.org", keyroot="org,encapafrica)", cut="20191001000000",
            what="a website of USAID's Africa Bureau, Office of Sustainable Development (encapafrica.org), with environmental compliance training courses and material",
            # pages that list course participants by name are left out
            skip_paths=OLD_SKIP + r"|/(fullparticipantinfo|getcourseparticipants)\.cfm" + r"|^/index\.html?$", keep_query=r"^courseid=\d+$",
            ended_text="From October 30, 2019 the Wayback Machine's copies of this address are of a WordPress remake of the site, which by August 2020 carried betting posts, and from January 26, 2021 its home page is a betting page. Only copies from before October 1, 2019 are used here."),
        "frameweb": dict(name="FRAMEweb", title="FRAMEweb, Rebuilt", domain="frameweb.org", keyroot="org,frameweb)", cut="20230901000000",
            # later copies of the bare address are stubs and notices: the front page is the July 2005 portal home, whose pictures were all saved
            home_before="20050801000000",
            what="FRAMEweb (frameweb.org), a peer-to-peer network of natural resource management practitioners",
            skip_paths=OLD_SKIP + r"|/(onlog|logon|search|searchbytag|recherche|error)[a-z0-9_]*\.(aspx|html|php)" + r"|^/index\.html?$", keep_query=r"^(?:(?:id|ID|ID2|lang)=[^&]*&?)+$",
            ended_text="From September 24, 2023 the Wayback Machine's copies of this address's home page are betting pages. Only copies from before September 1, 2023 are used here."),
        "egateg": dict(name="USAID Economic Growth", title="USAID Economic Growth, Rebuilt", domain="egateg.usaid.gov", keyroot="gov,usaid,egateg)", cut="20160101000000",
            what="the economic growth resource website of USAID (egateg.usaid.gov)", since="20110101000000", skip_paths=OLD_SKIP + r"|/print(/|$)",
            ended_text="The Wayback Machine's last copy of this site's home page is from April 19, 2015; its capture of September 6, 2015 is a forward to another page of the same address."),
        "ethiopia": dict(name="USAID/Ethiopia", title="USAID/Ethiopia, Rebuilt", domain="ethiopia.usaid.gov", keyroot="gov,usaid,ethiopia)", cut="20140101000000",
            what="the website of the USAID mission in Ethiopia (ethiopia.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's capture of ethiopia.usaid.gov of March 26, 2014 is a forward to www.usaid.gov/ethiopia."),
    }.items()
})


# ------------------------------------------------------------------ the next ten, added December 25, 2026
SITES.update({
    k: dict(v, key=k, scripts=("none" if v.get("scripts_off") else "local"), storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, repair_access=True,
            index_date="December 25, 2026", since=v.get("since", ""), home=v.get("home", ""), own_hosts=(v["domain"],), index=[v["domain"] + ".cdx.tsv"],
            extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "cdnjs.cloudflare.com", "code.jquery.com", "maxcdn.bootstrapcdn.com", "use.fontawesome.com", "use.typekit.net", "p.typekit.net") + v.get("cdn", ()),
            editions=[dict(name="main", prefix="", keyroot=v["keyroot"], hosts=(v["domain"],), cut=v["cut"], which=None, label="")],
            ended=(v["cut"], "its last captured page"), skip_paths=v.get("skip_paths", DRUPAL_SKIP), keep_query=v.get("keep_query", r"^page=\d+$"),
            search_path=r"^/(search|site-search)(/|$)", search_once=True,
            search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query", "q", "searchtext", "SearchableText"), scripts_off=v.get("scripts_off", False))
    for k, v in {
        "transition": dict(name="USAID's previous website (transition.usaid.gov)", title='USAID Transition Site, Rebuilt', domain="transition.usaid.gov", keyroot="gov,usaid,transition)", cut="20250120000000",
            what='the archive USAID kept of its previous website, at transition.usaid.gov',
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)",
            ended_text='The home page copy of June 11, 2012 calls this address "an archive of our previous site". From 2016 the Wayback Machine also records forwards at this address. Only copies from before January 20, 2025 are used here.'),
        "frontiers": dict(name='Frontiers in Development', title='Frontiers in Development, Rebuilt', domain="frontiers.usaid.gov", keyroot="gov,usaid,frontiers)", cut="20120901000000",
            what="USAID's Frontiers in Development website (frontiers.usaid.gov)",
            cdn=("dcl1uzhiqmvrn.cloudfront.net",),
            ended_text="The Wayback Machine's copy of this address's home page of September 18, 2012 is the main USAID website (titled \"U.S. Agency for International Development\"), and later copies include many of that site's pages. Only copies from before September 1, 2012 are used here."),
        "microlinks": dict(cdn=('microlinks.kdid.org',), name='microLINKS', title='microLINKS, Rebuilt', domain="microlinks.org", keyroot="org,microlinks)", cut="20220101000000",
            what="microLINKS, USAID's knowledge-sharing website on microenterprise development (microlinks.org)",
            skip_paths=WP_SKIP + r"|/do_redirect\.php|^/(user|users|admin|print|printmail)(/|$)"
            # two blog pages whose saved copies carry an inserted link to a replica-watch shop
            r"|^/blog/(gettin[^/]*gif-fy-it[^/]*|seeking-indicators-system-health)/?$", keep_query=r"^(?:(?:id|id2|eid|eid2|page)=[^&]*&?)+$",
            ended_text="The Wayback Machine's copy of this address's home page of January 4, 2022 is an online gambling blog. Only copies from before January 1, 2022 are used here."),
        "e2aproject": dict(cdn=('dev-e2a-project.pantheonsite.io',), name='E2A: Evidence to Action', title='E2A, Rebuilt', domain="e2aproject.org", keyroot="org,e2aproject)", cut="20250301000000",
            what='the website of the Evidence to Action (E2A) project (e2aproject.org)',
            skip_paths=WP_SKIP,
            ended_text="The Wayback Machine's copy of this address's home page of March 3, 2025 is a slot betting page. Only copies from before March 1, 2025 are used here."),
        "leafasia": dict(name='USAID LEAF', title='USAID LEAF, Rebuilt', domain="leafasia.org", keyroot="org,leafasia)", cut="20220801000000",
            what="the website of USAID's Lowering Emissions in Asia's Forests (LEAF) program (leafasia.org)",
            skip_paths=DRUPAL_SKIP,
            ended_text="The Wayback Machine's copy of this address's home page of September 1, 2022 is a lottery betting page. Only copies from before August 1, 2022 are used here."),
        "usaidrdw": dict(cdn=('usaidwildlifeasia.org',), name='USAID Wildlife Asia', title='USAID Wildlife Asia, Rebuilt', domain="usaidrdw.org", keyroot="org,usaidrdw)", cut="20260501000000",
            # the site's script puts an icon before every secure link, and its icon font was never saved
            page_css="i.glyphicon.link-https{display:none!important}",
            what='the website of USAID Wildlife Asia, on reducing demand for wildlife (usaidrdw.org)',
            skip_paths=_PLONE_SKIP, keep_query=r"^b_start:int=\d+$",
            ended_text="The Wayback Machine's copy of this address's home page of May 1, 2026 is a betting page. Only copies from before May 1, 2026 are used here."),
        "phrplus": dict(name='PHRplus', title='PHRplus, Rebuilt', domain="phrplus.org", keyroot="org,phrplus)", cut="20170101000000",
            what='the website of the Partners for Health Reformplus (PHRplus) project (phrplus.org)',
            skip_paths=OLD_SKIP,
            ended_text="Copies of this site captured in 2017 include an inserted payday loan link (March 3, 2017) and advertising code (from November 2017), and the home page copy of June 9, 2020 is a page of supplement reviews. Only copies from before January 1, 2017 are used here."),
        "postabortioncare": dict(cdn=('dev-postabortioncare-wordpress.pantheonsite.io', 'live-postabortion-test.pantheonsite.io', 'live-postabortioncare-v2.pantheonsite.io'), name='Postabortion Care', title='Postabortion Care, Rebuilt', domain="postabortioncare.org", keyroot="org,postabortioncare)", cut="20251101000000",
            what='a resource website on postabortion care (postabortioncare.org)',
            skip_paths=DRUPAL_SKIP + r"|/(wp-content|wp-json|wp-admin|wp-includes|feed)(/|$)",
            ended_text='When checked on December 24, 2026 this address forwarded to a game and betting portal. Only copies from before November 1, 2025 are used here.'),
        "africairs": dict(name='Africa Indoor Residual Spraying (AIRS)', title='Africa IRS, Rebuilt', domain="africairs.net", keyroot="net,africairs)", cut="20250101000000",
            what="the website of the President's Malaria Initiative's Africa Indoor Residual Spraying (AIRS) project (africairs.net)",
            skip_paths=WP_SKIP + r"|^/tag/",
            ended_text="The Wayback Machine's copy of this address's home page of March 4, 2025 is a slot betting page. Only copies from before January 1, 2025 are used here."),
        "rtachesn": dict(cdn=('stage.norcusaidrtac.byf1.io', 'unpkg.com'), name='Research Technical Assistance Center', title='Research Technical Assistance Center, Rebuilt', domain="rtachesn.org", keyroot="org,rtachesn)", cut="20260101000000",
            what='the website of the Research Technical Assistance Center (rtachesn.org)',
            skip_paths=WP_SKIP,
            ended_text="The Wayback Machine's copy of this address's home page of January 6, 2026 is a betting page. Only copies from before January 1, 2026 are used here."),
    }.items()
})


# ------------------------------------------------------------------ twenty more, added December 25, 2026
SITES.update({
    k: dict(v, key=k, scripts=("none" if v.get("scripts_off") else "local"), storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, repair_access=True,
            index_date="December 25, 2026", since=v.get("since", ""), home=v.get("home", ""), own_hosts=(v["domain"],), index=[v["domain"] + ".cdx.tsv"],
            extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "cdnjs.cloudflare.com", "code.jquery.com", "maxcdn.bootstrapcdn.com", "use.fontawesome.com", "use.typekit.net", "p.typekit.net") + v.get("cdn", ()),
            editions=[dict(name="main", prefix="", keyroot=v["keyroot"], hosts=(v["domain"],), cut=v["cut"], which=None, label="", reject=v.get("reject"))],
            ended=(v["cut"], "its last captured page"), skip_paths=v.get("skip_paths", DRUPAL_SKIP), keep_query=v.get("keep_query", r"^page=\d+$"),
            search_path=r"^/(search|site-search)(/|$)", search_once=True,
            search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query", "q", "searchtext", "SearchableText"), scripts_off=v.get("scripts_off", False))
    for k, v in {
        "mongolia": dict(name="USAID/Mongolia", title="USAID/Mongolia, Rebuilt", domain="mongolia.usaid.gov", keyroot="gov,usaid,mongolia)", cut="20140101000000",
            what="the website of the USAID mission in Mongolia (mongolia.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 13, 2013; its capture of November 4, 2013 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "nicaragua": dict(name="USAID/Nicaragua", title="USAID/Nicaragua, Rebuilt", domain="nicaragua.usaid.gov", keyroot="gov,usaid,nicaragua)", cut="20140101000000",
            what="the website of the USAID mission in Nicaragua (nicaragua.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 12, 2013; its capture of October 27, 2013 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "iraq": dict(name="USAID/Iraq", title="USAID/Iraq, Rebuilt", domain="iraq.usaid.gov", keyroot="gov,usaid,iraq)", cut="20140101000000",
            what="the website of the USAID mission in Iraq (iraq.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 26, 2013; its capture of July 12, 2014 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "paraguay": dict(name="USAID/Paraguay", title="USAID/Paraguay, Rebuilt", domain="paraguay.usaid.gov", keyroot="gov,usaid,paraguay)", cut="20140101000000",
            what="the website of the USAID mission in Paraguay (paraguay.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from August 12, 2013; its capture of March 31, 2014 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "ecuador": dict(name="USAID/Ecuador", title="USAID/Ecuador, Rebuilt", domain="ecuador.usaid.gov", home_before="20120101000000", keyroot="gov,usaid,ecuador)", cut="20140101000000",
            what="the website of the USAID mission in Ecuador (ecuador.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from July 22, 2013; its capture of November 4, 2013 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "nigeria": dict(name="USAID/Nigeria", title="USAID/Nigeria, Rebuilt", domain="nigeria.usaid.gov", home_before="20120101000000", keyroot="gov,usaid,nigeria)", cut="20140101000000",
            what="the website of the USAID mission in Nigeria (nigeria.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from July 24, 2013; its capture of March 28, 2014 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "serbia": dict(name="USAID/Serbia and Montenegro", title="USAID/Serbia and Montenegro, Rebuilt", domain="serbia.usaid.gov", keyroot="gov,usaid,serbia)", cut="20140101000000",
            what="the website of the USAID mission in Serbia and Montenegro (serbia.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from July 5, 2008; its capture of September 20, 2008 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "cambodia": dict(name="USAID/Cambodia", title="USAID/Cambodia, Rebuilt", domain="cambodia.usaid.gov", keyroot="gov,usaid,cambodia)", cut="20140101000000",
            what="the website of the USAID mission in Cambodia (cambodia.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 23, 2013; its capture of July 3, 2014 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "liberia": dict(name="USAID/Liberia", title="USAID/Liberia, Rebuilt", domain="liberia.usaid.gov", home_before="20120101000000", keyroot="gov,usaid,liberia)", cut="20140101000000",
            what="the website of the USAID mission in Liberia (liberia.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from July 19, 2013; its capture of October 22, 2013 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "azerbaijan": dict(name="USAID/Azerbaijan", title="USAID/Azerbaijan, Rebuilt", domain="azerbaijan.usaid.gov", keyroot="gov,usaid,azerbaijan)", cut="20140101000000",
            what="the website of the USAID mission in Azerbaijan (azerbaijan.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 30, 2013; its capture of February 22, 2015 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "jordan": dict(name="USAID/Jordan", title="USAID/Jordan, Rebuilt", domain="jordan.usaid.gov", keyroot="gov,usaid,jordan)", cut="20140101000000",
            what="the website of the USAID mission in Jordan (jordan.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from February 13, 2012; its capture of April 22, 2012 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "jamaica": dict(name="USAID/Jamaica", title="USAID/Jamaica, Rebuilt", domain="jamaica.usaid.gov", home="gov,usaid,jamaica)/en/index.aspx", keyroot="gov,usaid,jamaica)", cut="20140101000000",
            what="the website of the USAID mission in Jamaica (jamaica.usaid.gov)",
            skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 27, 2010; its capture of February 13, 2013 is a forward to another address. Only copies from before January 1, 2014 are used here."),
        "satradehub": dict(name="Southern Africa Trade Hub", title="Southern Africa Trade Hub, Rebuilt", domain="satradehub.org", reject=rb"(?i)viagra|cialis|levitra|href=.[^>]{0,80}(casino|payday|pills|pharmacy)", keyroot="org,satradehub)", cut="20220101000000",
            what="the website of the Southern Africa Trade Hub (satradehub.org)",
            skip_paths=WP_SKIP + r"|/tag/", keep_query=r"^(?:p|page_id|paged)=\d+$",
            ended_text="The Wayback Machine's copies of this address's home page from April 2022 are an empty page and then another site. Only copies from before January 1, 2022 are used here."),
        "policyproject": dict(name="The POLICY Project", title="The POLICY Project, Rebuilt", domain="policyproject.com", keyroot="com,policyproject)", cut="20250101000000",
            what="the website of the POLICY Project (policyproject.com)",
            skip_paths=OLD_SKIP, keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's copy of this address's home page of February 7, 2026 is an expired-registration notice. Only copies from before January 1, 2025 are used here."),
        "eatradehub": dict(name="East Africa Trade and Investment Hub", title="East Africa Trade and Investment Hub, Rebuilt", domain="eatradehub.org", keyroot="org,eatradehub)", cut="20230601000000",
            what="the website of the USAID East Africa Trade and Investment Hub (eatradehub.org)",
            skip_paths=WP_SKIP + r"|/tag/", keep_query=r"^(?:p|page_id|paged)=\d+$",
            ended_text="The Wayback Machine's copy of this address's home page of June 13, 2023 is an online loans page. Only copies from before June 1, 2023 are used here."),
        "ehproject": dict(name="Environmental Health Project", title="Environmental Health Project, Rebuilt", domain="ehproject.org", keyroot="org,ehproject)", cut="20221101000000",
            what="the website of Environmental Health at USAID (ehproject.org)",
            skip_paths=OLD_SKIP, keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="From December 2022 the Wayback Machine's copies of this address's home page are of another site, a health blog. Only copies from before November 1, 2022 are used here."),
        "usaidlandtenure": dict(name="Land Tenure and Property Rights Portal", title="Land Tenure and Property Rights Portal, Rebuilt", domain="usaidlandtenure.net", keyroot="net,usaidlandtenure)", cut="20170101000000",
            what="USAID's Land Tenure and Property Rights Portal (usaidlandtenure.net)",
            skip_paths=DRUPAL_SKIP, ended_text="The Wayback Machine's copy of this address's home page of March 27, 2017 is the LandLinks site, and copies from 2019 on are placeholder and betting pages. Only copies from before January 1, 2017 are used here."),
        "actntdswest": dict(name="Act to End NTDs | West", title="Act to End NTDs | West, Rebuilt", domain="actntdswest.org", keyroot="org,actntdswest)", cut="20260101000000",
            what="the website of USAID's Act to End Neglected Tropical Diseases | West program (actntdswest.org)",
            skip_paths=DRUPAL_SKIP, ended_text="The Wayback Machine's copy of this address's home page of August 18, 2026 is an online casino page. Only copies from before January 1, 2026 are used here."),
        "c-changeprogram": dict(name="C-Change", title="C-Change, Rebuilt", domain="c-changeprogram.org", keyroot="org,c-changeprogram)", cut="20200101000000",
            what="the website of the C-Change (Communication for Change) program (c-changeprogram.org)",
            skip_paths=DRUPAL_SKIP, ended_text="The Wayback Machine's copy of this address's home page of January 19, 2022 carries inserted cryptocurrency trading links. Only copies from before January 1, 2020 are used here."),
        "qaproject": dict(name="Quality Assurance Project", title="Quality Assurance Project, Rebuilt", domain="qaproject.org", keyroot="org,qaproject)", cut="20160101000000",
            what="the website of the Quality Assurance Project (qaproject.org)",
            skip_paths=OLD_SKIP, keep_query=r"^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$",
            ended_text="The Wayback Machine's copy of this address's home page of March 21, 2016 is a page in Japanese about nightclub jobs. Only copies from before January 1, 2016 are used here."),
    }.items()
})


# ------------------------------------------------------------------ thirty more, added December 25, 2026
for _k, _v in {
    'srilanka': dict(name='USAID/Sri Lanka', title='USAID/Sri Lanka, Rebuilt', domain='srilanka.usaid.gov', keyroot='gov,usaid,srilanka)', cut="20140101000000", what='the website of the USAID mission in Sri Lanka (srilanka.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from August 30, 2013; its capture of October 20, 2013 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:action_id|speech_id|district_id|prog_id|action_year|page|ID|id)=[^&]*&?)+$', home_before='20130101000000'),
    'bolivia': dict(name='USAID/Bolivia', title='USAID/Bolivia, Rebuilt', domain='bolivia.usaid.gov', keyroot='gov,usaid,bolivia)', cut="20140101000000", what='the website of the USAID mission in Bolivia (bolivia.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from August 22, 2013; its capture of May 31, 2014 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'madagascar': dict(name='USAID/Madagascar', title='USAID/Madagascar, Rebuilt', domain='madagascar.usaid.gov', keyroot='gov,usaid,madagascar)', cut="20140101000000", what='the website of the USAID mission in Madagascar (madagascar.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from July 8, 2013; its capture of November 21, 2014 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'peru': dict(name='USAID/Peru', title='USAID/Peru, Rebuilt', domain='peru.usaid.gov', keyroot='gov,usaid,peru)', cut="20140101000000", what='the website of the USAID mission in Peru (peru.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from October 5, 2013; its capture of December 5, 2013 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'mali': dict(name='USAID/Mali', title='USAID/Mali, Rebuilt', domain='mali.usaid.gov', keyroot='gov,usaid,mali)', cut="20140101000000", what='the website of the USAID mission in Mali (mali.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 11, 2008; its capture of May 29, 2008 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:lan|skin|so|CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$', home_before='20080101000000'),
    'bosnia': dict(home='gov,usaid,bosnia)/home.htm', name='USAID/Bosnia and Herzegovina', title='USAID/Bosnia and Herzegovina, Rebuilt', domain='bosnia.usaid.gov', keyroot='gov,usaid,bosnia)', cut="20140101000000", what='the website of the USAID mission in Bosnia and Herzegovina (bosnia.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from September 28, 2009; its capture of May 27, 2010 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'tanzania': dict(name='USAID/Tanzania', title='USAID/Tanzania, Rebuilt', domain='tanzania.usaid.gov', keyroot='gov,usaid,tanzania)', cut="20140101000000", what='the website of the USAID mission in Tanzania (tanzania.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from July 24, 2008; its capture of August 16, 2008 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'ghana': dict(name='USAID/Ghana', title='USAID/Ghana, Rebuilt', domain='ghana.usaid.gov', keyroot='gov,usaid,ghana)', cut="20140101000000", what='the website of the USAID mission in Ghana (ghana.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from July 17, 2013; its capture of March 30, 2014 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'zambia': dict(name='USAID/Zambia', title='USAID/Zambia, Rebuilt', domain='zambia.usaid.gov', keyroot='gov,usaid,zambia)', cut="20140101000000", what='the website of the USAID mission in Zambia (zambia.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from August 27, 2013; its capture of June 13, 2014 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'croatia': dict(name='USAID/Croatia', title='USAID/Croatia, Rebuilt', domain='croatia.usaid.gov', keyroot='gov,usaid,croatia)', cut="20090101000000", what='the website of the USAID mission in Croatia (croatia.usaid.gov)', ended_text="The Wayback Machine's copy of this address's home page of February 14, 2009 is a web server's default page. Only copies from before January 1, 2009 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$', home_before='20081001000000'),
    'lebanon': dict(name='USAID/Lebanon', title='USAID/Lebanon, Rebuilt', domain='lebanon.usaid.gov', keyroot='gov,usaid,lebanon)', cut="20140101000000", what='the website of the USAID mission in Lebanon (lebanon.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from July 23, 2008; its capture of September 17, 2008 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'uganda': dict(name='USAID/Uganda', title='USAID/Uganda, Rebuilt', domain='uganda.usaid.gov', keyroot='gov,usaid,uganda)', cut="20140101000000", what='the website of the USAID mission in Uganda (uganda.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 12, 2013; its capture of August 28, 2014 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$', reject=b'has been suspended'),
    'rwanda': dict(name='USAID/Rwanda', title='USAID/Rwanda, Rebuilt', domain='rwanda.usaid.gov', keyroot='gov,usaid,rwanda)', cut="20080501000000", what='the website of the USAID mission in Rwanda (rwanda.usaid.gov)', ended_text="The Wayback Machine's copy of this address's home page of June 19, 2009 is an under-construction notice pointing to usaid.gov. Only copies from before May 1, 2008 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'rcsa': dict(name='USAID Regional Center for Southern Africa', title='USAID Regional Center for Southern Africa, Rebuilt', domain='rcsa.usaid.gov', keyroot='gov,usaid,rcsa)', cut="20140101000000", what="the website of USAID's Regional Center for Southern Africa (rcsa.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 9, 2008. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:sectid|recid|page|ID|id)=[^&]*&?)+$', home_before='20080101000000'),
    'projects-albania': dict(name='USAID/Albania Projects', title='USAID/Albania Projects, Rebuilt', domain='projects-albania.usaid.gov', keyroot='gov,usaid,projects-albania)', cut="20140101000000", what="USAID/Albania's projects website (projects-albania.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 18, 2013. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:albid|page|ID|id)=[^&]*&?)+$'),
    'pvo': dict(name='U.S. PVO Registry', title='U.S. PVO Registry, Rebuilt', domain='pvo.usaid.gov', keyroot='gov,usaid,pvo)', cut="20170101000000", what="USAID's registry of U.S. private voluntary organizations (pvo.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from December 17, 2016; its capture of January 9, 2017 is a forward to another address. Only copies from before January 1, 2017 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$', home='gov,usaid,pvo)/usaid'),
    'trainethelp': dict(fix_height=True, name='TraiNet Help', title='TraiNet Help, Rebuilt', domain='trainethelp.usaid.gov', keyroot='gov,usaid,trainethelp)', cut="20190101000000", what="the support site for TraiNet, USAID's participant training system (trainethelp.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from December 5, 2018; its capture of August 10, 2019 is a forward to another address. Only copies from before January 1, 2019 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:mission|page|ID|id)=[^&]*&?)+$'),
    'africastories': dict(name='USAID in Africa: Success Stories', title='USAID in Africa: Success Stories, Rebuilt', domain='africastories.usaid.gov', keyroot='gov,usaid,africastories)', cut="20140101000000", what="USAID's success stories from Africa (africastories.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from March 13, 2012. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp|/(print|email)_story\.cfm", keep_query='(?i)^(?:(?:storyID|countryID|sectorID|yearID|page|ID|id)=[^&]*&?)+$'),
    'africaphotos': dict(name='USAID in Africa: Photo Library', title='USAID in Africa: Photo Library, Rebuilt', domain='africaphotos.usaid.gov', keyroot='gov,usaid,africaphotos)', cut="20140101000000", what="USAID's Africa photo library (africaphotos.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 14, 2012. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp|/mail\.cfm", keep_query='(?i)^(?:(?:fromhome|Photo_ID|Country_ID|Sector_ID|Keyword_ID|StartRow|page|ID|id)=[^&]*&?)+$'),
    'ict': dict(name='ICT@USAID', title='ICT@USAID, Rebuilt', domain='ict.usaid.gov', keyroot='gov,usaid,ict)', cut="20140101000000", what='ICT@USAID, on information and communication technology for development (ict.usaid.gov)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from December 2, 2008; its capture of November 6, 2010 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:agree_id|document_key|Photo_ID|page|ID|id)=[^&]*&?)+$', home_before='20081101000000'),
    'forward': dict(name='USAID Forward', title='USAID Forward, Rebuilt', domain='forward.usaid.gov', keyroot='gov,usaid,forward)', cut="20130101000000", what="the website of the USAID Forward reforms (forward.usaid.gov)", ended_text="The Wayback Machine's copy of this address's home page of February 13, 2013 is a notice that the site has moved. Only copies from before January 1, 2013 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)", keep_query='(?i)^(?:(?:page|ID|id)=[^&]*&?)+$'),
    '50th': dict(name="USAID's 50th Anniversary", title="USAID's 50th Anniversary, Rebuilt", domain='50.usaid.gov', keyroot='gov,usaid,50)', cut="20160101000000", what="the website for USAID's 50th anniversary (50.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 11, 2015; its capture of July 21, 2015 is an error page. Only copies from before January 1, 2016 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'hurricane': dict(name='USAID Hurricane Relief', title='USAID Hurricane Relief, Rebuilt', domain='hurricane.info.usaid.gov', keyroot='gov,usaid,info,hurricane)', cut="20140101000000", what="USAID's hurricane relief and reconstruction pages (hurricane.info.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from May 18, 2008; its capture of June 11, 2008 is a forward to another address. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'ghiqc': dict(name='USAID Global Health IQCs', title='USAID Global Health IQCs, Rebuilt', domain='ghiqc.usaid.gov', keyroot='gov,usaid,ghiqc)', cut="20140101000000", what="the website on USAID's global health contracting vehicles (ghiqc.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from March 11, 2013. Only copies from before January 1, 2014 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    '5thbday': dict(name='Every Child Deserves a 5th Birthday', title='Every Child Deserves a 5th Birthday, Rebuilt', domain='5thbday.usaid.gov', keyroot='gov,usaid,5thbday)', cut="20170101000000", what="the website of USAID's 5th Birthday child survival campaign (5thbday.usaid.gov)", ended_text="The Wayback Machine's last copy of this address's home page that answered is from December 10, 2016; its capture of May 4, 2017 is an error page. Only copies from before January 1, 2017 are used here.", skip_paths=OLD_SKIP + r"|/(print|printmail)(/|$)|/print\.asp", keep_query='(?i)^(?:(?:code|page|ID|id)=[^&]*&?)+$', home='gov,usaid,5thbday)/pages/home.aspx'),
    'africanstrategies4health': dict(name='African Strategies for Health', title='African Strategies for Health, Rebuilt', domain='africanstrategies4health.org', keyroot='org,africanstrategies4health)', cut="20250101000000", what='the website of the African Strategies for Health project (africanstrategies4health.org)', ended_text="The Wayback Machine's copy of this address's home page of April 15, 2026 is a different site, on wellness planning. Only copies from before January 1, 2025 are used here.", skip_paths=OLD_SKIP, keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'stoppingassuccess': dict(name='Stopping As Success', title='Stopping As Success, Rebuilt', domain='stoppingassuccess.org', keyroot='org,stoppingassuccess)', cut="20260101000000", what='the website of Stopping As Success (stoppingassuccess.org)', ended_text="The Wayback Machine's captures of this address's home page of January 26, 2026 are forwards to another address. Only copies from before January 1, 2026 are used here.", skip_paths=WP_SKIP + r"|/tag/", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'swpwater': dict(name='Sustainable Water Partnership', title='Sustainable Water Partnership, Rebuilt', domain='swpwater.org', keyroot='org,swpwater)', cut="20220801000000", what='the website of the Sustainable Water Partnership (swpwater.org)', ended_text="The Wayback Machine's copy of this address's home page of October 7, 2022 is a betting page. Only copies from before August 1, 2022 are used here.", skip_paths=WP_SKIP + r"|/tag/", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'usaidlea': dict(name='Leer y Aprender', title='Leer y Aprender, Rebuilt', domain='usaidlea.org', keyroot='org,usaidlea)', cut="20261001000000", what="the website of USAID's Leer y Aprender (Reading and Learning) project (usaidlea.org)", ended_text="The Wayback Machine's captures of this address's home page from October 6, 2026 are forwards to another address. Only copies from before October 1, 2026 are used here.", skip_paths=WP_SKIP + r"|/tag/", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
    'ccmcentral': dict(name='CCM Central', title='CCM Central, Rebuilt', domain='ccmcentral.com', keyroot='com,ccmcentral)', cut="20200101000000", what='CCM Central, on integrated community case management (ccmcentral.com)', ended_text="The Wayback Machine's last copy of this address's home page that answered is from July 20, 2019; its captures from 2025 on are forwards to another address. Only copies from before January 1, 2020 are used here.", skip_paths=WP_SKIP + r"|/tag/", keep_query='(?i)^(?:(?:CMID|PMID|SCMID|IID|page|ID|id|tID)=[^&]*&?)+$'),
}.items():
    SITES[_k] = dict(_v, key=_k, scripts="local", storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, repair_access=True,
        index_date="December 25, 2026", since="", home=_v.get("home", ""), own_hosts=(_v["domain"],), index=[_v["domain"] + ".cdx.tsv"],
        extra_hosts=("fonts.googleapis.com", "fonts.gstatic.com", "ajax.googleapis.com", "cdnjs.cloudflare.com", "code.jquery.com", "maxcdn.bootstrapcdn.com", "use.fontawesome.com", "use.typekit.net", "p.typekit.net"),
        editions=[dict(name="main", prefix="", keyroot=_v["keyroot"], hosts=(_v["domain"],), cut=_v["cut"], which=None, label="", reject=_v.get("reject"))],
        ended=(_v["cut"], "its last captured page"), search_path=r"^/(search|site-search)(/|$)", search_once=True,
        search_inputs=("keys", "search", "search_api_fulltext", "s", "keywords", "query", "q", "searchtext", "SearchableText"), scripts_off=False)


# ------------------------------------------------------------------ what the banner says about how each of these sites ended
# Observed December 23, 2026 in the Wayback Machine's home page captures (bare address, and the home address where a
# site has one). Say only what was seen; a site with no entry here or above gets no claim about what came after.
HOME_FORWARDS = {      # first capture seen as a forward, and where it went; no later capture of a page was seen
    "albania": ("20140328025136", "www.usaid.gov/albania"),
    "ukraine": ("20131020234323", "www.usaid.gov/where-we-work/europe-and-eurasia/ukraine"),
    "georgia": ("20131020041129", "www.usaid.gov/where-we-work/europe-and-eurasia/georgia"),
    "moldova": ("20131205150219", "www.usaid.gov/where-we-work/europe-and-eurasia/moldova"),
    "kenya": ("20131108114745", "www.usaid.gov/kenya"),
    "sa": ("20140115025751", "www.usaid.gov/southern-africa-regional"),
    "haiti": ("20140115025752", "www.usaid.gov/where-we-work/latin-american-and-caribbean/haiti"),
    "philippines": ("20131104202908", "www.usaid.gov/philippines"),
    "afghanistan": ("20131111231910", "www.usaid.gov/afghanistan"),
    "belarus": ("20140330173949", "www.usaid.gov/where-we-work/europe-and-eurasia/belarus"),
    "procurement": ("20230702071044", "www.usaid.gov/procurement-announcements"),
    "senegal": ("20131025210535", "www.usaid.gov/senegal"),
    "centralasia": ("20131025232403", "www.usaid.gov/where-we-work/asia/"),
    "russia": ("20130215030913", "www.usaid.gov/where-we-work/europe-and-eurasia/russia"),
    "indonesia": ("20131023184637", "www.usaid.gov/indonesia"),
    "brazil": ("20131031022322", "www.usaid.gov/where-we-work/latin-american-and-caribbean/brazil"),
    "timor-leste": ("20131110033313", "www.usaid.gov/where-we-work/asia/timor-leste"),
    "bulgaria": ("20140823163503", "www.usaid.gov/"),
    "colombia": ("20131202205533", "www.usaid.gov/where-we-work/latin-american-and-caribbean/colombia"),
    "armenia": ("20140331152432", "www.usaid.gov/where-we-work/europe-and-eurasia/armenia"),
    "vietnam": ("20140327221232", "www.usaid.gov/where-we-work/asia/vietnam"),
    "eastafrica": ("20130827195804", "www.usaid.gov/east-africa-regional"),
    "macedonia": ("20131020182620", "www.usaid.gov/where-we-work/europe-and-eurasia/macedonia"),
}
HOME_LAST = {          # last capture of the home page; the capture index held none after it
    "romania": "20100527190334",
    "aidsfree": "20191216073353",
    "partnerships": "20210518175917",
}
HOME_NOTICE = {        # first capture showing USAID's maintenance notice
    "prosperafrica": "20250201015245",
    "childreninadversity": "20250201010916",
}
for _k, (_ts, _to) in HOME_FORWARDS.items():
    SITES[_k]["ended_text"] = ("The Wayback Machine's captures of %s's home page from %s on are forwards to other addresses, "
                               "the first of them to %s." % (SITES[_k]["domain"], utc(_ts), _to))
for _k, _ts in HOME_LAST.items():
    SITES[_k]["ended_text"] = ("The Wayback Machine's last copy of %s's home page is from %s; on December 23, 2026 it held "
                               "no later capture of that page." % (SITES[_k]["domain"], utc(_ts)))
for _k, _ts in HOME_NOTICE.items():
    SITES[_k]["ended_text"] = ("On %s the Wayback Machine captured, at this site's home page, a notice from USAID saying "
                               "the site is undergoing maintenance." % utc(_ts))
