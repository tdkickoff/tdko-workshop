"""Full Time (game concept, 10 Dec 2026): Training Ground only. Builds tdko-site/full-time.html from full-time.src.html,
using the built Cup Run page's <head> (theme, fonts and the Training Ground switch) so it matches the site, plus the finals
in bank/fulltime/finals.json and a team list for the guess box (clubs and countries from the Tiki-Taka-Toe player list)."""
import json
SITE = '/home/claude/tdko-site'
cup = open(f'{SITE}/cup-run.html').read()
head = cup[:cup.index('<body>') + len('<body>')]
D = json.load(open('/home/claude/bank/fulltime/finals.json'))
P = json.load(open('/home/claude/bank/tiki/players.json'))
teams = sorted({c for p in P for c in p['clubs']} | {n for p in P for n in p.get('nat', [])} | {t['name'] for f in D['finals'] for t in f['teams']})
data = ('<script>window.FT_DATA=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';window.FT_TEAMS='
        + json.dumps(teams, ensure_ascii=False, separators=(',', ':')) + ';</script>\n')
body = open('/home/claude/site-build/full-time.src.html').read()
body = body.replace('<header class="top">', '<a class="back" href="./">← The Daily Kick Off</a>\n  <header class="top">', 1)
open(f'{SITE}/full-time.html', 'w').write(head + data + body + '</body></html>')
print('full-time.html', len(teams), 'teams', len(D['finals']), 'finals')
