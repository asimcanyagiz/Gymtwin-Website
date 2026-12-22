#!/usr/bin/env python3
"""Tell Bing (and the other IndexNow search engines) which pages changed. ChatGPT search leans on Bing's index.

    python3 tools/indexnow.py --since <commit>   # pages changed since a commit, after the merge is live
    python3 tools/indexnow.py --all              # every page in the sitemap
    add --dry-run to print the URLs without sending anything

The key is the public 3b8e...txt file in the repository root. IndexNow answers 200 or 202 when it accepts the list.
"""
import argparse, json, pathlib, re, subprocess, sys, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from build import SITE, page_files, url_for  # noqa: E402

KEY = "3b8e15b08c3b41afa7646080f6d666ac"
LIMIT = 10000  # URLs per request


def changed_urls(files):
    """The URLs of the indexable pages among the changed files."""
    pages = set(page_files())
    return [url_for(f) for f in files if f in pages]


def payload(urls):
    return {"host": SITE.split("/")[2], "key": KEY, "keyLocation": f"{SITE}{KEY}.txt", "urlList": urls}


def main():
    ap = argparse.ArgumentParser()
    which = ap.add_mutually_exclusive_group(required=True)
    which.add_argument("--since")
    which.add_argument("--all", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if args.all:
        urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
    else:
        out = subprocess.run(["git", "diff", "--name-only", args.since, "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        urls = changed_urls(out.splitlines())
    print(f"{len(urls)} urls")
    if args.dry_run or not urls:
        print("\n".join(urls[:50]))
        return 0
    for i in range(0, len(urls), LIMIT):
        body = json.dumps(payload(urls[i:i + LIMIT])).encode("utf-8")
        req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                print("IndexNow:", r.status)
        except urllib.error.HTTPError as err:
            print("IndexNow:", err.code, err.read().decode("utf-8", "replace")[:300])
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
