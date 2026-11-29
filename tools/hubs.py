"""Muscle and equipment pages of the exercise library, and the exercise FAQ, in every language (competitor review
2026-11-29: Hevy and JEFIT link exercises through muscle and equipment hubs).

The text comes from the ex.faq.*, mh.* and eh.* templates of i18n/<lang>/exercise.json (English too), the names from the
app (English Swift names, the String Catalog elsewhere), and the lists from the app's exercise guides.
"""
import i18n
from layout import e, head, navbar, footer, store_badge, breadcrumbs, ui, link, SITE

EQUIPMENT = ["bodyweight", "dumbbell", "barbell", "cable", "machine", "kettlebell"]


def cap(s):
    return s[:1].upper() + s[1:]


def muscle_key(d, m):
    from exercises import slug
    return f"exercises/{slug(d['muscle'][m])}-exercises/"


def equipment_key(d, q):
    from exercises import slug
    return f"exercises/{slug(d['muscle'][q])}-exercises/"


def keys(d):
    """English paths of every hub page."""
    return [muscle_key(d, m) for m in muscles(d)] + [equipment_key(d, q) for q in EQUIPMENT]


def muscles(d):
    seen = []
    for g in d["guides"].values():
        for m in g["primaryMuscles"] + g["secondaryMuscles"]:
            if m not in seen:
                seen.append(m)
    order = list(d["muscle_line"])
    return sorted(seen, key=lambda m: order.index(m) if m in order else 99)


def faq(lang, t, name, answer_muscles, equipment_answer, plan):
    """[(question, answer)] for an exercise page; plan = (plan name, sets, low, high, rest text) or None."""
    out = [(t("ex.faq.musclesQ", name=name), answer_muscles), (t("ex.faq.equipmentQ", name=name), equipment_answer)]
    if plan:
        p, sets, low, high, rest = plan
        out.append((t("ex.faq.setsQ", name=name), t("ex.faq.setsA", plan=p, sets=sets, low=low, high=high, rest=rest)))
    return out


def faq_html(lang, items):
    return (f'<section class="faq guide-faq"><h2>{ui(lang, "ui.questions", "Questions")}</h2>'
            + "".join(f'<details class="card"><summary>{e(q)}</summary><div class="faq-answer"><p>{e(a)}</p></div></details>' for q, a in items)
            + "</section>")


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def generate(d, root, lang, names, mus, gear, lines):
    """Write the muscle and equipment pages of lang. names/mus/gear: display names in lang; lines: what a muscle does."""
    t = i18n.T(lang)
    mid = lambda s: i18n.mid(s, lang)
    label = lambda s: i18n.mid_label(s, lang)
    words_ = lambda xs: i18n.join_words(list(xs), lang)
    up = 2
    img = (lambda i: f"../img/{i}.webp") if lang == "en" else (lambda i: f"/exercises/img/{i}.webp")
    href = (lambda key: link(lang, up, key))
    home = ui(lang, "ui.home", "Home")
    hub_name = t("ex.hub.crumb")

    def fit(limit, *options):
        for s in options:
            if len(s) <= limit:
                return s
        return options[-1]

    def tiles(ids):
        return "".join(f'<li><a class="ex-tile card" href="{href(f"exercises/{i}/")}"><img src="{img(i)}" alt="" width="96" height="96" loading="lazy"><span>{e(names[i])}</span></a></li>' for i in ids)

    def page(key, title, desc, h1, lead, sections, image):
        own = i18n.url(key, lang) if lang != "en" else SITE + key
        hub_url = i18n.url("exercises/", lang) if lang != "en" else SITE + "exercises/"
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": h1, "url": own, "inLanguage": lang},
              breadcrumbs([(home, i18n.home_url(lang)), (hub_name, hub_url), (h1, None)])]
        body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="{ui(lang, "ui.breadcrumb", "Breadcrumb")}"><a href="{href("")}">{home}</a> › <a href="{href("exercises/")}">{e(hub_name)}</a></nav>
        <header class="pl-head">
          <h1>{e(h1)}</h1>
          <p class="ex-answer">{e(lead)}</p>
        </header>
        {sections}
        <aside class="ex-cta card"><div><h2>{e(t("ex.hub.cta.title"))}</h2><p>{i18n.localize_links(t("ex.hub.cta.body"), "exercises/", lang) if lang != "en" else t("ex.hub.cta.body").replace('href="../programs/"', 'href="../../programs/"')}</p></div>{store_badge(up, lang, "hub-muscle")}</aside>
      </div>
    </article>
'''
        dest = i18n.out_dir(root, key, lang) if lang != "en" else root / key
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(head(title, desc, key, up, ld, og_type="website", image=image, lang=lang)
                                         + navbar(up, "exercises", lang) + body + footer(up, lang, key), encoding="utf-8")

    n_pages = 0
    for m in muscles(d):
        main = [x["id"] for x in d["catalog"] if m in d["guides"][x["id"]]["primaryMuscles"]]
        also = [x["id"] for x in d["catalog"] if m in d["guides"][x["id"]]["secondaryMuscles"]]
        name = label(mus[m])
        examples = words_(mid(names[i]) for i in main[:3])
        title = fit(65, cap(t("mh.title", muscle=name, n=len(main))), cap(t("mh.titleShort", muscle=name)))
        desc = fit(160, cap(t("mh.desc", muscle=name, n=len(main), examples=examples)), cap(t("mh.descShort", muscle=name, n=len(main))))
        lead = f'{lines[m]} {t("mh.lead", n=len(main), m=len(also))}'
        sections = f'<section class="ex-related"><h2>{e(cap(t("mh.main", muscle=name)))}</h2><ul class="ex-grid">{tiles(main)}</ul></section>'
        if also:
            sections += f'<section class="ex-related"><h2>{e(cap(t("mh.also", muscle=name)))}</h2><ul class="ex-grid">{tiles(also)}</ul></section>'
        page(muscle_key(d, m), title, desc, cap(t("mh.h1", muscle=name)), lead, sections, f"Assets/og/muscle-{m}.jpg")
        n_pages += 1
    for q in EQUIPMENT:
        ids = [x["id"] for x in d["catalog"] if q in x["equipment"]]
        name = label(gear[q])
        examples = words_(mid(names[i]) for i in ids[:3])
        title = fit(65, cap(t("eh.title", equipment=name, n=len(ids))), cap(t("eh.titleShort", equipment=name)))
        desc = fit(160, cap(t("eh.desc", equipment=name, n=len(ids), examples=examples)), cap(t("eh.descShort", equipment=name, n=len(ids))))
        sections = f'<section class="ex-related"><ul class="ex-grid">{tiles(ids)}</ul></section>'
        page(equipment_key(d, q), title, desc, cap(t("eh.h1", equipment=name)), cap(t("eh.lead", equipment=name, n=len(ids))), sections, f"Assets/og/equipment-{q}.jpg")
        n_pages += 1
    return n_pages


def hub_links(d, lang, mus, gear, depth):
    """The "by muscle" and "by equipment" link lists of the exercise library page."""
    t = i18n.T(lang)
    chip = lambda key, label: f'<li class="chip"><a href="{link(lang, depth, key)}">{e(label)}</a></li>'
    by_m = "".join(chip(muscle_key(d, m), mus[m]) for m in muscles(d))
    by_q = "".join(chip(equipment_key(d, q), gear[q]) for q in EQUIPMENT)
    return (f'<section class="ex-related"><h2>{e(t("ex.hub.byMuscle"))}</h2><ul class="ex-tags hub-chips">{by_m}</ul></section>'
            f'<section class="ex-related"><h2>{e(t("ex.hub.byEquipment"))}</h2><ul class="ex-tags hub-chips">{by_q}</ul></section>')


def chip_links(d, lang, mus, g, depth):
    """The muscle chips of an exercise page, each a link to its muscle page."""
    a = lambda m: f'<a href="{link(lang, depth, muscle_key(d, m))}">{e(mus[m])}</a>'
    return ("".join(f'<li class="chip chip--level">{a(m)}</li>' for m in g["primaryMuscles"])
            + "".join(f'<li class="chip">{a(m)}</li>' for m in g["secondaryMuscles"]))
