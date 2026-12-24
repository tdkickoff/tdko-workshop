"""Nightly build No. 61-67: loads the approved Counter Attack days (counter_61_67_plan.json) into the bank: one question per slot, 10 a day.
Each question's whole card (type, options, clubs, match card, freeze frame) is its payload. Re-running is safe (existing ext ids are kept).
The Fast Break questions they were re-asked from stay approved (Multiplayer still uses them) but scheduler.py keeps them out of Fast Break days."""
import json, sys, datetime
sys.path.insert(0, '/home/claude/db'); import bank
c = bank.cur
c.execute("INSERT OR IGNORE INTO dim_game VALUES(13,'counter-attack','Counter Attack',13,10,'quick fire')")
c.execute("INSERT OR IGNORE INTO dim_difficulty VALUES(4,'S','Super hard')")
c.execute("INSERT OR IGNORE INTO dim_question_type VALUES(13,'quick_fire','Quick fire')")
P = json.load(open('/home/claude/bank/nightly/counter_61_67_plan.json'))
today = datetime.date.today().isoformat(); n = 0
for no, day in sorted(P.items(), key=lambda x: int(x[0])):
    for i, q in enumerate(day['questions'], 1):
        src = bank.source(*q['src']) if q.get('src') else None
        qid, new = bank.q(f'counter-attack:{no}:{i}', 'counter-attack', q['q'], q['show'], q, diff=q.get('d') or 'H', src=src)
        c.execute("UPDATE fact_question SET status='approved', checked_on=? WHERE question_id=?", (today, qid))
        bank.sched(int(no), 'counter-attack', i, qid); n += new
bank.done(); print('loaded', n, 'new;', sum(len(d['questions']) for d in P.values()), 'scheduled over', len(P), 'days')
