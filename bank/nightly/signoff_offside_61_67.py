"""Sign-off page for the nightly Offside week No. 61-67. python3 signoff_offside_61_67.py out.html"""
import sys, datetime, html, json, sqlite3
from offside_61_67 import WEEK
e=html.escape; d0=datetime.date(2026,11,16)
css=open('/home/claude/bank/jan/cuprun-signoff.html').read(); css=css[css.index('<link'):css.index('</head>')]
lv={'m':'Medium','h':'Hard','e':'Easy'}
c=sqlite3.connect('/home/claude/db/tdko.db')
def card(w):
    day=(d0+datetime.timedelta(days=w['no']-1)).strftime('%a %-d %b')
    p=w['new'] if 'new' in w else json.loads(c.execute('select payload from fact_question where question_id=?',(w['qid'],)).fetchone()[0])
    head=p.get('head') or p.get('x'); bo=w.get('body_odd',p.get('body_odd') or ('{odd} '+p['nx']+'.' if p.get('nx') else ''))
    tag='New' if 'new' in w else f'Reserve #{w["qid"]}'
    src=f'<a href="{e(w["url"])}">{e(w["src"])}</a>'+(f' · <a href="{e(w["url2"])}">Steven Gerrard (Wikipedia)</a>' if 'url2' in w else '')
    return (f'<section><h2>No. {w["no"]} · {day} · {lv[w["d"]]} · {tag}</h2><h3>Link: {e(head)}</h3>'
            f'<div class="r"><span>The eight</span><span>{e(", ".join(p["eight"]))}</span></div>'
            f'<div class="r"><span>Offside</span><span><b>{e(p["odd"])}</b> · full-time note: “{e(bo.replace("{odd}",p["odd"]))}”</span></div>'
            f'<div class="r"><span>Checked</span><span>{e(w["note"])}<br><small>Source: {src}</small></span></div></section>')
body=f'''<h1>Offside <i>sign-off</i></h1>
<p>7 puzzles for No. 61–67, Fri 15 to Thu 21 Jan 2027 (nightly build, Thu 31 Dec). 4 are approved puzzles that have never been played (re-checked tonight against a source); 3 are new. Hard at the weekend, Easy/Medium Mon–Thu. Nothing in this week can change, so nothing is flagged live.</p>
<p class="note"><b>Spread and clashes:</b> the two final line-ups (Liverpool 2019, Dortmund 2024) are not on consecutive days (Sat 16 and Mon 18); the World Cup puzzle is Sun 17, not next to Thu 14's France 2022 final. No offside answer is an answer in another game that day or the day before. Chelsea is Tue 19, not Mon 18, because Steven Gerrard starts Link Up Play on Mon 18. checks.py passes with the week loaded (dry run on a copy).</p>
<p class="note"><b>Left out:</b> two older reserves. “Won the UEFA Cup or Europa League” (odd: Sergio Ramos) has no source on record, and “100 caps for Croatia” (odd: Mandžukić) includes active players near 100 (Kramarić, Kovačić) that would need a live check. Both stay in the bank for a later week.</p>
{"".join(card(w) for w in sorted(WEEK,key=lambda w:w['no']))}
<p class="note"><b>Also tonight (wording fixes, already on the preview):</b> 30 more players checked for 'Which country did/does X play for'. 9 still play, so their questions now say "does": Kessié, Frenkie de Jong, Gavi, Donnarumma, Lo Celso, Di Lorenzo, Xhaka, Çalhanoğlu, Hannibal Mejbri. The other 21 are retired (incl. Ochoa, Jul 2026; Ribéry, Piqué, Cahill, 2022) and stay "did". Sources in bank/queue/player_status.json.</p>
<p class="note"><b>Once approved:</b> load with <code>bank/nightly/load_offside_61_67.py</code>, run checks.py, rebuild and publish. Offside then runs to Thu 21 Jan.</p>'''
out=f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Offside sign-off · No. 61–67</title><meta name="claude:search" content="Sign-off sheet for seven Offside football puzzles: eight players who share a link and one who does not, with the source for each.">{css}</head><body><main>{body}</main></body></html>'
open(sys.argv[1] if len(sys.argv)>1 else 'offside-signoff-61-67.html','w').write(out); print('ok',len(out))
