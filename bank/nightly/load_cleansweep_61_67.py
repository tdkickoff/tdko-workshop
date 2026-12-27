"""Load the nightly Clean Sweep week No. 61-67 (Fri 15 - Thu 21 Jan 2027). Run ONLY after the owner approves the sign-off page.
Needs the Multiplayer club-alias fix in functions/api/mp/_engine.js (preview, 27 Dec 2026) to go live with it."""
import sys, os, datetime; sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly')
import bank as B
from cleansweep_61_67 import CS
today=datetime.date.today().isoformat()
for no,id_,q,d,note,secs,names,srcs,live,live_note,_ in CS:
    pl={'id':id_,'q':q,'note':note,'secs':secs,'clubs':True,'names':names}
    t,u=srcs[0]
    qid,new=B.q(f'cs:{id_}','clean-sweep',q,', '.join(x['n'] for x in names),pl,diff=d,src=B.source(t,u))
    B.cur.execute("UPDATE fact_question SET status='approved', checked_on=?, live=?, live_note=? WHERE question_id=?",(today,live,live_note,qid))
    B.sched(no,'clean-sweep',1,qid); print(no,id_,'new' if new else 'existing',qid)
B.done()
