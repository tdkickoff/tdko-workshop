"""Can every Tiki-Taka-Toe grid always be finished? (owner, 10 Dec 2026)
A right answer must never make the grid impossible: for EVERY square and EVERY player who fits it, the other eight squares
must still have a full set of different players. Also reports squares with fewer than 3 answers.
  python3 check_complete.py [first_no] [last_no]     (default: today's number to the end of the calendar)
Uses the same rules as the game (club x trophy = won it while at that club; leagues from the game's LEAGUES list)."""
import json, re, sys, datetime

HTML = open('/home/claude/tiki-taka-toe.html').read()
L = re.search(r'const LEAGUES = (\{.*?\});', HTML, re.S).group(1)
L = json.loads(re.sub(r'(\w+):\[', r'"\1":[', re.sub(r'/\*.*?\*/', '', L)).replace("'", '"'))
P = json.load(open('/home/claude/bank/tiki/players.json'))
t = open('/home/claude/tdko-site/data/tiki-taka-toe.js').read()
GRIDS = json.loads(t[t.index('{', t.index('TDKO_DATA')):t.rindex('}') + 1])['GRIDS']

def one(p, c):
    k, v = c[0], c[1]
    if k == 'club': return v in p['clubs']
    if k == 'nat': return v in p['nat']
    if k == 'league': return any(x in L[v] for x in p['clubs'])
    if k == 'hon': return bool(p[v])
def fits(p, a, b):
    for h, o in ((a, b), (b, a)):
        if h[0] == 'hon' and o[0] == 'club': return o[1] in p[h[1]]
    return one(p, a) and one(p, b)
def cells(g): return [[p['name'] for p in P if fits(p, r, c)] for r in g['r'] for c in g['c']]

def matchable(cs, used, skip):
    """a different player for every square except `skip`, none of them in `used` (simple augmenting-path matching)"""
    owner = {}
    def aug(i, seen):
        for n in cs[i]:
            if n in used or n in seen: continue
            seen.add(n)
            if n not in owner or aug(owner[n], seen): owner[n] = i; return True
        return False
    return all(aug(i, set()) for i in range(9) if i != skip)

def problems(g):
    cs = cells(g); out = []
    for s in range(9):
        for n in cs[s]:
            if not matchable(cs, {n}, s): out.append((s, n))
    return cs, out

if __name__ == '__main__':
    today = (datetime.date.today() - datetime.date(2026, 11, 16)).days + 1
    a = int(sys.argv[1]) if len(sys.argv) > 1 else today
    b = int(sys.argv[2]) if len(sys.argv) > 2 else len(GRIDS)
    bad = 0
    for no in range(a, b + 1):
        g = GRIDS[no - 1]; cs, pr = problems(g)
        thin = [i for i in range(9) if len(cs[i]) < 3]
        if pr or thin:
            bad += 1
            print(f"No. {no}: counts {[len(x) for x in cs]}")
            for s, n in pr: print(f"   dead end: {n} in {g['rl'][s // 3]} x {g['cl'][s % 3]}")
            for i in thin: print(f"   thin: {g['rl'][i // 3]} x {g['cl'][i % 3]} -> {cs[i]}")
    print('grids with problems:', bad, 'of', b - a + 1)
