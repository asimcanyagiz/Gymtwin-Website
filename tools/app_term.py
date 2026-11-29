#!/usr/bin/env python3
"""What the Gym Twins app calls something in a language: the app's String Catalog translation of an English UI string.

    python3 tools/app_term.py --app ../Gymtwin de "Calculate for me" "Settings" "Units"
    python3 tools/app_term.py --app ../Gymtwin de --search "rest timer"     # English keys that contain the words

Translators use it so a page names a button or a screen exactly as the app does in that language.
"""
import argparse, json, pathlib

ap = argparse.ArgumentParser()
ap.add_argument("--app", required=True)
ap.add_argument("lang")
ap.add_argument("terms", nargs="*")
ap.add_argument("--search")
a = ap.parse_args()
strings = json.loads((pathlib.Path(a.app) / "GymTwins" / "Resources" / "Localizable.xcstrings").read_text(encoding="utf-8"))["strings"]


def tr(key):
    return strings.get(key, {}).get("localizations", {}).get(a.lang, {}).get("stringUnit", {}).get("value")


for t in a.terms:
    print(f"{t!r} -> {tr(t)!r}")
if a.search:
    words = a.search.lower().split()
    hits = [k for k in strings if all(w in k.lower() for w in words)]
    for k in sorted(hits, key=len)[:40]:
        print(f"{k!r} -> {tr(k)!r}")
