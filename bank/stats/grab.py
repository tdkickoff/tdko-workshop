"""Saves the Stats Hub match results already fetched in this Claude session to a raw round file for make_grid.py.

  python3 grab.py <out.json> "<competition>" <round> "<dates>"

Run after calling getMatchDetails(matchId, include ["players"], allPlayers true) for every match of the round: it reads those
results from this session's transcript (~/.claude/projects/*/*.jsonl, newest first), keeps the ones from that round, and adds
each match's Stats Hub page as its source. So the figures are exactly what Stats Hub returned, never retyped.
"""
import json, re, sys, glob, os

out, comp, rnd, dates = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
found = {}
def take(s, sib):
    j, end = json.JSONDecoder().raw_decode(s)
    if j['data'].get('competition', {}).get('name') != comp or j['data']['matches'].get('round') != rnd: return
    u = re.search(r'https://www\.statshub\.com/fixture/\S+', s[end:] + ' ' + ' '.join(sib))
    j['url'] = u.group(0) if u else None
    found[j['data']['matches']['id']] = j
def walk(o, sib=()):
    if isinstance(o, str):
        if o.startswith('{"context"') and '"players":{"shown"' in o: take(o, sib)
    elif isinstance(o, dict):
        for v in o.values(): walk(v, sib)
    elif isinstance(o, list):
        texts = [x.get('text', '') if isinstance(x, dict) else x for x in o if isinstance(x, (str, dict))]
        texts = [t for t in texts if isinstance(t, str)]
        for v in o: walk(v, texts)
files = sorted(glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')), key=os.path.getmtime, reverse=True)[:3]
for f in files:
    for line in open(f):
        if '"players' in line and 'shown' in line:
            try: walk(json.loads(line))
            except Exception: pass
json.dump(dict(competition=comp, round=rnd, dates=dates, matches=list(found.values())), open(out, 'w'), ensure_ascii=False)
print(len(found), 'matches saved;', sum(1 for m in found.values() if not m['url']), 'without a source link')
