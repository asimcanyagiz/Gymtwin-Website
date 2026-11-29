// Pure math for the gymtwins.com calculators. No DOM here: js/calculators.mjs reads the forms,
// tools/test_calc.mjs tests this file with node. The calorie, macro and BMI body-fat rules are the
// Gym Twins app's own (CalorieTargetCalculator, MacroTargets, NutritionRules, BodyFatEstimator, AIRules),
// so a number here is the number the app shows. Change them together.

const KG_PER_LB = 0.45359237;
const CM_PER_IN = 2.54;

export const kgFromLb = (lb) => lb * KG_PER_LB;
export const lbFromKg = (kg) => kg / KG_PER_LB;
export const cmFromIn = (inches) => inches * CM_PER_IN;
export const cmFromFtIn = (ft, inches) => (ft * 12 + inches) * CM_PER_IN;

// The ranges the app accepts (AIRules.heightRangeCm, weightRangeKg) and its adult age.
const HEIGHT_CM = [100, 250];
const WEIGHT_KG = [30, 300];
const ADULT_AGE = 18;
const within = (v, [lo, hi]) => Number.isFinite(v) && v >= lo && v <= hi;
const isAdult = (age) => Number.isFinite(age) && age >= ADULT_AGE && age <= 120;

/** Kilograms over metres squared. */
export function bmi(heightCm, weightKg) {
  const m = heightCm / 100;
  return weightKg / (m * m);
}

/** WHO adult categories. */
export function bmiCategory(value) {
  if (value < 18.5) return "Underweight";
  if (value < 25) return "Healthy weight";
  if (value < 30) return "Overweight";
  return "Obesity";
}

const SEX_SHARE = { male: 1, female: 0, unspecified: 0.5 };

/** Deurenberg: 1.20 * BMI + 0.23 * age - 10.8 * s - 5.4 (s = 1 male, 0 female, 0.5 unspecified). */
export function bodyFatBmiRaw(bmiValue, ageYears, sex) {
  return 1.2 * bmiValue + 0.23 * ageYears - 10.8 * (SEX_SHARE[sex] ?? 0.5) - 5.4;
}

/** A raw percent as the app shows it: held to 3-60, then rounded to the nearest whole percent. */
export function clampedWhole(raw) {
  return Math.round(Math.min(Math.max(raw, 3), 60));
}

/** The app's "Calculate for me" estimate, or null outside its ranges or under 18. */
export function bodyFatBmi({ sex, ageYears, heightCm, weightKg }) {
  if (!isAdult(ageYears) || !within(heightCm, HEIGHT_CM) || !within(weightKg, WEIGHT_KG)) return null;
  return clampedWhole(bodyFatBmiRaw(bmi(heightCm, weightKg), ageYears, sex));
}

/** US Navy tape method (Hodgdon and Beckett), in centimetres. Null when the measurements can't be right. */
export function bodyFatNavy({ sex, heightCm, neckCm, waistCm, hipCm }) {
  if (![heightCm, neckCm, waistCm].every((v) => Number.isFinite(v) && v > 0)) return null;
  let density;
  if (sex === "female") {
    if (!(Number.isFinite(hipCm) && hipCm > 0) || waistCm + hipCm - neckCm <= 0) return null;
    density = 1.29579 - 0.35004 * Math.log10(waistCm + hipCm - neckCm) + 0.221 * Math.log10(heightCm);
  } else {
    if (waistCm - neckCm <= 0) return null;
    density = 1.0324 - 0.19077 * Math.log10(waistCm - neckCm) + 0.15456 * Math.log10(heightCm);
  }
  const pct = 495 / density - 450;
  return pct >= 2 && pct <= 75 ? pct : null;
}

/** American Council on Exercise ranges; null when no sex was given. */
export function bodyFatCategory(sex, pct) {
  const cuts = { male: [6, 14, 18, 25], female: [14, 21, 25, 32] }[sex];
  if (!cuts) return null;
  const names = ["Essential fat", "Athletes", "Fitness", "Average", "Obese"];
  const i = cuts.findIndex((cut) => pct < cut);
  return names[i === -1 ? 4 : i];
}

// AIRules.activityFactors: the first row whose day count is at least the training days.
const ACTIVITY = [[0, 1.2], [2, 1.375], [4, 1.55], [6, 1.725], [7, 1.8]];
export function activityFactor(days) {
  return (ACTIVITY.find(([max]) => days <= max) ?? [7, 1.8])[1];
}

const GOAL_FACTOR = { buildMuscle: 1.1, loseFat: 0.85, getStronger: 1.05, stayFit: 1 };
const CALORIE_FLOOR = { male: 1500, female: 1200, unspecified: 1500 };
const SEX_OFFSET = { male: 5, female: -161, unspecified: -78 };
const tens = (v) => Math.round(v / 10) * 10;

/**
 * Mifflin-St Jeor times an activity factor from the weekly training days, times the goal factor,
 * rounded to tens and never under the floor. No deficit below a BMI of 18.5. Null for bad input or under 18.
 */
export function calorieTarget({ sex, ageYears, heightCm, weightKg, trainingDays, goal }) {
  if (!isAdult(ageYears) || !within(heightCm, HEIGHT_CM) || !within(weightKg, WEIGHT_KG)) return null;
  if (!Number.isInteger(trainingDays) || trainingDays < 0 || trainingDays > 7) return null;
  const bmr = 10 * weightKg + 6.25 * heightCm - 5 * ageYears + (SEX_OFFSET[sex] ?? -78);
  const maintenance = bmr * activityFactor(trainingDays);
  const deficitSkipped = goal === "loseFat" && bmi(heightCm, weightKg) < 18.5;
  const rounded = tens(maintenance * (deficitSkipped ? 1 : GOAL_FACTOR[goal] ?? 1));
  const floor = CALORIE_FLOOR[sex] ?? 1500;
  return {
    kcal: Math.max(floor, rounded),
    maintenanceKcal: tens(maintenance),
    bmrKcal: Math.round(bmr),
    floorApplied: rounded < floor,
    deficitSkipped,
  };
}

const PROTEIN_PER_KG = { loseFat: 2.0, buildMuscle: 1.8, getStronger: 1.8, stayFit: 1.6 };

/** Protein by body weight and goal, fat a quarter of the calories, carbs whatever is left (MacroTargets). */
export function macros(targetKcal, weightKg, goal) {
  const target = Math.max(0, targetKcal);
  const protein = within(weightKg, WEIGHT_KG)
    ? Math.round(weightKg * (PROTEIN_PER_KG[goal] ?? 1.6))
    : Math.floor((target * 0.25) / 4);
  const fat = Math.round((target * 0.25) / 9);
  const left = target - protein * 4 - fat * 9;
  return { carbs: Math.max(0, Math.trunc(left / 4)), protein, fat };
}

/** Estimated one-rep max from a set of 1 to 12 reps. */
export function oneRepMax(weight, reps) {
  if (!(Number.isFinite(weight) && weight > 0) || !Number.isInteger(reps) || reps < 1 || reps > 12) return null;
  if (reps === 1) return { epley: weight, brzycki: weight };
  return { epley: weight * (1 + reps / 30), brzycki: (weight * 36) / (37 - reps) };
}

/** 100% down to 55% of a one-rep max, rounded to 2.5 kg or 5 lb, with the reps Epley expects at that load. */
export function percentTable(oneRm, unit) {
  const step = unit === "lb" ? 5 : 2.5;
  const rows = [];
  for (let pct = 100; pct >= 55; pct -= 5) {
    const p = pct / 100;
    rows.push({ pct, weight: Math.round((oneRm * p) / step) * step, reps: Math.max(1, Math.round(30 * (1 / p - 1))) });
  }
  return rows;
}

/** The weight range of a healthy BMI (18.5 to 24.9) for a height. */
export function healthyWeightRange(heightCm) {
  if (!within(heightCm, HEIGHT_CM)) return null;
  const m2 = (heightCm / 100) ** 2;
  return { low: 18.5 * m2, high: 24.9 * m2 };
}

/** Daily protein in grams: the app's grams per kg of body weight for the goal (NutritionRules.proteinPerKg). */
export function proteinGrams(weightKg, goal) {
  if (!within(weightKg, WEIGHT_KG)) return null;
  return Math.round(weightKg * (PROTEIN_PER_KG[goal] ?? 1.6));
}

const PLATES = { kg: [25, 20, 15, 10, 5, 2.5, 1.25], lb: [45, 35, 25, 10, 5, 2.5] };

/** Plates for each side of the bar, largest first, loading as close to the target as possible without going over. */
export function plates(target, bar, unit) {
  if (!(Number.isFinite(target) && Number.isFinite(bar)) || bar <= 0 || target < bar) return null;
  let left = Math.round(((target - bar) / 2) * 100); // hundredths, so 1.25 adds up exactly
  const perSide = [];
  for (const p of PLATES[unit] ?? PLATES.kg) {
    const w = Math.round(p * 100);
    while (left >= w) { perSide.push(p); left -= w; }
  }
  const side = perSide.reduce((s, p) => s + Math.round(p * 100), 0) / 100;
  return { perSide, loaded: bar + 2 * side };
}

// Strength standards (data/strength-standards.json, from the OpenPowerlifting data by tools/strength_data.py).
const STRENGTH_BODYWEIGHT_KG = [30, 250];
const STRENGTH_MAX_KG = 1000; // past any world record: a typo
const TABLE_PERCENTILES = [10, 25, 50, 75, 90];

/** The bodyweight range a lifter falls in: upper-inclusive like weight classes ("up to 60 kg"), null is an open end. */
export function bodyweightRange(bins, bodyweightKg) {
  return bins.findIndex((b) => (b.lo === null || bodyweightKg > b.lo) && (b.hi === null || bodyweightKg <= b.hi));
}

/** Where a lift falls among the stored percentiles, interpolated; a tie takes the middle of the tied percentiles. */
export function percentileRank(grid, values, x) {
  const last = values.length - 1;
  if (x < values[0]) return { pct: grid[0], below: true, above: false };
  if (x > values[last]) return { pct: grid[last], below: false, above: true };
  const a = values.findIndex((v) => v >= x);
  const b = values.findLastIndex((v) => v <= x);
  if (a <= b) return { pct: (grid[a] + grid[b]) / 2, below: false, above: false };
  return { pct: grid[b] + ((grid[a] - grid[b]) * (x - values[b])) / (values[a] - values[b]), below: false, above: false };
}

/**
 * How a one-rep max compares with raw competition lifters of the same sex in the same bodyweight range.
 * Null when it can't be compared: no data, another sex or lift, a bodyweight outside 30-250 kg, or no plausible lift.
 */
export function strengthLevel(data, { sex, lift, bodyweightKg, oneRmKg }) {
  const d = data?.[sex === "male" || sex === "female" ? sex : ""]?.[lift];
  if (!d || !within(bodyweightKg, STRENGTH_BODYWEIGHT_KG) || !(Number.isFinite(oneRmKg) && oneRmKg > 0 && oneRmKg <= STRENGTH_MAX_KG)) return null;
  const bin = d.bins[bodyweightRange(d.bins, bodyweightKg)];
  if (!bin?.kg) return null;
  const grid = data.percentiles;
  const rank = percentileRank(grid, bin.kg, oneRmKg);
  const at = (p) => bin.kg[grid.indexOf(p)];
  const nextPct = TABLE_PERCENTILES.find((p) => grid.includes(p) && p > rank.pct && !rank.above);
  return {
    percentile: rank.pct, below: rank.below, above: rank.above,
    range: { lo: bin.lo, hi: bin.hi, n: bin.n },
    multiple: oneRmKg / bodyweightKg,
    median: at(50),
    next: nextPct === undefined ? null : { pct: nextPct, kg: at(nextPct) },
  };
}

/** A bodyweight range in a table row, the same in every language: "≤60", "60–70", "140+" (the unit is in the column header). */
export function rangeShort(lo, hi) {
  if (lo === null) return `≤${hi}`;
  if (hi === null) return `${lo}+`;
  return `${lo}–${hi}`;
}
