# 12 Days of Christmas · Day 4 (28 Dec): Squad Goals, Liverpool's XI in Leicester 0–4 Liverpool, Boxing Day 2019. Run from make_xmas.py. Chosen by the owner 5 Dec 2026.
# Sources (checked 5 Dec 2026):
#   XI + formation: https://global.espn.com/football/match/_/gameId/541658/liverpool-leicester-city ; announced XI: https://legacy.liverpoolfc.com/news/first-team/379929-live-updates-blog-leicester-liverpool
#   Score, scorers, 13 points clear: https://www.liverpoolfc.com/news/first-team/380036-match-report-leicester-city-premier-league
#   35 league games unbeaten at the time: https://www.skysports.com/football/news/11095/11895750/leicester-0-4-liverpool-reds-thrash-nearest-rivals-to-extend-lead
#   Run reached 44, ended 3–0 at Watford: https://www.liverpoolfc.com/news/first-team/388739-match-report-liverpool-watford-premier-league (date 29 Feb 2020: AP, washingtontimes.com)
#   99 points: https://www.liverpoolfc.com/news/first-team/403883-2019-20-in-numbers-how-the-champions-broke-records-and-made-history
#   30-year wait, Henderson captain: https://www.skysports.com/football/news/11669/12014675/liverpool-crowned-2019-20-premier-league-champions
LIV={"id":"xmas-liv19","team":"Liverpool","type":"club","comp":"Premier League · Boxing Day","year":2019,"cap":"Jordan Henderson",
 "rows":[[["Sadio Mané","LW","SEN"],["Roberto Firmino","ST","BRA"],["Mohamed Salah","RW","EGY"]],
         [["Naby Keïta","CM","GUI"],["Jordan Henderson","CM","ENG"],["Georginio Wijnaldum","CM","NED"]],
         [["Andy Robertson","LB","SCO"],["Virgil van Dijk","CB","NED"],["Joe Gomez","CB","ENG"],["Trent Alexander-Arnold","RB","ENG"]],
         [["Alisson","GK","BRA"]]]}
STORY=("Leicester 0–4 Liverpool, Boxing Day 2019. Firmino scored twice, Milner and Alexander-Arnold got the others, and Liverpool went 13 points clear at the top. "
       "It was their 35th league game unbeaten, a run that reached 44 before it ended at Watford in February 2020. "
       "Henderson captained them to the title that season: 99 points, and the end of a 30-year wait for the league.")
t=open(R+'squad-goals.html').read()
def r4(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/squad-goals\.js\?v=[0-9a-f]+"></script>','<script>window.XMASX='+json.dumps(LIV,ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(4),t); assert k==1
r4("<title>Squad Goals</title>","<title>12 Days of Christmas · Day 4</title>")
r4("const XIS = TDKO_DATA.XIS;","const XIS = [XMASX];")
r4("const X = window.TDKO_TEST ? TDKO_T : XIS[(dayNo-1) % XIS.length];","const X = XMASX;")
r4("{k:'comp', label:'Final', cost:5, val:x=>x.comp},","{k:'comp', label:'Match', cost:5, val:x=>x.comp},")
r4("KEY = 'playedle:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d4' + (REPLAY?':replay':'');")
r4("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 4';")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d4',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(4,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r4("<h1>Squad<br><i>Goals</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 4</span>\n    <h1>Squad<br><i>Goals</i></h1>")
r4("A famous starting XI from a final, with the names wiped off the team sheet.","A famous starting XI, with the names wiped off the team sheet.")
r4("`🧩 Squad Goals No. ${dayNo}:","`🎄 12 Days of Christmas · Day 4 · Squad Goals:",2)
r4("function inviteUrl(){ return `${GAME_URL}#squad-goals-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r4("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 4',W-Pd,Pd+46);")
r4("'A FAMOUS XI · NAMES WIPED OFF · ONE GO A DAY'","'A FAMOUS XI · 12 DAYS OF CHRISTMAS · DAY 4'")
r4("${typeof tdkoStreakCard==='function'?tdkoStreakCard('squad-goals'):''}","")
r4("    MLI:v3(","    GUI:v3('#CE1126','#FCD116','#009460'),\n    MLI:v3(")
# the story of the match, shown once the game is over (named all eleven or gave up)
r4("${esc(X.comp)} · ${X.year} · ${formation}</span></div>","${esc(X.comp)} · ${X.year} · ${formation}</span><p class=\"xstory\" style=\"margin:10px 0 0;font-size:15px;line-height:1.5;color:var(--muted)\">"+STORY+"</p></div>")
r4('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(4)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-4.html','w').write(t); print('built twelve-days-4.html (Liverpool 2019)')
