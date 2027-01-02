"""Sign-off page for the nightly Ranked Highly week No. 61-67 + the player-country wording check (Sat 2 Jan 2027)."""
import sys, json, sqlite3, datetime, html; sys.path.insert(0,'/home/claude/bank/nightly')
from rh_61_67 import RH, gaps
c=sqlite3.connect('/home/claude/db/tdko.db'); E=html.escape
DAY=lambda no:(datetime.date(2026,11,16)+datetime.timedelta(days=no-1)).strftime('%a %-d %b')
LV={'E':'Easy','M':'Medium','H':'Hard','S':'Super hard'}
secs=[]
for no,ext,theme,unit,d,ch,st,url,live,note in RH:
    if ch is None:
        pr,pl,st,url=c.execute("select q.prompt,q.payload,s.title,s.url from fact_question q left join dim_source s using(source_id) where ext_id=?",(ext,)).fetchone()
        p=json.loads(pl); ch=p['chain']; theme=p['theme']; unit=p['unit']
        tag='Approved reserve'
    else: tag='New'
    g=gaps(ch); rows=f'<tr><td>Start</td><td class="name">{E(ch[0][0])}</td><td>{ch[0][1]}</td><td></td><td></td></tr>'
    for i,(a,b) in enumerate(zip(ch,ch[1:])):
        up=b[1]>a[1]; band='20–30%' if i<3 else '5–10%'
        rows+=f'<tr><td>Call {i+1}</td><td class="name">{E(b[0])}</td><td>{b[1]}</td><td class="{"up" if up else "dn"}">{"▲ higher" if up else "▼ lower"}</td><td>{g[i]:.1f}% <small>({band})</small></td></tr>'
    secs.append(f'''<section><h2>No. {no} · {DAY(no)} · {LV[d]} · {tag}{' · <span class="lv">live</span>' if live else ''}</h2><h3>{E(theme)}</h3>
<table><thead><tr><th></th><th>Player</th><th>{E(unit.capitalize())}</th><th>Call</th><th>Gap</th></tr></thead><tbody>{rows}</tbody></table>
<p class="src">{E(note)}<br>Source: <a href="{E(url)}">{E(st)}</a></p></section>''')
from player_status_0201 import R
act=[n for n,(s,_) in R.items() if s=='active']; ret=[n for n,(s,_) in R.items() if s=='retired']
pc=f'''<section><h2>Fast Break · wording fixes · already on preview</h2><h3>Player-country check: 30 players</h3>
<p>18 questions changed from "did" to "does" (still playing: Stats Hub current club and a match since 30 Nov 2026): {E(", ".join(act))}.</p>
<p>12 stay "did" (retired, Wikipedia): {E(", ".join(ret))}.</p>
<p>Held back, status unclear: Paul Pogba (Stats Hub shows no club), Pedro (no clear Stats Hub match), Oleksandr Zinchenko (last match 14 Feb 2026). None of the 30 is on the calendar yet. Goes live with your approval.</p></section>'''
out=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ranked Highly sign-off · No. 61–67</title><meta name="claude:search" content="Sign-off sheet for seven Ranked Highly higher-or-lower football chains: each player's figure, the direction of every call and its percentage gap, with sources. Also lists a batch of question wording fixes.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@500;600&display=swap">
<style>:root{{--bg:#F2F4F1;--s:#fff;--ink:#0E1712;--mu:#5D6A62;--ln:#D7DDD8;--ac:#0A8A4A;--dn:#C2410C}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#0B110E;--s:#121A16;--ink:#EAF0EC;--mu:#8A988F;--ln:#24302A;--ac:#34D27F;--dn:#FB923C}}}}
:root[data-theme=dark]{{--bg:#0B110E;--s:#121A16;--ink:#EAF0EC;--mu:#8A988F;--ln:#24302A;--ac:#34D27F;--dn:#FB923C}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 Archivo,system-ui,sans-serif;padding:0 16px}}main{{max-width:860px;margin:0 auto;padding:24px 0 60px}}
h1{{font-weight:900;font-stretch:68%;text-transform:uppercase;font-size:clamp(38px,9vw,60px);line-height:.9;margin:0 0 10px}}h1 i{{font-style:normal;color:var(--ac)}}
p{{color:var(--mu)}}.note{{background:var(--s);border:1px solid var(--ln);padding:12px 14px;color:var(--ink)}}
section{{background:var(--s);border:1px solid var(--ln);padding:12px 14px;margin:14px 0}}
h2{{font:600 12px 'IBM Plex Mono',monospace;text-transform:uppercase;margin:0 0 4px;color:var(--mu)}}h3{{margin:0 0 10px;font-weight:900;font-stretch:80%;text-transform:uppercase;font-size:20px}}
table{{width:100%;border-collapse:collapse;font-size:14px}}th,td{{text-align:left;padding:5px 6px;border-bottom:1px solid var(--ln)}}th{{font:600 11px 'IBM Plex Mono',monospace;color:var(--mu);text-transform:uppercase}}
td:first-child{{font:500 11px 'IBM Plex Mono',monospace;color:var(--mu)}}td.name{{font-weight:700}}.up{{color:var(--ac);font-weight:600}}.dn{{color:var(--dn);font-weight:600}}small{{color:var(--mu)}}
.lv{{color:var(--dn)}}.src{{font-size:12.5px;margin:10px 0 0}}.src a{{color:var(--ac)}}</style></head><body><main><h1>Ranked Highly <i>sign-off</i></h1>
<p>7 chains for No. 61–67, Fri 15 to Thu 21 Jan 2027 (nightly build, Sat 2 Jan). 6 new plus 1 approved reserve never played (Bundesliga goals v2). Every chain meets the gap rule: calls 1–3 within 20–30%, calls 4–5 within 5–10%, mixed directions, no ties next to each other. checks.py passes on a trial load.</p>
<p class="note"><b>Spread:</b> Medium Fri to Tue, Hard / Super hard at the weekend and Wed–Thu. No chain player is an answer in another game that day (Champions League apps sits on Sat 16, away from Ronaldo's days; Champions League goals on Thu 21, away from Benzema on Who's That Baller Sat 16). Three chains are flagged live: one player in each still plays, but outside the competition counted (Ronaldo, De Bruyne, Benzema).</p>
{''.join(secs)}{pc}
<p>Approve Ranked Highly to load it and go live (No. 61–67); the wording fixes go live with it. Loader: bank/nightly/load_rh_61_67.py.</p></main></body></html>'''
open('/home/claude/bank/nightly/rh-signoff-61-67.html','w').write(out); print(len(out))
