# TDKO weekly "Today's Toughie" pack

Made every Sunday evening for the week ahead. Posting days: **Wednesday, Thursday and Saturday** (one card each).

## What to make
1. Read the week's schedule from the bank (`../db/tdko.db` in this repo): `fact_schedule` (date_key YYYYMMDD, game_id, question_id) joined to
   `fact_question` (ext_id, difficulty_id 3 = Hard, prompt, answer, payload JSON). Games: `dim_game`.
2. For each posting day, pick the most interesting **Hard** item in that day's quizzes (Fast Break, Cup Run, Top Four,
   Who's That Baller, Squad Goals, Link Up Play, Clean Sweep, Ranked Highly...). Prefer things that start arguments and
   have a visual hook (a road to a trophy, a stat line, a ranking). The card's tag says where it is, e.g.
   "Hard · in today's Cup Run", and it must be posted on that day.
3. If a day has nothing strong, use one from the Toughies list (`toughie-captions.txt` + `toughie-answers.txt`, and any
   new ones the owner sends) that hasn't been used yet; see `used.txt`. Tag those by topic (e.g. "Premier League").
4. Check every fact against a published source on the web before using it (the bank's own answers are already checked;
   extra stats or claims on the card are not). Never guess. If a fact can't be confirmed, pick another item.
5. Never put the answer on the card or in the post caption. The answer goes in a reply the next day.

## How to make the cards
`node make_cards.js spec.json out/` (1080×1350 PNGs). See `example-spec.json` for the four layouts:
- `rows`: a results list (road to a trophy). `stats`: big stat tiles. `boxes`: "?" mystery tiles. `days`: Mon–Sun grid.
- Colours rotate through the TDKO palette: green, amber, coral, board (dark). Use three different ones each week.
- Headline: 2–3 short punchy lines, max ~16 characters a line. Keep the question to one or two sentences.
- Check each PNG by looking at it; the script warns if anything overflows.

## Captions (captions.txt in the pack)
For each card: posting day, the post text, and the answer reply for the next day. Style:
🧠 Today's Toughie: [hook] [emoji]
[question] 👇
Play today's [game] free at tdko.app   (or "New puzzles every day. Play free at tdko.app")
#TheDailyKickOff #FootballQuiz #[topic]
Use friendly, inclusive wording ("your mates", "they"); players can be "he". Only hello@tdko.app if an email is needed.
