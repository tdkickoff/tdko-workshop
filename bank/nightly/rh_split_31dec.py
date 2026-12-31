# 31 Dec 2026: the gap-rule Bundesliga chain missed the 31 Dec go-live, and the old chain was already out to players.
# Restore the old chain on rh:bundesliga-goals (today's puzzle stays as played) and keep the fixed chain as a new,
# unscheduled question rh:bundesliga-goals-v2 for the 1-14 Jan Ranked Highly fix.
import sqlite3, json
c=sqlite3.connect('/home/claude/db/tdko.db')
OLD=[['Gerd Müller',365],['Claudio Pizarro',197],['Robert Lewandowski',312],['Ulf Kirsten',181],['Karl-Heinz Rummenigge',162],['Mario Gómez',170]]
r=c.execute("select * from fact_question where ext_id='rh:bundesliga-goals'").fetchone()
cols=[d[1] for d in c.execute("pragma table_info(fact_question)")]
row=dict(zip(cols,r)); P=json.loads(row['payload'])
if not c.execute("select 1 from fact_question where ext_id='rh:bundesliga-goals-v2'").fetchone():
    new=dict(row); del new['question_id']; new['ext_id']='rh:bundesliga-goals-v2'
    NP=dict(P); NP['id']='rh:bundesliga-goals-v2'; new['payload']=json.dumps(NP,ensure_ascii=False)
    new['created_at']='2026-12-30 10:00:00'; new['status']='approved'
    c.execute(f"insert into fact_question ({','.join(new)}) values ({','.join('?'*len(new))})",list(new.values()))
P['chain']=OLD
c.execute("update fact_question set payload=?, source_id=137, checked_on=NULL where question_id=?",(json.dumps(P,ensure_ascii=False),row['question_id']))
c.commit(); print('restored; v2 kept')
# NOTE: the raw insert above clashed with bank.py's id register; the v2 question is added with bank.q instead:
#   python3 rh_split_31dec_v2.py
