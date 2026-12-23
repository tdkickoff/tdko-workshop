"""Plans Fast Break No. 61-67 on a scratch copy of the bank (the real bank is untouched): the 14 new questions are added there,
two pinned to each day, the rest picked by scheduler.py under today's rules, plus two extra checks (no club in more than
2 questions a day; no player twice in a day; one question a day on a niche competition and two at most on a big one (Premier League three, the Fast Break cap); no person, place or other non-team answer used the day before in Fast Break or Cup Run; club and country repeats are listed on the sign-off). Writes fastbreak_61_67_plan.json and leaves the scratch DB for checks.py.
Use: TDKO_DB=<scratch copy> TDKO_IDS=<scratch ids.json> python3 plan_fastbreak_61_67.py"""
import os, sys, json, re, collections
assert os.environ.get('TDKO_DB','').startswith('/tmp'), 'run on a scratch copy'
sys.path.insert(0, '/home/claude/db'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank
from fastbreak_61_67 import NEW, EXCLUDE
for n in NEW:
    qid, _ = bank.q(n['id'], 'fast-break', n['q'], n['a'], {'q': n['q'], 'options': [n['a']] + n['o'], 'd': 'e'}, diff='e', src=bank.source(n['src'], n['url']),
                    narr=n['q'].replace('?', '') + ': ' + n['a'])
    bank.cur.execute("UPDATE fact_question SET status='approved' WHERE question_id=?", (qid,))
bank.done()
import scheduler as S
c = S.connect(); b = S.Bank(c)
ext = {r['ext_id']: r['question_id'] for r in c.execute("SELECT ext_id, question_id FROM fact_question WHERE ext_id LIKE 'fast-break:%'")}
newq = {ext[n['id']]: n['day'] for n in NEW}
for e in EXCLUDE: b.used[ext[e]].extend(range(61, 68))   # kept off this week
CLUBS = [r[0] for r in c.execute('SELECT name FROM dim_club')] + ['Atlético Madrid', 'Paris Saint-Germain', 'Bayern Munich', 'Inter Milan', 'AC Milan']
CLUBS = sorted(set(x for x in CLUBS if len(x) > 3), key=len, reverse=True)
def clubs(qid):
    t = c.execute('SELECT prompt||" | "||answer FROM fact_question WHERE question_id=?', (qid,)).fetchone()[0]; out = set()
    for cl in CLUBS:
        if cl in t: out.add(cl); t = t.replace(cl, '#')
    for short, full in ALIAS.items():               # short names count as the club too ('Tottenham', 'Dortmund')
        if re.search(r'\b' + short + r'\b', t): out.add(full)
    return {ALIAS.get(x, x) for x in out}
ALIAS = {'Tottenham': 'Tottenham Hotspur', 'Spurs': 'Tottenham Hotspur', 'Dortmund': 'Borussia Dortmund', 'Man Utd': 'Manchester United', 'Man City': 'Manchester City', 'Atlético': 'Atlético Madrid', 'Bayern': 'Bayern Munich', 'PSG': 'Paris Saint-Germain'}
TEAMS = {r[0].lower() for r in c.execute('SELECT name FROM dim_club UNION SELECT name FROM dim_nation')} | {x.lower() for x in CLUBS}
def answers(game, no): return {b.q[q]['answer'].lower() for _, q in b.days[game].get(no, [])}
NICHE = {'MLS', 'AFCON', 'Copa América', 'Second tier', 'Scottish', 'Olympics', "Ballon d'Or"}   # one a day (owner, 11 Dec 2026); big ones two at most
def comp_of(qid):
    t = c.execute('SELECT prompt FROM fact_question WHERE question_id=?', (qid,)).fetchone()[0]; tl = t.lower()
    if re.search(r"play-off|championship|second tier|second-tier", tl): return 'Second tier'
    if re.search(r"scottish|celtic|rangers", tl): return 'Scottish'
    if re.search(r"olympic", tl): return 'Olympics'
    return next((n for n, rx in S._COMP if re.search(rx, tl)), None)
PEOPLE = sorted({r[0] for r in c.execute('SELECT name FROM dim_player') if len(r[0]) > 3 and r[0].lower() not in TEAMS}, key=len, reverse=True)
def people(qid):
    t = c.execute('SELECT prompt||" | "||answer FROM fact_question WHERE question_id=?', (qid,)).fetchone()[0]; out = set()
    for p_ in PEOPLE:
        if p_ in t: out.add(p_); t = t.replace(p_, '#')
    return out
def ok(no, picks, keep):
    """Returns (problem, a question to drop from this day) or (None, None). Pinned new questions are never dropped."""
    qs = [q for _, q in sorted(picks)]
    def later(group):                               # the last question in the group that isn't pinned
        return next(q for q in reversed(qs) if q in group and q not in keep)
    pc = collections.Counter(x for q in qs for x in people(q))
    for k, v in pc.items():
        if v > 1: return f'player twice: {k}', later({q for q in qs if k in people(q)})
    cc = collections.Counter(comp_of(q) for q in qs); cc.pop(None, None)
    for k, v in cc.items():
        if v > (1 if k in NICHE else 3 if k == 'Premier League' else 2): return f'{v} on {k}', later({q for q in qs if comp_of(q) == k})
    cnt = collections.Counter(x for q in qs for x in clubs(q))
    for k, v in cnt.items():
        if v > 2: return f'club {k} x{v}', later({q for q in qs if k in clubs(q)})
    prev = answers('fast-break', no - 1) | answers('cup-run', no - 1) | answers('cup-run', no)
    for q in qs:   # people, places and other answers; club and country repeats are listed on the sign-off
        a = b.q[q]['answer'].lower()
        if a in prev and a not in TEAMS and q not in keep: return f'answer also the day before: {a}', q
    return None, None
plan = {}
for no in range(61, 68):
    for q, d in newq.items():                      # other days' new questions are kept off this day
        if d != no: b.used[q].append(no)
    keep = [q for q, d in newq.items() if d == no]
    dropped = []
    while True:
        picks, why = b.pick('fast-break', no, 2026, keep)
        if picks is None: sys.exit(f'No. {no}: {why}')
        prob, q = ok(no, picks, keep)
        if not prob: break
        dropped.append((prob, q)); b.used[q].append(no)          # keep that question off this day and pick again
    for q, d in newq.items():
        if d != no: b.used[q].remove(no)
    for _, q in dropped: b.used[q].remove(no)
    b.place('fast-break', no, picks); plan[no] = [b.q[q]['id'] for _, q in picks]
    k = S.ensure_day(c, no)
    for s, q in picks: c.execute('INSERT INTO fact_schedule VALUES(?,?,?,?)', (k, b.games['fast-break'], s, q))
    print(no, 'swapped out:', [p_ for p_, _ in dropped])
c.commit()
inv = {v: k for k, v in ext.items()}
json.dump({no: [inv[q] for q in qs] for no, qs in plan.items()}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fastbreak_61_67_plan.json'), 'w'), indent=1)
print('plan written')
