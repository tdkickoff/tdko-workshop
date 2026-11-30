"""30 Nov fixes: manager stints as 'from X to Y', colour-safe nickname options, look-alike-safe badge options, drop duplicates."""
import json, random, sqlite3, re, sys
sys.path.insert(0, '.'); from data import *
R = random.Random(20261201)
B = json.load(open('batch-final.json')); DUPS = set(json.load(open('dups.json')))
keep = [x for x in B if x['topic'] not in ('Managers', 'Nicknames', 'Badges')]

# ---- colours (home shirts) for nickname options
COL = {'red': {'Arsenal','Liverpool','Manchester United','Southampton','Nottingham Forest','Middlesbrough','Sunderland','Stoke City','Brentford','Bournemouth','Charlton Athletic','Swindon Town','Barnsley','Sheffield United'},
 'blue': {'Chelsea','Everton','Manchester City','Birmingham City','Cardiff City','Ipswich Town','Leicester City','Coventry City','Reading','Queens Park Rangers','Brighton & Hove Albion','Portsmouth','Huddersfield Town','Wigan Athletic','Sheffield Wednesday'},
 'white': {'Leeds United','Tottenham Hotspur','Fulham','Swansea City','Bolton Wanderers','Derby County','West Bromwich Albion','Newcastle United'},
 'claret': {'Aston Villa','West Ham United','Burnley','Bradford City'},
 'yellow': {'Norwich City','Watford','Hull City'},
 'hoops': {'Queens Park Rangers','Reading'}}
NCOL = {'The Blues':'blue','The Reds':'red','The Red Devils':'red','The Whites':'white','The Lilywhites':'white','The Clarets':'claret','The Sky Blues':'blue',
        'The Bluebirds':'blue','The Canaries':'yellow','The Hornets':'yellow','The Tigers':'yellow','The Hoops':'hoops','The Robins':'red','The Cherries':'red','The Magpies':'white'}
STRIPE_W = {'Sunderland','Sheffield United','Stoke City','Southampton','Brentford','Wigan Athletic','Brighton & Hove Albion','Huddersfield Town','Queens Park Rangers','Reading','Sheffield Wednesday','Arsenal'}
COL['white'] = COL['white'] | STRIPE_W
COL['red'] = COL['red'] | {'Crystal Palace'} | COL['claret']
YORKS = {'Leeds United','Sheffield United','Sheffield Wednesday','Huddersfield Town','Bradford City','Hull City','Middlesbrough'}
COL['tykes'] = YORKS; NCOL['The Tykes'] = 'tykes'
DROP_NICK = {'Birmingham City','Nottingham Forest'}   # same question text as Chelsea / Liverpool
NCLUBS = [c for c, _ in NICK]
for c, n in NICK:
    if c in DROP_NICK or f'nick:{c}' in DUPS: continue
    ex = set(SHARED.get(n, set())) | (COL[NCOL[n]] if n in NCOL else set())
    pool = [o for o in NCLUBS if o != c and o not in ex]; R.shuffle(pool)
    keep.append(dict(topic='Nicknames', key=f'nick:{c}', q=f"Which club is nicknamed '{n}'?", options=[c]+pool[:3], d='M', src='nick'))

# ---- badges: keep look-alikes out of each other's options
ROSE = {'Leeds United','Blackburn Rovers','Sheffield United','Huddersfield Town','Barnsley','Bradford City','Sheffield Wednesday','Hull City','Wigan Athletic','Blackpool'}
CLASH = {
 'Leeds United': ROSE, 'Blackburn Rovers': ROSE, 'Sheffield United': {'Leeds United','Blackburn Rovers'},
 'Bradford City': {'Tottenham Hotspur'}, 'Tottenham Hotspur': {'Bradford City','Bournemouth','Sunderland'},
 'Bournemouth': {'Tottenham Hotspur','Sunderland'},
 'Blackpool': {'Everton','Sunderland','Coventry City','Newcastle United'}, 'Everton': {'Blackpool','Sunderland','Coventry City','Newcastle United'},
 'Sunderland': {'Everton','Blackpool','Hull City','Barnsley'}, 'Hull City': {'Sunderland','Leicester City'},
 'Nottingham Forest': {'Wigan Athletic','West Bromwich Albion'}, 'Wigan Athletic': {'Nottingham Forest','West Bromwich Albion'},
 'West Bromwich Albion': {'Nottingham Forest','Wigan Athletic'},
 'Brentford': {'Watford'}, 'Sheffield Wednesday': {'Barnsley','Leeds United'}, 'Barnsley': {'Sunderland','Sheffield Wednesday'},
 'Crystal Palace': {'Brighton & Hove Albion','Swansea City','West Bromwich Albion','Bradford City','Tottenham Hotspur','Sheffield Wednesday'},
 'Brighton & Hove Albion': {'Swansea City','Crystal Palace'}, 'Swansea City': {'Brighton & Hove Albion','Crystal Palace'},
 'Coventry City': {'Everton','Blackpool','Newcastle United'}, 'Newcastle United': {'Everton','Blackpool','Coventry City'},
 'Derby County': {'Huddersfield Town'}, 'Ipswich Town': {'Watford'}, 'Watford': {'Ipswich Town','Derby County','Brentford'}}
BUILD = {'Everton','Blackpool','Sunderland','Coventry City','Newcastle United'}
BIRD = {'Crystal Palace','Brighton & Hove Albion','Swansea City','West Bromwich Albion','Bradford City','Tottenham Hotspur','Sheffield Wednesday'}
for c in BUILD: CLASH.setdefault(c, set()).update(BUILD - {c})
for c in BIRD: CLASH.setdefault(c, set()).add('Blackpool')
BCLUBS = [c for c, _ in BADGE]
for c, b in BADGE:
    pool = [o for o in BCLUBS if o != c and o not in CLASH.get(c, set()) and c not in CLASH.get(o, set())]; R.shuffle(pool)
    keep.append(dict(topic='Badges', key=f'badge:{c}', q=f"Which club's badge features {b}?", options=[c]+pool[:3], d='M', src='badge'))

# ---- managers: one question per stint
SEAS = list(MGR)
ALSO = {'Chelsea':{'André Villas-Boas','Graham Potter'},'Liverpool':{'Roy Hodgson'},'Manchester United':{'David Moyes'},
 'Tottenham Hotspur':{'Nuno Espírito Santo','Thomas Frank'},'Everton':{'Rafael Benítez'},'Leicester City':{'Claudio Ranieri','Steve Cooper','Nigel Pearson'},
 'Newcastle United':{'Steve McClaren'},'Aston Villa':{'Gérard Houllier','Rémi Garde'},'West Ham United':{'Julen Lopetegui'},'Wolverhampton Wanderers':{"Gary O'Neil"},
 'Crystal Palace':{'Ian Holloway','Frank de Boer'},'Fulham':{'Claudio Ranieri','Slaviša Jokanović'},'Sunderland':{'Dick Advocaat'},'Burnley':{'Vincent Kompany'},
 'Swansea City':{'Bob Bradley'},'Hull City':{'Mike Phelan'},'West Bromwich Albion':{'Alan Irvine'},'Southampton':{'Russell Martin','Ivan Jurić'},
 'Blackburn Rovers':{'Mark Hughes','Sam Allardyce'},'Bolton Wanderers':{'Sam Allardyce','Gary Megson'},'Burnley':{'Owen Coyle','Vincent Kompany'},
 'Manchester City':{'Mark Hughes'},'Queens Park Rangers':{'Neil Warnock'},'Fulham':{'Roy Hodgson','Claudio Ranieri','Slaviša Jokanović'},
 'Newcastle United':{'Sam Allardyce','Steve McClaren','Kevin Keegan'},'West Ham United':{'Alan Pardew','Harry Redknapp','Julen Lopetegui'},
 'Aston Villa':{"Martin O'Neill",'Steve Bruce','Gérard Houllier','Rémi Garde'},'Crystal Palace':{'Neil Warnock','Ian Holloway','Frank de Boer'},
 'Sunderland':{'Dick Advocaat','Roy Keane'},'Leeds United':{'Neil Warnock'},'Wigan Athletic':{'Steve Bruce'},'Birmingham City':{'Steve Bruce'}}
ever = {}
for s, m in MGR.items():
    for c, w in m.items(): ever.setdefault(c, set()).add(w)
stints = []
for c in sorted(ever):
    cur = None
    for i, s in enumerate(SEAS):
        w = MGR[s].get(c)
        if cur and w == cur[2] and cur[3] == i - 1: cur[1] = s; cur[3] = i
        else:
            if cur: stints.append(cur[:3] + [cur[4]])
            cur = [s, s, w, i, c] if w else None
    if cur: stints.append(cur[:3] + [cur[4]])
# Burnley: Dyche was in charge throughout 2015-16 (Championship) too, so his two Premier League runs join up
bur = [x for x in stints if x[3] == 'Burnley' and x[2] == 'Sean Dyche']
if len(bur) == 2: stints.remove(bur[1]); bur[0][1] = bur[1][1]
# bank duplicates: same club with the same manager already asked
con = sqlite3.connect('/home/claude/db/tdko.db'); bank = []
for e, p in con.execute('select ext_id,payload from fact_question'):
    p = json.loads(p)
    if 'options' in p: bank.append((p['q'], p['options'][0]))
def in_bank(club, who):
    short = club.replace(' City','').replace(' United','').replace(' Hotspur','').replace(' & Hove Albion','')
    return any(a == who and re.match(rf'Who managed {re.escape(club)} from', q) for q, a in bank)
dropped = []
for s1, s2, who, c in stints:
    if in_bank(c, who): dropped.append(f'{c}: {who}'); continue
    i1, i2 = SEAS.index(s1), SEAS.index(s2)
    others = {w for s in SEAS[i1:i2+1] for cc, w in MGR[s].items() if cc != c}
    pool = sorted(others - ever[c] - ALSO.get(c, set())); R.shuffle(pool)
    if len(pool) < 3:
        others = {w for m in MGR.values() for w in m.values()}; pool = sorted(others - ever[c] - ALSO.get(c, set())); R.shuffle(pool)
    d = 'M' if int(s1[:4]) <= 2019 else 'E'
    if s1 == s2: q = f'Who was in charge of {c} at the end of the {s1} Premier League season?'; key = f'mgr:{s1}:{c}'
    else: q = f'Who managed {c} in every season from {s1} to {s2}?'; key = f'mgr:{s1}-{s2}:{c}'
    keep.append(dict(topic='Managers', key=key, q=q, options=[who]+pool[:3], d=d, src='mgr'))
for x in keep: assert len(set(x['options'])) == 4 and len(x['options']) == 4, x
qs = [x['q'] for x in keep]; assert len(qs) == len(set(qs)), [q for q in qs if qs.count(q) > 1]
json.dump(keep, open('batch-final.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(keep), Counter(x['d'] for x in keep)); print(Counter(x['topic'] for x in keep)); print('dropped as bank dups:', dropped)
for x in keep:
    if x['topic'] == 'Managers' and '-' in x['key'].split(':')[1]: print(x['q'], x['options'])
