"""Loads the shirt-number puzzles (numbers.py) into the bank.
  python3 load_numbers.py            -> drafts: in the bank, never scheduled (owner, 9 Dec 2026)
  python3 load_numbers.py --approve  -> after sign-off: approved, checked today, and put on their PLAN days. The puzzle each one
                                        replaces goes back into the bank unused. Fast Break: Hard ones take slot 20, others the
                                        slot of a same-level question that day."""
import sys, json, datetime
sys.path.insert(0, '/home/claude/db'); sys.path.insert(0, '/home/claude/bank/jan')
import bank, numbers as N

APPROVE = '--approve' in sys.argv
today = datetime.date.today().isoformat()
ids = {}
for o in N.OFFSIDE:
    pay = dict(kind='text', head=o['head'],
               body_eight=f"Eight wore {o['club']}'s No. {o['no']} in the Premier League era (from 1993–94).",
               body_odd=o['odd_fact'], eight=o['eight'], odd=o['odd'])
    t, u = o['src'][0]
    qid, new = bank.q(f"off:numbers|{o['club']}|{o['no']}", 'offside', f"Who is offside? Link: {o['head']}", o['odd'], pay,
                      diff=o['diff'], src=bank.source(t, u))
    ids[('offside', o['no'])] = qid
for i, f in enumerate(N.FAST):
    t, u = f['src'][0]
    qid, new = bank.q(f"fast-break:numbers-{i}", 'fast-break', f['q'], f['a'], dict(q=f['q'], options=[f['a']] + f['wrong'], d=f['d']),
                      diff=f['d'], src=bank.source(t, u))
    ids[('fast-break', i)] = qid

cur = bank.cur
if not APPROVE:
    for qid in ids.values(): cur.execute("UPDATE fact_question SET status='draft' WHERE question_id=? AND NOT EXISTS (SELECT 1 FROM fact_schedule s WHERE s.question_id=fact_question.question_id)", (qid,))
else:
    for qid in ids.values(): cur.execute("UPDATE fact_question SET status='approved', checked_on=? WHERE question_id=?", (today, qid))
    for no, num in N.PLAN['offside'].items(): bank.sched(no, 'offside', 1, ids[('offside', num)])
    for no, i in N.PLAN['fast-break'].items():
        lvl = N.FAST[i]['d']
        slots = cur.execute("""SELECT s.slot FROM fact_schedule s JOIN dim_date d USING(date_key) JOIN fact_question q USING(question_id)
            JOIN dim_difficulty dd USING(difficulty_id) WHERE d.day_no=? AND s.game_id=? AND dd.code=? ORDER BY s.slot""",
            (no, bank.G['fast-break'], lvl)).fetchall()
        slot = 20 if lvl == 'H' else slots[len(slots) // 2][0]   # a same-level slot in the middle of its band
        bank.sched(no, 'fast-break', slot, ids[('fast-break', i)])
bank.done()
print('approved and scheduled' if APPROVE else 'loaded as drafts', len(ids))
