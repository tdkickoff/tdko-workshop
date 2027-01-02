"""Picks each day's puzzles from the approved bank by rule. You approve questions once, when they enter the bank; this decides the days.

Rules (agreed with the owner, 23 Nov 2026):
  * Reuse gap: Fast Break 6 weeks (42 days; was 8 until 15 Dec 2026); every other game 6 months (182 days). Checked both ways around the day.
  * Fast Break mix from No. 36: 10 Easy, 9 Medium, 1 Hard, played in that order (easy first); small fallbacks in FB_MIXES (owner, 21 Dec 2026; was 15/4/1).
  * No same-day answer clash across the small-pool games (Who's That Baller, In The Mixer, Shirt Swap, Offside odd one out, Top Four).
  * Fast Break: one question per final/tournament a day, no answer repeated in a day, and at most 2 of the same shape a day
    (e.g. 'who won the FA Cup final'), so a day stays varied.
  * No missing days: days are filled in order; if a game runs out of stock the run stops for that game and says so.
  * Choice: questions never used come first, then the longest-unused; ties broken by a fixed shuffle so a run can be repeated exactly.

Use:  python3 scheduler.py --to 42            fill every game up to No. 42 (dry run, prints the plan)
      python3 scheduler.py --to 42 --write    write it to the bank (then run checks.py)
      python3 scheduler.py --stock            how far the stock can go for each game"""
import sqlite3, json, random, sys, datetime, argparse, collections
import os
DB = os.environ.get('TDKO_DB', '/home/claude/db/tdko.db')
LAUNCH = datetime.date(2026, 11, 16)
GAP = collections.defaultdict(lambda: 182, {'fast-break': 42})   # Fast Break 6 weeks (owner, 15 Dec 2026: November questions may come back)
FB_MIX = {'e': 10, 'm': 9, 'h': 1}   # 10 easy, 9 medium, 1 hard: the Fast Break aim (was wrongly 15/4/1 for 21-31 Dec; fixed 21 Dec 2026)
# Fallback (owner, 21 Dec 2026): if one level is short in the bank, move a few questions to a level that isn't, never more than
# 3 away from the aim, and NEVER relax the variety caps. Tried in this order, closest to 10/9/1 first; the check accepts any of them.
FB_MIXES = [(10, 9, 1), (9, 10, 1), (11, 8, 1), (8, 11, 1), (10, 8, 2), (9, 9, 2), (12, 7, 1), (7, 12, 1), (8, 10, 2), (11, 7, 2)]
FB_MIX_FROM = 36
SMALL_POOL = {'whos-that-baller', 'in-the-mixer', 'shirt-swap', 'offside', 'top-four'}
SLOTS = {'shirt-swap': [5, 6, 7]}
FB_SAME_SHAPE = 2   # Fast Break variety: at most 2 questions of the same shape a day (e.g. 'who won the FA Cup final')
FB_SAME_FAMILY = 3  # ...and at most 3 of the same type of question a day (e.g. 'which country did X play for'; that type is capped at 1 a day by FB_FAMILY_CAP) (owner, 15 Dec 2026)
FB_FAMILY_CAP = {'nationality': 1}   # 'which country does X play for': one a day at most (owner, 25 Dec 2026)
def fam_cap(f): return FB_FAMILY_CAP.get(f, FB_SAME_FAMILY)
FB_SAME_COMP = 3    # ...and at most 3 on one competition a day
FB_SAME_CLUB = 2    # ...at most 2 questions on one club a day (owner, 17 Nov 2026; picked by from 1 Jan 2027)
FB_PERSON_ONCE = True   # ...no player twice in a day, as subject or answer (owner, 17 Nov 2026; picked by from 1 Jan 2027)
# ...and no Fast Break answer that is a PLAYER who was an answer (or a listed player) in any game the day before
# (owner, 17 Nov 2026; narrowed to players on 1 Jan 2027, as clubs and countries recur in some game almost every day)
FB_SHAPE_DAYS = 3   # ...and one shape (e.g. 'in which city are X based') on at most 3 days in any 7 (owner, 21 Dec 2026: the practical form of 'each format once a week')
import re, unicodedata
_COMP=[('Champions League',r"champions league|european cup"),('Europa League',r"europa league|uefa cup"),("Cup Winners' Cup",r"cup winners"),('FA Cup',r"fa cup"),
 ('League Cup',r"league cup|carabao|carling"),("Women's World Cup",r"women's world cup"),("Women's Euros",r"women's euro"),('World Cup',r"world cup"),('Euros',r"\beuros?\b|european championship"),
 ('Copa América',r"copa am"),('Conference League',r"conference league"),('Bundesliga',r"bundesliga"),('La Liga',r"la liga"),('Ligue 1',r"ligue 1"),('MLS',r"\bmls\b"),('AFCON',r"afcon|africa cup of nations"),('Premier League',r"premier league|title"),("Ballon d'Or",r"ballon"),('Golden Boot',r"golden boot"),('PFA',r"pfa")]
def _family(t):
    """The type of question, ignoring names and years, so a day can't be all 'which country did X play for'."""
    tl = t.lower()
    x = re.sub(r"\b(19|20)\d\d(–\d\d)?\b", "Y", t)
    x = re.sub(r"(?<!^)\b[A-ZÀ-Ž][\w'’.-]*(?:[ -](?:de|da|van|der|von|di|of|the|and|&|[A-ZÀ-Ž][\w'’.-]*))*", "X", x)
    x = re.sub(r"\d+", "N", x).lower()
    if re.search(r"^which (country|national team) (has|did|does) .*\bplay", tl): return 'nationality'   # on the raw text, so 'van der Sar' can't slip past
    for fam, rx in (('shirt-number', r"shirt number|wore no\.|wear no\."), ('manager', r"in charge of|managed|manager|\bcoach"),
                    ('nickname', r"nicknamed"), ('badge', r"badge|crest"), ('ground', r"home games|plays at|played at|play at|ground|stadium|based\?|which country do"),
                    ('transfer', r"\bjoin|\bsold\b|\bsign(ed|ing)?\b|transfer|record fee|most expensive|paid"),
                    ('award', r"ballon d|golden glove|goalkeeper at|player of the year|golden ball"),
                    ('scorer', r"top scorer|top-score|golden boot|scored|goals|assists"),
                    ('final-runner-up', r"beat in the|did .* beat|runners?-up|finished second|lost .* finals?"),
                    ('final-venue', r"which city|where was|hosted|in which country is"), ('record', r"record|in a row|how many"),
                    ('winner', r"\bwon\b|\bwin\b|champions|title")):
        if re.search(rx, tl): return fam
    return x

def _nm(x): return unicodedata.normalize('NFD', x or '').encode('ascii', 'ignore').decode().lower()
_RX = {}
def _found(names, t):
    """Names found as whole words in t, longest first, each span counted once ('tottenham hotspur' isn't also 'tottenham')."""
    k = id(names)
    if k not in _RX: _RX[k] = re.compile(r'\b(?:' + '|'.join(map(re.escape, names)) + r')\b')
    return _RX[k].findall(t)
def name_lists(c):
    """Club names and player names (full names only, never a club or a country) from the bank, longest first."""
    clubs = sorted({_nm(r[0]) for r in c.execute('SELECT name FROM dim_club') if len(r[0]) > 3}, key=len, reverse=True)
    nations = {_nm(r[0]) for r in c.execute('SELECT name FROM dim_nation')}
    people = sorted({_nm(r[0]) for r in c.execute('SELECT name FROM dim_player') if ' ' in r[0]} - set(clubs) - nations, key=len, reverse=True)
    return clubs, people

def _shape(t):
    tl=t.lower(); comp=next((n for n,rx in _COMP if re.search(rx,tl)),None)
    m=re.search(r"\b(19[5-9]\d|20[0-2]\d)",t); yr=int(m.group(1)) if m else None
    kind=('runner-up' if re.search(r"\b(who|which \w+) did .* beat|against whom|runners?-up",tl) else 'venue' if re.search(r"city|stadium|where|hosted",tl)
          else 'manager' if re.search(r"manag|coach",tl) else 'scorer' if re.search(r"scor|golden boot|goals",tl) else 'winner' if re.search(r"\bwon\b|\bwin\b|winners?|champions",tl) else 'other')
    return (comp,kind) if comp else ('other',kind), (comp,yr) if comp and yr else None   # Shirt Swap: one name of each length a day (slot = letters)

EVENTS_DIR = '/home/claude/bank/events'
def event_holds(c):
    """Questions a Cup Special uses, held out of the daily until the event ends (owner: event work never touches the daily).
    Each bank/events/*.py with HOLD_UNTIL ('YYYY-MM-DD') holds its Fast Break bank questions (FB), any Counter Attack
    re-ask of them, and its Squad Goals XI (SQUAD). Returns {question_id: (last day No. held, event file)}."""
    import glob, importlib.util
    out = {}
    for f in sorted(glob.glob(EVENTS_DIR + '/*.py')):
        if not re.search(r'^HOLD_UNTIL\s*=', open(f, encoding='utf-8').read(), re.M): continue   # helper scripts (signoff.py) are not events
        sp = importlib.util.spec_from_file_location('ev', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        if not getattr(m, 'HOLD_UNTIL', None): continue
        no = (datetime.date.fromisoformat(m.HOLD_UNTIL) - LAUNCH).days + 1
        ext = ['fast-break:%d' % t[1] for tier in getattr(m, 'FB', {}).values() for t in tier if t[0] == 'bank']
        if getattr(m, 'SQUAD', None): ext.append(m.SQUAD)
        for e in ext:
            r = c.execute('SELECT question_id FROM fact_question WHERE ext_id=?', (e,)).fetchone()
            if r: out[r[0]] = (no, os.path.basename(f))
        fb = {q for q, v in out.items() if v[1] == os.path.basename(f)}
        for qid, pl in c.execute("SELECT q.question_id, q.payload FROM fact_question q JOIN dim_game g USING(game_id) WHERE g.slug='counter-attack'"):
            if json.loads(pl).get('from_qid') in fb: out[qid] = (no, os.path.basename(f))
    return out

def connect(db=DB):
    c = sqlite3.connect(db); c.row_factory = sqlite3.Row; return c

def date_key(no):
    d = LAUNCH + datetime.timedelta(days=no - 1); return int(d.strftime('%Y%m%d')), d

def ensure_day(c, no):
    k, d = date_key(no)
    c.execute('INSERT OR IGNORE INTO dim_date VALUES(?,?,?,?,NULL)', (k, d.isoformat(), no, d.strftime('%A'))); return k

class Bank:
    def __init__(self, c):
        self.c = c
        self.games = {r['slug']: r['game_id'] for r in c.execute('SELECT game_id, slug FROM dim_game')}
        # every approved question with what the rules need
        self.q = {}
        for r in c.execute("""SELECT q.question_id, g.slug, q.answer, q.payload, d.code AS diff, q.competition_id, q.season_id
                              FROM fact_question q JOIN dim_game g USING(game_id) LEFT JOIN dim_difficulty d USING(difficulty_id)
                              WHERE q.status = 'approved'"""):
            p = json.loads(r['payload'])
            self.q[r['question_id']] = dict(id=r['question_id'], game=r['slug'], answer=r['answer'], diff=(r['diff'] or '').lower(),
                                            final=(r['competition_id'], r['season_id']) if r['competition_id'] and r['season_id'] else None,
                                            length=p.get('len'))
            if r['slug'] == 'fast-break':
                sh, topic = _shape(p.get('q', ''))
                self.q[r['question_id']].update(shape=sh, topic=topic or self.q[r['question_id']]['final'], family=_family(p.get('q', '')), text=p.get('q', ''))
        # Fast Break questions re-asked in Counter Attack (owner, 11 Dec 2026) never go back into a Fast Break day
        for (pl,) in c.execute("SELECT q.payload FROM fact_question q JOIN dim_game g USING(game_id) WHERE g.slug='counter-attack'"):
            f = json.loads(pl).get('from_qid')
            if f in self.q and self.q[f]['game'] == 'fast-break': del self.q[f]
        self.hold = event_holds(c)
        clubs, people = name_lists(c); self.people = set(people)
        for q in self.q.values():                    # Fast Break: clubs and players each question names (question text and answer)
            if q['game'] != 'fast-break': continue
            t = _nm(q.pop('text')) + ' | ' + _nm(q['answer'])
            q['clubs'] = set(_found(clubs, t)); q['people'] = set(_found(people, t))
            q['person_answer'] = _nm(q['answer']) if _nm(q['answer']) in self.people else None
        self.ans = {r[0]: _nm(r[1]) for r in c.execute('SELECT question_id, answer FROM fact_question')}   # every question's answer, for the day-before rule
        self.players = collections.defaultdict(set)   # answer players, for the same-day clash rule
        for r in c.execute("SELECT question_id, p.name FROM bridge_question_player b JOIN dim_player p USING(player_id) WHERE b.role IN ('answer','in_list')"):
            self.players[r['question_id']].add(r['name'])
        self.used = collections.defaultdict(list)     # question -> day numbers it is scheduled on
        self.days = collections.defaultdict(dict)     # game -> {day_no: [(slot, qid)]}
        for r in c.execute('SELECT g.slug, d.day_no, s.slot, s.question_id FROM fact_schedule s JOIN dim_date d USING(date_key) JOIN dim_game g USING(game_id)'):
            self.used[r['question_id']].append(r['day_no']); self.days[r['slug']].setdefault(r['day_no'], []).append((r['slot'], r['question_id']))

    def day_answers(self, no):
        """Every answer and listed player in any game on day no (normalised), for the Fast Break day-before rule."""
        out = set()
        for g, days in self.days.items():
            for _, q in days.get(no, []): out.add(self.ans.get(q, '')); out |= {_nm(n) for n in self.players[q]}
        return out

    def free(self, qid, no):
        if qid in self.hold and no <= self.hold[qid][0]: return False   # held for a Cup Special
        return all(abs(no - u) >= GAP[self.q[qid]['game']] for u in self.used[qid])

    def last_used(self, qid):
        return max(self.used[qid]) if self.used[qid] else -10**6

    def day_players(self, no, skip_game):
        out = set()
        for g in SMALL_POOL - {skip_game}:
            for _, q in self.days[g].get(no, []): out |= self.players[q]
        return out

    def pick(self, game, no, seed, keep=()):
        rnd = random.Random(f'{seed}:{game}:{no}')
        pool = [q for q in self.q.values() if q['game'] == game and self.free(q['id'], no)]
        rnd.shuffle(pool); pool.sort(key=lambda q: self.last_used(q['id']))        # never used first, then longest unused
        taken = self.day_players(no, game) if game in SMALL_POOL else set()
        if game == 'fast-break':
            if no < FB_MIX_FROM: return None, 'before No. %d the Fast Break mix was set by hand' % FB_MIX_FROM
            why = None
            for e, m, h in FB_MIXES:
                got, why = self._fb_day(pool, {'e': e, 'm': m, 'h': h}, keep, self._busy_shapes(no), self.day_answers(no - 1))
                if got: return got, None
            return None, why
        return self._other_day(game, pool, taken)

    def _busy_shapes(self, no):
        """Shapes already on FB_SHAPE_DAYS days within the 7-day window around day no (before and after it), so a fourth day can't add them."""
        busy = set()
        for lo in range(no - 6, no + 1):
            win = [d for d in range(lo, lo + 7) if d != no]
            cnt = collections.Counter(s for d in win for s in {self.q[q]['shape'] for _, q in self.days['fast-break'].get(d, []) if self.q[q]['shape'] != ('other', 'other')})
            busy |= {s for s, n in cnt.items() if n >= FB_SHAPE_DAYS}
        return busy

    def _fb_day(self, pool, mix, keep, busy=frozenset(), before=frozenset()):
            chosen, finals, answers, shapes, fams, comps = [], set(), set(), collections.Counter(), collections.Counter(), collections.Counter()
            clubs, people = collections.Counter(), set()
            def take(q):
                chosen.append(q); answers.add(q['answer'].lower()); shapes[q['shape']] += 1; fams[q['family']] += 1
                clubs.update(q['clubs']); people.update(q['people'])
                if q['shape'][0] != 'other': comps[q['shape'][0]] += 1
                if q['topic']: finals.add(q['topic'])
            for qid in keep: take(self.q[qid])          # pinned questions (e.g. shirt numbers) stay on their day
            for lvl in ('e', 'm', 'h'):
                got = sum(1 for x in chosen if x['diff'] == lvl)
                for q in pool:
                    if got == mix[lvl]: break
                    if q['diff'] != lvl or q['id'] in [x['id'] for x in chosen]: continue
                    if q['topic'] and q['topic'] in finals: continue          # one question per final/tournament a day
                    if q['answer'].lower() in answers: continue
                    if q['shape'][0] != 'other' and shapes[q['shape']] >= FB_SAME_SHAPE: continue
                    if q['shape'] in busy and q['shape'] not in shapes: continue   # format already on 3 days this week
                    if fams[q['family']] >= fam_cap(q['family']): continue
                    if q['shape'][0] != 'other' and comps[q['shape'][0]] >= FB_SAME_COMP: continue
                    if any(clubs[k] >= FB_SAME_CLUB for k in q['clubs']): continue          # 2 questions on one club a day
                    if FB_PERSON_ONCE and q['people'] & people: continue                   # no player twice in a day
                    if q['person_answer'] and q['person_answer'] in before: continue       # player answered in a game the day before
                    take(q); got += 1
                if got < mix[lvl]: return None, f'not enough {lvl.upper()} questions free (needs {mix[lvl]}, found {got})'
            order = {'e': 0, 'm': 1, 'h': 2}
            chosen.sort(key=lambda q: order[q['diff']])    # easy first, hard last
            return [(i + 1, q['id']) for i, q in enumerate(chosen)], None

    def _other_day(self, game, pool, taken):
        slots = SLOTS.get(game, [1]); out = []
        for s in slots:
            ok = [q for q in pool if (q['length'] == s if game == 'shirt-swap' else True)
                  and not (self.players[q['id']] & taken) and q['id'] not in [x for _, x in out]]
            if not ok: return None, f'no puzzle free for slot {s}'
            out.append((s, ok[0]['id'])); taken |= self.players[ok[0]['id']]
        return out, None

    def place(self, game, no, picks):
        self.days[game][no] = picks
        for _, q in picks: self.used[q].append(no)

def run(to, write=False, seed=2026, db=DB, games=None):
    c = connect(db); b = Bank(c); report = {}
    order = sorted(b.games, key=lambda g: (g not in SMALL_POOL, g))   # small-pool games first so clashes are settled early
    for g in (games or order):
        days = b.days[g]; start = (max(days) + 1) if days else 1; filled, why = [], None
        for no in range(start, to + 1):
            picks, why = b.pick(g, no, seed)
            if picks is None: break
            b.place(g, no, picks); filled.append(no)
            if write:
                k = ensure_day(c, no)
                for s, q in picks: c.execute('INSERT INTO fact_schedule VALUES(?,?,?,?)', (k, b.games[g], s, q))
        report[g] = dict(from_=start, filled=filled, stopped=why if filled[-1:] != [to] and start <= to else None)
    if write: c.commit()
    return report, b

def replan_fb(frm, to, write=False, seed=2026, db=DB):
    """Re-picks Fast Break for days frm..to under today's rules, keeping pinned questions (shirt numbers) on their days."""
    c = connect(db); b = Bank(c); g = 'fast-break'; out = {}
    pinned = {r[0] for r in c.execute("SELECT question_id FROM fact_question WHERE ext_id BETWEEN 'fast-break:2143' AND 'fast-break:2149'")}
    for no in range(frm, to + 1):            # take these days off the calendar first, so their questions are free again
        for _, q in b.days[g].get(no, []):
            if q not in pinned: b.used[q].remove(no)
    for no in range(frm, to + 1):
        keep = [q for _, q in b.days[g].get(no, []) if q in pinned]
        picks, why = b.pick(g, no, seed, keep)
        if picks is None: return out, f'No. {no}: {why}'
        b.place(g, no, picks); out[no] = picks
        if write:
            k = ensure_day(c, no); c.execute('DELETE FROM fact_schedule WHERE date_key=? AND game_id=?', (k, b.games[g]))
            for s, q in picks: c.execute('INSERT INTO fact_schedule VALUES(?,?,?,?)', (k, b.games[g], s, q))
    if write: c.commit()
    return out, None

def stock():
    c = connect(); b = Bank(c)
    for g in sorted(b.games):
        qs = [q for q in b.q.values() if q['game'] == g]
        need = GAP[g] * (sum(FB_MIX.values()) if g == 'fast-break' else len(SLOTS.get(g, [1])))
        line = f'{g:17} approved {len(qs):4}  needed for a {GAP[g]}-day gap {need:5}'
        if g == 'fast-break':
            cnt = collections.Counter(q['diff'] for q in qs)
            line += '   ' + '  '.join(f"{l.upper()} {cnt[l]}/{FB_MIX[l] * GAP[g]}" for l in 'emh')
        print(line)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--to', type=int); ap.add_argument('--write', action='store_true'); ap.add_argument('--stock', action='store_true')
    ap.add_argument('--db', default=DB); ap.add_argument('--replan-fb', nargs=2, type=int, metavar=('FROM', 'TO')); a = ap.parse_args()
    if a.replan_fb:
        out, why = replan_fb(*a.replan_fb, write=a.write, db=a.db)
        print(f"Fast Break re-planned No. {a.replan_fb[0]}-{a.replan_fb[1]}" if not why else 'stopped: ' + why); print('WRITTEN' if a.write else 'dry run'); sys.exit()
    if a.stock: stock(); sys.exit()
    rep, _ = run(a.to, a.write, db=a.db)
    for g, r in sorted(rep.items()):
        f = r['filled']; print(f"{g:17} " + (f"No. {f[0]}-{f[-1]} filled" if f else 'nothing filled') + (f"; stopped at No. {(f[-1] + 1) if f else r['from_']}: {r['stopped']}" if r['stopped'] else ''))
    print('WRITTEN' if a.write else 'dry run: nothing written')
