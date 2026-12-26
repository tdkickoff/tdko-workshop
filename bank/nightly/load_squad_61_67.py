"""Load the nightly Squad Goals week No. 61-67 (Fri 15 - Thu 21 Jan 2027). Run ONLY after the owner approves the sign-off page.
Then add KITS (Netherlands, Denmark, Swansea City, West Ham United) and flags (KOR, ALG, JAM, GUI) to /home/claude/who-playedle.html."""
import sys, datetime; sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly')
import bank as B
from squad_61_67 import SQ
B.CODES.setdefault('GUI','Guinea')
today=datetime.date.today().isoformat()
for x in SQ:
    pl={k:x[k] for k in ('id','team','type','comp','year','cap','rows')}
    t,u=x['src'][0]
    qid,new=B.q(f'squad:{x["id"]}','squad-goals',f'Name the {x["team"]} XI: {x["comp"]} {x["year"]}',x['team'],pl,diff=x['d'],
                comp_id=B.compname(x['comp']),season_id=B.season(x['year']),src=B.source(t,u))
    if new:
        if x['type']=='club': B.bc(qid,B.club(x['team']),'answer')
        else: B.bn(qid,B.nation(x['team']),'answer')
        k=0
        for row in x['rows']:
            for p in row:
                pid=B.player(p[0],p[1],B.CODES.get(p[2])); B.bp(qid,pid,'answer'); B.ans(qid,k,p[0],1,pid=pid); k+=1
    B.cur.execute("UPDATE fact_question SET status='approved', checked_on=? WHERE question_id=?",(today,qid))
    B.sched(x['no'],'squad-goals',1,qid); print(x['no'],x['id'],'new' if new else 'existing')
B.done()
