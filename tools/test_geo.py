"""Rules for being found and quoted by AI assistants (GEO): python3 -m unittest discover -s tools -p 'test_geo.py'

AI crawlers read the HTML as it is served and don't run main.js, so the App Store link, the one-sentence description and the
structured data have to be in the committed files.
"""
import json, pathlib, re, sys, unittest
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import compare, config, layout  # noqa: E402
from build import page_files  # noqa: E402

read = lambda rel: (ROOT / rel).read_text(encoding="utf-8")


def json_ld(src):
    out = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', src, re.S):
        data = json.loads(block)
        out += data.get("@graph", [data])
    return out


class Robots(unittest.TestCase):
    def test_ai_crawlers_are_named_and_keep_the_i18n_rule(self):
        txt = read("robots.txt")
        for bot in ("GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User", "ClaudeBot", "Claude-SearchBot",
                    "Claude-User", "Google-Extended", "Applebot-Extended", "Bingbot"):
            self.assertIn(f"User-agent: {bot}\n", txt)
        # a crawler with a group of its own ignores the * group, so each group has to carry the rule
        groups = [g for g in txt.split("\n\n") if "User-agent:" in g]
        self.assertGreaterEqual(len(groups), 2)
        for g in groups:
            self.assertIn("Allow: /\n", g + "\n")
            self.assertIn("Disallow: /i18n/", g)


class HomeFacts(unittest.TestCase):
    def test_home_page_says_what_the_app_has_today(self):
        """The home page kept the 1.0 numbers (90 exercises, 27 pieces, iPhone only) after 1.1 had shipped."""
        src = read("index.html")
        for text in ("Gym streak tracker for iPhone and iPad", "For iPhone and iPad · Subscription", "more than 3,000 exercises",
                     "list of 45 common pieces", "on the App Store for iPhone and iPad."):
            self.assertIn(text, src)
        for text in ("more than 90 exercises", "27 common pieces", "For iPhone · "):
            self.assertNotIn(text, src)


class StoreLink(unittest.TestCase):
    def test_every_badge_links_to_the_store_without_javascript(self):
        self.assertTrue(config.LIVE)
        pages = 0
        for rel in page_files():
            for tag in re.findall(r"<a [^>]*data-store-badge[^>]*>", read(rel)):
                self.assertIn(f'href="{config.STORE}?', tag, rel)
                pages += 1
        self.assertGreater(pages, 1000)


class IndexNow(unittest.TestCase):
    def test_only_indexable_pages_are_sent_and_the_key_file_matches(self):
        import indexnow
        self.assertEqual(indexnow.changed_urls(["index.html", "best-gym-tracker-apps/index.html", "404.html", "tools/build.py"]),
                         [layout.SITE, f"{layout.SITE}best-gym-tracker-apps/"])
        self.assertEqual(read(f"{indexnow.KEY}.txt").strip(), indexnow.KEY)
        self.assertEqual(indexnow.payload([])["host"], "gymtwins.com")


class LlmsTxt(unittest.TestCase):
    def test_names_the_app_the_store_and_the_comparisons(self):
        txt = read("llms.txt")
        self.assertIn(config.DEFINITION, txt)
        self.assertIn(config.STORE, txt)
        for p in compare.PAGES:
            self.assertIn(f"{layout.SITE}{p['slug']}/", txt)


class ComparePages(unittest.TestCase):
    def test_structured_data(self):
        for p in compare.PAGES:
            data = json_ld(read(f"{p['slug']}/index.html"))
            kinds = [d["@type"] for d in data]
            for kind in ("Article", "FAQPage", "BreadcrumbList"):
                self.assertIn(kind, kinds, p["slug"])
            app = [d for d in data if d["@type"] == "MobileApplication"]
            self.assertEqual(len(app), 1, p["slug"])
            self.assertEqual(app[0]["installUrl"], config.STORE)
            self.assertNotIn("aggregateRating", app[0], "no rating until the app has real ratings")

    def test_a_page_that_names_other_apps_says_who_wrote_it_and_when_it_was_checked(self):
        for p in compare.PAGES:
            if not p["rivals"]:
                continue
            src = read(f"{p['slug']}/index.html")
            self.assertIn("We make Gym Twins", src, p["slug"])
            self.assertIn(compare.CHECKED, src, p["slug"])
            for name in p["rivals"]:
                self.assertIn(f'href="{compare.APPS[name]["url"]}"', src, f"{p['slug']}: no source link for {name}")

    def test_the_hub_lists_them_and_translated_hubs_do_not(self):
        hub = read("guides/index.html")
        for p in compare.PAGES:
            self.assertIn(f'href="../{p["slug"]}/"', hub)
            self.assertNotIn(p["slug"], read("de/ratgeber/index.html") if (ROOT / "de/ratgeber").is_dir() else "")


if __name__ == "__main__":
    unittest.main()
