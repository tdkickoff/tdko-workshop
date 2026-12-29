# Owner, 29 Dec 2026: Ranked Highly gap rule (calls 1-3 20-30%, calls 4-5 5-10%, either way). Tomorrow's chain
# (caps-record holders, 19/21/30/21/3%) swapped for rh:caps-record-2010 reordered to comply. Figures as of
# 15 Nov 2026 (Wikipedia 100+ caps list, as of 17 Nov; no internationals since); Stats Hub recent matches checked 29 Dec.
import sqlite3, json, datetime
c = sqlite3.connect('/home/claude/db/tdko.db')
gid = c.execute("select game_id from dim_game where slug='ranked-highly'").fetchone()[0]
qid, pl = c.execute("select question_id,payload from fact_question where ext_id='rh:caps-record-2010'").fetchone()
P = json.loads(pl)
order = ['Idrissa Gueye (Senegal)','Luka Modrić (Croatia)','Hugo Lloris (France)','Cristiano Ronaldo (Portugal)','Granit Xhaka (Switzerland)','Lionel Messi (Argentina)']
val = dict(map(tuple, P['chain'])); P['chain'] = [[n, val[n]] for n in order]
c.execute("update fact_question set payload=?, checked_on=? where question_id=?", (json.dumps(P, ensure_ascii=False), '2026-12-29', qid))
n = c.execute("update fact_schedule set question_id=? where game_id=? and date_key=20261230", (qid, gid)).rowcount
c.commit(); print('swapped', n, 'row(s):', [x[1] for x in P['chain']])
