"""Sign-off page for the nightly Who's That Baller week No. 61-67. python3 signoff_wtb_61_67.py out.html"""
import sys, datetime, html
from wtb_61_67 import WTB
e=html.escape; d0=datetime.date(2026,11,16)
css=open('/home/claude/bank/jan/cuprun-signoff.html').read()
css=css[css.index('<link'):css.index('</head>')]
lv={1:'Easy',2:'Medium'}
def card(p):
    day=(d0+datetime.timedelta(days=p['no']-1)).strftime('%a %-d %b')
    rows=[('Position',p['position']),('Nationality',p['nationality']),('Youth club',p['youth'])]
    rows+=[(['First club','Second club','Third club'][i],f"{c[0]} · {c[1]} apps · {c[2]} goals") for i,c in enumerate(p['clubs'][:3])]
    rows+=[('Country',f"{p['caps']} caps · {p['capGoals']} goals"),('Career apps',f"{p['apps']} league apps"),('Career goals',f"{p['goals']} league goals"),
           ('Top honour',' · '.join(p['honour'])),('Top award',' · '.join(p['award'])),('Full time',p['blurb']),('Accepted',', '.join(p['aliases']))]
    allc=' → '.join(f"{c[0]} {c[1]} ({c[2]})" for c in p['clubs'])
    live=f'<p class="note"><b>Live:</b> {e(p["live"])}. The daily live-stat check re-checks this the day before.</p>' if p.get('live') else ''
    return (f'<section><h2>No. {p["no"]} · {day} · {lv[p["d"]]}</h2><h3>{e(p["name"])}</h3>'
      +''.join(f'<div class="r"><span>{e(a)}</span><span>{e(b)}</span></div>' for a,b in rows)
      +f'<p class="src"><b>Every senior club (league apps, goals):</b> {e(allc)}</p>{live}'
      +f'<p class="src">Source: <a href="{p["src"]}">Wikipedia: {e(p["name"])}</a> (infobox, plus the lead and honours for the honour, award and full-time line)</p></section>')
body=f'''<h1>Who's That Baller <i>sign-off</i></h1>
<p>7 players for No. 61–67, Fri 15 to Thu 21 Jan 2027 (nightly build, Fri 25 Dec). The first seven names on your Who's That Baller list. Each card shows the clues in the order players see them.</p>
<p class="note"><b>Days chosen to avoid clashes:</b> Fast Break asks about Messi on Thu 14, Sun 17 and Thu 21 Jan, Buffon on Thu 14, Benzema and Mbappé on Fri 15; Counter Attack (waiting for your sign-off) has Zlatan on Sat 16, Neymar on Sun 17 and Mbappé on Mon 18. Nobody here is a Fast Break or Counter Attack answer on the same day or the day either side, and checks.py passes with the week loaded. Benzema and Buffon (weekend) and Zlatan are Medium; the rest Easy.</p>
<p class="note"><b>How the figures were made:</b> league apps (goals) from each Wikipedia infobox (copies of 14 and 21 Dec 2026); B and reserve teams left out (Sporting B, Barcelona B/C, Lyon II, Monaco II); loans kept and marked, as with Vidić; career totals = the clubs added up (Zlatan's and Buffon's match the infobox totals). Youth club = the first one listed.</p>
<p class="note"><b>Please check:</b> five are still playing or between clubs (Neymar, Benzema, Ronaldo, Messi, Mbappé), so they're flagged live for the daily check. Neymar's Al-Hilal row is 3 apps, 0 goals, as the infobox has it. Mbappé's 2nd and 3rd clues are both PSG (loan, then permanent). Messi's youth club is Abanderado Grandoli (before Newell's).</p>
{"".join(card(p) for p in WTB)}
<p class="note"><b>Once approved:</b> load with <code>bank/nightly/load_wtb_61_67.py</code>, run checks.py, rebuild and publish. Who's That Baller then runs to Thu 21 Jan.</p>'''
open(sys.argv[1],'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Who's That Baller sign-off 15–21 Jan</title>
<meta name="claude:search" content="Sign-off sheet for a week of Who's That Baller football puzzles. Each card lists a mystery player's clues (clubs, appearances, goals, caps, honours) with its source, for approval before the puzzles go into the bank.">
{css}</head><body><div class="w">{body}</div></body></html>''')
