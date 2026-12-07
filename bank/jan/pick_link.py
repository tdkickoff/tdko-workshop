import gen_link as g, random, collections, json, sys
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 11)
P={}
starts=[n for n in g.apps if g.apps[n]>=2 and n not in g.used_starts]
for md in (47,52,57,61):
    for s in starts:
        for _ in range(2):
            for path,xis in g.chains(s,md,rng): P.setdefault(tuple(path),(path,xis))
P=list(P.values()); print('pool',len(P))
picked=[]; pc=collections.Counter(); ec=set(); xc=collections.Counter(); sc_=set()
def score(p,x):
    s=sum(min(g.apps[n],4) for n in p)-sum(pc[n]*5 for n in p)-sum(xc[X['id']]*2 for X in x)-sum(g.prev_links[n] for n in p[1:])
    return s+len({X['team'] for X in x})*1.5+len({X['comp'] for X in x})+rng.random()
for i in range(14):
    cands=[(score(p,x),p,x) for p,x in P if max(X['day'] for X in x)<i+47 and p[0] not in sc_ and pc[p[0]]==0 and all(pc[n]<3 for n in p[1:]) and len({X['team'] for X in x})>=3 and not any((a,b) in ec or (b,a) in ec for a,b in zip(p,p[1:]))]
    s,p,x=max(cands,key=lambda t:t[0]); picked.append((p,x)); sc_.add(p[0])
    for n in p: pc[n]+=1
    for a,b in zip(p,p[1:]): ec.add((a,b))
    for X in x: xc[X['id']]+=1
    print(i+47,round(s,1),' → '.join(p)); print('      ',' | '.join(f"{X['team']} {X['comp'].replace(' final','')} {X['year']}" for X in x))
json.dump([dict(path=p,xis=[X['id'] for X in x]) for p,x in picked],open('link_pick.json','w'),ensure_ascii=False)
