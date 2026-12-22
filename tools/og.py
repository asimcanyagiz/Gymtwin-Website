"""Share images (og:image) per page, 1200 x 630, no text so one image serves every language.

Exercise pages and the muscle and equipment pages show the exercise drawing; guides, articles, calculators, programs and
hubs show a pixel twin (first frame of its sheet, nearest-neighbour, whole-number scale). Written to Assets/og/.
"""
import pathlib
from layout import ROOT

W, H = 1200, 630
BG, BAR = (255, 241, 220), (255, 150, 0)


def _canvas():
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (W, H), BG)
    ImageDraw.Draw(im).rectangle([0, H - 18, W, H], fill=BAR)
    icon = Image.open(ROOT / "Assets" / "icon.png").convert("RGBA").resize((96, 96), Image.LANCZOS)
    im.paste(icon, (48, 40), icon)
    return im


def _center(im, art):
    x, y = (W - art.width) // 2, (H - 18 - art.height) // 2
    im.paste(art, (x, y), art)
    return im


def exercise(png, out):
    from PIL import Image
    art = Image.open(png).convert("RGBA")
    art = art.resize((480, 480), Image.LANCZOS)
    _center(_canvas(), art).save(out, "JPEG", quality=85, optimize=True, progressive=True)


def twin(sheet, out):
    from PIL import Image
    s = Image.open(ROOT / "Assets" / "sprites" / f"{sheet}.png").convert("RGBA")
    frame = s.crop((0, 0, 64, 64)).resize((512, 512), Image.NEAREST)
    _center(_canvas(), frame).save(out, "JPEG", quality=85, optimize=True, progressive=True)


def generate(root, d):
    import guides, articles, calculators, strength, hubs, compare
    out = root / "Assets" / "og"
    out.mkdir(parents=True, exist_ok=True)
    img = lambda i: root / "exercises" / "img" / f"{i}.png"
    n = 0
    for x in d["catalog"]:
        exercise(img(x["id"]), out / f"ex-{x['id']}.jpg"); n += 1
    for m in hubs.muscles(d):
        first = next(x["id"] for x in d["catalog"] if m in d["guides"][x["id"]]["primaryMuscles"] + d["guides"][x["id"]]["secondaryMuscles"])
        exercise(img(first), out / f"muscle-{m}.jpg"); n += 1
    for q in hubs.EQUIPMENT:
        first = next(x["id"] for x in d["catalog"] if q in x["equipment"])
        exercise(img(first), out / f"equipment-{q}.jpg"); n += 1
    for p in guides.PAGES + articles.ARTICLES + calculators.CALCS + strength.PAGES + compare.PAGES:
        twin(p["twin"][0], out / f"{p['slug']}.jpg"); n += 1
    level = {"beginner": "twin-lv2-flex", "intermediate": "twin-lv4-flex", "allLevels": "twin-lv3-flex"}
    for t in d["templates"]:
        twin(level[t["level"]], out / f"program-{t['id']}.jpg"); n += 1
    for name, sheet in (("exercises", "twin-lv4-idle"), ("programs", "twin-lv5-flex"), ("guides", "twin-lv3-flex"), ("calculators", "twin-lv2-flex")):
        twin(sheet, out / f"{name}.jpg"); n += 1
    return n
