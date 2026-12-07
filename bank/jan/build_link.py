import json,unicodedata,gen_link as g
pick=json.load(open('link_pick.json')); XI={X['id']:X for X in g.XI}
strip=lambda s:''.join(ch for ch in unicodedata.normalize('NFD',s) if unicodedata.category(ch)!='Mn').lower()
def P(n):
    parts=n.split(); al=[]
    if len(parts)>1:
        sur=strip(parts[-1]) if parts[-2].lower() not in ('van','de','di','der') else strip(' '.join(parts[-2:]))
        al.append(sur)
        if strip(n)!=n.lower(): al.append(strip(n))
    elif strip(n)!=n.lower(): al.append(strip(n))
    return [n,g.pos_of[n],g.nat_of[n],al]
out=[]
for i,c in enumerate(pick):
    path,xis=c['path'],[XI[x] for x in c['xis']]
    links=[]
    for b,X in zip(path[1:],xis):
        comp=X['comp'] if X['comp'].endswith('final') else X['comp']+' final'
        links.append(dict(p=P(b),t='club' if X['type']=='club' else 'intl',x=f"{X['team']} teammates ({X['year']} {comp})",src=X.get('url') or X['id']))
    clubs=sorted({X['team'] for X in g.XI if X['type']=='club' and any(n==path[0] for n,_,_ in X['players'])})
    f=sum(min(g.apps[n],4) for n in path[1:])/4
    d='e' if f>=3.25 else 'm' if f>=2.5 else 'h'
    out.append(dict(no=47+i,start=dict(p=P(path[0]),clubs=', '.join(clubs)),links=links,d=d))
json.dump(out,open('link_jan.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['no'],o['d'],o['start']['p'][0],'|',o['start']['clubs'],'|',' → '.join(l['p'][0]+f" ({l['p'][1][0]},{l['p'][2]}){l['p'][3]}" for l in o['links']))
