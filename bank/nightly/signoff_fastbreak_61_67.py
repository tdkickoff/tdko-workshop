"""Sign-off page for the nightly Fast Break week No. 61-67. Run after plan_fastbreak_61_67.py:
TDKO_DB=<scratch copy> python3 signoff_fastbreak_61_67.py fastbreak-signoff-61-67.html"""
import os, sys, json, html, sqlite3, datetime, collections
sys.path.insert(0, '/home/claude/db'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scheduler as S
from fastbreak_61_67 import NEW, EXCLUDE, SRC_EXTRA
E = html.escape; LV = {'e': 'Easy', 'm': 'Medium', 'h': 'Hard'}
FAM = {'nationality': 'Which country', 'transfer': 'Transfer', 'winner': 'Winner', 'manager': 'Manager', 'scorer': 'Scorer', 'ground': 'Ground / city',
       'nickname': 'Nickname', 'badge': 'Badge', 'final-runner-up': 'Beaten finalist', 'final-venue': 'Venue / host', 'record': 'Record', 'award': 'Award'}
plan = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fastbreak_61_67_plan.json')))
c = S.connect(); b = S.Bank(c)
real = sqlite3.connect('/home/claude/db/tdko.db')
newids = {n['id'] for n in NEW}
day = lambda no: datetime.date(2026, 11, 16) + datetime.timedelta(days=int(no) - 1)
css = open('/home/claude/bank/fbgap2/signoff.html').read(); css = css[css.index('<meta'):css.index('</style>') + 8]
fams_all = collections.Counter(); rows = ''
for no, exts in plan.items():
    qs = [c.execute('SELECT q.question_id, q.ext_id, q.prompt, q.answer, q.payload, q.live, s.title, s.url FROM fact_question q LEFT JOIN dim_source s USING(source_id) WHERE ext_id=?', (e,)).fetchone() for e in exts]
    lv = collections.Counter(b.q[q[0]]['diff'] for q in qs); fam = collections.Counter(FAM.get(b.q[q[0]]['family'], 'Other') for q in qs); fams_all.update(fam)
    rows += (f'<details{" open" if no == "61" else ""}><summary><b>No. {no} · {day(no):%a %-d %b}</b><span>{lv["e"]} Easy · {lv["m"]} Medium · {lv["h"]} Hard</span>'
             f'<span>{" · ".join(f"{k} {v}" for k, v in fam.most_common())}</span></summary><div class="tw"><table><tbody>')
    for i, (qid, ext, prompt, ans, pl, live, st, su) in enumerate(qs, 1):
        p = json.loads(pl); opts = [o for o in p.get('options', []) if o != ans]
        last = [r[0] for r in real.execute('SELECT d.day_no FROM fact_schedule s JOIN dim_date d USING(date_key) WHERE question_id=? ORDER BY 1', (qid,))]
        tag = '<span class="s">New</span>' if ext in newids else f'<span class="t">Bank · last No. {last[-1]} ({day(last[-1]):%-d %b})</span>' if last else '<span class="t">Bank · first use</span>'
        if not su and ext in SRC_EXTRA: st, su = SRC_EXTRA[ext]
        src = f'<a href="{E(su)}">{E(st)}</a>' if su else E(st or 'source on the original sign-off')
        rows += (f'<tr><td class="n">{i}</td><td><span class="t">{LV[b.q[qid]["diff"]]}</span>{tag}' + ('<span class="s">Live</span>' if live else '') +
                 f'<div class="q">{E(prompt)}</div><div class="o"><b style="color:var(--ink)">{E(ans)}</b> · {" · ".join(E(o) for o in opts)}</div></td>'
                 f'<td class="src">{src}<small>{E(ext)}</small></td></tr>')
    rows += '</tbody></table></div></details>'
newlist = ''.join(f'<li><b>No. {n["day"]}</b>: {E(n["q"])} <b>{E(n["a"])}</b> · <a href="{E(n["url"])}">{E(n["src"])}</a></li>' for n in NEW)
body = f'''<div class="wrap"><h1>Fast Break <i>No. 61–67</i></h1>
<p class="lede">Fast Break for Fri 15 – Thu 21 Jan 2027 (nightly build, Wed 23 Dec). 20 questions a day, 10 Easy · 9 Medium · 1 Hard every day, easy first. Approve to load and schedule; nothing is in the bank or on the calendar yet.</p>
<div class="figs"><div><b>140</b><span>questions, 7 days</span></div><div><b>14</b><span>new Easy transfer questions</span></div><div><b>126</b><span>approved bank questions, reused</span></div><div><b>10 / 9 / 1</b><span>every day</span></div></div>
<p class="lede" style="font-size:15px"><b>Question types over the week:</b> {" · ".join(f"{k} {v}" for k, v in fams_all.most_common())}</p>
<ul class="rules">
<li><b>New:</b> 14 Easy transfer questions from your queue (players on the Who's That Baller / In The Mixer lists), two a day at Q1–2, mixing joining, leaving and loan moves, year always given. Each has a club's or news report linked. They take Easy slots that would otherwise be 'which country', but each day still has 3 'which country' questions (the type cap).</li>
<li><b>Reused:</b> every other question is already approved and last played 6+ weeks before (the Fast Break reuse gap); its source is the one on its original sign-off. Seven older questions had no source stored; sources are added for them now and saved with the week.</li>
<li><b>Checked</b> (checks.py passes, plus extra checks on this week): at most 3 of one type, 2 of one shape, 3 on one competition (2 on a big cup, 1 on a niche one like MLS, AFCON, Ballon d'Or, play-offs, Scottish); no club in more than 2 questions a day; no player twice in a day; no person's name as an answer two days running; no answer twice in a day.</li>
<li><b>Kept out this week:</b> {"; ".join(f"{E(k)}: {E(v)}" for k, v in EXCLUDE.items())}. Worth retiring fast-break:1640 as a duplicate.</li>
<li><b>Note:</b> big clubs and countries do appear as answers on back-to-back days (as on earlier weeks); with 20 questions a day a strict ban isn't workable.</li></ul>
<details><summary><b>The 14 new questions</b><span>with sources</span></summary><ul class="rules" style="padding:0 14px 12px 32px">{newlist}</ul></details>
{rows}</div>'''
meta = '<meta name="claude:search" content="Sign-off page for one week of Fast Break football quiz questions. Each day lists 20 multiple-choice questions with level, answer, wrong options and source, in collapsible days.">'
open(sys.argv[1], 'w').write('<!DOCTYPE html>\n<title>Fast Break sign-off 15–21 Jan</title>\n' + meta + '\n<meta name="viewport" content="width=device-width,initial-scale=1">\n' + css + '\n' + body)
print('written')
