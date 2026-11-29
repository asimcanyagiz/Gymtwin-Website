"""Unit tests for tools/strength_data.py: python3 -m unittest discover -s tools -p 'test_*.py'"""
import pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import strength_data as sd  # noqa: E402

HEADER = ("Name,Sex,Event,Equipment,Age,AgeClass,BirthYearClass,Division,BodyweightKg,WeightClassKg,Best3SquatKg,Best3BenchKg,"
          "Best3DeadliftKg,Place,Date,Sanctioned")


def row(name="A", sex="M", event="SBD", equipment="Raw", age="30", ageclass="", bw="82.5", squat="150", bench="100",
        deadlift="200", place="1", date="2020-05-01", sanctioned="Yes"):
    return f"{name},{sex},{event},{equipment},{age},{ageclass},,Open,{bw},83,{squat},{bench},{deadlift},{place},{date},{sanctioned}"


def best(rows):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / "opl.csv"
        p.write_text("\n".join([HEADER, *rows]) + "\n", encoding="utf-8")
        return sd.best_lifts(p)


class Filters(unittest.TestCase):
    def test_keeps_a_valid_raw_result(self):
        b = best([row()])
        self.assertEqual(b[("male", "squat", "A")], (150.0, 82.5))
        self.assertEqual(b[("male", "bench", "A")], (100.0, 82.5))
        self.assertEqual(b[("male", "deadlift", "A")], (200.0, 82.5))

    def test_drops_equipped_lifters(self):
        for eq in ("Wraps", "Single-ply", "Multi-ply", "Unlimited", "Straps"):
            self.assertEqual(best([row(equipment=eq)]), {}, eq)

    def test_drops_disqualified_and_no_shows(self):
        for place in ("DQ", "DD", "NS"):
            self.assertEqual(best([row(place=place)]), {}, place)
        self.assertEqual(len(best([row(place="G")])), 3, "a guest lifter succeeded")

    def test_needs_male_or_female_and_a_bodyweight(self):
        self.assertEqual(best([row(sex="Mx")]), {})
        self.assertEqual(best([row(bw="")]), {})
        self.assertEqual(best([row(bw="12")]), {}, "an impossible bodyweight is a typo")
        self.assertEqual(best([row(bw="300")]), {}, "an impossible bodyweight is a typo")

    def test_last_ten_years_only(self):
        self.assertEqual(best([row(date="2015-12-31")]), {})
        self.assertEqual(len(best([row(date=f"{sd.SINCE}")])), 3)

    def test_adults_only(self):
        self.assertEqual(best([row(age="17.5")]), {})
        self.assertEqual(best([row(age="", ageclass="16-17")]), {})
        self.assertEqual(len(best([row(age="18")])), 3)
        self.assertEqual(len(best([row(age="")])), 3, "an unknown age is kept")

    def test_unsanctioned_meets_are_dropped(self):
        self.assertEqual(best([row(sanctioned="No")]), {})

    def test_a_failed_or_missing_lift_is_skipped_alone(self):
        b = best([row(event="B", squat="", deadlift=""), row(name="B", squat="-140")])
        self.assertEqual(set(b), {("male", "bench", "A"), ("male", "bench", "B"), ("male", "deadlift", "B")})

    def test_each_lifter_counts_once_with_their_best(self):
        b = best([row(squat="150", bw="82.5"), row(squat="170", bw="88", date="2023-01-01"), row(squat="160", bw="90")])
        self.assertEqual(b[("male", "squat", "A")], (170.0, 88.0))
        self.assertEqual(len([k for k in b if k[1] == "squat"]), 1)

    def test_same_name_in_both_sexes_are_two_lifters(self):
        b = best([row(), row(sex="F", squat="90")])
        self.assertEqual(b[("female", "squat", "A")], (90.0, 82.5))


class Percentiles(unittest.TestCase):
    def test_linear_interpolation(self):
        v = [10.0, 20.0, 30.0, 40.0, 50.0]
        self.assertEqual(sd.percentile(v, 0), 10)
        self.assertEqual(sd.percentile(v, 100), 50)
        self.assertEqual(sd.percentile(v, 50), 30)
        self.assertEqual(sd.percentile(v, 25), 20)
        self.assertAlmostEqual(sd.percentile(v, 10), 14)
        self.assertEqual(sd.percentile([7.0], 90), 7)

    def test_bins_are_upper_inclusive_like_weight_classes(self):
        bins = [(None, 60), (60, 70), (70, None)]
        self.assertEqual(sd.bin_index(bins, 60), 0)
        self.assertEqual(sd.bin_index(bins, 60.01), 1)
        self.assertEqual(sd.bin_index(bins, 70), 1)
        self.assertEqual(sd.bin_index(bins, 180), 2)
        self.assertEqual(sd.bin_index(bins, 41), 0)

    def test_summary_shape(self):
        lifts = {("male", "squat", str(i)): (100.0 + i, 80.0) for i in range(300)}
        lifts.update({("female", "bench", str(i)): (40.0 + i / 10, 62.0) for i in range(300)})
        out = sd.summarize(lifts, snapshot="2026-11-28")
        self.assertEqual(out["percentiles"], sd.GRID)
        sq = out["male"]["squat"]
        self.assertEqual(sq["lifters"], 300)
        b = next(b for b in sq["bins"] if b["lo"] == 70)
        self.assertEqual(b["n"], 300)
        self.assertEqual(len(b["kg"]), len(sd.GRID))
        self.assertEqual(b["kg"], sorted(b["kg"]))
        self.assertEqual(b["kg"][sd.GRID.index(50)], 249.5)  # median of 100..399, to 0.5 kg
        self.assertEqual(sq["ratio"][sd.GRID.index(50)], 3.12)  # 249.5 / 80 to 0.01
        empty = next(b for b in sq["bins"] if b["lo"] == 60)
        self.assertEqual(empty, {"lo": 60, "hi": 70, "n": 0, "kg": None})
        self.assertEqual(out["snapshot"], "2026-11-28")
        self.assertEqual(out["since"], sd.SINCE)


if __name__ == "__main__":
    unittest.main()
