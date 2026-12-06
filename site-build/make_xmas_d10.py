# 12 Days of Christmas · Day 10 (3 Jan): In the Mixer, Olivier Giroud (his New Year's Day 2017 scorpion kick). Run from make_xmas.py. Owner's choice 6 Dec 2026.
# Sources: Puskás Award 2017 for the scorpion kick v Crystal Palace, New Year's Day: https://www.skysports.com/football/news/11670/11095798/arsenals-olivier-giroud-wins-fifa-puskas-award-for-scorpion-kick-goal
#   clubs, France record scorer, 2018 World Cup: https://en.wikipedia.org/wiki/Olivier_Giroud
# Phrase "Our Rigid Olive" uses exactly the letters of OLIVIER GIROUD (checked in code). Not in the daily Mixer bank.
# The Day 6 cracker fact used to be about this goal; it moved to Day 11 so it doesn't give Day 10 away.
PZ={"name":"Olivier Giroud","phrase":"Our Rigid Olive","aliases":["giroud"],
 "blurb":"His acrobatic back-heeled scorpion kick for Arsenal against Crystal Palace on New Year's Day 2017 won FIFA's Puskás Award.",
 "hints":["Played for Arsenal, Chelsea and AC Milan.","France's all-time top scorer, and a 2018 World Cup winner."]}
from collections import Counter as _C
assert _C(c for c in PZ['name'].lower() if c.isalpha())==_C(c for c in PZ['phrase'].lower() if c.isalpha())
t=open(R+'in-the-mixer.html').read()
def r10(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/in-the-mixer\.js\?v=[0-9a-f]+"></script>','<script>window.XMASM='+json.dumps(PZ,ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(10),t); assert k==1
r10("<title>In The Mixer</title>","<title>12 Days of Christmas · Day 10</title>")
r10("const PUZZLES = TDKO_DATA.PUZZLES;","const PUZZLES = [XMASM];")
r10("const P = window.TDKO_TEST ? TDKO_T : PUZZLES[(dayNo-1) % PUZZLES.length];","const P = XMASM;")
r10("KEY = 'scramble:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d10' + (REPLAY?':replay':'');")
r10("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 10';")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d10',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(10,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r10("<h1>In The<br><i>Mixer</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 10</span>\n    <h1>In The<br><i>Mixer</i></h1>")
r10("🔤 In The Mixer No. ${dayNo}:","🎄 12 Days of Christmas · Day 10 · In The Mixer:",6)
r10("One scrambled footballer a day. Can you crack it cleaner?\\nTry today's scramble:","One scrambled footballer. Can you crack it cleaner?\\nTry it:",2)
r10("function inviteUrl(){ return `${GAME_URL}#in-the-mixer-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r10("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 10',W-Pd,Pd+46);")
r10("'ONE SCRAMBLED FOOTBALLER · TWO HINTS · FOUR GUESSES · ONE GO A DAY'","'12 DAYS OF CHRISTMAS · DAY 10 · ONE SCRAMBLED FOOTBALLER'")
r10("${typeof tdkoStreakCard==='function'?tdkoStreakCard('in-the-mixer'):''}","")
r10('<div class="next"><span class="eyebrow">Next scramble in</span><b id="cd">--:--:--</b></div>','<a class="btn ghost" href="twelve-days.html" style="text-align:center;text-decoration:none">Back to 12 Days of Christmas</a>')
r10("window.TDKO_TEST?'Training scramble':'Scramble No. '+String(dayNo).padStart(3,'0')","'Day 10 scramble'")
r10('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(10)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-10.html','w').write(t); print('built twelve-days-10.html (Giroud)')
