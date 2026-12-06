# 12 Days of Christmas · Day 11 (4 Jan): Cup Run, Crystal Palace's 2025 FA Cup win (leads into the FA Cup Third Round Cup Special, 9–10 Jan). Run from make_xmas.py.
# Owner's choice 6 Dec 2026 (Wigan 2013 was the first pick, but it is daily Cup Run No. 33 on 18 Dec). Palace 2025 is not in the daily bank.
# Sources: https://www.wikiwand.com/en/articles/2025_FA_Cup_final ;
#   https://www.expressandstar.com/uk-sports/2025/05/14/the-eagles-have-landed-at-wembley-how-did-crystal-palace-reach-fa-cup-final
#   R3 Stockport 1–0 · R4 Doncaster 2–0 · R5 Millwall 3–1 · QF Fulham 3–0 · SF Aston Villa 3–0 · Final 1–0 Manchester City (Eze, 17 May 2025)
RUN={"id":"xmas-cry-facup-2025","answer":{"n":"Crystal Palace","code":"CRY","c":["#1B458F","#C4122E"],"a":["palace","crystal palace fc","cpfc","eagles"]},
 "comp":"FA Cup","year":"2025","final":"1–0","src":"Wikipedia: 2025 FA Cup final",
 "rounds":[{"r":"Third round","m":[{"t":{"n":"Stockport County","code":"STO","c":["#1C3F94","#FFFFFF"]},"s":"1–0"}]},
  {"r":"Fourth round","m":[{"t":{"n":"Doncaster Rovers","code":"DON","c":["#E30613","#FFFFFF"]},"s":"2–0"}]},
  {"r":"Fifth round","m":[{"t":{"n":"Millwall","code":"MIL","c":["#001D5E","#FFFFFF"]},"s":"3–1"}]},
  {"r":"Quarter-final","m":[{"t":{"n":"Fulham","code":"FUL","c":["#FFFFFF","#000000"]},"s":"3–0"}]},
  {"r":"Semi-final","m":[{"t":{"n":"Aston Villa","code":"AVL","c":["#670E36","#95BFE5"]},"s":"3–0"}]},
  {"r":"Final","m":[{"t":{"n":"Manchester City","code":"MCI","c":["#6CABDD","#FFFFFF"]}}]}]}
t=open(R+'cup-run.html').read()
def r11(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/cup-run\.js\?v=[0-9a-f]+"></script>','<script>window.XMASR='+json.dumps(RUN,ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(11),t); assert k==1
r11("<title>Cup Run</title>","<title>12 Days of Christmas · Day 11</title>")
r11("const RUNS = TDKO_DATA.RUNS;","const RUNS = [XMASR];")
r11("const R = window.TDKO_TEST ? TDKO_T : RUNS[(dayNo-1) % RUNS.length];","const R = XMASR;")
r11("KEY = 'cuprun:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d11' + (REPLAY?':replay':'');")
r11("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 11';")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d11',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(11,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r11("<h1>Cup <i>Run</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 11</span>\n    <h1>Cup <i>Run</i></h1>")
r11("🏆 Cup Run No. ${dayNo}:","🎄 12 Days of Christmas · Day 11 · Cup Run:",2)
r11("function inviteUrl(){ return `${GAME_URL}#cup-run-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r11("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 11',W-Pd,Pd+46);")
r11("${typeof tdkoStreakCard==='function'?tdkoStreakCard('cup-run'):''}","")
r11('<div class="next"><span class="eyebrow">Next run in</span><b id="cd">--:--:--</b></div>','<a class="btn ghost" href="twelve-days.html" style="text-align:center;text-decoration:none">Back to 12 Days of Christmas</a>')
r11('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(11)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-11.html','w').write(t); print('built twelve-days-11.html (Palace 2025)')
