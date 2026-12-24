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
