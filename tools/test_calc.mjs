// Unit tests for js/calc.mjs (node --test tools/test_calc.mjs).
// The calorie, macro and BMI body-fat rows are the Gym Twins app's own fixtures
// (GymTwinsTests/Domain/AI/CalorieTargetTests.swift, MacroTargetsTests.swift, BodyFatEstimatorTests.swift),
// so the site and the app give the same numbers.
import { test } from "node:test";
import assert from "node:assert/strict";
import * as c from "../js/calc.mjs";

const near = (actual, expected, tol, msg) => assert.ok(Math.abs(actual - expected) <= tol, `${msg ?? ""} ${actual} vs ${expected}`);

test("unit conversions", () => {
  near(c.kgFromLb(100), 45.359237, 1e-9);
  near(c.lbFromKg(45.359237), 100, 1e-9);
  near(c.cmFromIn(10), 25.4, 1e-9);
  near(c.cmFromFtIn(5, 11), 180.34, 1e-9);
});

test("BMI and its WHO category", () => {
  near(c.bmi(180, 81), 25, 1e-12);
  near(c.bmi(100, 30), 30, 1e-12);
  near(c.bmi(250, 100), 16, 1e-12);
  assert.equal(c.bmiCategory(18.4), "Underweight");
  assert.equal(c.bmiCategory(18.5), "Healthy weight");
  assert.equal(c.bmiCategory(24.9), "Healthy weight");
  assert.equal(c.bmiCategory(25), "Overweight");
  assert.equal(c.bmiCategory(29.9), "Overweight");
  assert.equal(c.bmiCategory(30), "Obesity");
});

test("BMI body fat: the app's Deurenberg rows", () => {
  near(c.bodyFatBmiRaw(25, 30, "male"), 20.7, 1e-9);
  near(c.bodyFatBmiRaw(25, 30, "female"), 31.5, 1e-9);
  near(c.bodyFatBmiRaw(25, 30, "unspecified"), 26.1, 1e-9);
  near(c.bodyFatBmiRaw(20, 40, "male"), 17.0, 1e-9);
  near(c.bodyFatBmiRaw(20, 40, "female"), 27.8, 1e-9);
  near(c.bodyFatBmiRaw(20, 40, "unspecified"), 22.4, 1e-9);
});

test("BMI body fat: whole percent, held to 3-60 like the app", () => {
  for (const [raw, whole] of [[20.5, 21], [20.49, 20], [20.51, 21], [15.4, 15], [15.5, 16], [2.4, 3], [2.5, 3], [3.6, 4],
                              [59.4, 59], [59.6, 60], [60.4, 60], [100, 60], [-5, 3], [Infinity, 60]]) {
    assert.equal(c.clampedWhole(raw), whole, String(raw));
  }
  assert.equal(c.bodyFatBmi({ sex: "male", ageYears: 30, heightCm: 180, weightKg: 81 }), 21);
  assert.equal(c.bodyFatBmi({ sex: "male", ageYears: 17, heightCm: 180, weightKg: 81 }), null, "adults only");
  assert.equal(c.bodyFatBmi({ sex: "male", ageYears: 30, heightCm: 99, weightKg: 81 }), null, "height range");
  assert.equal(c.bodyFatBmi({ sex: "male", ageYears: 30, heightCm: 180, weightKg: 301 }), null, "weight range");
  assert.equal(c.bodyFatBmi({ sex: "male", ageYears: 30, heightCm: NaN, weightKg: 80 }), null);
});

test("US Navy tape body fat", () => {
  near(c.bodyFatNavy({ sex: "male", heightCm: 180, neckCm: 38, waistCm: 85 }), 16.1, 0.1, "male");
  near(c.bodyFatNavy({ sex: "female", heightCm: 165, neckCm: 33, waistCm: 75, hipCm: 100 }), 29.4, 0.1, "female");
  assert.equal(c.bodyFatNavy({ sex: "male", heightCm: 180, neckCm: 40, waistCm: 40 }), null, "waist must exceed neck");
  assert.equal(c.bodyFatNavy({ sex: "female", heightCm: 165, neckCm: 33, waistCm: 75 }), null, "women need a hip");
  assert.equal(c.bodyFatNavy({ sex: "male", heightCm: 0, neckCm: 38, waistCm: 85 }), null);
  assert.equal(c.bodyFatNavy({ sex: "male", heightCm: 180, neckCm: 38, waistCm: 39 }), null, "an impossible result is no result");
});

test("body fat category (ACE)", () => {
  assert.equal(c.bodyFatCategory("male", 4), "Essential fat");
  assert.equal(c.bodyFatCategory("male", 6), "Athletes");
  assert.equal(c.bodyFatCategory("male", 14), "Fitness");
  assert.equal(c.bodyFatCategory("male", 18), "Average");
  assert.equal(c.bodyFatCategory("male", 25), "Obese");
  assert.equal(c.bodyFatCategory("female", 13), "Essential fat");
  assert.equal(c.bodyFatCategory("female", 14), "Athletes");
  assert.equal(c.bodyFatCategory("female", 21), "Fitness");
  assert.equal(c.bodyFatCategory("female", 25), "Average");
  assert.equal(c.bodyFatCategory("female", 32), "Obese");
  assert.equal(c.bodyFatCategory("unspecified", 20), null);
});

test("calorie target: the app's approved rows", () => {
  const rows = [
    [{ weightKg: 82, heightCm: 180, ageYears: 27, sex: "male", goal: "loseFat", trainingDays: 4 }, 1815, 2810, 2390],
    [{ weightKg: 82, heightCm: 180, ageYears: 27, sex: "male", goal: "buildMuscle", trainingDays: 4 }, 1815, 2810, 3090],
    [{ weightKg: 48, heightCm: 160, ageYears: 60, sex: "female", goal: "loseFat", trainingDays: 1 }, 1019, 1400, 1200],
    [{ weightKg: 45, heightCm: 165, ageYears: 27, sex: "female", goal: "loseFat", trainingDays: 3 }, 1185, 1840, 1840],
    [{ weightKg: 70, heightCm: 170, ageYears: 36, sex: "unspecified", goal: "stayFit", trainingDays: 3 }, 1505, 2330, 2330],
    [{ weightKg: 70, heightCm: 175, ageYears: 18, sex: "male", goal: "stayFit", trainingDays: 3 }, 1709, 2650, 2650],
    [{ weightKg: 60, heightCm: 165, ageYears: 31, sex: "female", goal: "getStronger", trainingDays: 5 }, 1315, 2270, 2380],
  ];
  for (const [input, bmr, maintenance, kcal] of rows) {
    const r = c.calorieTarget(input);
    assert.deepEqual([r.bmrKcal, r.maintenanceKcal, r.kcal], [bmr, maintenance, kcal], JSON.stringify(input));
  }
  const floor = c.calorieTarget({ weightKg: 48, heightCm: 160, ageYears: 60, sex: "female", goal: "loseFat", trainingDays: 1 });
  assert.equal(floor.floorApplied, true);
  const lowBmi = c.calorieTarget({ weightKg: 45, heightCm: 165, ageYears: 27, sex: "female", goal: "loseFat", trainingDays: 3 });
  assert.equal(lowBmi.deficitSkipped, true);
  assert.equal(c.calorieTarget({ weightKg: 60, heightCm: 170, ageYears: 16, sex: "male", goal: "stayFit", trainingDays: 3 }), null);
  assert.equal(c.calorieTarget({ weightKg: 60, heightCm: 170, ageYears: 30, sex: "male", goal: "stayFit", trainingDays: 8 }), null);
});

test("activity factor by training days", () => {
  assert.deepEqual([0, 1, 2, 3, 4, 5, 6, 7].map(c.activityFactor), [1.2, 1.375, 1.375, 1.55, 1.55, 1.725, 1.725, 1.8]);
});

test("macros: the app's rows", () => {
  assert.deepEqual(c.macros(2640, 80, "buildMuscle"), { carbs: 351, protein: 144, fat: 73 });
  assert.deepEqual(c.macros(2640, 80, "loseFat"), { carbs: 335, protein: 160, fat: 73 });
  assert.deepEqual(c.macros(2640, 80, "getStronger"), { carbs: 351, protein: 144, fat: 73 });
  assert.deepEqual(c.macros(2640, 80, "stayFit"), { carbs: 367, protein: 128, fat: 73 });
  assert.deepEqual(c.macros(2640, null, "stayFit"), { carbs: 330, protein: 165, fat: 73 });
  assert.deepEqual(c.macros(2540, null, "loseFat"), { carbs: 317, protein: 158, fat: 71 });
  assert.equal(c.macros(2640, 77, "buildMuscle").protein, 139);
  assert.equal(c.macros(2640, 72.5, "buildMuscle").protein, 131);
  assert.equal(c.macros(2650, 80, "buildMuscle").fat, 74);
  assert.deepEqual(c.macros(1200, 120, "loseFat"), { carbs: 0, protein: 240, fat: 33 });
  assert.deepEqual(c.macros(2640, 301, "buildMuscle"), c.macros(2640, null, "buildMuscle"));
  assert.deepEqual(c.macros(-500, null, "stayFit"), { carbs: 0, protein: 0, fat: 0 });
});

test("one-rep max: Epley and Brzycki", () => {
  const r = c.oneRepMax(100, 5);
  near(r.epley, 116.667, 0.001);
  near(r.brzycki, 112.5, 1e-9);
  assert.deepEqual(c.oneRepMax(100, 1), { epley: 100, brzycki: 100 });
  assert.equal(c.oneRepMax(100, 0), null);
  assert.equal(c.oneRepMax(100, 13), null, "past 12 reps the formulas drift");
  assert.equal(c.oneRepMax(0, 5), null);
});

test("percentage table: rounded to the plate step, reps from Epley", () => {
  const rows = c.percentTable(100, "kg");
  assert.equal(rows.length, 10);
  assert.deepEqual(rows[0], { pct: 100, weight: 100, reps: 1 });
  assert.deepEqual(rows[1], { pct: 95, weight: 95, reps: 2 });
  assert.deepEqual(rows[4], { pct: 80, weight: 80, reps: 8 });
  assert.deepEqual(rows[9], { pct: 55, weight: 55, reps: 25 });
  assert.equal(c.percentTable(101, "kg")[0].weight, 100, "kg rounds to 2.5");
  assert.equal(c.percentTable(227, "lb")[0].weight, 225, "lb rounds to 5");
});

test("healthy weight range for a height (BMI 18.5 to 24.9)", () => {
  const r = c.healthyWeightRange(180);
  near(r.low, 59.94, 0.01);
  near(r.high, 80.68, 0.01);
  assert.equal(c.healthyWeightRange(90), null, "outside the app's height range");
});

test("protein: the app's grams per kg by goal (NutritionRules)", () => {
  assert.equal(c.proteinGrams(80, "buildMuscle"), 144);
  assert.equal(c.proteinGrams(80, "loseFat"), 160);
  assert.equal(c.proteinGrams(80, "getStronger"), 144);
  assert.equal(c.proteinGrams(80, "stayFit"), 128);
  assert.equal(c.proteinGrams(72.5, "buildMuscle"), 131);
  assert.equal(c.proteinGrams(301, "stayFit"), null);
  assert.equal(c.proteinGrams(80, "buildMuscle"), c.macros(2640, 80, "buildMuscle").protein, "same as the calorie page");
});

test("plates per side, largest first", () => {
  assert.deepEqual(c.plates(100, 20, "kg"), { perSide: [25, 15], loaded: 100 });
  assert.deepEqual(c.plates(102.5, 20, "kg"), { perSide: [25, 15, 1.25], loaded: 102.5 });
  assert.deepEqual(c.plates(225, 45, "lb"), { perSide: [45, 45], loaded: 225 });
  assert.deepEqual(c.plates(97, 20, "kg"), { perSide: [25, 10, 2.5], loaded: 95 }, "closest load at or under the target");
  assert.deepEqual(c.plates(20, 20, "kg"), { perSide: [], loaded: 20 });
  assert.equal(c.plates(15, 20, "kg"), null, "lighter than the bar");
  assert.equal(c.plates(NaN, 20, "kg"), null);
});
