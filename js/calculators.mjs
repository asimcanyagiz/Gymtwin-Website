// Reads the calculator forms and shows the result. The math is in calc.mjs (tested by tools/test_calc.mjs).
// Nothing leaves the browser.
import * as calc from "./calc.mjs";

const fmt = (n, digits = 0) => n.toLocaleString("en-US", { minimumFractionDigits: digits, maximumFractionDigits: digits });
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

const WEIGHTS = ["weight", "lifted"];
const LENGTHS = ["neck", "waist", "hip"];

/** Keeps what was typed when the Units switch flips: converts every filled field. */
function convert(form, to) {
  const put = (name, v, digits) => {
    const el = form.elements[name];
    if (el && Number.isFinite(v)) el.value = String(Math.round(v * 10 ** digits) / 10 ** digits);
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
  return Number.isFinite(b) && b > 8 && b < 90 ? [`BMI ${fmt(b, 1)}: ${calc.bmiCategory(b)}`] : [];
}

const RENDER = {
  bodyfat(form) {
    const units = choice(form, "units");
    const sex = choice(form, "sex");
    const h = heightCm(form, units);
    const w = kg(form, "weight", units);
    let main = "";
    if (choice(form, "method") === "tape") {
      if (sex === "unspecified") {
        main = hint("The tape method has one formula for men and one for women. Choose one, or use the height and weight method.");
      } else {
        const pct = calc.bodyFatNavy({ sex, heightCm: h, neckCm: cm(form, "neck", units), waistCm: cm(form, "waist", units), hipCm: cm(form, "hip", units) });
        if (pct !== null) main = big(`${fmt(pct, 1)}%`, "body fat", calc.bodyFatCategory(sex, pct));
      }
    } else {
      const age = value(form, "age");
      if (age < 18) main = hint("This estimate is for adults 18 and over.");
      const pct = calc.bodyFatBmi({ sex, ageYears: age, heightCm: h, weightKg: w });
      if (pct !== null) main = big(`About ${pct}%`, "body fat", calc.bodyFatCategory(sex, pct));
    }
    const lines = bmiLine(h, w);
    return main || lines.length ? main + list(lines) : "";
  },
  calories(form) {
    const units = choice(form, "units");
    const age = value(form, "age");
    if (age < 18) return hint("This calculator is for adults 18 and over.");
    const w = kg(form, "weight", units);
    const goal = form.elements.goal.value;
    const r = calc.calorieTarget({ sex: choice(form, "sex"), ageYears: age, heightCm: heightCm(form, units), weightKg: w,
      trainingDays: Number(form.elements.trainingDays.value), goal });
    if (!r) return "";
    const m = calc.macros(r.kcal, w, goal);
    const notes = [];
    if (r.floorApplied) notes.push(`Raised to the minimum of ${fmt(r.kcal)} calories a day.`);
    if (r.deficitSkipped) notes.push("Your BMI is under 18.5, so this stays at maintenance instead of a deficit.");
    return big(`${fmt(r.kcal)} kcal`, "a day") +
      `<div class="calc-macros"><div><strong>${m.protein} g</strong><span>Protein</span></div><div><strong>${m.carbs} g</strong><span>Carbs</span></div><div><strong>${m.fat} g</strong><span>Fat</span></div></div>` +
      list([`Maintenance (TDEE): ${fmt(r.maintenanceKcal)} kcal`, `BMR: ${fmt(r.bmrKcal)} kcal`, ...notes]);
  },
  onerm(form) {
    const unit = choice(form, "units") === "imperial" ? "lb" : "kg";
    const reps = value(form, "reps");
    if (Number.isFinite(reps) && !(Number.isInteger(reps) && reps >= 1 && reps <= 12)) return hint("Enter 1 to 12 reps. Past 12, the formulas get unreliable.");
    const r = calc.oneRepMax(value(form, "lifted"), reps);
    if (!r) return "";
    const rows = calc.percentTable(r.epley, unit)
      .map((row) => `<tr><td>${row.pct}%</td><td>${fmt(row.weight, row.weight % 1 ? 1 : 0)} ${unit}</td><td>${row.reps}</td></tr>`).join("");
    return big(`${fmt(r.epley, 1)} ${unit}`, "estimated one-rep max") + list([`Brzycki: ${fmt(r.brzycki, 1)} ${unit}`]) +
      `<table class="calc-table"><caption>Training weights</caption><thead><tr><th scope="col">% of 1RM</th><th scope="col">Weight</th><th scope="col">About this many reps</th></tr></thead><tbody>${rows}</tbody></table>`;
  },
};

for (const form of document.querySelectorAll("form[data-calc]")) {
  const out = form.closest(".calc").querySelector(".calc-out");
  const empty = out.innerHTML;
  if ((navigator.language || "").toLowerCase() === "en-us") {
    const us = form.querySelector('input[name="units"][value="imperial"]');
    if (us) us.checked = true;
  }
  form.dataset.units = choice(form, "units");
  const update = () => {
    const units = choice(form, "units");
    if (units !== form.dataset.units) { convert(form, units); form.dataset.units = units; }
    layout(form);
    out.innerHTML = RENDER[form.dataset.calc](form) || empty;
  };
  form.addEventListener("input", update);
  form.addEventListener("change", update);
  form.addEventListener("submit", (event) => event.preventDefault());
  update();
}
