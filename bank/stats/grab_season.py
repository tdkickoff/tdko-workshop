"""Monday season-so-far grids (PLAN.md): saves the Stats Hub season leaders already fetched in this Claude session to a raw file for make_grid.py.

  python3 grab_season.py <out.json> <stageId> "<label, e.g. Premier League 2026-27 after round 18>"

Run after calling getTopStatLeaders(stageId, teamId, stat, limit 5) for each candidate club and each stat of the set (e.g. keyPasses,
xA, passesCompleted for mid2; tackles, duelsWon, interceptions for def2; xG, scoredOrAssisted, shotsOnTarget for att2). One call per club
per stat: 6 clubs x 3 stats = 18 Stats Hub calls. Reads those results from this session's transcript, so no figure is retyped.
A club's list must reach past its second-highest value (limit 5 nearly always does); a list that stops inside a tie on one of the
top two values is flagged 'cut' and make_grid.py leaves that club out.
"""
import json, sys, glob, os
out, stage, label = sys.argv[1], sys.argv[2], sys.argv[3]
KEY = {'scoredOrAssisted': 'ga', 'xG': 'xg', 'shotsOnTarget': 'sot', 'keyPasses': 'kp', 'xA': 'xa', 'passesCompleted': 'pc',
       'tackles': 'tk', 'duelsWon': 'dw', 'interceptions': 'int'}
teams = {}
def take(s):
    j = json.JSONDecoder().raw_decode(s)[0]; f = j.get('filtersApplied', {})
    if not f.get('teamId') or f.get('stageId', '').split('.')[-1] != stage.split('.')[-1] or f.get('stat') not in KEY or not j.get('data'): return
    rows = j['data']; t = rows[0]['teamName']; k = KEY[f['stat']]
    vals = sorted({r['statValue'] for r in rows if r['statValue'] > 0}, reverse=True)[:2]
    cut = bool(j.get('tiedAtLimit')) and j['tiedAtLimit']['value'] in vals or len(vals) < 2
    teams.setdefault(t, {'teamId': f['teamId'], 'url': None})[k] = dict(rows=[[r['playerName'], r['statValue'], r['appearances']] for r in rows], cut=cut)
def walk(o):
    if isinstance(o, str):
        if o.startswith('{"data":[') and '"filtersApplied"' in o: take(o)
    elif isinstance(o, dict): [walk(v) for v in o.values()]
    elif isinstance(o, list): [walk(v) for v in o]
for f in sorted(glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')), key=os.path.getmtime, reverse=True)[:3]:
    for line in open(f):
        if 'filtersApplied' in line:
            try: walk(json.loads(line))
            except Exception: pass
json.dump(dict(kind='season', stageId=stage, label=label, teams=teams), open(out, 'w'), ensure_ascii=False, indent=0)
print(len(teams), 'clubs saved:', {t: sorted(k for k in v if k not in ('teamId', 'url')) for t, v in teams.items()})
