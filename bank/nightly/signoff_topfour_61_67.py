"""Sign-off page for the nightly Top Four week No. 61-67. python3 signoff_topfour_61_67.py out.html"""
import sys, datetime, html
from topfour_61_67 import TF
e=html.escape; d0=datetime.date(2026,11,16)
css=open('/home/claude/bank/jan/cuprun-signoff.html').read(); css=css[css.index('<link'):css.index('</head>')]
lv={'M':'Medium','H':'Hard','E':'Easy'}
def card(t):
    no,i,q,d,items,unit,src,url,note=t
    day=(d0+datetime.timedelta(days=no-1)).strftime('%a %-d %b')
    top=items[0][1]
    rows=''.join(f'<div class="r"><span>{k}</span><span><b>{e(p)}</b> · {v} {unit}<br><small style="display:block;height:6px;width:{v/top*100:.0f}%;background:currentColor;opacity:.35;border-radius:3px;margin-top:4px"></small></span></div>' for k,(p,v) in enumerate(items,1))
    return (f'<section><h2>No. {no} · {day} · {lv[d]} · New</h2><h3>{e(q)} (most → fewest)</h3>{rows}'
            f'<div class="r"><span>Checked</span><span>{e(note)}<br><small>Source: <a href="{e(url)}">{e(src)}</a></small></span></div></section>')
body=f'''<h1>Top Four <i>sign-off</i></h1>
<p>7 new puzzles for No. 61–67, Fri 15 to Thu 21 Jan 2027 (nightly build, Fri 1 Jan). Every Top Four puzzle already in the bank is on the calendar, so all seven are new. Every player has finished at that club or with that country, so nothing can change and nothing is flagged live. No ties in any set.</p>
<p class="note"><b>Spread and clashes:</b> Liverpool is Fri 15 and Chelsea Sun 17, both away from Offside on Tue 19 (Gerrard is its odd one out; Terry and Lampard are in its eight). Serie A is Wed 20, away from Buffon on Who's That Baller (Sun 17). Scotland is Thu 21, a week after Ranked Highly's Scotland caps chain on Thu 14. No Top Four player is an answer in another game that day or the day before. checks.py passes with the week loaded (dry run on a copy).</p>
{"".join(card(t) for t in TF)}
<p class="note"><b>Also tonight (wording fixes, already on the preview):</b> 30 more players checked for 'Which country did/does X play for'. 21 still play, so their 22 questions now say "does": Henderson, Pickford, Kimmich, Iličić, Giménez, Cancelo, João Félix, Gvardiol, Koundé, Julián Álvarez (two questions, two spellings), Doku, Koulibaly, Aktürkoğlu, Tierney, Laimer, Lautaro Martínez, Paredes, Trossard, Lee Kang-in, Goretzka, Sané. 9 are retired and stay "did" (Masopust, Juninho Paulista, Kevin Phillips, Kléberson, Blanc, Yashin, Thuram, Matthäus, Toni). Held back (status unclear): Mata, Boateng, Benzema and Kasper Schmeichel (no club on Stats Hub) and Kvaratskhelia (no match since 20 Oct). Sources in bank/queue/player_status.json.</p>
<p class="note"><b>Once approved:</b> load with <code>bank/nightly/load_topfour_61_67.py</code>, run checks.py, rebuild and publish. Top Four then runs to Thu 21 Jan.</p>'''
out=f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Top Four sign-off · No. 61–67</title><meta name="claude:search" content="Sign-off sheet for seven Top Four football puzzles: four players to rank by a record such as appearances, caps or goals, with the figures and the source for each.">{css}</head><body><main>{body}</main></body></html>'
open(sys.argv[1] if len(sys.argv)>1 else 'topfour-signoff-61-67.html','w').write(out); print('ok',len(out))
