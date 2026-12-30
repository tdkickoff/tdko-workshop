"""Load the nightly Link Up Play week No. 61-67 (Fri 15 - Thu 21 Jan 2027). Run ONLY after the owner approves the sign-off page."""
import sys, datetime; sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly')
from bank import *
from linkup_61_67 import CHAINS, payload
today=datetime.date.today().isoformat()
src=source('Wikipedia season squad pages (each link: both players in that season\'s squad)')
for c in CHAINS:
    pl=payload(c); s=c['start'][0]; names=[l['name'] for l in c['links']]
    qid,new=q(f"link:n61:{s}",'link-up-play',f"Link up from {s}",' → '.join(names),pl,diff=c['d'],src=src)
    for i,(n,pos,nat) in enumerate([(s,c['start'][1],c['start'][2])]+[(l['name'],l['pos'],l['nat']) for l in c['links']]):
        pid=player(n,pos,nat); bp(qid,pid,'start' if i==0 else 'answer'); ans(qid,i,n,1,pid=pid)
    cur.execute("UPDATE fact_question SET status='approved', checked_on=? WHERE question_id=?",(today,qid))
    sched(c['no'],'link-up-play',1,qid); print(c['no'],s,'new' if new else 'existing')
done()
