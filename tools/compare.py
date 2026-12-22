"""Comparison pages and the "What is Gym Twins?" facts page, English only, written so that search engines and AI assistants can quote them.

US and GB come first, so these pages have no translations: they are not in the route map, and only the English guides hub
links to them. Rules:
- other apps are named here (owner decision 2026-12-21); tools/articles.py still never names one
- every fact about another app comes from its own US App Store page or website, linked from the page, with the date it was
  checked (CHECKED). Check them again before changing the date
- each page says that we make Gym Twins, and says plainly when another app is the better choice
- no ratings or review counts, ours or theirs
"""
import config
from layout import e, head, navbar, footer, breadcrumbs, SITE
from guides import faq_ld, twin, cta

PUBLISHED = "2026-12-22"
CHECKED = "December 22, 2026"
STORE_US = "https://apps.apple.com/us/app/id"

APPS = {
    "Hevy": {"url": STORE_US + "1458862350", "site": "https://www.hevyapp.com/"},
    "Strong": {"url": STORE_US + "464254577", "site": "https://www.strong.app/"},
    "Fitbod": {"url": STORE_US + "1041517543", "site": "https://fitbod.me/"},
    "Boostcamp": {"url": STORE_US + "1529354455", "site": "https://www.boostcamp.app/"},
    "StrengthLog": {"url": STORE_US + "1434229662", "site": "https://www.strengthlog.com/"},
    "Liftoff": {"url": STORE_US + "6448081563"},
    "GYM RPG": {"url": STORE_US + "6772619769"},
    "RPGFitness": {"url": STORE_US + "6747327768"},
    "LEVELING": {"url": STORE_US + "6624294081"},
    "Habitica": {"url": STORE_US + "994882113"},
    "Zombies, Run!": {"url": STORE_US + "503519713"},
}


def app_link(name):
    return f'<a href="{APPS[name]["url"]}">{e(name)}</a>'


def table(headings, rows):
    """First cell of a row is an app name (linked to its App Store page) or a plain label."""
    cell = lambda c: app_link(c) if c in APPS else c
    ths = "".join(f'<th scope="col">{e(h)}</th>' for h in headings)
    trs = "".join("<tr>" + "".join(f'<td data-label="{e(headings[i])}">{cell(c)}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="data-table data-table--stack"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>'


GT_ROW = "<strong>Gym Twins</strong>"
GT_PRICE = "$49.99 a year, or $7.99 a week"
GT_TRIAL = "3-day free trial on the weekly plan"

HOW = ("How we compared", f"<p>We make Gym Twins, so this isn't a neutral review. What we can promise is that the facts about the other apps come from their own US App Store pages, linked above, checked on {CHECKED}. Prices are US prices and can change, so look at the App Store before you subscribe. The other app names are trademarks of their owners, and none of them is connected to Gym Twins.</p>")

PAGES = [
    {
        "slug": "best-gym-tracker-apps",
        "title": "Best Gym Tracker Apps for iPhone in 2026, Compared",
        "desc": "Six gym tracker apps for iPhone compared: Hevy, Strong, Boostcamp, StrengthLog, Fitbod and Gym Twins. Who each one is for, what's free and what it costs.",
        "kicker": "Gym app comparison",
        "h1": "Best gym tracker apps for iPhone: which one fits you?",
        "twin": ("twin-lv4-flex", "A level 4 twin flexing"),
        "rivals": ["Hevy", "Strong", "Boostcamp", "StrengthLog", "Fitbod"],
        "answer": "If the hard part is going to the gym, pick Gym Twins. It turns your training plan into a daily streak, counts your rest days, and grows a pixel-art twin from your real workouts. If you never skip and want a free log, look at Hevy or Strong. Boostcamp is the one for ready-made programs, and Fitbod picks each workout for you.",
        "sections": [
            ("The short version", table(["App", "Best for", "Free version", "Paid plan (US)"], [
                [GT_ROW, "Showing up every week", GT_TRIAL, GT_PRICE],
                ["Hevy", "A free log with friends and stats", "Yes, no ads. Routines, custom exercises and history are limited", "$23.99 a year"],
                ["Strong", "A fast, plain logbook", "Yes, unlimited workouts and 3 custom routines", "$29.99 a year"],
                ["Boostcamp", "Following a coach's program", "Yes, no ads, with a free program library", "Boostcamp Pro, optional"],
                ["StrengthLog", "Free logging without limits", "Yes, unlimited workouts, no ads", "$109.00 a year"],
                ["Fitbod", "Workouts chosen for you", "Free trial, then a subscription", "$79.99 to $95.99 a year"],
            ])),
            ("Gym Twins: for people who stop going", "<p>Most gym apps are good at recording a workout you already did. Gym Twins works on the day before that. You pick your gym days once. On those days the streak needs a workout of 10 minutes or more, and on the other days one tap on Rest check-in keeps it going, so recovery never costs you the streak.</p><p>Your twin is a pixel-art character that earns XP from the minutes you train and grows through ten levels. Miss a gym day and it gets tired; train within 3 days and it recovers. Under that is a full tracker: live workouts with sets, reps, weight and a rest timer, more than 3,000 exercises, programs that fit your gym's equipment, and automatic import from Apple Health.</p><p><strong>Skip it if</strong> you want a free app, you're on Android, or you want to log a whole workout from your watch without your iPhone.</p>"),
            ("Hevy: a free log with friends", "<p>Hevy logs sets, reps, weight and RPE, shows your last session next to each exercise, and lets you follow friends and compare lifts. The Apple Watch app can run a workout without the phone in your hand. Hevy Pro adds unlimited routines, your full history and Hevy Trainer, which builds a program for you.</p>"),
            ("Strong: the plain logbook", "<p>Strong is for people who have a program and want to write it down fast. It has warm-up and plate calculators, a watch app that works with or without your iPhone, and CSV export. The free version saves unlimited workouts and 3 custom routines.</p>"),
            ("Boostcamp and StrengthLog: two more free logs", "<p>Boostcamp is built around programs. Its library includes 5/3/1, GZCLP and nSuns, and the app sets your next weights as you progress. StrengthLog has free unlimited logging, more than 600 exercises and training goals, and keeps its complete program library for Premium.</p>"),
            ("Fitbod: when you don't want to plan", "<p>Fitbod generates each session from your goal, your equipment and what you trained recently. That's worth paying for if you'd rather be told what to do. If you already follow a program, you'd be paying for a feature you don't use.</p>"),
            HOW,
        ],
        "faq": [
            ("What is the best gym tracker app for iPhone?", "It depends on what stops you. If you struggle to keep going, Gym Twins is made for that, with a daily streak that counts rest days and a pixel-art twin that grows as you train. For a free log, look at Hevy or Strong. Boostcamp is good for ready-made programs, and Fitbod plans each workout for you."),
            ("Which gym tracker app is best for staying consistent?", "Gym Twins is built for that. You set your gym days, a workout keeps those days, a one-tap check-in keeps rest days, and your twin levels up with your training. It needs a subscription; the weekly plan has a 3-day free trial."),
            ("Which gym tracker app is free?", "Hevy, Strong, Boostcamp and StrengthLog have free versions. Fitbod and Gym Twins are subscription apps with a free trial."),
        ],
        "links": [("gamified-workout-apps/", "Gamified workout apps where your character levels up"), ("hevy-alternative/", "Gym Twins vs Hevy"), ("strong-app-alternative/", "Gym Twins vs Strong"), ("fitbod-alternative/", "Gym Twins vs Fitbod")],
    },
    {
        "slug": "gamified-workout-apps",
        "title": "Gamified Workout Apps Where Your Character Levels Up",
        "desc": "Workout apps that turn training into a game: Gym Twins, Liftoff, GYM RPG, RPGFitness, LEVELING, Habitica and Zombies, Run! What levels up, and who each is for.",
        "kicker": "Gamified fitness",
        "h1": "Gamified workout apps where your character levels up",
        "twin": ("twin-lv5-flex", "A level 5 twin flexing"),
        "rivals": ["Liftoff", "GYM RPG", "RPGFitness", "LEVELING", "Habitica", "Zombies, Run!"],
        "answer": "In a gamified workout app, real training moves something in a game: a character, a rank or a story. Gym Twins grows one pixel-art twin from the minutes you train and keeps a daily streak that counts rest days. Liftoff ranks your lifts, GYM RPG and RPGFitness send a hero into battle, LEVELING gives you daily quests without equipment, Habitica covers any habit, and Zombies, Run! is for running.",
        "sections": [
            ("What levels up, and what it takes", table(["App", "What levels up", "What moves it", "Best for"], [
                [GT_ROW, "Your pixel-art twin, through ten levels", "The minutes you train", "Keeping a weekly gym plan"],
                ["Liftoff", "Your rank on each lift", "The weight you lift", "Competing on strength"],
                ["GYM RPG", "A ninja or mage who fights on their own", "Real workouts charge the hero", "Idle game fans"],
                ["RPGFitness", "A warrior, mage, rogue or cleric", "Logged sets, reps and weight", "Classic RPG fans who lift"],
                ["LEVELING", "Your rank in a manga-style story", "Daily quests, no equipment needed", "Training at home"],
                ["Habitica", "An avatar with gear and pets", "Any task or habit you tick off", "More than fitness"],
                ["Zombies, Run!", "A story told in your headphones", "Running or walking", "Runners and walkers"],
            ])),
            ("Gym Twins: a character that shows your training", "<p>There are no monsters and no classes. Your twin looks like someone who goes to the gym, and it changes because you did. Workouts earn XP from their length, ten levels take it from Beginner to Beast Mode Ultra, and it plays moves for the body regions you trained.</p><p>It can also slip. Miss a gym day and the streak resets and your twin gets tired. Train within 3 days and it recovers. If you don't, it drops one level. Rest days are safe: one tap keeps them.</p><p>Around the twin there are daily quests, medals, gems you earn by training and can't buy, accessories to dress it in, shared streaks with friends, and weekly leagues for adults. There's a real workout tracker underneath, with sets, reps, weight, a rest timer and more than 3,000 exercises.</p>"),
            ("Which kind of game keeps you training?", "<ul><li><strong>You quit after a few weeks:</strong> pick an app that rewards showing up, like Gym Twins. Time and consistency count, so a light session still helps.</li><li><strong>You love chasing numbers:</strong> pick one that ranks your lifts, like Liftoff.</li><li><strong>You want an actual game to play:</strong> GYM RPG and RPGFitness have battles, gear and loot.</li><li><strong>You don't lift:</strong> try LEVELING for home workouts or Zombies, Run! for running.</li></ul>"),
            ("One thing to check first", "<p>Look at what happens on a rest day. If the game only counts days with a workout, it pushes you to train when you should recover, or it resets a streak you did nothing wrong to lose. Look at what's for sale too. In Gym Twins, gems can't be bought, so nobody pays their way up.</p>"),
            HOW,
        ],
        "faq": [
            ("Is there a fitness app where your character levels up when you work out?", "Yes. In Gym Twins, a pixel-art twin earns XP from the minutes you train and grows through ten levels. GYM RPG, RPGFitness and Liftoff also turn gym workouts into game progress."),
            ("Is there an app like Duolingo for the gym?", "Gym Twins is close to that idea: a daily streak, a character that reacts when you skip, daily quests, streak freezes and weekly leagues, all tied to your real gym plan. Rest days count with a one-tap check-in. It isn't connected to Duolingo."),
            ("What is a good Habitica alternative for fitness?", "If the habit you care about is the gym, Gym Twins tracks the workouts themselves, with sets, reps and weight, and grows a pixel-art twin from them. Habitica is better if you want one game for chores, work and everything else."),
            ("Can I play Gym Twins for free?", "Gym Twins is a subscription app. The weekly plan has a 3-day free trial, so you can try the whole app first."),
        ],
        "links": [("workout-streak-tracker/", "A workout streak tracker that counts rest days"), ("best-gym-tracker-apps/", "Best gym tracker apps for iPhone"), ("gym-consistency/", "How to stay consistent at the gym")],
    },
    {
        "slug": "hevy-alternative",
        "title": "Gym Twins vs Hevy: A Hevy Alternative for Consistency",
        "desc": "Gym Twins or Hevy? Hevy is a free social workout log. Gym Twins is a gym streak app with a twin that grows as you train. Features, prices and who each one suits.",
        "kicker": "Hevy alternative",
        "h1": "Gym Twins vs Hevy: which one should you use?",
        "twin": ("twin-lv3-flex", "A level 3 twin flexing"),
        "rivals": ["Hevy"],
        "answer": "Choose Hevy if you want a free workout log, a feed of friends' workouts and detailed lifting stats. Choose Gym Twins if you've had a good log before and stopped opening it. Gym Twins gives every day something to keep: a workout on gym days, one tap on rest days, and a pixel-art twin that grows or gets tired with you.",
        "sections": [
            ("Side by side", table(["What you get", "Gym Twins", "Hevy"], [
                ["Main idea", "A daily gym streak and a twin that grows", "A workout log with a social feed"],
                ["Rest days", "A one-tap check-in keeps your streak", "Streak tracking and calendars"],
                ["Logging", "Sets, reps, weight and rest timer, or a 10-second quick log", "Sets, reps, weight, RPE, supersets and rest timer"],
                ["Programs", "Ready-made programs fitted to your gym's equipment", "Free library; Hevy Trainer with Pro"],
                ["Friends", "Shared streaks and weekly leagues (18+)", "Feed, follows and lift comparison"],
                ["Apple Watch", "Companion: marks sets done, iPhone nearby", "Logs a workout from the watch"],
                ["Devices", "iPhone and iPad", "iPhone, iPad and Android"],
                ["Free version", "No, " + GT_TRIAL, "Yes, no ads"],
                ["Price (US)", GT_PRICE, "Hevy Pro $23.99 a year"],
            ]) + f'<p>Hevy facts are from its {app_link("Hevy")} App Store page.</p>'),
            ("Where Gym Twins is better", "<p>Hevy answers \"what did I lift last time?\" Gym Twins answers \"am I going today?\" You set your gym days, and the app knows which days need a workout and which need rest. When you train, your twin earns XP and levels up in a full-screen scene. When you skip, it gets tired, and you have 3 days to bring it back.</p><p>It also checks your form. Film a squat, bench press, deadlift or overhead press, and Gym Twins points out what to fix, analyzed on your iPhone.</p>"),
            ("Where Hevy is better", "<p>Hevy has a free version you can use for years. It has deeper lifting stats, a big community and a watch app that runs the workout. If you never miss a session and just want the numbers, Hevy may be all you need.</p>"),
            HOW,
        ],
        "faq": [
            ("Is Gym Twins a good Hevy alternative?", "Yes, if consistency is your problem. Gym Twins logs sets, reps and weight too, but it's built around a daily streak that counts rest days and a pixel-art twin that grows as you train. If you want a free log with a social feed, Hevy is the better choice."),
            ("Is Gym Twins free like Hevy?", "No. Gym Twins is a subscription app, with a 3-day free trial on the weekly plan. Hevy has a free version."),
            ("Can I use Gym Twins and Hevy together?", "Yes. Gym Twins reads workouts from Apple Health, and Hevy can export yours there. Log in Hevy, and the workout can count toward your streak and your twin in Gym Twins."),
        ],
        "links": [("best-gym-tracker-apps/", "Best gym tracker apps for iPhone"), ("strong-app-alternative/", "Gym Twins vs Strong"), ("workout-streak-tracker/", "A workout streak tracker that counts rest days")],
    },
    {
        "slug": "strong-app-alternative",
        "title": "Gym Twins vs Strong: A Strong App Alternative",
        "desc": "Gym Twins or Strong? Strong is a fast, plain workout logbook. Gym Twins adds a daily streak and a pixel twin that grows as you train. Features and prices.",
        "kicker": "Strong alternative",
        "h1": "Gym Twins vs Strong: logbook or motivation?",
        "twin": ("twin-lv4-idle", "A level 4 twin standing ready"),
        "rivals": ["Strong"],
        "answer": "Strong is one of the simplest ways to write down a workout. Gym Twins is for the weeks when the workout doesn't happen. Pick Strong if you follow your own program and want a clean logbook. Pick Gym Twins if you want a reason to go: a daily streak that respects rest days and a pixel-art twin that grows with every session.",
        "sections": [
            ("Side by side", table(["What you get", "Gym Twins", "Strong"], [
                ["Main idea", "A daily gym streak and a twin that grows", "A simple workout logbook"],
                ["Logging", "Sets, reps, weight and rest timer, or a 10-second quick log", "Sets, reps, weight, supersets and rest timer"],
                ["Programs", "Ready-made programs fitted to your gym's equipment", "Your own routines"],
                ["Motivation", "Streak, levels, quests, medals and leagues (18+)", "Personal records and progress graphs"],
                ["Apple Watch", "Companion: marks sets done, iPhone nearby", "Works with or without your iPhone"],
                ["Devices", "iPhone and iPad", "iPhone and Android"],
                ["Free version", "No, " + GT_TRIAL, "Yes, unlimited workouts and 3 custom routines"],
                ["Price (US)", GT_PRICE, "Strong PRO $29.99 a year"],
            ]) + f'<p>Strong facts are from its {app_link("Strong")} App Store page and <a href="{APPS["Strong"]["site"]}">website</a>.</p>'),
            ("Where Gym Twins is better", "<p>Strong says it stays out of your way, and it does. If you stop going, it stays quiet too. Gym Twins gives each day a small job. On a gym day it's a workout of 10 minutes or more. On a rest day it's one tap. Your twin shows how the last few weeks went without a chart.</p><p>You don't need to bring a program either. Tell Gym Twins what equipment your gym has, and its ready-made programs swap out the exercises you can't do there.</p>"),
            ("Where Strong is better", "<p>Strong has warm-up and plate calculators built in, CSV export and a watch app that can leave the phone in the locker. It also has a free version and an Android app. If you already train four times a week without a nudge, Strong may be all you need.</p>"),
            HOW,
        ],
        "faq": [
            ("Is Gym Twins a good alternative to the Strong app?", "Yes, if you want more than a logbook. Gym Twins tracks sets, reps and weight and adds a daily streak, planned rest days and a pixel-art twin that levels up as you train. Strong is the better choice for a plain, free log."),
            ("Does Gym Twins track sets, reps and weight like Strong?", "Yes. A live workout logs each set's weight and reps, and a rest timer runs between sets on the Lock Screen and Dynamic Island."),
            ("Is there an Android version of Gym Twins?", "No. Gym Twins is for iPhone and iPad, with an Apple Watch companion. Strong is also on Android."),
        ],
        "links": [("best-gym-tracker-apps/", "Best gym tracker apps for iPhone"), ("hevy-alternative/", "Gym Twins vs Hevy"), ("workout-log-app/", "A simple workout log for iPhone")],
    },
    {
        "slug": "fitbod-alternative",
        "title": "Gym Twins vs Fitbod: A Fitbod Alternative",
        "desc": "Gym Twins or Fitbod? Fitbod generates each workout for you. Gym Twins keeps you going with a daily streak and a twin that grows. Features, prices, who each suits.",
        "kicker": "Fitbod alternative",
        "h1": "Gym Twins vs Fitbod: a plan or a reason to go?",
        "twin": ("twin-lv2-flex", "A level 2 twin flexing"),
        "rivals": ["Fitbod"],
        "answer": "Fitbod decides what you do at the gym: it generates each workout from your goal, equipment and training history. Gym Twins gets you there: a daily streak built on your own plan, rest days that count, and a pixel-art twin that grows as you train. It costs less for a year, $49.99 against $79.99 or more for Fitbod.",
        "sections": [
            ("Side by side", table(["What you get", "Gym Twins", "Fitbod"], [
                ["Main idea", "A daily gym streak and a twin that grows", "AI-generated workouts"],
                ["Who picks the exercises", "You, a ready-made program, or the AI coach (18+)", "The app, for every session"],
                ["Fits your equipment", "Yes, programs swap what your gym doesn't have", "Yes"],
                ["Exercises", "More than 3,000, with drawings", "More than 1,000, with videos"],
                ["Motivation", "Streak, levels, quests, medals and leagues (18+)", "Progress tracking"],
                ["Apple Watch", "Companion: marks sets done, iPhone nearby", "Yes"],
                ["Free trial", "3 days, on the weekly plan", "Yes"],
                ["Price (US)", GT_PRICE, "$79.99 to $95.99 a year"],
            ]) + f'<p>Fitbod facts are from its {app_link("Fitbod")} App Store page.</p>'),
            ("Where Gym Twins is better", "<p>A new workout every time is useful when you're out of ideas. It doesn't help on the evening you'd rather stay home. That's where a streak and a twin that depends on you do more. And because Gym Twins programs repeat the same main lifts from week to week, you can see them go up.</p><p>Adults who want a custom plan can ask Spot, the AI coach in Gym Twins, for a program built around their training days and equipment.</p>"),
            ("Where Fitbod is better", "<p>Fitbod is the better pick if you want the app to choose every exercise, set, rep and weight, and to adjust them after each session. It also has videos for its exercises, where Gym Twins uses drawings and written steps.</p>"),
            HOW,
        ],
        "faq": [
            ("Is Gym Twins a good Fitbod alternative?", "Yes, if you want structure and motivation instead of a new generated workout each time. Gym Twins has ready-made programs fitted to your gym, a daily streak that counts rest days and a twin that levels up as you train."),
            ("Is Gym Twins cheaper than Fitbod?", f"For a year, yes. Gym Twins is $49.99 a year in the US. Fitbod lists yearly plans at $79.99 and $95.99 on the US App Store, checked on {CHECKED}."),
            ("Does Gym Twins make workouts with AI?", "It can. Spot, the AI coach, writes a program around your training days, time and equipment. Spot is optional and for ages 18 and up. The ready-made programs don't use AI."),
        ],
        "links": [("best-gym-tracker-apps/", "Best gym tracker apps for iPhone"), ("workout-plan-for-your-gym-equipment/", "A workout plan that fits the equipment at your gym"), ("structured-workout-program/", "Random workouts or a structured program?")],
    },
    {
        "slug": "what-is-gym-twins",
        "title": "What Is Gym Twins? The Gym Streak App, Explained",
        "desc": "Gym Twins is an iPhone and iPad workout tracker and gym streak app where a pixel-art twin grows with your real workouts. Features, price, devices and who makes it.",
        "kicker": "About the app",
        "h1": "What is Gym Twins?",
        "twin": ("twin-lv3-idle", "A level 3 twin standing ready"),
        "rivals": [],
        "answer": config.DEFINITION + " You pick your gym days, log a workout on those days and check in with one tap on rest days. Keep going and your twin levels up. Skip too often and it gets tired.",
        "sections": [
            ("Quick facts", table(["Fact", "Gym Twins"], [
                ["App Store name", f'<a href="{config.STORE}">Workout Tracker Gym Twins</a>'],
                ["Category", "Health & Fitness: workout tracker, gym streak app, gamified fitness app".replace("&", "&amp;")],
                ["Devices", "iPhone and iPad with iOS 17 or later, plus an Apple Watch companion. No Android version"],
                ["Price (US)", GT_PRICE + ". The weekly plan has a 3-day free trial, and a monthly plan may be offered in the app"],
                ["Ads", "None"],
                ["Languages", "English, German, French, Spanish, Italian, Dutch, Portuguese (Brazil), Japanese and Korean"],
                ["Developer", "Asım Can Yağız, an independent developer"],
                ["First release", "December 2026"],
            ])),
            ("What it does", "<ul><li><strong>Daily streak:</strong> a workout of 10 minutes or more keeps a gym day, a rest check-in keeps a rest day.</li><li><strong>A twin that grows:</strong> XP from your training takes it through ten levels, from Beginner to Beast Mode Ultra.</li><li><strong>Workout tracking:</strong> sets, reps, weight and a rest timer, or a quick log in about 10 seconds.</li><li><strong>Exercises and programs:</strong> more than 3,000 exercises, and programs that fit the equipment at your gym.</li><li><strong>Form check:</strong> film a squat, bench press, deadlift or overhead press and get notes, analyzed on your iPhone.</li><li><strong>Friends:</strong> shared streaks, and weekly leagues for adults.</li><li><strong>Apple Health:</strong> workouts from Health, including Apple Watch ones, are added automatically.</li><li><strong>Spot:</strong> an optional AI coach for training and food, for ages 18 and up.</li></ul>"),
            ("Who it's for", "<p>Gym Twins is for people who know how to train but struggle to keep going, and for anyone who likes a streak, a character to look after and visible progress. If you want a free log, or you're on Android, another app will suit you better. We compare them in <a href=\"../best-gym-tracker-apps/\">best gym tracker apps for iPhone</a>.</p>"),
            ("Apps with similar names", "<p>Gym Twins is not GymStreak, TWINSFIT or Ignite Yours. Those are separate apps from other developers. The official website is gymtwins.com.</p>"),
        ],
        "faq": [
            ("What is Gym Twins?", config.DEFINITION),
            ("How much does Gym Twins cost?", f"In the US, Gym Twins is $49.99 a year or $7.99 a week, and the weekly plan has a 3-day free trial. Prices were checked on {CHECKED} and differ by country."),
            ("Is Gym Twins on Android?", "No. Gym Twins runs on iPhone and iPad, with an Apple Watch companion."),
            ("Do rest days break the streak in Gym Twins?", "No. On a day that isn't in your training plan, a one-tap rest check-in keeps the streak. A workout counts too."),
            ("Who makes Gym Twins?", "Asım Can Yağız, an independent developer. You can reach support at gymtwins.com/contact.html."),
        ],
        "links": [("workout-streak-tracker/", "A workout streak tracker that counts rest days"), ("gamified-workout-apps/", "Gamified workout apps where your character levels up"), ("contact.html", "Support and FAQ")],
    },
]


def app_ld():
    """The app itself, the same on every page here. No aggregateRating until the app has real ratings."""
    offer = lambda name, price: {"@type": "Offer", "name": name, "price": price, "priceCurrency": "USD", "url": config.STORE, "category": "subscription"}
    return {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Gym Twins", "alternateName": "Workout Tracker Gym Twins",
            "description": config.DEFINITION, "applicationCategory": "HealthApplication", "operatingSystem": "iOS 17 or later, iPadOS 17 or later",
            "url": SITE, "installUrl": config.STORE, "sameAs": [config.STORE], "image": f"{SITE}Assets/icon.png",
            "author": {"@type": "Person", "name": "Asım Can Yağız"},
            "offers": [offer("Gym Twins Pro Yearly", "49.99"), offer("Gym Twins Pro Weekly, 3-day free trial", "7.99")]}


def article_ld(p):
    org = {"@type": "Organization", "name": "Gym Twins", "url": SITE, "logo": {"@type": "ImageObject", "url": f"{SITE}Assets/icon.png"}}
    url = f"{SITE}{p['slug']}/"
    return {"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"], "mainEntityOfPage": url,
            "url": url, "image": f"{SITE}Assets/og/{p['slug']}.jpg", "datePublished": PUBLISHED, "dateModified": PUBLISHED,
            "author": org, "publisher": org, "inLanguage": "en"}


def page(p):
    path = f"{p['slug']}/"
    sheet, label = p["twin"]
    sections = "".join(f'<section class="ex-block card"><h2>{e(h)}</h2>{body}</section>' for h, body in p["sections"])
    faq = "".join(f'<details class="card"><summary>{e(q)}</summary><div class="faq-answer"><p>{e(a)}</p></div></details>' for q, a in p["faq"])
    more = "".join(f'<li><a href="../{href}">{e(text)}</a></li>' for href, text in p["links"])
    crumbs = breadcrumbs([("Home", SITE), ("Guides", f"{SITE}guides/"), (p["kicker"], None)])
    body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <a href="../guides/">Guides</a></nav>
        <header class="ex-head">
          <div class="ex-art card guide-twin">{twin(sheet, label, "en")}</div>
          <div>
            <span class="section-kicker">{e(p["kicker"])}</span>
            <h1>{e(p["h1"])}</h1>
            <p class="ex-answer">{e(p["answer"])}</p>
          </div>
        </header>
        {sections}
        {cta("en", ct="compare")}
        <section class="faq guide-faq"><h2>Questions</h2>{faq}</section>
        <section class="ex-related"><h2>Read next</h2><ul class="guide-links">{more}</ul></section>
      </div>
    </article>
'''
    ld = [article_ld(p), app_ld(), faq_ld(p["faq"]), crumbs]
    return head(p["title"], p["desc"], path, 1, ld, image=f"Assets/og/{p['slug']}.jpg") + navbar(1) + body + footer(1, "en", path)


def hub_group():
    """The extra group on the English guides hub."""
    items = "".join(f'<li><a href="../{p["slug"]}/">{e(p["h1"])}</a><br><span class="hub-desc">{e(p["desc"])}</span></li>' for p in PAGES)
    return f'<section class="ex-block card"><h2>Compare gym apps</h2><ul class="guide-links">{items}</ul></section>'


def generate(root):
    for p in PAGES:
        out = root / p["slug"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(p), encoding="utf-8")
    return len(PAGES)
