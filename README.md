# USAID small sites, rebuilt

Static, read-only rebuilds of three small websites that USAID ran on their own .gov names, made from copies the Wayback
Machine saved: **workwithusaid.gov**, **prosperafrica.gov** and **childreninadversity.gov**. One code base, three sites.
Only Wayback Machine material is used (its capture index and its copies, fetched as archived).

Each site is served from its own studio service and path: `/workwithusaid/`, `/prosperafrica/`, `/childreninadversity/`.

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

## Not deployed

Nothing here has been deployed or published. The work area is in a home folder on the studio, not under `/opt/services`.
A deploy follows DEPLOY.md in the waybacklabs repo: three services (`workwithusaid`, `prosperafrica`,
`childreninadversity`, static), each a checkout of this repository with the data and `public/` kept untracked beside it.

## Rules these sites follow

Every claim on a page is an observation with its source and date. No project is designed from another's template. The
Claude notice, Labs footer, Internet Archive logo, Feedback link, About page, sitemap and "last updated" are in `tsr/build.py`
and `tsr/pages.py`.
