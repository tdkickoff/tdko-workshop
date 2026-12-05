# 12 Days of Christmas · Day 2 (26 Dec, Boxing Day): Who's That Baller, a player born on Boxing Day. Run from make_xmas.py.
# Hugo Lloris, chosen by the owner 5 Dec 2026. Figures: Wikipedia infobox, league apps (checked 5 Dec 2026)
#   https://en.wikipedia.org/wiki/Hugo_Lloris   DOB also on https://www.mlssoccer.com/players/hugo-lloris/index (12.26.1986, Nice)
# Clue 1 is the date of birth (shown at the start in place of the position). Club and country lines show apps/caps only,
# so "0 goals" doesn't give the goalkeeper away before the Position clue.
LLORIS={"name":"Hugo Lloris","aliases":["lloris","hugo"],"dob":"26 December 1986","nationality":"France","youth":"CEDAC Cimiez",
 "clubs":[["Nice",72],["Lyon",146],["Tottenham Hotspur",361]],"caps":145,"position":"Goalkeeper","now":["Los Angeles FC","Since 2024"],
 "blurb":"France’s most-capped player, and captain of their 2018 World Cup winners","honour":["FIFA World Cup winner","2018, as captain"],"award":["Ligue 1 Goalkeeper of the Year","2008–09, 2009–10, 2011–12"]}
t=open(R+'whos-that-baller.html').read()
def r2(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/whos-that-baller\.js\?v=[0-9a-f]+"></script>','<script>window.XMASP='+json.dumps(LLORIS,ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(2),t); assert k==1
r2("<title>Who's That Baller</title>","<title>12 Days of Christmas · Day 2</title>")
r2("const PLAYERS = TDKO_DATA.PLAYERS;","const PLAYERS = [XMASP];")
r2('''  ["Nationality", p=>[p.nationality]],
  ["Youth club",  p=>[p.youth]],
  ["First club",  p=>[p.clubs[0][0], `${p.clubs[0][1]} apps · ${p.clubs[0][2]} goals`]],
  ["Second club", p=>[p.clubs[1][0], `${p.clubs[1][1]} apps · ${p.clubs[1][2]} goals`]],
  ["Third club",  p=>[p.clubs[2][0], `${p.clubs[2][1]} apps · ${p.clubs[2][2]} goals`]],
  ["Country",     p=>[`${p.caps} caps`, `${p.capGoals} international goals`]],
  ["Career apps", p=>[`${p.apps} league apps`]],
  ["Career goals",p=>[`${p.goals} league goals`]],
  ["Top honour",  p=>[p.honour[0], p.honour[1]]],
  ["Top award",   p=>[p.award[0], p.award[1]]]''','''  ["Nationality", p=>[p.nationality]],
  ["Youth club",  p=>[p.youth]],
  ["First club",  p=>[p.clubs[0][0], `${p.clubs[0][1]} league apps`]],
  ["Second club", p=>[p.clubs[1][0], `${p.clubs[1][1]} league apps`]],
  ["Third club",  p=>[p.clubs[2][0], `${p.clubs[2][1]} league apps`]],
  ["Country",     p=>[`${p.caps} caps`]],
  ["Position",    p=>[p.position]],
  ["Club now",    p=>[p.now[0], p.now[1]]],
  ["Top honour",  p=>[p.honour[0], p.honour[1]]],
  ["Top award",   p=>[p.award[0], p.award[1]]]''')
r2('function inviteUrl(){ return `${GAME_URL}#whos-that-baller-c${dayNo}-${score()}`; }','function inviteUrl(){ return GAME_URL+\'twelve-days.html\'; }')
r2("const P = window.TDKO_TEST ? TDKO_T : PLAYERS[(dayNo-1) % PLAYERS.length];","const P = XMASP;")
r2("KEY = 'wtb:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d2' + (REPLAY?':replay':'');")
r2("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 2';")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d2',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(2,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r2("<h1>Who's That<br><i>Baller</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 2</span>\n    <h1>Who's That<br><i>Baller</i></h1>")
r2("<p class=\"lede\">One mystery footballer a day. Read his file one clue at a time and name him before it runs out.</p>","<p class=\"lede\">One mystery footballer. Read his file one clue at a time and name him before it runs out.</p>")
r2("<li><span>Start</span>You get his position, his nationality and 100 points</li>","<li><span>Start</span>You get his date of birth, his nationality and 100 points</li>")
r2("${window.TDKO_TEST?'Training file':'File No. '+String(dayNo).padStart(3,'0')} · Position</span><b>${esc(P.position)}</b>","Day 2 file · Date of birth</span><b>${esc(P.dob)}</b>")
r2("`🕵️ Who's That Baller No. ${dayNo}:","`🎄 12 Days of Christmas · Day 2 · Who's That Baller:",3)
r2("One mystery footballer a day. Can you name him with fewer clues?","Can you name him with fewer clues?")
r2("${typeof tdkoStreakCard==='function'?tdkoStreakCard('whos-that-baller'):''}","")
r2("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 2',W-Pd,Pd+46);")
r2('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(2)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-2.html','w').write(t); print('built twelve-days-2.html (Lloris)')
