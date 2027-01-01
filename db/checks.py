"""Bank checks, run before every go-live. All SQL against tdko.db (or TDKO_DB, e.g. a copy for a dry run).
1. Reuse: no question scheduled again too soon in the same game (Fast Break 42 days / 6 weeks, other games 182 days / 6 months: scheduler.GAP).
2. Clash: small-pool games must not share an answer on the same day (Who's That Baller, In The Mixer, Shirt Swap, Offside odd one out, Top Four).
3. Gaps: every game has a puzzle for every day up to its last scheduled day."""
import sqlite3, sys
import os
c=sqlite3.connect(os.environ.get('TDKO_DB','/home/claude/db/tdko.db')); bad=0
# days before a game went public were never shown, so they don't count as a use
FROM={'ranked-highly':'2026-11-19','clean-sweep':'2026-11-23','cup-run':'2026-11-23'}
c.execute('CREATE TEMP TABLE live_from(slug TEXT PRIMARY KEY, d TEXT)'); c.executemany('INSERT INTO live_from VALUES(?,?)',FROM.items())
print('1. Reuse too soon (Fast Break 6 weeks, other games 6 months: scheduler.GAP)')
for r in c.execute('''SELECT g.name, q.answer, a.date, b.date FROM fact_schedule s1 JOIN fact_schedule s2 ON s1.question_id=s2.question_id AND s1.date_key<s2.date_key
    JOIN dim_date a ON a.date_key=s1.date_key JOIN dim_date b ON b.date_key=s2.date_key JOIN fact_question q ON q.question_id=s1.question_id JOIN dim_game g ON g.game_id=s1.game_id
    WHERE julianday(b.date)-julianday(a.date) < (CASE g.slug WHEN 'fast-break' THEN 42 ELSE 182 END) AND a.date >= COALESCE((SELECT d FROM live_from WHERE slug=g.slug),'2026-11-16')'''): bad+=1; print('  ',r)
print('2. Same-day answer clash (small-pool games)')
for r in c.execute('''WITH x AS (SELECT s.date_key, g.slug, p.name FROM fact_schedule s JOIN dim_game g USING(game_id) JOIN bridge_question_player b ON b.question_id=s.question_id
      JOIN dim_player p USING(player_id) WHERE b.role IN ('answer','in_list') AND g.slug IN ('whos-that-baller','in-the-mixer','shirt-swap','offside','top-four'))
    SELECT d.date, x1.name, x1.slug, x2.slug FROM x x1 JOIN x x2 ON x1.date_key=x2.date_key AND x1.name=x2.name AND x1.slug<x2.slug JOIN dim_date d ON d.date_key=x1.date_key ORDER BY 1'''):
    bad+=1; print('  ',r)
print('3. Schedule gaps')
for g,lo,hi,n in c.execute('''SELECT g.name, MIN(d.day_no), MAX(d.day_no), COUNT(DISTINCT d.day_no) FROM fact_schedule s JOIN dim_date d USING(date_key) JOIN dim_game g USING(game_id) GROUP BY 1'''):
    if hi-lo+1!=n: bad+=1; print('  ',g,'missing days between',lo,hi)
    else: print(f'   {g}: No. {lo}-{hi} complete')
# Shirt Swap: every answer surname must be a valid guess (in the game's squad list), or players could never type it
def shirt_swap_words():
    import re, json, unicodedata, sqlite3, os
    s = open('/home/claude/shirt-swap.html').read()
    W = json.loads(re.search(r'WORDS\s*=\s*(\{.*?\})\s*[,;]', s, re.S).group(1))
    c = sqlite3.connect(os.environ.get('TDKO_DB', '/home/claude/db/tdko.db')); bad = []
    for (p,) in c.execute("SELECT payload FROM fact_question q JOIN dim_game g USING(game_id) WHERE g.slug='shirt-swap' AND q.status<>'retired'"):
        p = json.loads(p); w = unicodedata.normalize('NFD', p['name'].split()[-1]).encode('ascii', 'ignore').decode().upper().replace("'", '')
        if w not in W[str(p['len'])]: bad.append(p['name'])
    print('Shirt Swap answers missing from the guess list:', bad or 'none')
    return not bad
if not shirt_swap_words(): bad += 1
# drafts must never reach the live games: nothing on the calendar may be unapproved
def no_scheduled_drafts():
    import sqlite3, os
    c = sqlite3.connect(os.environ.get('TDKO_DB', '/home/claude/db/tdko.db'))
    n = c.execute("SELECT COUNT(*) FROM fact_schedule s JOIN fact_question q USING(question_id) WHERE q.status<>'approved'").fetchone()[0]
    print('Unapproved puzzles on the calendar:', n or 'none'); return n == 0
if not no_scheduled_drafts(): bad += 1
# Tiki-Taka-Toe: no right answer may ever leave the grid impossible to finish (bank/tiki/check_complete.py; reads the last
# injected grids, so run inject.py and this again after changing the Tiki schedule)
def tiki_always_finishable():
    import subprocess
    r = subprocess.run(['python3', '/home/claude/bank/tiki/check_complete.py'], capture_output=True, text=True)
    last = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip()[-200:]
    print('Tiki-Taka-Toe grids that can dead-end or have a thin square:', last.split(':')[-1].strip())
    if not last.startswith('grids with problems: 0'): print(r.stdout); return False
    return True
if not tiki_always_finishable(): bad += 1
def fast_break_rules():
    """Every Fast Break day from today on keeps the rules (owner, 21 Dec 2026, after 21-31 Dec went out at 15/4/1 with 12
    'which country' questions a day): 20 questions, 10 easy / 9 medium / 1 hard in that order (or a near fallback in FB_MIXES when a level is short), at most 3 of one question
    type, 2 of one shape and 3 on one competition, and no answer twice in a day."""
    import datetime, collections, scheduler as M
    c2 = M.connect(M.DB); b = M.Bank(c2); today = datetime.date.today(); probs = []
    start = (today - datetime.date(2026, 11, 16)).days + 2   # from tomorrow: today's puzzle is already out at midnight and can't change
    for no, picks in sorted(b.days['fast-break'].items()):
        if no < start: continue
        qs = [b.q[q] for _, q in sorted(picks)]
        lv = collections.Counter(q['diff'] for q in qs); fam = collections.Counter(q['family'] for q in qs)
        shp = collections.Counter(q['shape'] for q in qs if q['shape'][0] != 'other'); comp = collections.Counter(q['shape'][0] for q in qs if q['shape'][0] != 'other')
        ans = collections.Counter(q['answer'].lower() for q in qs); order = ''.join(q['diff'] for q in qs)
        why = []
        if len(qs) != 20: why.append(f'{len(qs)} questions')
        if (lv['e'], lv['m'], lv['h']) not in M.FB_MIXES: why.append(f"mix {lv['e']}/{lv['m']}/{lv['h']} (aim 10/9/1; allowed fallbacks: scheduler.FB_MIXES)")
        if order != ''.join(sorted(order, key='emh'.index)): why.append('not easy -> medium -> hard')
        for f_, n_ in fam.items():
            if n_ > M.fam_cap(f_): why.append(f'{n_} x {f_}')
        if shp and shp.most_common(1)[0][1] > M.FB_SAME_SHAPE: why.append(f'{shp.most_common(1)[0][1]} of one shape')
        if comp and comp.most_common(1)[0][1] > M.FB_SAME_COMP: why.append(f'{comp.most_common(1)[0][1]} on {comp.most_common(1)[0][0]}')
        if ans and ans.most_common(1)[0][1] > 1: why.append(f'answer twice: {ans.most_common(1)[0][0]}')
        if why: probs.append(f'No. {no}: ' + '; '.join(why))
    days = b.days['fast-break']
    for lo in range(start + 1, max(days) - 5):                  # weekly rule: one shape on at most FB_SHAPE_DAYS days in any 7 (windows from tomorrow)
        cnt = collections.Counter(s for d in range(lo, lo + 7) for s in {b.q[q]['shape'] for _, q in days.get(d, []) if b.q[q]['shape'] != ('other', 'other')})
        if cnt and cnt.most_common(1)[0][1] > M.FB_SHAPE_DAYS: probs.append(f'No. {lo}-{lo+6}: {cnt.most_common(1)[0][0]} on {cnt.most_common(1)[0][1]} days')
    print('Fast Break days breaking the rules:', 'none' if not probs else len(probs))
    for p_ in probs: print('  ', p_)
    return not probs
if not fast_break_rules(): bad += 1

# Ranked Highly gap rule (owner, Nov 2026; enforced 29 Dec 2026 for chains added from that day, older ones left as they are):
# calls 1-3 differ from the previous player by 20-30%, calls 4-5 by 5-10%, measured as |next - previous| / previous, higher or lower
# (each call can go either way; a chain must not go the same way all five calls). Never a tie.
RH_BANDS = [(20, 30)] * 3 + [(5, 10)] * 2
def rh_gaps(chain): return [abs(b[1] - a[1]) / a[1] * 100 for a, b in zip(chain, chain[1:])]
def rh_gap_rule():
    import json as _j, sqlite3 as _s
    c_ = _s.connect(os.environ.get('TDKO_DB', '/home/claude/db/tdko.db')); probs = []   # same bank as every other check (was 'tdko.db' in the current folder, 1 Jan 2027)
    gid_ = c_.execute("select game_id from dim_game where slug='ranked-highly'").fetchone()[0]
    for ext, pl in c_.execute("select ext_id, payload from fact_question where game_id=? and status!='retired' and (status='draft' or created_at>='2026-12-29')", (gid_,)):
        ch = _j.loads(pl)['chain']; g = rh_gaps(ch)
        ups = sum(b[1] > a[1] for a, b in zip(ch, ch[1:]))
        if len(g) != 5 or any(not (lo <= x <= hi) for x, (lo, hi) in zip(g, RH_BANDS)) or ups in (0, 5):
            probs.append(f"{ext}: {', '.join(f'{x:.0f}%' for x in g)}")
    print('New Ranked Highly chains outside the 20-30% / 5-10% gaps (or all one way):', 'none' if not probs else len(probs))
    for p_ in probs: print('  ', p_)
    return not probs
if not rh_gap_rule(): bad += 1
# Cup Specials: questions an event uses must not be on the daily calendar (Fast Break, Counter Attack re-asks, Squad Goals) until it ends
def event_holds_clear():
    import scheduler as M
    c2 = M.connect(M.DB); h = M.event_holds(c2); probs = []
    for qid, (no, f) in h.items():
        for d, dno, g in c2.execute('SELECT d.date, d.day_no, g.name FROM fact_schedule s JOIN dim_date d USING(date_key) JOIN dim_game g USING(game_id) WHERE s.question_id=? AND d.date>=?', (qid, '2026-11-16')):
            if dno <= no and d >= str(__import__('datetime').date.today()): probs.append(f'{f}: {g} {d} (question {qid})')
    print('Cup Special questions also on the daily calendar:', 'none' if not probs else len(probs))
    for p_ in probs: print('  ', p_)
    return not probs
if not event_holds_clear(): bad += 1
# Fast Break variety rules that the scheduler doesn't pick by (owner, 17 Nov 2026; checks added 1 Jan 2027). WARNINGS only for now:
# they found existing days that break them, so they don't block a go-live until the owner decides. Club and player names are
# found in the question text and answer; the previous-day rule compares each answer with every game's answers the day before.
def fast_break_variety_warnings():
    import datetime, collections, re, json, unicodedata, scheduler as M
    def nm(x): return unicodedata.normalize('NFD', x or '').encode('ascii', 'ignore').decode().lower()
    c2 = M.connect(M.DB)
    clubs = sorted({nm(r[0]) for r in c2.execute('SELECT name FROM dim_club') if len(r[0]) > 3}, key=len, reverse=True)
    nations = {nm(r[0]) for r in c2.execute('SELECT name FROM dim_nation')}
    people = sorted({nm(r[0]) for r in c2.execute('SELECT name FROM dim_player') if ' ' in r[0]} - set(clubs) - nations, key=len, reverse=True)
    def found(names, t):
        out = []
        for n in names:                                      # longest first, so 'tottenham hotspur' isn't also counted as 'tottenham'
            if re.search(r'\b' + re.escape(n) + r'\b', t): out.append(n); t = re.sub(r'\b' + re.escape(n) + r'\b', ' ', t)
        return out
    start = (datetime.date.today() - datetime.date(2026, 11, 16)).days + 2
    listed = collections.defaultdict(set)
    for q, n in c2.execute("SELECT question_id, p.name FROM bridge_question_player b JOIN dim_player p USING(player_id) WHERE b.role IN ('answer','in_list')"): listed[q].add(nm(n))
    answers = collections.defaultdict(set); fb = collections.defaultdict(list)
    for no, g, q, a, pl in c2.execute("SELECT d.day_no, g.slug, q.question_id, q.answer, q.payload FROM fact_schedule s JOIN dim_date d USING(date_key) JOIN dim_game g USING(game_id) JOIN fact_question q USING(question_id) WHERE d.day_no >= ?", (start - 1,)):
        answers[no] |= {nm(a)} | listed[q]
        if g == 'fast-break': fb[no].append((nm(json.loads(pl).get('q', '')) + ' | ' + nm(a), nm(a)))
    warn = []
    for no in sorted(n for n in fb if n >= start):
        cc, pc, prev = collections.Counter(), collections.Counter(), []
        for t, a in fb[no]:
            cc.update(set(found(clubs, t))); pc.update(set(found(people, t)))
            if len(a) > 2 and a in answers[no - 1]: prev.append(a)
        why = [f'{k} in {v} questions' for k, v in cc.items() if v > 2] + [f'{k} twice' for k, v in pc.items() if v > 1]
        if prev: why.append('answered in a game the day before: ' + ', '.join(sorted(set(prev))))
        if why: warn.append(f'No. {no}: ' + '; '.join(why))
    print('Fast Break variety WARNINGS (club cap, player twice, previous-day answers; not blocking):', 'none' if not warn else len(warn))
    for w in warn: print('  ', w)
fast_break_variety_warnings()
# Tiki-Taka-Toe thin squares (owner's to-do, 31 Dec 2026): a WARNING for any classic square with fewer than 8 answers in the game's player list,
# usually a sign of players missing from bank/tiki/players.json rather than a truly small square (e.g. Arsenal x Brazil showed 3)
def tiki_thin_warnings():
    import sys as _sy, datetime
    _sy.path.insert(0, '/home/claude/bank/tiki'); import check_complete as T
    today = (datetime.date.today() - datetime.date(2026, 11, 16)).days + 1; warn = []
    for no in range(today + 1, len(T.GRIDS) + 1):
        g = T.GRIDS[no - 1]
        if g.get('kind') == 'stat': continue
        cs = T.cells(g)
        warn += [f"No. {no}: {g['rl'][i // 3]} x {g['cl'][i % 3]} has {len(cs[i])}" for i in range(9) if len(cs[i]) < 8]
    print('Tiki-Taka-Toe squares under 8 answers (WARNING, not blocking):', 'none' if not warn else len(warn))
    for w in warn: print('  ', w)
tiki_thin_warnings()
print('OK' if not bad else f'{bad} problem(s)'); sys.exit(1 if bad else 0)
