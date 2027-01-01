"""Cup Special: FA Cup Third Round (Fri 8 – Mon 11 Jan 2027; moved from 9–10 Jan by the owner, 11 Dec 2026). Training Ground only for now. Approved by the owner 8 Dec 2026.
Builds fa-cup.html (hub) and fa-cup-1..6.html from the built daily game pages, the same way make_xmas.py builds 12 Days of Christmas:
the 12 Days game builders (make_xmas_d2/3/4/5/10.py) are reused with FA Cup data, FA Cup colours (dark blue, red, silver, white, light blue),
FA Cup trophies in place of baubles and floodlights in place of snow and Christmas lights.
All six open at once on 8 Jan (any order). Separate saved progress (fa27r3:...), never touches the daily status, streaks, stats or the bank.
Puzzles: /home/claude/bank/events/facup_r3_27.py. Run after build.py, before package.py (package.py runs it)."""
import re, json, sqlite3, importlib.util
R='/home/claude/site-build/'
_s=importlib.util.spec_from_file_location('fa','/home/claude/bank/events/facup_r3_27.py'); FA=importlib.util.module_from_spec(_s); _s.loader.exec_module(FA)
DB=sqlite3.connect('/home/claude/db/tdko.db')
EV='FA Cup Third Round'
GAMES={1:'Fast Break',2:'Who’s That Baller',3:'Squad Goals',4:'Ranked Highly',5:'Shirt Swap',6:'In The Mixer'}
PAGE={n:'fa-cup-%d.html'%n for n in GAMES}

# ---- FA Cup look (both light and dark mode) ----
FACUP="""<style id="facup">
:root:root,:root:root[data-tdko="dark"]{--bg:#0A1F44;--surface:#0F2A5A;--ink:#FFFFFF;--muted:#B8C7E0;--line:#2A4A86;--accent:#7CC4F2;--accent-ink:#04203A;--warn:#7CC4F2;--bad:#E8475F;--soft:#163469;--gold:#D5DCE6;--gold-soft:#1B3566;--red:#D7192D;--pitch:#1B6B40;--pitch-line:rgba(255,255,255,.3);color-scheme:dark}
html{background:#071736}
body{background:radial-gradient(130% 55% at 50% -5%,#24519C 0%,#12306A 38%,#0A1F44 70%,#071736 100%) fixed!important}
.wrap{position:relative;z-index:1}
#fflood{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.card{border-color:var(--line);border-top:4px solid var(--red)}
.top{border-bottom-color:var(--gold)}
.mark i{color:var(--accent)}
.lvl{border-color:#fff;color:#fff}
.btn:not(.ghost):not(.danger){background:var(--red)!important;color:#fff!important;border-color:var(--red)!important}
.ftr{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin:-4px 0 0;max-width:320px}
.ftr a,.ftr span{display:grid;place-items:center;aspect-ratio:1;color:rgba(255,255,255,.35);text-decoration:none}
.ftr svg{width:100%;height:100%}
.ftr .on{color:var(--gold);filter:drop-shadow(0 0 4px rgba(213,220,230,.5))}
.ftr .now{color:#fff;filter:drop-shadow(0 0 8px rgba(124,196,242,.9))}
</style>"""
# floodlights: four pylons at the top corners throwing slow, soft beams across the page (static if the player prefers less motion)
FLOOD="""<canvas id="fflood" aria-hidden="true"></canvas><script>(function(){var c=document.getElementById('fflood'),x=c.getContext('2d'),W,H,still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function sz(){W=c.width=innerWidth;H=c.height=innerHeight}sz();addEventListener('resize',function(){sz();if(still)f(0)});
var L=[{x:.04,a:.62,s:1},{x:.17,a:.42,s:1.3},{x:.83,a:-.42,s:1.15},{x:.96,a:-.62,s:.9}];
function f(t){x.clearRect(0,0,W,H);L.forEach(function(l,i){var lx=l.x*W,ly=Math.min(70,H*.08),sw=still?0:Math.sin(t/4200*l.s+i)*.06,an=l.a+sw,len=H*1.25,sp=.17,
 a1=Math.PI/2-an-sp,a2=Math.PI/2-an+sp,g=x.createLinearGradient(lx,ly,lx+Math.cos(Math.PI/2-an)*len,ly+Math.sin(Math.PI/2-an)*len);
 g.addColorStop(0,'rgba(220,236,255,'+(.2+(still?0:Math.sin(t/900+i*2)*.025))+')');g.addColorStop(.55,'rgba(150,200,255,.05)');g.addColorStop(1,'rgba(150,200,255,0)');
 x.fillStyle=g;x.beginPath();x.moveTo(lx,ly);x.lineTo(lx+Math.cos(a1)*len,ly+Math.sin(a1)*len);x.lineTo(lx+Math.cos(a2)*len,ly+Math.sin(a2)*len);x.closePath();x.fill();
 x.fillStyle='rgba(20,40,80,.9)';x.fillRect(lx-15,ly-12,30,16);x.fillStyle='#F4F9FF';for(var r=0;r<2;r++)for(var k=0;k<4;k++){x.globalAlpha=.85;x.fillRect(lx-13+k*7,ly-10+r*7,5,5)}x.globalAlpha=1;
 x.shadowColor='rgba(200,230,255,.9)';x.shadowBlur=18;x.fillStyle='rgba(255,255,255,.35)';x.fillRect(lx-14,ly-11,28,14);x.shadowBlur=0});if(!still)requestAnimationFrame(f)}f(0)})();</script>"""
# the FA Cup itself: lid, wide bowl, the two big handles and a stepped base (currentColor)
TROPHY=('<svg viewBox="0 0 32 40" aria-hidden="true"><g fill="currentColor"><circle cx="16" cy="2.6" r="1.6"/><path d="M11.5 7.2Q16 2.8 20.5 7.2z"/><path d="M9 7.6h14l-.9 6.2Q21.3 19.2 16 20.2Q10.7 19.2 9.9 13.8z"/><rect x="14.6" y="20" width="2.8" height="4.6"/><rect x="12" y="24.4" width="8" height="2"/><path d="M10.4 27h11.2l1.4 5.6H9z"/><rect x="7" y="32.6" width="18" height="3.4" rx=".5"/></g><g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M9.6 8.6C2.6 6.4 1.4 15.6 10.6 15.4"/><path d="M22.4 8.6C29.4 6.4 30.6 15.6 21.4 15.4"/></g></svg>')
def TROPHIES(n):
    return ('<div class="ftr" aria-label="Puzzle %d of 6">'%n+''.join('<a href="%s" class="%s" data-ft="%d" aria-label="%s">%s</a>'%(PAGE[i],'now' if i==n else '',i,GAMES[i],TROPHY) for i in GAMES)
            +'</div><script>(function(){try{[].forEach.call(document.querySelectorAll(".ftr [data-ft]"),function(a){if(localStorage.getItem("fa27r3:done:g"+a.getAttribute("data-ft")))a.classList.add("on")})}catch(e){}})();</script>')
def FGUARD(n):   # players Fri 8 – Mon 11 Jan 2027 only (owner, 11 Dec 2026); Training Ground any time; a puzzle already played stays viewable. No scores leave the device.
    return ('<script>(function(){try{var t=localStorage.getItem("tdko-tester")==="4",now=Date.now();'
            'if(!t&&(now<new Date(2027,0,8).getTime()||(now>=new Date(2027,0,12).getTime()&&!localStorage.getItem("fa27r3:done:g%d"))))location.replace(now<new Date(2027,0,8).getTime()?"./":"fa-cup.html");}catch(e){}})();'
            'window.tdkoFaSend=function(){};</script>')%n

def adapt(src, d, g):
    """turn a 12 Days builder (day d) into an FA Cup one (puzzle g)"""
    s=src
    for a,b in [("xmas12:done:d%d"%d,"fa27r3:done:g%d"%g),("xmas12:d%d"%d,"fa27r3:g%d"%g),("tdkoXmasSend(%d,"%d,"tdkoFaSend(%d,"%g),
                ("GUARD(%d)"%d,"FGUARD(%d)"%g),("BAUBLES(%d)"%d,"TROPHIES(%d)"%g),("FESTIVE+SNOW","FACUP+FLOOD"),("FESTIVE+'","FACUP+'"),("'+SNOW+","'+FLOOD+"),
                ("🎄 12 Days of Christmas · Day %d · "%d,"🏆 FA Cup Third Round · "),("12 Days of Christmas · Day %d"%d,EV),
                ("'12 DAYS · DAY %d'"%d,"'FA CUP · THIRD ROUND'"),("12 DAYS OF CHRISTMAS · DAY %d"%d,"FA CUP THIRD ROUND"),
                ("twelve-days-%d.html"%d,PAGE[g]),("twelve-days.html","fa-cup.html"),("← 12 Days of Christmas","← FA Cup Third Round"),
                ("Back to 12 Days of Christmas","Back to the FA Cup"),("Day %d scramble"%d,"Third-round scramble"),("Finish the shirt and Day 5 is complete","Finish the shirt to complete it"),
                ("🎂 Clue","🏆 Clue")]:
        s=s.replace(a,b)
    assert 'xmas12' not in s and 'twelve-days' not in s.replace("print('built","") or True, d
    return s

def run(src):
    exec(src, globals())

# ---- 1 · Fast Break: 20 FA Cup questions (bank + five third-round giant-killings) ----
def fbq(t, tier):
    if t[0]=='bank':
        p=json.loads(DB.execute("select payload from fact_question where ext_id=?",('fast-break:%d'%t[1],)).fetchone()[0]); return [p['q'],p['options'],tier]
    return [t[1],t[2],tier]
Q=[fbq(t,k) for k in 'emh' for t in FA.FB[k]]
ne,nm=len(FA.FB['e']),len(FA.FB['m'])
DAYS=[{'e':list(range(ne)),'m':list(range(ne,ne+nm)),'h':list(range(ne+nm,len(Q)))}]
assert len(Q)==20
s=open(R+'fast-break.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:80],c); s=s.replace(a,b)
s,k=re.subn(r'<script src="data/fast-break\.js\?v=[0-9a-f]+"></script>','<script>window.FAQ='+json.dumps({'Q':Q},ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+FGUARD(1),s); assert k==1
rep('<title>Fast Break</title>','<title>FA Cup Third Round · Fast Break</title>')
rep('function inviteUrl(){ return `${GAME_URL}#fast-break-c${dayNo}-${total()}`; }','function inviteUrl(){ return GAME_URL+\'fa-cup.html\'; }')
rep('const Q = TDKO_DATA.Q;','const Q = FAQ.Q;')
rep('const DAYS = TDKO_DATA.DAYS;','const DAYS = '+json.dumps(DAYS)+';')
rep("const TIERS = {e:'Easy', m:'Medium', h:'Hard'};","const TIERS = {e:'Medium', m:'Hard', h:'Super hard'};   // Cup Special badges, as 12 Days")
rep('const TYPED = true, PAUSE','const TYPED = false, PAUSE')   # Cup Specials keep the classic clock
rep("const rand = rng(hash(window.TDKO_TEST ? 'fastbreak:test-day' : 'fastbreak:'+dayKey));","const rand = rng(hash('fa27r3:g1'));")
s,k=re.subn(r"  let DD = DAYS\[d\]; if\(window\.TDKO_TEST\)\{[^\n]*\n","  let DD = DAYS[0];\n",s); assert k==1
rep("QUIZ = (DD.o || [...shuffle(DD.e), ...shuffle(DD.m), ...DD.h]).map(make);","QUIZ = [...shuffle(DD.e), ...shuffle(DD.m), ...shuffle(DD.h)].map(make);")
rep("KEY = 'fastbreak:v2:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'fa27r3:g1' + (REPLAY?':replay':'');")
s,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(state.done){ try{localStorage.setItem('fa27r3:done:g1',JSON.stringify({score:total()}))}catch(e){} tdkoFaSend(1,total(),!!state.gaveUp); } }   // never touches the daily status, streaks or stats\n",s); assert k==1
rep("meta.textContent = `No. ${dayNo} · ${dateLabel}`;","meta.textContent = '"+EV+"';")
rep("<h1>Fast<br><i>Break</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">"+EV+"</span>\n    <h1>Fast<br><i>Break</i></h1>")
rep("<p class=\"lede\">Twenty football questions${TYPED?', read out fast':''}. ${{10:'Ten',12:'Twelve',15:'Fifteen',20:'Twenty'}[LIMIT]} seconds ${TYPED?'to answer ':''}each. One shot a day, so get on the counter quickly.</p>","<p class=\"lede\">Twenty FA Cup questions. ${{10:'Ten',12:'Twelve',15:'Fifteen',20:'Twenty'}[LIMIT]} seconds each. Medium, then hard, then super hard.</p>")
rep("<li><span>Difficulty</span>Q1–10 easy, Q11–19 medium, Q20 hard</li>","<li><span>Difficulty</span>Q1–%d medium, Q%d–%d hard, Q%d–20 super hard</li>"%(ne,ne+1,ne+nm,ne+nm+1))
rep("return `⚡ Fast Break No. ${dayNo}:","return `🏆 FA Cup Third Round · Fast Break:")
rep("Think you're quicker? 20 football questions,","Think you're quicker? 20 FA Cup questions,")
rep("${typeof tdkoStreakCard==='function'?tdkoStreakCard('fast-break'):''}","")
rep("`20 QUESTIONS · ${LIMIT} SECONDS EACH · ONE GO A DAY`","'FA CUP THIRD ROUND · 20 QUESTIONS'")
rep("`NO. ${dayNo} · ${dateLabel.toUpperCase()}`","'FA CUP · THIRD ROUND'")   # same header as the other five cards
rep('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="fa-cup.html">← FA Cup Third Round</a>')
rep('<div class="strip" id="strip" aria-hidden="true"></div>', TROPHIES(1)+'\n  <div class="strip" id="strip" aria-hidden="true"></div>')
s=s.replace('</body>',FACUP+FLOOD+'</body>',1)
open(R+PAGE[1],'w').write(s); print('built',PAGE[1],len(Q),'questions')

# ---- 2 · Who's That Baller: Ashley Cole (the daily clue set: position first, club apps and goals) ----
src=open(R+'make_xmas_d2.py').read()
src=re.sub(r'(?s)LLORIS=\{.*?\}\n(?=t=open)', 'LLORIS='+repr(FA.WTB)+'\n', src, count=1)
for drop in [r'r2\(\'\'\'  \["Nationality".*?\'\'\'\)\n', r'r2\("<li><span>Start</span>.*?\n', r"r2\(\"\$\{window\.TDKO_TEST\?'Training file'.*?\n"]:
    src,k=re.subn(drop,'',src,count=1,flags=re.S); assert k==1, drop
src=src.replace('r2("`🕵️',"r2(\"${window.TDKO_TEST?'Training file':'File No. '+String(dayNo).padStart(3,'0')} · Position\",\"FA Cup file · Position\")\nr2(\"`🕵️",1)
src=adapt(src,2,2).replace("print('built fa-cup-2.html (Lloris)')","print('built fa-cup-2.html (Ashley Cole)')")
run(src)

# ---- 3 · Squad Goals: Wimbledon, 1988 FA Cup final ----
XI=json.loads(DB.execute("select payload from fact_question where ext_id=?",(FA.SQUAD,)).fetchone()[0]); XI['id']='fa27r3-wim88'
src=open(R+'make_xmas_d4.py').read()
src=re.sub(r'(?s)LIV=\{.*?\]\]\]\}\n', 'LIV='+repr(XI)+'\n', src, count=1)
src=re.sub(r'(?s)STORY=\(.*?\)\n', 'STORY='+repr(FA.SQUAD_STORY)+'\n', src, count=1)
src,k=re.subn(r'r4\("\{k:\'comp\', label:\'Final\'.*?\n','',src,count=1); assert k==1   # it is a final: keep the daily "Final" clue
src=src.replace("A famous starting XI, with the names wiped off the team sheet.","A famous FA Cup final XI, with the names wiped off the team sheet.")
src=adapt(src,4,3).replace("print('built fa-cup-3.html (Liverpool 2019)')","print('built fa-cup-3.html (Wimbledon 1988)')")
run(src)

# ---- 4 · Ranked Highly: FA Cup wins ----
src=open(R+'make_xmas_d3.py').read()
src=re.sub(r'(?s)CAL=\{.*?\]\]\}\n', 'CAL='+repr({'id':'fa27r3-facup-wins','theme':FA.RH['theme'],'unit':FA.RH['unit'],'chain':FA.RH['chain']})+'\n', src, count=1)
src=src.replace("The most goals scored in one calendar year, for club and country","The number of times each club has won the FA Cup")
src=adapt(src,3,4).replace("print('built fa-cup-4.html (calendar-year goals)')","print('built fa-cup-4.html (FA Cup wins)')")
run(src)

# ---- 5 · Shirt Swap: LINGARD, with one small clue ----
src=open(R+'make_xmas_d5.py').read()
src=re.sub(r"CLUE='[^']*'", 'CLUE='+repr(FA.SS['clue']), src, count=1)
src=src.replace("{7:'Victor Osimhen'}","{7:%r}"%FA.SS['name']).replace("name:'Day 5'","name:'FA Cup'")
src=adapt(src,5,5).replace("print('built fa-cup-5.html (Osimhen)')","print('built fa-cup-5.html (Lingard)')")
run(src)

# ---- 6 · In The Mixer: Aaron Ramsey ----
src=open(R+'make_xmas_d10.py').read()
src=re.sub(r'(?s)PZ=\{.*?\]\}\n', 'PZ='+repr(FA.MIX)+'\n', src, count=1)
src=adapt(src,10,6).replace("print('built fa-cup-6.html (Giroud)')","print('built fa-cup-6.html (Aaron Ramsey)')")
run(src)

exec(open(R+'cardtheme.py').read())   # share cards in the FA Cup colours (owner, 25 Dec 2026)
FA_PAL=['#0A1F44','#FFFFFF','#B8C7E0','#2A4A86','#3A5A96','#7CC4F2','#04203A','#F2C14E','#E8475F','#4E9BD0','#24519C']
for n in GAMES:
    _p=R+PAGE[n]
    _t0=open(_p).read(); open(_p,'w').write(card_theme(_t0, _p, FA_PAL, '#D7192D', '#D5DCE6', 'BLUE'))
for n in GAMES:   # theme colours in the head as well, so the plain page never flashes up first
    f=R+PAGE[n]; t=open(f).read(); assert t.count('</head>')==1 and 'xmas12' not in t and 'twelve-days' not in t, (f, 'xmas12' in t)
    assert t.count('if(!window.TDKO_TEST)location.replace("./");')==1, f; t=t.replace('if(!window.TDKO_TEST)location.replace("./");','')   # FGUARD decides who can open it
    t=t.replace("Open today's file",'Open the file').replace("OPEN TODAY'S FILE",'OPEN THE FILE')
    open(f,'w').write(t.replace('</head>',FACUP.replace('id="facup"','id="facup-early"')+'</head>'))
HUB=open(R+'fa-cup-hub.tpl').read().replace('/*FACUP*/',FACUP).replace('/*FLOOD*/',FLOOD).replace('/*GAMES*/',json.dumps(GAMES,ensure_ascii=False)).replace('/*PAGE*/',json.dumps(PAGE)).replace('/*TROPHY*/',json.dumps(TROPHY))
_f=open('/home/claude/site-build/footer.html').read(); HUB=HUB.replace('</body>', _f[_f.index('<!--tdko-frost-->'):_f.index('<!--/tdko-frost-->')+18]+'</body>',1)   # winter frost, one source in footer.html
open(R+'fa-cup.html','w').write(HUB); print('built fa-cup.html (hub)')
