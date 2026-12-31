"""Load the nightly Offside week No. 61-67 (Fri 15 - Thu 21 Jan 2027). Run ONLY after the owner approves the sign-off page."""
import sys, json, datetime; sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly')
from bank import *
from offside_61_67 import WEEK
today=datetime.date.today().isoformat()
for w in WEEK:
    s=source(w['src'],w['url'])
    if 'qid' in w:
        qid=w['qid']; pl=json.loads(one('SELECT payload FROM fact_question WHERE question_id=?',qid))
        if 'body_odd' in w: pl['body_odd']=w['body_odd']
        cur.execute("UPDATE fact_question SET payload=?,source_id=?,difficulty_id=?,status='approved',checked_on=? WHERE question_id=?",(json.dumps(pl,ensure_ascii=False),s,D[w['d']],today,qid))
    else:
        p=w['new']; qid,new=q(f"off:{p['head']}|{p['odd']}",'offside',f"Who is offside? Link: {p['head']}",p['odd'],p,diff=w['d'],src=s)
        cur.execute("UPDATE fact_question SET status='approved', checked_on=? WHERE question_id=?",(today,qid))
    sched(w['no'],'offside',1,qid); print(w['no'],qid)
done()
