# The Daily Kick Off (TDKO) · project guide

Read this first in every session, including scheduled runs. The detailed decision log is `bank/themes/PLAN.md`; this file is the summary that must never be lost.
Last full review: 8 Dec 2026.

## What we're building
**The ultimate daily football quiz.** tdko.app: 12 free daily football puzzles, a new set every midnight, with streaks, stats and share cards.
- **Multiplayer** for home play (watch-party on the telly), travel and quiz masters: up to 6 phones in a room, a host screen and a live leaderboard.
- **Regular events (Cup Specials):** themed sets for real-world football moments (FA Cup rounds, Champions League nights, derbies, finals, Christmas), sitting alongside the daily puzzles.
- **Revenue later:** TDKO Pro (subscription: accounts, archive, leaderboards, private leagues, no ads, make-your-own quiz). Shown as "Coming soon" for now.
- **Automate as much as possible** using rules, logic and well-sourced data: a question bank with checks, a Scheduler, scheduled tasks for nightly/weekly work, and a daily check on any facts that can still change.

## The owner's standing rules
- **Preview first. Push live ONLY when the owner says "go live".** Build → screenshot → send for approval.
- **Every fact source-checked, never from memory.** Show the source on every sign-off page. Stats Hub (connector) may be used for proof. If a figure can change (active players), flag it as live so the daily live-stat check re-checks it the day before.
- **Never expose** the personal email `amarchauhan87@googlemail.com`. Public addresses only: `hello@tdko.app`, `tdkickoff@gmail.com`.
- **Training Ground codes are private**: never in page source, screenshots or messages. Never ask for the `BANK_ADMIN_KEY`.
- **Talk in dates** (e.g. "Sat 9 Jan"), keep messages short, plain English.
- Design: **no scrolling inside games**, collapsible sections, gender-inclusive wording, consistent sizes and heights on the main buttons.
- **Multiplayer plays from the FULL bank.** Event work must never touch the daily puzzles or the existing bank.
- Update the **Scheduler** whenever the bank changes. Keep the **Social Kit** artifact updated with weekly Toughies and promos.
- Sign-off before anything new goes into the bank: publish a sign-off page (artifact), wait for approval, then load.

## Puzzle rules (decided by the owner)
- Squad Goals: **never Greece Euro 2004**. Favour FA Cup and League Cup finals, especially underdog winners.
- Difficulty: lists/questions covering **2000 or earlier are Hard**. Easier early in the week, tougher at weekends.
- Themed days are **not** part of the daily: they run as Cup Specials. On an event day the daily stays ordinary.
- Fill gaps in the bank (e.g. if 5 of the last 10 World Cup winners are in, add the other 5).
- Spread similar puzzles out (e.g. Offside "who didn't start this final" never several days running). No answer reused across games on the same day where one game has a small answer pool.
- Facts settled by the owner: Man City have won 8 FA Cups (after 2026). Senegal AFCON 2025 not used (awarded to Morocco on appeal). Wikipedia is an acceptable source.
- More detail (Fast Break variety, Clean Sweep clocks and levels, Tiki-Taka-Toe square rules, clash rule): `bank/themes/PLAN.md`.

## The 12 daily games (source file → game)
`one-touch.html` Fast Break · `whos-that-baller.html` Who's That Baller · `who-playedle.html` Squad Goals · `pass-and-connect.html` Link Up Play · `scramble-head.html` In The Mixer · `offside.html` Offside · `top-four.html` Top Four · `tiki-taka-toe.html` Tiki-Taka-Toe · `shirt-swap.html` Shirt Swap · `ranked-highly.html` Ranked Highly · `clean-sweep.html` Clean Sweep · `cup-run.html` Cup Run.
Day numbering: No. 1 = Mon 16 Nov 2026 (No. 47 = Fri 1 Jan 2027).

## Where things live
- **Site repo** `tdkickoff/tdko-site` (cloned at `/home/claude/tdko-site`): `main` is live (Cloudflare Pages, tdko.app); work on `preview/multiplayer`.
- **Backup repo** `tdkickoff/tdko-workshop` (at `/home/claude/workshop`): `db/`, `bank/`, `site-build/`, `game-src/`, `toughie/`, this file. Saved by `workshop/save.sh`.
- `/home/claude/db/tdko.db`: the question bank (SQLite). API in `db/bank.py`: `bank.q(...)`, `bank.sched(no, game, slot, qid)`, `bank.done()`; set `status='approved'` and `checked_on`. Then `python3 checks.py`.
- `db/make_seed.py` → `functions/api/_schedule.js` (the Scheduler on the Performance page; daily calendar to `last='2027-01-31'`, plus the Cup Specials calendar).
- `bank/final/inject.py` writes the daily `data/<game>.js` files.
- `site-build/`: page sources and build scripts. `cup-special.html` holds **EVENTS**, the Cup Special calendar (the owner's 2027 Football Schedule) that the site and Scheduler both read.
- Cup Specials: 12 Days of Christmas (`make_xmas*.py`, `twelve-days-hub.tpl`); FA Cup Third Round 9–10 Jan (`make_facup.py`, `fa-cup-hub.tpl`, puzzles in `bank/events/facup_r3_27.py`). Both Training Ground only until the owner says to open them to players.
- Plans and sign-off pages for each batch: `bank/jan/`, `bank/events/`, `bank/themes/PLAN.md`.
- Social Kit artifact: https://claude.ai/artifact/HzU6RA6uUm4pv8KWvnQJC9 (toughies.json + img/ + v/).

## Commands
Full build (after any change to sources or data):
```
cd /home/claude/site-build && python3 make_mp.py && python3 build.py https://tdko.app/ && python3 pages.py && python3 make_perf.py && python3 package.py
```
`build.py` rewrites sections of the main page from `gate.html`, `cup-special.html`, `pro-soon.html`, `footer.html`: edit those, not the built copy. `package.py` also runs `make_xmas.py` and `make_facup.py`.

After loading puzzles: `cd /home/claude/db && python3 checks.py && python3 make_seed.py && python3 /home/claude/bank/final/inject.py`, then the full build.

Preview: commit in `/home/claude/tdko-site` on `preview/multiplayer` and push. Commits use `git -c user.name=tdkickoff -c user.email=tdkickoff@users.noreply.github.com commit`, ending with the attribution lines from the session.

Go live (only on "go live"):
```
cd /home/claude/tdko-site; git fetch -q origin && git checkout -q main && git reset -q --hard origin/main && git merge -q --ff-only preview/multiplayer && git push -q origin main && git checkout -q preview/multiplayer
```
then poll `gh api repos/tdkickoff/tdko-site/commits/<sha>/check-runs` until `completed:success`, then `/home/claude/workshop/save.sh`.

**Save often:** run `/home/claude/workshop/save.sh` after every meaningful change. Containers get reset; anything not saved is lost.

## Restore after a container reset
If `/home/claude/site-build` is missing:
```
cd /home/claude && git clone https://github.com/tdkickoff/tdko-workshop workshop   # if not already present
cp -a workshop/db workshop/bank workshop/site-build . && cp workshop/game-src/*.html . && cp workshop/CLAUDE.md .
mkdir -p social/toughie/engine && cp -a workshop/toughie/. social/toughie/engine/
git clone https://github.com/tdkickoff/tdko-site && cd tdko-site && git checkout -B preview/multiplayer origin/preview/multiplayer
```
Then run the full build and check `git status` in `tdko-site` shows no unexpected changes. Playwright and Chromium are pre-installed (don't reinstall).

## Scheduled tasks (account-level)
- Daily live-stat check, 06:53: re-checks tomorrow's live puzzles (`functions/api/_live.js`).
- Weekly Toughies, Sun 18:39: three cards added to the Social Kit.
- Cup Special reminder, daily 08:34: emails/pushes a week before each event starts.
- Mon 4 Jan 08:00: builds 12 Days Day 12 from Premier League gameweek 19 and goes live (pre-approved).

## Coming up
- Tiki-Taka-Toe from 15 Jan: grids from Stats Hub gameweek stats (Tue–Mon rotation; completed gameweeks only; international breaks mix season and classic grids) — game support, nightly builder, scheduled task.
- Open the FA Cup Third Round to players before Sat 9 Jan. League Cup Final Cup Special (28 Feb). The rest of the 2027 schedule in `cup-special.html`.
- Puzzle idea queue: Premier League clean sheets / goals / assists by nationality (British only, non-British, one country).
