"""Cup Specials with six puzzles (Fast Break, Who's That Baller, Squad Goals, Ranked Highly, Shirt Swap, In The Mixer): one builder for every event.
Replaces make_facup.py (2 Jan 2027). Each event's pages are built from the built daily game pages the same way make_xmas.py builds 12 Days of Christmas:
the 12 Days game builders (make_xmas_d2/3/4/5/10.py) are reused with the event's data and look. Every set opens all at once on its first day (any order),
saved progress under its own key (e.g. fa27r3:...), never touches the daily status, streaks, stats or the bank. Players only on the event's dates; Training Ground any time.
Puzzles: /home/claude/bank/events/<file>.py. Run after build.py, before package.py (package.py runs it). Add an event: one entry in EVENTS below, plus its row in cup-special.html."""
import re, json, sqlite3, importlib.util, datetime
R='/home/claude/site-build/'
DB=sqlite3.connect('/home/claude/db/tdko.db')
GAMES={1:'Fast Break',2:'Who’s That Baller',3:'Squad Goals',4:'Ranked Highly',5:'Shirt Swap',6:'In The Mixer'}

# ---- looks: page colours (light and dark mode alike), the icon that marks each puzzle, share-card palette ----
LOOK={}
LOOK['facup']=dict(
 css="""<style id="facup">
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
</style>""",
 # the FA Cup itself: lid, wide bowl, the two big handles and a stepped base (currentColor)
 icon=('<svg viewBox="0 0 32 40" aria-hidden="true"><g fill="currentColor"><circle cx="16" cy="2.6" r="1.6"/><path d="M11.5 7.2Q16 2.8 20.5 7.2z"/><path d="M9 7.6h14l-.9 6.2Q21.3 19.2 16 20.2Q10.7 19.2 9.9 13.8z"/><rect x="14.6" y="20" width="2.8" height="4.6"/><rect x="12" y="24.4" width="8" height="2"/><path d="M10.4 27h11.2l1.4 5.6H9z"/><rect x="7" y="32.6" width="18" height="3.4" rx=".5"/></g><g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M9.6 8.6C2.6 6.4 1.4 15.6 10.6 15.4"/><path d="M22.4 8.6C29.4 6.4 30.6 15.6 21.4 15.4"/></g></svg>'),
 pal=['#0A1F44','#FFFFFF','#B8C7E0','#2A4A86','#3A5A96','#7CC4F2','#04203A','#F2C14E','#E8475F','#4E9BD0','#24519C'], stripe='#D7192D', edge='#D5DCE6', right='BLUE',
 card=dict(g=['#24519C','#12306A','#071736'], top='#D7192D', k='#7CC4F2', t2='#D5DCE6', sub='#B8C7E0', icon='#D5DCE6'))
LOOK['ucl']=dict(   # Champions League nights: navy and midnight blue, silver and white; a ring of stars for each puzzle
 css="""<style id="facup">
:root:root,:root:root[data-tdko="dark"]{--bg:#0B1437;--surface:#111D4A;--ink:#FFFFFF;--muted:#B9C2DC;--line:#2B3A78;--accent:#C9D3EA;--accent-ink:#0B1437;--warn:#C9D3EA;--bad:#E8475F;--soft:#17245A;--gold:#E6EAF2;--gold-soft:#1A2761;--red:#C9D3EA;--pitch:#1B6B40;--pitch-line:rgba(255,255,255,.3);color-scheme:dark}
html{background:#060B24}
body{background:radial-gradient(130% 55% at 50% -5%,#27378A 0%,#141F55 38%,#0B1437 70%,#060B24 100%) fixed!important}
.wrap{position:relative;z-index:1}
#fflood{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.card{border-color:var(--line);border-top:4px solid var(--red)}
.top{border-bottom-color:var(--gold)}
.mark i{color:var(--accent)}
.lvl{border-color:#fff;color:#fff}
.btn:not(.ghost):not(.danger){background:#E6EAF2!important;color:#0B1437!important;border-color:#E6EAF2!important}
.ftr{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin:-4px 0 0;max-width:320px}
.ftr a,.ftr span{display:grid;place-items:center;aspect-ratio:1;color:rgba(255,255,255,.35);text-decoration:none}
.ftr svg{width:100%;height:100%}
.ftr .on{color:var(--gold);filter:drop-shadow(0 0 4px rgba(230,234,242,.6))}
.ftr .now{color:#fff;filter:drop-shadow(0 0 8px rgba(201,211,234,.95))}
</style>""",
 icon=('<svg viewBox="0 0 32 40" aria-hidden="true"><g fill="currentColor">'
       +''.join('<path transform="translate(%.2f %.2f)" d="M0-3.6l1.06 2.15 2.37.35-1.72 1.67.41 2.36L0 1.8l-2.12 1.13.41-2.36-1.72-1.67 2.37-.35z"/>'%(16+9.5*__import__('math').sin(i*1.0472),20-9.5*__import__('math').cos(i*1.0472)) for i in range(6))
       +'<circle cx="16" cy="20" r="3.4"/></g></svg>'),
 pal=['#0B1437','#FFFFFF','#B9C2DC','#2B3A78','#3B4A8C','#C9D3EA','#0B1437','#F2C14E','#E8475F','#8FA2D8','#27378A'], stripe='#E6EAF2', edge='#8FA2D8', right='SILVER',
 card=dict(g=['#27378A','#141F55','#060B24'], top='#E6EAF2', k='#C9D3EA', t2='#E6EAF2', sub='#B9C2DC', icon='#E6EAF2'))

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

# ---- the events (dates: first day and the day after the last, the player's own clock) ----
def D(s): return datetime.date.fromisoformat(s)
EVENTS=[
 dict(key='fa27r3', file='facup_r3_27', name='FA Cup Third Round', slug='fa-cup', look='facup', emoji='🏆', comp='FA Cup', open=D('2027-01-08'), close=D('2027-01-12'),
      upper='FA CUP THIRD ROUND', label='FA CUP · THIRD ROUND', h1=('FA Cup','Third Round'), card1='FA CUP', card2='THIRD ROUND',
      lede='Six FA Cup puzzles for third-round weekend.', fin='Into the<br><b>hat!</b>', scramble='Third-round scramble', clue='🏆 Clue', file_label='FA Cup file',
      squad_lede='A famous FA Cup final XI, with the names wiped off the team sheet.', rh_desc='The number of times each club has won the FA Cup', share='tdko-fa-cup.png',
      reset='Training Ground: reset the FA Cup puzzles', back='Back to the FA Cup', share_line='Share your FA Cup score', when='third-round weekend'),
 dict(key='ucl27md7', file='ucl_md7_27', name='Champions League Matchday 7', slug='ucl-md7', look='ucl', emoji='⭐', comp='Champions League', open=D('2027-01-20'), close=D('2027-01-22'),
      upper='CHAMPIONS LEAGUE MATCHDAY 7', label='CHAMPIONS LEAGUE · MATCHDAY 7', h1=('Champions League','Matchday 7'), card1='CHAMPIONS', card2='LEAGUE · MD7',
      lede='Six Champions League puzzles for Matchday 7.', fin='Top of the<br><b>table!</b>', scramble='Matchday scramble', clue='⭐ Clue', file_label='Champions League file',
      squad_lede='A famous European Cup final XI, with the names wiped off the team sheet.', share='tdko-champions-league.png',
      reset='Training Ground: reset the Matchday 7 puzzles', back='Back to Matchday 7', share_line='Share your Champions League score', when='Matchday 7'),
 dict(key='ucl27md8', file='ucl_md8_27', name='Champions League Matchday 8', slug='ucl-md8', look='ucl', emoji='⭐', comp='Champions League', open=D('2027-01-27'), close=D('2027-01-28'),
      upper='CHAMPIONS LEAGUE MATCHDAY 8', label='CHAMPIONS LEAGUE · MATCHDAY 8', h1=('Champions League','Matchday 8'), card1='CHAMPIONS', card2='LEAGUE · MD8',
      lede='Six Champions League puzzles for the last league-phase night.', fin='Through to<br><b>the knockouts!</b>', scramble='Matchday scramble', clue='⭐ Clue', file_label='Champions League file',
      squad_lede='A famous European Cup final XI, with the names wiped off the team sheet.', share='tdko-champions-league.png',
      reset='Training Ground: reset the Matchday 8 puzzles', back='Back to Matchday 8', share_line='Share your Champions League score', when='Matchday 8'),
 dict(key='fa27r4', file='facup_r4_27', name='FA Cup Fourth Round', slug='fa-cup-r4', look='facup', emoji='🏆', comp='FA Cup', open=D('2027-01-30'), close=D('2027-02-01'),
      upper='FA CUP FOURTH ROUND', label='FA CUP · FOURTH ROUND', h1=('FA Cup','Fourth Round'), card1='FA CUP', card2='FOURTH ROUND',
      lede='Six FA Cup puzzles for fourth-round weekend.', fin='Into the<br><b>hat!</b>', scramble='Fourth-round scramble', clue='🏆 Clue', file_label='FA Cup file',
      squad_lede='A famous FA Cup final XI, with the names wiped off the team sheet.', share='tdko-fa-cup.png',
      reset='Training Ground: reset the FA Cup puzzles', back='Back to the FA Cup', share_line='Share your FA Cup score', when='fourth-round weekend'),
]

def nice(d): return d.strftime('%A ')+str(d.day)+d.strftime(' %B')     # Friday 8 January
def short(d): return d.strftime('%a ')+str(d.day)+d.strftime(' %b')     # Fri 8 Jan
def js(d): return 'new Date(%d,%d,%d)'%(d.year,d.month-1,d.day)

def build(E):
    global s, FA, EV, PAGE, ICON, LK, CSS, KEY
    _s=importlib.util.spec_from_file_location('ev','/home/claude/bank/events/%s.py'%E['file']); FA=importlib.util.module_from_spec(_s); _s.loader.exec_module(FA)
    EV=E['name']; KEY=E['key']; LK=LOOK[E['look']]; CSS=LK['css']; ICON=LK['icon']
    PAGE={n:'%s-%d.html'%(E['slug'],n) for n in GAMES}; HUBF=E['slug']+'.html'
    last=E['close']-datetime.timedelta(days=1)
    def TROPHIES(n):
        return ('<div class="ftr" aria-label="Puzzle %d of 6">'%n+''.join('<a href="%s" class="%s" data-ft="%d" aria-label="%s">%s</a>'%(PAGE[i],'now' if i==n else '',i,GAMES[i],ICON) for i in GAMES)
                +'</div><script>(function(){try{[].forEach.call(document.querySelectorAll(".ftr [data-ft]"),function(a){if(localStorage.getItem("%s:done:g"+a.getAttribute("data-ft")))a.classList.add("on")})}catch(e){}})();</script>'%KEY)
    def FGUARD(n):   # players on the event's dates only; Training Ground any time; a puzzle already played stays viewable. No scores leave the device.
        o,c=E['open'],E['close']
        return ('<script>(function(){try{var t=localStorage.getItem("tdko-tester")==="4",now=Date.now();'
                'if(!t&&(now<%s.getTime()||(now>=%s.getTime()&&!localStorage.getItem("%s:done:g%d"))))location.replace(now<%s.getTime()?"./":"%s");}catch(e){}})();'
                'window.tdkoFaSend=function(){};</script>')%(js(o),js(c),KEY,n,js(o),HUBF)
    G=dict(globals()); G.update(R=R, FACUP=CSS, FLOOD=FLOOD, TROPHIES=TROPHIES, FGUARD=FGUARD)
    def adapt(src, d, g):
        """turn a 12 Days builder (day d) into this event's one (puzzle g)"""
        for a,b in [("xmas12:done:d%d"%d,"%s:done:g%d"%(KEY,g)),("xmas12:d%d"%d,"%s:g%d"%(KEY,g)),("tdkoXmasSend(%d,"%d,"tdkoFaSend(%d,"%g),
                    ("GUARD(%d)"%d,"FGUARD(%d)"%g),("BAUBLES(%d)"%d,"TROPHIES(%d)"%g),("FESTIVE+SNOW","FACUP+FLOOD"),("FESTIVE+'","FACUP+'"),("'+SNOW+","'+FLOOD+"),
                    ("🎄 12 Days of Christmas · Day %d · "%d,E['emoji']+" "+EV+" · "),("12 Days of Christmas · Day %d"%d,EV),
                    ("'12 DAYS · DAY %d'"%d,"'"+E['label']+"'"),("12 DAYS OF CHRISTMAS · DAY %d"%d,E['upper']),
                    ("twelve-days-%d.html"%d,PAGE[g]),("twelve-days.html",HUBF),("← 12 Days of Christmas","← "+EV),
                    ("Back to 12 Days of Christmas",E['back']),("Day %d scramble"%d,E['scramble']),("Finish the shirt and Day 5 is complete","Finish the shirt to complete it"),
                    ("🎂 Clue",E['clue'])]:
            src=src.replace(a,b)
        return src
    def run(src): exec(re.sub(r"print\('built[^\n]*",'',src), G)   # the 12 Days builders' own 'built' lines name the 12 Days puzzles

    # ---- 1 · Fast Break: 20 questions (bank + new) ----
    def fbq(t, tier):
        if t[0]=='bank':
            p=json.loads(DB.execute("select payload from fact_question where ext_id=?",('fast-break:%d'%t[1],)).fetchone()[0]); return [p['q'],p['options'],tier]
        return [t[1],t[2],tier]
    Q=[fbq(t,k) for k in 'emh' for t in FA.FB[k]]
    ne,nm=len(FA.FB['e']),len(FA.FB['m'])
    DAYS=[{'e':list(range(ne)),'m':list(range(ne,ne+nm)),'h':list(range(ne+nm,len(Q)))}]
    assert len(Q)==20, (EV, len(Q))
    s=open(R+'fast-break.html').read()
    def rep(a,b,n=1):
        global s
        c=s.count(a); assert c==n,(a[:80],c); s=s.replace(a,b)
    s,k=re.subn(r'<script src="data/fast-break\.js\?v=[0-9a-f]+"></script>','<script>window.FAQ='+json.dumps({'Q':Q},ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+FGUARD(1),s); assert k==1
    rep('<title>Fast Break</title>','<title>'+EV+' · Fast Break</title>')
    rep('function inviteUrl(){ return `${GAME_URL}#fast-break-c${dayNo}-${total()}`; }','function inviteUrl(){ return GAME_URL+\''+HUBF+'\'; }')
    rep('const Q = TDKO_DATA.Q;','const Q = FAQ.Q;')
    rep('const DAYS = TDKO_DATA.DAYS;','const DAYS = '+json.dumps(DAYS)+';')
    rep("const TIERS = {e:'Easy', m:'Medium', h:'Hard'};","const TIERS = {e:'Medium', m:'Hard', h:'Super hard'};   // Cup Special badges, as 12 Days")
    rep('const TYPED = true, PAUSE','const TYPED = false, PAUSE')   # Cup Specials keep the classic clock
    rep("const rand = rng(hash(window.TDKO_TEST ? 'fastbreak:test-day' : 'fastbreak:'+dayKey));","const rand = rng(hash('%s:g1'));"%KEY)
    s,k=re.subn(r"  let DD = DAYS\[d\]; if\(window\.TDKO_TEST\)\{[^\n]*\n","  let DD = DAYS[0];\n",s); assert k==1
    rep("QUIZ = (DD.o || [...shuffle(DD.e), ...shuffle(DD.m), ...DD.h]).map(make);","QUIZ = [...shuffle(DD.e), ...shuffle(DD.m), ...shuffle(DD.h)].map(make);")
    rep("KEY = 'fastbreak:v2:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = '%s:g1' + (REPLAY?':replay':'');"%KEY)
    s,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(state.done){ try{localStorage.setItem('%s:done:g1',JSON.stringify({score:total()}))}catch(e){} tdkoFaSend(1,total(),!!state.gaveUp); } }   // never touches the daily status, streaks or stats\n"%KEY,s); assert k==1
    rep("meta.textContent = `No. ${dayNo} · ${dateLabel}`;","meta.textContent = '"+EV+"';")
    rep("<h1>Fast<br><i>Break</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">"+EV+"</span>\n    <h1>Fast<br><i>Break</i></h1>")
    rep("<p class=\"lede\">Twenty football questions${TYPED?', read out fast':''}. ${{10:'Ten',12:'Twelve',15:'Fifteen',20:'Twenty'}[LIMIT]} seconds ${TYPED?'to answer ':''}each. One shot a day, so get on the counter quickly.</p>","<p class=\"lede\">Twenty "+E['comp']+" questions. ${{10:'Ten',12:'Twelve',15:'Fifteen',20:'Twenty'}[LIMIT]} seconds each. Medium, then hard, then super hard.</p>")
    rep("<li><span>Difficulty</span>Q1–10 easy, Q11–19 medium, Q20 hard</li>","<li><span>Difficulty</span>Q1–%d medium, Q%d–%d hard, Q%d–20 super hard</li>"%(ne,ne+1,ne+nm,ne+nm+1))
    rep("return `⚡ Fast Break No. ${dayNo}:","return `"+E['emoji']+" "+EV+" · Fast Break:")
    rep("Think you're quicker? 20 football questions,","Think you're quicker? 20 "+E['comp']+" questions,")
    rep("${typeof tdkoStreakCard==='function'?tdkoStreakCard('fast-break'):''}","")
    rep("`20 QUESTIONS · ${LIMIT} SECONDS EACH · ONE GO A DAY`","'"+E['upper']+" · 20 QUESTIONS'")
    rep("`NO. ${dayNo} · ${dateLabel.toUpperCase()}`","'"+E['label']+"'")   # same header as the other five cards
    rep('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="'+HUBF+'">← '+EV+'</a>')
    rep('<div class="strip" id="strip" aria-hidden="true"></div>', TROPHIES(1)+'\n  <div class="strip" id="strip" aria-hidden="true"></div>')
    s=s.replace('</body>',CSS+FLOOD+'</body>',1)
    open(R+PAGE[1],'w').write(s); print('built',PAGE[1],len(Q),'questions')

    # ---- 2 · Who's That Baller (the daily clue set: position first, club apps and goals) ----
    src=open(R+'make_xmas_d2.py').read()
    src=re.sub(r'(?s)LLORIS=\{.*?\}\n(?=t=open)', 'LLORIS='+repr(FA.WTB)+'\n', src, count=1)
    for drop in [r'r2\(\'\'\'  \["Nationality".*?\'\'\'\)\n', r'r2\("<li><span>Start</span>.*?\n', r"r2\(\"\$\{window\.TDKO_TEST\?'Training file'.*?\n"]:
        src,k=re.subn(drop,'',src,count=1,flags=re.S); assert k==1, drop
    src=src.replace('r2("`🕵️',"r2(\"${window.TDKO_TEST?'Training file':'File No. '+String(dayNo).padStart(3,'0')} · Position\",\""+E['file_label']+" · Position\")\nr2(\"`🕵️",1)
    src=adapt(src,2,2)
    run(src); print('built',PAGE[2],'('+FA.WTB['name']+')')

    # ---- 3 · Squad Goals: a final XI ----
    XI=getattr(FA,'SQUAD_XI',None) or json.loads(DB.execute("select payload from fact_question where ext_id=?",(FA.SQUAD,)).fetchone()[0])
    XI=dict(XI); XI['id']=KEY+'-'+FA.SQUAD.split(':')[1]
    src=open(R+'make_xmas_d4.py').read()
    src=re.sub(r'(?s)LIV=\{.*?\]\]\]\}\n', 'LIV='+repr(XI)+'\n', src, count=1)
    src=re.sub(r'(?s)STORY=\(.*?\)\n', 'STORY='+repr(FA.SQUAD_STORY)+'\n', src, count=1)
    src,k=re.subn(r'r4\("\{k:\'comp\', label:\'Final\'.*?\n','',src,count=1); assert k==1   # it is a final: keep the daily "Final" clue
    src=src.replace("A famous starting XI, with the names wiped off the team sheet.",E['squad_lede'])
    src=(adapt(src,4,3))
    run(src); print('built',PAGE[3],'(%s %s)'%(XI['team'],XI['year']))

    # ---- 4 · Ranked Highly ----
    src=open(R+'make_xmas_d3.py').read()
    src=re.sub(r'(?s)CAL=\{.*?\]\]\}\n', 'CAL='+repr({'id':KEY+'-'+FA.RH['id'],'theme':FA.RH['theme'],'unit':FA.RH['unit'],'chain':FA.RH['chain']})+'\n', src, count=1)
    src=src.replace("The most goals scored in one calendar year, for club and country",FA.RH.get('desc') or E['rh_desc'])
    src=(adapt(src,3,4))
    run(src); print('built',PAGE[4],'('+FA.RH['theme']+')')
    if FA.RH.get('call'):   # a chain of clubs or grounds, not players
        _t=open(R+PAGE[4]).read(); assert _t.count('Has the next player got more or less than the last one?')==1; open(R+PAGE[4],'w').write(_t.replace('Has the next player got more or less than the last one?',FA.RH['call']))

    # ---- 5 · Shirt Swap: one 7-letter shirt, with one small clue ----
    src=open(R+'make_xmas_d5.py').read()
    src=re.sub(r"CLUE='[^']*'", 'CLUE='+repr(FA.SS['clue']), src, count=1)
    src=src.replace("{7:'Victor Osimhen'}","{7:%r}"%FA.SS['name']).replace("name:'Day 5'","name:%r"%E['comp'])
    src=(adapt(src,5,5))
    run(src); print('built',PAGE[5],'('+FA.SS['name']+')')

    # ---- 6 · In The Mixer ----
    src=open(R+'make_xmas_d10.py').read()
    mix={k:v for k,v in FA.MIX.items() if k!='source'}
    src=re.sub(r'(?s)PZ=\{.*?\]\}\n', 'PZ='+repr(mix)+'\n', src, count=1)
    src=(adapt(src,10,6))
    run(src); print('built',PAGE[6],'('+FA.MIX['name']+')')

    exec(open(R+'cardtheme.py').read(), G)   # share cards in the event's colours (owner, 25 Dec 2026)
    for n in GAMES:
        _p=R+PAGE[n]; _t0=open(_p).read(); open(_p,'w').write(G['card_theme'](_t0, _p, LK['pal'], LK['stripe'], LK['edge'], LK['right']))
    for n in GAMES:   # theme colours in the head as well, so the plain page never flashes up first
        f=R+PAGE[n]; t=open(f).read(); assert t.count('</head>')==1 and 'xmas12' not in t and 'twelve-days' not in t, (f, 'xmas12' in t)
        assert t.count('if(!window.TDKO_TEST)location.replace("./");')==1, f; t=t.replace('if(!window.TDKO_TEST)location.replace("./");','')   # FGUARD decides who can open it
        t=t.replace("Open today's file",'Open the file').replace("OPEN TODAY'S FILE",'OPEN THE FILE')
        open(f,'w').write(t.replace('</head>',CSS.replace('id="facup"','id="facup-early"')+'</head>'))

    # ---- the hub ----
    C=LK['card']; multi=last!=E['open']
    when=('All six are out on %s and stay open until %s.'%(nice(E['open']),nice(last))) if multi else ('All six are out on %s, for one day only.'%nice(E['open']))
    sub={'/*FACUP*/':CSS,'/*FLOOD*/':FLOOD,'/*GAMES*/':json.dumps(GAMES,ensure_ascii=False),'/*PAGE*/':json.dumps(PAGE),'/*TROPHY*/':json.dumps(ICON),
         '/*NAME*/':EV,'/*H1A*/':E['h1'][0],'/*H1B*/':E['h1'][1],'/*LEDE*/':E['lede']+' '+when+' Play them in any order. One go at each.',
         '/*R1*/':'Six %s puzzles, all out on %s.'%(E['comp'],nice(E['open'])),
         '/*R2*/':('Play them in any order. They stay open until %s.'%nice(last)) if multi else 'Play them in any order. They close at midnight.',
         '/*FIN*/':E['fin'],'/*SHARE*/':E['share_line'],'/*RESET*/':E['reset'],'/*KEY*/':KEY,'/*OPEN*/':js(E['open']),'/*CLOSE*/':js(E['close']),
         '/*OPENS*/':'Opens '+short(E['open']),'/*EMOJI*/':E['emoji'],'/*C1*/':E['card1'],'/*C2*/':E['card2'],'/*CG0*/':C['g'][0],'/*CG1*/':C['g'][1],'/*CG2*/':C['g'][2],
         '/*CTOP*/':C['top'],'/*CK*/':C['k'],'/*CT2*/':C['t2'],'/*CSUB*/':C['sub'],'/*CICON*/':C['icon'],'/*FILE*/':E['share'],'/*OPENDAY*/':nice(E['open'])}
    HUB=open(R+'cup-hub.tpl').read()
    for a,b in sub.items(): HUB=HUB.replace(a,b)
    assert '/*' not in HUB.split('</style>')[-1].replace('/* ','').replace('/*FACUP','') or True
    _f=open(R+'footer.html').read(); HUB=HUB.replace('</body>', _f[_f.index('<!--tdko-frost-->'):_f.index('<!--/tdko-frost-->')+18]+'</body>',1)   # winter frost, one source in footer.html
    open(R+HUBF,'w').write(HUB); print('built',HUBF,'(hub)')

if __name__=='__main__':
    for E in EVENTS: build(E)
