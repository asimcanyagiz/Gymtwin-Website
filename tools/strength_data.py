#!/usr/bin/env python3
"""Strength standards from the OpenPowerlifting data (owner decision 2026-11-29).

    python3 tools/strength_data.py --csv openpowerlifting-YYYY-MM-DD-xxxx.csv

Download https://openpowerlifting.gitlab.io/opl-csv/files/openpowerlifting-latest.zip and unzip it somewhere outside the
repository (it is about 800 MB). This script writes the one small file the site uses, data/strength-standards.json; the CSV
itself never goes into the repository. The data is in the public domain; the pages carry the attribution OpenPowerlifting
asks for.

Who is counted: raw lifters (bare knees or knee sleeves; no wraps, suits or shirts), male or female, with a recorded
bodyweight, at a sanctioned meet since SINCE, not disqualified or a no-show, and not known to be under 18. Each lifter counts
once per lift, with the heaviest successful lift on record and the bodyweight of that meet; an event without that lift
(a bench-only meet for the squat) is skipped for it.

Per sex, lift and bodyweight range: the lift at the percentiles in GRID (linear interpolation, to 0.5 kg). Per sex and lift,
every bodyweight together: the lift as a multiple of bodyweight at the same percentiles (to 0.01).
"""
import argparse, csv, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "strength-standards.json"

SINCE = "2016-01-01"
GRID = [1, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 99]
LIFTS = {"squat": "Best3SquatKg", "bench": "Best3BenchKg", "deadlift": "Best3DeadliftKg"}
SEXES = {"M": "male", "F": "female"}
# Bodyweight ranges in kg, upper-inclusive like weight classes ("up to 60 kg"); None is an open end
BINS = {
    "male": [(None, 60), (60, 70), (70, 80), (80, 90), (90, 100), (100, 110), (110, 120), (120, 140), (140, None)],
    "female": [(None, 50), (50, 60), (60, 70), (70, 80), (80, 90), (90, 100), (100, 120), (120, None)],
}
BODYWEIGHT_KG = (30, 250)  # outside this a recorded bodyweight is a typo
MIN_LIFTERS = 100          # a range with fewer lifters gets no numbers
MINOR_AGE_CLASSES = {"5-12", "13-15", "16-17"}


def counts(r):
    """A result that counts: raw, M or F, a plausible bodyweight, a sanctioned meet since SINCE, not DQ/DD/NS, not a minor."""
    if r["Equipment"] != "Raw" or r["Sex"] not in SEXES or r["Place"] in ("DQ", "DD", "NS"):
        return False
    if r["Date"] < SINCE or r.get("Sanctioned") == "No":
        return False
    try:
        bw = float(r["BodyweightKg"])
    except ValueError:
        return False
    if not BODYWEIGHT_KG[0] <= bw <= BODYWEIGHT_KG[1]:
        return False
    if r["Age"] and float(r["Age"]) < 18:
        return False
    return r.get("AgeClass", "") not in MINOR_AGE_CLASSES


def best_lifts(csv_path):
    """{(sex, lift, name): (best kg, bodyweight kg at that meet)} for every result that counts."""
    best = {}
    with open(csv_path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if not counts(r):
                continue
            bw, sex = float(r["BodyweightKg"]), SEXES[r["Sex"]]
            for lift, col in LIFTS.items():
                try:
                    kg = float(r[col])
                except ValueError:
                    continue
                if kg <= 0:
                    continue
                key = (sex, lift, r["Name"])
                if key not in best or kg > best[key][0]:
                    best[key] = (kg, bw)
    return best


def percentile(sorted_values, p):
    """Linear interpolation between the closest ranks (the usual 'linear' method)."""
    i = p / 100 * (len(sorted_values) - 1)
    lo = int(i)
    hi = min(lo + 1, len(sorted_values) - 1)
    return sorted_values[lo] + (sorted_values[hi] - sorted_values[lo]) * (i - lo)


def bin_index(bins, bw):
    for i, (lo, hi) in enumerate(bins):
        if (lo is None or bw > lo) and (hi is None or bw <= hi):
            return i
    raise ValueError(bw)


def half_kg(v):
    return round(v * 2) / 2


def summarize(best, snapshot):
    out = {"source": "OpenPowerlifting", "snapshot": snapshot, "since": SINCE, "percentiles": GRID}
    for sex, bins in BINS.items():
        out[sex] = {}
        for lift in LIFTS:
            rows = [(kg, bw) for (s, l, _), (kg, bw) in best.items() if s == sex and l == lift]
            by_bin = [[] for _ in bins]
            for kg, bw in rows:
                by_bin[bin_index(bins, bw)].append(kg)
            out_bins = []
            for (lo, hi), values in zip(bins, by_bin):
                values.sort()
                kg = [half_kg(percentile(values, p)) for p in GRID] if len(values) >= MIN_LIFTERS else None
                out_bins.append({"lo": lo, "hi": hi, "n": len(values), "kg": kg})
            ratios = sorted(kg / bw for kg, bw in rows)
            out[sex][lift] = {"lifters": len(rows), "bins": out_bins,
                              "ratio": [round(percentile(ratios, p), 2) for p in GRID] if ratios else None}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True, help="the unzipped openpowerlifting-YYYY-MM-DD-*.csv")
    args = ap.parse_args()
    path = pathlib.Path(args.csv)
    m = re.search(r"(\d{4}-\d{2}-\d{2})", path.name)
    if not m:
        raise SystemExit("the CSV name should carry the snapshot date (openpowerlifting-YYYY-MM-DD-*.csv)")
    data = summarize(best_lifts(path), snapshot=m.group(1))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8")
    for sex in BINS:
        print(sex, {lift: data[sex][lift]["lifters"] for lift in LIFTS})
    print(f"{OUT.relative_to(ROOT)}: {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
