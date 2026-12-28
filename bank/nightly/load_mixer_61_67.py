"""Load the nightly In The Mixer week No. 61-67 (Fri 15 - Thu 21 Jan 2027). Run ONLY after the owner approves the sign-off page."""
import sys, datetime, urllib.parse; sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly')
from bank import *
from mixer_61_67 import MIX
today=datetime.date.today().isoformat()
for m in MIX:
    pl=dict(name=m['name'],phrase=m['phrase'],aliases=m['aliases'],blurb=m['blurb'],hints=m['hints'])
    title=urllib.parse.unquote(m['src'].rsplit('/',1)[1]).replace('_',' ')
    qid,new=q(f"mix:{m['name']}",'in-the-mixer',f"Unscramble: {m['phrase']}",m['name'],pl,diff='EM'[m['d']-1],src=source(title,m['src']),narr=m['blurb'])
    pid=player(m['name']); bp(qid,pid,'answer'); ans(qid,0,m['name'],1,pid=pid)
    cur.execute("UPDATE fact_question SET status='approved', checked_on=? WHERE question_id=?",(today,qid))
    sched(m['no'],'in-the-mixer',1,qid); print(m['no'],m['name'],'new' if new else 'existing')
done()
