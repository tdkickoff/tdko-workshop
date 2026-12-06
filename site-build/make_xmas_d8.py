# 12 Days of Christmas · Day 8 (1 Jan, New Year's Day): Clean Sweep, every club to win a Premier League game on New Year's Day since 2015. Run from make_xmas.py.
# Owner's choice 6 Dec 2026. Results from the Stats Hub connector (getFixturesByDate, Premier League, 1 January 2015–2026), table worked out in code:
#   Stats Hub has no New Year's Day games before 2015 (it misses known ones such as Sunderland v Man City, 1 Jan 2012), so the list says "since 2015".
#   No PL games on 1 Jan 2016 (that round was 2 Jan): https://aws.fbref.com/en/comps/9/2015-2016/schedule/2015-2016-Premier-League-Scores-and-Fixtures
#   Winners and first win: 2015 Spurs, Man City, Hull, Southampton · 2017 Arsenal · 2018 Newcastle, Liverpool, Leicester, Man Utd · 2020 Villa, Watford, West Ham.
#   Everton: 5 played, 5 lost (2015, 2018, 2019, 2020, 2021).
LIST={"id":"xmas-nyd-winners","q":"Every club to win a Premier League game on New Year's Day since 2015",
 "note":"12 clubs. Labels show each club's first New Year's Day win in that time. No games were played on 1 January 2016.","secs":180,
 "names":[{"n":"Tottenham Hotspur","l":"2015","a":["tottenham","spurs","thfc"]},{"n":"Manchester City","l":"2015","a":["man city","mcfc"]},
  {"n":"Hull City","l":"2015","a":["hull"]},{"n":"Southampton","l":"2015","a":["saints"]},{"n":"Arsenal","l":"2017","a":["gunners"]},
  {"n":"Newcastle United","l":"2018","a":["newcastle","toon","nufc"]},{"n":"Liverpool","l":"2018","a":["lfc"]},{"n":"Leicester City","l":"2018","a":["leicester","foxes"]},
  {"n":"Manchester United","l":"2018","a":["man utd","man united","manchester utd","mufc"]},{"n":"Aston Villa","l":"2020","a":["villa"]},
  {"n":"Watford","l":"2020","a":["hornets"]},{"n":"West Ham United","l":"2020","a":["west ham","hammers","whufc"]}]}
STORY8="Everton have played five Premier League games on New Year's Day since 2015, and lost all five."
t=open(R+'clean-sweep.html').read()
def r8(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/clean-sweep\.js\?v=[0-9a-f]+"></script>','<script>window.XMASW='+json.dumps(LIST,ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(8),t); assert k==1
r8("<title>Clean Sweep</title>","<title>12 Days of Christmas · Day 8</title>")
r8("const LISTS = TDKO_DATA.LISTS;","const LISTS = [XMASW];")
r8("const L = window.TDKO_TEST ? TDKO_T : LISTS[(dayNo-1) % LISTS.length];","const L = XMASW;")
r8("KEY = 'cleansweep:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d8' + (REPLAY?':replay':'');")
r8("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 8';")
# clubs, not players: no "last word" key, or "city"/"united" would tick off three clubs at once
r8("return [...new Set([f, w[w.length-1], ...(x.a||[]).map(norm)])].filter(Boolean); });","return [...new Set([f, ...(x.a||[]).map(norm)])].filter(Boolean); });")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d8',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(8,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r8("<h1>Clean <i>Sweep</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 8</span>\n    <h1>Clean <i>Sweep</i></h1>")
r8("One list of footballers. Name them all before the clock runs out.","One list of clubs. Name them all before the clock runs out.")
r8("<li><span>Surname</span>The surname is enough. Accents and small typos are fine</li>","<li><span>Clubs</span>Short names like Spurs or Man Utd work. Small typos are fine</li>")
r8("`🧹 Clean Sweep No. ${dayNo}:","`🎄 12 Days of Christmas · Day 8 · Clean Sweep:")
r8("function inviteUrl(){ return `${GAME_URL}#clean-sweep-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r8("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 8',W-Pd,Pd+46);")
r8("${typeof tdkoStreakCard==='function'?tdkoStreakCard('clean-sweep'):''}","<p class=\"xstory\" style=\"margin:0;font-size:15px;line-height:1.5;color:var(--muted)\">"+STORY8+"</p>")
r8('<div class="next"><span class="eyebrow">Next list in</span><b id="cd">--:--:--</b></div>','<a class="btn ghost" href="twelve-days.html" style="text-align:center;text-decoration:none">Back to 12 Days of Christmas</a>')
r8('placeholder="Type a name" aria-label="Type a footballer\'s name"','placeholder="Type a club" aria-label="Type a club\'s name"')
r8('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(8)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-8.html','w').write(t); print('built twelve-days-8.html (NYD winners)')
