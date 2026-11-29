"""index.html and contact.html in every language.

The English files stay hand-written at the root. build.py keeps two marked blocks in them up to date (hreflang + og:locale in
the head, the language links in the footer), and writes each language's copy: every text segment translated
(tools/html_i18n.py), lang and canonical set, links pointed at that language's pages, the JS strings embedded.
"""
import re
import config, html_i18n, i18n
from layout import hreflang, og_locale, lang_switch

PAGES = {"index.html": "", "contact.html": "contact.html"}   # file -> English path
JS_PREFIXES = {"": ("badge.", "demo."), "contact.html": ("badge.", "form.")}
HEAD = ("<!-- i18n-head:start (tools/build.py) -->", "<!-- i18n-head:end -->")
SWITCH = ("<!-- lang-switch:start (tools/build.py) -->", "<!-- lang-switch:end -->")


def put_block(src, marks, content, anchor, before=False):
    """Replace the block between marks, or add it next to the first match of anchor."""
    start, end = marks
    block = f"{start}{content}\n    {end}" if content else f"{start}{end}"
    if start in src:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, src, flags=re.S)
    m = re.search(anchor, src)
    if not m:
        raise SystemExit(f"no place for {start!r}")
    at = m.start() if before else m.end()
    return src[:at] + ("    " if before else "\n    ") + block + ("\n" if before else "") + src[at:]


def blocks(src, en_path, lang):
    src = put_block(src, HEAD, hreflang(en_path) + og_locale(en_path, lang) + config.head_tags(), r'<link rel="canonical"[^>]*>')
    switch = lang_switch(en_path, lang).replace('<nav class="lang-switch"', '<nav class="lang-switch" translate="no"')
    return put_block(src, SWITCH, switch, r'[ \t]*<p class="footer-copyright">', before=True)


def update_english(root):
    for f, en_path in PAGES.items():
        p = root / f
        p.write_text(blocks(p.read_text(encoding="utf-8"), en_path, "en"), encoding="utf-8")


_STYLE_URL = re.compile(r"url\('([^'/][^':]*)'\)")


def localize(root, f, lang):
    en_path = PAGES[f]
    src = (root / f).read_text(encoding="utf-8")
    out = html_i18n.translate(src, lang)
    out = out.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    own = i18n.url(en_path, lang)
    out = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + own + m.group(2), out, count=1)
    out = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + own + m.group(2), out, count=1)
    out = i18n.localize_links(out, en_path, lang)
    out = _STYLE_URL.sub(lambda m: "url('/" + i18n.resolve(en_path, m.group(1)) + "')", out)
    out = blocks(out, en_path, lang)
    island = i18n.island(lang, JS_PREFIXES[en_path])
    out = out.replace('<script src="/js/main.js"></script>', island + '    <script src="/js/main.js"></script>', 1)
    dest = i18n.out_dir(root, en_path, lang)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "index.html").write_text(out, encoding="utf-8")
    return dest / "index.html"
