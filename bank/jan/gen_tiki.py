"""Tiki-Taka-Toe grids No. 29–60 (Mon 14 Dec 2026 – Thu 14 Jan 2027), built from bank/tiki/players.json with the game's own rules (check_grids.fits).
Smallest square needs at least 4 players Mon–Thu, 3 Fri–Sun (tougher at the weekend). Avoids categories used a lot in the previous 7 days."""
import json,random,sys,datetime,collections
sys.path.insert(0,'/home/claude/bank/tiki')
from check_grids import P,fits,L
s=open('/home/claude/tdko-site/data/tiki-taka-toe.js').read(); OLD=json.loads(s[s.index('{'):s.rindex('}')+1])['GRIDS']
LAB={'hon':{'C':'Won the Champions League','W':'Won the World Cup','B':"Won the Ballon d'Or",'G':'Premier League Golden Boot'},'league':{'MLS':'Played in MLS','ITA':'Played in Serie A','SAU':'Played in the Saudi Pro League'}}
lab=lambda c: LAB[c[0]][c[1]] if c[0] in LAB else c[1]
CLUBS=['Real Madrid','Barcelona','AC Milan','Bayern Munich','Liverpool','Chelsea','Manchester United','Inter','Juventus','Paris Saint-Germain','Manchester City','Ajax','Arsenal','Tottenham','Borussia Dortmund','Aston Villa','Marseille','Porto']
NATS=['Spain','Brazil','England','Italy','Germany','Argentina','France','Netherlands','Portugal']
COLS=[('hon','C'),('hon','W'),('hon','B'),('hon','G'),('league','MLS'),('league','ITA'),('league','SAU')]+[('nat',n) for n in NATS]+[('club',c) for c in CLUBS]
RANK={p['name']:(1 if p.get('partial') else 0, k) for k,p in enumerate(P)}
ITA_CLUBS=set(L['ITA']); 
def bad_pair(a,b):
    if a==b: return True
    if a[0]=='nat' and b[0]=='nat': return True
    if a[0]=='league' and b[0]=='league': return True
    for x,y in ((a,b),(b,a)):
        if x[0]=='league' and y[0]=='club' and y[1] in L[x[1]]: return True
    return False
def cell(r,c): return [p['name'] for p in P if fits(p,r,c)]
CACHE={}
def cnt(r,c):
    k=(tuple(r),tuple(c)) if tuple(r)<=tuple(c) else (tuple(c),tuple(r))
    if k not in CACHE: CACHE[k]=cell(r,c)
    return CACHE[k]
def assign(rows,cols):
    C=[sorted(cnt(r,c),key=lambda n:RANK[n])[:20] for r in rows for c in cols]
    order=sorted(range(9),key=lambda k:len(C[k])); best=[None,None]
    def dfs(i,used,cost,asg):
        if best[0] is not None and cost>=best[0]: return
        if i==9: best[0]=cost; best[1]=dict(asg); return
        k=order[i]
        for n in C[k]:
            if n in used: continue
            asg[k]=n; dfs(i+1,used|{n},cost+RANK[n][0]*1000+RANK[n][1],asg)
    dfs(0,frozenset(),0,{})
    return [best[1][k] for k in range(9)] if best[1] else None
rng=random.Random(2027)
LAUNCH=datetime.date(2026,11,16)
hist=[ [tuple(c) for c in g['r']+g['c']] for g in OLD]
out=[]
for no in range(29,61):
    d=LAUNCH+datetime.timedelta(no-1); wd=d.weekday()
    need=4 if wd<=3 else 3
    recent=collections.Counter(c for h in hist[-7:] for c in h)
    best=None
    for _ in range(25000):
        rows=[('club',c) for c in rng.sample(CLUBS[:13],3)] if rng.random()<.8 else [('club',c) for c in rng.sample(CLUBS[:13],2)]+[('nat',rng.choice(NATS[:7]))]
        cols=rng.sample(COLS,3)
        if any(bad_pair(r,c) for r in rows for c in cols) or len(set(rows+cols))<6: continue
        if any(recent[c]>=4 for c in rows+cols): continue
        if any(len(set(rows)&set(h[:3]))>=2 for h in hist[-6:]): continue   # never the same pair of rows within 6 days
        ns=[len(cnt(r,c)) for r in rows for c in cols]
        if min(ns)<need or max(ns)>90: continue
        if sum(1 for c in cols if c[0]=='hon')>2: continue
        # prefer variety: penalise anything used in the last 7 days, aim the smallest square near the target
        sc=sum(recent[c] for c in rows+cols)*3+abs(min(ns)-need-1)+rng.random()
        if best is None or sc<best[0]: best=(sc,rows,cols,ns)
    _,rows,cols,ns=best
    ex=assign(rows,cols)
    assert ex, no
    g={'r':[list(r) for r in rows],'c':[list(c) for c in cols],'rl':[lab(r) for r in rows],'cl':[lab(c) for c in cols],'ex':ex,'n':ns,'date':d.isoformat()}
    out.append(g); hist.append([tuple(c) for c in rows+cols])
    print(no,d.strftime('%a %d %b'),'|',', '.join(g['rl']),'×',', '.join(g['cl']),'| min',min(ns),'max',max(ns))
json.dump(out,open('/home/claude/bank/jan/tiki_29_60.json','w'),ensure_ascii=False,indent=1)
