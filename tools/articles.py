"""Articles for people who left another gym app over a common problem (Workr 3A7358D6).

Each one answers a complaint that comes up again and again in 1 to 3 star App Store reviews of the most popular gym apps
(research: the app repo's .superpowers/competitors/reviews-2026-11-29/REPORT.md). Owner decisions 2026-11-29: no competitor is
named, no review counts are quoted, the page explains the problem in general and then what Gym Twins does about it.

Every fact about the app here is also on the home page or the support page (same rule as tools/guides.py); change them together.
"""
import i18n
from layout import e, head, navbar, footer, store_badge, breadcrumbs, frames, link, ui, SITE
from guides import faq_ld, twin, cta, PAGES as GUIDES

PUBLISHED = "2026-11-29"


ARTICLES = [
    {
        "slug": "workout-app-free-trial",
        "title": "Workout App Free Trial: Try One Without a Surprise Charge",
        "desc": "How App Store free trials for workout apps work, when the charge comes and how to cancel in time. Plus how Gym Twins reminds you before a trial ends.",
        "kicker": "Free trials",
        "h1": "How to try a workout app without a surprise charge",
        "twin": ("twin-lv2-idle", "A level 2 twin standing ready"),
        "answer": "A free trial on the App Store turns into a paid subscription on its own unless you cancel at least 24 hours before it ends. Before you tap Start, check the price, the trial length and the exact day billing starts. Then cancel in your iPhone's Settings, under your name and Subscriptions, if the app isn't for you. Gym Twins shows those dates up front and can remind you before the trial ends.",
        "sections": [
            ("Why trials end in a charge people didn't expect", "<p>Most surprise charges aren't hidden fees. They come from a trial that renewed while nobody was watching. The trial starts the day you tap the button, the app gets deleted a few days later, and the subscription keeps running. Deleting an app doesn't cancel its subscription.</p><p>The other common cause is a price you never really saw: a small grey line under a big “Start free trial” button, or a yearly price shown as a weekly amount.</p>"),
            ("Check these four things before you start", "<ul><li><strong>The price after the trial,</strong> and whether it is weekly, monthly or yearly.</li><li><strong>The day billing starts.</strong> A 3-day trial that starts on Friday bills on Monday.</li><li><strong>The cancel cutoff.</strong> On the App Store a subscription renews unless you turn it off at least 24 hours before the period ends.</li><li><strong>Whether you'll get a reminder.</strong> Some apps send one, many don't. If yours doesn't, set one in your calendar for two days before the end.</li></ul>"),
            ("How to cancel a trial on iPhone", "<p>Open the Settings app, tap your name, then Subscriptions. Pick the app and tap Cancel Subscription (or Cancel Free Trial). You can do this the same minute you start the trial: the subscription simply won't renew. If you were charged for a renewal you didn't want, you can ask Apple for a refund at reportaproblem.apple.com. Apple decides those requests, not the app.</p>"),
            ("How Gym Twins handles its trial", "<p>Gym Twins is a subscription app. The weekly plan comes with a 3-day free trial, and the subscription screen lays it out as a short timeline before you buy: today at $0.00, the day of your reminder, and the day billing starts with the price you'll pay.</p><p>A switch on that screen turns on a reminder before your trial ends. If you allow notifications, it arrives at least 25 hours before the end, so you still have time before Apple's 24-hour cutoff, and never in the middle of the night. It tells you which day the trial ends and that you can manage it in your Apple ID settings.</p>"),
            ("If you cancel", "<p>Cancel any time in your Apple ID settings. When a Gym Twins subscription ends, your progress pauses instead of disappearing: days without a subscription don't count as missed, and your twin waits for you. Restore Purchases, on the subscription screen or in Settings, brings an active subscription back on a new phone.</p>"),
        ],
        "faq": [
            ("Does deleting a workout app cancel the free trial?", "No. The trial and subscription belong to your Apple ID. Cancel them in the Settings app under your name and Subscriptions."),
            ("When do I have to cancel an App Store free trial?", "At least 24 hours before the trial ends. After that the renewal can already be charged."),
            ("Does Gym Twins remind me before the trial ends?", "Yes, if you leave the reminder switch on and allow notifications. The reminder arrives at least 25 hours before the trial ends."),
        ],
        "links": [("workout-progress-after-subscription/", "What happens to your progress when a subscription ends"), ("workout-tracker-no-account/", "A workout tracker with no sign-up"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "workout-progress-after-subscription",
        "title": "What Happens to Your Workout Progress When a Subscription Ends",
        "desc": "Before you pay for a gym app, check what happens to your history, streak and progress if the subscription ends. Here's what to look for and how Gym Twins does it.",
        "kicker": "Subscriptions",
        "h1": "What happens to your workout progress when a subscription ends?",
        "twin": ("twin-lv3-idle", "A level 3 twin waiting"),
        "answer": "It depends on the app, and it's worth knowing before you pay. Some apps lock features you used every day, some reset a streak, and some change what the subscription includes later on. In Gym Twins your progress pauses when a subscription ends: days without one don't count as missed, nothing is deleted, and your twin picks up where it left off when you subscribe again.",
        "sections": [
            ("Why it matters more for a training log", "<p>A training log gets more valuable the longer you use it. After a year it holds your best lifts, the weights you used last week and the habit you built. That's exactly why it hurts when a subscription ends and the log, the streak or the program goes behind a lock, or when features you relied on move into a more expensive tier after an update.</p>"),
            ("Questions to ask before you subscribe", "<ul><li><strong>What is free and what is paid?</strong> If the answer is vague, assume the useful parts are paid.</li><li><strong>What happens to my history and streak if I stop paying?</strong> Look for an answer in the app's support page, not just in reviews.</li><li><strong>Can I start small?</strong> A weekly or monthly plan lets you find out whether you'll keep using the app before you commit to a year.</li><li><strong>Are there ads, or things to buy on top?</strong> A subscription that still shows ads or sells boosts costs more than its price tag.</li></ul>"),
            ("Read the newest reviews, not the average", "<p>An app with a high rating can still have changed its prices or features recently. Sort the App Store reviews by most recent and read a page of them. If the latest ones talk about features moving behind a paywall, the average rating is out of date.</p>"),
            ("What Gym Twins does when a subscription ends", "<p>Gym Twins is an auto-renewing subscription, and the subscription screen says plainly what happens if you stop: your twin pauses and keeps its progress. Days without an active subscription don't count as missed, so the streak and your twin's level wait for you. Subscribe again and you carry on from the same day.</p><p>Ending a subscription deletes nothing. Removing your data is a separate choice you make in Settings, with Delete account.</p>"),
            ("No ads, and nothing to buy on top", "<p>Gym Twins has no ads. The Shop's streak freezes, level shields and XP boosts are paid for with gems, and gems can't be bought: you earn them from workouts, daily quests and milestones. So the subscription is the only thing you ever pay for.</p>"),
        ],
        "faq": [
            ("Do I lose my streak in Gym Twins if my subscription ends?", "No. Days without an active subscription don't count as missed. Your streak and your twin's level wait until you subscribe again."),
            ("Does Gym Twins delete my data when I cancel?", "No. Cancelling doesn't delete anything. Delete account in Settings is a separate choice."),
            ("Can I buy gems in Gym Twins?", "No. Gems are earned from workouts, daily quests and milestones only."),
        ],
        "links": [("workout-app-free-trial/", "How to try a workout app without a surprise charge"), ("workout-log-backup/", "How to keep your workout log safe"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "missed-workout-day",
        "title": "Missed a Workout Day? How to Get Back on Your Plan",
        "desc": "Missed a workout day? Don't double up and don't restart the week. How to slide your plan, keep the habit, and why your app shouldn't throw the workout away.",
        "kicker": "Missed workouts",
        "h1": "Missed a workout day? How to get back on your plan",
        "twin": ("twin-lv1-idle", "A level 1 twin getting back up"),
        "answer": "Do the workout you missed next time you train, then carry on with the plan in order. Don't cram two sessions into one day and don't throw the week away. One missed day changes almost nothing; three or four in a row is what breaks a habit. A good workout app lets you start the missed session on any day instead of deleting it.",
        "sections": [
            ("One missed day costs less than you think", "<p>Strength comes from weeks and months of training, not from a single session. Missing Monday doesn't undo last week. What does hurt is the story that follows: “the week is ruined, I'll start again on Monday.” The fastest way back is the next possible day.</p>"),
            ("Slide the plan, don't skip the session", "<p>If your plan runs in a fixed order (push, pull, legs, for example), do the session you missed next and move the rest along by a day. If that leaves a week with one session fewer, that's fine. Only skip the missed workout if the next one trains the same muscles anyway.</p>"),
            ("Don't double up", "<p>Two full workouts in one day to “catch up” usually means worse lifts in both and more soreness for the next session. If you really want the volume back, add one or two sets to the next workouts instead.</p>"),
            ("Keep a minimum for busy days", "<p>When a full session won't happen, a short one still counts. Ten minutes on the main lift of the day keeps the habit going and is easier to start than an hour. Decide what your minimum is before the busy day arrives.</p>"),
            ("Why a rigid calendar backfires", "<p>Some apps tie every workout to a date, so a missed Monday means Monday's workout is gone and Tuesday's is waiting. Real weeks don't work that way. A plan should follow you: the session you missed should still be there when you can do it.</p>"),
            ("How Gym Twins handles a missed day", "<ul><li><strong>Start any program day as a live workout,</strong> whenever you train. A missed day's session is still in the program.</li><li><strong>Three days to bounce back.</strong> Missing a gym day resets the streak and makes your twin tired. Train within 3 days and it recovers at the same level.</li><li><strong>Rest days count.</strong> Days outside your plan keep the streak with a quick check-in.</li><li><strong>Late sessions count.</strong> Your day ends at 3:00 AM, so a late workout still counts for the day it started.</li><li><strong>A streak freeze</strong> from the Shop, bought with gems you earn by training, covers a day you know you'll miss.</li></ul>"),
        ],
        "faq": [
            ("Should I do two workouts in one day after missing one?", "Usually not. Do the missed session next time you train and slide the plan by a day. Two full sessions in one day tends to make both worse."),
            ("Can I do a missed program workout on another day in Gym Twins?", "Yes. You can start any program day as a live workout whenever you train."),
            ("What happens to my Gym Twins streak if I miss a gym day?", "The streak resets and your twin gets tired. Log a workout of 10 minutes or more within 3 days and your twin recovers at the same level."),
        ],
        "links": [("rest-day-streak/", "Do rest days break your streak?"), ("gym-consistency/", "How to stay consistent at the gym"), ("structured-workout-program/", "Random workouts or a structured program?")],
    },
    {
        "slug": "workout-log-backup",
        "title": "Lost Your Workout Log? How to Keep Your Gym Data Safe",
        "desc": "Workout logs get lost to failed syncs, crashes mid-session and new phones. How to protect your training history, and how Gym Twins saves every workout.",
        "kicker": "Workout data",
        "h1": "Lost your workout log? How to keep your gym data safe",
        "twin": ("twin-lv4-idle", "A level 4 twin standing guard"),
        "answer": "Most lost workout logs come from three things: a sync that silently failed, an app that crashed in the middle of a session, or a new phone without a backup. Pick an app that saves each workout on your phone the moment you log it, can pick up a session after a crash, and lets you back up and restore with your Apple ID. Then actually turn the backup on.",
        "sections": [
            ("How workout logs get lost", "<ul><li><strong>Sync problems.</strong> The app shows your workouts on the phone, but they never reached the server, and an update or reinstall wipes the local copy.</li><li><strong>A crash mid-workout.</strong> Forty minutes of sets gone because the app closed before you tapped Finish.</li><li><strong>A new phone.</strong> The history stayed on the old one because there was no backup, or the backup belonged to an account you no longer remember.</li></ul>"),
            ("What to look for in a workout app", "<ul><li><strong>Saves on your phone first,</strong> so a bad connection in a basement gym doesn't lose anything.</li><li><strong>Resumes a live workout</strong> after the app closes or the phone restarts.</li><li><strong>A backup you can restore</strong> on a new phone, tied to an account you already have.</li><li><strong>A clear delete option,</strong> so deleting your data is always your decision.</li></ul>"),
            ("Habits that protect your history", "<p>Turn on the backup on day one, not after a year. Before you change phones, open the app and check that the backup is there. And don't delete and reinstall an app to fix a problem before you've checked its support page: a reinstall is exactly when an unsynced log disappears.</p>"),
            ("How Gym Twins keeps your workouts", "<p>Every workout and rest check-in is saved on your phone the moment you log it, so logging doesn't wait for a signal. If the app closes in the middle of a live workout, you pick up where you left off.</p><p>Back up with Apple is optional: sign in with Apple in Settings and your twin comes with you when you switch phones. On the new iPhone, open Gym Twins, tap I have a backup and sign in with the same Apple ID. Without a backup, progress stays with the phone it was made on, so turn it on before you switch.</p><p>Gym Twins never deletes your workouts on its own. Removing them from our servers and your phone is your choice, with Delete account in Settings. Deleting the app without a backup removes what was on the phone.</p>"),
        ],
        "faq": [
            ("Do I need an internet connection to log a workout in Gym Twins?", "No. Workouts and rest check-ins are saved on your phone first. Spot, Food, gym scans and friends need a connection."),
            ("What happens if Gym Twins closes during a workout?", "Open it again and you pick up the live workout where you left off."),
            ("How do I move my Gym Twins progress to a new iPhone?", "Choose Back up with Apple in Settings first. On the new iPhone, tap I have a backup and sign in with the same Apple ID."),
        ],
        "links": [("workout-log-app/", "A simple workout log for iPhone"), ("workout-tracker-no-account/", "A workout tracker with no sign-up"), ("apple-watch-gym-app-sync/", "Why gym apps on Apple Watch fall out of sync")],
    },
    {
        "slug": "workout-plan-for-your-gym-equipment",
        "title": "A Workout Plan That Fits the Equipment at Your Gym",
        "desc": "Your plan calls for a machine your gym doesn't have? How to swap exercises without losing the point of the workout, and how Gym Twins fits plans to your gym.",
        "kicker": "Gym equipment",
        "h1": "A workout plan that fits the equipment at your gym",
        "twin": ("twin-lv5-idle", "A level 5 twin at the gym"),
        "answer": "A plan only works if you can do it where you train. Before you follow a program, match every exercise to equipment your gym really has, and swap the rest for a move that trains the same muscles the same way. Gym Twins does this for you: add your gym and its equipment, and templates swap an exercise automatically when a piece is missing.",
        "sections": [
            ("Why generic plans break at the gym", "<p>Most plans are written for an imaginary gym with every machine. Then the leg press is missing, the cable station is always taken, or you train in a hotel gym with dumbbells and a bench. You end up improvising in the middle of a set, and the plan stops being a plan.</p>"),
            ("How to swap an exercise well", "<p>Swap for a move that trains the same muscles in the same pattern, and keep the sets and reps. Some common swaps:</p><ul><li><strong>Leg press:</strong> goblet squat or Bulgarian split squat.</li><li><strong>Seated cable row:</strong> one-arm dumbbell row.</li><li><strong>Lat pulldown:</strong> assisted pull-up, or a band pulldown.</li><li><strong>Chest press machine:</strong> dumbbell bench press.</li><li><strong>Leg curl machine:</strong> dumbbell Romanian deadlift.</li></ul><p>Once you've picked a swap, keep it for the whole program so you can see your progress on it.</p>"),
            ("Training in more than one place", "<p>If you split your week between a full gym and a home setup, use two versions of the plan rather than one that never fits either place. Keep the main lifts the same where you can.</p>"),
            ("How Gym Twins fits plans to your gym", "<ul><li><strong>Add your gym</strong> and mark its equipment from a list of 45 common pieces. Adults can also scan the gym with a few photos or a short video, and Spot finds the equipment. The photos are used only to find equipment and are not kept.</li><li><strong>Templates fit themselves.</strong> The 8 ready-made programs swap an exercise automatically when your gym is missing a piece.</li><li><strong>Programs from Spot</strong> (18+) are written around your gym's real equipment, your training days and your time.</li><li><strong>Up to 5 gyms,</strong> each with its own programs. One program is active and drives today's workout.</li></ul>"),
        ],
        "faq": [
            ("What if my gym doesn't have a machine in my workout plan?", "Swap it for an exercise that trains the same muscles in the same pattern, keep the sets and reps, and keep that swap for the whole program."),
            ("Can Gym Twins plan workouts around my gym's equipment?", "Yes. Add your gym and its equipment, and the templates swap exercises your gym can't do. Spot programs (18+) are written around the same equipment list."),
            ("Do I need to scan my gym?", "No. You can pick the equipment from a list. Scanning with photos or a video is optional and for adults."),
        ],
        "links": [("programs/", "Free workout plans"), ("structured-workout-program/", "Random workouts or a structured program?"), ("exercises/", "Exercise library")],
    },
    {
        "slug": "structured-workout-program",
        "title": "Random Workout Generator or a Structured Program?",
        "desc": "A workout generator that shuffles exercises every session makes progress hard to see. Why a structured program works better, and how Gym Twins programs work.",
        "kicker": "Programs",
        "h1": "Random workouts or a structured program?",
        "twin": ("twin-lv4-idle", "A level 4 twin ready to lift"),
        "answer": "For getting stronger, a structured program wins. Progress comes from doing the same main exercises again and adding a little weight or a rep over the weeks, which you can't do when every session is shuffled. Variety still helps, but it works best when you change the exercises every few weeks, not every workout.",
        "sections": [
            ("Why shuffled workouts stall", "<p>Generators that build a new workout every day feel fresh, and the first week is fun. Then you notice you did a different chest exercise every session for a month, so you can't tell whether you got stronger at any of them. The app's “AI” may also pick moves that don't fit your level or your gym, and you spend the workout second-guessing it.</p>"),
            ("Progressive overload needs repetition", "<p>Getting stronger means doing a bit more than last time: a little more weight, one more rep, or one more set. That only works if last time was the same exercise. A program repeats its main lifts each week so every session builds on the previous one.</p>"),
            ("Where variety belongs", "<p>Rotate exercises every 4 to 8 weeks, or swap one accessory move when it gets stale or a joint complains. Keep the big lifts (squat, a press, a pull, a hinge) steady long enough to see them move.</p>"),
            ("What a good program spells out", "<ul><li>Which days you train, and what each day is for.</li><li>The same main exercises week to week.</li><li>Sets and reps, and how to progress them.</li><li>A length (4 to 12 weeks) and what to do after it.</li></ul>"),
            ("How programs work in Gym Twins", "<p>Gym Twins has 8 ready-made programs, from Full Body Basics and Machine Starter to Push Pull Legs and Upper Lower, each laid out on your training days. Adults can also ask Spot, the AI coach, for a 4-week program built around the days you train, the equipment you have and the time you have.</p><p>A program day starts from the sets you logged last time, so you can see what to beat. You can start any program day as a live workout, and the same day comes back next week.</p>"),
        ],
        "faq": [
            ("Is a random workout generator good for building muscle?", "It can keep you moving, but it makes progress hard to track. A program that repeats its main lifts each week lets you add weight or reps over time."),
            ("How often should I change my workout program?", "Keep the main lifts for 4 to 8 weeks, or as long as they keep improving. Swap accessory moves when they get stale."),
            ("Does Gym Twins shuffle my workouts?", "No. A program keeps the same exercises on the same days each week, and a program day starts from the sets you logged last time."),
        ],
        "links": [("programs/", "Free workout plans"), ("workout-plan-for-your-gym-equipment/", "A plan that fits your gym's equipment"), ("missed-workout-day/", "Missed a workout day?")],
    },
    {
        "slug": "gym-app-for-beginners",
        "title": "A Simple Gym App for Beginners: What to Look For",
        "desc": "Many gym apps overwhelm beginners with too much at once. What a beginner actually needs from a workout app, and how Gym Twins keeps the first weeks simple.",
        "kicker": "Beginners",
        "h1": "A simple gym app for beginners",
        "twin": ("twin-lv1-idle", "A level 1 twin on day one"),
        "answer": "A beginner needs three things from a gym app: a simple plan for a few days a week, clear instructions for each exercise, and an easy way to log what you did so you keep showing up. Long questionnaires, crowded screens and workouts built for advanced lifters make the first weeks harder. Start small and pick the app you'll actually open.",
        "sections": [
            ("What makes gym apps hard for beginners", "<ul><li><strong>Too much at once:</strong> dozens of metrics, charts and settings before your first workout.</li><li><strong>Plans that assume experience:</strong> exercises you've never heard of, at volumes made for people who have trained for years.</li><li><strong>Logging that takes longer than the set:</strong> tapping through every field when you just want to note what you did.</li></ul>"),
            ("What a beginner actually needs", "<ul><li><strong>Two or three gym days a week</strong> on fixed weekdays.</li><li><strong>A full-body or machine-based plan</strong> to learn the basic movements safely.</li><li><strong>Step-by-step form guides</strong> you can read between sets.</li><li><strong>A quick way to log,</strong> so tracking never becomes the reason to skip.</li><li><strong>Something that makes showing up visible,</strong> such as a streak or a calendar.</li></ul>"),
            ("Your first month", "<p>Train two or three days a week. Learn a squat, a hinge, a push and a pull with light weights. Add weight only when every rep looks the same. And count rest days as part of the plan, not as days you failed.</p>"),
            ("How Gym Twins keeps it simple", "<p>You pick your gym days once, and the app tells you what today needs: a workout on gym days, a quick check-in on rest days. A workout of 10 minutes or more keeps a gym day, so a short session counts.</p><p>A quick log takes about 10 seconds: the body regions you trained, the time and how it felt. When you're ready for more, a live workout tracks sets, weight and reps with a rest timer. Full Body Basics and Machine Starter are ready-made programs for a first plan, and more than 90 exercises have step-by-step form guides that work offline.</p><p>Your pixel twin starts at Level 1, Beginner, and grows with the minutes you train, so the progress you can't see in the mirror yet shows up on your screen.</p>"),
        ],
        "faq": [
            ("How many days a week should a beginner go to the gym?", "Two or three days a week on fixed weekdays is a good start. Add a day once that feels easy."),
            ("Is Gym Twins good for beginners?", "Yes. You can log a workout in about 10 seconds, start with a ready-made program such as Full Body Basics, and read a form guide for every exercise."),
            ("Is Gym Twins free?", "Gym Twins is a subscription: weekly with a 3-day free trial, or yearly. The exercise library on this site is free to read."),
        ],
        "links": [("gym-consistency/", "How to stay consistent at the gym"), ("exercises/", "Exercise library"), ("programs/", "Free workout plans")],
    },
    {
        "slug": "workout-tracker-no-account",
        "title": "Workout Tracker With No Sign-Up: Start Without an Account",
        "desc": "Don't want to make another account just to log a workout? What a no-sign-up workout tracker gives up, and how Gym Twins works with no sign-up at all.",
        "kicker": "No account",
        "h1": "A workout tracker with no sign-up",
        "twin": ("twin-lv2-flex", "A level 2 twin flexing"),
        "answer": "You don't need an account to log workouts. A tracker that works without sign-up keeps your log on your phone, so you can start in seconds and share nothing you didn't choose to. The trade-off is moving to a new phone: for that you need a backup. Gym Twins has no sign-up: you start with the free trial on your Apple ID, and Sign in with Apple is optional, only for backup and friends.",
        "sections": [
            ("Why people skip apps that want an account first", "<p>Making an account before the first workout means another password, another email list and another company holding your data. If the login breaks later, you can lose access to your own history. For many people, that's reason enough to delete the app before trying it.</p>"),
            ("What you give up without an account", "<p>Mostly one thing: moving your data to a new phone. Features that involve other people, such as friends and shared streaks, also need some kind of identity. A good app keeps both optional and lets you add them later without losing what you've logged.</p>"),
            ("Privacy questions worth asking", "<ul><li>Does the app work before you sign in?</li><li>What is uploaded, and can you switch off usage statistics?</li><li>Does it show ads or track you across other apps?</li><li>Can you delete everything from inside the app?</li></ul>"),
            ("How Gym Twins works without signing up", "<p>Gym Twins doesn't ask you to sign up or make a password. You pick your twin and your gym days, start the free trial with your Apple ID, and log your first workout. Gym Twins is a subscription, so logging needs the trial or an active subscription, but it never asks for your email. The exercise library works offline and needs no account either.</p><p>Back up with Apple is optional: sign in with Apple to keep your twin when you switch phones and to play with friends. Skip it and Gym Twins works the same; your progress just stays with this phone.</p><p>There are no ads and no tracking across apps and websites, and we never sell your data. Anonymous usage statistics are on by default and you can switch them off in Settings. Delete account in Settings removes your account and progress from our servers and everything Gym Twins keeps on your phone.</p>"),
        ],
        "faq": [
            ("Can I use Gym Twins without signing up?", "Yes. There is no sign-up. Logging, streaks, programs, gyms and the exercise library all work without signing in with Apple. The app itself is a subscription, weekly with a 3-day free trial, or yearly."),
            ("Why would I sign in with Apple in Gym Twins?", "To keep your twin when you switch phones and to play with friends. It's optional."),
            ("Does Gym Twins show ads?", "No. There are no ads and no tracking across apps and websites."),
        ],
        "links": [("workout-log-backup/", "How to keep your workout log safe"), ("workout-log-app/", "A simple workout log for iPhone"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "apple-watch-gym-app-sync",
        "title": "Gym Apps on Apple Watch: Why Workouts Fall Out of Sync",
        "desc": "Sets logged on the watch that never reach the phone, timers that stop, workouts that vanish. Why gym apps on Apple Watch fall out of sync, and what helps.",
        "kicker": "Apple Watch",
        "h1": "Why gym apps on Apple Watch fall out of sync",
        "twin": ("twin-lv3-idle", "A level 3 twin checking the time"),
        "answer": "Most Apple Watch sync problems come from two copies of the same workout: one on the watch, one on the phone, which have to agree after every set. When the connection drops in the middle of a session, they stop agreeing and sets go missing. A watch app that shows the phone's workout and sends each set back to the phone keeps one copy, so there is nothing to merge. That is how Gym Twins works on the watch; the trade-off is that your iPhone has to be nearby.",
        "sections": [
            ("What goes wrong", "<ul><li><strong>Sets that never arrive.</strong> You log on the watch, open the phone after the workout, and half the session isn't there.</li><li><strong>Two versions of one workout.</strong> The watch and the phone each think they have the latest state, and one overwrites the other.</li><li><strong>Timers that drift.</strong> The rest timer on the wrist stops or ends at a different moment than the one on the phone.</li><li><strong>An app that needs restarting</strong> on one device or both before it connects again.</li></ul>"),
            ("Why it happens", "<p>The watch and the phone talk over Bluetooth or Wi-Fi, and a gym is a hard place for that: a phone in a locker or a bag across the room, thick walls, a basement with no signal. watchOS also pauses apps that aren't on screen. An app that keeps its own log on the watch has to catch up with the phone every time the link comes back, and every catch-up is a chance to lose or duplicate a set.</p>"),
            ("Standalone or companion: pick what you need", "<p>A <strong>standalone</strong> watch app lets you leave the phone in the locker, but it keeps its own copy of the workout and has to sync it later. A <strong>companion</strong> app shows the phone's workout on your wrist and needs the phone in range, but there is only one copy, so nothing has to be merged. If you always train with your phone in your pocket, a companion app is the more reliable choice.</p>"),
            ("Things that help with any app", "<ul><li>Keep the phone close: in a pocket or on the bench, not in the locker.</li><li>Open the app on the phone before the first set, so both sides start from the same workout.</li><li>Update the phone and the watch app together; mismatched versions are a common cause of sync bugs.</li><li>If sync stalls, finish the workout on the device you started it on, then restart both.</li></ul>"),
            ("How Gym Twins works on Apple Watch", "<p>The Gym Twins watch app is a companion to the iPhone app. Your phone holds the one and only workout, and the watch shows it:</p><ul><li><strong>On the home screen:</strong> your twin inside its level ring, your streak and what today is about, such as a program day or a rest day.</li><li><strong>During a workout:</strong> the exercise, the set you're on, the weight and reps, the workout time and the rest countdown, which ends at the same moment as the Live Activity on your phone.</li><li><strong>Set done</strong> on the wrist asks the phone to mark the set and start the rest, then shows the phone's answer. If the iPhone can't be reached, the watch buzzes and says so, instead of acting as if the set was saved.</li></ul><p>You start a workout on the iPhone and keep it nearby. The watch has no log of its own, so there is nothing that can fall out of sync.</p>"),
        ],
        "faq": [
            ("Does Gym Twins work on Apple Watch?", "Yes. The watch shows your twin, streak and today's plan, and during a workout the current set, the rest countdown and a Set done button."),
            ("Does the Gym Twins watch app work without my iPhone?", "No. It's a companion app: your iPhone holds the workout and needs to be nearby. That's why the watch and phone can't disagree about your sets."),
            ("Does Gym Twins write workouts to Apple Health?", "No. Gym Twins reads Apple Health and never writes to it."),
        ],
        "links": [("workout-log-backup/", "How to keep your workout log safe"), ("workout-log-app/", "A simple workout log for iPhone"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "workout-app-kg-lbs",
        "title": "Switch kg and lb Without Breaking Your Workout History",
        "desc": "Why switching a workout app from kg to lb can scramble old sets, how to log in a gym that mixes kg and lb equipment, and how Gym Twins handles units.",
        "kicker": "Units",
        "h1": "How to switch between kg and lb without scrambling your workout history",
        "twin": ("twin-lv3-flex", "A level 3 twin flexing"),
        "answer": "A workout app should save every weight in one unit behind the scenes and convert it only when it shows it to you. Then switching from kg to lb changes how the numbers look, not what you lifted. Problems start when an app keeps the number you typed and relabels it when you flip a setting. Gym Twins saves weights in kilograms and shows kg or lb to match your iPhone, with a switch in Settings that changes only the display.",
        "sections": [
            ("What goes wrong when you switch units", "<ul><li><strong>Old sets get the wrong label.</strong> A face pull you did at 42.5 kg suddenly reads 42.5 lb, and your progress chart drops by more than half overnight.</li><li><strong>Suggested weights jump.</strong> The app's next target is worked out from numbers that now mean something else.</li><li><strong>Rounding piles up.</strong> Each switch back and forth converts and rounds again, so a 60 kg bench slowly turns into 59.9 or 60.3.</li></ul>"),
            ("Why it happens", "<p>Some apps store the number you typed together with a unit label, per exercise or for the whole account. When you change the setting, they either relabel the old numbers without converting them, or convert them and save the rounded result over the original. Both change your history. An app that keeps one unit underneath and converts only on screen has nothing to rewrite.</p>"),
            ("Training in a gym with kg and lb equipment", "<p>Many gyms mix both: dumbbells in pounds, a machine stack in kilograms, Olympic plates in either. A few habits keep your log honest:</p><ul><li><strong>Pick one unit for your log</strong> and convert the odd machine to it. 1 kg is about 2.2 lb, and 1 lb is about 0.45 kg.</li><li><strong>Watch the bar.</strong> A standard Olympic bar is 20 kg, which is 44 lb, not 45.</li><li><strong>Log what moved, not what was printed.</strong> If the stack says 50 and you know it's pounds, log about 22.5 kg.</li></ul>"),
            ("How Gym Twins handles kg and lb", "<p>Gym Twins saves every weight in kilograms and every height in centimetres. What you see follows your iPhone: pounds and feet if your iPhone uses US measurements, kilograms and centimetres otherwise.</p><p>To choose for yourself, open Settings, then Units, and pick Auto, Metric or Imperial. The switch changes only how numbers are shown, so your past workouts stay exactly as you logged them. One unit applies to the whole app, so in a mixed gym, convert the odd machine before you log it.</p>"),
        ],
        "faq": [
            ("Does switching from kg to lb change my past workouts in Gym Twins?", "No. Weights are saved in kilograms, and the Units setting only changes how they are shown."),
            ("How do I switch Gym Twins to pounds?", "Open Settings, then Units, and choose Imperial. Auto follows your iPhone: pounds if it uses US measurements, kilograms otherwise."),
            ("Can I use kg for one exercise and lb for another?", "No. One unit applies to the whole app. Convert a machine in the other unit before you log it: 1 lb is about 0.45 kg."),
        ],
        "links": [("workout-log-app/", "A simple workout log for iPhone"), ("workout-log-backup/", "How to keep your workout log safe"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "gym-rest-timer",
        "title": "Rest Timer Between Sets That Runs on the Lock Screen",
        "desc": "Why gym rest timers stop when the screen locks, how long to rest between sets, and how the Gym Twins rest timer runs on the Lock Screen and Dynamic Island.",
        "kicker": "Rest timer",
        "h1": "A rest timer between sets that keeps running when your phone locks",
        "twin": ("twin-lv2-idle", "A level 2 twin catching its breath"),
        "answer": "A rest timer lets you down when it lives only inside the app: lock the phone or switch to your music and you lose the count. A timer that saves its end time and shows it on the Lock Screen keeps counting whatever the app is doing. In Gym Twins the rest starts by itself when you finish a set, counts down on the Lock Screen and in the Dynamic Island, and a Set time! notification tells you when it's over.",
        "sections": [
            ("Why rest timers let you down", "<ul><li><strong>They stop when the screen locks</strong> or when you open another app, and you come back to a frozen number.</li><li><strong>They stay quiet.</strong> The rest ends while the phone is in your pocket and nothing tells you.</li><li><strong>They need extra taps</strong> to start after every set, so you stop using them.</li><li><strong>They forget.</strong> If the app closes in the middle of a rest, the countdown is gone.</li></ul>"),
            ("How long to rest between sets", "<p>There is no single right number, but these are common starting points:</p><ul><li><strong>Heavy compound lifts</strong> such as squats, deadlifts and bench press: 2 to 5 minutes.</li><li><strong>Most muscle-building work</strong> in the 8 to 12 rep range: about 1 to 2 minutes.</li><li><strong>Light accessory and isolation work:</strong> 30 to 90 seconds.</li></ul><p>If your next set keeps falling well short of the last one, rest longer. Timing your rests at all matters more than the exact number, because it keeps one session comparable with the next.</p>"),
            ("What to look for in a rest timer", "<ul><li>It starts on its own when you finish a set.</li><li>You can see it without unlocking the phone.</li><li>Adding time or skipping is one tap.</li><li>It tells you when the rest is over, with a sound or a buzz.</li><li>It survives the app closing.</li></ul>"),
            ("How the Gym Twins rest timer works", "<p>When you mark a set done in a live workout, a 90-second rest starts by itself. Tap +30 s to add time or Skip to end it early.</p><p>The workout's Live Activity shows the countdown on the Lock Screen and in the Dynamic Island, with +30 s and Set done buttons, so you can mark the next set without opening the app. On Apple Watch, the same countdown runs on your wrist.</p><p>When the rest is over, a Set time! notification arrives with a sound, if you have allowed notifications for Gym Twins. The end time is saved, so if the app closes mid-workout, the countdown is still right when you come back.</p>"),
        ],
        "faq": [
            ("Does the Gym Twins rest timer keep running when my phone is locked?", "Yes. The countdown shows on the Lock Screen and in the Dynamic Island, with +30 s and Set done buttons."),
            ("Can I change how long I rest in Gym Twins?", "Every rest starts at 90 seconds. Tap +30 s to add time or Skip to end it early."),
            ("Will Gym Twins tell me when my rest is over?", "Yes, with a Set time! notification, if you have allowed notifications for Gym Twins."),
        ],
        "links": [("apple-watch-gym-app-sync/", "Why gym apps on Apple Watch fall out of sync"), ("workout-log-app/", "A simple workout log for iPhone"), ("contact.html", "Support and FAQ")],
    },
    {
        "slug": "workout-app-no-ads",
        "title": "A Workout App With No Ads: What to Check Before You Pay",
        "desc": "Why workout apps fill up with ads, upgrade pop-ups and extra tiers, what to check before you pay, and how Gym Twins keeps to one subscription and no ads.",
        "kicker": "Ads and upsells",
        "h1": "Why workout apps fill up with ads and upsells, and what to check before you pay",
        "twin": ("twin-lv5-idle", "A level 5 twin standing tall"),
        "answer": "Free workout apps pay for themselves with ads or with constant prompts to upgrade, and both tend to land between your sets. Paid apps can add tiers on top of the subscription you already have. Before you commit, check what the price includes and whether anything else is sold inside the app. Gym Twins has no ads and one subscription, and its gems can't be bought.",
        "sections": [
            ("Where ads and upsells come from", "<ul><li><strong>Ad-funded free tiers.</strong> Banners on the log screen, or a video before you can save a workout.</li><li><strong>Upgrade prompts.</strong> A pop-up every time you tap something that's locked, sometimes in the middle of a session.</li><li><strong>Tiers on tiers.</strong> A paid plan, then a higher plan with the feature you actually wanted.</li><li><strong>Coins for sale.</strong> An in-app currency that you can earn slowly or buy quickly.</li></ul>"),
            ("Why it matters at the gym", "<p>A workout app is open while you train, with sweaty hands and a rest timer running. An ad or a sales screen at that moment costs you a set, or makes you close the app and log from memory later. It also changes what the app is built to do: keep you tapping, rather than get you in and out of the gym.</p>"),
            ("What to check before you pay", "<ul><li><strong>The In-App Purchases list</strong> on the App Store page. It shows every item the app sells. A few plans of one subscription is simple; a long list of tiers and coin packs is not.</li><li><strong>What the subscription includes.</strong> Read the subscription screen for anything that still says “upgrade”.</li><li><strong>What happens when you stop paying.</strong> Does your log stay, or does it go behind a lock?</li><li><strong>Whether the app is free at all.</strong> A free download can still need a subscription after the first screen.</li></ul>"),
            ("How Gym Twins does it", "<p>Gym Twins has no ads. It sells one thing: the Gym Twins Pro subscription, in plans that differ only in how often you pay. The weekly plan comes with a 3-day free trial.</p><p>Gems, which you spend in the Shop on a streak freeze, a level shield or an XP boost, are earned from workouts, daily quests and milestones. They can't be bought.</p><p>To be clear about the trade-off: Gym Twins is not a free app. You need a free trial or a subscription to use it. When a subscription ends, your progress pauses: days without a subscription don't count as missed, and your twin waits for you.</p>"),
        ],
        "faq": [
            ("Does Gym Twins have ads?", "No. Gym Twins shows no ads. The only thing it sells is the Gym Twins Pro subscription."),
            ("Can I buy gems in Gym Twins?", "No. Gems are earned from workouts, daily quests and milestones, and can't be bought."),
            ("Is Gym Twins free?", "No. Gym Twins is a subscription app. The weekly plan comes with a 3-day free trial."),
        ],
        "links": [("workout-app-free-trial/", "How to try a workout app without a surprise charge"), ("workout-progress-after-subscription/", "What happens to your progress when a subscription ends"), ("contact.html", "Support and FAQ")],
    },
]


def article_ld(a, lang="en"):
    url = i18n.url(f"{a['slug']}/", lang) if lang != "en" else f"{SITE}{a['slug']}/"
    org = {"@type": "Organization", "name": "Gym Twins", "url": SITE, "logo": {"@type": "ImageObject", "url": f"{SITE}Assets/icon.png"}}
    return {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"],
            "mainEntityOfPage": url, "url": url, "image": f"{SITE}Assets/og-image.png", "datePublished": PUBLISHED,
            "dateModified": PUBLISHED, "author": org, "publisher": org, "inLanguage": lang}


def page(a, lang="en"):
    en_path = f'{a["slug"]}/'
    a = i18n.localized_page(a, lang)
    sheet, label = a["twin"]
    sections = "".join(f'<section class="ex-block card"><h2>{e(h)}</h2>{body}</section>' for h, body in a["sections"])
    faq = "".join(f'<details class="card"><summary>{e(q)}</summary><div class="faq-answer"><p>{e(ans)}</p></div></details>' for q, ans in a["faq"])
    more = "".join(f'<li><a href="{link(lang, 1, href)}">{e(text)}</a></li>' for href, text in a["links"])
    home, guides = ui(lang, "ui.home", "Home"), ui(lang, "ui.guides", "Guides")
    hub_url = i18n.url("guides/", lang) if lang != "en" else f"{SITE}guides/"
    ld = [article_ld(a, lang), faq_ld(a["faq"]), breadcrumbs([(home, i18n.home_url(lang)), (guides, hub_url), (a["kicker"], None)])]
    body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="{ui(lang, "ui.breadcrumb", "Breadcrumb")}"><a href="{link(lang, 1, "")}">{home}</a> / <a href="{link(lang, 1, "guides/")}">{guides}</a></nav>
        <header class="ex-head">
          <div class="ex-art card guide-twin">{twin(sheet, label, lang)}</div>
          <div>
            <span class="section-kicker">{e(a["kicker"])}</span>
            <h1>{e(a["h1"])}</h1>
            <p class="ex-answer">{a["answer"]}</p>
          </div>
        </header>
        {sections}
        {cta(lang, ct="article")}
        <section class="faq guide-faq"><h2>{ui(lang, "ui.questions", "Questions")}</h2>{faq}</section>
        <section class="ex-related"><h2>{ui(lang, "ui.readNext", "Read next")}</h2><ul class="guide-links">{more}</ul></section>
      </div>
    </article>
'''
    return head(a["title"], a["desc"], en_path, 1, ld, image=f"Assets/og/{en_path[:-1]}.jpg", lang=lang) + navbar(1, None, lang) + body + footer(1, lang, en_path)


HUB_GROUPS = [
    ("Training habits", ["workout-streak-tracker", "rest-day-streak", "gym-consistency", "missed-workout-day", "gym-app-for-beginners"]),
    ("Programs and logging", ["structured-workout-program", "workout-plan-for-your-gym-equipment", "workout-log-app", "workout-log-backup", "apple-watch-gym-app-sync", "gym-rest-timer", "workout-app-kg-lbs"]),
    ("Choosing a gym app", ["workout-app-free-trial", "workout-progress-after-subscription", "workout-tracker-no-account", "workout-app-no-ads"]),
]


HUB = {
    "title": "Gym Guides: Streaks, Programs and Choosing an App | Gym Twins",
    "desc": "Practical gym guides: staying consistent, missed workouts, rest days, programs that fit your gym, free trials and keeping your workout log safe.",
    "h1": "Gym guides",
    "answer": "Straight answers to the questions that come up when you train: how to stay consistent, what to do after a missed day, how to pick a program that fits your gym, and what to check before you pay for a gym app.",
    "twin": "A level 3 twin flexing",
    "toolsTitle": "Free calculators",
    "toolsText": 'Put numbers on it: the <a href="../body-fat-calculator/">body fat calculator</a>, the <a href="../calorie-calculator/">calorie and macro calculator</a> and the <a href="../one-rep-max-calculator/">one-rep max calculator</a>.',
}


def hub_keys():
    out = {f"hub.guides.{k}": v for k, v in HUB.items()}
    out.update({f"hub.guides.group{i}": name for i, (name, _) in enumerate(HUB_GROUPS)})
    return out


def hub(lang="en"):
    pages = {p["slug"]: i18n.localized_page(p, lang) for p in GUIDES + ARTICLES}
    listed = [s for _, slugs in HUB_GROUPS for s in slugs]
    missing = sorted(set(pages) - set(listed))
    if missing or len(listed) != len(set(listed)):
        raise SystemExit(f"guides hub: every guide once, missing {missing}")
    h = HUB if lang == "en" else {k: i18n.T(lang)(f"hub.guides.{k}") for k in HUB}
    tools_text = h["toolsText"] if lang == "en" else i18n.localize_links(h["toolsText"], "guides/", lang)
    group_name = lambda i, name: name if lang == "en" else i18n.T(lang)(f"hub.guides.group{i}")
    groups = "".join(
        f'<section class="ex-block card"><h2>{e(group_name(i, name))}</h2><ul class="guide-links">'
        + "".join(f'<li><a href="{link(lang, 1, s + "/")}">{e(pages[s]["h1"])}</a><br><span class="hub-desc">{e(pages[s]["desc"])}</span></li>' for s in slugs)
        + "</ul></section>"
        for i, (name, slugs) in enumerate(HUB_GROUPS))
    if lang == "en":  # the comparison pages exist only in English
        import compare
        groups += compare.hub_group()
    page_url = (lambda s: i18n.url(s, lang)) if lang != "en" else (lambda s: f"{SITE}{s}")
    items = [{"@type": "ListItem", "position": i + 1, "url": page_url(f"{s}/"), "name": pages[s]["h1"]} for i, s in enumerate(listed)]
    home = ui(lang, "ui.home", "Home")
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": h["h1"], "url": page_url("guides/"), "inLanguage": lang,
           "mainEntity": {"@type": "ItemList", "itemListElement": items}}, breadcrumbs([(home, i18n.home_url(lang)), (ui(lang, "ui.guides", "Guides"), None)])]
    body = f'''    <article class="ex">
      <div class="container ex-wrap">
        <nav class="crumbs" aria-label="{ui(lang, "ui.breadcrumb", "Breadcrumb")}"><a href="{link(lang, 1, "")}">{home}</a></nav>
        <header class="ex-head">
          <div class="ex-art card guide-twin">{twin("twin-lv3-flex", h["twin"], lang)}</div>
          <div>
            <span class="section-kicker">{ui(lang, "ui.guides", "Guides")}</span>
            <h1>{e(h["h1"])}</h1>
            <p class="ex-answer">{h["answer"]}</p>
          </div>
        </header>
        {groups}
        <section class="ex-block card"><h2>{e(h["toolsTitle"])}</h2><p>{tools_text}</p></section>
        {cta(lang, ct="hub-guides")}
      </div>
    </article>
'''
    return head(h["title"], h["desc"], "guides/", 1, ld, og_type="website", image="Assets/og/guides.jpg", lang=lang) + navbar(1, None, lang) + body + footer(1, lang, "guides/")


def generate(root, lang="en"):
    for a in ARTICLES:
        out = i18n.out_dir(root, f'{a["slug"]}/', lang)
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(a, lang), encoding="utf-8")
    out = i18n.out_dir(root, "guides/", lang)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(hub(lang), encoding="utf-8")
    return len(ARTICLES) + 1
