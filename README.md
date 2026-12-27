# USAID small sites, rebuilt

Static, read-only rebuilds of eight websites that USAID ran on their own names, made from copies the Wayback Machine
saved. One code base, eight sites. Only Wayback Machine material is used (its capture index and its copies, fetched as
archived).

| Site | Served at | Added |
|---|---|---|
| workwithusaid.gov | `/workwithusaid/` | December 3, 2026 |
| prosperafrica.gov | `/prosperafrica/` | December 3, 2026 |
| childreninadversity.gov | `/childreninadversity/` | December 3, 2026 |
| usaidlearninglab.org (USAID Learning Lab) | `/usaidlearninglab/` | December 4, 2026 |
| edu-links.org (EducationLinks) | `/edu-links/` | December 4, 2026 |
| land-links.org (LandLinks) | `/land-links/` | December 4, 2026 |
| resiliencelinks.org (ResilienceLinks) | `/resiliencelinks/` | December 4, 2026 |
| urban-links.org (Urban Links) | `/urban-links/` | December 4, 2026 |

Each site is its own studio service of the same name. None has a tile on the Wayback Machine Labs page: they are listed
on the USAID, Rebuilt page (`/usaid-rebuilt/`). The repository keeps its first name, usaid-three-sites.

## How it works

1. `tsr/fetch.py` reads the capture index files (`data/index/*.cdx.tsv`, listed per site in `tsr/sites.py`) and, for every
   page address, picks the newest good copy captured on or before January 19, 2025 (the earliest good one after it when
   there is none), checks it is a real page, and records a later copy and whether its text differs. It then finds every
   image, style sheet, font, script and document the pages use, picks and checks a copy of each (documents must be whole:
   PDF end marker, not cut off at exactly 1 MiB, another capture used when the newest fails), and keeps all of it under
   `data/<site>/raw/` with a `manifest.json`.
2. `tsr/build.py` rewrites every link to stay inside the rebuild (or to the Wayback Machine's copy when we hold none), puts
   the shared "USAID, Rebuilt" bar, a notice naming the capture, and the Labs footer on every page, and writes `public/`.
   `tsr/pages.py` writes the pages we author (`_archive/about`, `_archive/files`, `_archive/search`, `_archive/sitemap`,
   `404.html`, `sitemap.xml`); `tsr/wwu.py` writes the extra pages of workwithusaid.gov (FAQ, lists built from saved pages).
   Pagefind then makes the search index (`public/pagefind/`).
3. `tsr/rebuilt_strip.py` is a copy, unchanged, of `shared/rebuilt_strip.py` in the usaid-rebuilt repo, which owns it. Never
   edit the copy here.

Run (on the studio, where the Wayback Machine answers; the venv is created by `tools/studio.sh sync`):

```
tools/studio.sh sync                          # copy the code to ~/tmp/usaid-three-sites on the studio, set up the venv
tools/studio.sh index                         # copy the capture index files from the inventory folder
tools/studio.sh run tsr.fetch prosperafrica   # pages, then files; resumable; every copy is kept in the cache
tools/studio.sh run tsr.build prosperafrica   # writes data/prosperafrica/public
python tools/check_links.py data/prosperafrica/public /prosperafrica/
```

`TSR_DATA` (default `data/`), `TSR_CACHE` (default `data/cache`), `TSR_PUBLIC`, `TSR_BASE` and `TSR_WORKERS` are read from the environment.

## The five sites added on December 4, 2026

They use the same steps with a few settings of their own in `tsr/sites.py`: stricter checks on page copies (a copy cut off
at exactly 1 MiB, a copy that stops in the middle of text, an error or sign-in page), numbered list pages (`?page=N`) kept
on the Drupal sites, a style sheet or image found by its path when the query string differs, links to filtered lists and
search results sent to the Wayback Machine, and, for edu-links.org, nothing from before 2019 (the address showed
unrelated sites then). What was observed about each site, for its About page, is in `tsr/facts.py`. Their capture index
files are pulled with `cdx_pull.py` into `~/tmp/usaid-five/index` on the studio and copied to `data/index/`.

`TSR_TRIES` and `TSR_TIMEOUT` limit how long one copy is waited for.

## Egypt, El Salvador and Nepal (added December 23, 2026)

The same steps, with per-site settings in `tsr/sites.py`: `title_from` / `title_strip` (where a search result takes its
title), `search_once` (one search entry for each distinct text), `search_glob` (Egypt's pages are `.aspx`), `ended_text`,
and for Nepal a `skip_paths` rule for looping addresses that all served the same page. Egypt drew its menus, programs
list and footer in the browser from its own XML files, with XSL files that the Wayback Machine never saved:
`tsr/xmlmenus.py` writes the same entries into the pages from the XML captures kept in `tsr/extra/egypt/`.

## Ten more sites (added December 24, 2026)

rmportal.net, igwg.org, mcsprogram.org, advancingpartners.org, nutritioninnovationlab.org, hciproject.org,
encapafrica.org, frameweb.org, egateg.usaid.gov and ethiopia.usaid.gov. Each has a cut-off in `tsr/sites.py`: the address
later showed something else, and nothing served from after it is used. `home_before` picks an earlier home page when the
later ones are stubs or name pictures that were never saved; `page_css` mends one layout clash with the bar.

## Ten more sites (added December 25, 2026)

transition.usaid.gov, frontiers.usaid.gov, microlinks.org, e2aproject.org, leafasia.org, usaidrdw.org, phrplus.org,
postabortioncare.org, africairs.net and rtachesn.org. Cut-offs are in `tsr/sites.py`. frontiers.usaid.gov served
main usaid.gov pages from September 2012, and phrplus.org's 2017 copies carried an inserted loan link, so both stop
before that. `tsr/fetch.py` now keeps one copy for all the addresses that write to the same file (`one_per_file`), so a
page's banner date is the date of the copy shown.

## Twenty more sites (added December 25, 2026)

The USAID missions in Mongolia, Nicaragua, Iraq, Paraguay, Ecuador, Nigeria, Serbia and Montenegro, Cambodia, Liberia,
Azerbaijan, Jordan and Jamaica (all *.usaid.gov), and satradehub.org, policyproject.com, eatradehub.org, ehproject.org,
usaidlandtenure.net, actntdswest.org, c-changeprogram.org and qaproject.org. Cut-offs are in `tsr/sites.py`. An edition's
`reject` pattern skips copies carrying inserted spam links (used for satradehub.org). namibia.usaid.gov is not here (its
copies are main usaid.gov pages); montenegro.usaid.gov's pages mostly repeat serbia.usaid.gov's.

## Thirty more sites (added December 25, 2026)

The USAID missions in Sri Lanka, Bolivia, Madagascar, Peru, Mali, Bosnia and Herzegovina, Tanzania, Ghana, Zambia,
Croatia, Lebanon, Uganda and Rwanda, the Regional Center for Southern Africa, USAID/Albania's projects site, the PVO
Registry, TraiNet help, the Africa success stories and photo library, ICT@USAID, USAID Forward, the 50th anniversary,
hurricane relief, Global Health IQCs and 5th Birthday sites (all *.usaid.gov), and africanstrategies4health.org,
stoppingassuccess.org, swpwater.org, usaidlea.org and ccmcentral.com. Cut-offs are in `tsr/sites.py`.
selfreliance.usaid.gov is not here: its saved pages are empty shells. Some mission style sheets were never captured.

The builder now gives a page with no `<head>` or `<body>` a skeleton for our bar and notice (`Site.whole`), ignores an
empty box named "main" when marking text for search, and drops a bare script address that would block its numbered pages.

## Seventy more sites (added December 26, 2026)

Twelve sites on usaid.gov subaddresses, thirteen mission sites on their own domains and forty-five project sites; the
list and cut-offs are in `tsr/sites.py`. Some older sites are missing pictures or style sheets. Where third parties had
planted spam or adverts, those items are left out, and the site's notice says so.

Build options added for them: `mirrors` and `sibling` (where to look for a file the site's own domain has no copy of),
`drop` (page elements to remove, used for comment spam), and `@import` in inline style blocks.

## Thirty-nine more host names (added December 27, 2026)

Thirty-nine sites on usaid.gov subaddresses, several of them test or development copies; the list and cut-offs are in
`tsr/sites.py`. Where a page's script sent visitors on to the live web, the site's scripts are left out.

## Large host names (added December 27, 2026)

Seven of the large usaid.gov host names, the Office of Inspector General among them; the list and skip rules are in
`tsr/sites.py`. Staff phone directories, library catalogue sessions, event calendar pages and forum threads are left out.

## Deploying

A deploy follows DEPLOY.md in the waybacklabs repo. Each service in `/opt/services/<name>` is a checkout of this
repository; the built site is data, kept untracked in its `public/` (copied from `data/<site>/public` in the work area,
`~/tmp/usaid-three-sites` on the studio). `deploy-tile` updates the code and builds nothing: after a code change, build in
the work area and copy `public/` again. A new service's name goes into `lists/hidden` of the waybacklabs repo before
`service enable`, or a placeholder tile appears on the Labs page.

## Rules these sites follow

Every claim on a page is an observation with its source and date. No project is designed from another's template. The
Claude notice, Labs footer, Internet Archive logo, Feedback link, About page, sitemap and "last updated" are in `tsr/build.py`
and `tsr/pages.py`.
