// Reads the calculator forms and shows the result. The math is in calc.mjs (tested by tools/test_calc.mjs).
// Nothing leaves the browser.
import * as calc from "./calc.mjs";

/* i18n-defaults:start */
const DEFAULTS = {
  "calc.tapeNeedsSex": "The tape method has one formula for men and one for women. Choose one, or use the height and weight method.",
  "calc.adultsEstimate": "This estimate is for adults 18 and over.",
  "calc.adultsCalculator": "This calculator is for adults 18 and over.",
  "calc.bodyFat": "body fat",
  "calc.about": "About {n}%",
  "calc.percent": "{n}%",
  "calc.bmiLine": "BMI {bmi}: {category}",
  "calc.perDay": "a day",
  "calc.kcal": "{n} kcal",
  "calc.protein": "Protein",
  "calc.carbs": "Carbs",
  "calc.fat": "Fat",
  "calc.grams": "{n} g",
  "calc.maintenance": "Maintenance (TDEE): {n} kcal",
  "calc.bmr": "BMR: {n} kcal",
  "calc.floor": "Raised to the minimum of {n} calories a day.",
  "calc.lowBmi": "Your BMI is under 18.5, so this stays at maintenance instead of a deficit.",
  "calc.repsRange": "Enter 1 to 12 reps. Past 12, the formulas get unreliable.",
  "calc.oneRm": "estimated one-rep max",
  "calc.brzycki": "Brzycki: {value}",
  "calc.weightUnit": "{n} {unit}",
  "calc.tableCaption": "Training weights",
  "calc.tablePct": "% of 1RM",
  "calc.tableWeight": "Weight",
  "calc.tableReps": "About this many reps",
  "calc.bmiLabel": "BMI",
  "calc.healthyRange": "Healthy weight for your height: {low} to {high} {unit}",
  "calc.proteinPerDay": "of protein a day",
  "calc.perMeal": "About {g} g per meal over {meals} meals",
  "calc.perKg": "{rate} g per kg of body weight",
  "calc.perSide": "on each side",
  "calc.justBar": "Just the bar",
  "calc.loaded": "On the bar: {total} {unit}",
  "calc.closest": "Closest with standard plates: {total} {unit}, {diff} {unit} under your target.",
  "calc.lighterThanBar": "Enter a weight heavier than the bar.",
  "calc.rangeUnder": "up to {hi} {unit}",
  "calc.rangeBetween": "{lo} to {hi} {unit}",
  "calc.rangeOver": "over {lo} {unit}",
  "calc.multipleShort": "{n}×",
  "calc.liftLess": "of competitors lift less than you",
  "calc.under1": "Under 1%",
  "calc.over99": "Over 99%",
  "calc.groupMale": "Raw powerlifting men, {range}",
  "calc.groupFemale": "Raw powerlifting women, {range}",
  "calc.oneRmLine": "Your one-rep max: {value}",
  "calc.estimatedLine": "Estimated one-rep max: {value}, from {reps} reps",
  "calc.multipleLine": "{n} × your bodyweight",
  "calc.medianLine": "Median in your range: {value}",
  "calc.nextLine": "Next mark: {value} beats {pct}% of them",
  "calc.belowNote": "Most competitors lift more than this. That's normal if you're new to the lift: many of them have trained it for years.",
  "calc.dataError": "The comparison data didn't load. Reload the page to try again.",
  "calc.bodyweightRange": "Enter a bodyweight from 30 to 250 kg (66 to 551 lb).",
  "cat.Underweight": "Underweight",
  "cat.Healthy weight": "Healthy weight",
  "cat.Overweight": "Overweight",
  "cat.Obesity": "Obesity",
  "cat.Essential fat": "Essential fat",
  "cat.Athletes": "Athletes",
  "cat.Fitness": "Fitness",
  "cat.Average": "Average",
  "cat.Obese": "Obese"
};
/* i18n-defaults:end */

const LANG = document.documentElement.lang || "en";
const STRINGS = (() => {
  try { return JSON.parse(document.getElementById("gt-i18n")?.textContent || "{}"); } catch (_) { return {}; }
})();
function t(key, vars) {
  const raw = STRINGS[key] ?? DEFAULTS[key] ?? key;
  return vars ? raw.replace(/\{(\w+)\}/g, (_, k) => (k in vars ? String(vars[k]) : "")) : raw;
}
const cat = (name) => (name ? t(`cat.${name}`) : name);

const fmt = (n, digits = 0) => n.toLocaleString(LANG, { minimumFractionDigits: digits, maximumFractionDigits: digits });
const choice = (form, name) => form.querySelector(`input[name="${name}"]:checked`)?.value;
function value(form, name) {
  const el = form.elements[name];
  const raw = (el?.value ?? "").trim().replace(",", ".");
  return raw === "" ? NaN : Number(raw);
}
const hint = (text) => `<p class="calc-hint">${text}</p>`;
const big = (amount, label, sub) =>
  `<p class="calc-big"><strong>${amount}</strong> <span>${label}</span></p>` + (sub ? `<p class="calc-cat">${sub}</p>` : "");
const list = (rows) => (rows.length ? `<ul class="calc-lines">${rows.map((r) => `<li>${r}</li>`).join("")}</ul>` : "");

function heightCm(form, units) {
  if (units !== "imperial") return value(form, "heightCm");
  const ft = value(form, "heightFt");
  const inches = value(form, "heightIn");
  if (!Number.isFinite(ft) && !Number.isFinite(inches)) return NaN;
  return calc.cmFromFtIn(Number.isFinite(ft) ? ft : 0, Number.isFinite(inches) ? inches : 0);
}
const kg = (form, name, units) => (units === "imperial" ? calc.kgFromLb(value(form, name)) : value(form, name));
const cm = (form, name, units) => (units === "imperial" ? calc.cmFromIn(value(form, name)) : value(form, name));

const WEIGHTS = ["weight", "lifted", "target", "bodyweight"];
const LENGTHS = ["neck", "waist", "hip"];

/** Keeps what was typed when the Units switch flips: converts every filled field. */
function convert(form, to) {
  const put = (name, v, digits) => {
    const el = form.elements[name];
    if (el && Number.isFinite(v)) el.value = (Math.round(v * 10 ** digits) / 10 ** digits).toLocaleString(LANG, { useGrouping: false, maximumFractionDigits: digits });
  };
  for (const name of WEIGHTS) put(name, to === "imperial" ? calc.lbFromKg(value(form, name)) : calc.kgFromLb(value(form, name)), 1);
  for (const name of LENGTHS) put(name, to === "imperial" ? value(form, name) / 2.54 : calc.cmFromIn(value(form, name)), 1);
  if (!form.elements.heightCm) return;
  if (to === "imperial") {
    const total = Math.round(value(form, "heightCm") / 2.54);
    if (Number.isFinite(total)) { put("heightFt", Math.floor(total / 12), 0); put("heightIn", total % 12, 0); }
  } else {
    const h = heightCm(form, "imperial");
    if (h > 0) put("heightCm", h, 0);
  }
}

function layout(form) {
  const units = choice(form, "units");
  const method = choice(form, "method");
  const sex = choice(form, "sex");
  form.querySelectorAll("[data-show]").forEach((el) => { el.hidden = el.dataset.show !== units; });
  form.querySelectorAll("[data-method]").forEach((el) => {
    el.hidden = (method && el.dataset.method !== method) || (el.dataset.sex && el.dataset.sex !== sex);
  });
  form.querySelectorAll(".calc-unit[data-metric]").forEach((el) => {
    el.textContent = units === "imperial" ? el.dataset.imperial : el.dataset.metric;
  });
}

function bmiLine(h, w) {
  const b = calc.bmi(h, w);
  return Number.isFinite(b) && b > 8 && b < 90 ? [t("calc.bmiLine", { bmi: fmt(b, 1), category: cat(calc.bmiCategory(b)) })] : [];
}

// Strength standards: data/strength-standards.json (tools/strength_data.py), loaded only on a page with that calculator.
const STRENGTH = document.querySelector('form[data-calc="strength"]')
  ? await fetch(new URL("../data/strength-standards.json", import.meta.url)).then((r) => (r.ok ? r.json() : null)).catch(() => null)
  : null;
const weightText = (n) => fmt(n, n % 1 ? 1 : 0);
/** A weight for the strength output and tables: kg to the nearest 2.5, lb to the nearest 5. */
const plateRound = (kgValue, units) => (units === "imperial" ? Math.round(calc.lbFromKg(kgValue) / 5) * 5 : Math.round(kgValue / 2.5) * 2.5);
function rangeText(lo, hi, units) {
  const unit = units === "imperial" ? "lb" : "kg";
  const show = (v) => fmt(units === "imperial" ? Math.round(calc.lbFromKg(v)) : v);
  if (lo === null) return t("calc.rangeUnder", { hi: show(hi), unit });
  if (hi === null) return t("calc.rangeOver", { lo: show(lo), unit });
  return t("calc.rangeBetween", { lo: show(lo), hi: show(hi), unit });
}
/** The standards tables of the page follow the Units switch (they are written in kg by tools/strength.py). */
function strengthTables(units) {
  document.querySelectorAll(".std-table [data-kg]").forEach((td) => { td.textContent = weightText(plateRound(Number(td.dataset.kg), units)); });
  document.querySelectorAll(".std-table [data-range]").forEach((th) => {
    const edge = (name) => (th.dataset[name] === undefined ? null : Number(th.dataset[name]));
    const show = (v) => (v === null || units !== "imperial" ? v : Math.round(calc.lbFromKg(v)));
    th.textContent = calc.rangeShort(show(edge("lo")), show(edge("hi")));
  });
  document.querySelectorAll(".std-table [data-unit]").forEach((el) => { el.textContent = units === "imperial" ? "lb" : "kg"; });
}

const RATE = { loseFat: 2.0, buildMuscle: 1.8, getStronger: 1.8, stayFit: 1.6 };

const RENDER = {
  bmi(form) {
    const units = choice(form, "units");
    const h = heightCm(form, units);
    const w = kg(form, "weight", units);
    const b = calc.bmi(h, w);
    if (!(Number.isFinite(b) && b > 8 && b < 90)) return "";
    const range = calc.healthyWeightRange(h);
    const unit = units === "imperial" ? "lb" : "kg";
    const show = (v) => fmt(units === "imperial" ? calc.lbFromKg(v) : v, 1);
    return big(fmt(b, 1), t("calc.bmiLabel"), cat(calc.bmiCategory(b))) +
      list(range ? [t("calc.healthyRange", { low: show(range.low), high: show(range.high), unit })] : []);
  },
  protein(form) {
    const units = choice(form, "units");
    const goal = form.elements.goal.value;
    const g = calc.proteinGrams(kg(form, "weight", units), goal);
    if (g === null) return "";
    const meals = Number(form.elements.meals.value);
    return big(t("calc.grams", { n: fmt(g) }), t("calc.proteinPerDay")) +
      list([t("calc.perMeal", { g: fmt(Math.round(g / meals)), meals }), t("calc.perKg", { rate: fmt(RATE[goal], 1) })]);
  },
  plates(form) {
    const unit = choice(form, "units") === "imperial" ? "lb" : "kg";
    const target = value(form, "target");
    const bar = Number(unit === "lb" ? form.elements.barLb.value : form.elements.barKg.value);
    if (!Number.isFinite(target)) return "";
    const r = calc.plates(target, bar, unit);
    if (!r) return hint(t("calc.lighterThanBar"));
    const w = (n) => n.toLocaleString(LANG, { maximumFractionDigits: 2 }); // 2.5 and 1.25, never 2.50
    const sideText = r.perSide.length ? r.perSide.map((p) => t("calc.weightUnit", { n: w(p), unit })).join(" + ") : t("calc.justBar");
    const lines = [t("calc.loaded", { total: w(r.loaded), unit })];
    if (r.loaded < target) lines.push(t("calc.closest", { total: w(r.loaded), diff: w(Math.round((target - r.loaded) * 100) / 100), unit }));
    return big(sideText, r.perSide.length ? t("calc.perSide") : "") + list(lines);
  },
  bodyfat(form) {
    const units = choice(form, "units");
    const sex = choice(form, "sex");
    const h = heightCm(form, units);
    const w = kg(form, "weight", units);
    let main = "";
    if (choice(form, "method") === "tape") {
      if (sex === "unspecified") {
        main = hint(t("calc.tapeNeedsSex"));
      } else {
        const pct = calc.bodyFatNavy({ sex, heightCm: h, neckCm: cm(form, "neck", units), waistCm: cm(form, "waist", units), hipCm: cm(form, "hip", units) });
        if (pct !== null) main = big(t("calc.percent", { n: fmt(pct, 1) }), t("calc.bodyFat"), cat(calc.bodyFatCategory(sex, pct)));
      }
    } else {
      const age = value(form, "age");
      if (age < 18) main = hint(t("calc.adultsEstimate"));
      const pct = calc.bodyFatBmi({ sex, ageYears: age, heightCm: h, weightKg: w });
      if (pct !== null) main = big(t("calc.about", { n: fmt(pct) }), t("calc.bodyFat"), cat(calc.bodyFatCategory(sex, pct)));
    }
    const lines = bmiLine(h, w);
    return main || lines.length ? main + list(lines) : "";
  },
  calories(form) {
    const units = choice(form, "units");
    const age = value(form, "age");
    if (age < 18) return hint(t("calc.adultsCalculator"));
    const w = kg(form, "weight", units);
    const goal = form.elements.goal.value;
    const r = calc.calorieTarget({ sex: choice(form, "sex"), ageYears: age, heightCm: heightCm(form, units), weightKg: w,
      trainingDays: Number(form.elements.trainingDays.value), goal });
    if (!r) return "";
    const m = calc.macros(r.kcal, w, goal);
    const notes = [];
    if (r.floorApplied) notes.push(t("calc.floor", { n: fmt(r.kcal) }));
    if (r.deficitSkipped) notes.push(t("calc.lowBmi"));
    return big(t("calc.kcal", { n: fmt(r.kcal) }), t("calc.perDay")) +
      `<div class="calc-macros">${[["protein", m.protein], ["carbs", m.carbs], ["fat", m.fat]].map(([k, g]) => `<div><strong>${t("calc.grams", { n: fmt(g) })}</strong><span>${t(`calc.${k}`)}</span></div>`).join("")}</div>` +
      list([t("calc.maintenance", { n: fmt(r.maintenanceKcal) }), t("calc.bmr", { n: fmt(r.bmrKcal) }), ...notes]);
  },
  strength(form) {
    const units = choice(form, "units");
    const unit = units === "imperial" ? "lb" : "kg";
    const bodyweightKg = kg(form, "bodyweight", units);
    const lifted = value(form, "lifted");
    const repsIn = value(form, "reps");
    if (!Number.isFinite(bodyweightKg) || !Number.isFinite(lifted)) return "";
    if (Number.isFinite(repsIn) && !(Number.isInteger(repsIn) && repsIn >= 1 && repsIn <= 12)) return hint(t("calc.repsRange"));
    if (!(bodyweightKg >= 30 && bodyweightKg <= 250)) return hint(t("calc.bodyweightRange"));
    if (!STRENGTH) return hint(t("calc.dataError"));
    const reps = Number.isFinite(repsIn) ? repsIn : 1;
    const max = calc.oneRepMax(lifted, reps);
    if (!max) return "";
    const oneRmKg = units === "imperial" ? calc.kgFromLb(max.epley) : max.epley;
    const sex = choice(form, "sex");
    const r = calc.strengthLevel(STRENGTH, { sex, lift: form.elements.lift.value, bodyweightKg, oneRmKg });
    if (!r) return "";
    const w = (kgValue) => t("calc.weightUnit", { n: weightText(plateRound(kgValue, units)), unit });
    const amount = r.below ? t("calc.under1") : r.above ? t("calc.over99") : t("calc.percent", { n: fmt(Math.min(99, Math.max(1, Math.round(r.percentile)))) });
    const group = t(sex === "female" ? "calc.groupFemale" : "calc.groupMale", { range: rangeText(r.range.lo, r.range.hi, units) });
    const mine = t("calc.weightUnit", { n: weightText(Math.round(max.epley * 10) / 10), unit });
    const lines = [
      reps > 1 ? t("calc.estimatedLine", { value: mine, reps }) : t("calc.oneRmLine", { value: mine }),
      t("calc.multipleLine", { n: fmt(r.multiple, 2) }),
      t("calc.medianLine", { value: w(r.median) }),
    ];
    if (r.next) lines.push(t("calc.nextLine", { value: w(r.next.kg), pct: r.next.pct }));
    if (r.below) lines.push(t("calc.belowNote"));
    return big(amount, t("calc.liftLess"), group) + list(lines);
  },
  onerm(form) {
    const unit = choice(form, "units") === "imperial" ? "lb" : "kg";
    const reps = value(form, "reps");
    if (Number.isFinite(reps) && !(Number.isInteger(reps) && reps >= 1 && reps <= 12)) return hint(t("calc.repsRange"));
    const r = calc.oneRepMax(value(form, "lifted"), reps);
    if (!r) return "";
    const rows = calc.percentTable(r.epley, unit)
      .map((row) => `<tr><td>${t("calc.percent", { n: row.pct })}</td><td>${t("calc.weightUnit", { n: fmt(row.weight, row.weight % 1 ? 1 : 0), unit })}</td><td>${fmt(row.reps)}</td></tr>`).join("");
    return big(t("calc.weightUnit", { n: fmt(r.epley, 1), unit }), t("calc.oneRm")) + list([t("calc.brzycki", { value: t("calc.weightUnit", { n: fmt(r.brzycki, 1), unit }) })]) +
      `<table class="calc-table"><caption>${t("calc.tableCaption")}</caption><thead><tr><th scope="col">${t("calc.tablePct")}</th><th scope="col">${t("calc.tableWeight")}</th><th scope="col">${t("calc.tableReps")}</th></tr></thead><tbody>${rows}</tbody></table>`;
  },
};

for (const form of document.querySelectorAll("form[data-calc]")) {
  const out = form.closest(".calc").querySelector(".calc-out");
  const empty = out.innerHTML;
  // US units by default only on the English page in a US-English browser; metric everywhere else
  if (LANG === "en" && (navigator.language || "").toLowerCase() === "en-us") {
    const us = form.querySelector('input[name="units"][value="imperial"]');
    if (us) us.checked = true;
  }
  form.dataset.units = choice(form, "units");
  const update = () => {
    const units = choice(form, "units");
    if (units !== form.dataset.units) { convert(form, units); form.dataset.units = units; }
    layout(form);
    strengthTables(units);
    out.innerHTML = RENDER[form.dataset.calc](form) || empty;
  };
  form.addEventListener("input", update);
  form.addEventListener("change", update);
  form.addEventListener("submit", (event) => event.preventDefault());
  update();
}
