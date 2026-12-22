"""Launch and measurement switches for gymtwins.com (owner decisions 2026-11-29).

LIVE stays False until the app is on the App Store (tools/go_live.py checks Apple's public lookup and flips it). While it is
False every store badge is the "Coming soon" pill and nothing below reaches a page.

When LIVE:
- every page gets the Smart App Banner (<meta name="apple-itunes-app">) and <meta name="gt-store">, which js/main.js reads to
  turn each [data-store-badge] into Apple's badge in the page's language, linking to the App Store with campaign
  parameters: ct names the page type and language (ex-de, calc-1rm-en, ...), pt is the App Store Connect provider token,
  so App Store Connect > App Analytics > Campaigns shows which pages bring downloads, with no SDK in the app;
- desktop visitors also see a QR code (Assets/qr-app-store.svg, ct=qr) next to the badge.

CF_BEACON: the Cloudflare Web Analytics token (cookieless). Empty = no analytics script. Before setting it, privacy.html's
"This website" section must say the site uses Cloudflare Web Analytics.
"""
APP_STORE_ID = "6825569971"
LIVE = True
PROVIDER_TOKEN = ""
CF_BEACON = ""

STORE = f"https://apps.apple.com/app/id{APP_STORE_ID}"
# The one sentence that says what the app is, the same wherever it is described (llms.txt, the facts page, structured data)
DEFINITION = ("Gym Twins is an iPhone and iPad workout tracker and gym streak app where a pixel-art twin grows with your real "
              "workouts.")
BADGE_LOCALE = {"en": "en-us", "de": "de-de", "fr": "fr-fr", "ja": "ja-jp", "ko": "ko-kr", "pt-BR": "pt-br", "es": "es-es",
                "it": "it-it", "nl": "nl-nl"}


def store_base():
    """The App Store URL without ct (main.js adds it per badge)."""
    params = ["mt=8"] + ([f"pt={PROVIDER_TOKEN}"] if PROVIDER_TOKEN else [])
    return STORE + "?" + "&".join(params)


def store_link(ct):
    """The App Store link in the served HTML, for crawlers and visitors without JavaScript; main.js swaps in its own."""
    return f"{store_base()}&ct={ct}"


def head_tags():
    """Tags every page carries in its <head> (nothing before launch and without a token)."""
    tags = []
    if LIVE:
        tags.append(f'<meta name="apple-itunes-app" content="app-id={APP_STORE_ID}">')
        tags.append(f'<meta name="gt-store" content="{store_base()}">')
    if CF_BEACON:
        tags.append(f"<script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" data-cf-beacon='{{\"token\": \"{CF_BEACON}\"}}'></script>")
    return "".join(f"\n    {t}" for t in tags)
