"""Load the approved nightly Cup Run week No. 61-67 (Fri 15 - Thu 21 Jan 2027) into the bank. Owner approved 23 Dec 2026."""
import sys, datetime; sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly')
from bank import *
from cuprun_61_67 import CR
def team(t,role,qid):
    if 'c' in t: cid=club(t['n'],t['code'],t['c']); bc(qid,cid,role); return None,cid,None
    nid=nation(t['n'],t['code']); bn(qid,nid,role); return None,None,nid
today=datetime.date.today().isoformat()
for r in CR:
    cid=compname(r['comp']); sid=season(r['year'])
    qid,new=q(f"cup-run:{r['id']}",'cup-run','Every team they beat on the way. Who won it?',r['answer']['n'],r,diff=r.get('lvl'),comp_id=cid,season_id=sid,src=source(r['src'],r.get('url')))
    _,c,nn=team(r['answer'],'answer',qid); ans(qid,0,r['answer']['n'],1,cid=c,nid=nn)
    for j,a in enumerate(r['answer'].get('a',[]),1): ans(qid,j,a,1,cid=c,nid=nn)
    for rd in r['rounds']:
        for m in rd['m']: team(m['t'],'opponent',qid)
    cur.execute("UPDATE fact_question SET status='approved', checked_on=? WHERE question_id=?",(today,qid))
    sched(r['no'],'cup-run',1,qid); print(r['no'],r['id'],'new' if new else 'existing')
done()
