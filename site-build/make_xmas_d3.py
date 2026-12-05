# 12 Days of Christmas · Day 3 (27 Dec): Ranked Highly, most goals in a calendar year (club and country, competitive games). Run from make_xmas.py.
# Sources (checked 5 Dec 2026):
#   Messi 91 (2012), Müller 85 (1972): https://guinnessworldrecords.com/world-records/106274-most-football-goals-scored-in-a-calendar-year ; https://www.si.com/soccer/players-most-goals-calendar-year-ranked
#   Pelé 75 (1958): SI (above) ; https://www.planetfootball.com/stats-tables/players-with-most-goals-calendar-year
#   Ronaldo 69 (2013): https://africa.espn.com/football/story/_/id/37393354/cristiano-ronaldo-lands-iffhs-award-top-goalscorer-2013 ; SI
#   Lewandowski 69 (2021): https://www.planetfootball.com/quick-reads/10-stats-behind-robert-lewandowskis-incredible-and-record-breaking-2021 ; SI
#   Kane 56 (2017): https://www.uefa.com/uefachampionsleague/news/0240-0e982415ead1-b8ac102f329a-1000--bravo-harry-kane-europe-s-top-scorer-in-2017/
# Left out: Zico/Romário 72 (totals vary by source), Mbappé 2025 (62 or 66 depending on source). Chain alternates lower/higher; the two 69s aren't next to each other.
CAL={"id":"xmas-calendar-goals","theme":"Goals in one calendar year","unit":"goals","chain":[
 ["Pelé (1958)",75],["Harry Kane (2017)",56],["Lionel Messi (2012)",91],["Cristiano Ronaldo (2013)",69],["Gerd Müller (1972)",85],["Robert Lewandowski (2021)",69]]}
t=open(R+'ranked-highly.html').read()
def r3(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/ranked-highly\.js\?v=[0-9a-f]+"></script>','<script>window.XMASC='+json.dumps(CAL,ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(3),t); assert k==1
r3("<title>Ranked Highly</title>","<title>12 Days of Christmas · Day 3</title>")
r3("const CHAINS = TDKO_DATA.CHAINS;","const CHAINS = [XMASC];")
r3("const P = window.TDKO_TEST ? TDKO_T : CHAINS[(dayNo-1) % CHAINS.length];","const P = XMASC;")
r3("KEY = 'rankedhighly:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d3' + (REPLAY?':replay':'');")
r3("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 3';")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d3',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(3,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r3("<h1>Ranked<br><i>Highly</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 3</span>\n    <h1>Ranked<br><i>Highly</i></h1>")
r3("<li><span>Theme</span>One stat a day, like caps for one country or goals for one club</li>","<li><span>Theme</span>The most goals scored in one calendar year, for club and country</li>")
r3("`📈 Ranked Highly No. ${dayNo}:","`🎄 12 Days of Christmas · Day 3 · Ranked Highly:",2)
r3("function inviteUrl(){ return `${GAME_URL}#ranked-highly-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r3("const dl=`NO. ${dayNo} · ${dateLabel.toUpperCase()}`","const dl='12 DAYS · DAY 3'")
r3("${typeof tdkoStreakCard==='function'?tdkoStreakCard('ranked-highly'):''}","")
r3('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(3)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-3.html','w').write(t); print('built twelve-days-3.html (calendar-year goals)')
