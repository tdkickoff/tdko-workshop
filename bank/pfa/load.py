"""Loads the approved players batch (approved 5 Dec 2026) into the bank as reserve stock."""
import sys, json, re, unicodedata, urllib.parse
sys.path.insert(0,'/home/claude/db'); import bank
from batch import WTB, MIX, OFF, SS, FB, S
n={'off':0,'mix':0,'ss':0,'wtb':0,'fb':0}
def src(url): return bank.source(urllib.parse.unquote(url.rstrip('/').rsplit('/',1)[1]).replace('_',' '), url)
for o in OFF:
    p={k:o[k] for k in ('kind','head','body_eight','body_odd','eight','odd')}
    q,new=bank.q(f"off:{o['head']}|{o['odd']}",'offside',f"Who is offside? Link: {o['head']}",o['odd'],p,diff=o['d'],src=src(o['src'])); n['off']+=new
for nm,ph,al,hints,blurb,d,s in MIX:
    p=dict(name=nm,phrase=ph,aliases=al,blurb=blurb,hints=hints)
    q,new=bank.q(f"mix:{nm}",'in-the-mixer',f"Unscramble: {ph}",nm,p,diff=d,src=src(S[s]),narr=blurb); n['mix']+=new
def up(x): return unicodedata.normalize('NFD',x).encode('ascii','ignore').decode().upper().replace("'",'')
PFA='https://en.wikipedia.org/wiki/PFA_Team_of_the_Year_(2020s)'
for nm,d in SS:
    w=up(nm.split()[-1])
    q,new=bank.q(f"ss:{nm}",'shirt-swap',f"{len(w)}-letter surname on the back of the shirt",nm,{'len':len(w),'name':nm},diff=d,src=bank.source("Owner's player list (PFA Teams of the Year 2000-26)",PFA)); n['ss']+=new
for p in WTB:
    pl={k:v for k,v in p.items() if k not in ('d','src')}
    q,new=bank.q(f"wtb:{p['name']}",'whos-that-baller','Guess the player from his career file',p['name'],pl,diff=p['d'],src=src(p['src']),narr=p['blurb']); n['wtb']+=new
nxt=bank.one("SELECT COUNT(*) FROM fact_question WHERE game_id=1")
for q in FB:
    qid,new=bank.q(f"fast-break:{nxt}",'fast-break',q['q'],q['a'],{'q':q['q'],'options':[q['a']]+q['wrong'],'d':q['d']},diff=q['d'],src=src(S[q['s']]))
    if new:
        nxt+=1; n['fb']+=1
        for j,o in enumerate([q['a']]+q['wrong']): bank.ans(qid,j,o,1 if j==0 else 0)
bank.done(); print(n)
path='/home/claude/shirt-swap.html'; s=open(path).read()
m=re.search(r'WORDS\s*=\s*(\{.*?\})(\s*[,;])', s, re.S); W=json.loads(m.group(1)); added=[]
for nm,_ in SS:
    w=up(nm.split()[-1])
    if w not in W[str(len(w))]: W[str(len(w))].append(w); added.append(w)
for k in W: W[k]=sorted(set(W[k]))
s=s[:m.start(1)]+json.dumps(W,separators=(',',':'))+s[m.end(1):]; open(path,'w').write(s); print('guess list added',added)
