"""The exercise library (exercises/) and the program pages (programs/), generated from the Gym Twins app's own data.

Sources, all in <app>/GymTwins/Resources: exercise-catalog.json (names, region, equipment), exercise-guides.json (the 96
owner-signed-off guides), exercise-regions.json (what each muscle does), exercise-equipment.json (what each exercise needs),
program-templates.json (the 8 plans) and ExerciseArt.xcassets (the drawings). Display names come from the app's Swift
sources (LearnNames.swift, GymEquipment+Text.swift) so the site says what the app says.
"""
import hashlib, json, re, shutil
from layout import e, head, navbar, footer, store_badge, breadcrumbs, link as page_link, ui, SITE
import hubs, i18n

WEIGHTED = {"barbell", "dumbbell", "cable", "machine", "kettlebell"}


def one_rm_line(x, lang, depth):
    """A link to the one-rep max calculator on exercises done with a weight."""
    if not WEIGHTED & set(x["equipment"]):
        return ""
    text = ui(lang, "ui.ex.oneRm", 'How heavy should you go? <a href="{href}">Estimate your one-rep max</a> from a recent set.')
    return f'<p class="ex-1rm">{text.replace("{href}", page_link(lang, depth, "one-rep-max-calculator/"))}</p>'

REGION = {"chest": "Chest", "back": "Back", "shoulders": "Shoulders", "arms": "Arms", "legs": "Legs", "core": "Core",
          "cardio": "Cardio", "fullBody": "Full Body"}
LEVEL = {"beginner": "Beginner", "intermediate": "Intermediate", "allLevels": "All levels"}
LEVEL_PHRASE = {"beginner": "beginner", "intermediate": "intermediate", "allLevels": "all-levels"}
NOTE = ('<p class="ex-note">General guidance, not medical advice. Stop if something hurts, and ask a professional if you '
        'have an injury or a health condition.</p>')


def words(xs):
    xs = list(xs)
    if len(xs) == 1:
        return xs[0]
    return ", ".join(xs[:-1]) + ("," if len(xs) > 2 else "") + " and " + xs[-1]


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def article(name):
    return "an" if name[0].lower() in "aeiou" else "a"


def rest(sec):
    return f"{sec // 60}:{sec % 60:02d}" if sec >= 60 else f"{sec} s"


def load(app):
    r = app / "GymTwins" / "Resources"
    j = lambda n: json.loads((r / n).read_text(encoding="utf-8"))
    swift = lambda p: dict(re.findall(r'case \.(\w+): String\(localized: "([^"]+)"\)', (app / p).read_text(encoding="utf-8")))
    guides_raw = (r / "exercise-guides.json").read_bytes()
    signoff = j("exercise-guides-signoff.json")
    if hashlib.sha256(guides_raw).hexdigest() != signoff["guidesSha256"]:
        raise SystemExit("exercise-guides.json does not match the owner's sign-off; publish only signed-off guides")
    return {
        "res": r,
        "catalog": j("exercise-catalog.json"),
        "guides": {g["id"]: g for g in json.loads(guides_raw)["guides"]},
        "muscle_line": {m["id"]: m["line"] for m in j("exercise-regions.json")["muscles"]},
        "needs": j("exercise-equipment.json")["requirements"],
        "templates": j("program-templates.json")["templates"],
        "muscle": swift("GymTwins/Features/Learn/LearnNames.swift"),
        "equipment": swift("GymTwins/Features/Gyms/Shared/GymEquipment+Text.swift"),
        "signoff": signoff,
    }


def equipment_text(d, ex_id):
    opts = d["needs"].get(ex_id, [])
    if not opts:
        return "No equipment, just your body weight."
    return "You need " + ", or ".join(words(d["equipment"][p].lower() for p in o) for o in opts) + "."


def tile(href, img, label, extra=""):
    return (f'<li><a class="ex-tile card" href="{href}"><img src="{img}" alt="" width="96" height="96" loading="lazy">'
            f'<span>{e(label)}</span>{extra}</a></li>')


def exercise_page(d, x, by_region, used_in):
    i, n = x["id"], x["name"]
    g = d["guides"][i]
    mus = d["muscle"]
    prim = [mus[m].lower() for m in g["primaryMuscles"]]
    sec = [mus[m].lower() for m in g["secondaryMuscles"]]
    region = REGION[x["primaryRegion"]]
    answer = f"The {n.lower()} mainly works your {words(prim)}" + (f", with help from your {words(sec)}" if sec else "") + "."
    answer += f" {g['steps'][0]} {g['steps'][-1]}" if len(g["steps"]) > 1 else f" {g['steps'][0]}"
    title = f"How to Do {article(n).capitalize()} {n}: Form, Steps and Muscles"
    if len(title) > 65:
        title = f"How to Do {article(n).capitalize()} {n}: Form Guide"
    if len(title) > 65:
        title = f"{n}: Form Guide"
    desc = (f"How to do {article(n)} {n.lower()} with good form, in {len(g['steps'])} steps. Works your {words(prim)}. "
            "Form tips and the equipment you need.")
    if len(desc) > 160:
        desc = f"How to do {article(n)} {n.lower()} with good form: {len(g['steps'])} steps, form tips, muscles worked and equipment."
    url = f"{SITE}exercises/{i}/"
    opts = d["needs"].get(i, [])
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": f"How to do {article(n)} {n.lower()}",
             "image": f"{SITE}exercises/img/{i}.png", "url": url,
             "step": [{"@type": "HowToStep", "position": k + 1, "text": s} for k, s in enumerate(g["steps"])]}
    if opts:
        howto["tool"] = [{"@type": "HowToTool", "name": d["equipment"][p]} for p in opts[0]]
    crumbs = breadcrumbs([("Home", SITE), ("Exercises", f"{SITE}exercises/"), (region, f"{SITE}exercises/#{x['primaryRegion']}"), (n, None)])
    gear = ", ".join(d["equipment"][p] for p in opts[0]) if opts else "Bodyweight"
    chips = hubs.chip_links(d, "en", mus, g, 2)
    plan = None
    if used_in.get(i):
        tp = used_in[i][0]
        row = next(y for day in tp["days"] for y in day["exercises"] if y["exerciseId"] == i)
        plan = (tp["name"], row["sets"], row["repsLow"], row["repsHigh"], rest(row["restSeconds"]))
    muscle_answer = f"The {n.lower()} mainly works your {words(prim)}" + (f", with help from your {words(sec)}" if sec else "") + "."
    faq = hubs.faq("en", i18n.T("en"), n.lower(), muscle_answer, equipment_text(d, i), plan)
    muscles = "".join(f'<dt>{e(mus[m])} <span>main</span></dt><dd>{e(d["muscle_line"][m])}</dd>' for m in g["primaryMuscles"])
    muscles += "".join(f'<dt>{e(mus[m])}</dt><dd>{e(d["muscle_line"][m])}</dd>' for m in g["secondaryMuscles"])
    related = [y for y in by_region[x["primaryRegion"]] if y["id"] != i][:6]
    plans = ""
    if used_in.get(i):
        links = ", ".join(f'<a href="../../programs/{slug(t["name"])}/">{e(t["name"])}</a>' for t in used_in[i])
        plans = f'<section class="ex-block card"><h2>Plans with this exercise</h2><p>{links}</p></section>'
    body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a> › <a href="../">Exercises</a> › <a href="../#{x["primaryRegion"]}">{region}</a></nav>
        <header class="ex-head">
          <div class="ex-art card"><img src="../img/{i}.webp" alt="{e(n)}, drawn in the Gym Twins style" width="256" height="256"></div>
          <div>
            <span class="section-kicker">{region} · {e(gear)}</span>
            <h1>How to do {article(n)} {e(n.lower())}</h1>
            <p class="ex-answer">{e(answer)}</p>
            <ul class="ex-tags" aria-label="Muscles worked">{chips}</ul>
          </div>
        </header>
        <section class="ex-block card"><h2>Step by step</h2><ol class="ex-steps">{"".join(f"<li>{e(s)}</li>" for s in g["steps"])}</ol></section>
        <section class="ex-block card"><h2>Form tips</h2><ul class="ex-tips">{"".join(f"<li>{e(s)}</li>" for s in g["tips"])}</ul></section>
        <section class="ex-block card"><h2>Muscles worked</h2><dl class="ex-muscles">{muscles}</dl></section>
        <section class="ex-block card"><h2>Equipment</h2><p>{e(equipment_text(d, i))}</p>{one_rm_line(x, "en", 2)}</section>
        {plans}
        <aside class="ex-cta card"><div><h2>Log your {e(n.lower())} in Gym Twins</h2><p>Track sets, reps and weight, keep a daily gym streak, and watch your pixel twin grow. This guide is in the app too, and works offline.</p></div>{store_badge(2, "en", "ex")}</aside>
        <section class="ex-related"><h2>More {region.lower()} exercises</h2><ul class="ex-grid">{"".join(tile(f"../{y['id']}/", f"../img/{y['id']}.webp", y["name"]) for y in related)}</ul></section>
        {hubs.faq_html("en", faq)}
        {NOTE}
      </div>
    </article>
'''
    return head(title, desc, f"exercises/{i}/", 2, [howto, crumbs, hubs.faq_ld(faq)], image=f"Assets/og/ex-{i}.jpg") + navbar(2, "exercises") + body + footer(2)


def exercises_hub(d, by_region):
    n = len(d["catalog"])
    secs = "".join(
        f'<section class="ex-related" id="{r}"><h2>{REGION[r]} exercises</h2><ul class="ex-grid">'
        + "".join(tile(f"{y['id']}/", f"img/{y['id']}.webp", y["name"]) for y in by_region[r]) + "</ul></section>"
        for r in REGION if r in by_region)
    jump = " · ".join(f'<a href="#{r}">{REGION[r]}</a>' for r in REGION if r in by_region)
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Exercise library", "url": f"{SITE}exercises/",
           "hasPart": [{"@type": "HowTo", "name": f"How to do {article(x['name'])} {x['name'].lower()}", "url": f"{SITE}exercises/{x['id']}/"} for x in d["catalog"]]},
          breadcrumbs([("Home", SITE), ("Exercises", None)])]
    body = f'''    <section class="page-hero"><div class="container"><h1>Exercise <span class="highlight">library</span></h1>
      <p>{n} gym and home exercises, each with a step-by-step form guide, form tips and the muscles it works.</p>
      <p class="ex-jump">{jump}</p></div></section>
    <div class="container ex-wrap">{secs}
      {hubs.hub_links(d, "en", d["muscle"], d["muscle"], 1)}
      <aside class="ex-cta card"><div><h2>Put them in a plan</h2><p>See the <a href="../programs/">workout plans</a> built from these exercises, or log any of them in Gym Twins and keep your gym streak going.</p></div>{store_badge(1, "en", "hub-ex")}</aside>
      {NOTE}
    </div>
'''
    return (head(f"Exercise Library: {n} Exercises with Form Guides | Gym Twins",
                 f"Step-by-step form guides for {n} gym and home exercises: chest, back, shoulders, arms, legs and core, with muscles worked and form tips.",
                 "exercises/", 1, ld, og_type="website", image="Assets/og/exercises.jpg") + navbar(1, "exercises") + body + footer(1))


def plan_gear(d, t):
    need = []
    for day in t["days"]:
        for ex in day["exercises"]:
            for p in (d["needs"].get(ex["exerciseId"]) or [[]])[0]:
                if d["equipment"][p] not in need:
                    need.append(d["equipment"][p])
    return need


def program_page(d, t, names):
    s, n, days = slug(t["name"]), t["name"], t["days"]
    gear = plan_gear(d, t)
    lv = LEVEL_PHRASE[t["level"]]
    answer = (f"{n} is {article(lv)} {lv} plan with {len(days)} workout days of about {t['minutes']} minutes each. "
              + " ".join(f"Day {k + 1}, {day['title']}: {words(names[x['exerciseId']] for x in day['exercises'])}." for k, day in enumerate(days)))
    title = f"{n} Workout Plan: {len(days)} Days, Sets and Reps"
    desc = f"A {len(days)}-day {n.lower()} workout plan ({LEVEL[t['level']].lower()}, about {t['minutes']} minutes a session) with sets, reps, rest times and exercise swaps."
    rows = []
    for k, day in enumerate(days):
        items = []
        for x in day["exercises"]:
            i = x["exerciseId"]
            swap = ", ".join(f'<a href="../../exercises/{a}/">{e(names[a])}</a>' for a in x["alternates"])
            items.append(f'''<li class="pl-ex"><img src="../../exercises/img/{i}.webp" alt="" width="64" height="64" loading="lazy">
              <div><a class="pl-name" href="../../exercises/{i}/">{e(names[i])}</a>
              <span class="pl-dose">{x["sets"]} sets × {x["repsLow"]}-{x["repsHigh"]} reps · rest {rest(x["restSeconds"])}</span>
              {f'<span class="pl-swap">Swap: {swap}</span>' if swap else ""}</div></li>''')
        regions = ", ".join(REGION[r] for r in day["regions"])
        rows.append(f'<section class="ex-block card" id="day-{k + 1}"><h2>Day {k + 1}: {e(day["title"])}</h2><p class="pl-regions">{e(regions)}</p><ol class="pl-list">{"".join(items)}</ol></section>')
    gear_html = f"You need {words(g.lower() for g in gear)}." if gear else "No equipment, just your body weight."
    ld = [{"@context": "https://schema.org", "@type": "ExercisePlan", "name": f"{n} workout plan", "url": f"{SITE}programs/{s}/",
           "exerciseType": "Strength training", "activityDuration": f"PT{t['minutes']}M", "activityFrequency": f"{len(days)} days per week",
           "workload": answer},
          breadcrumbs([("Home", SITE), ("Programs", f"{SITE}programs/"), (n, None)])]
    body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a> › <a href="../">Programs</a></nav>
        <header class="pl-head">
          <span class="section-kicker">{LEVEL[t["level"]]} · {len(days)} days · about {t["minutes"]} min</span>
          <h1>{e(n)} workout plan</h1>
          <p class="ex-answer">{e(answer)}</p>
        </header>
        {"".join(rows)}
        <section class="ex-block card"><h2>Equipment</h2><p>{e(gear_html)} Each exercise lists a swap if your gym doesn't have the main one.</p></section>
        <aside class="ex-cta card"><div><h2>Run this plan in Gym Twins</h2><p>{e(n)} is built into the app. Pick your training days, start a day as a live workout with a rest timer, and keep your gym streak going.</p></div>{store_badge(2, "en", "program")}</aside>
        {NOTE}
      </div>
    </article>
'''
    return head(title, desc, f"programs/{s}/", 2, ld, image=f"Assets/og/program-{t['id']}.png") + navbar(2, "programs") + body + footer(2)


def programs_hub(d):
    cards = "".join(
        f'<li><a class="pl-card card" href="{slug(t["name"])}/"><span class="section-kicker">{LEVEL[t["level"]]}</span>'
        f'<strong>{e(t["name"])}</strong><span>{len(t["days"])} days · about {t["minutes"]} min</span></a></li>' for t in d["templates"])
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Workout plans", "url": f"{SITE}programs/"},
          breadcrumbs([("Home", SITE), ("Programs", None)])]
    body = f'''    <section class="page-hero"><div class="container"><h1>Workout <span class="highlight">plans</span></h1>
      <p>{len(d["templates"])} free workout plans with sets, reps and rest times: full body, dumbbell only, bodyweight, push pull legs and more.</p></div></section>
    <div class="container ex-wrap">
      <ul class="pl-grid">{cards}</ul>
      <aside class="ex-cta card"><div><h2>Every plan is in the app</h2><p>Gym Twins fits each plan to the equipment your gym has, and turns your training days into a daily streak.</p></div>{store_badge(1, "en", "hub-pl")}</aside>
      {NOTE}
    </div>
'''
    return (head("Free Workout Plans: Full Body, PPL, Upper Lower | Gym Twins",
                 f"{len(d['templates'])} free workout plans with sets, reps and rest: full body, machines, dumbbell only, bodyweight, push pull legs and upper lower.",
                 "programs/", 1, ld, og_type="website", image="Assets/og/programs.jpg") + navbar(1, "programs") + body + footer(1))


def generate(app, root):
    d = load(app)
    names = {x["id"]: x["name"] for x in d["catalog"]}
    by_region, used_in = {}, {}
    for x in d["catalog"]:
        by_region.setdefault(x["primaryRegion"], []).append(x)
    for t in d["templates"]:
        for day in t["days"]:
            for x in day["exercises"]:
                if t not in used_in.setdefault(x["exerciseId"], []):
                    used_in[x["exerciseId"]].append(t)
    for sub in ("exercises", "programs"):
        if (root / sub).exists():
            shutil.rmtree(root / sub)
    (root / "exercises" / "img").mkdir(parents=True)
    for x in d["catalog"]:
        i = x["id"]
        png = root / "exercises" / "img" / f"{i}.png"
        shutil.copyfile(d["res"] / "ExerciseArt.xcassets" / f"exercise_{i}.imageset" / f"exercise_{i}.png", png)
        from PIL import Image  # only the build needs Pillow; CI's checks import this module without it
        Image.open(png).save(png.with_suffix(".webp"), "WEBP", lossless=True, method=6)  # pages show the WebP; og:image stays PNG
        (root / "exercises" / i).mkdir()
        (root / "exercises" / i / "index.html").write_text(exercise_page(d, x, by_region, used_in), encoding="utf-8")
    (root / "exercises" / "index.html").write_text(exercises_hub(d, by_region), encoding="utf-8")
    for t in d["templates"]:
        (root / "programs" / slug(t["name"])).mkdir(parents=True)
        (root / "programs" / slug(t["name"]) / "index.html").write_text(program_page(d, t, names), encoding="utf-8")
    (root / "programs" / "index.html").write_text(programs_hub(d), encoding="utf-8")
    n_hubs = hubs.generate(d, root, "en", {x["id"]: x["name"] for x in d["catalog"]}, d["muscle"], d["muscle"], d["muscle_line"])
    import og
    og.generate(root, d)
    (root / "exercises" / "source.json").write_text(json.dumps({"guidesSha256": d["signoff"]["guidesSha256"], "signedOff": d["signoff"]["reviewedOn"]}, indent=2) + "\n", encoding="utf-8")
    return len(d["catalog"]) + len(d["templates"]) + 2



# ---------------------------------------------------------------------------------------------------------------------
# Other languages (owner decision 2026-11-29). The content is the app's own translation (GymTwins/Resources/*.<lang>.json);
# muscle, equipment, region and level names are the app's String Catalog strings; the sentences around them are the
# ex.* and pl.* templates of i18n/<lang>/exercise.json, written per language (no a/an, no English list grammar).
# ---------------------------------------------------------------------------------------------------------------------
import i18n
from layout import ui, link

LEVEL_EN = {"beginner": "Beginner", "intermediate": "Intermediate", "allLevels": "All levels"}
REGION_EN = REGION


def app_strings(app):
    x = json.loads((app / "GymTwins" / "Resources" / "Localizable.xcstrings").read_text(encoding="utf-8"))["strings"]

    def look(english, lang):
        v = x.get(english, {}).get("localizations", {}).get(lang, {}).get("stringUnit", {}).get("value")
        if not v:
            raise SystemExit(f"{lang}: the app's String Catalog has no translation of {english!r}")
        return v
    return look


def overlays(app, lang):
    r = app / "GymTwins" / "Resources"
    j = lambda n: json.loads((r / f"{n}.{lang}.json").read_text(encoding="utf-8"))["entries"]
    return {"names": {k: v["name"] for k, v in j("exercise-catalog").items()}, "guides": j("exercise-guides"),
            "lines": {k: v["line"] for k, v in j("exercise-regions").items() if "line" in v}, "templates": j("program-templates")}


def program_key(t):
    return f"programs/{slug(t['name'])}/"


def register_routes(app, lang, slugs):
    """Routes of the exercise and program pages in lang: hub slug + the app's localized name (or slugs.json for ja/ko)."""
    d = load(app)
    o = overlays(app, lang)
    hub_ex, hub_pl = slugs["exercises/"], slugs["programs/"]
    i18n.register("exercises/", lang, i18n.DIR[lang] + hub_ex)
    i18n.register("programs/", lang, i18n.DIR[lang] + hub_pl)
    seen = {}
    for x in d["catalog"]:
        key = f"exercises/{x['id']}/"
        s = slugs.get(key) or i18n.slugify(o["names"][x["id"]], lang) + "/"
        if s in seen:
            raise SystemExit(f"{lang}: {x['id']} and {seen[s]} both get the slug {s!r}; set one in slugs.json")
        seen[s] = x["id"]
        i18n.register(key, lang, i18n.DIR[lang] + hub_ex + s)
    for t in d["templates"]:
        key = program_key(t)
        s = slugs.get(key) or i18n.slugify(o["templates"][t["id"]]["name"], lang) + "/"
        i18n.register(key, lang, i18n.DIR[lang] + hub_pl + s)
    tr = i18n.T(lang)
    look = app_strings(app)
    for m in hubs.muscles(d):
        key = hubs.muscle_key(d, m)
        s = slugs.get(key) or i18n.slugify(hubs.cap(tr("mh.h1", muscle=i18n.mid_label(look(d["muscle"][m], lang), lang))), lang) + "/"
        if s in seen:
            raise SystemExit(f"{lang}: the {m} page and {seen[s]} both get the slug {s!r}; set one in slugs.json")
        seen[s] = m
        i18n.register(key, lang, i18n.DIR[lang] + hub_ex + s)
    for q in hubs.EQUIPMENT:
        key = hubs.equipment_key(d, q)
        s = slugs.get(key) or i18n.slugify(hubs.cap(tr("eh.h1", equipment=i18n.mid_label(look(d["muscle"][q], lang), lang))), lang) + "/"
        if s in seen:
            raise SystemExit(f"{lang}: the {q} page and {seen[s]} both get the slug {s!r}; set one in slugs.json")
        seen[s] = q
        i18n.register(key, lang, i18n.DIR[lang] + hub_ex + s)


def generate_lang(app, root, lang):
    d = load(app)
    o = overlays(app, lang)
    look = app_strings(app)
    t = i18n.T(lang)
    names = o["names"]
    mus = {m: look(en, lang) for m, en in d["muscle"].items()}
    gear_name = {p: look(en, lang) for p, en in d["equipment"].items()}
    region = {r: look(en, lang) for r, en in REGION_EN.items()}
    level = {k: look(en, lang) for k, en in LEVEL_EN.items()}
    words_ = lambda xs, w="and": i18n.join_words(list(xs), lang, w)
    sep = "、" if lang == "ja" else ", "  # a plain list (equipment, regions, links)
    mid = lambda s: i18n.mid(s, lang)
    note = f'<p class="ex-note">{e(t("ex.note"))}</p>'
    home = ui(lang, "ui.home", "Home")
    by_region, used_in = {}, {}
    for x in d["catalog"]:
        by_region.setdefault(x["primaryRegion"], []).append(x)
    for tp in d["templates"]:
        for day in tp["days"]:
            for x in day["exercises"]:
                if tp not in used_in.setdefault(x["exerciseId"], []):
                    used_in[x["exerciseId"]].append(tp)
    tname = lambda tp: o["templates"][tp["id"]]["name"]
    img = lambda i: f"/exercises/img/{i}.webp"

    def equipment_text(ex_id):
        opts = d["needs"].get(ex_id, [])
        if not opts:
            return t("ex.noEquipment")
        return t("ex.needs", items=t("list.optionSep").join(words_(i18n.mid_label(gear_name[p], lang) for p in opt) for opt in opts))

    def tile(en_path, i, label):
        return (f'<li><a class="ex-tile card" href="{i18n.href(en_path, lang)}"><img src="{img(i)}" alt="" width="96" height="96" loading="lazy">'
                f'<span>{e(label)}</span></a></li>')

    def rest(sec):
        return f"{sec // 60}:{sec % 60:02d}" if sec >= 60 else t("pl.seconds", s=sec)

    def fit(*options, limit):
        for s in options:
            if len(s) <= limit:
                return s
        return options[-1]

    out = 0
    for x in d["catalog"]:
        i, n = x["id"], names[x["id"]]
        en_path = f"exercises/{i}/"
        g, gl = d["guides"][i], o["guides"][i]
        prim = [i18n.mid_label(mus[m], lang) for m in g["primaryMuscles"]]
        sec = [i18n.mid_label(mus[m], lang) for m in g["secondaryMuscles"]]
        answer = t("ex.answerWith", name=n, primary=words_(prim), secondary=words_(sec)) if sec else t("ex.answer", name=n, primary=words_(prim))
        steps = gl["steps"]
        answer += f" {steps[0]} {steps[-1]}" if len(steps) > 1 else f" {steps[0]}"
        title = fit(t("ex.title", name=n), t("ex.titleShort", name=n), n, limit=65)
        desc = fit(t("ex.desc", name=n, steps=len(steps), primary=words_(prim)), t("ex.descShort", name=n, steps=len(steps)), limit=160)
        opts = d["needs"].get(i, [])
        h1 = t("ex.h1", name=n)
        howto = {"@context": "https://schema.org", "@type": "HowTo", "name": h1, "inLanguage": lang,
                 "image": f"{SITE}exercises/img/{i}.png", "url": i18n.url(en_path, lang),
                 "step": [{"@type": "HowToStep", "position": k + 1, "text": s} for k, s in enumerate(steps)]}
        if opts:
            howto["tool"] = [{"@type": "HowToTool", "name": gear_name[p]} for p in opts[0]]
        r = x["primaryRegion"]
        crumbs = breadcrumbs([(home, i18n.home_url(lang)), (t("ex.hub.crumb"), i18n.url("exercises/", lang)),
                              (region[r], i18n.url("exercises/", lang) + f"#{r}"), (n, None)])
        gear = sep.join(gear_name[p] for p in opts[0]) if opts else t("ex.bodyweight")
        chips = hubs.chip_links(d, lang, mus, g, 2)
        plan = None
        if used_in.get(i):
            tp0 = used_in[i][0]
            row = next(y for day in tp0["days"] for y in day["exercises"] if y["exerciseId"] == i)
            plan = (tname(tp0), row["sets"], row["repsLow"], row["repsHigh"], rest(row["restSeconds"]))
        muscle_answer = t("ex.answerWith", name=n, primary=words_(prim), secondary=words_(sec)) if sec else t("ex.answer", name=n, primary=words_(prim))
        faq = hubs.faq(lang, t, n, muscle_answer, equipment_text(i), plan)
        muscles = "".join(f'<dt>{e(mus[m])} <span>{e(t("ex.main"))}</span></dt><dd>{e(o["lines"][m])}</dd>' for m in g["primaryMuscles"])
        muscles += "".join(f'<dt>{e(mus[m])}</dt><dd>{e(o["lines"][m])}</dd>' for m in g["secondaryMuscles"])
        related = [y for y in by_region[r] if y["id"] != i][:6]
        plans = ""
        if used_in.get(i):
            links = sep.join(f'<a href="{i18n.href(program_key(tp), lang)}">{e(tname(tp))}</a>' for tp in used_in[i])
            plans = f'<section class="ex-block card"><h2>{e(t("ex.plans"))}</h2><p>{links}</p></section>'
        body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="{ui(lang, "ui.breadcrumb", "Breadcrumb")}"><a href="{i18n.href("", lang)}">{home}</a> › <a href="{i18n.href("exercises/", lang)}">{e(t("ex.hub.crumb"))}</a> › <a href="{i18n.href("exercises/", lang, r)}">{e(region[r])}</a></nav>
        <header class="ex-head">
          <div class="ex-art card"><img src="{img(i)}" alt="{e(t("ex.imgAlt", name=n))}" width="256" height="256"></div>
          <div>
            <span class="section-kicker">{e(region[r])} · {e(gear)}</span>
            <h1>{e(h1)}</h1>
            <p class="ex-answer">{e(answer)}</p>
            <ul class="ex-tags" aria-label="{e(t("ex.muscles"))}">{chips}</ul>
          </div>
        </header>
        <section class="ex-block card"><h2>{e(t("ex.steps"))}</h2><ol class="ex-steps">{"".join(f"<li>{e(s)}</li>" for s in steps)}</ol></section>
        <section class="ex-block card"><h2>{e(t("ex.tips"))}</h2><ul class="ex-tips">{"".join(f"<li>{e(s)}</li>" for s in gl["tips"])}</ul></section>
        <section class="ex-block card"><h2>{e(t("ex.muscles"))}</h2><dl class="ex-muscles">{muscles}</dl></section>
        <section class="ex-block card"><h2>{e(t("ex.equipment"))}</h2><p>{e(equipment_text(i))}</p>{one_rm_line(x, lang, 2)}</section>
        {plans}
        <aside class="ex-cta card"><div><h2>{e(t("ex.cta.title", name=n))}</h2><p>{e(t("ex.cta.body"))}</p></div>{store_badge(2, lang, "ex")}</aside>
        <section class="ex-related"><h2>{e(t("ex.more", region=mid(region[r])))}</h2><ul class="ex-grid">{"".join(tile(f"exercises/{y['id']}/", y["id"], names[y["id"]]) for y in related)}</ul></section>
        {hubs.faq_html(lang, faq)}
        {note}
      </div>
    </article>
'''
        dest = i18n.out_dir(root, en_path, lang)
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(head(title, desc, en_path, 2, [howto, crumbs, hubs.faq_ld(faq)], image=f"Assets/og/ex-{i}.jpg", lang=lang)
                                         + navbar(2, "exercises", lang) + body + footer(2, lang, en_path), encoding="utf-8")
        out += 1

    # the exercise hub
    count = len(d["catalog"])
    secs = "".join(
        f'<section class="ex-related" id="{r}"><h2>{e(t("ex.hub.section", region=region[r]))}</h2><ul class="ex-grid">'
        + "".join(tile(f"exercises/{y['id']}/", y["id"], names[y["id"]]) for y in by_region[r]) + "</ul></section>"
        for r in REGION if r in by_region)
    jump = " · ".join(f'<a href="#{r}">{e(region[r])}</a>' for r in REGION if r in by_region)
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": t("ex.hub.collection"), "url": i18n.url("exercises/", lang), "inLanguage": lang,
           "hasPart": [{"@type": "HowTo", "name": t("ex.h1", name=names[x["id"]]), "url": i18n.url(f"exercises/{x['id']}/", lang)} for x in d["catalog"]]},
          breadcrumbs([(home, i18n.home_url(lang)), (t("ex.hub.crumb"), None)])]
    body = f'''    <section class="page-hero"><div class="container"><h1>{t("ex.hub.h1")}</h1>
      <p>{e(t("ex.hub.lead", n=count))}</p>
      <p class="ex-jump">{jump}</p></div></section>
    <div class="container ex-wrap">{secs}
      {hubs.hub_links(d, lang, mus, mus, 1)}
      <aside class="ex-cta card"><div><h2>{e(t("ex.hub.cta.title"))}</h2><p>{i18n.localize_links(t("ex.hub.cta.body"), "exercises/", lang)}</p></div>{store_badge(1, lang, "hub-ex")}</aside>
      {note}
    </div>
'''
    dest = i18n.out_dir(root, "exercises/", lang)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "index.html").write_text(head(t("ex.hub.title", n=count), t("ex.hub.desc", n=count), "exercises/", 1, ld, og_type="website", image="Assets/og/exercises.jpg", lang=lang)
                                     + navbar(1, "exercises", lang) + body + footer(1, lang, "exercises/"), encoding="utf-8")
    out += 1

    # programs

    for tp in d["templates"]:
        en_path = program_key(tp)
        n, days = tname(tp), tp["days"]
        day_titles = o["templates"][tp["id"]]["days"]
        lv = level[tp["level"]]
        gear = []
        for day in days:
            for ex in day["exercises"]:
                for p in (d["needs"].get(ex["exerciseId"]) or [[]])[0]:
                    if gear_name[p] not in gear:
                        gear.append(gear_name[p])
        answer = t("pl.answer", name=n, level=mid(lv), days=len(days), minutes=tp["minutes"]) + " " + " ".join(
            t("pl.dayLine", k=k + 1, title=day_titles[k], exercises=words_(names[x["exerciseId"]] for x in day["exercises"])) for k, day in enumerate(days))
        title = fit(t("pl.title", name=n, days=len(days)), t("pl.titleShort", name=n), limit=65)
        desc = t("pl.desc", name=n, days=len(days), level=mid(lv), minutes=tp["minutes"])
        rows = []
        for k, day in enumerate(days):
            items = []
            for x in day["exercises"]:
                i = x["exerciseId"]
                swap = sep.join(f'<a href="{i18n.href(f"exercises/{a}/", lang)}">{e(names[a])}</a>' for a in x["alternates"])
                dose = t("pl.dose", sets=x["sets"], low=x["repsLow"], high=x["repsHigh"], rest=rest(x["restSeconds"]))
                items.append(f'''<li class="pl-ex"><img src="{img(i)}" alt="" width="64" height="64" loading="lazy">
              <div><a class="pl-name" href="{i18n.href(f"exercises/{i}/", lang)}">{e(names[i])}</a>
              <span class="pl-dose">{e(dose)}</span>
              {f'<span class="pl-swap">{e(t("pl.swap"))} {swap}</span>' if swap else ""}</div></li>''')
            regions = sep.join(region[r] for r in day["regions"])
            rows.append(f'<section class="ex-block card" id="day-{k + 1}"><h2>{e(t("pl.dayHead", k=k + 1, title=day_titles[k]))}</h2><p class="pl-regions">{e(regions)}</p><ol class="pl-list">{"".join(items)}</ol></section>')
        gear_html = t("ex.needs", items=words_(mid(g) for g in gear)) if gear else t("ex.noEquipment")
        ld = [{"@context": "https://schema.org", "@type": "ExercisePlan", "name": t("pl.h1", name=n), "url": i18n.url(en_path, lang), "inLanguage": lang,
               "exerciseType": t("pl.exerciseType"), "activityDuration": f"PT{tp['minutes']}M", "activityFrequency": t("pl.frequency", days=len(days)),
               "workload": answer},
              breadcrumbs([(home, i18n.home_url(lang)), (t("pl.hub.crumb"), i18n.url("programs/", lang)), (n, None)])]
        body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="{ui(lang, "ui.breadcrumb", "Breadcrumb")}"><a href="{i18n.href("", lang)}">{home}</a> › <a href="{i18n.href("programs/", lang)}">{e(t("pl.hub.crumb"))}</a></nav>
        <header class="pl-head">
          <span class="section-kicker">{e(t("pl.kicker", level=lv, days=len(days), minutes=tp["minutes"]))}</span>
          <h1>{e(t("pl.h1", name=n))}</h1>
          <p class="ex-answer">{e(answer)}</p>
        </header>
        {"".join(rows)}
        <section class="ex-block card"><h2>{e(t("ex.equipment"))}</h2><p>{e(gear_html)} {e(t("pl.swapNote"))}</p></section>
        <aside class="ex-cta card"><div><h2>{e(t("pl.cta.title"))}</h2><p>{e(t("pl.cta.body", name=n))}</p></div>{store_badge(2, lang, "program")}</aside>
        {note}
      </div>
    </article>
'''
        dest = i18n.out_dir(root, en_path, lang)
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(head(title, desc, en_path, 2, ld, image=f"Assets/og/program-{tp['id']}.png", lang=lang) + navbar(2, "programs", lang) + body + footer(2, lang, en_path), encoding="utf-8")
        out += 1

    cards = "".join(
        f'<li><a class="pl-card card" href="{i18n.href(program_key(tp), lang)}"><span class="section-kicker">{e(level[tp["level"]])}</span>'
        f'<strong>{e(tname(tp))}</strong><span>{e(t("pl.hub.meta", days=len(tp["days"]), minutes=tp["minutes"]))}</span></a></li>' for tp in d["templates"])
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": t("pl.hub.collection"), "url": i18n.url("programs/", lang), "inLanguage": lang},
          breadcrumbs([(home, i18n.home_url(lang)), (t("pl.hub.crumb"), None)])]
    body = f'''    <section class="page-hero"><div class="container"><h1>{t("pl.hub.h1")}</h1>
      <p>{e(t("pl.hub.lead", n=len(d["templates"])))}</p></div></section>
    <div class="container ex-wrap">
      <ul class="pl-grid">{cards}</ul>
      <aside class="ex-cta card"><div><h2>{e(t("pl.hub.cta.title"))}</h2><p>{e(t("pl.hub.cta.body"))}</p></div>{store_badge(1, lang, "hub-pl")}</aside>
      {note}
    </div>
'''
    dest = i18n.out_dir(root, "programs/", lang)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "index.html").write_text(head(t("pl.hub.title"), t("pl.hub.desc", n=len(d["templates"])), "programs/", 1, ld, og_type="website", image="Assets/og/programs.jpg", lang=lang)
                                     + navbar(1, "programs", lang) + body + footer(1, lang, "programs/"), encoding="utf-8")
    return out + 1 + hubs.generate(d, root, lang, names, mus, mus, o["lines"])
