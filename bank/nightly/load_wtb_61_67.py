"""Load the nightly Who's That Baller week No. 61-67 (Fri 15 - Thu 21 Jan 2027). Run ONLY after the owner approves the sign-off page."""
import sys, datetime, urllib.parse; sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly')
from bank import *
from wtb_61_67 import WTB
today=datetime.date.today().isoformat()
for p in WTB:
    pl={k:v for k,v in p.items() if k not in ('no','d','src','live')}
    title=urllib.parse.unquote(p['src'].rsplit('/',1)[1]).replace('_',' ')
    qid,new=q(f"wtb:{p['name']}",'whos-that-baller','Guess the player from his career file',p['name'],pl,diff='EM'[p['d']-1],src=source(title,p['src']),narr=p['blurb'])
    pid=player(p['name'],p['position'],p['nationality'],p['aliases']); bp(qid,pid,'answer'); ans(qid,0,p['name'],1,pid=pid)
    cur.execute("UPDATE fact_question SET status='approved', checked_on=?, live=?, live_note=? WHERE question_id=?",(today,1 if p.get('live') else 0,p.get('live'),qid))
    sched(p['no'],'whos-that-baller',1,qid); print(p['no'],p['name'],'new' if new else 'existing')
done()
