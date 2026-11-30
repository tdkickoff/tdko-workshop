import sys, json, re, unicodedata
sys.path.insert(0,'/home/claude/db'); import bank
from offside import OFF
from mixer import MIX
from wtb import WTB
from ss import SS
from lists import L, SRC
n={'off':0,'mix':0,'ss':0,'wtb':0}
def src(url, title=None):
    t = title or __import__('urllib.parse').parse.unquote(url.rstrip('/').rsplit('/',1)[1]).replace('_',' ')
    return bank.source(t, url)
for o in OFF:
    p={k:o[k] for k in ('kind','head','body_eight','body_odd','eight','odd')}
    q,new=bank.q(f"off:{o['head']}|{o['odd']}",'offside',f"Who is offside? Link: {o['head']}",o['odd'],p,diff=o['d'],src=src(o['src']))
    n['off']+=new
for nm,ph,al,hints,blurb,d,u in MIX:
    p=dict(name=nm,phrase=ph,aliases=al,blurb=blurb,hints=hints)
    q,new=bank.q(f"mix:{nm}",'in-the-mixer',f"Unscramble: {ph}",nm,p,diff=d,src=src(u),narr=blurb); n['mix']+=new
def up(s): return unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().upper().replace("'",'')
for nm,d in SS:
    w=up(nm.split()[-1]); ys=[y for y in L if nm in L[y]]
    q,new=bank.q(f"ss:{nm}",'shirt-swap',f"{len(w)}-letter surname on the back of the shirt",nm,{'len':len(w),'name':nm},diff=d,src=src(SRC[ys[-1]],f"Ballon d'Or {ys[-1]} shortlist")); n['ss']+=new
for p in WTB:
    pl={k:v for k,v in p.items() if k not in ('d','src')}
    q,new=bank.q(f"wtb:{p['name']}",'whos-that-baller','Guess the player from his career file',p['name'],pl,diff=p['d'],src=src(p['src']),narr=p['blurb']); n['wtb']+=new
bank.done(); print(n)
# Shirt Swap guess list: add the new surnames
path='/home/claude/shirt-swap.html'; s=open(path).read()
m=re.search(r'WORDS\s*=\s*(\{.*?\})(\s*[,;])', s, re.S); W=json.loads(m.group(1)); added=[]
for nm,_ in SS:
    w=up(nm.split()[-1])
    if w not in W[str(len(w))]: W[str(len(w))].append(w); added.append(w)
for k in W: W[k]=sorted(set(W[k]))
s=s[:m.start(1)]+json.dumps(W,separators=(',',':'))+s[m.end(1):]
open(path,'w').write(s); print('guess list added', added)
