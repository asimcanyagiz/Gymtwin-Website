#!/usr/bin/env python3
"""Build the generated parts of gymtwins.com.

    python3 tools/build.py [--app ../Gymtwin]

- exercises/: the exercise library, from the Gym Twins app's JSON files (only with --app)
- the use-case guides (tools/guides.py), the articles and the guides hub (tools/articles.py)
- the comparison pages and "What is Gym Twins?" (tools/compare.py, English only)
- the calculators and their hub (tools/calculators.py; the math is js/calc.mjs, tested by tools/test_calc.mjs)
- the strength standards (tools/strength.py, from data/strength-standards.json, which tools/strength_data.py writes)
- contact.html: the FAQPage JSON-LD block, read from the page's own <details> FAQ
- every other language (tools/i18n.py): /de/, /fr/, ... from i18n/<lang>/*.json, with hreflang in the pages and the sitemap
- sitemap.xml: every indexable page, lastmod from the last git commit that touched it

GitHub Pages serves the repository as it is, so the output is committed.
"""
import argparse, datetime, html, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://gymtwins.com/"
sys.path.insert(0, str(ROOT / "tools"))


def page_files():
    """Indexable pages: every .html except the 404 page and anything marked noindex."""
    out = []
    for p in sorted(ROOT.rglob("*.html")):
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith((".git/", "tools/", "node_modules/")) or rel == "404.html":
            continue
        if 'name="robots" content="noindex' in p.read_text(encoding="utf-8"):
            continue
        out.append(rel)
    return out


def url_for(rel):
    if rel == "index.html":
        return SITE
    if rel.endswith("/index.html"):
        return SITE + rel[: -len("index.html")]
    return SITE + rel


_DATES = None


def lastmod(rel):
    """Date of the last commit that touched the file; today for a file with uncommitted or new changes."""
    global _DATES
    if _DATES is None:
        dirty = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT, capture_output=True, text=True).stdout
        _DATES = {"dirty": {line[3:].strip().strip('"') for line in dirty.splitlines()}, "dated": {}}
        log = subprocess.run(["git", "log", "--format=%x00%cs", "--name-only"], cwd=ROOT, capture_output=True, text=True).stdout
        date = None
        for line in log.splitlines():
            if line.startswith("\x00"):
                date = line[1:]
            elif line and line not in _DATES["dated"]:
                _DATES["dated"][line] = date
    if rel in _DATES["dirty"] or any(rel.startswith(d) for d in _DATES["dirty"] if d.endswith("/")):
        return datetime.date.today().isoformat()
    return _DATES["dated"].get(rel) or datetime.date.today().isoformat()


def build_sitemap():
    import i18n
    rows = []
    for rel in page_files():
        u = url_for(rel)
        en_path = i18n.OWNER.get(u[len(SITE):], u[len(SITE):])
        alts = i18n.alternates(en_path)
        links = ""
        if len(alts) > 1:
            ordered = sorted(alts.items(), key=lambda x: i18n.LANGS.index(x[0]))
            links = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{html.escape(a)}"/>' for l, a in ordered)
            links += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{html.escape(alts["en"])}"/>'
        rows.append(f"  <url>\n    <loc>{html.escape(u)}</loc>\n    <lastmod>{lastmod(rel)}</lastmod>{links}\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    return len(rows)


def text_of(fragment):
    t = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


FAQ_START = "<!-- faq-jsonld:start (tools/build.py) -->"
FAQ_END = "<!-- faq-jsonld:end -->"


def build_faq_jsonld(path=None):
    path = path or ROOT / "contact.html"
    src = path.read_text(encoding="utf-8")
    pairs = re.findall(r"<summary>(.*?)</summary>\s*<div class=\"faq-answer\">(.*?)</div>\s*</details>", src, re.S)
    if not pairs:
        raise SystemExit(f"{path}: no FAQ found")
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": text_of(q), "acceptedAnswer": {"@type": "Answer", "text": text_of(a)}}
            for q, a in pairs
        ],
    }
    block = f'{FAQ_START}\n    <script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n    {FAQ_END}'
    if FAQ_START in src:
        src = re.sub(re.escape(FAQ_START) + r".*?" + re.escape(FAQ_END), lambda _: block, src, flags=re.S)
    else:
        src = src.replace("</head>", f"    {block}\n</head>", 1)
    path.write_text(src, encoding="utf-8")
    return len(pairs)


def build_llms_txt():
    """llms.txt (llmstxt.org): a plain map of the site for AI assistants and their crawlers, English pages only."""
    import guides, articles, calculators, strength, compare, config
    lines = ["# Gym Twins", "",
             f"> {config.DEFINITION} "
             "This site has free gym calculators, an exercise library with form guides, free workout plans and practical "
             "gym guides, in English and in German, French, Japanese, Korean, Portuguese (Brazil), Spanish, Italian and Dutch "
             "(see the hreflang links of each page).", "",
             "## The app",
             f"- [Gym Twins on the App Store]({config.STORE}): iPhone and iPad, iOS 17 or later, with an Apple Watch companion. No Android version",
             "- Price in the US: $49.99 a year or $7.99 a week, with a 3-day free trial on the weekly plan. No ads",
             f"- [Home]({SITE}): what Gym Twins does"]
    lines += [f"- [{p['h1']}]({SITE}{p['slug']}/): {p['desc']}" for p in compare.PAGES if not p["rivals"]]
    lines += [f"- [Support and FAQ]({SITE}contact.html)", f"- [Privacy Policy]({SITE}privacy.html)", f"- [Terms of Use]({SITE}terms.html)", "",
              "## Comparisons"]
    lines += [f"- [{p['h1']}]({SITE}{p['slug']}/): {p['desc']}" for p in compare.PAGES if p["rivals"]]
    lines += ["", "## Calculators"]
    lines += [f"- [{c['name']}]({SITE}{c['slug']}/): {c['desc']}" for c in calculators.CALCS]
    lines += ["", "## Strength standards", "Percentiles of raw powerlifting competitors by sex and bodyweight, from OpenPowerlifting data "
              "(https://www.openpowerlifting.org). Competitors are stronger than most gym members."]
    lines += [f"- [{p['name']}]({SITE}{p['slug']}/): {p['desc']}" for p in strength.PAGES]
    lines += ["", "## Exercises and plans", f"- [Exercise library]({SITE}exercises/): step-by-step form guides, muscles worked and equipment",
              f"- [Workout plans]({SITE}programs/): free plans with sets, reps and rest times", "", "## Guides"]
    lines += [f"- [{p['h1']}]({SITE}{p['slug']}/): {p['desc']}" for p in guides.PAGES + articles.ARTICLES]
    lines += [""]
    (ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")
    return len(lines)


def register_routes(app, langs):
    """Every page's path in every language, before any page is written (links and hreflang need all of them)."""
    import i18n, guides, articles, calculators, strength, exercises
    pages = ["", "contact.html", "guides/", "calculators/"] + [p["slug"] + "/" for p in guides.PAGES + articles.ARTICLES + calculators.CALCS + strength.PAGES]
    for lang in langs:
        slugs = {}
        for f in sorted((i18n.I18N / lang).glob("slugs*.json")):  # a language may split its slugs (slugs-hubs.json)
            slugs.update(json.loads(f.read_text(encoding="utf-8")))
        for en_path in pages:
            if en_path == "":
                i18n.register("", lang, i18n.DIR[lang])
                continue
            if en_path not in slugs:
                raise SystemExit(f"{lang}: no slug for {en_path!r} in i18n/{lang}/slugs.json")
            i18n.register(en_path, lang, i18n.DIR[lang] + slugs[en_path])
        exercises.register_routes(app, lang, slugs)


def main():
    import shutil
    import i18n
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", help="path to the Gym Twins app repository (regenerates exercises/ and every other language)")
    args = ap.parse_args()
    langs = [l for l in i18n.FOREIGN if (i18n.I18N / l / "slugs.json").exists()]
    app = pathlib.Path(args.app).resolve() if args.app else None
    if langs and not app:
        raise SystemExit("other languages need --app (their exercise pages come from the app's translations)")
    register_routes(app, langs)
    for lang in i18n.FOREIGN:
        folder = ROOT / i18n.DIR[lang]
        if folder.is_dir():
            shutil.rmtree(folder)
    import guides, articles, calculators, strength, compare, static_i18n
    if app:
        import exercises
        print(f"exercises: {exercises.generate(app, ROOT)} pages")
    print(f"guides: {guides.generate(ROOT)} pages")
    print(f"articles: {articles.generate(ROOT)} pages (with the guides hub)")
    print(f"comparisons: {compare.generate(ROOT)} pages (English only)")
    print(f"calculators: {calculators.generate(ROOT)} pages (with the calculators hub)")
    print(f"strength standards: {strength.generate(ROOT)} pages")
    static_i18n.update_english(ROOT)
    print(f"faq: {build_faq_jsonld()} questions")
    for lang in langs:
        import exercises
        n = exercises.generate_lang(app, ROOT, lang) + guides.generate(ROOT, lang) + articles.generate(ROOT, lang) + calculators.generate(ROOT, lang) + strength.generate(ROOT, lang)
        static_i18n.localize(ROOT, "index.html", lang)
        build_faq_jsonld(static_i18n.localize(ROOT, "contact.html", lang))
        print(f"{lang}: {n + 2} pages")
    print(f"sitemap: {build_sitemap()} urls")
    print(f"llms.txt: {build_llms_txt()} lines")


if __name__ == "__main__":
    main()
