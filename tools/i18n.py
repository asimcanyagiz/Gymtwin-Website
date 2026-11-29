"""Languages, routes and translations of gymtwins.com (owner decisions 2026-11-29, Workr EA3A975F).

- English stays at the root; de, fr, ja, ko, pt-BR, es, it and nl live in /de/, /fr/, ... /pt-br/ with translated slugs
  (Latin letters for ja and ko). The legal pages (privacy, terms, consumer health data) stay English only.
- A page is identified by its ENGLISH path ("", "contact.html", "exercises/barbell-row/"). ROUTES maps that path to the path
  of every language the page exists in; hreflang tags, the sitemap and every internal link come from this one map, so a page
  missing in a language is never linked or announced in that language.
- Translations live in i18n/<lang>/*.json, keyed like i18n/en/*.json (written by tools/i18n_export.py from the English
  sources). A missing key stops the build: English copy is never served under /de/.
"""
import hashlib, html, json, pathlib, posixpath, re, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://gymtwins.com/"
I18N = ROOT / "i18n"

LANGS = ["en", "de", "fr", "ja", "ko", "pt-BR", "es", "it", "nl"]
FOREIGN = LANGS[1:]
DIR = {lang: "" if lang == "en" else lang.lower() + "/" for lang in LANGS}
OG_LOCALE = {"en": "en_US", "de": "de_DE", "fr": "fr_FR", "ja": "ja_JP", "ko": "ko_KR", "pt-BR": "pt_BR", "es": "es_ES",
             "it": "it_IT", "nl": "nl_NL"}
LANG_NAME = {"en": "English", "de": "Deutsch", "fr": "Français", "ja": "日本語", "ko": "한국어", "pt-BR": "Português (Brasil)",
             "es": "Español", "it": "Italiano", "nl": "Nederlands"}
# Languages that write a common noun in lower case in running text (German capitalises nouns; ja and ko have no case)
LOWER_IN_TEXT = {"en", "fr", "pt-BR", "es", "it", "nl"}

ROUTES = {}   # English path -> {lang: path}
OWNER = {}    # any language's path -> English path


def register(en_path, lang, path):
    ROUTES.setdefault(en_path, {"en": en_path})[lang] = path
    OWNER[path] = en_path
    OWNER.setdefault(en_path, en_path)


def has(en_path, lang):
    return lang in ROUTES.get(en_path, {"en": en_path})


def path(en_path, lang):
    """The path of a page in a language. English pages need no registration."""
    if lang == "en":
        return en_path
    try:
        return ROUTES[en_path][lang]
    except KeyError:
        raise SystemExit(f"no {lang} route for {en_path!r}")


def href(en_path, lang, fragment=""):
    """Root-relative link to a page (or to an English-only file such as privacy.html or an asset)."""
    p = path(en_path, lang) if has(en_path, lang) else en_path
    return "/" + p + (f"#{fragment}" if fragment else "")


def url(en_path, lang):
    return SITE + path(en_path, lang)


def alternates(en_path):
    """{lang: absolute url} of every language the page exists in (just English for an English-only page)."""
    return {lang: SITE + p for lang, p in ROUTES.get(en_path, {"en": en_path}).items()}


_LINK = re.compile(r'(\s(?:href|src)=")([^"]*)(")')


def resolve(en_page, link):
    """The English path a relative link on en_page points at (a directory keeps its trailing slash)."""
    folder = en_page.rstrip("/") if en_page.endswith("/") else posixpath.dirname(en_page)
    is_dir = link.endswith("/") or link in (".", "..")
    joined = posixpath.normpath(posixpath.join(folder, link)) if link else en_page
    if joined in (".", ""):
        return ""
    if joined.endswith("index.html"):
        joined = joined[: -len("index.html")]
        return joined
    return joined + "/" if is_dir and not joined.endswith("/") else joined


def localize_links(markup, en_page, lang):
    """Rewrite the relative links of English markup that lives at en_page (an English path) for a page in lang:
    a link to a page that exists in lang goes to that page, anything else (assets, legal pages) to its root path."""

    def fix(m):
        link = m.group(2)
        if not link or link.startswith(("http:", "https:", "mailto:", "tel:", "data:", "//", "/", "#")):
            return m.group(0)
        target, _, frag = link.partition("#")
        return m.group(1) + href(resolve(en_page, target), lang, frag) + m.group(3)

    return _LINK.sub(fix, markup)


_TRANSLIT = {"de": {"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "ae", "Ö": "oe", "Ü": "ue", "ß": "ss"}}


def slugify(text, lang):
    for a, b in _TRANSLIT.get(lang, {}).items():
        text = text.replace(a, b)
    text = text.replace("ß", "ss").replace("æ", "ae").replace("œ", "oe").replace("ø", "o")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    if not s:
        raise SystemExit(f"{lang}: no Latin slug for {text!r}; add it to i18n/{lang}/slugs.json")
    return s


def mid(name, lang):
    """A name as it reads inside a sentence: English lower case, a first letter lowered in languages that do so."""
    if lang == "en":
        return name.lower()
    if lang in LOWER_IN_TEXT and len(name) > 1 and not name[1].isupper():
        return name[0].lower() + name[1:]
    return name


def mid_label(name, lang):
    """A muscle or equipment name inside a sentence. Like mid(), and in German a leading adjective goes lower case
    ("Vordere Schultern" -> "vordere Schultern"); exercise names never go through this (die Kniebeuge stays a noun)."""
    first, _, rest = name.partition(" ")
    if lang == "de" and rest and first.lower().endswith(("e", "er", "es", "en", "em")):
        return first[0].lower() + first[1:] + " " + rest
    return mid(name, lang)


def join_words(items, lang, word="and"):
    """"a, b and c" in the language's own way. word is the key of the conjunction ("and" or "or")."""
    items = list(items)
    if len(items) <= 1:
        return "".join(items)
    if lang in ("ja",):
        sep = "、"
        return sep.join(items[:-1]) + T(lang)(f"list.{word}") + items[-1]
    joined = ", ".join(items[:-1])
    comma = "," if lang == "en" and len(items) > 2 else ""
    return f"{joined}{comma}{T(lang)(f'list.{word}')}{items[-1]}"


class Strings:
    """The translations of one language: i18n/<lang>/*.json merged. t(key, **vars) formats {name} placeholders."""

    def __init__(self, lang):
        self.lang = lang
        self.data = {}
        folder = I18N / lang
        if not folder.is_dir():
            raise SystemExit(f"no translations for {lang} in {folder}")
        for f in sorted(folder.glob("*.json")):
            if f.name.startswith("_"):
                continue
            self.data.update(json.loads(f.read_text(encoding="utf-8")))

    def get(self, key, default=None):
        return self.data.get(key, default)

    def __call__(self, key, **kw):
        try:
            s = self.data[key]
        except KeyError:
            raise SystemExit(f"{self.lang}: missing translation {key!r} (run tools/i18n_export.py and translate)")
        if kw and isinstance(s, str):
            return re.sub(r"\{(\w+)\}", lambda m: str(kw[m.group(1)]) if m.group(1) in kw else m.group(0), s)
        return s


_CACHE = {}


def T(lang):
    if lang not in _CACHE:
        _CACHE[lang] = Strings(lang)
    return _CACHE[lang]


def key_of(text):
    """The key of a block of English markup: its whitespace-normalised text, hashed."""
    norm = re.sub(r"\s+", " ", text.strip())
    return hashlib.sha1(norm.encode("utf-8")).hexdigest()[:12]


def js_strings(lang, prefixes):
    """The JS strings of a language for <script id="gt-i18n">: every key that starts with one of the prefixes."""
    t = T(lang)
    return {k: v for k, v in t.data.items() if k.startswith(tuple(prefixes))}


def island(lang, prefixes):
    if lang == "en":
        return ""
    data = json.dumps(js_strings(lang, prefixes), ensure_ascii=False).replace("</", "<\\/")
    return f'<script id="gt-i18n" type="application/json">{data}</script>\n'


PAGE_FIELDS = ("title", "desc", "kicker", "h1", "name")


def page_keys(p):
    """{key: english} of a guide, article or calculator page (the shape of tools/guides.py PAGES)."""
    k = f"page.{p['slug']}."
    out = {k + f: p[f] for f in PAGE_FIELDS if f in p}
    out[k + "answer"] = p["answer"]
    out[k + "twin"] = p["twin"][1]
    for i, (h, body) in enumerate(p["sections"]):
        out[f"{k}s{i}.h"], out[f"{k}s{i}.body"] = h, body
    for i, (q, a) in enumerate(p["faq"]):
        out[f"{k}faq{i}.q"], out[f"{k}faq{i}.a"] = q, a
    for i, (_, text) in enumerate(p["links"]):
        out[f"{k}link{i}"] = text
    return out


def localized_page(p, lang):
    """The page dict in lang: every text from the translations, every link inside it pointed at lang's pages."""
    if lang == "en":
        return p
    t, k, en_path = T(lang), f"page.{p['slug']}.", p["slug"] + "/"
    q = dict(p)
    for f in PAGE_FIELDS:
        if f in p:
            q[f] = t(k + f)
    q["answer"] = localize_links(t(k + "answer"), en_path, lang)
    q["twin"] = (p["twin"][0], t(k + "twin"))
    q["sections"] = [(t(f"{k}s{i}.h"), localize_links(t(f"{k}s{i}.body"), en_path, lang)) for i in range(len(p["sections"]))]
    q["faq"] = [(t(f"{k}faq{i}.q"), t(f"{k}faq{i}.a")) for i in range(len(p["faq"]))]
    q["links"] = [(href, t(f"{k}link{i}")) for i, (href, _) in enumerate(p["links"])]
    return q


def home_url(lang):
    return SITE if lang == "en" else url("", lang)


def out_dir(root, en_path, lang):
    """The folder a page of lang is written to."""
    return root / path(en_path, lang)
