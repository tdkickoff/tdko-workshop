"""Training Ground game concepts, built from the packaged Cup Run page's <head> (theme, fonts, Training Ground switch) so they
match the site. Each concept = a page source in site-build + its data (window.<var> = json). Run by package.py.
  Full Time (10 Dec 2026): full-time.src.html + bank/fulltime/finals.json (+ a team list from the Tiki-Taka-Toe players)
  Counter Attack (11 Dec 2026): counter-attack.src.html + bank/counter/plan.json (a day's ten, from plan.py)"""
import json
SITE = '/home/claude/tdko-site'
cup = open(f'{SITE}/cup-run.html').read()
head = cup[:cup.index('<body>') + len('<body>')]
j = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))

def page(name, data):
    body = open(f'/home/claude/site-build/{name}.src.html').read()
    body = body.replace('<header class="top">', '<a class="back" href="./">← The Daily Kick Off</a>\n  <header class="top">', 1)
    js = '<script>' + ''.join(f'window.{k}={j(v)};' for k, v in data.items()) + '</script>\n'
    open(f'{SITE}/{name}.html', 'w').write(head + js + body + '</body></html>')
    print(f'{name}.html')

D = json.load(open('/home/claude/bank/fulltime/finals.json'))
P = json.load(open('/home/claude/bank/tiki/players.json'))
teams = sorted({c for p in P for c in p['clubs']} | {n for p in P for n in p.get('nat', [])} | {t['name'] for f in D['finals'] for t in f['teams']})
page('full-time', {'FT_DATA': D, 'FT_TEAMS': teams})
page('counter-attack', {'CA_DATA': {'days': json.load(open('/home/claude/bank/counter/plan.json'))}})
