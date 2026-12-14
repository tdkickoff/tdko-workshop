"""Counter Attack 'Guess the player' cards (owner, 14 Dec 2026): every senior spell from the player's Wikipedia infobox, in order,
with league apps (goals); loans are their own rows marked (loan). More than 8 spells: the first 8 show and the card gives their years.
Source rows: apps_raw.py. Also swaps in new players where the owner asked (SWAP: day -> player; the old ones are parked in players.PARKED).
Updates plan.json and the bank (prompt, answer, source, payload). Safe to re-run."""
import json, sys, re, unicodedata
sys.path.insert(0, '/home/claude/db'); sys.path.insert(0, '/home/claude/bank/counter')
import bank, apps_raw
from crests import CRESTS
NEW = {  # name: (answer letters, clue)  sourced from each player's Wikipedia page (positions, nationality, honours), 14 Dec 2026
 'Adam Lallana': ('L', 'English attacking midfielder who won the Champions League'),
 'Dries Mertens': ('M', 'Belgian forward'),
 'Gareth Barry': ('B', 'English midfielder who won the Premier League'),
 'Mats Hummels': ('H', 'German centre-back who won the World Cup'),
 'Jan Vertonghen': ('V', 'Belgian defender'),
}
SWAP = {33: 'Adam Lallana', 41: 'Dries Mertens', 42: 'Gareth Barry', 47: 'Mats Hummels', 51: 'Jan Vertonghen'}
FROM_DAY = 30   # No. 27-29 were played before this change
norm = lambda s: re.sub(r'[^a-z]', '', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower())
def card(name):
    rows = apps_raw.RAW[name][1]
    cl = [dict(code=CRESTS[c][0], c1=CRESTS[c][1], c2=CRESTS[c][2], n=c, a=a, g=g, **({'loan': 1} if l else {})) for _, c, a, g, l in rows]
    if len(cl) <= 8: return cl, None
    shown = rows[:8]   # a long career shows its first 8 spells and says which years (owner, 14 Dec 2026)
    return cl[:8], shown[0][0].split('–')[0] + '–' + max(y.split('–')[-1] for y, *_ in shown)
def apply(no, q):
    if not q.get('clubs') or int(no) < FROM_DAY: return False
    if int(no) in SWAP:
        name = SWAP[int(no)]; letters, clue = NEW[name]
        q.update(a=letters, show=name, key=norm(name), d='H', q=f'Who is this {clue}? Tap the first letter of his surname.',
                 src=[f'Wikipedia: {name}', apps_raw.W + apps_raw.RAW[name][0]])
    q['clubs'], part = card(q['show'])
    if part: q['part'] = part
    else: q.pop('part', None)
    return True
P = json.load(open('/home/claude/bank/counter/plan.json'))
n = sum(apply(no, q) for no, d in P.items() for q in d['questions'])
json.dump(P, open('/home/claude/bank/counter/plan.json', 'w'), ensure_ascii=False, indent=1)
m = 0
for qid, ext, pl in bank.cur.execute("SELECT question_id, ext_id, payload FROM fact_question WHERE ext_id LIKE 'counter-attack:%'").fetchall():
    no = int(ext.split(':')[1]); q = json.loads(pl)
    if apply(no, q):
        bank.cur.execute('UPDATE fact_question SET payload=?, prompt=?, answer=?, source_id=? WHERE question_id=?',
                         (json.dumps(q, ensure_ascii=False), q['q'], q['show'], bank.source(*q['src']), qid)); m += 1
bank.done(); print('plan', n, 'bank', m)
