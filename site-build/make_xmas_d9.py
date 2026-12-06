# 12 Days of Christmas · Day 9 (2 Jan): Top Four, most Premier League goals on Boxing Day. Run from make_xmas.py. Owner's choice 6 Dec 2026.
# Source: Premier League record table, 26 Dec 2022: https://premierleague.com/news/2992505 (Kane 10, Fowler 9, Keane 8, Shearer 8, Henry 7)
#   also Dec 2019 top five (same four retired players' totals): https://premierleague.com/news/1545627
# Kane left for Bayern in 2023 and the other three have retired, so these totals are final. Keane (also 8) left out to avoid a tie.
Q={"id":"xmas-boxing-day-goals","q":"Premier League goals scored on Boxing Day","top":"Most","bottom":"Fewest",
 "items":[["Harry Kane","10 goals"],["Robbie Fowler","9 goals"],["Alan Shearer","8 goals"],["Thierry Henry","7 goals"]]}
t=open(R+'top-four.html').read()
def r9(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/top-four\.js\?v=[0-9a-f]+"></script>','<script>window.XMAST='+json.dumps(Q,ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(9),t); assert k==1
r9("<title>Top Four</title>","<title>12 Days of Christmas · Day 9</title>")
r9("const QUESTIONS = TDKO_DATA.QUESTIONS;","const QUESTIONS = [XMAST];")
r9("const P = window.TDKO_TEST ? TDKO_T : QUESTIONS[(dayNo-1) % QUESTIONS.length];","const P = XMAST;")
r9("rng(dayNo*104729+P.q.length)","rng(9*104729+P.q.length)")
r9("KEY = 'topfour:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d9' + (REPLAY?':replay':'');")
r9("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 9';")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d9',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(9,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r9("<h1>Top<br><i>Four</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 9</span>\n    <h1>Top<br><i>Four</i></h1>")
r9("📊 Top Four No. ${dayNo}:","🎄 12 Days of Christmas · Day 9 · Top Four:",3)
r9("function inviteUrl(){ return `${GAME_URL}#top-four-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r9("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 9',W-Pd,Pd+46);")
r9("${typeof tdkoStreakCard==='function'?tdkoStreakCard('top-four'):''}","")
r9('<div class="next"><span class="eyebrow">Next question in</span><b id="cd">--:--:--</b></div>','<a class="btn ghost" href="twelve-days.html" style="text-align:center;text-decoration:none">Back to 12 Days of Christmas</a>')
r9('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(9)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-9.html','w').write(t); print('built twelve-days-9.html (Boxing Day goals)')
