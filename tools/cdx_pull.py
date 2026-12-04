"""Pull the whole Wayback Machine capture index for a domain into <domain>.cdx.tsv (kept; re-run resumes by page).

    python3 cdx_pull.py workwithusaid.gov
Fields: urlkey timestamp original mimetype statuscode digest length
"""
import os, sys, time, urllib.request, urllib.parse

UA = "WaybackMachineLabs-inventory/1.0 (Internet Archive)"
CDX = "https://web.archive.org/cdx/search/cdx"
FL = "urlkey,timestamp,original,mimetype,statuscode,digest,length"


def get(params, tries=12):
    url = CDX + "?" + urllib.parse.urlencode(params)
    wait = 20
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r:
                body = r.read().decode("utf-8", "replace")
            if "Temporarily Offline" in body or body.lstrip().startswith("<html"):
                raise RuntimeError("index answered an HTML page (temporarily offline)")
            return body
        except Exception as e:
            print(f"  try {i + 1}: {str(e)[:100]}; waiting {wait}s", flush=True)
            time.sleep(wait)
            wait = min(wait * 2, 300)
    raise SystemExit("gave up")


def main(domain):
    n = int(get(dict(url=domain, matchType="domain", showNumPages="true")).strip())
    print(domain, "index pages:", n, flush=True)
    for p in range(n):
        f = f"{domain}.cdx.p{p}.tsv"
        if os.path.exists(f) and os.path.getsize(f) > 0:
            print("  have page", p, flush=True)
            continue
        body = get(dict(url=domain, matchType="domain", fl=FL, page=p))
        with open(f + ".tmp", "w") as out:
            for line in body.splitlines():
                parts = line.split(" ")
                if len(parts) >= 7:
                    out.write("\t".join(parts[:7]) + "\n")
        os.replace(f + ".tmp", f)
        print("  page", p, "lines", body.count("\n"), flush=True)
        time.sleep(4)
    with open(f"{domain}.cdx.tsv", "w") as out:
        for p in range(n):
            out.write(open(f"{domain}.cdx.p{p}.tsv").read())
    print(domain, "total lines:", sum(1 for _ in open(f"{domain}.cdx.tsv")), flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
