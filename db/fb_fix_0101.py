"""1 Jan 2027 (owner: Fast Break to keep the club, player and day-before rules). For each Fast Break day from tomorrow that
breaks one, drops only the questions that break it (the later ones in the day) and re-picks the same number at the same
levels from the approved bank under every scheduler rule; the rest of the day stays. Days are fixed in order, because
a day's answers feed the next day's day-before rule. Use: python3 fb_fix_0101.py [--write]; TDKO_DB=<copy> for a trial."""
import sys, json, datetime, collections, scheduler as M
c = M.connect(M.DB); b = M.Bank(c); g = 'fast-break'; write = '--write' in sys.argv
start = (datetime.date.today() - datetime.date(2026, 11, 16)).days + 2
pinned = {r[0] for r in c.execute("SELECT question_id FROM fact_question WHERE ext_id BETWEEN 'fast-break:2143' AND 'fast-break:2149'")}
report = []
sourced = {r[0] for r in c.execute('SELECT question_id FROM fact_question WHERE source_id IS NOT NULL')}   # sign-off pages show a source for every swap-in
for no in sorted(n for n in b.days[g] if n >= start):
    picks = sorted(b.days[g][no]); before = b.day_answers(no - 1)
    keep, drop, cc, people = [], [], collections.Counter(), set()
    for s, q in sorted(picks, key=lambda sq: sq[1] not in pinned):   # pinned (shirt numbers) first: they stay on their day
        x = b.q[q]
        bad = (any(cc[k] >= M.FB_SAME_CLUB for k in x['clubs']) or (x['people'] & people)
               or (x['person_answer'] and x['person_answer'] in before))
        if bad and q not in pinned: drop.append(q); continue
        keep.append(q); cc.update(x['clubs']); people |= x['people']
    if not drop: continue
    lv = collections.Counter(b.q[q]['diff'] for _, q in picks)
    for q in [q for _, q in picks]: b.used[q].remove(no)
    pool = [q for q in b.q.values() if q['game'] == g and b.free(q['id'], no) and q['id'] not in keep and q['id'] in sourced]
    import random; rnd = random.Random(f'2026:fix:{no}'); rnd.shuffle(pool); pool.sort(key=lambda q: b.last_used(q['id']))
    for mix in [(lv['e'], lv['m'], lv['h'])] + [m for m in M.FB_MIXES if m != (lv['e'], lv['m'], lv['h'])]:   # same mix first, then the owner's fallbacks
        if any(sum(1 for q in keep if b.q[q]['diff'] == l) > n for l, n in zip('emh', mix)): continue
        new, why = b._fb_day(pool, dict(zip('emh', mix)), keep, b._busy_shapes(no), before)
        if new: break
    if not new: print(f'No. {no}: could not fix ({why})'); sys.exit(1)
    b.place(g, no, new)
    added = [q for _, q in new if q not in keep]
    report.append({'no': no, 'out': drop, 'in': added})
    if write:
        k = M.ensure_day(c, no); c.execute('DELETE FROM fact_schedule WHERE date_key=? AND game_id=?', (k, b.games[g]))
        for s, q in new: c.execute('INSERT INTO fact_schedule VALUES(?,?,?,?)', (k, b.games[g], s, q))
if write: c.commit()
json.dump(report, open('/home/claude/bank/fbfix_0101.json', 'w'), indent=1)
print(len(report), 'days changed,', sum(len(r['out']) for r in report), 'questions swapped;', 'WRITTEN' if write else 'dry run')
