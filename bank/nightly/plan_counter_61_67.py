"""Nightly build 24 Dec 2026: Counter Attack No. 61-67 (Fri 15 - Thu 21 Jan 2027), drafted with the same rules as
bank/counter/plan.py (which it runs with these changes): 7 days from No. 61; spare Hard Fast Break questions not yet re-asked by
Counter Attack and not answers Counter Attack used in No. 54-60; seven new Guess the player cards (apps_raw.py, owner's wish list,
all retired); one Who scored? a day (goals.GOALS_61); no match cards this week (every unused card is a final already drawn);
no question on the same final as that day's Who scored?. Writes counter_61_67_plan.json for sign-off."""
import json, re, sys, sqlite3
sys.path.insert(0, '/home/claude/bank/counter')
OUT = '/home/claude/bank/nightly/counter_61_67_plan.json'
NEW = [  # name, letters, clue (Wikipedia page of each: nationality, position, honours), page
 ("Carlos Vela", "V", "Mexican forward", "Carlos_Vela"),
 ("Toby Alderweireld", "A", "Belgian centre-back", "Toby_Alderweireld"),
 ("Dimitri Payet", "P", "French attacking midfielder", "Dimitri_Payet"),
 ("Aaron Ramsey", "R", "Welsh midfielder who won the FA Cup", "Aaron_Ramsey"),
 ("Oscar", "O", "Brazilian attacking midfielder who won the Premier League", "Oscar_(footballer,_born_1991)"),
 ("Ashley Young", "Y", "English winger and full-back who won the Premier League", "Ashley_Young"),
 ("James Milner", "M", "English midfielder who won the Champions League", "James_Milner"),
]
src = open('/home/claude/bank/counter/plan.py').read()
def sub(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)
sub("START, DAYS, NO0 = datetime.date(2026, 12, 12), 34, 27", "START, DAYS, NO0 = datetime.date(2027, 1, 15), 7, 61")
sub("items = [i for i in items if i['pat'] not in ('season',) and i['src'][1]]",
    "items = [i for i in items if i['pat'] not in ('season',) and i['src'][1]]\n"
    "_ca = [json.loads(p) for p, e in c.execute(\"SELECT payload, ext_id FROM fact_question WHERE ext_id LIKE 'counter-attack:%'\")]\n"
    "_used = {q.get('from_qid') for q in _ca}\n"
    "_recent = {norm(json.loads(p).get('show','').split(':')[0]) for p, e in c.execute(\"SELECT payload, ext_id FROM fact_question WHERE ext_id LIKE 'counter-attack:%'\") if int(e.split(':')[1]) >= 54}\n"
    "items = [i for i in items if i['qid'] not in _used and norm(i['answer']) not in _recent]")
sub("from players import PLAYERS, W as WIKI", "import apps_raw; WIKI = apps_raw.W\nPLAYERS = [(n, l, cl, [r[1] for r in apps_raw.RAW[n][1]], pg) for n, l, cl, pg in __NEW__]")
sub("from goals import GOALS", "from goals import GOALS_61 as GOALS")
sub("slots = [round(k * DAYS / len(FFQ) + DAYS / len(FFQ) / 2) for k in range(len(FFQ))]", "slots = list(range(DAYS))")
sub("cards = [c for c in json.load(open('/home/claude/bank/counter/cards.json'))", "cards = [c for c in []")
sub("EXTRA = [dict(q, key=norm(q['show'])) for q in json.load(open('/home/claude/bank/counter/sample.json'))['questions'] if 'card' not in q]", "EXTRA = []")
sub("        if k in used_key or n - last_seen", "        _f = DAY_FF.get(n)\n        if _f and str(_f['ff']['year']) in i['year'] and topic(_f['ff']['comp']) == topic(i['prompt']): continue\n        if k in used_key or n - last_seen")
sub("open('/home/claude/bank/counter/plan.json', 'w')", "open(__OUT__, 'w')")
src = src.replace('__NEW__', 'NEW_PLAYERS').replace('__OUT__', 'OUT_PATH')
g = dict(NEW_PLAYERS=NEW, OUT_PATH=OUT, __name__='plan61')
exec(compile(src, 'plan.py (No. 61-67)', 'exec'), g)


# New questions written on 24 Dec 2026 for the days the spare pool couldn't fill (every answer would have repeated a Fast Break
# answer that day or the day before); each checked against the source page given
W, R = 'https://en.wikipedia.org/wiki/', 'https://rsssf.org/'
NEW_Q = {
 '65': [dict(type='letter', label='First letter', q='Which club won the 2012 Scottish Cup final? Tap the first letter.', a='H', ans='Heart of Midlothian', show='Heart of Midlothian (Hearts)',
             src=['Wikipedia: 2012 Scottish Cup final', W + '2012_Scottish_Cup_final'])],
 '66': [dict(type='tf', label='True or false', q='Belgium finished third at the 2018 World Cup.', a='true', ans='Belgium', show='True',
             src=['11v11: FIFA World Cup 2018 finals', 'https://www.11v11.com/competitions/fifa-world-cup/2018/finals/']),
        dict(type='letter', label='First letter', q='Who won the 2013 League Cup final? Tap the first letter.', a='S', ans='Swansea City', show='Swansea City',
             src=['Wikipedia: List of EFL Cup finals', W + 'List_of_EFL_Cup_finals']),
        dict(type='pick', label='Pick one', q="Who won the 2007 Ballon d'Or?", opts=['Cristiano Ronaldo', 'Didier Drogba', 'Kaká', 'Lionel Messi'], a='2', ans='Kaká', show='Kaká',
             src=["Wikipedia: 2007 Ballon d'Or", W + '2007_Ballon_d%27Or']),
        dict(type='pick', label='Pick one', q='Which country won Olympic gold in football at Sydney 2000?', opts=['Spain', 'Cameroon', 'Chile', 'Brazil'], a='1', ans='Cameroon', show='Cameroon',
             src=["Wikipedia: Football at the 2000 Summer Olympics, men's tournament", W + 'Football_at_the_2000_Summer_Olympics_%E2%80%93_Men%27s_tournament']),
        dict(type='tf', label='True or false', q='Paraguay won the 2011 Copa América.', a='false', ans='Uruguay', show='False: it was Uruguay',
             src=['RSSSF: Copa América 2011', R + 'tables/2011sa.html'])],
 '67': [dict(type='pick', label='Pick one', q='Which country finished third at the 2002 World Cup?', opts=['South Korea', 'Senegal', 'Germany', 'Turkey'], a='3', ans='Turkey', show='Turkey',
             src=['RSSSF: World Cup 2002', R + 'tables/2002f.html']),
        dict(type='tf', label='True or false', q='Portsmouth beat Cardiff City in the 2008 FA Cup final.', a='true', ans='Cardiff City', show='True',
             src=['RSSSF: England FA Cup 2007/08', R + 'tablese/engcup08.html']),
        dict(type='letter', label='First letter', q='Who won the 2004 UEFA Cup final? Tap the first letter.', a='V', ans='Valencia', show='Valencia',
             src=['Wikipedia: 2004 UEFA Cup final', W + '2004_UEFA_Cup_final']),
        dict(type='letter', label='First letter', q="Who won the 1995 Ballon d'Or? Tap the first letter of his surname.", a='W', ans='George Weah', show='George Weah',
             src=["Wikipedia: 1995 Ballon d'Or", W + '1995_Ballon_d%27Or']),
        dict(type='tf', label='True or false', q='Brazil won Olympic gold in football at London 2012.', a='false', ans='Mexico', show='False: it was Mexico',
             src=['RSSSF: Olympic football 2012', R + 'tableso/ol2012f.html'])],
}
# ---------- after plan.py's rules: people asked by first letter go by surname; then fill short days ----------
import datetime, unicodedata
from collections import Counter
norm, topic, topic_ok, clashes, build, forms = (g[k] for k in ('norm', 'topic', 'topic_ok', 'clashes', 'build', 'forms'))
PERSON_Q = re.compile(r"^(Which .*\b(strikers?|players?|managers?|midfielders?|defenders?|goalkeepers?|forwards?)\b|Who (scored|was top scorer|became|finished top))")
def surname_letter(name):
    parts = name.split(); last = parts[-1]
    if len(parts) > 1 and parts[-2].lower() in ('van', 'de', 'di', 'da', 'dos', 'del', 'der', 'le', 'la'): last = parts[-2]
    return unicodedata.normalize('NFKD', last)[0].upper()
def person_fix(q):
    """False drops the question (two answers); otherwise ask for the surname's letter"""
    if q['type'] != 'letter' or 'from_qid' not in q or not PERSON_Q.match(q['q']): return True
    if ' and ' in q['show']: return False
    if len(q['show'].split()) > 1:
        q['q'] = q['q'].replace('Tap the first letter.', 'Tap the first letter of his surname.'); q['a'] = surname_letter(q['show'])
    return True
plan = g['plan']; pool = g['pool']
# the spare pool runs dry (its answers are mostly the big countries and clubs Fast Break uses every day), so short days may also
# re-ask Hard Fast Break questions last played on or before Fri 4 Dec 2026 (six weeks before No. 61: Fast Break's reuse gap)
# and not scheduled again; the spare ones are still tried first
_db = sqlite3.connect(g['DB']); _db.row_factory = sqlite3.Row
_old = _db.execute("""SELECT q.question_id, q.prompt, q.answer, q.payload, s.title, s.url FROM fact_question q
  JOIN dim_game gg USING(game_id) LEFT JOIN dim_source s USING(source_id)
  WHERE gg.slug='fast-break' AND q.difficulty_id=3 AND q.status='approved'
  AND q.question_id IN (SELECT question_id FROM fact_schedule GROUP BY question_id HAVING MAX(date_key) <= 20261204)""").fetchall()
REUSED = []
for r in _old:
    p, a = r['prompt'], r['answer'].strip()
    if r['question_id'] in g['_used'] or norm(a) in g['_recent'] or not r['url']: continue
    pat = next((n for n, rx, _ in g['PAT'] if re.match(rx, p)), 'other')
    if pat == 'season': continue
    it = dict(qid=r['question_id'], prompt=p, answer=a, opts=(json.loads(r['payload'] or '{}').get('options') or []), pat=pat,
              src=[r['title'] or 'Source', r['url']], year=re.findall(r'\b(19\d\d|20\d\d)\b', p), reused=1)
    REUSED.append(it); g['items'].append(it)
g['random'].shuffle(REUSED)
for d in plan.values(): d['questions'] = [q for q in d['questions'] if person_fix(q)]
week = {no: {q['key'] for q in d['questions']} for no, d in plan.items()}
pool.sort(key=lambda i: (i['pat'] in ('played', 'topflight', 'clubwon'), i['qid'])); pool += REUSED
for no, d in sorted(plan.items(), key=lambda x: int(x[0])):
    day, n = d['questions'], int(no) - 61; dt = datetime.date.fromisoformat(d['date'])
    tc = Counter(t for t in (topic(q.get('ff', {}).get('comp', '') or q['q']) for q in day) if t)
    pats = Counter(i['pat'] for i in g['items'] for q in day if q.get('from_qid') == i['qid'])
    ffq = next(q for q in day if 'ff' in q)
    for i in list(pool):
        if len(day) == 10: break
        k = norm(i['answer'])
        if any(k in week[str(m)] for m in range(int(no) - 1, int(no) + 2) if str(m) in week): continue
        if pats[i['pat']] >= 2 or clashes(i, dt) or not topic_ok(i['prompt'], tc):
            continue
        if str(ffq['ff']['year']) in i['year'] and topic(ffq['ff']['comp']) == topic(i['prompt']): continue
        fc = Counter(q['type'] for q in day)
        fs = sorted(forms(i), key=lambda f: fc[f])
        if not fs: continue
        q = build(i, fs[0])
        if not person_fix(q): continue
        if i.get('reused'): q['reused'] = 1
        day.append(q); pool.remove(i); week[no].add(k); pats[i['pat']] += 1
        t = topic(i['prompt'])
        if t: tc[t] += 1
    if len(day) < 10 and False: print("STILL SHORT", no, len(day), dict(tc), dict(pats), [i["prompt"][:50] for i in pool][:80])
    for x in NEW_Q.get(no, []):   # new questions written for this week (draft), checked by the same rules
        it = dict(answer=x['ans'], prompt=x['q'], year=re.findall(r'\b(19\d\d|20\d\d)\b', x['q']))
        assert not clashes(it, dt) and topic_ok(x['q'], tc) and norm(x['ans']) not in week[no], (no, x['q'])
        q = {k: v for k, v in x.items() if k != 'ans'}; q.update(d='H', key=norm(x['ans']), new=1); day.append(q); week[no].add(q['key'])
        t = topic(x['q'])
        if t: tc[t] += 1
    assert len(day) == 10, (no, len(day))
    day.sort(key=lambda q: (q['d'] == 'S', q['type'] == 'year'))
    pq, fq = next(q for q in day if 'clubs' in q), next(q for q in day if 'ff' in q)
    day.remove(pq); day.remove(fq); day.insert(2, pq); day.insert(6, fq)   # Guess the player third, Who scored? seventh
json.dump(plan, open(OUT, 'w'), ensure_ascii=False, indent=1)

# Guess the player cards in today's format (careers.py): every spell with league apps (goals), loans marked, over 8 spells shows the first 8 and their years
import apps_raw
from crests import CRESTS
P = json.load(open(OUT))
for no, d in P.items():
    for q in d['questions']:
        if not q.get('clubs'): continue
        rows = apps_raw.RAW[q['show']][1]
        q['clubs'] = [dict(code=CRESTS[c][0], c1=CRESTS[c][1], c2=CRESTS[c][2], n=c, a=a, g=g_, **({'loan': 1} if l else {})) for _, c, a, g_, l in rows][:8]
        if len(rows) > 8: q['part'] = rows[0][0].split('–')[0] + '–' + max(y.split('–')[-1] for y, *_ in rows[:8])
        q['src'] = [f"Wikipedia: {q['show']}", apps_raw.W + apps_raw.RAW[q['show']][0]]
json.dump(P, open(OUT, 'w'), ensure_ascii=False, indent=1)
for no, d in sorted(P.items(), key=lambda x: int(x[0])):
    print(no, d['date'], [(q['label'][:6], q['show'][:28]) for q in d['questions']])
