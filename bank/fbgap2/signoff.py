"""Sign-off page for the Fast Break gap fill 2. python3 signoff.py -> signoff.html"""
import html, collections, gap2
css = open('/home/claude/bank/counter/signoff.html').read(); css = css[css.index('<meta'):css.index('</style>') + 8]
E_ = html.escape; LV = {'E': 'Easy', 'M': 'Medium', 'H': 'Hard'}
cnt = collections.Counter(q[4] for q in gap2.Q)
body = f'''<div class="wrap"><h1>Fast Break <i>gap fill</i></h1>
<p class="lede">New Fast Break questions for the gaps you listed on 15 Dec. Each topic is checked against what the bank already holds, so nothing here repeats an existing question. Every fact is checked against the source shown beside it. The correct answer is listed first in bold.</p>
<div class="figs"><div><b>{len(gap2.Q)}</b><span>questions</span></div><div><b>{cnt["E"]}</b><span>Easy</span></div><div><b>{cnt["M"]}</b><span>Medium</span></div><div><b>{cnt["H"]}</b><span>Hard</span></div></div>
<ul class="rules"><li>Once approved, they go into the bank as spares, and the scheduler spreads them across days under the usual variety rules.</li><li>Records that can still be broken are marked <span class="s">Live</span>, so the daily check re-checks them before they're used.</li><li>Ligue 1 appeared twice in your list, so it's covered once. Years with a shared top scorer are mostly left out, as a shared answer makes a poor question.</li></ul>'''
groups = collections.OrderedDict()
for q in gap2.Q: groups.setdefault(q[0], []).append(q)
n = 0
for topic, qs in groups.items():
    c = collections.Counter(q[4] for q in qs)
    body += f'<details open><summary><b>{E_(topic)}</b><span>{len(qs)} questions · {c["E"]} Easy, {c["M"]} Medium, {c["H"]} Hard</span></summary><div class="tw"><table><tbody>'
    for q in qs:
        n += 1; t, u = gap2.SRC[q[5]]; live = q[6] if len(q) > 6 else ''
        body += (f'<tr><td class="n">{n}</td><td><span class="t">{LV[q[4]]}</span>' + (f'<span class="s">Live</span>' if live else '') +
                 f'<div class="q">{E_(q[1])}</div><div class="o"><b style="color:var(--ink)">{E_(q[2])}</b> · ' + ' · '.join(E_(w) for w in q[3]) + '</div>' +
                 (f'<div class="o">{E_(live)}</div>' if live else '') + f'</td><td class="src"><a href="{E_(u)}">{E_(t)}</a></td></tr>')
    body += '</tbody></table></div></details>'
open('signoff.html', 'w').write('<title>Fast Break gap fill</title>\n' + css + '\n' + body + '</div>'); print(n)
