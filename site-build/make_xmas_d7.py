# 12 Days of Christmas · Day 7 (31 Dec, New Year's Eve): Offside, a quick win. Eight big-money January moves, one summer move. Run from make_xmas.py.
# Owner's brief 5 Dec 2026. Sources (checked 5 Dec 2026):
#   https://www.football365.com/news/20-biggest-january-transfer-window-signings-van-dijk-coutinho
#     Enzo Fernández (Benfica→Chelsea 2023 £106.8m), Mudryk (Shakhtar→Chelsea 2023 £62m), Pulisic (Dortmund→Chelsea 2019),
#     Laporte (Athletic→Man City 2018), Aubameyang (Dortmund→Arsenal 2018), Bruno Fernandes (Sporting→Man Utd 2020),
#     Luis Díaz (Porto→Liverpool 2022), Juan Mata (Chelsea→Man Utd 2014 £37.1m)
#   also https://www.fourfourtwo.com/news/fernandes-torres-premier-leagues-most-expensive-january-signings
#   Odd one: Pogba, world-record £89m to Man Utd, August 2016: https://www.skysports.com/football/news/11667/10528626/paul-pogba-joins-manchester-united-for-world-record-89m
# Avoids the Day 6 chain players (Torres, Carroll, Suárez, Coutinho, van Dijk).
OFF={"kind":"text","head":"Big-money January moves",
 "body_eight":"Eight made big-money moves in a January transfer window.",
 "body_odd":"{odd} moved in the summer: his world-record £89m return to Manchester United was in August 2016.",
 "eight":["Enzo Fernández","Mykhailo Mudryk","Christian Pulisic","Aymeric Laporte","Pierre-Emerick Aubameyang","Bruno Fernandes","Luis Díaz","Juan Mata"],
 "odd":"Paul Pogba"}
t=open(R+'offside.html').read()
def r7(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/offside\.js\?v=[0-9a-f]+"></script>','<script>window.XMASO='+json.dumps(OFF,ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(7),t); assert k==1
r7("<title>Offside</title>","<title>12 Days of Christmas · Day 7</title>")
r7("const PUZZLES = TDKO_DATA.PUZZLES;","const PUZZLES = [XMASO];")
r7("const P = window.TDKO_TEST ? TDKO_T : PUZZLES[(dayNo-1) % PUZZLES.length];","const P = XMASO;")
r7("KEY = 'offside:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d7' + (REPLAY?':replay':'');")
r7("rng(dayNo*7919+17)","rng(7*7919+37)")   # puts the odd one in the bottom row, not first
r7("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 7';")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d7',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(7,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r7("<h1>Off<i>side</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 7</span>\n    <h1>Off<i>side</i></h1>")
r7("<li><span>Line-up</span>Nine players. Eight share a club, a country or a trophy</li>","<li><span>Line-up</span>Nine players. Eight have the same thing in common</li>")
r7("🚩 Offside No. ${dayNo}:","🎄 12 Days of Christmas · Day 7 · Offside:",3)
r7("Nine footballers, one doesn't belong. Can you spot him quicker?\\nTry today's line-up:","Nine footballers, one doesn't belong. Can you spot him quicker?\\nTry it:")
r7("function inviteUrl(){ return `${GAME_URL}#offside-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r7("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 7',W-Pd,Pd+46);")
r7("'NINE FOOTBALLERS · ONE ODD ONE OUT · ONE GO A DAY'","'12 DAYS OF CHRISTMAS · DAY 7 · ONE ODD ONE OUT'")
r7("${typeof tdkoStreakCard==='function'?tdkoStreakCard('offside'):''}","")
r7('<div class="next"><span class="eyebrow">Next line-up in</span><b id="cd">--:--:--</b></div>','<a class="btn ghost" href="twelve-days.html" style="text-align:center;text-decoration:none">Back to 12 Days of Christmas</a>')
r7('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(7)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-7.html','w').write(t); print('built twelve-days-7.html (January moves)')
