# 12 Days of Christmas · Day 6 (30 Dec): Link Up Play, the January window (it opens on New Year's Day). Run from make_xmas.py.
# Chosen by the owner 5 Dec 2026 (the Swansea December-sackings managers chain is kept in make_xmas_d6_swansea_locker.py, not used).
# Sources (checked 5 Dec 2026):
#   Torres £50m to Chelsea, Carroll £35m and Suárez £22.7m to Liverpool, all deadline day Jan 2011:
#     https://www.skysports.com/football/news/11095/11009937/luis-suarez-fernando-torres-and-andy-carroll-was-2011-the-best-deadline-day-ever
#     British record broken twice that day: https://fourfourtwo.com/news/british-transfer-record-smashed-twice
#   Coutinho from Inter, 30 Jan 2013: https://www.si.com/soccer/2013/01/30/liverpool-coutinho-inter-milan
#   Van Dijk £75m, joined officially 1 Jan 2018; Coutinho to Barcelona that January:
#     https://www.skysports.com/football/news/11096/11228854/story-of-the-transfer-window-sanchez-and-mkhitaryan-swap-van-dijk-joins-liverpool
CH={"d":"e","start":{"p":["Fernando Torres","Forward","Spain",["torres","nando"]],"clubs":"Atlético Madrid, Liverpool, Chelsea, AC Milan"},
 "links":[
  {"p":["Andy Carroll","Forward","England",["carroll"]],"t":"jan","x":"Liverpool signed him for £35m on deadline day in January 2011, the night they sold the last player to Chelsea for £50m"},
  {"p":["Luis Suárez","Forward","Uruguay",["suarez","luis suarez"]],"t":"jan","x":"Signed by Liverpool from Ajax on that same deadline day"},
  {"p":["Philippe Coutinho","Midfielder","Brazil",["coutinho","phil coutinho"]],"t":"jan","x":"Joined him at Liverpool from Inter in January 2013"},
  {"p":["Virgil van Dijk","Defender","Netherlands",["van dijk","vvd","virgil"]],"t":"jan","x":"Joined Liverpool for £75m in January 2018, the same window the last player was sold to Barcelona"}]}
STORY6=("The January transfer window opens on New Year's Day. On deadline day in 2011, the British transfer record was broken twice: "
        "Chelsea paid £50m for Torres, and Liverpool spent £35m on Carroll and £22.7m on Suárez. "
        "Seven years later, van Dijk arrived for £75m as Coutinho left for Barcelona.")
t=open(R+'link-up-play.html').read()
def r6(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/link-up-play\.js\?v=[0-9a-f]+"></script>','<script>window.XMASL='+json.dumps(CH,ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(6),t); assert k==1
r6("<title>Link Up Play</title>","<title>12 Days of Christmas · Day 6</title>")
r6("const CHAINS = TDKO_DATA.CHAINS;","const CHAINS = [XMASL];")
r6("const C = window.TDKO_TEST ? TDKO_T : CHAINS[(dayNo-1) % CHAINS.length];","const C = XMASL;")
r6("KEY = 'passconnect:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d6' + (REPLAY?':replay':'');")
r6("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 6';")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d6',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(6,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r6("<h1>Link Up<br><i>Play</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 6</span>\n    <h1>Link Up<br><i>Play</i></h1>")
r6("Five footballers, each linked to the next. Name them in order and complete the passing move.","Five January signings, each linked to the next. Name them in order and complete the passing move.")
r6("const TYPES = {club:'Club teammates',","const TYPES = {jan:'January window', club:'Club teammates',")
r6("⚽ Link Up Play No. ${dayNo}:","🎄 12 Days of Christmas · Day 6 · Link Up Play:",3)
r6("Five footballers, each linked to the next. Can you complete today's chain?","Five January signings, each linked to the next. Can you complete the chain?")
r6("function inviteUrl(){ return `${GAME_URL}#link-up-play-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r6("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 6',W-Pd,Pd+46);")
r6("${typeof tdkoStreakCard==='function'?tdkoStreakCard('link-up-play'):''}","")
r6('<div class="next"><span class="eyebrow">Next chain in</span><b id="cd">--:--:--</b></div>','<a class="btn ghost" href="twelve-days.html" style="text-align:center;text-decoration:none">Back to 12 Days of Christmas</a>')
r6(":esc(p.clubs)}</small></div></li>`).join('')}</ol>",":esc(p.clubs)}</small></div></li>`).join('')}</ol>\n      <p class=\"xstory\" style=\"margin:12px 0 0;font-size:15px;line-height:1.5;color:var(--muted)\">"+STORY6+"</p>")
r6('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(6)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-6.html','w').write(t); print('built twelve-days-6.html (January window)')
