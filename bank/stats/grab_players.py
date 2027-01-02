"""Midfield and defending stats for a round (Wed/Thu/Sat/Sun grids): adds Stats Hub per-player figures that getMatchDetails lacks
(key passes, passes completed, duels won, interceptions) to a raw round file made by grab.py.

  python3 grab_players.py <raw.json>

Run after calling getPlayerStats(playerId, statType, competitionId, limit 1, appearances 'played') for every player who played for the
candidate clubs (ids are in raw.json: matches[].players.<side>.rows[].playerId). mid2 needs keyPasses and passesCompleted (xA comes with
the match); def2 needs duelsWon and interceptions (tackles come with the match). Cost: one call per player per stat, about 14 x 2 = 28 a club.
Reads the results from this session's transcript, so nothing is retyped; a player with no result for that match stays unknown and
make_grid.py leaves his club out of the grid."""
import json, sys, glob, os
raw_f = sys.argv[1]; raw = json.load(open(raw_f))
COL = {'keyPasses': 'keyPasses', 'passesCompleted': 'passesCompleted', 'duelsWon': 'duelsWon', 'interceptions': 'interceptions'}
got = {}   # (player name, match suffix) -> {stat: value}
def take(s):
    j = json.JSONDecoder().raw_decode(s)[0]; rs = j.get('requestedStat', {}); col = rs.get('column')
    if col not in COL: return
    name = j['context'].split(' (')[0]
    for m in j.get('matches', []):
        got.setdefault((name, m['matchId'].split('.')[-1]), {})[col] = m.get(col, 0)
def walk(o):
    if isinstance(o, str):
        if o.startswith('{"context"') and '"requestedStat"' in o: take(o)
    elif isinstance(o, dict): [walk(v) for v in o.values()]
    elif isinstance(o, list): [walk(v) for v in o]
for f in sorted(glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')), key=os.path.getmtime, reverse=True)[:3]:
    for line in open(f):
        if 'requestedStat' in line:
            try: walk(json.loads(line))
            except Exception: pass
n = 0
for m in raw['matches']:
    suf = m['data']['matches']['id'].split('.')[-1]
    for side in ('home', 'away'):
        for r in m['players'][side]['rows']:
            for k, v in got.get((r['name'], suf), {}).items(): r[k] = v; n += 1
json.dump(raw, open(raw_f, 'w'), ensure_ascii=False)
print(n, 'figures added from', len(got), 'player results')
