"""Calculators: body fat and BMI, calories and macros, one-rep max (owner request 2026-11-29).

The math lives in js/calc.mjs (tested by tools/test_calc.mjs with node); js/calculators.mjs reads the forms. The calorie, macro and
BMI body-fat rules are the Gym Twins app's own, so the site and the app give the same numbers. Every fact about the app here is also
on the home page or the support page (same rule as tools/guides.py); change them together.
"""
import i18n
from layout import e, head, navbar, footer, store_badge, breadcrumbs, frames, link, ui, SITE
from guides import faq_ld, twin, cta

ACE_TABLE = """<table class="calc-table"><caption>Body fat ranges (American Council on Exercise)</caption>
<thead><tr><th scope="col">Range</th><th scope="col">Men</th><th scope="col">Women</th></tr></thead>
<tbody><tr><th scope="row">Essential fat</th><td>2-5%</td><td>10-13%</td></tr><tr><th scope="row">Athletes</th><td>6-13%</td><td>14-20%</td></tr>
<tr><th scope="row">Fitness</th><td>14-17%</td><td>21-24%</td></tr><tr><th scope="row">Average</th><td>18-24%</td><td>25-31%</td></tr>
<tr><th scope="row">Obese</th><td>25% and up</td><td>32% and up</td></tr></tbody></table>"""

ACTIVITY_TABLE = """<table class="calc-table"><caption>Activity factor by training days</caption>
<thead><tr><th scope="col">Training days a week</th><th scope="col">Factor</th></tr></thead>
<tbody><tr><td>0</td><td>1.2</td></tr><tr><td>1-2</td><td>1.375</td></tr><tr><td>3-4</td><td>1.55</td></tr><tr><td>5-6</td><td>1.725</td></tr><tr><td>7</td><td>1.8</td></tr></tbody></table>"""

def L(lang, key, english):
    return e(ui(lang, f"ui.calc.{key}", english))


def seg(lang, legend_key, legend, name, options, checked):
    opts = "".join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v == checked else ""}><span>{L(lang, k, t)}</span></label>'
                   for v, k, t in options)
    return f'<fieldset class="calc-seg"><legend>{L(lang, legend_key, legend)}</legend>{opts}</fieldset>'


def units(lang, short=False):
    if short:
        return seg(lang, "units", "Units", "units", [("metric", "kg", "kg"), ("imperial", "lb", "lb")], "metric")
    return seg(lang, "units", "Units", "units", [("metric", "metric", "Metric (kg, cm)"), ("imperial", "us", "US (lb, in)")], "metric")


def sex(lang):
    return seg(lang, "sex", "Sex", "sex", [("male", "male", "Male"), ("female", "female", "Female"), ("unspecified", "unspecified", "Prefer not to say")], "male")


def num(lang, name, key, label, unit_metric, unit_imperial, extra=""):
    """A number field whose unit suffix follows the Units switch."""
    return (f'<div class="calc-field"{extra}><label for="{name}">{L(lang, key, label)}</label><div class="calc-input">'
            f'<input id="{name}" name="{name}" type="text" inputmode="decimal" autocomplete="off">'
            f'<span class="calc-unit" data-metric="{unit_metric}" data-imperial="{unit_imperial}">{unit_metric}</span></div></div>')


def height(lang):
    return (f'<div class="calc-field"><label for="heightCm">{L(lang, "height", "Height")}</label>'
            '<div class="calc-input" data-show="metric"><input id="heightCm" name="heightCm" type="text" inputmode="decimal" autocomplete="off"><span class="calc-unit">cm</span></div>'
            '<div class="calc-input calc-input--pair" data-show="imperial" hidden>'
            f'<input id="heightFt" name="heightFt" type="text" inputmode="numeric" autocomplete="off" aria-label="{L(lang, "heightFt", "Height, feet")}"><span class="calc-unit">ft</span>'
            f'<input name="heightIn" type="text" inputmode="decimal" autocomplete="off" aria-label="{L(lang, "heightIn", "Height, inches")}"><span class="calc-unit">in</span></div></div>')


def age(lang, extra=""):
    return (f'<div class="calc-field"{extra}><label for="age">{L(lang, "age", "Age")}</label><div class="calc-input"><input id="age" name="age" type="text" '
            f'inputmode="numeric" autocomplete="off"><span class="calc-unit">{L(lang, "years", "years")}</span></div></div>')


def goals(lang):
    opts = [("buildMuscle", "goalBuild", "Build muscle"), ("loseFat", "goalLose", "Lose fat"), ("getStronger", "goalStronger", "Get stronger"), ("stayFit", "goalFit", "Stay fit")]
    return (f'<div class="calc-field"><label for="goal">{L(lang, "goal", "Goal")}</label><select id="goal" name="goal">'
            + "".join(f'<option value="{v}"{" selected" if v == "stayFit" else ""}>{L(lang, k, t)}</option>' for v, k, t in opts) + "</select></div>")


def days(lang):
    return (f'<div class="calc-field"><label for="trainingDays">{L(lang, "days", "Training days a week")}</label><select id="trainingDays" name="trainingDays">'
            + "".join(f'<option value="{d}"{" selected" if d == 3 else ""}>{d}</option>' for d in range(8)) + '</select></div>')


def form(kind, lang):
    if kind == "bodyfat":
        method = seg(lang, "method", "Method", "method", [("tape", "tape", "Tape measure"), ("bmi", "hw", "Height and weight")], "tape")
        fields = (age(lang, ' data-method="bmi" hidden') + height(lang) + num(lang, "weight", "weight", "Weight", "kg", "lb")
                  + num(lang, "neck", "neck", "Neck", "cm", "in", ' data-method="tape"') + num(lang, "waist", "waist", "Waist", "cm", "in", ' data-method="tape"')
                  + num(lang, "hip", "hips", "Hips", "cm", "in", ' data-method="tape" data-sex="female" hidden'))
        return f'<form class="calc-form" data-calc="bodyfat" novalidate>{units(lang)}{method}{sex(lang)}<div class="calc-grid">{fields}</div></form>'
    if kind == "calories":
        fields = age(lang) + height(lang) + num(lang, "weight", "weight", "Weight", "kg", "lb") + days(lang) + goals(lang)
        return f'<form class="calc-form" data-calc="calories" novalidate>{units(lang)}{sex(lang)}<div class="calc-grid">{fields}</div></form>'
    if kind == "bmi":
        fields = height(lang) + num(lang, "weight", "weight", "Weight", "kg", "lb")
        return f'<form class="calc-form" data-calc="bmi" novalidate>{units(lang)}<div class="calc-grid">{fields}</div></form>'
    if kind == "protein":
        meals = (f'<div class="calc-field"><label for="meals">{L(lang, "meals", "Meals a day")}</label><select id="meals" name="meals">'
                 + "".join(f'<option value="{m}"{" selected" if m == 4 else ""}>{m}</option>' for m in (3, 4, 5)) + '</select></div>')
        fields = num(lang, "weight", "weight", "Weight", "kg", "lb") + goals(lang) + meals
        return f'<form class="calc-form" data-calc="protein" novalidate>{units(lang)}<div class="calc-grid">{fields}</div></form>'
    if kind == "plates":
        bar = (f'<div class="calc-field"><label for="barKg">{L(lang, "bar", "Bar")}</label>'
               '<select id="barKg" name="barKg" data-show="metric">' + "".join(f'<option value="{b}"{" selected" if b == 20 else ""}>{b} kg</option>' for b in (20, 15, 10)) + '</select>'
               f'<select name="barLb" data-show="imperial" hidden aria-label="{L(lang, "bar", "Bar")}">' + "".join(f'<option value="{b}"{" selected" if b == 45 else ""}>{b} lb</option>' for b in (45, 35, 25)) + '</select></div>')
        fields = num(lang, "target", "target", "Target weight", "kg", "lb") + bar
        return f'<form class="calc-form" data-calc="plates" novalidate>{units(lang, short=True)}<div class="calc-grid">{fields}</div></form>'
    reps = (f'<div class="calc-field"><label for="reps">{L(lang, "reps", "Reps")}</label><div class="calc-input"><input id="reps" name="reps" type="text" '
            'inputmode="numeric" autocomplete="off"><span class="calc-unit">1-12</span></div></div>')
    fields = num(lang, "lifted", "lifted", "Weight lifted", "kg", "lb") + reps
    return f'<form class="calc-form" data-calc="onerm" novalidate>{units(lang, short=True)}<div class="calc-grid">{fields}</div></form>'


CALCS = [
    {
        "slug": "body-fat-calculator",
        "name": "Body fat calculator",
        "title": "Body Fat Calculator: Tape Measure or Height and Weight",
        "desc": "Free body fat calculator with two methods: the US Navy tape measure method and a height-and-weight estimate. Also shows your BMI and what the numbers mean.",
        "kicker": "Calculator",
        "h1": "Body fat calculator",
        "twin": ("twin-lv4-flex", "A level 4 twin flexing"),
        "answer": "Pick a method. The tape measure method (US Navy) uses your height, neck and waist, plus your hips for women, and is usually the closer of the two. The height and weight method estimates body fat from your BMI, age and sex: it's quick, but it can't tell muscle from fat. Both give an estimate, not a measurement.",
        "form": "bodyfat",
        "sections": [
            ("How to measure for the tape method", "<ul><li><strong>Neck:</strong> just below the Adam's apple, with the tape sloping slightly down to the front.</li><li><strong>Waist:</strong> men at the navel; women at the narrowest point, usually above the navel.</li><li><strong>Hips</strong> (women): at the widest point of the buttocks.</li><li>Keep the tape snug but not pressing into the skin, stand relaxed and don't pull your stomach in.</li><li>Measure in the morning before you eat, take each reading twice and use the average.</li></ul>"),
            ("What the result means", f"<p>Body fat ranges are wide, and a number in the middle of the table is normal. Use the same method each time and watch the trend over a few weeks rather than a single reading.</p>{ACE_TABLE}"),
            ("BMI and its limits", "<p>BMI is your weight in kilograms divided by your height in metres squared. The World Health Organization calls under 18.5 underweight, 18.5 to 24.9 a healthy weight, 25 to 29.9 overweight and 30 or more obesity. BMI can't see muscle: a lifter with a lot of it can read overweight at a low body fat, which is why the tape method is the better choice if you train.</p>"),
            ("Body fat in Gym Twins", "<p>When you set up Gym Twins, it asks whether you know your body fat. Pick one of four ranges, choose I don't know, or tap Calculate for me, which uses the same height and weight method as this page and needs you to be 18 or over.</p>"),
        ],
        "faq": [
            ("How accurate is a body fat calculator?", "It gives an estimate. The tape method is usually closer than a height and weight estimate, and both are best used to follow a trend with the same method each time."),
            ("Which body fat method should I use?", "If you lift or carry a lot of muscle, use the tape measure method. The height and weight method is quicker but reads high for muscular people."),
            ("What is a healthy body fat percentage?", "The American Council on Exercise puts average at 18-24% for men and 25-31% for women, and fitness at 14-17% for men and 21-24% for women."),
        ],
        "links": [("calorie-calculator/", "Calorie and macro calculator"), ("gym-app-for-beginners/", "A simple gym app for beginners"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "calorie-calculator",
        "name": "Calorie and macro calculator",
        "title": "Calorie Calculator for Gym Training: TDEE and Macros",
        "desc": "Work out your daily calories and your protein, carbs and fat from your training days and goal, with the Mifflin-St Jeor formula the Gym Twins app also uses.",
        "kicker": "Calculator",
        "h1": "Calorie and macro calculator for gym training",
        "twin": ("twin-lv3-idle", "A level 3 twin ready to eat"),
        "answer": "Your daily calories start from your resting energy (BMR, from the Mifflin-St Jeor formula), multiplied by how many days a week you train, then adjusted for your goal: 10% more to build muscle, 15% less to lose fat. Protein follows your body weight, fat is a quarter of the calories and carbs fill the rest. It's the same method the Gym Twins app uses for its daily target.",
        "form": "calories",
        "sections": [
            ("How the number is worked out", f"<p><strong>BMR</strong> (Mifflin-St Jeor): 10 × weight in kg + 6.25 × height in cm − 5 × age, plus 5 for men or minus 161 for women. Without a sex it uses the midpoint, minus 78.</p><p><strong>Maintenance (TDEE)</strong> is BMR times an activity factor from your training days:</p>{ACTIVITY_TABLE}<p><strong>Your target</strong> is maintenance times 1.10 to build muscle, 1.05 to get stronger, 0.85 to lose fat or 1.0 to stay fit, rounded to the nearest 10 calories.</p>"),
            ("Built-in safety rails", "<ul><li>The target never goes below 1,200 calories a day for women and 1,500 for everyone else.</li><li>With a BMI under 18.5, the lose fat goal keeps you at maintenance instead of a deficit.</li><li>It's for adults 18 and over. It isn't medical advice: if you are pregnant, have a medical condition or a history of disordered eating, talk to a doctor or dietitian first.</li></ul>"),
            ("Protein, carbs and fat", "<ul><li><strong>Protein:</strong> 2.0 g per kg of body weight to lose fat, 1.8 g to build muscle or get stronger, 1.6 g to stay fit.</li><li><strong>Fat:</strong> a quarter of your calories.</li><li><strong>Carbs:</strong> whatever calories are left.</li></ul>"),
            ("Check it after two weeks", "<p>Any formula is a starting point. Weigh yourself a few mornings a week and look at the average. If it isn't moving the way you want after two weeks, change your daily calories by 100 to 200 and check again.</p>"),
            ("Calories in Gym Twins", "<p>The Food tab in Gym Twins sets a daily calorie target with this formula, from your profile and the training days in your plan, with protein, carbs and fat goals beside it. You can snap a meal for a calorie and macro estimate or add meals by hand. Food is for ages 18 and up, and its numbers are estimates.</p>"),
        ],
        "faq": [
            ("What is TDEE?", "Total daily energy expenditure: the calories you burn in a day, your resting energy (BMR) times an activity factor. Eating about that much keeps your weight steady."),
            ("How many calories do I need to build muscle?", "A small surplus works for most people. This calculator adds 10% to your maintenance calories for the build muscle goal."),
            ("Why won't the calculator go below 1,200 calories?", "Very low intakes are hard to sustain and can be unsafe without supervision, so the target stops at 1,200 calories a day for women and 1,500 for everyone else."),
        ],
        "links": [("body-fat-calculator/", "Body fat calculator"), ("one-rep-max-calculator/", "One-rep max calculator"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "one-rep-max-calculator",
        "name": "One-rep max calculator",
        "title": "One Rep Max Calculator: Estimate Your 1RM Safely",
        "desc": "Estimate your one-rep max from a set of 1 to 12 reps with the Epley and Brzycki formulas, and get training weights from 55% to 100%.",
        "kicker": "Calculator",
        "h1": "One-rep max calculator",
        "twin": ("twin-lv5-flex", "A level 5 twin flexing"),
        "answer": "Enter a weight and how many clean reps you did with it, up to 12. The calculator estimates the most you could lift once with the Epley formula, with Brzycki for comparison, then lists training weights from 55% to 100% of it with the reps to expect. You never have to test a true max to use it.",
        "form": "onerm",
        "sections": [
            ("How it's calculated", "<ul><li><strong>Epley:</strong> weight × (1 + reps ÷ 30).</li><li><strong>Brzycki:</strong> weight × 36 ÷ (37 − reps).</li></ul><p>The two agree closely at low reps and drift apart as the reps go up. Past about 12 reps neither is reliable, so the calculator stops there. A set of 3 to 6 reps gives the best estimate.</p>"),
            ("Get a good input", "<p>Use a recent set with good form that ended close to failure, with one or two reps left at most. Count the bar: the weight is everything you lifted, bar and plates. Work out each lift on its own; a bench press max says nothing about your squat.</p>"),
            ("Using the percentages", "<ul><li><strong>85-95%</strong> for 1 to 5 reps: strength.</li><li><strong>65-80%</strong> for 6 to 12 reps: building muscle.</li><li><strong>50-60%</strong>: warm-ups, technique and speed work.</li></ul><p>Train heavy sets with a spotter or safety arms, and stop if something hurts.</p>"),
            ("Your lifts in Gym Twins", "<p>Gym Twins doesn't estimate a one-rep max. In a live workout you log the weight and reps of each set, and when you start a program day it starts from the sets you logged last time, so you can see what to beat.</p>"),
        ],
        "faq": [
            ("How accurate is a one-rep max calculator?", "It's an estimate that is usually close for sets of 3 to 6 reps and gets less reliable as reps go up. Your real max also depends on the day, sleep and technique."),
            ("Should I test my real one-rep max?", "You don't need to. Training from an estimated max works well, and it avoids the risk of a true max attempt. If you do test one, use a spotter or safety arms."),
            ("Does the weight include the bar?", "Yes. Enter the total weight you lifted, bar and plates together."),
        ],
        "links": [("structured-workout-program/", "Random workouts or a structured program?"), ("workout-app-kg-lbs/", "Switching between kg and lb"), ("contact.html", "Support and FAQ"), ("strength-standards/", "Strength standards: how strong am I?")],
    },
    {
        "slug": "bmi-calculator",
        "name": "BMI calculator",
        "title": "BMI Calculator: Body Mass Index and Healthy Weight",
        "desc": "Work out your BMI in kg and cm or lb and inches, see the WHO category and the healthy weight range for your height, plus what BMI misses if you lift.",
        "kicker": "Calculator",
        "h1": "BMI calculator",
        "twin": ("twin-lv1-idle", "A level 1 twin standing ready"),
        "answer": "BMI is your weight in kilograms divided by your height in metres squared. The World Health Organization calls 18.5 to 24.9 a healthy weight for adults. This calculator shows your BMI, its category and the weight range that gives a healthy BMI at your height. BMI can't tell muscle from fat, so if you lift, check your body fat too.",
        "form": "bmi",
        "sections": [
            ("BMI categories for adults", "<table class=\"calc-table\"><caption>World Health Organization</caption><thead><tr><th scope=\"col\">BMI</th><th scope=\"col\">Category</th></tr></thead><tbody><tr><td>Under 18.5</td><td>Underweight</td></tr><tr><td>18.5 to 24.9</td><td>Healthy weight</td></tr><tr><td>25 to 29.9</td><td>Overweight</td></tr><tr><td>30 and over</td><td>Obesity</td></tr></tbody></table>"),
            ("What BMI misses", "<ul><li><strong>Muscle.</strong> BMI only sees weight, so a lifter with a lot of muscle can read overweight at a low body fat.</li><li><strong>Where fat sits.</strong> Two people with the same BMI can carry fat very differently.</li><li><strong>Age and life stage.</strong> These categories are for adults. Children and teens need age- and sex-specific charts, and BMI doesn't apply in pregnancy.</li></ul>"),
            ("BMI or body fat?", "<p>Use BMI for a quick check and to follow a trend. If you train with weights, a <a href=\"../body-fat-calculator/\">body fat estimate</a> from tape measurements says more about your progress than BMI does.</p>"),
            ("BMI in Gym Twins", "<p>When you set up Gym Twins, Calculate for me estimates your body fat from your height, weight and age, and that estimate starts from the same BMI. It is for ages 18 and up.</p>"),
        ],
        "faq": [
            ("What is a healthy BMI?", "For adults, the World Health Organization puts a healthy BMI at 18.5 to 24.9."),
            ("Is BMI accurate if I lift weights?", "Not very. Muscle is heavy, so BMI can read overweight for someone with little body fat. A body fat estimate from tape measurements is a better check."),
            ("Can children use this BMI calculator?", "No. Children and teens need BMI charts for their age and sex. This calculator is for adults."),
        ],
        "links": [("body-fat-calculator/", "Body fat calculator"), ("calorie-calculator/", "Calorie and macro calculator"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "protein-calculator",
        "name": "Protein calculator",
        "title": "Protein Calculator: How Much Protein You Need a Day",
        "desc": "Daily protein for your body weight and goal, from 1.6 to 2.0 g per kg, split across your meals. The same rule the Gym Twins app uses for its protein goal.",
        "kicker": "Calculator",
        "h1": "Protein calculator",
        "twin": ("twin-lv3-flex", "A level 3 twin flexing"),
        "answer": "Most people who train do well with 1.6 to 2.0 grams of protein per kilogram of body weight a day. This calculator uses the Gym Twins app's rule: 2.0 g per kg to lose fat, 1.8 g to build muscle or get stronger and 1.6 g to stay fit, and splits the total across your meals.",
        "form": "protein",
        "sections": [
            ("Protein by goal", "<table class=\"calc-table\"><caption>Grams of protein a day</caption><thead><tr><th scope=\"col\">Goal</th><th scope=\"col\">Per kg of body weight</th><th scope=\"col\">Per lb</th></tr></thead><tbody><tr><td>Lose fat</td><td>2.0 g</td><td>0.91 g</td></tr><tr><td>Build muscle</td><td>1.8 g</td><td>0.82 g</td></tr><tr><td>Get stronger</td><td>1.8 g</td><td>0.82 g</td></tr><tr><td>Stay fit</td><td>1.6 g</td><td>0.73 g</td></tr></tbody></table><p>A fat-loss diet gets the most, because protein helps you keep muscle while you eat less.</p>"),
            ("Spread it over the day", "<p>Splitting your protein over three to five meals makes the total easier to reach than one or two big servings. Each meal then lands somewhere between about 25 and 50 grams for most people.</p>"),
            ("When to be careful", "<p>These amounts are common for healthy adults who train. If you have kidney disease or another medical condition, or you are pregnant, ask your doctor or a dietitian first. This is an estimate, not medical advice.</p>"),
            ("Protein in Gym Twins", "<p>The Food tab in Gym Twins sets your daily protein goal with this same rule, next to your calorie target, carbs and fat. Food is for ages 18 and up.</p>"),
        ],
        "faq": [
            ("How much protein do I need to build muscle?", "About 1.8 g per kg of body weight a day, the rule Gym Twins uses. That is about 144 g a day for someone who weighs 80 kg."),
            ("Can I eat too much protein?", "For healthy adults, intakes in this range are common. If you have kidney disease or another condition, ask your doctor first."),
            ("Should I use my current weight or my goal weight?", "This calculator uses your current body weight, as the Gym Twins app does."),
        ],
        "links": [("calorie-calculator/", "Calorie and macro calculator"), ("body-fat-calculator/", "Body fat calculator"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "plate-calculator",
        "name": "Plate calculator",
        "title": "Plate Calculator: Which Plates to Load on the Bar",
        "desc": "Enter the weight you want and your bar, and see which plates go on each side, in kg or lb. Works with standard gym plates from 1.25 kg or 2.5 lb.",
        "kicker": "Calculator",
        "h1": "Plate calculator",
        "twin": ("twin-lv4-idle", "A level 4 twin ready to lift"),
        "answer": "Take away the bar, halve what is left, and load the largest plates first. Enter your target and your bar and this calculator lists the plates for each side, in kilograms or pounds. If standard plates can't make the exact weight, it shows the closest load under it.",
        "form": "plates",
        "sections": [
            ("How to load a bar", "<ol class=\"ex-steps\"><li>Subtract the bar from your target weight.</li><li>Halve the rest: that is what goes on each side.</li><li>Load the largest plates first, closest to the collar, and the same plates on both sides.</li><li>Lock each side with a collar before you lift.</li></ol>"),
            ("Standard plates and bars", "<ul><li><strong>Kilogram plates:</strong> 25, 20, 15, 10, 5, 2.5 and 1.25 kg.</li><li><strong>Pound plates:</strong> 45, 35, 25, 10, 5 and 2.5 lb.</li><li><strong>Bars:</strong> a men's Olympic bar is 20 kg (about 44 lb), a women's 15 kg; many US gyms use 45 lb bars. Check yours: some gyms have lighter technique bars.</li></ul>"),
            ("Plates in Gym Twins", "<p>In Gym Twins you log the weight and reps of each set, and a program day starts from the sets you logged last time. Use your <a href=\"../one-rep-max-calculator/\">one-rep max</a> to pick the weight, then this page to load it.</p>"),
        ],
        "faq": [
            ("Does the target weight include the bar?", "Yes. Enter the total weight you want to lift, bar and plates together."),
            ("How much does an Olympic bar weigh?", "A men's Olympic bar is 20 kg, about 44 lb, and a women's bar is 15 kg. Many US gyms use 45 lb bars."),
            ("Why can't I load the exact weight?", "The smallest standard plates are 1.25 kg or 2.5 lb, so loads go up in steps of 2.5 kg or 5 lb. The calculator shows the closest load under your target."),
        ],
        "links": [("one-rep-max-calculator/", "One-rep max calculator"), ("workout-app-kg-lbs/", "Switching between kg and lb"), ("contact.html", "Support and FAQ")],
    },
]


BRIDGE = {
    "bodyfat": ("Your body fat in Gym Twins", "When you set up Gym Twins, it asks about your body fat. Calculate for me uses the same height and weight method as this page."),
    "calories": ("Track this target in Gym Twins", "The Food tab in Gym Twins sets your daily calorie target with this same formula, from your profile and the training days in your plan, with protein, carbs and fat goals beside it."),
    "onerm": ("Beat your last sets in Gym Twins", "In Gym Twins you log the weight and reps of every set, and a program day starts from the sets you logged last time."),
    "bmi": ("Your body in Gym Twins", "When you set up Gym Twins, Calculate for me estimates your body fat from your height, weight and age, starting from the same BMI."),
    "protein": ("Track protein in Gym Twins", "The Food tab in Gym Twins sets your daily protein goal with this same rule, next to your calorie target, carbs and fat."),
    "plates": ("Log it in Gym Twins", "In Gym Twins you log the weight and reps of each set, and a program day starts from the sets you logged last time."),
    "strength": ("Get stronger with Gym Twins", "In Gym Twins you log the weight and reps of every set, and a program day starts from the sets you logged last time, so you can see what to beat."),
}


def bridge(kind, lang):
    """The calculator-to-app bridge under the result: what the app does with the same numbers, and a store badge whose
    campaign name says which calculator sent the visitor."""
    title, body = BRIDGE[kind]
    return (f'<aside class="calc-bridge card"><div><h2>{L(lang, f"bridge.{kind}.title", title)}</h2>'
            f'<p>{L(lang, f"bridge.{kind}.body", body)}</p></div>{store_badge(1, lang, f"calc-{kind}")}</aside>')


def app_ld(c, lang="en"):
    url = i18n.url(f"{c['slug']}/", lang) if lang != "en" else f"{SITE}{c['slug']}/"
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": c["name"], "url": url, "description": c["desc"],
            "applicationCategory": "HealthApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
            "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}


def page(c, lang="en"):
    en_path = f'{c["slug"]}/'
    c = i18n.localized_page(c, lang)
    sheet, label = c["twin"]
    sections = "".join(f'<section class="ex-block card"><h2>{e(h)}</h2>{body}</section>' for h, body in c["sections"])
    faq = "".join(f'<details class="card"><summary>{e(q)}</summary><div class="faq-answer"><p>{e(ans)}</p></div></details>' for q, ans in c["faq"])
    more = "".join(f'<li><a href="{link(lang, 1, href)}">{e(text)}</a></li>' for href, text in c["links"])
    home, calcs = ui(lang, "ui.home", "Home"), ui(lang, "ui.calculators", "Calculators")
    hub_url = i18n.url("calculators/", lang) if lang != "en" else f"{SITE}calculators/"
    ld = [app_ld(c, lang), faq_ld(c["faq"]), breadcrumbs([(home, i18n.home_url(lang)), (calcs, hub_url), (c["name"], None)])]
    body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="{ui(lang, "ui.breadcrumb", "Breadcrumb")}"><a href="{link(lang, 1, "")}">{home}</a> / <a href="{link(lang, 1, "calculators/")}">{calcs}</a></nav>
        <header class="ex-head">
          <div class="ex-art card guide-twin">{twin(sheet, label, lang)}</div>
          <div>
            <span class="section-kicker">{e(c["kicker"])}</span>
            <h1>{e(c["h1"])}</h1>
            <p class="ex-answer">{c["answer"]}</p>
          </div>
        </header>
        <section class="calc card" aria-label="{e(c["name"])}">
        {form(c["form"], lang)}
          <div class="calc-out" aria-live="polite"><p class="calc-hint">{L(lang, "empty", "Fill in the fields to see your result.")}</p></div>
          <noscript><p class="calc-hint">{L(lang, "noscript", "This calculator needs JavaScript.")}</p></noscript>
          <p class="calc-note">{L(lang, "note", "An estimate for adults, not medical advice.")}</p>
        </section>
        {bridge(c["form"], lang)}
        {sections}
        {cta(lang, ct=f"calc-{c['form']}")}
        <section class="faq guide-faq"><h2>{ui(lang, "ui.questions", "Questions")}</h2>{faq}</section>
        <section class="ex-related"><h2>{ui(lang, "ui.readNext", "Read next")}</h2><ul class="guide-links">{more}</ul></section>
      </div>
    </article>
    <script type="module" src="{"../" if lang == "en" else "/"}js/calculators.mjs"></script>
'''
    return head(c["title"], c["desc"], en_path, 1, ld, image=f"Assets/og/{en_path[:-1]}.jpg", lang=lang) + navbar(1, None, lang) + body + footer(1, lang, en_path, strings=("badge.", "calc.", "cat."))


HUB = {
    "title": "Free Gym Calculators: Body Fat, Calories and 1RM | Gym Twins",
    "desc": "Free gym calculators: body fat and BMI, daily calories and macros for your training days and goal, and a one-rep max calculator with training percentages.",
    "h1": "Gym calculators",
    "answer": "Quick numbers for training: your body fat and BMI, how much to eat for your goal, how heavy to go from your one-rep max and how your lifts compare with powerlifters of your bodyweight. Free, in your browser, nothing is sent anywhere.",
    "twin": "A level 2 twin flexing",
    "list": "Calculators",
    "guidesTitle": "Guides",
    "guidesText": 'Want the why behind the numbers? Read the <a href="../guides/">gym guides</a>.',
}


def hub_keys():
    return {f"hub.calculators.{k}": v for k, v in HUB.items()}


def hub(lang="en"):
    h = HUB if lang == "en" else {k: i18n.T(lang)(f"hub.calculators.{k}") for k in HUB}
    if lang != "en":
        h["guidesText"] = i18n.localize_links(h["guidesText"], "calculators/", lang)
    import strength
    calcs = [i18n.localized_page(c, lang) for c in CALCS + [strength.HUB]]
    items = "".join(f'<li><a href="{link(lang, 1, c["slug"] + "/")}">{e(c["name"])}</a><br><span class="hub-desc">{e(c["desc"])}</span></li>' for c in calcs)
    page_url = (lambda s: i18n.url(s, lang)) if lang != "en" else (lambda s: f"{SITE}{s}")
    home = ui(lang, "ui.home", "Home")
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": h["h1"], "url": page_url("calculators/"), "inLanguage": lang,
           "mainEntity": {"@type": "ItemList", "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "url": page_url(f"{c['slug']}/"), "name": c["name"]} for i, c in enumerate(calcs)]}},
          breadcrumbs([(home, i18n.home_url(lang)), (ui(lang, "ui.calculators", "Calculators"), None)])]
    body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="{ui(lang, "ui.breadcrumb", "Breadcrumb")}"><a href="{link(lang, 1, "")}">{home}</a></nav>
        <header class="ex-head">
          <div class="ex-art card guide-twin">{twin("twin-lv2-flex", h["twin"], lang)}</div>
          <div>
            <span class="section-kicker">{ui(lang, "ui.calculators", "Calculators")}</span>
            <h1>{e(h["h1"])}</h1>
            <p class="ex-answer">{h["answer"]}</p>
          </div>
        </header>
        <section class="ex-block card"><h2>{e(h["list"])}</h2><ul class="guide-links">{items}</ul></section>
        <section class="ex-block card"><h2>{e(h["guidesTitle"])}</h2><p>{h["guidesText"]}</p></section>
        {cta(lang, ct="hub-calc")}
      </div>
    </article>
'''
    return head(h["title"], h["desc"], "calculators/", 1, ld, og_type="website", image="Assets/og/calculators.jpg", lang=lang) + navbar(1, None, lang) + body + footer(1, lang, "calculators/")


def generate(root, lang="en"):
    for c in CALCS:
        out = i18n.out_dir(root, f'{c["slug"]}/', lang)
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(c, lang), encoding="utf-8")
    out = i18n.out_dir(root, "calculators/", lang)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(hub(lang), encoding="utf-8")
    return len(CALCS) + 1
