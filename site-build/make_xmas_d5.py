# 12 Days of Christmas · Day 5 (29 Dec): Shirt Swap, one 7-letter shirt: Victor Osimhen, born 29 December 1998. Run from make_xmas.py.
# Chosen by the owner 5 Dec 2026 (he is also the daily Shirt Swap No. 49 hard shirt on 3 Jan; owner is fine with that, bank unchanged).
# DOB: https://en.wikipedia.org/wiki/Victor_Osimhen ; https://top100famousbirthdays.com/person/victor-osimhen
# One small clue is shown above the board: his date of birth.
CLUE='Born 29 December 1998'
t=open(R+'shirt-swap.html').read()
def r5(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
t,k=re.subn(r'<script src="data/shirt-swap\.js\?v=[0-9a-f]+"></script>','<script>if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(5),t); assert k==1
r5("<title>Shirt Swap</title>","<title>12 Days of Christmas · Day 5</title>")
r5("const ANSWERS = TDKO_DATA.ANSWERS;","const ANSWERS = [{7:'Victor Osimhen'}];")
r5("const MODES = [{k:'e',L:5,name:'Easy'},{k:'m',L:6,name:'Medium'},{k:'h',L:7,name:'Hard'}];","const MODES = [{k:'h',L:7,name:'Day 5'}];")
r5("const TODAY = window.TDKO_TEST ? TDKO_T : ANSWERS[(dayNo-1) % ANSWERS.length];","const TODAY = ANSWERS[0];")
r5("KEY = 'shirtswap:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d5' + (REPLAY?':replay':'');")
r5("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 5';")
r5("mode:(challenge&&challenge.m)||'e',","mode:'h',")
t,k=re.subn(r"function report\(\)\{[^\n]*\n(?:  [^\n]*\n)*?(?=\S)",lambda m:"function report(){ const x=S.modes.h; if(x.over){ try{localStorage.setItem('xmas12:done:d5',JSON.stringify({score:score(x)}))}catch(e){} tdkoXmasSend(5,score(x),!!x.gaveUp); } }   // never touches the daily status, streaks or stats\n",t,count=1); assert k==1
r5("${tabs()}",'<div class="xclue" style="display:flex;gap:10px;align-items:center;padding:12px 14px;margin:0 0 4px;border:1px dashed var(--gold);font:600 13px var(--f-mono);letter-spacing:.04em;color:#fff"><span style="color:var(--gold);text-transform:uppercase">🎂 Clue</span>'+CLUE+'</div>',2)
r5("<h1>Shirt<br><i>Swap</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 5</span>\n    <h1>Shirt<br><i>Swap</i></h1>")
r5("Guess the surname on the back of the shirt in six tries. Three shirts every day.","Guess the surname on the back of the shirt in six tries. One shirt, seven letters, and one small clue.")
r5("<li><span>Shirts</span>Easy is 5 letters, medium 6, hard 7. One-name players count as their surname</li>","<li><span>Shirt</span>One 7-letter surname, with one small clue to help</li>")
r5('<button class="btn" id="go">Pick a shirt</button>','<button class="btn" id="go">Kick off</button>')
r5("`👕 Shirt Swap No. ${dayNo} · ${m.name}:","`🎄 12 Days of Christmas · Day 5 · Shirt Swap:",2)
r5("x.fillText(`NO. ${dayNo} · ${m.name.toUpperCase()} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 5',W-Pd,Pd+46);")
r5("function inviteUrl(){ return `${GAME_URL}#shirt-swap-c${dayNo}-${score(st())}-${M().name.toLowerCase()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r5("${typeof tdkoStreakCard==='function'?tdkoStreakCard('shirt-swap'):''}","")
r5('<div class="next"><span class="eyebrow">New shirts in</span><b id="cd">--:--:--</b></div>','<a class="btn ghost" href="twelve-days.html" style="text-align:center;text-decoration:none">Back to 12 Days of Christmas</a>')
r5('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(5)+'\n  <main id="app"></main>',1)
r5("Finish any shirt and today\\'s game is complete","Finish the shirt and Day 5 is complete",2)
# right letter = green, wrong place = amber (the festive gold accent would make both the same colour)
t=t.replace('</body>',FESTIVE+'<style>.tile.g,.key.g{background:#2E9E57!important;border-color:#2E9E57!important;color:#fff!important}.tile.y,.key.y{background:#E9C25A!important;border-color:#E9C25A!important;color:#2A1E00!important}</style>'+SNOW+'</body>',1)
open(R+'twelve-days-5.html','w').write(t); print('built twelve-days-5.html (Osimhen)')
