"""Training Ground game concepts, built from the packaged Cup Run page's <head> (theme, fonts, Training Ground switch) so they
match the site. Each concept = a page source in site-build + its data (window.<var> = json). Run by package.py.
  Full Time (10 Dec 2026): full-time.src.html + bank/fulltime/finals.json (+ a team list from the Tiki-Taka-Toe players)
  Counter Attack (11 Dec 2026): counter-attack.src.html + the bank (each day's ten, loaded from bank/counter/plan.json)"""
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
import sys; sys.path.insert(0,'/home/claude/db'); from export import export
CA = export()['counter-attack']['days']   # the bank is the master copy (loaded 11 Dec 2026 by bank/counter/load.py)
def ca_demo(plan):
    """Training Ground 'every question type' set (owner, 11 Dec 2026): the first of each kind from the plan, in a sensible order."""
    allq = [q for v in plan.values() for q in v['questions']] + json.load(open('/home/claude/bank/counter/sample.json'))['questions']   # the prototype ten cover any kind the plan lacks
    kinds = [lambda q: q['type'] == 'tf', lambda q: q['type'] == 'pick' and q['label'] != 'Pick one', lambda q: 'clubs' in q,
             lambda q: q['type'] == 'letter' and q['label'] == 'First letter', lambda q: 'card' in q, lambda q: q['type'] == 'num',
             lambda q: 'ff' in q, lambda q: q['type'] == 'year', lambda q: q['label'] == 'Pick one', lambda q: q['type'] == 'tf' and q['a'] == 'false']
    out = []
    for k in kinds:
        q = next((q for q in allq if k(q) and q not in out), None)
        if q: out.append(q)
    return {'date': min(v['date'] for v in plan.values()), 'questions': out[:10], 'demo': True}
CA['demo'] = ca_demo(CA)
page('counter-attack', {'CA_DATA': {'days': CA}})
