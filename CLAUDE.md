# The Daily Kick Off (TDKO) · project guide

Read this first in every session, including scheduled runs. The detailed decision log is `bank/themes/PLAN.md`; this file is the summary that must never be lost.
Last full review: 9 Dec 2026.

## What we're building
**The ultimate daily football quiz.** tdko.app: 13 free daily football puzzles (12 until Counter Attack joined on Mon 14 Dec 2026), a new set every midnight, with streaks, stats and share cards.
- **Multiplayer** for home play (watch-party on the telly), travel and quiz masters: up to 6 phones in a room, a host screen and a live leaderboard.
- **Regular events (Cup Specials):** themed sets for real-world football moments (FA Cup rounds, Champions League nights, derbies, finals, Christmas), sitting alongside the daily puzzles.
- **Revenue later:** TDKO Pro (subscription: in-depth stats, archive, extra time, Multiplayer Pro, private leagues, no ads, make-your-own quiz). Shown as "Coming soon" for now. Sign-in and the high-level leaderboards are free (owner, 11 Dec 2026), so they're not in the Pro list.
- **Automate as much as possible** using rules, logic and well-sourced data: a question bank with checks, a Scheduler, scheduled tasks for nightly/weekly work, and a daily check on any facts that can still change.

## The owner's standing rules
- **Preview first. Push live ONLY when the owner says "go live".** Build → screenshot → send for approval.
- **Every fact source-checked, never from memory.** Show the source on every sign-off page. Stats Hub (connector) may be used for proof. If a figure can change (active players), flag it as live so the daily live-stat check re-checks it the day before.
- **Never expose** the personal email `amarchauhan87@googlemail.com`. Public addresses only: `hello@tdko.app`, `tdkickoff@gmail.com`.
- **Training Ground is the test area / sandbox.** Most development happens there first, before going live on the main site. Unless something new is in development there, it should mirror the live site exactly.
- **Training Ground codes are private**: never in page source, screenshots or messages. Never ask for the `BANK_ADMIN_KEY`.
- **Talk in dates** (e.g. "Sat 9 Jan"), keep messages short, plain English.
- **Design: consistency in design and appearance is 100% key.** Nothing should look odd or out of place: attention to detail, tidy, the same sizes, heights, spacing and type wherever the same kind of thing appears. The overall look and feel is simple, bold and within the theme palette (palettes may change across game modes, e.g. Cup Specials). No scrolling inside games, collapsible sections, gender-inclusive wording.
- **Site wording: short and snappy (owner, 11 Dec 2026).** Players don't want to read; the page should show them what to do. Say what to do, not why. One short line beats two; cut reassurances, caveats and explanations nobody asked for (e.g. "Just for fun: they don't count towards…", "Only signed-in players appear here…"). If the button or layout already makes it clear, write nothing. Full rules belong in How to play / FAQ, not on buttons, tiles, notes or pop-ups.
- **Subtitle (typewriter) text, wherever it's used:** 66 ms a letter, the TDKO default (owner, 11 Dec 2026, set on Counter Attack), with a 2-second pause before each new question starts typing.
- **Promo videos (owner, 13 Dec 2026): right first time.** Clean, smooth transitions and even section lengths from the first render, with screenshots that show the real thing (the actual game or event page in play, not menus or tiles). Use the reel engine in `toughie/reels` (`make.js` + `stage.html`, music from `music.py`): `scene()` for headline changes, `swap()` when the phone's page changes with the headline (words fade, old page crossfades into the new), `xfade()` for page changes under the same headline, `glide()` for scrolling, never an instant scroll or a bare page load on camera. Plan the timeline first (equal sections, voiceover lines that fit), check a frame-by-frame strip of every transition before sending, and send once. No hi-hat/pulsing beats.
- **Code quality:** always look to optimise and keep the code efficient and tidy. No messy back end: reuse what exists (e.g. the Cup Special builders reuse the 12 Days builders), remove dead code and stale files, keep one source of truth for each thing.
- **Multiplayer plays from the FULL bank.** While an event is being built or is running, event work must not touch the daily puzzles. Once an event has finished, its puzzles can drop into the bank and be used again in the future.
- Update the **Scheduler** whenever the bank changes. Keep the **Social Kit** artifact updated with weekly Toughies and promos.
- Sign-off before anything new goes into the bank: publish a sign-off page (artifact), wait for approval, then load.
- **Sign-off emails (owner, 13 Dec 2026):** when anything is ready to sign off or approve, email the owner (via the scheduled task's email notification, or ask the owner to check); the owner reviews the same day.
- **Keep the documentation up to date after every major update** (a new game or feature, a rule or scoring change, a new Cup Special, a data or privacy change, a new scheduled task, anything that goes live): update this file and the **TDKO Internal Record** (Claude Docs: https://claude.ai/artifact/HJpqenRNnQSEFWVjj2PYsj), including a dated line in its Decisions log and its as-of date. The Record is the owner's private account of how the site works and why (for the owner, any helper and a solicitor's review); this file is Claude's working guide.

## Puzzle rules (decided by the owner)
- Squad Goals: **never Greece Euro 2004**. Favour FA Cup and League Cup finals, especially underdog winners.
- Difficulty: lists/questions covering **2000 or earlier are Hard**. Easier early in the week, tougher at weekends.
- Themed days are **not** part of the daily: they run as Cup Specials. On an event day the daily stays ordinary.
- Fill gaps in the bank (e.g. if 5 of the last 10 World Cup winners are in, add the other 5).
- Spread similar puzzles out (e.g. Offside "who didn't start this final" never several days running). Within one game's day, never two questions on the same niche competition (e.g. two MLS Cup questions; owner, 11 Dec 2026): one a day for niche ones (MLS, AFCON, Copa América, play-offs/second tier, Scottish, Olympics, Ballon d'Or), two at most for the big ones (World Cup, Euros, Champions League, UEFA Cup/Europa League, FA Cup, League Cup, top flights). `bank/counter/plan.py` enforces and checks this. No answer reused across games on the same day where one game has a small answer pool.
- Sources: see "Data sources" below.
- More detail (Fast Break variety, Clean Sweep clocks and levels, Tiki-Taka-Toe square rules, clash rule): `bank/themes/PLAN.md`.

## Data sources (which to use when)
- **Stats Hub (connector): first choice for recent facts and figures.** Quick, structured and checkable: fixtures, results, line-ups, player and team stats, gameweek data. Best from about 2016 (FA Cup and League Cup from about 2021; some older finals have no line-ups). For a past match, `getFixturesByDate(date, competitionId)` for the id, then `getLineups(matchId, teamId, startingLineup)`. It sometimes fails for a moment: retry once. Link the Stats Hub page as the source.
  Competition ids: FA Cup `fa-cup.0yk15qy` · League Cup `efl-cup.1qhwu7b` · Champions League `uefa-champions-league-europe.1xa8iez` · Euro `euro-europe.1ni8uu8` · World Cup `fifa-world-cup-world.0zqbmfa`.
- **Wikipedia: best for all-time records, history and lists.** Bigger jobs take longer (one page at a time, and the fetcher only opens a page that a web search has returned first). Its line-up and score templates often don't come through: use the infobox, or the mirror `en.wikipedia-on-ipfs.org` when the main page fails.
- **Other good sources:** RSSSF (plain-text tournament results and national-team records, excellent for Cup Runs), the FA / UEFA / club official sites, fchd.info and club history sites for English cups, Goal / ESPN / The Analyst for recent all-time lists (check the article date).
- Pick the quickest reliable source for the job: Stats Hub for anything recent, Wikipedia/RSSSF for all-time. Where two sources disagree, say so on the sign-off page and pick the one with the clearer method.

## Flagship games (owner, 11 Dec 2026)
**Fast Break and Counter Attack are TDKO's two flagship puzzles.** Protect their quality first. Counter Attack in Multiplayer is paused (owner, 13 Dec 2026): it's planned as a paid add-on (TDKO Pro), not a free Multiplayer game.

## Fast Break: the main game (our USP)
Fast Break is the staple: the game we test people on and the one we want them to come back to every day. Protect its quality above everything else.
- **Format:** 20 multiple-choice questions, 4 options each, 12 seconds per question, no pausing. Up to 5 points a question (faster answers score more), 100 in total. One go a day.
- **Difficulty volume:** Q1–10 easy, Q11–19 medium, Q20 hard (10 / 9 / 1). Keep the gradual climb every day.
- **Variety, every day:** no more than 2 questions on one club; no player twice in a day (as subject or answer); each question format at most once a week (e.g. "Which country hosted the X World Cup?"); mix topics (clubs, countries, grounds, managers, transfers, finals, records, awards, eras, different leagues and countries).
- **No repeats across games:** no answer that appeared in any game the day before.
- Wrong options must be plausible (same type and era as the answer). Every question sourced. The weekly check script flags anything that breaks these rules before sign-off.
- Cup Special versions keep the same shape (badged Medium / Hard / Super hard; 12 Days used 30 questions, the FA Cup set 20).

## How each game plays (from its How to play; keep puzzles within these rules)
- **Who's That Baller:** one mystery footballer; start with position, nationality and 100 points; each extra clue costs 10; a wrong guess opens the next clue and costs the same; all 10 clues open leaves one last guess for 10. Needs youth club, first three clubs (apps · goals), caps and goals, career apps and goals, top honour, top award.
- **Squad Goals:** a famous starting XI from a final; each player's position plus nationality (club sides) or club (national sides); start on 100; each wrong guess costs 10, hit 0 and the sheet is taken away; hints (team, competition, year, captain) cost points.
- **Link Up Play:** five footballers, each linked to the next; clue is position, nationality and the link; 20 points per player; letters hint costs 5; skip scores 0; wrong guesses free. Each clue must point to one player only.
- **In The Mixer:** a footballer's name as an anagram phrase (letters must match exactly); start on 100; two hints at 30 each; four wrong guesses at 10 each, the fourth is game over.
- **Offside:** nine players, eight share a club, country or trophy, one doesn't; three flags: 100 / 60 / 30; at full time the link is shown.
- **Top Four:** one question, four answers to put in order; unlimited tries, correct places lock green; 100 inside 10 seconds, then 10 fewer every 5 seconds, 0 at 55 seconds. No ties.
- **Tiki-Taka-Toe:** 3×3 grid; rows are a club or country, columns a country, club, trophy or career fact; each player once; club × trophy means won it while at that club, nationality × achievement at any time; five lives; ~11 points a square. Aim for roughly 3–40 valid answers per square. **A right answer must never make the grid impossible** (owner, 10 Dec 2026): for every square and every player who fits it, the other eight must still be fillable with different players. `bank/tiki/check_complete.py` (run by `checks.py`) checks every classic grid; `make_grid.py` and `make_xmas_d12.py` refuse stats grids that fail. At full time a missed square shows a player not already used.
- **Shirt Swap:** guess the surname on the back of the shirt in six tries; three shirts a day (5, 6, 7 letters); one-name players count as their surname; every guess must be a footballer's surname (answers must be in the guess list); 100 in one guess, 15 less per wrong guess, sixth wrong is 0; finishing any shirt completes the day.
- **Ranked Highly:** higher or lower on one stat; five calls that get closer as you go; start on 100, each wrong call costs 20. Never two equal values next to each other.
- **Clean Sweep:** one list of 10, 15 or 20 footballers (3 / 4 / 5 minutes); names go in the moment they're right, surname is enough, accents and small typos fine; wrong guesses free; points run down with the clock, name all to keep what's left, miss any and it's 0. Lists must be complete, with a clean cut-off and an "as of" date.
- **Cup Run:** every team the winners beat on the way, round by round; start on 100; each wrong guess or showing the next round yourself costs 10 and uses a guess; four used or 0 points and it's over; hints (competition, year, final score) 20 each.

## Multiplayer: the same puzzles, played competitively
Multiplayer runs differently from the daily because it's head to head: everyone plays the same puzzle at the same time and it's points against your friends, not your own score out of 100. Don't carry daily scoring rules over to it, or the other way round.
- **Room:** up to 6 phones; one host shares a four-letter code (up to 3 hosted quizzes a day per device, unlimited joining). Optional TV screen at tdko.app/tv showing questions, clock and leaderboard. Everyone for themselves, or 2 / 3 teams (team score = its players' points added). Quick chat with set messages and emoji only (no typing, nothing to moderate).
- **Games and lengths (Short / Standard / Long):**
  - Fast Break: 10 / 15 / 20 questions; same question and 10-second clock for all; right answer 100 plus up to 50 for speed.
  - Who's That Baller: 1 / 3 / 5 players; a new clue every 10 seconds; 1,000 on the first clue, 100 less per clue; unlimited guesses.
  - Clean Sweep: 1 / 3 / 5 lists; first to name a player takes it; each name 1,000 falling to 100 with the clock; once taken it's gone.
  - Ranked Highly: 1 / 3 / 5 rounds; call within 10 seconds; up to 100 for speed; a wrong call puts you out of the round.
- **Typed answers:** capitals, accents, spaces and symbols ignored; surname enough, first name alone never counts; Who's That Baller needs exact spelling; Clean Sweep allows one wrong letter (5–8 letters) or two (9+); a surname shared by two listed players gets both.
- **Flow:** scores and what's next between rounds, everyone taps I'm ready, then a 5-second countdown (host can start straight away; host can pause, skip or end). Ties for first: tied players spin a wheel to pick a played game, then sudden death.
- Plays from the **full bank** (`make_mp.py` builds the pool), so any approved puzzle can appear. Rules for players live in the Multiplayer FAQ and How to host pages: keep them in step with any change.

## The daily games (source file → game)
`one-touch.html` Fast Break · `whos-that-baller.html` Who's That Baller · `who-playedle.html` Squad Goals · `pass-and-connect.html` Link Up Play · `scramble-head.html` In The Mixer · `offside.html` Offside · `top-four.html` Top Four · `tiki-taka-toe.html` Tiki-Taka-Toe · `shirt-swap.html` Shirt Swap · `ranked-highly.html` Ranked Highly · `clean-sweep.html` Clean Sweep · `cup-run.html` Cup Run. Counter Attack (from Mon 14 Dec, second in the list) is built from `site-build/counter-attack.src.html` by `make_concepts.py` (run by package.py), its days from the bank (`export.py`); it shares streaks, percentile and the Pro card via `streak.html` + `pro-soon.html`, one counted go a day.
Day numbering: No. 1 = Mon 16 Nov 2026 (No. 47 = Fri 1 Jan 2027).

## Where things live
- **Site repo** `tdkickoff/tdko-site` (cloned at `/home/claude/tdko-site`): `main` is live (Cloudflare Pages, tdko.app); work on `preview/multiplayer`.
- **Backup repo** `tdkickoff/tdko-workshop` (at `/home/claude/workshop`): `db/`, `bank/`, `site-build/`, `game-src/`, `toughie/`, this file. Saved by `workshop/save.sh`.
- `/home/claude/db/tdko.db`: the question bank (SQLite). API in `db/bank.py`: `bank.q(...)`, `bank.sched(no, game, slot, qid)`, `bank.done()`; set `status='approved'` and `checked_on`. Then `python3 checks.py`.
- `db/make_seed.py` → `functions/api/_schedule.js` (the Scheduler on the Performance page; daily calendar to `last='2027-01-31'`, plus the Cup Specials calendar).
- `bank/final/inject.py` writes the daily `data/<game>.js` files.
- `site-build/`: page sources and build scripts. `cup-special.html` holds **EVENTS**, the Cup Special calendar (the owner's 2027 Football Schedule) that the site and Scheduler both read.
- Cup Specials: 12 Days of Christmas (`make_xmas*.py`, `twelve-days-hub.tpl`); FA Cup Third Round Fri 8 – Mon 11 Jan (moved from 9–10 Jan by the owner, 11 Dec) (`make_facup.py`, `fa-cup-hub.tpl`, puzzles in `bank/events/facup_r3_27.py`). They open to players on their own dates (12 Days from Fri 25 Dec, catch-up stays open; FA Cup Fri 8 – Mon 11 Jan, then closed); Training Ground can open them any time. While an event is on, its main-page button opens the event page (`page` in EVENTS).
- Plans and sign-off pages for each batch: `bank/jan/`, `bank/events/`, `bank/themes/PLAN.md`.
- TDKO Internal Record (Claude Docs): https://claude.ai/artifact/HJpqenRNnQSEFWVjj2PYsj — the owner's record of rules, data, privacy and decisions.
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
Every scheduled task starts by reading this file (from the backup repo). Any new task must do the same, and must be added to this list. Active tasks as of 13 Dec 2026 (six):
- Daily live-stat check, 06:53: re-checks tomorrow's live puzzles (`functions/api/_live.js`).
- Weekly Toughies, Sun 18:39: three cards added to the Social Kit.
- Cup Special reminder, daily 08:34: emails/pushes a week before each event starts.
- Mon 4 Jan 08:00: builds 12 Days Day 12 from Premier League gameweek 19 and goes live (pre-approved).
- TDKO January build, one-off Sat 2 Jan 2027 10:17: drafts the daily puzzles for 15–31 Jan, the full Tiki-Taka-Toe stats rotation and the Champions League MD7/MD8 and FA Cup R4 Cup Specials, all to preview with sign-off pages.
- Tiki-Taka-Toe stats grid, Mon and Thu 22:41: builds tomorrow's (Tue / Fri) stats grid from the last complete Premier League round. Draft to Training Ground until `bank/stats/APPROVED` exists, then live via `bank/stats/publish.sh` (grid data files only, never other preview work).

## Coming up
- Tiki-Taka-Toe stats grids (built 8 Dec): `bank/stats/` (grab.py saves Stats Hub match results from the session, make_grid.py builds `grids/<no>.json`, publish.sh). The game plays `kind:'stat'` grids from `live/tiki-stats.js` (never cached long: `_headers`; `data/` files are cached for a year, so anything published without a new file name goes in `live/`) over that day's classic grid (classic stays as the fallback); 12 Days Day 12 reuses the same support. Draft grids show in the Training Ground. Performance has a stats v classic table. Tue (attacking) and Fri (all-round) until the full daily rotation from 15 Jan is built (owner's rotation in PLAN.md; squares are a club's top two for each stat, sets att2/mid2/def2 in make_grid.py, so themed columns can't dead-end; Mon/Tue Medium, Wed/Thu Hard, Fri–Sun Super hard; weekends mix clubs across the six leagues; Mondays always Premier League) (midfield/defending need per-player Stats Hub calls; six leagues). Classic grids end No. 60 (Thu 14 Jan).
- **Counter Attack** (11 Dec; a daily for everyone from Mon 14 Dec; Training Ground keeps `?day=NN` and `?day=demo`; 340 questions No. 27–60 in the bank, loaded by `bank/counter/load.py`; `scheduler.py` keeps their source Fast Break questions out of Fast Break days): 10 Hard / Super hard questions, each read out letter by letter like a subtitle, then 10 seconds to answer by tapping (true/false, pick the genuine one of four, an A–Z first letter, or a number pad; a year counts in full or as its last two digits). Guess-the-match questions show a match card (score, goals and big moments, no names of the sides). Every day has one Guess the player question (question 3): the player's clubs in order as Cup Run-style crests (`bank/counter/crests.py`) plus a subtle clue (nationality, position, big honour); careers checked against Wikipedia infoboxes in `bank/counter/players.py` (34 retired players, max 8 clubs, loans only when fewer than 5 permanent spells). Who scored? (owner, 11 Dec): an illustrated, animated freeze frame of a famous goal (last pass, then the finish; card shows teams, keeper, minute, score and says "Illustration"); 10 in No. 27–60 (`bank/counter/goals.py`, sourced from match reports + Stats Hub; dot positions are drawn, not data), then one a day from Fri 15 Jan. Real positions planned for 2027 via StatsBomb open data (needs `raw.githubusercontent.com` allowed in settings and its licence checked for commercial use; Stats Hub has no positional data). A final with a Who scored? goal loses its match card. Daily sets No. 27–60 drafted by `bank/counter/plan.py` → `plan.json` (spare Hard Fast Break questions re-asked, 15 Stats Hub match cards, the daily player); sign-off page `bank/counter/signoff.py`. 10 points inside 3 seconds sliding to 5 at the buzzer, 100 in total. Ends with "you beat X% of today's players" (sample figures until an anonymous daily score tally is built; show only once 20 have played). Owner wants it as the second-best daily after Fast Break (a flagship game). Guess the player guidance (owner, 11 Dec): clue just needs a hint (nationality, position, award, etc.), max 8 clubs (if more, the latest 6 is fine as long as it's clear), one-club players are fine too (Carragher, Scholes, Giggs); mix it up in future batches. Prototype `counter-attack.html` from `site-build/counter-attack.src.html` + `make_concepts.py`; questions in `bank/counter/sample.json` (10 sourced).
- **Launch switch, midnight Mon 14 Dec 2026 (player's own clock):** `window.TDKO_ACC` in `gate.html` (and the same date check in `streak.html` TDKO_PCT_LIVE, `footer.html` account icon, account/boards pages, `counter-attack.src.html`, the privacy notice's `pv-new` text in `pages.py`, `_account.js` one-time wipe of test accounts at 00:00 UTC). Already live (pushed 11 Dec); nothing to do on the day except the owner pressing Publish app in Google Cloud. Until then players see the teasers (owner, 11 Dec): the account icon, Leaderboard links, the Leaderboards tile and the Counter Attack panel (second in the list, not counted) all open a coming-soon note (`tdkoSoon` in `footer.html`, texts in `TDKO_SOON_TXT`; Counter Attack is `teaser:true` in GAMES_ALL).
- **Free accounts and leaderboards** (owner, 11 Dec 2026; Training Ground, everyone from Mon 14 Dec): sign in with Google (`functions/api/_account.js` holds `CLIENT_ID` (Google Cloud project TDKO, set 11 Dec; the Google app must be published, or players added as test users, before anyone else can sign in); `auth.js` checks Google's signed token; sign-in lasts 180 days from the last visit (`keepSignedIn` in `_account.js` renews it at most daily on /api/me); only Google's account number is kept, never email/name). Streaks follow players across devices (`me.js` merges device history; a finished result is never replaced). All-time leaderboards count that uploaded history too, back to No. 1 (owner, 14 Dec 2026: keep it, "since day dot"), knowing past results come from the device and can't be verified. Generated, changeable names with a bad-word filter (whole-word list so Arsenal/Scunthorpe pass). Leaderboards from signed-in players only (`boards.js`): every game Today and All-time average, plus Overall Today (average across games played today, at least 3) and Overall All-time (at least 10 plays). Leaderboards colour: deep cyan #0891B2 (owner, 11 Dec). For TDKO Pro, `_boards.js` `settle` keeps 1st/2nd/3rd on every daily table (`user_podiums`) and each player's highest place on every all-time table (`user_best`), once a day is two days old (UTC), run after any leaderboard request, and each play's final percentile (`user_plays.pct`, `pct_n`); deleted with the account. Pro stats (owner, 11 Dec): scores, leaderboard finishes, streaks and percentiles, current and historic, per person per game; scores and streaks come straight from `user_plays`, nothing more granular needed. Finish screen (owner, 13 Dec 2026): one card on every game (`tdkoStreakCard` in `streak.html`): Streak and Best, then 'You beat X%' with a bar, then the leaderboard line (`tdkoBoardLine`): signed in and in today's top 100 shows the place in bold ('12th on today's board') plus 'Leaderboard ▸'; otherwise the link, or 'Sign in for the leaderboard ▸'. Only the gave-up warning keeps a note line. Counter Attack's finish screen matches the other games (Replay today's puzzle bar, Share my score, answers under 'See all 10 answers'); it shows a source link on each answer, the only game that does. Google sign-in app published (In production) 12 Dec. Fastest board (owner, 14 Dec 2026): each play's time from tapping the start button (#go) to full time is kept on the device (`tdko-t0`/`tdko-secs` in `streak.html`) and sent with signed-in results (`user_plays.secs`; a missing time can be filled in, a finished result never changes); 'Fastest (all 13)' ranks the total time for all 13 games in a day (give-ups count), Today and All-time average over full days (at least 3). All-time boards show each player's move since yesterday (green ▲ up or new, red ▼ down, orange ▬ level; `boards.js` ranks the same table without today's plays). Pages `account.html` (`site-build/account_body.html`) and `leaderboards.html` (`boards_body.html`), linked from the Training Ground bar. Percentile for everyone, no sign-in (`score.js`, anonymous: device id + first finished score a day; shows once 20 have played; `TDKO_PCT_LIVE` in `streak.html`, card under the streak card; Counter Attack shows today's spread). Launch on Mon 14 Dec is date-switched (see Launch switch); the owner must press Publish app in Google Cloud (Audience) before then. Counter Attack TG has `?day=demo` (one of every question type).
- League Cup Final Cup Special (28 Feb). The rest of the 2027 schedule in `cup-special.html`.
- Site wording review closed (owner, 13 Dec 2026): the 4 approved changes are live; the other 20 stay as they are.
- Puzzle idea queue: Premier League clean sheets / goals / assists by nationality (British only, non-British, one country).
- Puzzle idea queue (9 Dec): shirt numbers. Offside: eight famous wearers of one club's No. 7, 8, 9, 10 or 11 plus one who never wore it there (squad-number era from 1993–94 for English clubs, so there's a clean cut-off). Fast Break: famous numbered players ("Which number did X wear at Y?"), at most one a week under the format rule.
