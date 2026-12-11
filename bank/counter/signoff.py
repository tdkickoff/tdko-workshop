"""Builds signoff.html (Counter Attack sign-off page) from plan.json."""
import json, html, datetime
from collections import Counter
P = json.load(open('/home/claude/bank/counter/plan.json')); e = html.escape
allq = [q for v in P.values() for q in v['questions']]
TN = {'tf': 'True or false', 'pick': 'Pick one', 'letter': 'First letter', 'year': 'Year', 'num': 'Number'}
def origin(q):
    if 'card' in q: return 'Match card'
    if 'clubs' in q: return 'Guess the player'
    if 'ff' in q: return 'Who scored? (illustration)'
    return 'Fast Break bank' if q.get('from_qid') else 'Written new'
oc = Counter(origin(q) for q in allq); tc = Counter(q['type'] for q in allq); dc = Counter(q['d'] for q in allq)
def ans(q):
    if q['type'] == 'pick': return e(q['opts'][int(q['a'])])
    if q['type'] == 'tf': return e(q['show'])
    if q['type'] == 'letter':
        alt = q['a'].split('|'); return f"<b>{e(alt[0])}</b>{' (or ' + e('/'.join(alt[1:])) + ')' if len(alt) > 1 else ''} · {e(q['show'])}"
    return f"<b>{e(q['a'])}</b>" + (f" · {e(q['show'])}" if q['show'] != q['a'] else '')
def crest(c):
    return f"<span class=cr style='background:{c['c1']};border-color:{c['c2']}'>{e(c['code'])}</span>"
def extra(q):
    if 'card' in q:
        c = q['card']; ev = ''.join(f"<li><span>{e(x[0])}</span>{'●' if x[1] == 'goal' else '○'} {e(x[2])}</li>" for x in c['events'])
        return f"<div class=mc><div>{e(c['comp'])} · {e(c['venue'])}</div><b>? {e(c['score'])} ?</b><div>{e(c['note'])}</div><ul>{ev}</ul></div>"
    if 'clubs' in q:
        return "<ol class=cc>" + ''.join(f"<li>{crest(c)}{e(c['n'])}{' <small>loan</small>' if c.get('loan') else ''}</li>" for c in q['clubs']) + "</ol>"
    if 'ff' in q:
        f = q['ff']
        return (f"<div class=mc><div>{e(f['comp'])} · {e(f['city'])} · {f['year']} · {e(f['min'])} · {e(f['score'])}</div>"
                f"<div>{e(f['shoot'][0])} attacking, {e(f['defend'][0])} defending, keeper {e(f['keeper'])}. Animated: the last pass, then the finish into the net. "
                f"Dot positions are our illustration.</div></div>")
    if q['type'] == 'pick': return '<div class=o>' + ' · '.join(e(o) for o in q['opts']) + '</div>'
    return ''
days = ''
for no, v in P.items():
    d = datetime.date.fromisoformat(v['date']); lab = d.strftime('%a ') + str(d.day) + d.strftime(' %b')
    rows = ''.join(f"""<tr><td class=n>{k+1}</td><td><span class='t'>{e(q['label'] if q['label'] in ('Guess the player', 'Guess the match') else TN[q['type']])}</span>{'<span class=s>Super hard</span>' if q['d'] == 'S' else ''}{extra(q)}<div class=q>{e(q['q'])}</div></td><td class=a>{ans(q)}</td><td class=src><a href="{e(q['src'][1])}" target=_blank rel=noopener>{e(q['src'][0])}</a>{'<br><a href="'+e(q['src2'][1])+'" target=_blank rel=noopener>'+e(q['src2'][0])+'</a>' if q.get('src2') else ''}<small>{origin(q)}</small></td></tr>""" for k, q in enumerate(v['questions']))
    pl = next(q['show'] for q in v['questions'] if 'clubs' in q)
    days += f"<details{' open' if no == '27' else ''}><summary><b>{lab}</b><span>No. {no}</span><span>Player: {e(pl)}</span>{'<span>Match card</span>' if any('card' in q for q in v['questions']) else ''}{'<span>Who scored?</span>' if any('ff' in q for q in v['questions']) else ''}</summary><div class=tw><table>{rows}</table></div></details>"
CSS = """:root{--bg:#F2F4F1;--s:#fff;--ink:#0E1712;--mu:#5D6A62;--line:#D7DDD8;--acc:#0A8A4A;--soft:#E7ECE8}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0B110E;--s:#121A16;--ink:#EAF0EC;--mu:#8A988F;--line:#24302A;--acc:#34D27F;--soft:#1A241F}}
:root[data-theme=dark]{--bg:#0B110E;--s:#121A16;--ink:#EAF0EC;--mu:#8A988F;--line:#24302A;--acc:#34D27F;--soft:#1A241F}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 Archivo,system-ui,sans-serif;padding:24px max(4vw,16px,env(safe-area-inset-right,0px)) 48px max(4vw,16px,env(safe-area-inset-left,0px))}
.wrap{max-width:1100px;margin:0 auto;display:flex;flex-direction:column;gap:14px}
h1{font-weight:900;font-stretch:70%;font-size:clamp(34px,6vw,52px);line-height:1;margin:0;text-transform:uppercase} h1 i{font-style:normal;color:var(--acc)}
.lede{margin:0;font-size:17px;max-width:70ch}
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(9em,1fr));gap:8px}
.figs div{background:var(--s);border:1px solid var(--line);padding:12px} .figs b{display:block;font-weight:900;font-stretch:70%;font-size:34px;line-height:1} .figs span{font-size:13px;color:var(--mu)}
ul.rules{margin:0;padding-left:18px;max-width:80ch} ul.rules li{margin:3px 0}
details{background:var(--s);border:1px solid var(--line)}
summary{cursor:pointer;padding:12px 14px;display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline} summary b{font-weight:800;font-size:17px} summary span{font-size:13px;color:var(--mu)}
.tw{overflow-x:auto} table{border-collapse:collapse;width:100%;font-size:14px}
td{border-top:1px solid var(--line);padding:9px 10px;vertical-align:top} td.n{color:var(--mu);width:28px} td.a{width:24%} td.src{width:22%;font-size:13px} td.src small{display:block;color:var(--mu)}
a{color:var(--acc)}
.t{font-size:12px;font-weight:700;padding:1px 6px;background:var(--soft);margin-right:6px} .s{font-size:12px;font-weight:700;padding:1px 6px;background:var(--ink);color:var(--bg)}
.q{margin-top:4px} .o{margin-top:4px;color:var(--mu);font-size:13px}
.mc{margin-top:6px;background:var(--soft);padding:8px 10px;font-size:13px} .mc b{display:block;font-size:18px} .mc ul{list-style:none;margin:4px 0 0;padding:0} .mc li span{display:inline-block;width:40px;color:var(--mu)}
.cc{margin:6px 0 0;padding:6px 10px 6px 30px;background:var(--soft);font-size:13px;columns:2;column-gap:16px} .cc li{margin:2px 0;break-inside:avoid} .cc small{color:var(--mu);text-transform:uppercase;font-size:10px}
.cr{display:inline-block;min-width:30px;margin-right:6px;padding:0 3px;border:2px solid;border-radius:0 0 8px 8px;font:600 9px/14px 'IBM Plex Mono',monospace;text-align:center;color:#fff;text-shadow:0 0 2px #000}
@media(max-width:640px){table,tbody,tr,td{display:block;width:auto!important} td{border:0;padding:4px 12px} tr{border-top:1px solid var(--line);padding:6px 0} td.n{display:none} .cc{columns:1}}"""
page = f"""<title>Counter Attack sign-off</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@500;600&display=swap">
<style>{CSS}</style>
<div class=wrap>
<h1>Counter <i>Attack</i> sign-off</h1>
<p class=lede>Ten questions a day from Sat 12 Dec to Thu 14 Jan (No. 27–60), the same end date as every other daily game, with a Guess the player question every day. Nothing is loaded until you approve. Tap a day to open it.</p>
<div class=figs><div><b>{len(allq)}</b><span>questions, 34 days</span></div><div><b>{oc['Fast Break bank']}</b><span>from the Fast Break bank</span></div><div><b>{oc['Guess the player']}</b><span>guess the player, one a day</span></div><div><b>{oc['Who scored? (illustration)']}</b><span>who scored? freeze frames</span></div><div><b>{oc['Match card']}</b><span>match cards</span></div><div><b>{dc['S']}</b><span>Super hard, the rest Hard</span></div></div>
<ul class=rules>
<li><b>Guess the player (new):</b> question 3 every day. The card shows the player's clubs in order, each as the same kind of crest as Cup Run, and the question gives a subtle clue: nationality, position and, where there is one, a big honour (Ballon d'Or, World Cup or Champions League). Tap the first letter of his surname. 34 retired players, each used once, no more than 8 clubs. Every career is checked against the player's Wikipedia infobox, which is linked as the source. A return to a club counts as a new spell. Loans are left out unless the player had fewer than five permanent spells (Beckham, Shevchenko, Rui Costa, Xabi Alonso). Rui Costa takes C or R, and Xabi Alonso takes A or X.</li>
<li><b>Who scored? (new):</b> 10 famous final goals, about one every three days, as question 7. An illustrated pitch plays the last pass and the finish into the net, then loops while you answer. The card names the competition, city, year, minute, score, both teams and the keeper. The dot positions are our own drawing and the card says "Illustration"; everything else is sourced (match reports for how the goal went in, Stats Hub for the minute, assist and keepers). Their finals' match cards are taken out, so the scorers aren't given away on another day. From Fri 15 Jan: one a day.</li>
<li><b>Forms:</b> {tc['letter']} first letter (players and match cards included), {tc['tf']} true or false, {tc['pick']} pick one, {tc['year']} year.</li>
<li><b>From the bank:</b> unused Hard Fast Break questions, already sourced and approved, re-asked in Counter Attack's forms. Each one comes out of the Fast Break pool, so no question appears in both games. That leaves {388 - oc['Fast Break bank']} unused Hard Fast Break questions, about three months of Fast Break's one Hard question a day.</li>
<li><b>Match cards:</b> 7: Euro 2021, Europa League 2021–25 (Stats Hub) and Moscow 2008 (UEFA). Score, goals and big moments only.</li>
<li><b>First letter:</b> only used where the first letter is clear-cut, never for names like FC… or Borussia…, or surnames with van or de. Where a place has two common names, both letters count: Vienna (V or W), Cologne (C or K), Soviet Union (S or U).</li>
<li><b>One competition at a time:</b> never two questions on the same niche competition in a day (MLS Cup, Africa Cup of Nations, Copa América, play-offs, Scottish, Olympics, Ballon d'Or), and no more than two on a big one (World Cup, Euros, Champions League, UEFA Cup/Europa League, FA Cup, League Cup, top flights). Checked on every day.</li>
<li><b>Variety and clashes:</b> one question per pattern a day, two at most for the biggest patterns, and then in different forms. No answer twice in a day, and the same answer at least 4 days apart. No answer used by any other daily game that day or the day before, players included. No question on the same final or season as that day's Fast Break.</li>
<li><b>Checked:</b> every day played through at phone size. All 340 questions fit on one screen, including the 8-club histories, and every day reaches full time.</li>
</ul>
{days}
</div>"""
open('/home/claude/bank/counter/signoff.html', 'w').write(page); print(len(page), oc)
