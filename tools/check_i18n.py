#!/usr/bin/env python3
"""Check the translations in i18n/<lang>/ against the English source in i18n/en/. Exit 1 on any problem.

    python3 tools/check_i18n.py            # every language folder
    python3 tools/check_i18n.py --stamp de # after translating: record the English each key was translated from

- every English key is translated, and no key is left over
- a translation keeps the English {placeholders}, the same HTML tags and the same link targets; a list keeps its length
- slugs: every page has one (ja and ko also every exercise and program), lowercase Latin letters, digits and hyphens, unique
- stale: a key whose English changed after it was translated (i18n/<lang>/_source.json holds the hash it was translated from)
"""
import argparse, hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
I18N = ROOT / "i18n"
sys.path.insert(0, str(ROOT / "tools"))
import i18n  # noqa: E402

SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*/$")
NEEDS_ALL_SLUGS = {"ja", "ko"}


def load(lang):
    """{(kind, key): value}: kind is "slugs" for slugs*.json and "text" for every other file, so a language may split a
    big file (pages.json into pages-1.json and pages-2.json)."""
    out = {}
    for f in sorted((I18N / lang).glob("*.json")):
        if f.name.startswith("_"):
            continue
        kind = "slugs" if f.stem.startswith("slugs") else "text"
        for k, v in json.loads(f.read_text(encoding="utf-8")).items():
            if (kind, k) in out:
                raise SystemExit(f"{lang}: {k!r} is in two files")
            out[(kind, k)] = v
    return out


def digest(v):
    return hashlib.sha1(json.dumps(v, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:12]


def placeholders(s):
    return sorted(set(re.findall(r"\{(\w+)\}", s)))


def tags(s):
    return sorted(re.findall(r"<(/?[a-zA-Z][a-zA-Z0-9]*)", s))


def hrefs(s):
    return sorted(re.findall(r'href="([^"]*)"', s))


def slug_required(key, lang):
    return lang in NEEDS_ALL_SLUGS or not key.startswith(("exercises/", "programs/")) or key in ("exercises/", "programs/")


def check(lang, en):
    errors, warnings = [], []
    tr = load(lang)
    source = {}
    sp = I18N / lang / "_source.json"
    if sp.exists():
        source = json.loads(sp.read_text(encoding="utf-8"))
    for (f, k), v in en.items():
        if f == "slugs":
            if (f, k) not in tr:
                if slug_required(k, lang):
                    errors.append(f"{lang}: no slug for {k!r}")
                continue
            s = tr[(f, k)]
            if not SLUG.match(s):
                errors.append(f"{lang}: slug {s!r} for {k!r} must be lowercase a-z, 0-9 and hyphens, ending in /")
            continue
        if (f, k) not in tr:
            errors.append(f"{lang}: missing {k!r}")
            continue
        t = tr[(f, k)]
        if type(t) is not type(v):
            errors.append(f"{lang}: {k!r} should be a {type(v).__name__}")
            continue
        if isinstance(v, list):
            if len(t) != len(v):
                errors.append(f"{lang}: {k!r} has {len(t)} items, English {len(v)}")
            continue
        if not t.strip():
            errors.append(f"{lang}: {k!r} is empty")
        if placeholders(t) != placeholders(v):
            errors.append(f"{lang}: {k!r} placeholders {placeholders(t)} != English {placeholders(v)}")
        if tags(t) != tags(v):
            errors.append(f"{lang}: {k!r} HTML tags differ from the English")
        if hrefs(t) != hrefs(v):
            errors.append(f"{lang}: {k!r} links {hrefs(t)} != English {hrefs(v)}")
        if re.match(r"(page|hub)\.[^.]+\.title$", k) and len(t) > 65:
            errors.append(f"{lang}: {k!r} is {len(t)} characters; a page title may have 65")
        if re.match(r"(page|hub)\.[^.]+\.desc$", k) and len(t) > 165:
            errors.append(f"{lang}: {k!r} is {len(t)} characters; a meta description may have 165")
        if lang not in ("ja", "ko") and len(v) > 40 and t == v:
            warnings.append(f"{lang}: {k!r} is the same as the English")
        if source and k in source and source[k] != digest(v):
            errors.append(f"{lang}: {k!r} is stale (the English changed after it was translated)")
    for (f, k) in tr:
        if (f, k) not in en:
            errors.append(f"{lang}: has {k!r}, which English no longer has")
    slugs = {k: v for (f, k), v in tr.items() if f == "slugs"}
    groups = {}
    for k, v in slugs.items():
        group = "exercises" if k.startswith("exercises/") and k != "exercises/" else "programs" if k.startswith("programs/") and k != "programs/" else "pages"
        groups.setdefault(group, {}).setdefault(v, []).append(k)
    for group, by_slug in groups.items():
        for s, keys in by_slug.items():
            if len(keys) > 1:
                errors.append(f"{lang}: slug {s!r} used by {keys}")
    return errors, warnings


def stamp(lang, en):
    tr = load(lang)
    data = {k: digest(v) for (f, k), v in en.items() if (f, k) in tr and f != "slugs"}
    (I18N / lang / "_source.json").write_text(json.dumps(data, indent=0, sort_keys=True) + "\n", encoding="utf-8")
    return len(data)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stamp")
    ap.add_argument("--lang", help="check only this language")
    args = ap.parse_args()
    en = load("en")
    if args.stamp:
        print(f"{args.stamp}: stamped {stamp(args.stamp, en)} keys")
        return 0
    errors, warnings = [], []
    langs = [args.lang] if args.lang else [l for l in i18n.FOREIGN if (I18N / l).is_dir()]
    for lang in langs:
        e, w = check(lang, en)
        errors += e
        warnings += w
    for w in warnings[:40]:
        print("warning:", w)
    for e in errors[:200]:
        print(e)
    print(f"{len(langs)} languages checked, {len(errors)} problems, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
