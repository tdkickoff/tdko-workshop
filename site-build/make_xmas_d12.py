# 12 Days of Christmas · Day 12 (5 Jan): Tiki-Taka-Toe with gameweek stats (owner's idea, 6 Dec 2026). Run from make_xmas.py.
# Rows: three clubs from one Premier League gameweek. Columns: something a player did in that game (Stats Hub per-player match stats).
# A square is right if that player played for that club in that gameweek and hit that stat. Every player who played in those games is
# on the list, so a real but wrong name costs a life; a name not in those games costs nothing.
# Data file: bank/xmas/day12_gw13_test.py now (Training Ground test, owner: "use last week's gameweek");
#            for the real Day 12, bank/xmas/day12_gw19.py, built from gameweek 19 (1–3 Jan 2027) on 4 Jan.
import os as _os, importlib.util as _iu
D12=_os.environ.get('TDKO_D12','/home/claude/bank/xmas/day12_gw19.py')
if not _os.path.exists(D12): D12='/home/claude/bank/xmas/day12_gw13_test.py'
_s=_iu.spec_from_file_location('d12',D12); _m=_iu.module_from_spec(_s); _s.loader.exec_module(_m); GW=_m.GW
KEYS={'ga':'ga','xg':'xg','tk':'tk','sot':'sot'}
PL=[{"name":n,"clubs":[c],"nat":[],"C":[],"W":[],"B":[],"G":[],"st":{"ga":ga,"xg":xg,"tk":tk,"sot":so}} for n,c,ga,xg,tk,so in GW['players']]
# Columns kept simple (owner, 6 Dec 2026): G/A (scored or assisted), and the club's highest xG and most tackles in that game.
# "Highest"/"most" is worked out per club from the match figures; a tie means every tied player counts.
for k in ('xg','tk'):
    for club in {p['clubs'][0] for p in PL}:
        top=max(p['st'][k] for p in PL if p['clubs'][0]==club)
        for p in PL:
            if p['clubs'][0]==club: p['st']['top_'+k]=1 if (top>0 and p['st'][k]==top) else 0
GW['cols']=[["stat","ga",1,"G/A"],["stat","top_xg",1,"Highest xG"],["stat","top_tk",1,"Most tackles"]]
assert len({p['name'] for p in PL})==len(PL)
def fits(p,r,c): return r[1] in p['clubs'] and p['st'][c[1]]>=c[2]
cells=[[p['name'] for p in PL if fits(p,r,c)] for r in GW['rows'] for c in GW['cols']]
assert all(cells), [ (i,c) for i,c in enumerate(cells) if not c]
# examples shown for missed squares: pick distinct players (most-constrained square first)
ex=[None]*9; used=set()
for i in sorted(range(9),key=lambda i:len(cells[i])):
    ex[i]=next((n for n in cells[i] if n not in used), cells[i][0]); used.add(ex[i])
G={"r":GW['rows'],"c":[c[:3] for c in GW['cols']],"rl":[r[1] for r in GW['rows']],"cl":[c[3] for c in GW['cols']],"ex":ex}
print('Day 12 squares:',[len(c) for c in cells], GW['label'])
t=open(R+'tiki-taka-toe.html').read()
def r12(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a[:80],c); t=t.replace(a,b)
r12('<script src="data/tiki-players.js?v=','<script data-x="',1)
t=re.sub(r'<script data-x="[0-9a-f]+"></script>','<script>window.XMASG='+json.dumps({"G":G,"P":PL,"label":GW['label'],"dates":GW['dates']},ensure_ascii=False)+';if(!window.TDKO_TEST)location.replace("./");</script>'+GUARD(12),t,count=1)
r12("<title>Tiki-Taka-Toe</title>","<title>12 Days of Christmas · Day 12</title>")
r12("const PLAYERS = TDKO_PLAYERS;","const PLAYERS = XMASG.P;")
r12("const G = window.TDKO_TEST ? TDKO_T : GRIDS[(dayNo-1) % GRIDS.length];","const G = XMASG.G;")
r12("if(!window.TDKO_TEST && dayNo > GRIDS.length){","if(false){")
r12("  if(k==='club') return p.clubs.includes(v) ? true : p.partial ? null : false;","  if(k==='club') return p.clubs.includes(v) ? true : p.partial ? null : false;\n  if(k==='stat') return (p.st[v]||0) >= c[2];")
r12("  if(k==='club') return `${p.name} never played for ${v}`;","  if(k==='club') return `${p.name} played for ${p.clubs[0]} that gameweek, not ${v}`;\n  if(k==='stat') return v==='ga' ? `${p.name} didn't score or assist that gameweek` : `${p.name} didn't have ${v==='top_xg'?'the highest xG':'the most tackles'} for ${p.clubs[0]} that gameweek`;")
r12("KEY = 'tikitaka:'+dayKey+'#'+dayNo + (REPLAY?':replay':'');","KEY = 'xmas12:d12' + (REPLAY?':replay':'');")
r12("document.getElementById('meta').textContent = `No. ${dayNo} · ${dateLabel}`;","document.getElementById('meta').textContent = '12 Days of Christmas · Day 12';")
t,k=re.subn(r"function report\(\)\{[^\n]*\n","function report(){ if(S.over){ try{localStorage.setItem('xmas12:done:d12',JSON.stringify({score:score()}))}catch(e){} tdkoXmasSend(12,score(),!!S.gaveUp); } }   // never touches the daily status, streaks or stats\n",t); assert k==1
r12("<h1>Tiki-Taka<br><i>-Toe</i></h1>","<span class=\"eyebrow\" style=\"color:var(--gold)\">12 Days of Christmas · Day 12</span>\n    <h1>Tiki-Taka<br><i>-Toe</i></h1>")
r12("Fill the grid. Every square needs a footballer who fits both its row and its column.","Fill the grid from one Premier League gameweek: ${esc(XMASG.label)}, ${esc(XMASG.dates)}. Every square needs a player who fits both its row and its column.")
r12("<li><span>Rows</span>A club or a country the player represented</li>","<li><span>Rows</span>A club that played that gameweek</li>")
r12("<li><span>Columns</span>A country, club, trophy or other fact about his career</li>","<li><span>Columns</span>G/A: scored or assisted. Highest xG and Most tackles: the top player for his club in that game, and ties all count</li>")
r12("<li><span>Rules</span>Any player who fits counts, but each player only once. Where a club meets a trophy, he must have won it while at that club</li>","<li><span>Rules</span>Any player who played for that club that gameweek and hit that stat counts, each player only once</li>")
r12("`Who played for <b>${esc(G.rl[r])}</b> and fits <b>${esc(G.cl[c])}</b>?`","`Who played for <b>${esc(G.rl[r])}</b> that gameweek and hit <b>${esc(G.cl[c])}</b>?`")
r12("say(`We don't have ${raw} on our books yet. No life lost, try another.`,'warn')","say(`${raw} didn't play in these games. No life lost, try another.`,'warn')")
r12("⚽ Tiki-Taka-Toe No. ${dayNo}:","🎄 12 Days of Christmas · Day 12 · Tiki-Taka-Toe:",2)
r12("function inviteUrl(){ return `${GAME_URL}#tiki-taka-toe-c${dayNo}-${score()}`; }","function inviteUrl(){ return GAME_URL+'twelve-days.html'; }")
r12("x.fillText(`NO. ${dayNo} · ${dateLabel.toUpperCase()}`,W-Pd,Pd+46);","x.fillText('12 DAYS · DAY 12',W-Pd,Pd+46);")
r12("'A 3×3 FOOTBALL GRID · FIVE LIVES · ONE GO A DAY'","'12 DAYS OF CHRISTMAS · DAY 12 · GAMEWEEK STATS'")
r12("${typeof tdkoStreakCard==='function'?tdkoStreakCard('tiki-taka-toe'):''}","")
r12('<div class="next"><span class="eyebrow">Next grid in</span><b id="cd">--:--:--</b></div>','<a class="btn" href="twelve-days.html" style="text-align:center;text-decoration:none">See your final score</a>')   # the last day: on to the thanks card
r12('<a class="back" href="./">← The Daily Kick Off</a>','<a class="back" href="twelve-days.html">← 12 Days of Christmas</a>')
t=t.replace('<main id="app"></main>',BAUBLES(12)+'\n  <main id="app"></main>',1)
t=t.replace('</body>',FESTIVE+SNOW+'</body>',1)
open(R+'twelve-days-12.html','w').write(t); print('built twelve-days-12.html')
