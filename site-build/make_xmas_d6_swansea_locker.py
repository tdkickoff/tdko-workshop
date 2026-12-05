# 12 Days of Christmas · Day 6 (30 Dec): Link Up Play with managers: five Swansea City managers in a row, three of them sacked in December. Run from make_xmas.py.
# Owner's idea (5 Dec 2026): managers, and a club with lots of December sackings.
# Dates: https://en.wikipedia.org/wiki/List_of_Swansea_City_A.F.C._managers ; https://www.swanseacity.com/history/our-managers
#   Monk 4 Feb 2014 – 9 Dec 2015 · (Curtis caretaker) · Guidolin 18 Jan 2016 – 3 Oct 2016 · Bradley 3 Oct 2016 – 27 Dec 2016 (85 days)
#   · (Curtis caretaker) · Clement 3 Jan 2017 – 20 Dec 2017 · (Britton caretaker) · Carvalhal 28 Dec 2017 – 18 May 2018
# "Fourth managerial firing in two years": https://www.ksl.com/article/46221450 (AP, 20 Dec 2017)
CH={"d":"m","start":{"p":["Garry Monk","Manager","England",["monk"]],"clubs":"Swansea City manager from February 2014 until he was sacked on 9 December 2015"},
 "links":[
  {"p":["Francesco Guidolin","Manager","Italy",["guidolin"]],"t":"boss","x":"The next permanent Swansea manager after him, from January 2016"},
  {"p":["Bob Bradley","Manager","United States",["bradley"]],"t":"boss","x":"Replaced him at Swansea in October 2016, then was sacked on 27 December after 85 days"},
  {"p":["Paul Clement","Manager","England",["clement"]],"t":"boss","x":"The next permanent Swansea manager after him, from January 2017. Sacked on 20 December 2017"},
  {"p":["Carlos Carvalhal","Manager","Portugal",["carvalhal"]],"t":"boss","x":"Took the Swansea job eight days after his December sacking"}]}
STORY6=("Swansea sacked a manager in three Decembers in a row: Garry Monk on 9 December 2015, Bob Bradley on 27 December 2016 "
        "and Paul Clement on 20 December 2017. Bradley lasted just 85 days.")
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
r6("Five footballers, each linked to the next. Name them in order and complete the passing move.","Five managers, each one taking over from the last. Name them in order and complete the move.")
r6("<li><span>Clues</span>Each player's position, nationality and how he links to the last one</li>","<li><span>Clues</span>Each manager's nationality and how he followed the last one</li>",2)
r6('<div class="link"><span class="from">His clubs</span>','<div class="link"><span class="from">His job</span>')
r6('placeholder="Name player ${i+1}" aria-label="Your guess for player ${i+1}"','placeholder="Name manager ${i+1}" aria-label="Your guess for manager ${i+1}"')
r6("⚽ Link Up Play No. ${dayNo}:","🎄 12 Days of Christmas · Day 6 · Link Up Play:",3)
r6("Five footballers, each linked to the next. Can you complete today's chain?","Five managers, each taking over from the last. Can you name them all?")
r6("function inviteUrl(){ return `${GAME_URL}#link-up-play-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r6("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 6',W-Pd,Pd+46);")
r6("${typeof tdkoStreakCard==='function'?tdkoStreakCard('link-up-play'):''}","")
r6('<div class="next"><span class="eyebrow">Next chain in</span><b id="cd">--:--:--</b></div>','<a class="btn ghost" href="twelve-days.html" style="text-align:center;text-decoration:none">Back to 12 Days of Christmas</a>')
r6(":esc(p.clubs)}</small></div></li>`).join('')}</ol>",":esc(p.clubs)}</small></div></li>`).join('')}</ol>\n      <p class=\"xstory\" style=\"margin:12px 0 0;font-size:15px;line-height:1.5;color:var(--muted)\">"+STORY6+"</p>")
r6('<span class="eyebrow">Player ${i+1} of ${N}','<span class="eyebrow">Manager ${i+1} of ${N}')
r6('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(6)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-6.html','w').write(t); print('built twelve-days-6.html (Swansea managers)')
