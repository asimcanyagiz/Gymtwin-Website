# Translating gymtwins.com

Owner decisions 2026-11-29 (Workr EA3A975F): the site ships in English (root) plus de, fr, ja, ko, pt-BR, es, it, nl, with
translated slugs. The legal pages (privacy, terms, consumer health data) stay English only.

## Files

- `i18n/en/` is the English source. `ui.json`, `pages.json`, `html.json`, `js.json` and `slugs.json` are written by
  `python3 tools/i18n_export.py --app ../Gymtwin` from the code and the hand-written pages; never edit them by hand.
  `exercise.json` (sentence templates of the exercise and program pages) is hand-written.
- `i18n/<lang>/` holds the same keys, translated. A big file may be split (`pages-1.json`, `pages-2.json`): the build and
  the checks merge every `*.json` of the folder. `slugs*.json` hold slugs. `_source.json` is written by
  `python3 tools/check_i18n.py --stamp <lang>` and records which English each key was translated from.

## Rules

1. Translate every value; keep every key. Never translate a key, a URL, an `href`, an HTML tag or attribute name, a CSS class,
   an entity such as `&amp;` or `&middot;`, or a `{placeholder}`. Keep the same HTML tags (same number of each).
2. Never translated: Gym Twins, Spot, XP, Pro, Hardmode, Apple, iPhone, Apple Watch, App Store, Apple Health, Live Activity,
   Dynamic Island, Lock Screen widget names as the app's String Catalog has them. "Gym Twins crew" as the glossary says.
3. Voice and grammar follow the app: `../Gymtwin/docs/localization/style.md` (informal address: du, tu, tú, tu, je, você; ja
   です/ます; ko 해요체) and the fixed terms in `../Gymtwin/docs/localization/glossary.json`.
4. A button, screen or setting of the app is named exactly as the app names it in that language:
   `python3 tools/app_term.py --app ../Gymtwin <lang> "Calculate for me" "Settings"` (or `--search "rest"`).
   `demo.levels` are the app's five level names (Beginner, Starter Pump, Consistent Grinder, Iron Mode, Beast Mode).
5. Write for search in that language: titles and H1s use the words people there type (de "Körperfettrechner",
   fr "calculateur de calories", ja "体脂肪率 計算"). Keep a page's `title` at 60 characters or fewer and its `desc` at
   120 to 160 characters (ja and ko: 50 to 110 characters).
6. Facts stay exactly as in English: numbers, limits, ages, prices, what the app does and does not do. Do not add claims.
   Health text stays careful: "not medical advice" stays.
7. Links to the legal pages (privacy, terms, consumer health data) lead to English pages: add the language's word for
   "English" in brackets to their visible text (de "Datenschutzerklärung (Englisch)").
8. Numbers in running text use the language's separators (de 1.200, fr 1 200); unit symbols stay (kg, lb, cm, kcal).
9. Slugs: `slugs.json` maps every English page path in `i18n/en/slugs.json` to the translated path: lowercase a-z, 0-9 and
   hyphens, ending in `/`, short, with the main search word (de `koerperfett-rechner/`). Use ae/oe/ue/ss for German umlauts,
   drop accents elsewhere. ja and ko: romanised (Hepburn; Revised Romanization) or the common English loanword, and they also
   list every `exercises/<id>/` and `programs/<id>/` key (relative to the hub, e.g. `barbell-row/`). Other languages
   leave those out: the build makes them from the app's translated exercise names.
10. Run `python3 tools/check_i18n.py` until your language shows 0 problems, then
    `python3 tools/check_i18n.py --stamp <lang>`.
