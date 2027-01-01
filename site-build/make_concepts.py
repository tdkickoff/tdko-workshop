"""Counter Attack (and any future game concept), built from the packaged Cup Run page's <head> (theme, fonts, Training Ground switch) so they
match the site. Each concept = a page source in site-build + its data (window.<var> = json). Run by package.py.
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
    js = open('/home/claude/site-build/streak.html').read() + open('/home/claude/site-build/pro-soon.html').read() + js   # streaks, percentile and the Pro card, the same as every daily game
    foot = open('/home/claude/site-build/footer.html').read()
    frost = foot[foot.index('<!--tdko-frost-->'):foot.index('<!--/tdko-frost-->')+18]   # winter frost, one source in footer.html
    open(f'{SITE}/{name}.html', 'w').write(head + js + body + frost + '</body></html>')
    print(f'{name}.html')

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
