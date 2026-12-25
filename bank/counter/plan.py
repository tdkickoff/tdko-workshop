"""Counter Attack: 10 questions a day, Sat 12 Dec 2026 (No. 27) to Thu 14 Jan 2027 (No. 60).
Most questions are spare Hard Fast Break questions (already sourced and approved), re-asked in Counter Attack's
tap-to-answer forms; 15 days get a match card built from Stats Hub (one from UEFA). Writes plan.json for sign-off.
Rules: one question per pattern a day (two for the two biggest patterns, in different forms); no answer twice in a day
and the same answer at least 4 days apart; no answer that any other game uses that day or the day before; no Fast Break
question that day on the same final or season."""
import sqlite3, json, re, random, datetime
random.seed(2027)
DB = '/home/claude/db/tdko.db'
c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
START, DAYS, NO0 = datetime.date(2026, 12, 12), 34, 27
dates = [START + datetime.timedelta(d) for d in range(DAYS)]
dk = lambda d: int(d.strftime('%Y%m%d'))

# ---------- spare Hard Fast Break questions ----------
rows = c.execute("""SELECT q.question_id, q.prompt, q.answer, q.payload, s.title, s.url FROM fact_question q
  JOIN dim_game g USING(game_id) LEFT JOIN dim_source s USING(source_id)
  WHERE g.slug='fast-break' AND q.difficulty_id=3 AND q.status='approved'
  AND q.question_id NOT IN (SELECT question_id FROM fact_schedule)""").fetchall()

PAT = [  # (name, regex, tf template with {O} for the option)
 ('beat',   r"^Who did (.+) beat in the (.+)\?$",            "{1} beat {O} in the {2}."),
 ('city',   r"^In which city was the (.+) played\?$",        "The {1} was played in {O}."),
 ('hosted', r"^Which country hosted (?:the )?(.+)\?$",       "{O} hosted the {1}."),
 ('topflight', r"^Which club won the (.+ top flight in .+)\?$", "{O} won the {1}."),
 ('playoff', r"^Which club won the (.+ play-off final)\?$",  "{O} won the {1}."),
 ('clubwon', r"^Which club won the (.+)\?$",                 "{O} won the {1}."),
 ('ctrywon', r"^Which country won the (.+)\?$",              "{O} won the {1}."),
 ('ballon', r"^Who won the (.+ Ballon d'Or)\?$",             "{O} won the {1}."),
 ('wonfinal', r"^Who won the (.+)\?$",                       "{O} won the {1}."),
 ('sold',   r"^Which club sold (.+)\?$",                     "{O} sold {1}."),
 ('played', r"^Which country (?:did|does) (.+) play for\?$",        "{1} played for {O}."),
 ('managed', r"^Who managed (.+)\?$",                        "{O} managed {1}."),
 ('venue',  r"^Where was the (.+) played\?$",                "The {1} was played at {O}."),
 ('yearwon', r"^In which year since 2000 did (.+)\?$",       None),
 ('afcon',  r"^Which Africa Cup of Nations since 2000 did (.+) win\?$", None),
 ('season', r"^In which season", None),
]
PERSON = {'ballon', 'managed'}
AMBIG = re.compile(r"^(West|East|FC|AC|AS|SC|SV|SS|Borussia|Bayer|Werder|Eintracht|VfB|VfL|Olympique|Racing|Sporting|Dynamo|Dinamo|Republic|Czech|Bosnia|North|South|1\.|AFC|Real Sociedad|Athletic)\b")
ALT = {'Vienna': 'W', 'Cologne': 'K', 'Copenhagen': 'K', 'Soviet Union': 'U', 'Kyiv': '', 'Kiev': 'K'}   # other first letters that also count (Wien, Köln, København, USSR)
PARTICLE = {'van', 'de', 'di', 'da', 'dos', 'del', 'der', 'le', 'la'}

def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower())

def letter_of(a, pat):
    """first letter to tap, or None when it isn't clear-cut"""
    if pat in PERSON:
        parts = a.split()
        if len(parts) > 1 and parts[-2].lower() in PARTICLE: return None
        return re.sub(r'[^A-Za-z]', '', __import__('unicodedata').normalize('NFKD', parts[-1]))[:1].upper() or None
    if AMBIG.match(a): return None
    ch = __import__('unicodedata').normalize('NFKD', a)[0].upper()
    return ch if ch.isalpha() else None

items = []
for r in rows:
    p, a = r['prompt'], r['answer'].strip()
    pat = next((n for n, rx, _ in PAT if re.match(rx, p)), 'other')
    opts = (json.loads(r['payload'] or '{}').get('options') or [])
    items.append(dict(qid=r['question_id'], prompt=p, answer=a, opts=opts, pat=pat, src=[r['title'] or 'Source', r['url'] or ''],
                      year=re.findall(r'\b(19\d\d|20\d\d)\b', p)))
items = [i for i in items if i['pat'] not in ('season',) and i['src'][1]]

def forms(i):
    """the Counter Attack forms this question can take, best first"""
    f = []
    if i['pat'] in ('yearwon', 'afcon') and re.fullmatch(r'\d{4}', i['answer']): return ['year']
    if letter_of(i['answer'], i['pat']): f.append('letter')
    tf = next((t for n, rx, t in PAT if n == i['pat']), None)
    if tf and len(i['opts']) == 4: f.append('tf')
    if len(i['opts']) == 4: f.append('pick')
    return f

def build(i, form):
    p, a, pat = i['prompt'], i['answer'], i['pat']
    base = dict(src=i['src'], from_qid=i['qid'], d='S' if re.search(r"MLS|second-tier|play-off|Africa Cup|Copa|top flight|Olympic|academy|Piraeus|Pierre-Mauroy|Willem", p) else 'H', key=norm(a))
    if form == 'year':
        if pat == 'afcon':
            q = re.sub(r"^Which Africa Cup of Nations since 2000 did (.+) win\?$", r"In which year did \1 win the Africa Cup of Nations? (Since 2000)", p)
        else: q = p
        return dict(base, type='year', label='Year', q=q, a=a, show=a)
    if form == 'letter':
        tail = ' Tap the first letter of his surname.' if pat in PERSON else ' Tap the first letter.'
        L = letter_of(a, pat)
        return dict(base, type='letter', label='First letter', q=p + tail, a='|'.join([L] + [x for x in ALT.get(a, '') if x != L]), show=a)
    if form == 'pick':
        o = i['opts'][:]; random.shuffle(o)
        return dict(base, type='pick', label='Pick one', q=p, opts=o, a=str(o.index(a)), show=a)
    if form == 'tf':
        rx, t = next((rx, t) for n, rx, t in PAT if n == pat)
        m = re.match(rx, p); truth = random.random() < .5
        O = a if truth else random.choice([o for o in i['opts'] if o != a])
        s = t.replace('{O}', O)
        for k, g in enumerate(m.groups(), 1): s = s.replace('{%d}' % k, g)
        s = s[0].upper() + s[1:]
        return dict(base, type='tf', label='True or false', q=s, a='true' if truth else 'false',
                    show='True' if truth else f'False: it was {a}')

# ---------- topic: the competition a question is about (owner, 11 Dec 2026: never two MLS Cup questions in a day) ----------
TOPICS = [('MLS', r'MLS'), ('AFCON', r'Africa Cup of Nations'), ('Copa', r'Copa Am'), ('second tier', r'play-off|second-tier|Championship|First Division'),
          ('Scottish', r'Scottish'), ('Olympics', r'Olympic'), ('Ballon', r"Ballon d'Or"), ('World Cup', r'World Cup'), ('Euro', r'\bEuro\b|European Championship'),
          ('Champions League', r'Champions League|European Cup'), ('UEFA Cup', r'UEFA Cup|Europa League'), ('FA Cup', r'FA Cup'), ('League Cup', r'League Cup'),
          ('top flight', r'top flight|Premier League|La Liga|Serie A|Bundesliga')]
BIG = {'World Cup', 'Euro', 'Champions League', 'UEFA Cup', 'FA Cup', 'League Cup', 'top flight'}   # up to 2 a day; every other topic 1 a day
def topic(text):
    return next((n for n, rx in TOPICS if re.search(rx, text)), None)
def topic_ok(text, counts):
    tp = topic(text); return tp is None or counts.get(tp, 0) < (2 if tp in BIG else 1)

# ---------- what else plays each day ----------
def day_text(d):
    out, fb = set(), []
    for g, ans, prm in c.execute("""SELECT g.slug, q.answer, q.prompt FROM fact_schedule s JOIN fact_question q USING(question_id)
        JOIN dim_game g ON g.game_id=s.game_id WHERE s.date_key=?""", (dk(d),)):
        for part in re.split(r'[,;→>]| and ', str(ans or '')):
            part = re.sub(r'\s*\d+$', '', part).strip()
            if len(part) > 2: out.add(norm(part))
        if g == 'fast-break': fb.append(prm or '')
    return out, fb
OTHER = {d: day_text(d) for d in [START - datetime.timedelta(1)] + dates}

def caps(s): return set(re.findall(r"\b[A-Z][a-z]{3,}\b", s)) - {'Which', 'Who', 'Where', 'Tap', 'True', 'False', 'Since', 'Cup', 'Final', 'League'}

def clashes(i, d):
    k = norm(i['answer'])
    for dd in (d, d - datetime.timedelta(1)):
        if any(k == o or (len(k) > 4 and (k in o or o in k)) for o in OTHER[dd][0]): return True
    for fp in OTHER[d][1]:   # same final or season as a Fast Break question that day
        if set(i['year']) & set(re.findall(r'\b(19\d\d|20\d\d)\b', fp)) and len(caps(i['prompt']) & caps(fp)) >= 1: return True
    return False

# ---------- guess the player: one a day ----------
from players import PLAYERS, W as WIKI
from crests import CRESTS
HARDER = {'Gheorghe Hagi', 'Enzo Francescoli', 'Iván Zamorano', 'Jay-Jay Okocha', 'Kevin Keegan', 'Michael Laudrup'}
def player_q(p):
    name, letters, clue, spells, page = p
    clubs = [dict(zip(('code', 'c1', 'c2'), CRESTS[s if isinstance(s, str) else s[0]]), n=s if isinstance(s, str) else s[0],
                  **({'loan': 1} if not isinstance(s, str) else {})) for s in spells]
    for k, v in ((", Champions League winner", " who won the Champions League"), (", Ballon d'Or winner", " who won the Ballon d'Or"),
                 (", World Cup winner", " who won the World Cup"), (", European Cup winner", " who won the European Cup")): clue = clue.replace(k, v)
    return dict(type='letter', label='Guess the player', q=f"Who is this {clue}? Tap the first letter of his surname.",
                a=letters, show=name, clubs=clubs, d='S' if name in HARDER else 'H', src=[f'Wikipedia: {name}', WIKI + page], key=norm(name))
PQ = [player_q(p) for p in PLAYERS]; random.shuffle(PQ)
def player_clash(q, d):
    k, sur = q['key'], norm(q['show'].split()[-1])
    return any(k in o or (len(sur) > 4 and sur in o) for dd in (d, d - datetime.timedelta(1)) for o in OTHER[dd][0])

# one player per day with no clash: match days to players (augmenting paths)
OK = {n: [k for k, q in enumerate(PQ) if not player_clash(q, d)] for n, d in enumerate(dates)}
owner = {}
def place(n, seen):
    for k in OK[n]:
        if k in seen: continue
        seen.add(k)
        if k not in owner or place(owner[k], seen): owner[k] = n; return True
    return False
for n in range(DAYS): assert place(n, set()), f'no clash-free player for {dates[n]}'
DAY_PLAYER = {n: PQ[k] for k, n in owner.items()}

# ---------- who scored? (illustrated freeze frames, owner 11 Dec 2026) ----------
from goals import GOALS
def ff_q(g):
    ff = {k: g[k] for k in ('comp', 'city', 'year', 'min', 'score', 'shoot', 'defend', 'keeper', 'passer', 's0', 's1', 'target', 'kp', 'pass_', 'att', 'dfn')}
    ff.update(head=g.get('head', False), volley=g.get('volley', False))
    return dict(type='letter', label='Who scored?', q="Who scored this goal? Tap the first letter.",
                a=g['a'], show=f"{g['scorer']}: {g['how']}", ff=ff, d='H', src=list(g['src'][0]), src2=list(g['src'][1]), key=norm(g['scorer']))
FFQ = [ff_q(g) for g in GOALS]
FINALS_DRAWN = {(g['comp'].split()[0], str(g['year'])) for g in GOALS}   # their match cards would give the scorers away
slots = [round(k * DAYS / len(FFQ) + DAYS / len(FFQ) / 2) for k in range(len(FFQ))]
OKF = {s: [k for k, q in enumerate(FFQ) if not player_clash(dict(q, show=q['show'].split(':')[0]), dates[s])] for s in slots}
ownf = {}
def placef(s, seen):
    for k in OKF[s]:
        if k in seen: continue
        seen.add(k)
        if k not in ownf or placef(ownf[k], seen): ownf[k] = s; return True
    return False
for s in slots: assert placef(s, set()), f'no clash-free goal for {dates[s]}'
DAY_FF = {s: FFQ[k] for k, s in ownf.items()}
_e = sorted(s for s, q in DAY_FF.items() if 'Berlin' == q['ff']['city'])
assert len(_e) < 2 or _e[1] - _e[0] >= 7, 'the two Euro 2024 goals too close together'

# ---------- match cards ----------
cards = [c for c in json.load(open('/home/claude/bank/counter/cards.json'))
         if (c['card']['comp'].split()[0], c['card']['venue'].split()[-1]) not in FINALS_DRAWN]
card_days = [round(k * DAYS / len(cards)) for k in range(len(cards))]

EXTRA = [dict(q, key=norm(q['show'])) for q in json.load(open('/home/claude/bank/counter/sample.json'))['questions'] if 'card' not in q]
plan, last_seen = {}, {}
pool = items[:]; random.shuffle(pool)
pool.sort(key=lambda i: -len([j for j in items if j['pat'] == i['pat']]))   # big patterns first so they spread
for n, d in enumerate(dates):
    day, used_pat, used_key, used_form = [], {}, set(), {}
    if n in card_days:
        cd = cards[card_days.index(n)]
        day.append(dict(cd['q'], card=cd['card']))
        used_key.add(norm(cd['answer_name']))
    pq = DAY_PLAYER[n]; day.append(dict(pq)); used_key.add(pq['key'])
    if n in DAY_FF: day.append(dict(DAY_FF[n])); used_key.add(DAY_FF[n]['key'])
    tcount = {}
    for q in day:
        tp = topic(q.get('card', {}).get('comp', '') or q.get('ff', {}).get('comp', '') or q['q'])
        if tp: tcount[tp] = tcount.get(tp, 0) + 1
    want = {'tf': 2, 'pick': 2, 'letter': 3, 'year': 1}
    for loose, i in [(L, i) for L in (0, 1) for i in sorted(pool, key=lambda i: last_seen.get(i['pat'], -9))]:
        if len(day) == 10: break
        if i not in pool: continue
        cap = (2 if i['pat'] in ('beat', 'city') else 1) + loose * (2 if i['pat'] in ('beat', 'city') else 1)   # second pass: one more per pattern if the day is short
        if used_pat.get(i['pat'], 0) >= cap: continue
        k = norm(i['answer'])
        if k in used_key or n - last_seen.get('a:' + k, -9) < 4 - 2 * loose or clashes(i, d) or not topic_ok(i['prompt'], tcount): continue
        fs = [f for f in forms(i) if used_form.get(f, 0) < want.get(f, 1) + (1 if len(day) >= 8 else 0) + loose]
        if used_pat.get(i['pat']) and not loose: fs = [f for f in fs if f not in used_pat.get('forms:' + i['pat'], [])]
        if not fs: continue
        f = fs[0] if random.random() < .6 else random.choice(fs)
        q = build(i, f); day.append(q); pool.remove(i)
        tp = topic(i['prompt'])
        if tp: tcount[tp] = tcount.get(tp, 0) + 1
        used_pat[i['pat']] = used_pat.get(i['pat'], 0) + 1; used_pat.setdefault('forms:' + i['pat'], []).append(f)
        used_form[f] = used_form.get(f, 0) + 1; used_key.add(k)
        last_seen['a:' + k] = n; last_seen[i['pat']] = n
    for x in list(EXTRA):   # top up from the 9 hand-written prototype questions, same topic rule
        if len(day) == 10: break
        if topic_ok(x['q'], tcount) and x['key'] not in used_key:
            day.append(dict(x)); EXTRA.remove(x); tp = topic(x['q'])
            if tp: tcount[tp] = tcount.get(tp, 0) + 1
    if len(day) < 10: print("SHORT", d, len(day), len(pool))
    day.sort(key=lambda q: (q['d'] == 'S', q['type'] == 'year'))   # Hard first, Super hard last
    if any('card' in q for q in day):   # match card sits in the middle
        cq = next(q for q in day if 'card' in q); day.remove(cq); day.insert(4, cq)
    pq = next(q for q in day if 'clubs' in q); day.remove(pq); day.insert(2, pq)   # guess the player is the third question
    if any('ff' in q for q in day):   # who scored? is the seventh
        fq = next(q for q in day if 'ff' in q); day.remove(fq); day.insert(6, fq)
    plan[str(NO0 + n)] = dict(date=d.isoformat(), questions=day)

json.dump(plan, open('/home/claude/bank/counter/plan.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
allq = [q for v in plan.values() for q in v['questions']]
print(len(plan), 'days', len(allq), 'questions', Counter(q['type'] for q in allq), Counter(q['d'] for q in allq),
      'cards', sum('card' in q for q in allq), 'spare left', len(pool))

# ---------- check: topic limits hold on every day ----------
for no, v in plan.items():
    c = Counter(topic(q.get('card', {}).get('comp', '') or q.get('ff', {}).get('comp', '') or q['q']) for q in v['questions'])
    bad = {k: n for k, n in c.items() if k and n > (2 if k in BIG else 1)}
    assert not bad, (v['date'], bad)
print('topic check OK')
