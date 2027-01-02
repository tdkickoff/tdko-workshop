"""Tiki-Taka-Toe stats grid from one round of Stats Hub match data (Day 12 format, see bank/themes/PLAN.md).

  python3 make_grid.py <raw.json> <day no> <set> [club,club,club]

raw.json: {"competition","round","dates","matches":[getMatchDetails(include players, allPlayers) result + "url"]}, every match of the round.
Writes bank/stats/grids/<no>.json as status 'draft'. The owner signed off the format on <date in APPROVED>; once bank/stats/APPROVED
exists, grids that pass every check here are written as 'approved' and go live with the next build (data/tiki-stats.js).

Rows: three clubs that played that round. Columns: three stats; a square is the club's top player for that stat in that game
(ties all count), or a plain threshold (e.g. played the full 90). Every player who played that round is in the guess list, so a
real but wrong name costs a life; a name that didn't play costs nothing.
"""
import json, sys, os, random, itertools, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
# column library: key -> (header, "didn't ..." phrase used when a guess misses, kind). kind 'top' = club's top for that stat (> 0).
COLS = {
  'top_ga':  ('Most G/A',        'have the most goals + assists for {club}', 'top'),
  'top_xg':  ('Highest xG',      'have the highest xG for {club}', 'top'),
  'top_sot': ('Most on target',  'have the most shots on target for {club}', 'top'),
  'top_sh':  ('Most shots',      'have the most shots for {club}', 'top'),
  'top_xa':  ('Highest xA',      'have the highest xA for {club}', 'top'),
  'top_tk':  ('Most tackles',    'make the most tackles for {club}', 'top'),
  'top_sv':  ('Most saves',      'make the most saves for {club}', 'top'),
  'scored':  ('Scored',          'score', 'min'),
  'sot1':    ('On target',       'have a shot on target', 'min'),
  'booked':  ('Booked',          'get booked', 'min'),
  'full90':  ('Played 90',       'play the full 90 minutes', 'min'),
  # the owner's themed rotation from Fri 15 Jan 2027 (PLAN.md): each square = one of his club's top TWO for that stat (ties count).
  # With a club's top one only, one forward usually tops xG, G/A and shots on target together and the grid dead-ends (0 of 1,140 club
  # trios worked on PL round 14); with the top two, 84 did, at 2-7 answers a square.
  't2_xg':   ('Top 2 xG',        "rank in {club}'s top two for xG", 'top'),
  't2_ga':   ('Top 2 G/A',       "rank in {club}'s top two for goals + assists", 'top'),
  't2_sot':  ('Top 2 on target', "rank in {club}'s top two for shots on target", 'top'),
  't2_kp':   ('Top 2 key passes',"rank in {club}'s top two for key passes", 'top'),
  't2_xa':   ('Top 2 xA',        "rank in {club}'s top two for xA", 'top'),
  't2_pc':   ('Top 2 passes',    "rank in {club}'s top two for passes completed", 'top'),
  't2_tk':   ('Top 2 tackles',   "rank in {club}'s top two for tackles", 'top'),
  't2_dw':   ('Top 2 duels won', "rank in {club}'s top two for duels won", 'top'),
  't2_int':  ('Top 2 interceptions', "rank in {club}'s top two for interceptions", 'top'),
}
# sets (Tue 'attacking', Fri 'allround'): chosen so that no right answer can leave the grid impossible (10 Dec 2026). Sets where
# one player often tops two columns for his club (xG, G/A and shots on target) dead-end, so each set mixes attack, defence and keeper.
# very short definitions, shown when a player taps a stat column
DEFS = {'top_ga': 'Goals plus assists. Top for his club in that game',
  'top_xg': 'Expected goals: the quality of his chances. Top for his club in that game',
  'top_sot': 'Shots on target. Top for his club in that game',
  'top_sh': 'All shots, on or off target. Top for his club in that game',
  'top_xa': 'Expected assists: the quality of chances he set up. Top for his club in that game',
  'top_tk': 'Tackles made. Top for his club in that game',
  'top_sv': 'Saves made. Top for his club in that game (usually the keeper)',
  'scored': 'Scored at least one goal in that game',
  'sot1': 'Had at least one shot on target in that game',
  'booked': 'Shown a yellow card in that game',
  'full90': 'On the pitch for the full 90 minutes',
  't2_xg': "Expected goals. One of his club's top two in that game", 't2_ga': "Goals plus assists. One of his club's top two in that game",
  't2_sot': "Shots on target. One of his club's top two in that game", 't2_kp': "Passes that set up a shot. One of his club's top two in that game",
  't2_xa': "Expected assists. One of his club's top two in that game", 't2_pc': "Passes completed. One of his club's top two in that game",
  't2_tk': "Tackles made. One of his club's top two in that game", 't2_dw': "Duels won. One of his club's top two in that game",
  't2_int': "Interceptions. One of his club's top two in that game"}
SETS = {'attacking': ['top_xg', 'top_tk', 'top_sv'], 'allround': ['sot1', 'booked', 'top_sv'],   # Tue / Fri until Thu 14 Jan
        # from Fri 15 Jan: Tue/Fri attacking, Wed/Sat midfield, Thu/Sun defending, Mon one of them over the season so far
        'att2': ['t2_xg', 't2_ga', 't2_sot'], 'mid2': ['t2_kp', 't2_xa', 't2_pc'], 'def2': ['t2_tk', 't2_dw', 't2_int']}

LEAGUE_PAGES = {'premier-league': 'england/premier-league'}

def players(raw):
    out, seen = [], set()
    for m in raw['matches']:
        names = {m['data']['homeTeam']['id']: m['data']['homeTeam']['name'], m['data']['awayTeam']['id']: m['data']['awayTeam']['name']}
        for side in ('home', 'away'):
            t = m['players'][side]
            club = names.get(t['teamId']) or (m['data']['homeTeam']['name'] if side == 'home' else m['data']['awayTeam']['name'])
            for r in t['rows']:
                g = r.get('goals', 0); a = r.get('assists', 0)
                st = dict(ga=g + a, scored=g, xg=r.get('xG', 0), sot=r.get('shotsOnTarget', 0), sh=r.get('shots', 0), xa=r.get('xA', 0),
                          tk=r.get('tackles', 0), sv=r.get('saves', 0), kp=r.get('keyPasses', 0), pc=r.get('passesCompleted', 0),
                          dw=r.get('duelsWon', 0), int=r.get('interceptions', 0), full90=1 if r.get('minutes', 0) >= 90 else 0,
                          sot1=1 if r.get('shotsOnTarget', 0) else 0, booked=1 if r.get('yellowCards', 0) else 0)
                assert r['name'] not in seen, ('two players with one name', r['name'])   # the game matches guesses by name
                seen.add(r['name'])
                out.append(dict(name=r['name'], clubs=[club], nat=[], C=[], W=[], B=[], G=[], st=st, lg=m['data']['competition']['name'],
                                have={k for k in ('keyPasses', 'passesCompleted', 'duelsWon', 'interceptions') if k in r}))   # added by grab_players.py
    for club in {p['clubs'][0] for p in out}:
        mine = [p for p in out if p['clubs'][0] == club]
        for k in ('ga', 'xg', 'sot', 'sh', 'xa', 'tk', 'sv'):
            top = max(p['st'][k] for p in mine)
            for p in mine: p['st']['top_' + k] = 1 if top > 0 and p['st'][k] == top else 0
        for k in ('xg', 'ga', 'sot', 'kp', 'xa', 'pc', 'tk', 'dw', 'int'):   # top two (every player on either of the two highest values > 0)
            two = sorted({p['st'][k] for p in mine if p['st'][k] > 0}, reverse=True)[:2]
            for p in mine: p['st']['t2_' + k] = 1 if p['st'][k] in two else 0
    return out

def players_season(raw, cols):
    """Monday grids: season-so-far leaders per club (grab_season.py). A square = one of the club's top two for that stat this season (ties count).
    Only clubs with every stat of the set, and no list cut inside a tie, can be rows. Guess list = every player in those lists."""
    need = [c[3:] for c in cols]; out = {}
    for club, t in raw['teams'].items():
        if not all(k in t and not t[k]['cut'] for k in need): continue
        for k in need:
            two = sorted({v for _, v, _ in t[k]['rows'] if v > 0}, reverse=True)[:2]
            for name, v, _ in t[k]['rows']:
                p = out.setdefault(name, dict(name=name, clubs=[club], nat=[], C=[], W=[], B=[], G=[], st={}))
                assert p['clubs'] == [club], ('two players with one name', name)
                p['st']['t2_' + k] = max(p['st'].get('t2_' + k, 0), 1 if v in two else 0)
    for p in out.values():
        for c in cols: p['st'].setdefault(c, 0)
    return list(out.values())

def cells(P, rows, cols):
    return [[p['name'] for p in P if p['clubs'][0] == r and p['st'][c] >= 1] for r in rows for c in cols]

def examples(cs):
    """one different player per square (a full grid must be possible), most-constrained square first; None if impossible"""
    order = sorted(range(9), key=lambda i: len(cs[i]))
    def go(k, used, ex):
        if k == 9: return ex
        i = order[k]
        for n in cs[i]:
            if n not in used:
                r = go(k + 1, used | {n}, {**ex, i: n})
                if r: return r
        return None
    ex = go(0, frozenset(), {})
    return [ex[i] for i in range(9)] if ex else None

def finishable(cs, n, s):
    """after player n goes in square s, can the other eight still each get a different player? (augmenting-path matching)"""
    owner = {}
    def aug(i, seen):
        for m in cs[i]:
            if m == n or m in seen: continue
            seen.add(m)
            if m not in owner or aug(owner[m], seen): owner[m] = i; return True
        return False
    return all(aug(i, set()) for i in range(9) if i != s)

def build(raw, no, setname, rows=None):
    cols = SETS[setname]; season = raw.get('kind') == 'season'
    P = players_season(raw, cols) if season else players(raw)
    # per-player stats (grab_players.py): a club can only be a row once every one of its players has them, or a top two could be wrong
    NEEDS = {'t2_kp': 'keyPasses', 't2_pc': 'passesCompleted', 't2_dw': 'duelsWon', 't2_int': 'interceptions'}
    need = {NEEDS[c] for c in cols if c in NEEDS}
    clubs = sorted({p['clubs'][0] for p in P if season or all(need <= q['have'] for q in P if q['clubs'][0] == p['clubs'][0])})
    if rows: assert all(c in clubs for c in rows), ('no per-player figures yet for', [c for c in rows if c not in clubs])
    rnd = random.Random(f'tiki-stats-{no}')
    if rows: options = [tuple(rows)]
    else:
        options = list(itertools.combinations(clubs, 3)); rnd.shuffle(options)
        lg = {p['clubs'][0]: p.get('lg') for p in P}
        if len(set(lg.values())) > 1: options = [o for o in options if len({lg[c] for c in o}) > 1]   # weekends: clubs from at least two leagues (owner, 13 Dec 2026)
        # prefer grids with more answers per square (easier to fill), never a square with none
        options = sorted(options, key=lambda o: -min(len(c) for c in cells(P, o, cols)))
    # A right answer must never leave the grid impossible (owner, 10 Dec 2026): for every square and every player who fits it,
    # the other eight squares must still have a full set of different players.
    def clean(cs): return all(cs) and all(finishable(cs, n, s) for s in range(9) for n in cs[s])
    if not rows: options = [o for o in options if clean(cells(P, o, cols))]
    for o in options:
        cs = cells(P, o, cols)
        if clean(cs) and (ex := examples(cs)): break
    else: raise SystemExit('no grid from those clubs can always be finished')
    if season: label, comp, src = raw['label'], raw['label'].split(' season')[0], [dict(title=f"{c}: Stats Hub season leaders", url=f"https://www.statshub.com/leagues/{LEAGUE_PAGES.get(raw['stageId'].split('.')[0], '')}") for c in o]
    else:
        comps = sorted({m['data']['competition']['name'] for m in raw['matches']})
        comp = comps[0] if len(comps) == 1 else 'Six leagues'
        label = f"{comp} gameweek {raw['round']}" if len(comps) == 1 else 'Last round in ' + ', '.join(comps)
        src = [dict(title=f"{m['data']['homeTeam']['name']} {m['score']['final']} {m['data']['awayTeam']['name']} ({m['data']['competition']['name']})", url=m.get('url')) for m in raw['matches']]
    G = dict(kind='stat', no=no, set=setname, comp=comp, label=label, dates=raw.get('dates', ''), season=season,
             r=[['club', c] for c in o], c=[['stat', k, 1] for k in cols], rl=list(o), cl=[COLS[k][0] for k in cols],
             sw={k: COLS[k][1] for k in cols}, cd={k: DEFS[k] for k in cols}, ex=ex, P=[{k: v for k, v in p.items() if k not in ('have', 'lg')} for p in P],
             src=src,
             squares=[len(c) for c in cs], answers=cs)
    return G

if __name__ == '__main__':
    raw = json.load(open(sys.argv[1])); no = int(sys.argv[2]); setname = sys.argv[3]
    rows = sys.argv[4].split(',') if len(sys.argv) > 4 else None
    if raw.get('kind') != 'season': assert len(raw['matches']) >= 2 and all(m['data']['matches']['status'] == 'finished' for m in raw['matches']), 'a match not finished'
    G = build(raw, no, setname, rows)
    G['status'] = 'approved' if os.path.exists(f'{HERE}/APPROVED') else 'draft'
    G['built'] = datetime.date.today().isoformat()
    # level by day (owner, 13 Dec 2026): Mon and Tue Medium, Wed and Thu Hard, Fri-Sun Super hard (any six-league grid is Super hard)
    wd = (datetime.date(2026, 11, 16) + datetime.timedelta(days=no - 1)).weekday()
    G['level'] = 'Super hard' if G['comp'] == 'Six leagues' or wd >= 4 else 'Hard' if wd in (2, 3) else 'Medium'
    os.makedirs(f'{HERE}/grids', exist_ok=True)
    json.dump(G, open(f'{HERE}/grids/{no}.json', 'w'), ensure_ascii=False, indent=0)
    print(f"No. {no} {setname}: {G['rl']} x {G['cl']} squares {G['squares']} {G['status']}")
