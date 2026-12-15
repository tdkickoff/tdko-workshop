"""Loads the approved gap-fill questions (gap2.py) into the bank as spare Fast Break questions; the scheduler places them.
python3 load.py   (run only after the owner signs off)"""
import sys, datetime
sys.path.insert(0, '/home/claude/db'); import bank, gap2
GAP2_FROM = 2149   # ext ids 2149-2298 (numbered like the rest of Fast Break)
today = datetime.date.today().isoformat(); added = 0
for i, it in enumerate(gap2.Q):
    topic, q, a, wrong, d, sk = it[:6]; live = it[6] if len(it) > 6 else None
    t, u = gap2.SRC[sk]
    qid, new = bank.q(f'fast-break:{GAP2_FROM + i}', 'fast-break', q, a, dict(q=q, options=[a] + wrong, d=d), diff=d, src=bank.source(t, u), narr=topic)
    if new:
        added += 1
        for j, o in enumerate([a] + wrong): bank.ans(qid, j, o, 1 if j == 0 else 0)
    bank.cur.execute("UPDATE fact_question SET status='approved', checked_on=?, live=?, live_note=? WHERE question_id=?", (today, 1 if live else 0, live, qid))
bank.done(); print('added', added, 'of', len(gap2.Q))
