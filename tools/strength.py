"""Strength standards: a "how strong am I?" calculator and squat, bench press and deadlift tables (owner decision 2026-11-29).

The numbers come from data/strength-standards.json, which tools/strength_data.py writes from the OpenPowerlifting data
(public domain; the pages carry the attribution the project asks for). The tables are written into the pages here; the
calculator (js/calculators.mjs, math in js/calc.mjs) reads the same file in the browser.

Every page says plainly who the comparison is with: raw powerlifting competitors, who are stronger than most people at a gym.
Every fact about the app here is also on the home page or the support page (same rule as tools/guides.py).
"""
import json, re
import i18n
from layout import ROOT, e, head, navbar, footer, breadcrumbs, link, ui, SITE
from guides import faq_ld, twin, cta
from calculators import L, seg, num, app_ld, bridge

DATA = json.loads((ROOT / "data" / "strength-standards.json").read_text(encoding="utf-8"))
LIFTS = ["squat", "bench", "deadlift"]
LIFT_NAMES = {"squat": "Squat", "bench": "Bench press", "deadlift": "Deadlift"}
TABLE_PERCENTILES = [10, 25, 50, 75, 90]
KG_PER_LB = 0.45359237
# The range quoted in a lift page's first paragraph: the most common bodyweight range of each sex
TYPICAL = {"male": (80, 90), "female": (60, 70)}

ATTRIBUTION = ('<p>This page uses data from the OpenPowerlifting project, <a href="https://www.openpowerlifting.org">https://www.openpowerlifting.org</a>. '
               'You may download a copy of the data at <a href="https://data.openpowerlifting.org">https://data.openpowerlifting.org</a>.</p>'
               '<p>Data snapshot {snapshot}. Raw results (bare knees or knee sleeves) at sanctioned meets since {since_year}, adults only, '
               'without disqualified lifters. Each lifter counts once per lift, with their best lift and their bodyweight at that meet.</p>')

WHO = ("<p>Everyone in these numbers entered a powerlifting meet: a judge watched every lift, the bar and plates were "
       "calibrated and every lifter was weighed. That makes the numbers trustworthy, but it also means you are compared with "
       "people who train for competition. The average gym member lifts less than they do, so a low percentile here is no "
       "reason to worry.</p><p>Raw means no supportive suits, bench shirts or knee wraps. A belt and knee sleeves were "
       "allowed. Results from drug-tested and untested federations are both included.</p>")

PAGES = [
    {
        "slug": "strength-standards",
        "lift": None,
        "name": "Strength standards calculator",
        "title": "Strength Standards Calculator: How Strong Am I?",
        "desc": "How strong are you? Compare your squat, bench press and deadlift with raw powerlifters of your sex and bodyweight, with free tables by bodyweight.",
        "kicker": "Calculator",
        "h1": "Strength standards: how strong are you?",
        "twin": ("twin-lv5-idle", "A level 5 twin standing tall"),
        "answer": "Enter your sex, bodyweight and a recent lift: your one-rep max, or a weight and the reps you did with it. The calculator shows what share of raw powerlifting competitors in your bodyweight range lift less than you, from meet results since {since_year}. Keep in mind who that is: people who compete, who are stronger than most people at a gym.",
        "sections": [
            ("Lifts as a multiple of bodyweight", "<p>Dividing a lift by your bodyweight gives a rough comparison across weights. Lighter lifters usually lift more per kilogram of bodyweight, so the tables by bodyweight on each lift's page are the fairer comparison.</p>{ratio_tables}"),
            ("How to read a percentile", "<p>Your percentile is the share of lifters who lift less than you. At the 50th percentile, the median, half the lifters lift less and half lift more. At the 75th, you lift more than three in four of them. The calculator compares you only with lifters of your sex in your bodyweight range.</p>"),
            ("Who you are compared with", WHO),
            ("About the data", ATTRIBUTION),
        ],
        "faq": [
            ("What is a good squat, bench press and deadlift?", "Among raw powerlifting competitors, the median man lifts about {male_squat}× his bodyweight in the squat, {male_bench}× in the bench press and {male_deadlift}× in the deadlift. The median woman lifts about {female_squat}×, {female_bench}× and {female_deadlift}×. These are people who compete, so a good lift for you also depends on how long you have trained."),
            ("Why compare with powerlifters and not with gym members?", "Meet results are judged and weighed, so they are real numbers. Gym maxes and self-reported lifts are not checked. The catch is that competitors are stronger than most gym members, so read your percentile as a comparison with people who compete."),
            ("Can I use a set of several reps?", "Yes. Enter the weight and the reps, up to 12, and the calculator estimates your one-rep max with the Epley formula, the same as the one-rep max calculator. A set of 3 to 6 reps gives the best estimate."),
        ],
        "links": [("squat-standards/", "Squat standards"), ("bench-press-standards/", "Bench press standards"), ("deadlift-standards/", "Deadlift standards"), ("one-rep-max-calculator/", "One-rep max calculator")],
    },
    {
        "slug": "squat-standards",
        "lift": "squat",
        "name": "Squat standards",
        "title": "Squat Standards by Bodyweight for Men and Women",
        "desc": "Squat standards from raw powerlifting meets: the 10th to 90th percentile by bodyweight for men and women, in kg or lb, and a calculator for your squat.",
        "kicker": "Strength standards",
        "h1": "Squat standards by bodyweight",
        "twin": ("twin-lv4-flex", "A level 4 twin flexing"),
        "answer": "In raw powerlifting meets since {since_year}, the median man between 80 and 90 kg (176 to 198 lb) squats {male_median} kg ({male_median_lb} lb), and the median woman between 60 and 70 kg (132 to 154 lb) squats {female_median} kg ({female_median_lb} lb). The tables below show the 10th to 90th percentile for every bodyweight range. These lifters compete, so most gym members squat less.",
        "sections": [
            ("How the squat is judged", "<p>In a meet, the top of the thighs at the hip has to go below the top of the knees, then the lifter stands up on the referee's command. A squat that stops higher is easier, so compare a full-depth squat with these tables.</p>"),
            ("Who is in these numbers", WHO),
            ("About the data", ATTRIBUTION),
        ],
        "faq": [
            ("What is a good squat for my weight?", "Among raw powerlifting competitors, the median man squats about {male_ratio}× his bodyweight and the median woman about {female_ratio}× hers. Find your bodyweight in the table: the 50th percentile column is the middle of the field."),
            ("Does a belt change the numbers?", "A belt and knee sleeves were allowed for these lifters, knee wraps were not. Many lifters squat a little more with a belt, so compare a belted max with these tables."),
            ("Do I have to test my max?", "No. Enter a recent set of up to 12 reps and the calculator estimates your one-rep max with the Epley formula. Train heavy sets with a spotter or safety arms."),
        ],
        "links": [("strength-standards/", "Strength standards calculator"), ("bench-press-standards/", "Bench press standards"), ("deadlift-standards/", "Deadlift standards"), ("exercises/barbell-back-squat/", "How to do a barbell back squat")],
    },
    {
        "slug": "bench-press-standards",
        "lift": "bench",
        "name": "Bench press standards",
        "title": "Bench Press Standards by Bodyweight for Men and Women",
        "desc": "Bench press standards from raw powerlifting meets: the 10th to 90th percentile by bodyweight for men and women, in kg or lb, and a calculator for your bench.",
        "kicker": "Strength standards",
        "h1": "Bench press standards by bodyweight",
        "twin": ("twin-lv3-flex", "A level 3 twin flexing"),
        "answer": "In raw powerlifting meets since {since_year}, the median man between 80 and 90 kg (176 to 198 lb) benches {male_median} kg ({male_median_lb} lb), and the median woman between 60 and 70 kg (132 to 154 lb) benches {female_median} kg ({female_median_lb} lb). The tables below show the 10th to 90th percentile for every bodyweight range. These lifters compete, so most gym members bench less.",
        "sections": [
            ("How the bench press is judged", "<p>In most federations the bar has to stop on the chest before the referee calls press, and the head, shoulders and hips stay on the bench. A touch-and-go bench is usually a little heavier than a paused one.</p>"),
            ("Who is in these numbers", WHO + "<p>Lifters who entered a bench-only meet count too, once, with their best bench.</p>"),
            ("About the data", ATTRIBUTION),
        ],
        "faq": [
            ("What is a good bench press for my weight?", "Among raw powerlifting competitors, the median man benches about {male_ratio}× his bodyweight and the median woman about {female_ratio}× hers. Find your bodyweight in the table: the 50th percentile column is the middle of the field."),
            ("Is a touch-and-go bench the same?", "Not quite. In most federations the bar has to stop on the chest, so a touch-and-go max is usually a little heavier than the paused bench these lifters did."),
            ("Do I have to test my max?", "No. Enter a recent set of up to 12 reps and the calculator estimates your one-rep max with the Epley formula. Bench heavy sets with a spotter or safety arms."),
        ],
        "links": [("strength-standards/", "Strength standards calculator"), ("squat-standards/", "Squat standards"), ("deadlift-standards/", "Deadlift standards"), ("exercises/barbell-bench-press/", "How to do a barbell bench press")],
    },
    {
        "slug": "deadlift-standards",
        "lift": "deadlift",
        "name": "Deadlift standards",
        "title": "Deadlift Standards by Bodyweight for Men and Women",
        "desc": "Deadlift standards from raw powerlifting meets: the 10th to 90th percentile by bodyweight for men and women, in kg or lb, and a calculator for your deadlift.",
        "kicker": "Strength standards",
        "h1": "Deadlift standards by bodyweight",
        "twin": ("twin-lv5-flex", "A level 5 twin flexing"),
        "answer": "In raw powerlifting meets since {since_year}, the median man between 80 and 90 kg (176 to 198 lb) deadlifts {male_median} kg ({male_median_lb} lb), and the median woman between 60 and 70 kg (132 to 154 lb) deadlifts {female_median} kg ({female_median_lb} lb). The tables below show the 10th to 90th percentile for every bodyweight range. These lifters compete, so most gym members deadlift less.",
        "sections": [
            ("How the deadlift is judged", "<p>The lifter stands up fully, with knees straight and shoulders back, and holds it until the referee calls down. Sumo and conventional both count. Lifting straps are not allowed in raw lifting, so compare a strapless max with these tables.</p>"),
            ("Who is in these numbers", WHO),
            ("About the data", ATTRIBUTION),
        ],
        "faq": [
            ("What is a good deadlift for my weight?", "Among raw powerlifting competitors, the median man deadlifts about {male_ratio}× his bodyweight and the median woman about {female_ratio}× hers. Find your bodyweight in the table: the 50th percentile column is the middle of the field."),
            ("Do sumo deadlifts count?", "Yes. Meets allow sumo and conventional deadlifts, and these numbers include both."),
            ("Can I use straps?", "Not for this comparison. Raw lifters may not use lifting straps, so compare a max you pulled without them."),
        ],
        "links": [("strength-standards/", "Strength standards calculator"), ("squat-standards/", "Squat standards"), ("bench-press-standards/", "Bench press standards"), ("exercises/barbell-deadlift/", "How to do a barbell deadlift")],
    },
]

HUB, LIFT_PAGES = PAGES[0], PAGES[1:]
PAGE_OF = {p["lift"]: p for p in LIFT_PAGES}

# Numbers in running text and tables, the language's way (de 1.234,5; fr 1 234,5)
SEPARATORS = {"en": (",", "."), "ja": (",", "."), "ko": (",", "."), "de": (".", ","), "fr": (" ", ","), "pt-BR": (".", ","),
              "es": (".", ","), "it": (".", ","), "nl": (".", ",")}


def fmt(lang, n, digits=0):
    group, dec = SEPARATORS[lang]
    s = f"{n:,.{digits}f}"
    return s.replace(",", "\x00").replace(".", dec).replace("\x00", group)


def fmt_weight(lang, v):
    """A weight with a decimal only when it has one (172.5, 180)."""
    return fmt(lang, v, 1 if v % 1 else 0)


def at(values, p):
    return values[DATA["percentiles"].index(p)]


def round_to(v, step):
    return int(v / step + 0.5) * step


def kg_cell(v):
    return round_to(v, 2.5)


def lb_of(kg, step=5):
    return round_to(kg / KG_PER_LB, step)


def page_vars(p, lang):
    """The numbers a page's text quotes, formatted for the language."""
    v = {"since_year": DATA["since"][:4], "snapshot": DATA["snapshot"]}
    for sex in ("male", "female"):
        for lift in LIFTS:
            v[f"{sex}_{lift}"] = fmt(lang, at(DATA[sex][lift]["ratio"], 50), 2)
        if p["lift"]:
            d = DATA[sex][p["lift"]]
            b = next(b for b in d["bins"] if (b["lo"], b["hi"]) == TYPICAL[sex])
            med = kg_cell(at(b["kg"], 50))
            v[f"{sex}_median"], v[f"{sex}_median_lb"] = fmt_weight(lang, med), fmt(lang, lb_of(med, 1))
            v[f"{sex}_ratio"] = fmt(lang, at(d["ratio"], 50), 2)
            v[f"{sex}_n"] = fmt(lang, d["lifters"])
    return v


def fill(text, v):
    return re.sub(r"\{(\w+)\}", lambda m: v.get(m.group(1), m.group(0)), text)


_JS_DEFAULTS = json.loads(re.search(r"/\* i18n-defaults:start \*/\s*const DEFAULTS = (\{.*?\});\s*/\* i18n-defaults:end \*/",
                                     (ROOT / "js" / "calculators.mjs").read_text(encoding="utf-8"), re.S).group(1))


def js(lang, key, **kw):
    """A string shared with js/calculators.mjs: its DEFAULTS in English, i18n/<lang>/js.json elsewhere."""
    if lang != "en":
        return i18n.T(lang)(key, **kw)
    return re.sub(r"\{(\w+)\}", lambda m: str(kw.get(m.group(1), m.group(0))), _JS_DEFAULTS[key])


def range_short(lo, hi):
    """A table row's bodyweight range, the same in every language (js/calc.mjs rangeShort); the unit is in the header."""
    if lo is None:
        return f"≤{hi}"
    if hi is None:
        return f"{lo}+"
    return f"{lo}–{hi}"


def pct_heads(lang):
    return "".join(f'<th scope="col">{e(ui(lang, f"ui.std.p{p}", f"{p}th"))}</th>' for p in TABLE_PERCENTILES)


def lift_table(lift, sex, lang):
    """One sex's table of a lift: a row per bodyweight range, a column per percentile. data-kg lets the Units switch
    show pounds (js/calculators.mjs)."""
    d = DATA[sex][lift]
    rows = []
    for b in d["bins"]:
        lo, hi = b["lo"], b["hi"]
        cells = "".join(f'<td data-kg="{kg_cell(at(b["kg"], p))}">{fmt_weight(lang, kg_cell(at(b["kg"], p)))}</td>' for p in TABLE_PERCENTILES)
        attrs = (f' data-lo="{lo}"' if lo is not None else "") + (f' data-hi="{hi}"' if hi is not None else "")
        rows.append(f'<tr><th scope="row" data-range{attrs}>{range_short(lo, hi)}</th>{cells}</tr>')
    caption = e(ui(lang, "ui.std.caption", "One-rep max in {unit} by bodyweight, from {n} lifters"))
    caption = caption.replace("{unit}", '<span data-unit>kg</span>').replace("{n}", fmt(lang, d["lifters"]))
    title = ui(lang, f"ui.std.{lift}.{sex}", f"{LIFT_NAMES[lift]} standards for {'men' if sex == 'male' else 'women'}")
    return (f'<section class="ex-block card std-block"><h2>{e(title)}</h2><div class="std-wrap"><table class="calc-table std-table">'
            f'<caption>{caption}</caption><thead><tr><th scope="col">{e(ui(lang, "ui.std.bodyweight", "Bodyweight"))} (<span data-unit>kg</span>)</th>{pct_heads(lang)}</tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div></section>')


def ratio_tables(lang):
    out = []
    for sex in ("male", "female"):
        rows = "".join(f'<tr><th scope="row">{e(ui(lang, f"ui.std.lift.{lift}", LIFT_NAMES[lift]))}</th>'
                       + "".join(f'<td>{e(js(lang, "calc.multipleShort", n=fmt(lang, at(DATA[sex][lift]["ratio"], p), 2)))}</td>' for p in TABLE_PERCENTILES)
                       + "</tr>" for lift in LIFTS)
        caption = ui(lang, f"ui.std.ratio.{sex}", "Men, all bodyweights" if sex == "male" else "Women, all bodyweights")
        out.append(f'<div class="std-wrap"><table class="calc-table std-table std-ratio"><caption>{e(caption)}</caption><thead><tr>'
                   f'<th scope="col">{e(ui(lang, "ui.std.lift", "Lift"))}</th>{pct_heads(lang)}</tr></thead><tbody>{rows}</tbody></table></div>')
    return "".join(out)


def form(lang, lift):
    sex = seg(lang, "sex", "Sex", "sex", [("male", "male", "Male"), ("female", "female", "Female")], "male")
    units = seg(lang, "units", "Units", "units", [("metric", "kg", "kg"), ("imperial", "lb", "lb")], "metric")
    lifts = (f'<div class="calc-field"><label for="lift">{L(lang, "lift", "Lift")}</label><select id="lift" name="lift">'
             + "".join(f'<option value="{k}"{" selected" if k == lift else ""}>{e(ui(lang, f"ui.std.lift.{k}", LIFT_NAMES[k]))}</option>' for k in LIFTS)
             + "</select></div>")
    reps = (f'<div class="calc-field"><label for="reps">{L(lang, "repsOptional", "Reps (leave empty for a one-rep max)")}</label><div class="calc-input">'
            '<input id="reps" name="reps" type="text" inputmode="numeric" autocomplete="off"><span class="calc-unit">1-12</span></div></div>')
    fields = lifts + num(lang, "bodyweight", "bodyweight", "Bodyweight", "kg", "lb") + num(lang, "lifted", "lifted", "Weight lifted", "kg", "lb") + reps
    return f'<form class="calc-form" data-calc="strength" novalidate>{units}{sex}<div class="calc-grid">{fields}</div></form>'


def localized(p, lang):
    """The page in lang with every number filled in."""
    q = i18n.localized_page(p, lang)
    v = page_vars(p, lang)
    v["ratio_tables"] = ratio_tables(lang) if p["lift"] is None else ""
    q = dict(q)
    q["answer"] = fill(q["answer"], v)
    q["sections"] = [(h, fill(body, v)) for h, body in q["sections"]]
    q["faq"] = [(question, fill(a, v)) for question, a in q["faq"]]
    return q


def page(p, lang="en"):
    en_path = f'{p["slug"]}/'
    c = localized(p, lang)
    sheet, label = c["twin"]
    lift = p["lift"] or "squat"
    tables = "".join(lift_table(p["lift"], sex, lang) for sex in ("male", "female")) if p["lift"] else ""
    sections = "".join(f'<section class="ex-block card"><h2>{e(h)}</h2>{body}</section>' for h, body in c["sections"])
    faq = "".join(f'<details class="card"><summary>{e(q)}</summary><div class="faq-answer"><p>{e(a)}</p></div></details>' for q, a in c["faq"])
    more = "".join(f'<li><a href="{link(lang, 1, href)}">{e(text)}</a></li>' for href, text in c["links"])
    home, calcs = ui(lang, "ui.home", "Home"), ui(lang, "ui.calculators", "Calculators")
    page_url = (lambda s: i18n.url(s, lang)) if lang != "en" else (lambda s: f"{SITE}{s}")
    hub_name = HUB["name"] if lang == "en" else i18n.T(lang)(f"page.{HUB['slug']}.name")
    trail = [(home, i18n.home_url(lang)), (calcs, page_url("calculators/"))]
    crumbs = f'<a href="{link(lang, 1, "")}">{home}</a> / <a href="{link(lang, 1, "calculators/")}">{calcs}</a>'
    if p["lift"]:
        trail.append((hub_name, page_url("strength-standards/")))
        crumbs += f' / <a href="{link(lang, 1, "strength-standards/")}">{e(hub_name)}</a>'
    ld = [app_ld(c, lang), faq_ld(c["faq"]), breadcrumbs(trail + [(c["name"], None)])]
    body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="{ui(lang, "ui.breadcrumb", "Breadcrumb")}">{crumbs}</nav>
        <header class="ex-head">
          <div class="ex-art card guide-twin">{twin(sheet, label, lang)}</div>
          <div>
            <span class="section-kicker">{e(c["kicker"])}</span>
            <h1>{e(c["h1"])}</h1>
            <p class="ex-answer">{c["answer"]}</p>
          </div>
        </header>
        <section class="calc card" aria-labelledby="calc-title">
        <h2 id="calc-title">{e(ui(lang, "ui.std.calcName", "How strong am I?"))}</h2>
        {form(lang, lift)}
          <div class="calc-out" aria-live="polite"><p class="calc-hint">{L(lang, "empty", "Fill in the fields to see your result.")}</p></div>
          <noscript><p class="calc-hint">{L(lang, "noscript", "This calculator needs JavaScript.")}</p></noscript>
          <p class="calc-note">{L(lang, "strengthNote", "An estimate for adults. It compares you with raw powerlifting competitors, who are stronger than most people at a gym. Not medical advice.")}</p>
        </section>
        {bridge("strength", lang)}
        {tables}
        {sections}
        {cta(lang, ct="calc-strength")}
        <section class="faq guide-faq"><h2>{ui(lang, "ui.questions", "Questions")}</h2>{faq}</section>
        <section class="ex-related"><h2>{ui(lang, "ui.readNext", "Read next")}</h2><ul class="guide-links">{more}</ul></section>
      </div>
    </article>
    <script type="module" src="{"../" if lang == "en" else "/"}js/calculators.mjs"></script>
'''
    return (head(c["title"], c["desc"], en_path, 1, ld, image=f"Assets/og/{p['slug']}.jpg", lang=lang) + navbar(1, None, lang) + body
            + footer(1, lang, en_path, strings=("badge.", "calc.", "cat.")))


def generate(root, lang="en"):
    for p in PAGES:
        out = i18n.out_dir(root, f'{p["slug"]}/', lang)
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(p, lang), encoding="utf-8")
    return len(PAGES)
