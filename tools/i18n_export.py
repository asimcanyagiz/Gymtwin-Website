#!/usr/bin/env python3
"""Write the English source of every translation key to i18n/en/ (the files translators work from).

    python3 tools/i18n_export.py --app ../Gymtwin

- ui.json: every chrome string an English build asks layout.ui() for (recorded while rendering the English pages)
- pages.json: guides, articles, calculators, strength standards and their hubs (tools/guides.py, articles.py, calculators.py, strength.py)
- html.json: the text segments of index.html and contact.html (tools/html_i18n.py), keyed html.<hash of the English>
- js.json: the DEFAULTS blocks of js/main.js, js/web3forms.js and js/calculators.mjs
- slugs.json: every page that needs a translated slug (the exercise and program entries are needed only for ja and ko;
  other languages get theirs from the app's translated names)
- exercise.json is written by hand: the sentence templates of the exercise and program pages in other languages.
"""
import argparse, json, pathlib, re, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import i18n, layout, html_i18n, guides, articles, calculators, strength  # noqa: E402

JS_FILES = ["js/main.js", "js/web3forms.js", "js/calculators.mjs"]


def js_defaults():
    out = {}
    for f in JS_FILES:
        src = (ROOT / f).read_text(encoding="utf-8")
        m = re.search(r"/\* i18n-defaults:start \*/\s*(?:const|var)\s+DEFAULTS\s*=\s*(\{.*?\});\s*/\* i18n-defaults:end \*/", src, re.S)
        if not m:
            raise SystemExit(f"{f}: no i18n-defaults block")
        out.update(json.loads(m.group(1)))
    return out


def ui_keys(app):
    layout.RECORD = {}
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d)
        guides.generate(tmp)
        articles.generate(tmp)
        calculators.generate(tmp)
        strength.generate(tmp)
        if app:
            import exercises
            exercises.generate(app, tmp)
        import exercises
        exercises.one_rm_line({"equipment": ["barbell"]}, "en", 2)  # used only on exercise pages, which need --app
    rec, layout.RECORD = layout.RECORD, None
    for label, key in layout.NAV_KEYS.items():
        rec[key] = label
    for label, key in layout.FOOTER_KEYS.items():
        rec[key] = label
    rec["ui.footer.language"] = "Language"
    return dict(sorted(rec.items()))


def pages():
    out = {}
    for p in guides.PAGES + articles.ARTICLES + calculators.CALCS + strength.PAGES:
        out.update(i18n.page_keys(p))
    out.update(articles.hub_keys())
    out.update(calculators.hub_keys())
    return out


def html_segments():
    out = {}
    for f in ("index.html", "contact.html"):
        for k, v in html_i18n.bundle((ROOT / f).read_text(encoding="utf-8")).items():
            out["html." + k] = v
    return out


def slugs(app):
    out = {"contact.html": "contact/", "guides/": "guides/", "calculators/": "calculators/", "exercises/": "exercises/", "programs/": "programs/"}
    for p in guides.PAGES + articles.ARTICLES + calculators.CALCS + strength.PAGES:
        out[p["slug"] + "/"] = p["slug"] + "/"
    if app:
        import exercises
        d = exercises.load(app)
        for x in d["catalog"]:
            out[f"exercises/{x['id']}/"] = x["id"] + "/"
        for t in d["templates"]:
            out[exercises.program_key(t)] = exercises.slug(t["name"]) + "/"
        import hubs
        for key in hubs.keys(d):
            out[key] = key[len("exercises/"):]
    return out


def write(name, data):
    path = i18n.I18N / "en" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return len(data)


def check():
    """CI: the committed English source must equal what the code says now (no --app needed)."""
    bad = []
    for name, data in (("pages.json", pages()), ("html.json", html_segments()), ("js.json", js_defaults()), ("ui.json", ui_keys(None))):
        committed = json.loads((i18n.I18N / "en" / name).read_text(encoding="utf-8"))
        if committed != data:
            missing = sorted(set(data) - set(committed))[:5]
            changed = sorted(k for k in data if k in committed and committed[k] != data[k])[:5]
            gone = sorted(set(committed) - set(data))[:5]
            bad.append(f"i18n/en/{name} is out of date (new {missing}, changed {changed}, removed {gone}); run tools/i18n_export.py --app ../Gymtwin")
    for b in bad:
        print(b)
    print(f"English source: {len(bad)} files out of date")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        sys.exit(check())
    if not args.app:
        raise SystemExit("--app is required to export")
    app = pathlib.Path(args.app).resolve()
    print("ui:", write("ui.json", ui_keys(app)))
    print("pages:", write("pages.json", pages()))
    print("html:", write("html.json", html_segments()))
    print("js:", write("js.json", js_defaults()))
    print("slugs:", write("slugs.json", slugs(app)))
    print("exercise:", len(json.loads((i18n.I18N / "en" / "exercise.json").read_text(encoding="utf-8"))), "(hand-written)")


if __name__ == "__main__":
    main()
