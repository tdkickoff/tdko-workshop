"""Loads Shirt Swap No. 61-67 once the owner approves: adds the 5 new names (approved), schedules all 21.
Then: cd /home/claude/db && python3 checks.py && python3 make_seed.py && python3 /home/claude/bank/final/inject.py, then the full build."""
import sys, json, unicodedata, datetime
sys.path.insert(0,'/home/claude/db'); sys.path.insert(0,'/home/claude/bank/nightly'); import bank
from shirtswap_61_67 import NEW, DAYS
def up(x): return unicodedata.normalize('NFD',x).encode('ascii','ignore').decode().upper().replace("'",'')
LV={5:'E',6:'M',7:'H'}; today=datetime.date.today().isoformat()
for nm,url in NEW.items():
    w=up(nm.split()[-1]); src=bank.source(nm, url)
    qid,_=bank.q(f"ss:{nm}",'shirt-swap',f"{len(w)}-letter surname on the back of the shirt",nm,{'len':len(w),'name':nm},diff=LV[len(w)],src=src)
    pid=bank.player(nm); bank.bp(qid,pid,'answer')
    bank.cur.execute("UPDATE fact_question SET status='approved',checked_on=? WHERE question_id=?",(today,qid))
for no,names in DAYS.items():
    for slot,nm in zip((5,6,7),names):
        qid=bank.one('SELECT question_id FROM fact_question WHERE ext_id=?',f'ss:{nm}'); assert qid, nm
        assert len(up(nm.split()[-1]))==slot, nm
        bank.sched(no,'shirt-swap',slot,qid); bank.bp(qid,bank.player(nm),'answer')
bank.done(); print('Shirt Swap No. 61-67 loaded')
