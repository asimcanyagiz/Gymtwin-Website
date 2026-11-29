#!/usr/bin/env python3
"""Switch gymtwins.com to "the app is live" once Apple's public lookup finds it.

    python3 tools/go_live.py            # check only
    python3 tools/go_live.py --apply    # set LIVE = True in tools/config.py when the app is on the App Store

After --apply: rebuild (python3 tools/build.py --app ../Gymtwin), check, and review the English copy that still says
"coming soon" (index.html hero and final CTA, meta descriptions), which needs new translations too.
"""
import json, pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import config  # noqa: E402


def on_store():
    with urllib.request.urlopen(f"https://itunes.apple.com/lookup?id={config.APP_STORE_ID}&country=us", timeout=20) as r:
        return json.load(r).get("resultCount", 0) > 0


def main():
    live = on_store()
    print(f"App Store lookup for {config.APP_STORE_ID}: {'found' if live else 'not found'}; config.LIVE = {config.LIVE}")
    if "--apply" in sys.argv and live and not config.LIVE:
        p = ROOT / "tools" / "config.py"
        p.write_text(re.sub(r"^LIVE = False$", "LIVE = True", p.read_text(encoding="utf-8"), flags=re.M), encoding="utf-8")
        print("LIVE = True written; now rebuild and review the 'coming soon' copy")
    return 0


if __name__ == "__main__":
    sys.exit(main())
