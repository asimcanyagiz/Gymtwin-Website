"""Unit tests for tools/i18n.py: python3 -m unittest discover -s tools -p 'test_i18n.py'"""
import json, sys, tempfile, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import i18n  # noqa: E402


class Routes(unittest.TestCase):
    def setUp(self):
        i18n.ROUTES.clear(); i18n.OWNER.clear()
        i18n.register("", "de", "de/")
        i18n.register("programs/", "de", "de/trainingsplaene/")
        i18n.register("programs/full-body-basics/", "de", "de/trainingsplaene/ganzkoerper-basics/")
        i18n.register("contact.html", "de", "de/kontakt/")
        i18n.register("workout-log-backup/", "de", "de/trainingsprotokoll-sichern/")

    def test_resolve(self):
        r = i18n.resolve
        self.assertEqual(r("workout-log-backup/", "../programs/"), "programs/")
        self.assertEqual(r("workout-log-backup/", "../contact.html"), "contact.html")
        self.assertEqual(r("workout-log-backup/", "../"), "")
        self.assertEqual(r("", "contact.html"), "contact.html")
        self.assertEqual(r("", "programs/full-body-basics/"), "programs/full-body-basics/")
        self.assertEqual(r("contact.html", "guides/"), "guides/")
        self.assertEqual(r("exercises/barbell-row/", "../../programs/full-body-basics/"), "programs/full-body-basics/")
        self.assertEqual(r("exercises/barbell-row/", "../img/barbell-row.png"), "exercises/img/barbell-row.png")
        self.assertEqual(r("", "./"), "")
        self.assertEqual(r("guides/", "../index.html"), "")

    def test_localize_links(self):
        html = '<a href="../programs/">p</a> <a href="../contact.html#faq">c</a> <img src="../Assets/icon.png"> <a href="../privacy.html">x</a> <a href="https://a.b/">e</a> <a href="#top">t</a>'
        out = i18n.localize_links(html, "workout-log-backup/", "de")
        self.assertIn('href="/de/trainingsplaene/"', out)
        self.assertIn('href="/de/kontakt/#faq"', out)
        self.assertIn('src="/Assets/icon.png"', out)
        self.assertIn('href="/privacy.html"', out, "legal pages stay English")
        self.assertIn('href="https://a.b/"', out)
        self.assertIn('href="#top"', out)

    def test_alternates_only_existing_languages(self):
        self.assertEqual(set(i18n.alternates("programs/")), {"en", "de"})
        self.assertEqual(set(i18n.alternates("privacy.html")), {"en"})

    def test_unknown_route_stops(self):
        with self.assertRaises(SystemExit):
            i18n.path("guides/", "de")


class Text(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(i18n.slugify("Kniebeuge mit Körpergewicht", "de"), "kniebeuge-mit-koerpergewicht")
        self.assertEqual(i18n.slugify("Fußball", "de"), "fussball")
        self.assertEqual(i18n.slugify("Développé couché à la barre", "fr"), "developpe-couche-a-la-barre")
        self.assertEqual(i18n.slugify("Supino reto com barra", "pt-BR"), "supino-reto-com-barra")
        with self.assertRaises(SystemExit):
            i18n.slugify("胸", "ja")

    def test_mid(self):
        self.assertEqual(i18n.mid("Barbell Row", "en"), "barbell row")
        self.assertEqual(i18n.mid("Kniebeuge", "de"), "Kniebeuge")
        self.assertEqual(i18n.mid("Kniebeuge mit Körpergewicht", "de"), "Kniebeuge mit Körpergewicht")
        self.assertEqual(i18n.mid_label("Vordere Schultern", "de"), "vordere Schultern")
        self.assertEqual(i18n.mid_label("Oberer Rücken", "de"), "oberer Rücken")
        self.assertEqual(i18n.mid_label("Brust", "de"), "Brust")
        self.assertEqual(i18n.mid_label("Upper back", "en"), "upper back")
        self.assertEqual(i18n.mid_label("Pectoraux", "fr"), "pectoraux")
        self.assertEqual(i18n.mid("Squat au poids du corps", "fr"), "squat au poids du corps")
        self.assertEqual(i18n.mid("TRX Row", "es"), "TRX Row")
        self.assertEqual(i18n.mid("胸", "ja"), "胸")


class Strings(unittest.TestCase):
    def test_lookup_format_and_missing(self):
        with tempfile.TemporaryDirectory() as d:
            old = i18n.I18N
            i18n.I18N = pathlib.Path(d)
            i18n._CACHE.clear()
            (i18n.I18N / "xx").mkdir()
            (i18n.I18N / "xx" / "ui.json").write_text(json.dumps({"hi": "Hallo {name}", "list.and": " und "}), encoding="utf-8")
            (i18n.I18N / "xx" / "_source.json").write_text("{}", encoding="utf-8")
            try:
                t = i18n.T("xx")
                self.assertEqual(t("hi", name="Ada"), "Hallo Ada")
                self.assertEqual(t("hi"), "Hallo {name}")
                with self.assertRaises(SystemExit):
                    t("nope")
                self.assertEqual(i18n.join_words(["a", "b", "c"], "xx"), "a, b und c")
            finally:
                i18n.I18N = old
                i18n._CACHE.clear()


if __name__ == "__main__":
    unittest.main()
