"""Load the nightly Fast Break week No. 61-67 (Fri 15 - Thu 21 Jan 2027) into the bank ONLY after the owner approves it.
Adds the 14 new questions (approved), stores the sources found for 7 older questions, and schedules the planned days.
Then: python3 /home/claude/db/checks.py && make_seed.py && inject.py && the full build."""
import sys, json, os, datetime
sys.path.insert(0, '/home/claude/db'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bank import *
from fastbreak_61_67 import NEW, SRC_EXTRA
today = datetime.date.today().isoformat()
for n in NEW:
    qid, _ = q(n['id'], 'fast-break', n['q'], n['a'], {'q': n['q'], 'options': [n['a']] + n['o'], 'd': 'e'}, diff='e', src=source(n['src'], n['url']), narr=n['q'].replace('?', '') + ': ' + n['a'])
    cur.execute("UPDATE fact_question SET status='approved', checked_on=? WHERE question_id=?", (today, qid))
for e, (t, u) in SRC_EXTRA.items():
    cur.execute('UPDATE fact_question SET source_id=COALESCE(source_id,?) WHERE ext_id=?', (source(t, u), e))
plan = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fastbreak_61_67_plan.json')))
for no, exts in plan.items():
    assert not one('SELECT COUNT(*) FROM fact_schedule WHERE date_key=? AND game_id=?', day(int(no)), G['fast-break']), f'No. {no} already scheduled'
    for slot, e in enumerate(exts, 1): sched(int(no), 'fast-break', slot, one('SELECT question_id FROM fact_question WHERE ext_id=?', e))
done(); print('loaded No. 61-67')
