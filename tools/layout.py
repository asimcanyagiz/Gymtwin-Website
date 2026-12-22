"""The shared page frame (head, navbar, footer) for generated and hand-written pages, in every language.

English pages keep their relative links (depth = folders below the root); pages in another language use root-relative links
built from the route map in tools/i18n.py. Chrome text comes from the ui.* keys of i18n/<lang>/ui.json.
"""
import html, json, pathlib, struct
import i18n, config

e = html.escape
SITE = "https://gymtwins.com/"
ROOT = pathlib.Path(__file__).resolve().parent.parent


def frames(sheet):
    """Frames in a sprite sheet: the sheets are one row of 64 px square frames, so the PNG width says how many there are."""
    with open(ROOT / "Assets" / "sprites" / f"{sheet}.png", "rb") as f:
        width = struct.unpack(">I", f.read(24)[16:20])[0]
    return width // 64
NAV = [("#features", "Features", None), ("exercises/", "Exercises", "exercises"), ("programs/", "Programs", "programs"), ("contact.html", "Support", "support")]
NAV_KEYS = {"Features": "ui.nav.features", "Exercises": "ui.nav.exercises", "Programs": "ui.nav.programs", "Support": "ui.nav.support"}
FOOTER = [("exercises/", "Exercises"), ("programs/", "Programs"), ("workout-streak-tracker/", "Workout streak tracker"),
          ("guides/", "Guides"), ("calculators/", "Calculators"), ("contact.html", "Support"), ("privacy.html", "Privacy Policy"),
          ("consumer-health-data.html", "Consumer Health Data Privacy Policy"), ("terms.html", "Terms of Use")]
FOOTER_KEYS = {"Exercises": "ui.footer.exercises", "Programs": "ui.footer.programs", "Workout streak tracker": "ui.footer.streak",
               "Guides": "ui.footer.guides", "Calculators": "ui.footer.calculators", "Support": "ui.footer.support",
               "Privacy Policy": "ui.footer.privacy", "Consumer Health Data Privacy Policy": "ui.footer.healthData",
               "Terms of Use": "ui.footer.terms"}


RECORD = None  # tools/i18n_export.py sets a dict here to collect every ui key an English build uses


def ui(lang, key, english):
    """A chrome string: the English text on English pages, the translation elsewhere."""
    if lang == "en":
        if RECORD is not None:
            RECORD[key] = english
        return english
    return i18n.T(lang)(key)


def link(lang, depth, en_path, fragment=""):
    if lang == "en":
        target = ("../" * depth) + en_path + (f"#{fragment}" if fragment else "")
        return target or "./"
    return i18n.href(en_path, lang, fragment)


def hreflang(page):
    """<link rel="alternate"> for every language the page exists in, plus x-default; nothing for a one-language page."""
    alts = i18n.alternates(page)
    if len(alts) < 2:
        return ""
    rows = [f'    <link rel="alternate" hreflang="{lang}" href="{u}">' for lang, u in sorted(alts.items(), key=lambda x: i18n.LANGS.index(x[0]))]
    rows.append(f'    <link rel="alternate" hreflang="x-default" href="{alts["en"]}">')
    return "\n" + "\n".join(rows)


def og_size(image):
    if image.startswith("Assets/og/"):
        return '\n    <meta property="og:image:width" content="1200">\n    <meta property="og:image:height" content="630">'
    return ""


def og_locale(page, lang):
    alts = i18n.alternates(page)
    rows = [f'    <meta property="og:locale" content="{i18n.OG_LOCALE[lang]}">']
    rows += [f'    <meta property="og:locale:alternate" content="{i18n.OG_LOCALE[l]}">' for l in i18n.LANGS if l in alts and l != lang]
    return "\n" + "\n".join(rows)


def lang_switch(page, lang):
    """The footer's language links: the same page in every language it exists in."""
    alts = i18n.ROUTES.get(page)
    if not alts or len(alts) < 2:
        return ""
    items = []
    for l in i18n.LANGS:
        if l not in alts:
            continue
        cur = ' aria-current="page"' if l == lang else ""
        items.append(f'<a href="/{alts[l]}" hreflang="{l}" lang="{l}"{cur}>{e(i18n.LANG_NAME[l])}</a>')
    label = ui(lang, "ui.footer.language", "Language")
    return f'\n            <nav class="lang-switch" aria-label="{e(label)}">{"".join(items)}</nav>'


def head(title, desc, canon, depth, ld=None, og_type="article", image="Assets/og-image.png", lang="en"):
    up = "../" * depth if lang == "en" else "/"
    lds = "".join(f'\n    <script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    own = i18n.url(canon, lang) if lang != "en" else f"{SITE}{canon}"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#FFFFFF">
    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}">
    <link rel="canonical" href="{own}">{hreflang(canon)}
    <meta property="og:type" content="{og_type}">
    <meta property="og:site_name" content="Gym Twins">
    <meta property="og:url" content="{own}">
    <meta property="og:title" content="{e(title)}">
    <meta property="og:description" content="{e(desc)}">
    <meta property="og:image" content="{SITE}{image}">{og_size(image)}{og_locale(canon, lang)}
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" type="image/png" href="{up}Assets/favicon.png">
    <link rel="apple-touch-icon" href="{up}Assets/apple-touch-icon.png">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@600;700;800;900&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{up}css/style.css">{config.head_tags()}{lds}
</head>
'''


def navbar(depth, active=None, lang="en"):
    links = "\n".join(
        f'                <a href="{link(lang, depth, *( ("", "features") if href == "#features" else (href,) ))}" class="navbar-link{" active" if key and key == active else ""}"{" aria-current=\"page\"" if key and key == active else ""}>{ui(lang, NAV_KEYS[label], label)}</a>'
        for href, label, key in NAV
    )
    home = link(lang, depth, "")
    return f'''<body>
    <a href="#main" class="skip-link">{ui(lang, "ui.nav.skip", "Skip to content")}</a>
    <nav class="navbar" aria-label="{ui(lang, "ui.nav.main", "Main")}">
        <div class="container navbar-container">
            <a href="{home}" class="navbar-brand" aria-label="{ui(lang, "ui.nav.home", "Gym Twins home")}">
                <img src="{"../" * depth if lang == "en" else "/"}Assets/icon.png" alt="" class="navbar-logo" width="38" height="38">
                <span class="navbar-name">Gym Twins</span>
            </a>
            <div class="navbar-menu" id="navbarMenu">
{links}
                <a href="{link(lang, depth, "", "get")}" class="navbar-cta">{store_word(lang)}</a>
            </div>
            <button class="navbar-toggle" id="navbarToggle" aria-label="{ui(lang, "ui.nav.menu", "Open menu")}" aria-expanded="false" aria-controls="navbarMenu">
                <span class="navbar-toggle-icon"></span>
            </button>
        </div>
    </nav>

    <main id="main">
'''


def footer(depth, lang="en", page=None, strings=("badge.",)):
    up = "../" * depth if lang == "en" else "/"
    links = "\n".join(f'                    <a href="{link(lang, depth, p)}">{ui(lang, FOOTER_KEYS[label], label)}</a>' for p, label in FOOTER)
    return f'''    </main>

    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-brand">
                    <img src="{up}Assets/icon.png" alt="" class="footer-logo" width="44" height="44">
                    <div>
                        <span class="footer-name">Gym Twins</span>
                        <span class="footer-tag">{ui(lang, "ui.footer.tag", "Gym streak tracker for iPhone and iPad")}</span>
                    </div>
                </div>
                <nav class="footer-links" aria-label="{ui(lang, "ui.footer.aria", "Footer")}">
{links}
                </nav>
            </div>{lang_switch(page, lang) if page is not None else ""}
            <p class="footer-copyright">&copy; 2026 Asım Can Yağız. {ui(lang, "ui.footer.rights", "All rights reserved.")}</p>
            <p class="footer-legal">{ui(lang, "ui.footer.artwork", "The Gym Twins characters, pixel art and illustrations are protected by copyright. Do not copy, download or reuse them without our written permission.")}</p>
        </div>
    </footer>

    {i18n.island(lang, list(strings))}<script src="{up}js/main.js"></script>
</body>
</html>
'''


def store_word(lang):
    """The navbar button and the badge's first line: "Download" once the app is live (tools/config.py), "Coming soon" before.
    main.js swaps both for Apple's badge and the translated "Download" when it runs; this is what crawlers and no-JS see."""
    return ui(lang, "ui.download", "Download") if config.LIVE else ui(lang, "ui.comingSoon", "Coming soon")


def store_badge(depth, lang="en", ct=None):
    """The download badge. ct is the App Store campaign name of the page (page type and language); main.js adds it to
    the store link once the app is live (tools/config.py)."""
    up = "../" * depth if lang == "en" else "/"
    ct_attr = f' data-ct="{ct}"' if ct else ""  # main.js adds the language
    href = f' href="{e(config.store_link(f"{ct or 'site'}-{lang}"))}"' if config.LIVE else ""
    return (f'<a class="store-badge" data-store-badge{ct_attr}{href}><img src="{up}Assets/icon.png" alt="" class="store-badge__icon" width="40" height="40">'
            f'<span class="store-badge__text"><small>{store_word(lang)}</small><strong>{ui(lang, "ui.onAppStore", "on the App Store")}</strong></span></a>')


def breadcrumbs(items):
    """items: [(name, absolute url or None)] -> BreadcrumbList JSON-LD."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": u} if u else {})} for i, (n, u) in enumerate(items)]}
