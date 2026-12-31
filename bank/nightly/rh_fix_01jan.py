# Owner, 31 Dec 2026: Ranked Highly Fri 1 Jan 2027 (No. 47). Croatia caps since 2010 (gaps 40/37/51/38/19%, four active
# players) swapped for an all-retired Premier League goals chain that meets the gap rule (24.7/21.9/21.2/8.5/8.0%).
# Source: ESPN, "Who are the top scorers in Premier League history?" (Cole 187, Lampard 177, Henry 175, Defoe 162,
# Owen 150, Sheringham 146). rh:cro-caps-2010 goes back to the bank.
import sys, json, sqlite3; sys.path.insert(0,'/home/claude/db')
from bank import q, source, sched, cur, done
base=json.loads(cur.execute("select payload from fact_question where ext_id='rh:pl-goals'").fetchone()[0])
d=cur.execute("select difficulty_id from fact_question where ext_id='rh:pl-goals'").fetchone()[0]
P=dict(base); P['id']='rh:pl-goals-v2'
P['chain']=[['Michael Owen',150],['Andrew Cole',187],['Teddy Sheringham',146],['Frank Lampard',177],['Jermain Defoe',162],['Thierry Henry',175]]
src=source('ESPN: top scorers in Premier League history','https://global.espn.com/football/story/_/id/42269743/who-top-scorers-premier-league-history')
pr=cur.execute("select prompt from fact_question where ext_id='rh:pl-goals'").fetchone()[0]
qid,new=q('rh:pl-goals-v2','ranked-highly',pr,', '.join(f'{n} {v}' for n,v in P['chain']),P,src=src)
cur.execute("update fact_question set status='approved', checked_on='2026-12-31', difficulty_id=? where question_id=?",(d,qid))
gid=cur.execute("select game_id from dim_game where slug='ranked-highly'").fetchone()[0]
cur.execute("update fact_schedule set question_id=? where game_id=? and date_key=20270101",(qid,gid))
done(); print('scheduled',qid,new, P.get('theme'))
