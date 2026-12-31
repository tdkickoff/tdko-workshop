import sys, json; sys.path.insert(0,'/home/claude/db')
from bank import q, source, cur, done
V=json.load(open('/home/claude/bank/nightly/rh_v2.json'))
src=source('bundesliga.com all-time top scorers + AP (Gómez 170)','https://www.bundesliga.com/en/faq/10-things-on-the-bundesliga/the-bundesligas-all-time-top-scorers-10552')
qid,new=q('rh:bundesliga-goals-v2','ranked-highly',V['prompt'],V['answer'],V['payload'],diff='M',src=src)
cur.execute("update fact_question set status='approved', checked_on='2026-12-30' where question_id=?",(qid,)); done(); print('v2',qid,new)
