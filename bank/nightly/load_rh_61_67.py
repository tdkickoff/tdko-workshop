"""Load the nightly Ranked Highly week No. 61-67 (Fri 15 - Thu 21 Jan 2027). Run ONLY after the owner approves the sign-off page."""
import sys, datetime; sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly')
import bank as B
from rh_61_67 import RH, ok
today=datetime.date.today().isoformat()
for no,ext,theme,unit,d,ch,st,url,live,note in RH:
    if ch is None:
        qid=B.cur.execute('SELECT question_id FROM fact_question WHERE ext_id=?',(ext,)).fetchone()[0]
    else:
        assert ok(ch), ext
        P={'id':ext,'theme':theme,'unit':unit,'chain':ch,'d':d.lower()}
        qid,new=B.q(ext,'ranked-highly',f'Higher or lower: {theme}',', '.join(f'{n} {v}' for n,v in ch),P,diff=d,src=B.source(st,url))
        B.cur.execute("UPDATE fact_question SET status='approved',difficulty_id=?,checked_on=?,live=?,live_note=? WHERE question_id=?",
                      (B.D[d],today,live,note if live else None,qid))
    B.sched(no,'ranked-highly',1,qid); print(no,ext,qid)
B.done()
