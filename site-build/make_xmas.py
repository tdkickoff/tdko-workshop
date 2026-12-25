"""Builds twelve-days.html (12 Days of Christmas, Training Ground only for now) from the built fast-break.html.
Day 1 = Fast Break, 30 questions from bank/xmas/day1_fb.py (approved 5 Dec 2026), badged Medium / Hard / Super hard, 12 seconds each.
Separate page, separate saved progress (xmas12:...), never writes the daily status, streaks or stats, and doesn't touch the question bank.
Run after build.py, before package.py (package.py runs it)."""
import re, json, random, sys, importlib.util
R='/home/claude/site-build/'
spec=importlib.util.spec_from_file_location('d1','/home/claude/bank/xmas/day1_fb.py'); d1=importlib.util.module_from_spec(spec); spec.loader.exec_module(d1)
Q=[[q,[a]+w,{'E':'e','M':'m','H':'h'}[d]] for q,a,w,d,src in d1.Q]
# ---- shared festive look (both light and dark mode: it's Christmas) ----
FESTIVE="""<style id="xmas">
:root:root,:root:root[data-tdko="dark"]{--bg:#0B3A22;--surface:#0F4529;--ink:#FFFFFF;--muted:#B9CFC2;--line:#2B6646;--accent:#E9C25A;--accent-ink:#2A1E00;--warn:#E9C25A;--bad:#E8475F;--soft:#175634;--gold:#E9C25A;--gold-soft:#1C4A2C;--red:#C8193A;--pitch:#1B6B40;--pitch-line:rgba(255,255,255,.3);color-scheme:dark}
html{background:#0A3520}
body{background:radial-gradient(120% 60% at 50% 0%,#17623C 0%,#0F4D2E 40%,#0A3520 100%) fixed!important}
.wrap{position:relative;z-index:1}
#xsnow{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.card{border-color:var(--line);border-top:4px solid var(--red)}
.top{border-bottom-color:var(--gold)}
.mark i{color:var(--red)}
.lvl{border-color:#fff;color:#fff}
.btn:not(.ghost):not(.danger){background:var(--red)!important;color:#fff!important;border-color:var(--red)!important}
.xbb{display:grid;grid-template-columns:repeat(12,1fr);gap:6px;margin:-4px 0 0}
.xbb a,.xbb span{position:relative;aspect-ratio:1;border-radius:50%;border:2px solid rgba(255,255,255,.3);display:grid;place-items:center;font:800 11px var(--f-display);color:rgba(255,255,255,.55);text-decoration:none}
.xbb .on{border-color:var(--gold);background:radial-gradient(circle at 35% 30%,#FFF1BE 0,#E9C25A 40%,#B98A1E 100%);color:#3A2A00}
.xbb .now{border-color:#fff;background:radial-gradient(circle at 35% 30%,#FF8095 0,#D41F43 40%,#8A0B22 100%);color:#fff;box-shadow:0 0 14px rgba(212,31,67,.6)}
</style>"""
SNOW="""<canvas id="xsnow" aria-hidden="true"></canvas><script>(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;var c=document.getElementById('xsnow'),x=c.getContext('2d'),F=[],W,H;function sz(){W=c.width=innerWidth;H=c.height=innerHeight}sz();addEventListener('resize',sz);
for(var i=0;i<70;i++)F.push({x:Math.random(),y:Math.random(),r:1+Math.random()*2.6,v:.00025+Math.random()*.0006,d:Math.random()*6});
(function f(t){x.clearRect(0,0,W,H);x.fillStyle='#fff';F.forEach(function(k){k.y+=k.v;if(k.y>1.02)k.y=-.02;x.globalAlpha=.2+k.r/6;x.beginPath();x.arc(k.x*W+Math.sin(t/1600+k.d)*14,k.y*H,k.r,0,7);x.fill()});requestAnimationFrame(f)})(0)})();</script>"""
def GUARD(n):  # day pages: not open yet (players only) or previous day not complete -> back to the 12 Days page
    return ('<script>(function(){try{var t=localStorage.getItem("tdko-tester")==="4",o=new Date(2026,11,25+%d),p=%d;'
            'if((!t&&new Date()<o)||(p&&!localStorage.getItem("xmas12:done:d"+p)))location.replace("twelve-days.html");}catch(e){}})();'
            # store this device's score on the server once (Training Ground plays are stored apart, and resent after a reset)
            'window.tdkoXmasSend=function(n,sc,g){try{var T=!!window.TDKO_TEST;if(localStorage.getItem("xmas12:sent:d"+n)==="1"||(!T&&localStorage.getItem("tdko-nocount")==="1"))return;'
            'var v=localStorage.getItem("tdko-vid");if(!v){v=crypto.randomUUID?crypto.randomUUID():String(Date.now())+Math.random().toString(16).slice(2);localStorage.setItem("tdko-vid",v);}'
            'fetch("/api/xmas",{method:"POST",keepalive:true,headers:{"content-type":"application/json"},body:JSON.stringify({vid:v,day:n,score:Math.round(sc),gaveUp:!!g,test:T})})'
            '.then(function(r){if(r.ok)localStorage.setItem("xmas12:sent:d"+n,"1");}).catch(function(){});}catch(e){}};</script>')%(n-1,n-1)
def BAUBLES(n): return '<div class="xbb" aria-label="Day %d of 12">'%n+''.join('<span class="%s">%d</span>'%('now' if i==n else ('on' if i<n else ''),i) for i in range(1,13))+'</div>'
GAMES={1:'Fast Break',2:'Who’s That Baller',3:'Ranked Highly',4:'Squad Goals',5:'Shirt Swap',6:'Link Up Play',7:'Offside',8:'Clean Sweep',9:'Top Four',10:'In the Mixer',11:'Cup Run',12:'Tiki-Taka-Toe'}
BUILT={1:'twelve-days-1.html',2:'twelve-days-2.html',3:'twelve-days-3.html',4:'twelve-days-4.html',5:'twelve-days-5.html',6:'twelve-days-6.html',7:'twelve-days-7.html',8:'twelve-days-8.html',9:'twelve-days-9.html',10:'twelve-days-10.html',11:'twelve-days-11.html',12:'twelve-days-12.html'}
HUB=open(R+'twelve-days-hub.tpl').read().replace('/*FESTIVE*/',FESTIVE).replace('/*SNOW*/',SNOW).replace('/*GAMES*/',json.dumps(GAMES)).replace('/*BUILT*/',json.dumps(BUILT))
s=open(R+'fast-break.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n, (a[:80],c); s=s.replace(a,b)
s,k=re.subn(r'<script src="data/fast-break\.js\?v=[0-9a-f]+"></script>', '<script>window.XMAS='+json.dumps({'Q':Q},ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(1), s); assert k==1
rep('<title>Fast Break</title>','<title>12 Days of Christmas · Day 1</title>')
rep('function inviteUrl(){ return `${GAME_URL}#fast-break-c${dayNo}-${total()}`; }','function inviteUrl(){ return GAME_URL+\'twelve-days.html\'; }')
rep('const Q = TDKO_DATA.Q;','const Q = XMAS.Q;')
rep('const DAYS = TDKO_DATA.DAYS;','const DAYS = [{e:[0,1,2,3,4,5,6,7,8,9],m:[10,11,12,13,14,15,16,17,18,19],h:[20,21,22,23,24,25,26,27,28,29]}];')
rep("const TIERS = {e:'Easy', m:'Medium', h:'Hard'};","const TIERS = {e:'Medium', m:'Hard', h:'Super hard'};   // 12 Days badges (owner, 5 Dec 2026)")
rep('const QN = 20,','const QN = 30,')
rep('const TYPED = true, PAUSE','const TYPED = false, PAUSE')   # Cup Specials keep the classic clock
rep("const rand = rng(hash(window.TDKO_TEST ? 'fastbreak:test-day' : 'fastbreak:'+dayKey));","const rand = rng(hash('xmas12:day1'));")
s,k=re.subn(r"  let DD = DAYS\[d\]; if\(window\.TDKO_TEST\)\{[^\n]*\n", "  let DD = DAYS[0];\n", s); assert k==1
rep("QUIZ = (DD.o || [...shuffle(DD.e), ...shuffle(DD.m), ...DD.h]).map(make);","QUIZ = [...shuffle(DD.e), ...shuffle(DD.m), ...shuffle(DD.h)].map(make);")
rep("KEY = 'fastbreak:v2:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d1' + (REPLAY?':replay':'');")
s,k=re.subn(r"function report\(\)\{[^\n]*\n", "function report(){}   // 12 Days never touches the daily status, streaks or stats\n", s); assert k==1
rep("function total(){return state.gaveUp ? 0 : state.results.reduce((a,r)=>a+r.pts,0)}","function total(){return state.gaveUp ? 0 : Math.round(state.results.reduce((a,r)=>a+r.pts,0)*100/150)}   // 30 questions x 5 = 150, shown out of 100")
rep("meta.textContent = `No. ${dayNo} · ${dateLabel}`;","meta.textContent = '12 Days of Christmas · Day 1';")
rep("<h1>Fast<br><i>Break</i></h1>","<span class=\"eyebrow\" style=\"color:#B3122F\">12 Days of Christmas · Day 1</span>\n    <h1>Fast<br><i>Break</i></h1>")
rep("<p class=\"lede\">Twenty football questions${TYPED?', read out fast':''}. ${{10:'Ten',12:'Twelve',15:'Fifteen',20:'Twenty'}[LIMIT]} seconds ${TYPED?'to answer ':''}each. One shot a day, so get on the counter quickly.</p>","<p class=\"lede\">Thirty football questions. ${{10:'Ten',12:'Twelve',15:'Fifteen',20:'Twenty'}[LIMIT]} seconds each. Medium, then hard, then super hard.</p>")
rep("<li><span>Format</span>20 multiple-choice questions</li>","<li><span>Format</span>30 multiple-choice questions</li>")
rep("<li><span>Difficulty</span>Q1–10 easy, Q11–19 medium, Q20 hard</li>","<li><span>Difficulty</span>Q1–10 medium, Q11–20 hard, Q21–30 super hard</li>")
rep("<li><span>Score</span>Up to 5 points a question, 100 in total</li>","<li><span>Score</span>Up to 5 points a question, scaled to 100</li>")
rep("const rows = [all.slice(0,10),all.slice(10,20)]","const rows = [all.slice(0,10),all.slice(10,20),all.slice(20,30)]")
rep("return `⚡ Fast Break No. ${dayNo}:","return `🎄 12 Days of Christmas · Day 1 · Fast Break:")
rep("Think you're quicker? 20 football questions,","Think you're quicker? 30 football questions,")
rep("${typeof tdkoStreakCard==='function'?tdkoStreakCard('fast-break'):''}","")
rep("`20 QUESTIONS · ${LIMIT} SECONDS EACH · ONE GO A DAY`","'12 DAYS OF CHRISTMAS · DAY 1 · 30 QUESTIONS'")
rep("`NO. ${dayNo} · ${dateLabel.toUpperCase()}`","'12 DAYS · DAY 1'")   # same header as Days 2-12
rep("grid-template-columns:repeat(20,1fr)","grid-template-columns:repeat(30,1fr)")
rep("'See all 20 answers'","'See all 30 answers'")
rep("function report(){}   // 12 Days never touches the daily status, streaks or stats","function report(){ if(state.done){ try{localStorage.setItem('xmas12:done:d1',JSON.stringify({score:total()}))}catch(e){} tdkoXmasSend(1,total(),!!state.gaveUp); } }   // 12 Days never touches the daily status, streaks or stats; it only records completion for the 12 Days page")
rep('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
rep('<span class="eyebrow" style="color:#B3122F">','<span class="eyebrow" style="color:var(--gold)">')
rep('<div class="strip" id="strip" aria-hidden="true"></div>', BAUBLES(1)+'\n  <div class="strip" id="strip" aria-hidden="true"></div>')
s=s.replace('</body>', FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-1.html','w').write(s); print('built twelve-days-1.html', len(Q),'questions')
exec(open(R+'make_xmas_d2.py').read())
exec(open(R+'make_xmas_d3.py').read())
exec(open(R+'make_xmas_d4.py').read())
exec(open(R+'make_xmas_d5.py').read())
exec(open(R+'make_xmas_d6.py').read())
exec(open(R+'make_xmas_d7.py').read())
exec(open(R+'make_xmas_d8.py').read())
exec(open(R+'make_xmas_d9.py').read())
exec(open(R+'make_xmas_d10.py').read())
exec(open(R+'make_xmas_d11.py').read())
exec(open(R+'make_xmas_d12.py').read())
exec(open(R+'xmas_cracker.py').read())
# Share cards in the 12 Days colours (owner, 25 Dec 2026): every day's drawCard keeps its own layout but swaps the
# daily palette for the festive one (deep green, cream, holly green = right, gold = close, red = wrong) and gets a
# red-and-gold ribbon along the top and bottom edges.
XCARD_PAL={'#0B110E':'#0C3420','#EAF0EC':'#FFF8E7','#8A988F':'#B9CFC2','#24302A':'#1F5A39','#3A443E':'#2C6B47',
           '#34D27F':'#4CC873','#06120B':'#06200F','#F2B53A':'#E9C25A','#FF6B5A':'#E5384F','#2A9E62':'#3A9E5C','#1E5B3D':'#2A6E44'}
def XCARD(t, f):
    a=t.find('async function drawCard(){'); assert a>=0, f
    b=t.find('\n}\n', a); assert b>a, f
    body=t[a:b]
    for k,v in XCARD_PAL.items(): body=re.sub(re.escape(k), v, body, flags=re.I)
    m=re.search(r"\n(\s*)return new Promise\((\w+)=>c\.toBlob", body); assert m, f
    rib=("\n%s{ const _x=c.getContext('2d'), _w=c.width, _h=c.height; _x.fillStyle='#C8102E'; _x.fillRect(0,0,_w,14); _x.fillRect(0,_h-14,_w,14);"
         " _x.fillStyle='#E9C25A'; _x.fillRect(0,14,_w,4); _x.fillRect(0,_h-18,_w,4); }   // 12 Days ribbon") % m.group(1)
    body=body[:m.start()]+rib+body[m.start():]
    return t[:a]+body+t[b:]
for _n in BUILT:   # a Christmas cracker before every day's game
    _t0=open(R+BUILT[_n]).read(); open(R+BUILT[_n],'w').write(XCARD(_t0, BUILT[_n]))
    _f=R+BUILT[_n]; _t=open(_f).read(); assert _t.count('</body>')==1; _t=_t.replace('</body>',CRACKER(_n)+'</body>')
    # open to players from Christmas Day (owner, 8 Dec 2026); Training Ground any time. GUARD(n) still holds each day back until its own date.
    assert _t.count('if(!window.TDKO_TEST)location.replace("./");')==1, _f; _t=_t.replace('if(!window.TDKO_TEST)location.replace("./");','if(!window.TDKO_TEST&&Date.now()<new Date(2026,11,25).getTime())location.replace("./");')
    # the festive colours also go in the head, so a returning player never sees the plain page flash up before them;
    # the copy at the end of the body still wins any rule the page itself sets later
    assert _t.count('</head>')==1; _t=_t.replace('</head>',FESTIVE.replace('id="xmas"','id="xmas-early"')+'</head>')
    open(_f,'w').write(_t)
_f=open('/home/claude/site-build/footer.html').read(); HUB=HUB.replace('</body>', _f[_f.index('<!--tdko-snow-->'):_f.index('<!--/tdko-snow-->')+17]+'</body>',1)   # holiday snow, one source in footer.html
open(R+'twelve-days.html','w').write(HUB); print('built twelve-days.html (hub)')
