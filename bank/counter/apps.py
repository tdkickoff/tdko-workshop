"""Adds league apps and goals to each Guess the player club spell (owner, 14 Dec 2026), from apps.json (built from apps_raw.py:
each player's Wikipedia infobox, Senior career, league only; a loan that runs into a permanent spell at the same club counts as one spell;
loans the club list leaves out are left out here too). Updates plan.json and the questions' payloads in the bank. Safe to re-run."""
import json, sys
sys.path.insert(0, '/home/claude/db'); import bank
A = json.load(open('/home/claude/bank/counter/apps.json'))
P = json.load(open('/home/claude/bank/counter/plan.json'))
def add(q):
    if q.get('show') not in A or not q.get('clubs'): return False
    rows = A[q['show']]; assert [r[0] for r in rows] == [c['n'] for c in q['clubs']], q['show']
    for c, (n, a, g) in zip(q['clubs'], rows): c['a'], c['g'] = a, g
    return True
n = 0
for no, day in P.items():
    for q in day['questions']: n += add(q)
json.dump(P, open('/home/claude/bank/counter/plan.json', 'w'), ensure_ascii=False, indent=1)
m = 0
for qid, pl in bank.cur.execute("SELECT question_id, payload FROM fact_question WHERE ext_id LIKE 'counter-attack:%'").fetchall():
    q = json.loads(pl)
    if add(q): bank.cur.execute('UPDATE fact_question SET payload=? WHERE question_id=?', (json.dumps(q, ensure_ascii=False), qid)); m += 1
bank.done(); print('plan', n, 'bank', m)
