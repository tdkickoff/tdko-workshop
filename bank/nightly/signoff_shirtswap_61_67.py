"""Sign-off page for the nightly Shirt Swap week No. 61-67. python3 signoff_shirtswap_61_67.py out.html"""
import sys, datetime, html, sqlite3, unicodedata
from shirtswap_61_67 import NEW, DAYS
e=html.escape; d0=datetime.date(2026,11,16)
css=open('/home/claude/bank/jan/cuprun-signoff.html').read(); css=css[css.index('<link'):css.index('</head>')]
c=sqlite3.connect('/home/claude/db/tdko.db')
def up(x): return unicodedata.normalize('NFD',x).encode('ascii','ignore').decode().upper().replace("'",'')
def src(nm):
    if nm in NEW: return 'New', f'<a href="{NEW[nm]}">Wikipedia: {e(nm)}</a> · on your Who\'s That Baller / In The Mixer list'
    t,u,cr=c.execute('select s.title,s.url,q.created_at from fact_question q join dim_source s using(source_id) where ext_id=?',(f'ss:{nm}',)).fetchone()
    return 'Approved reserve', f'<a href="{u}">{e(t)}</a> · approved {datetime.date.fromisoformat(cr[:10]).strftime("%a %-d %b")}, never played yet'
LV={5:'Easy',6:'Medium',7:'Hard'}
def card(no,names):
    day=(d0+datetime.timedelta(days=no-1)).strftime('%a %-d %b')
    rows=''.join(f'<div class="r"><span>{LV[len(up(n.split()[-1]))]} · {len(up(n.split()[-1]))}</span><span><b>{up(n.split()[-1])}</b> ({e(n)}) · {src(n)[0]}</span></div>' for n in names)
    srcs=' '.join(f'<p class="src">{e(n)}: {src(n)[1]}</p>' for n in names)
    return f'<section><h2>No. {no} · {day}</h2>{rows}{srcs}</section>'
body=f'''<h1>Shirt Swap <i>sign-off</i></h1>
<p>21 shirts for No. 61–67, Fri 15 to Thu 21 Jan 2027 (nightly build, Tue 29 Dec): one 5, 6 and 7-letter name a day.</p>
<p class="note"><b>Where the names come from:</b> 16 are approved reserve already in the bank that have never been played (from your PFA Teams of the Year list, plus Nuno Mendes from the Ballon d'Or 2026 shortlist). 5 are new, from your Who's That Baller / In The Mixer list: Milan Baroš, Darwin Núñez, Laurent Blanc, Florent Malouda, Sylvain Wiltord. Every surname is already in the game's guess list.</p>
<p class="note"><b>Days chosen to avoid clashes:</b> Baroš is a Fast Break answer on Thu 21, so he plays Fri 15; Watkins is a Fast Break answer on Sun 17, so Tue 19; Ashley Young is the Counter Attack player on Thu 21, so Mon 18; Sagna is in Mon 18's Squad Goals XI (Arsenal 2014), so Wed 20. checks.py passes with the week loaded (dry run on a copy).</p>
{"".join(card(no,n) for no,n in DAYS.items())}
<p class="note"><b>Also tonight (wording fixes, already on the preview):</b> 30 players checked for 'Which country did/does X play for'. 19 still play (current club and a recent match on Stats Hub), so their questions now say "does": Rabiot, Afif, Mitrović, Sørloth, Mac Allister, Alphonso Davies, Kramarić, Yarmolenko, Robertson, Griezmann, Antonee Robinson, Rüdiger, Barák, Witsel, Laporte, Mandi, Pavard, Embolo, Aaronson. 11 retired, left as "did": Shearer, Del Piero, Nesta, Simonsen, Brehme, Schweinsteiger, Höwedes, Lizarazu, Matuidi, Bobby Charlton, Bobby Moore. Sources in bank/queue/player_status.json.</p>
<p class="note"><b>Once approved:</b> load with <code>bank/nightly/load_shirtswap_61_67.py</code>, run checks.py, rebuild and publish. Shirt Swap then runs to Thu 21 Jan.</p>'''
open(sys.argv[1],'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Shirt Swap sign-off 15–21 Jan</title>
<meta name="claude:search" content="Sign-off sheet for a week of Shirt Swap football surname puzzles, three shirts a day with their sources, for approval before they go into the bank.">
{css}</head><body><div class="w">{body}</div></body></html>''')
