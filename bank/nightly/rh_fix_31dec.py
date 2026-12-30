# Owner, 30 Dec 2026: Ranked Highly Thu 31 Dec (Bundesliga goals) re-made to meet the gap rule.
# Old chain gaps 46/58/42/10/5% and Kirsten given as 181 (sources say 182). All six retired, figures fixed.
# Sources: bundesliga.com all-time top scorers (Müller 365, Fischer 268, Burgsmüller 213, Pizarro 197, Kirsten 182);
# IFFHS Bundesliga all-time list; AP / CGTN on Gómez's retirement (170 Bundesliga goals).
import sys, json, sqlite3; sys.path.insert(0,'/home/claude/db')
from bank import source, cur, done
src=source('bundesliga.com all-time top scorers + AP (Gómez 170)','https://www.bundesliga.com/en/faq/10-things-on-the-bundesliga/the-bundesligas-all-time-top-scorers-10552')
qid,pl=cur.execute("select question_id,payload from fact_question where ext_id='rh:bundesliga-goals'").fetchone()
P=json.loads(pl)
P['chain']=[['Gerd Müller',365],['Klaus Fischer',268],['Manfred Burgsmüller',213],['Mario Gómez',170],['Ulf Kirsten',182],['Claudio Pizarro',197]]
cur.execute("update fact_question set payload=?, checked_on='2026-12-30', source_id=? where question_id=?",(json.dumps(P,ensure_ascii=False),src,qid))
done(); print([round(abs(b[1]-a[1])/a[1]*100,1) for a,b in zip(P['chain'],P['chain'][1:])])
