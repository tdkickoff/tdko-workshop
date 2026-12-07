"""Link Up Play No. 47–60 from approved Squad Goals XIs: each link = both players started that final (same method as the December batch).
Only finals already played as Squad Goals before that day are used, so no chain gives away a coming XI."""
import sqlite3,json,collections,random,unicodedata,sys
sys.path.insert(0,'/home/claude/db'); import bank
c=sqlite3.connect('/home/claude/db/tdko.db')
NAT=dict(bank.CODES); NAT.update({'GEO':'Georgia','ECU':'Ecuador','RUS':'Russia','BRA':'Brazil','MAR':'Morocco','CRO':'Croatia','GAB':'Gabon','ALG':'Algeria','URU':'Uruguay','ARG':'Argentina','CIV':'Ivory Coast','TOG':'Togo','GHA':'Ghana','SEN':'Senegal','CMR':'Cameroon','MLI':'Mali','NGA':'Nigeria','KOR':'South Korea','JPN':'Japan','USA':'United States','CAN':'Canada','COL':'Colombia','CHI':'Chile','PAR':'Paraguay','MEX':'Mexico','HON':'Honduras','JAM':'Jamaica','BRB':'Barbados','UZB':'Uzbekistan','YUG':'Yugoslavia','NIR':'Northern Ireland','ALB':'Albania','EGY':'Egypt','TUR':'Turkey','SUI':'Switzerland','AUT':'Austria','SRB':'Serbia','UKR':'Ukraine','GRE':'Greece','ISL':'Iceland','SVK':'Slovakia','SVN':'Slovenia','BIH':'Bosnia and Herzegovina','CZE':'Czech Republic','SCO':'Scotland','WAL':'Wales','IRL':'Republic of Ireland','NOR':'Norway','SWE':'Sweden','DEN':'Denmark','FIN':'Finland','POL':'Poland','BEL':'Belgium','HUN':'Hungary','ROU':'Romania','BUL':'Bulgaria','TCH':'Czechoslovakia','FRG':'West Germany','URS':'Soviet Union','ZAM':'Zambia','CPV':'Cape Verde','GUI':'Guinea','COD':'DR Congo','BFA':'Burkina Faso','ANG':'Angola','TUN':'Tunisia','IRN':'Iran','AUS':'Australia','NZL':'New Zealand','PER':'Peru','VEN':'Venezuela','CRC':'Costa Rica','TRI':'Trinidad and Tobago','ARM':'Armenia','MNE':'Montenegro','MKD':'North Macedonia','ISR':'Israel','KOS':'Kosovo','LUX':'Luxembourg','ZIM':'Zimbabwe','GNB':'Guinea-Bissau','RSA':'South Africa','KEN':'Kenya','BOL':'Bolivia','PAN':'Panama','SLE':'Sierra Leone','BEN':'Benin','EQG':'Equatorial Guinea','COG':'Congo','MOZ':'Mozambique','LBR':'Liberia','CUW':'Curaçao','SUR':'Suriname','GUF':'French Guiana','MTQ':'Martinique','GLP':'Guadeloupe','NCL':'New Caledonia','DOM':'Dominican Republic','KSA':'Saudi Arabia','QAT':'Qatar','UAE':'United Arab Emirates','CHN':'China','BLR':'Belarus'})
POS={**{k:'Goalkeeper' for k in ['GK']},**{k:'Defender' for k in 'CB LB RB LWB RWB SW'.split()},**{k:'Midfielder' for k in 'CM DM AM LM RM MF'.split()},**{k:'Forward' for k in 'ST CF LW RW LF RF FW SS'.split()}}
TEAMNAT={}
XI=[]   # dict(id, label_team, comp, year, players:[(name,poscat,nat)], day)
for ext,p,day in c.execute("""select q.ext_id,q.payload,(select min(d.day_no) from fact_schedule s join dim_date d using(date_key) where s.question_id=q.question_id)
    from fact_question q where game_id=5 and status='approved'"""):
    p=json.loads(p); pl=[]
    for row in p['rows']:
        for n,pos,tag in row:
            nat=NAT.get(tag,tag) if p['type']=='club' else p['team']
            pl.append((n,POS[pos],nat))
    comp=p['comp'] if p['comp'].lower().endswith('final') else p['comp']+' final'
    XI.append(dict(id=ext,team=p['team'],type=p['type'],comp=comp,year=p['year'],players=pl,day=day or 10**6))
from link_extra import EXTRA
for E in EXTRA: XI.append(dict(E,day=0))
miss={x[2] for X in XI for x in X['players'] if len(x[2])==3 and x[2].isupper()}
if miss: print('unknown codes',miss)
apps=collections.Counter(n for X in XI for n,_,_ in X['players'])
poscnt=collections.defaultdict(collections.Counter)
nat_of={}
for X in XI:
    for n,pc,nat in X['players']: poscnt[n][pc]+=1; nat_of.setdefault(n,nat)
pos_of={n:cn.most_common(1)[0][0] for n,cn in poscnt.items()}
def ok_link(X,a,b):
    # b is identifiable in X from its clue (position + nationality), a excluded
    return not any(n not in (a,b) and pos_of[n]==pos_of[b] and nat_of[n]==nat_of[b] for n,_,_ in X['players'])

used_starts={json.loads(p)['start']['p'][0] for (p,) in c.execute("select payload from fact_question where game_id=6")}
prev_links=collections.Counter(l['p'][0] for (p,) in c.execute("select payload from fact_question where game_id=6") for l in json.loads(p)['links'])
def chains(start,maxday,rng):
    out=[]
    def dfs(path,xis):
        if len(path)==5:
            ts={X['type'] for X in xis}
            if len(ts)==2: out.append((list(path),list(xis)))
            return
        a=path[-1]; opts=[]
        for X in XI:
            if X['day']>=maxday or X in xis or not any(n==a for n,_,_ in X['players']): continue
            for b,_,_ in X['players']:
                if b in path or apps[b]<2 and len(path)<4: continue
                if apps[b]<2: continue
                if ok_link(X,a,b): opts.append((X,b))
        rng.shuffle(opts)
        for X,b in opts[:10]:
            path.append(b); xis.append(X); dfs(path,xis); path.pop(); xis.pop()
            if len(out)>120: return
    dfs([start],[]); return out
def fame(n): return apps[n]
if __name__=='__main__':
    rng=random.Random(7); pcount=collections.Counter(); xcount=collections.Counter(); picked=[]
    starts=[n for n in apps if apps[n]>=2 and n not in used_starts]
    print('fresh starts',starts)
    for no in range(47,61):
        best=None
        for s in starts:
            if any(s==p[0][0] for p in picked) or pcount[s]>=1: continue
            for path,xis in chains(s,no,rng):
                if any(pcount[n]>=2 for n in path) or any(xcount[X['id']]>=3 for X in xis): continue
                if len({X['team'] for X in xis})<3: continue
                sc=sum(min(fame(n),4) for n in path)-sum(prev_links[n]*1.5 for n in path[1:])+rng.random()
                if not best or sc>best[0]: best=(sc,path,xis)
        if not best: print(no,'none'); continue
        _,path,xis=best; picked.append((path,xis,no))
        for n in path: pcount[n]+=1
        for X in xis: xcount[X['id']]+=1
        print(no,' → '.join(path)); print('    ',' | '.join(f"{X['team']} {X['year']}" for X in xis))
    json.dump([dict(no=no,path=p,xis=[X['id'] for X in x]) for p,x,no in picked],open('link_pick.json','w'),ensure_ascii=False)
