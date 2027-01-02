"""Sign-off page for a six-puzzle Cup Special (bank/events/<file>.py): every puzzle, answer and source on one page.
Usage: python3 signoff.py ucl_md7_27 [hub-screenshot.png]  -> bank/events/signoff_<file>.html"""
import sys, json, sqlite3, importlib.util, html, base64, glob, os
F=sys.argv[1]; SHOT=sys.argv[2] if len(sys.argv)>2 else None
sp=importlib.util.spec_from_file_location('ev','/home/claude/bank/events/%s.py'%F); M=importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
sys.path.insert(0,'/home/claude/site-build'); import make_cupsp as C   # noqa: builds nothing on import? (it does: guarded below)
E=[e for e in C.EVENTS if e['file']==F][0]
DB=sqlite3.connect('/home/claude/db/tdko.db')
# quotes for the new questions, from the research files
Q={}
for f in glob.glob('/home/claude/bank/events/research/*.py'):
    s=importlib.util.spec_from_file_location('r',f); r=importlib.util.module_from_spec(s); s.loader.exec_module(r)
    for nm in ('SET_A','SET_B','NEW'):
        for t in getattr(r,nm,[]): Q[t[1]]=t[4]
e=html.escape
def a(t,u): return '<a href="%s">%s</a>'%(e(u),e(t))
last=E['close']-C.datetime.timedelta(days=1)
dates=C.short(E['open'])+('' if last==E['open'] else ' – '+C.short(last))
rows=[]; n=0
for tier,lab in (('e','Medium'),('m','Hard'),('h','Super hard')):
    for t in M.FB[tier]:
        n+=1
        if t[0]=='bank':
            q,ans,pay,src,url=DB.execute("select q.prompt,q.answer,q.payload,s.title,s.url from fact_question q left join dim_source s using(source_id) where ext_id=?",('fast-break:%d'%t[1],)).fetchone()
            opts=json.loads(pay)['options']; where='Bank fast-break:%d (approved, never used in the daily; held until %s)'%(t[1],C.short(C.D(M.HOLD_UNTIL))); quote=''
            srcs=a(src or 'source',url or '#')
        else:
            q,opts,(st,su)=t[1],t[2],t[3]; ans=opts[0]; where='New'; quote=Q.get(q,''); srcs=a(st,su)
        rows.append('<tr><td>%d</td><td>%s</td><td><b>%s</b><br><span class=m>%s</span></td><td>%s</td><td>%s%s<br><span class=m>%s</span></td></tr>'%(
            n,lab,e(q),e(' · '.join(o for o in opts if o!=ans)),e(ans),srcs,('<br><q>'+e(quote)+'</q>') if quote else '',where))
W=M.WTB
wtb=('<p><b>%s</b> · %s · %s · youth: %s</p><table><tr><th>Club</th><th>Apps</th><th>Goals</th></tr>%s</table>'
     '<p>Caps %s (%s goals) · career %s apps, %s goals · honour: %s (%s) · award: %s (%s)</p><p class=m>%s</p>')%(
     e(W['name']),e(W['position']),e(W['nationality']),e(W['youth']),''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>'%(e(c),p,g) for c,p,g in W['clubs']),
     W['caps'],W['capGoals'],W['apps'],W['goals'],e(W['honour'][0]),e(W['honour'][1]),e(W['award'][0]),e(W['award'][1]),e(W['blurb']))
X=getattr(M,'SQUAD_XI',None) or json.loads(DB.execute("select payload from fact_question where ext_id=?",(M.SQUAD,)).fetchone()[0])
xi=''.join('<div class=line>%s</div>'%''.join('<span>%s <i>%s · %s</i></span>'%(e(p[0]),p[1],p[2]) for p in r) for r in X['rows'])
ch=M.RH['chain']; rh=[]
for i,(nm,v) in enumerate(ch):
    if i==0: rh.append('<tr><td>Start</td><td>%s</td><td>%s</td><td></td></tr>'%(e(nm),format(v,',')))
    else:
        p=ch[i-1][1]; g=abs(v-p)/p*100; band='20–30%' if i<=3 else '5–10%'
        rh.append('<tr><td>Call %d</td><td>%s</td><td>%s</td><td>%s %.1f%% <span class=m>(rule %s)</span></td></tr>'%(i,e(nm),format(v,','),'▲ higher' if v>p else '▼ lower',g,band))
S=M.SS; X2=M.MIX
shot=''
if SHOT and os.path.exists(SHOT): shot='<img alt="The event page on preview" src="data:image/png;base64,%s">'%base64.b64encode(open(SHOT,'rb').read()).decode()
col={'facup':('#0A1F44','#D7192D'),'ucl':('#0B1437','#C9D3EA')}[E['look']]
src_list=lambda v: ' · '.join(a('source',u) for u in (v if isinstance(v,list) else [v]))
page='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sign-off: {name}</title><meta name="claude:search" content="Sign-off sheet for a football quiz Cup Special: six puzzles with every answer, wrong option and source listed for approval. A checklist-style review page.">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0d1117);--ink:light-dark(#14161a,#e8ecf2);--m:light-dark(#5a6270,#9aa4b2);--rule:light-dark(#dde1e7,#2a313c);--band:{c0};--acc:{c1}}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}}
header{{background:var(--band);color:#fff;padding:28px 16px;border-bottom:6px solid var(--acc)}}header div,main{{max-width:1100px;margin:0 auto}}
h1{{font-size:clamp(30px,5vw,46px);line-height:1.05;margin:0 0 8px}}h2{{margin:40px 0 8px;font-size:24px}}
main{{padding:0 16px 60px}}.m{{color:var(--m);font-size:14px}}header .m{{color:#cdd5e6}}
table{{border-collapse:collapse;width:100%;font-size:15px}}td,th{{border-bottom:1px solid var(--rule);padding:8px 6px;text-align:left;vertical-align:top}}
q{{display:block;color:var(--m);font-size:13px;margin-top:4px}}.scroll{{overflow-x:auto}}
.line{{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:8px 0}}.line span{{border:1px solid var(--rule);padding:6px 10px;border-radius:6px}}.line i{{color:var(--m);font-style:normal;font-size:13px}}
.ask{{background:light-dark(#f3f5f8,#161c25);padding:16px;border-left:6px solid var(--band);margin:24px 0}}
.grid{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,300px);gap:24px;align-items:start}}img{{width:100%;border:1px solid var(--rule)}}
@media(max-width:760px){{.grid{{grid-template-columns:1fr}}table{{font-size:13px}}}}
</style></head><body>
<header><div><h1>Sign-off: {name}</h1><p>Cup Special · {dates} · six puzzles · drafted Sat 2 Jan 2027</p><p class=m>On preview only (Training Ground). Nothing here is in the daily puzzles.</p></div></header>
<main>
<div class=grid><div>
<div class=ask><b>To approve:</b> reply “approved” (or list changes) by <b>{by}</b>. Approval loads the new Squad Goals XI into the bank (held out of the daily until the event ends); the set goes live when you say “go live”. The {nnew} new Fast Break questions stay with the event and can join the bank once it has finished. The page opens to players on {open}; Training Ground can play it now.</div>
<p>Built by <code>site-build/make_cupsp.py</code> (one builder for every six-puzzle Cup Special; the FA Cup Third Round pages rebuild byte-for-byte the same). Puzzles: <code>bank/events/{file}.py</code>. {nbank} Fast Break questions come from the approved bank and have never been used in the daily or re-asked in Counter Attack.</p>
</div>{shot}</div>
<h2>1 · Fast Break (20)</h2><p class=m>Correct answer in its own column; wrong options under the question. Badged Medium 1–{ne}, Hard {ne1}–{nm}, Super hard {nm1}–20, classic 12-second clock.</p>
<div class=scroll><table><tr><th>#</th><th>Level</th><th>Question · wrong options</th><th>Answer</th><th>Source</th></tr>{rows}</table></div>
<h2>2 · Who’s That Baller</h2>{wtb}<p class=m>Wikipedia infobox (league apps and goals): {a_wtb}</p>
<h2>3 · Squad Goals: {team}, {comp} {year}</h2><p>Captain: {cap}</p>{xi}<p>{story}</p><p class=m>{xsrc}. Nationality codes are by birthplace (no source lists them as a column): worth a glance.</p>
<h2>4 · Ranked Highly: {theme}</h2><p>{desc}. As of: {asof}. Gap rule: calls 1–3 move 20–30%, calls 4–5 move 5–10%, both directions, no equal neighbours.</p>
<div class=scroll><table><tr><th></th><th>Name</th><th>Value</th><th>Call</th></tr>{rh}</table></div><p class=m>{a_rh}</p>
<h2>5 · Shirt Swap (7 letters)</h2><p><b>{ss}</b> · clue shown: “{ssclue}”</p><p class=m>{a_ss}</p>
<h2>6 · In The Mixer</h2><p><b>{mix}</b> → “{phrase}” (letters checked by the builder)</p><p>Hints: {hints}</p><p>At full time: {blurb}</p><p class=m>{a_mix}</p>
</main></body></html>'''.format(name=e(E['name']),dates=dates,c0=col[0],c1=col[1],by='Sun 10 Jan' if E['open']>C.D('2027-01-15') or True else '',
    nnew=sum(1 for k in 'emh' for t in M.FB[k] if t[0]=='new'),nbank=sum(1 for k in 'emh' for t in M.FB[k] if t[0]=='bank'),open=C.short(E['open']),file=F,shot=shot,
    ne=len(M.FB['e']),ne1=len(M.FB['e'])+1,nm=len(M.FB['e'])+len(M.FB['m']),nm1=len(M.FB['e'])+len(M.FB['m'])+1,rows=''.join(rows),wtb=wtb,a_wtb=a('source',getattr(M,'WTB_SOURCE','') or 'https://en.wikipedia.org/wiki/'+W['name'].replace(' ','_')),
    team=e(X['team']),comp=e(X['comp']),year=X['year'],cap=e(X['cap']),xi=xi,story=e(M.SQUAD_STORY),xsrc=src_list(getattr(M,'SQUAD_SOURCES',[])),
    theme=e(M.RH['theme']),desc=e(M.RH.get('desc','')),asof=e(M.RH['asof']),rh=''.join(rh),a_rh=a('source',M.RH.get('source','#')),
    ss=e(S['name']),ssclue=e(S['clue']),a_ss=a('source',S.get('source') or '#'),mix=e(X2['name']),phrase=e(X2['phrase']),hints=e(' / '.join(X2['hints'])),blurb=e(X2['blurb']),a_mix=a('source',X2.get('source','#')))
open('/home/claude/bank/events/signoff_%s.html'%F,'w').write(page); print('wrote signoff_%s.html'%F)
