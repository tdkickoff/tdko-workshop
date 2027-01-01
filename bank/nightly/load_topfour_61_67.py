"""Load the nightly Top Four week No. 61-67 (Fri 15 - Thu 21 Jan 2027). Run ONLY after the owner approves the sign-off page."""
import sys, datetime; sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly')
import bank as B, add_games as A
from topfour_61_67 import TF, payload
today=datetime.date.today().isoformat()
for t in TF:
    qid=A.tf(payload(t))
    B.cur.execute("UPDATE fact_question SET status='approved',difficulty_id=?,checked_on=? WHERE question_id=?",(B.D[t[3]],today,qid))
    B.sched(t[0],'top-four',1,qid); print(t[0],qid)
B.done()
