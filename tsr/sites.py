"""The three sites and what is different about each. Everything else is shared."""

WP_SKIP = (r"^/(robots\.txt|sitemap[^/]*\.xml|[^/]*sitemap[^/]*\.xml|wp-json|wp-content|wp-includes|wp-admin|wp-login\.php|feed|comments|xmlrpc\.php|cdn-cgi|search|author/admin)(/|$)"
           r"|/(feed|embed|amp|trackback)/?$|/feed/(atom|rss2?|rdf)/?$")
DRUPAL_SKIP = (r"^/(robots\.txt|sitemap\.xml|index\.php|user|users|search|core|modules|themes|sites|libraries|profiles|vendor|admin|node/add|rss\.xml|filter|cdn-cgi|print|printpdf|printmail|site-search|system|"
               r"views|media/oembed|entity_pager|simplesaml|saml_login|saml|autologout|session|batch|contextual|history|quickedit|editor|toolbar|comment/reply|flag|forward|"
               r"403-access-denied|404-page-not-found|ajax|entity-browser|entity_reference_autocomplete|big_pipe|oembed|webform|form|cas|openid-connect|jsonapi|rest|taxonomy/term/\d+/feed)(/|$)"
               r"|/(feed|rss\.xml|edit|delete|revisions|translations|devel|ical|addtocal)/?$")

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
    **{k: dict(v, key=k, scripts="local", storage_hosts=(), strict_pages=True, path_fallback=True, a11y=False, index_date="December 4, 2026",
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
}
