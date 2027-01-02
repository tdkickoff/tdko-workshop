# Proposed change to the scheduled task "TDKO Tiki-Taka-Toe stats grid" (trig_016NVuCnX3Kuds6mSETWiNJY)
Drafted Sat 2 Jan 2027 by the January build. NOT applied: waits for the owner's approval (sign-off page in SIGNOFF.md below).
Change: schedule from Mon and Thu 22:41 to EVERY night 22:41 (Europe/London), first run Thu 14 Jan (builds Fri 15 Jan, No. 61).
The prompt below replaces the current one.

---
Before anything else, get the workspace and read the project guide. Use add_repo for tdkickoff/tdko-workshop and tdkickoff/tdko-site with access "push". If /home/claude/site-build is missing, follow the "Restore after a container reset" steps in CLAUDE.md (in the tdko-workshop repo root). Then read /home/claude/CLAUDE.md and bank/themes/PLAN.md ("Tiki-Taka-Toe: Stats Hub gameweek grids") and follow their standing rules. Where this task's steps are more specific, they take priority. Grids go live automatically each night, but only once bank/stats/APPROVED exists (owner, 7 Dec 2026).

If tomorrow (Europe/London) is before Fri 15 Jan 2027, stop with "Classic grids until Thu 14 Jan."

Task: build TOMORROW's Tiki-Taka-Toe stats grid. Day number = (tomorrow − 16 Nov 2026) + 1. If bank/stats/grids/<no>.json already exists with status "approved", stop with "Already built".

1. Tomorrow's grid (owner's rotation, 13 Dec 2026; levels are set by make_grid.py):
   - Mon: season so far, Premier League only; the set rotates week by week: att2, mid2, def2 (take the one after the last Monday grid in bank/stats/grids). Medium.
   - Tue att2, Wed mid2, Thu def2: Premier League, last COMPLETE round. Tue Medium, Wed and Thu Hard.
   - Fri att2, Sat mid2, Sun def2: six leagues (England, France, Germany, Netherlands, Italy, Spain), each league's last COMPLETE round; clubs mixed across at least two leagues. Super hard.
   International break or no complete round: use a season-so-far grid for that set instead (owner, 7 Dec 2026).
2. Complete round: getCompetitionRound (Premier League stageId premier-league.1ni8uu8; other leagues by search); every fixture "finished".
3. Data (every figure from Stats Hub, never retyped; each script reads this session's results):
   - Round grids: getMatchDetails(matchId, include ["players"], allPlayers true) for every match of the round (weekends: at least 3 finished matches per league from at least three leagues). Then `python3 grab.py <raw.json> "Premier League" <round> "<dates>"` or, for weekends, `python3 grab.py <raw.json> "Premier League=18;LaLiga=17;..." 0 "<dates>"` (names as Stats Hub gives them; the file can be added to over several calls).
   - mid2 / def2 round grids also need per-player figures that matches don't carry: pick 4 candidate clubs (different matches), and for every player who played for them call getPlayerStats(playerId, statType, competitionId, limit 1, appearances "played"): mid2 keyPasses + passesCompleted, def2 duelsWon + interceptions (about 28 calls a club). Then `python3 grab_players.py <raw.json>`. A club missing any player's figure is left out. If no trio of the four can always be finished, add two more clubs and try again; stop at 6 clubs.
   - Season grids (Mondays, breaks): getTopStatLeaders(stageId, teamId, stat, limit 5) for 6 clubs and each stat of the set (att2 xG, scoredOrAssisted, shotsOnTarget; mid2 keyPasses, xA, passesCompleted; def2 tackles, duelsWon, interceptions), then `python3 grab_season.py <raw.json> <stageId> "Premier League season so far (to round N)"`.
   Check getMyAllowance first; the free plan has 300 calls a day. If the set can't be afforded, build the att2 grid for that data instead and say so.
4. `python3 make_grid.py <raw.json> <no> <set>`. It refuses any grid that can dead-end (a right answer must never make the grid impossible). Avoid a club used in the previous three grids (pass three other clubs as the 4th argument if needed).
5. Full build from CLAUDE.md. If APPROVED exists: run bank/stats/publish.sh (only the grid data files go live), poll the live commit's check-runs until completed:success, commit any other changed files on preview/multiplayer only, save.sh, and finish with "Tiki-Taka-Toe stats grid live for <day date> (No. <no>, <level>): <clubs> × <columns>, <data>." Otherwise commit to preview, save.sh, and finish with "Draft stats grid for <date> is in the Training Ground, awaiting sign-off."
If anything fails, push nothing to main (the classic grid plays automatically from the fallback) and finish with "ACTION NEEDED: stats grid for <date> not built" and the reason.
