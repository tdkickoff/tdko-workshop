# Owner, 1 Jan 2027 ("do it now"): Ranked Highly Sat 2 Jan 2027 (No. 48). Portugal caps since 2000 (gaps 66/52/30/26/7%,
# one active player) swapped for a Serie A goals chain that meets the gap rule (21.2/26.8/27.6/7.1/7.4%). None of the six
# plays in Serie A now, so the totals are fixed. Crespo and Toni left out (they are answers on 1 and 3 Jan).
# Source: Wikipedia, List of Serie A players with 100 or more goals. rh:por-caps-2000 goes back to the bank.
import sys, json; sys.path.insert(0,'/home/claude/db')
from bank import q, source, cur, done
base=json.loads(cur.execute("select payload from fact_question where ext_id='rh:serie-a-goals'").fetchone()[0])
d=cur.execute("select difficulty_id from fact_question where ext_id='rh:serie-a-goals'").fetchone()[0]
P=dict(base); P['id']='rh:serie-a-goals-v2'
P['chain']=[['Zlatan Ibrahimović',156],['David Trezeguet',123],['Filippo Inzaghi',156],['Dries Mertens',113],['Mauro Icardi',121],['Edinson Cavani',112]]
src=source('Wikipedia: List of Serie A players with 100 or more goals','https://en.wikipedia.org/wiki/List_of_Serie_A_players_with_100_or_more_goals')
pr=cur.execute("select prompt from fact_question where ext_id='rh:serie-a-goals'").fetchone()[0]
qid,new=q('rh:serie-a-goals-v2','ranked-highly',pr,', '.join(f'{n} {v}' for n,v in P['chain']),P,src=src)
cur.execute("update fact_question set status='approved', checked_on='2027-01-01', difficulty_id=? where question_id=?",(d,qid))
gid=cur.execute("select game_id from dim_game where slug='ranked-highly'").fetchone()[0]
cur.execute("update fact_schedule set question_id=? where game_id=? and date_key=20270102",(qid,gid))
done(); print('scheduled',qid,new,pr)
