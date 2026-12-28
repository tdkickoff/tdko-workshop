"""Sign-off page for the nightly In The Mixer week No. 61-67. python3 signoff_mixer_61_67.py out.html"""
import sys, datetime, html, urllib.parse
from mixer_61_67 import MIX
e=html.escape; d0=datetime.date(2026,11,16)
css=open('/home/claude/bank/jan/cuprun-signoff.html').read()
css=css[css.index('<link'):css.index('</head>')]
lv={1:'Easy',2:'Medium'}
def card(m):
    day=(d0+datetime.timedelta(days=m['no']-1)).strftime('%a %-d %b')
    n=sum(c.isalpha() for c in m['name'])
    rows=[('Mixed-up phrase',m['phrase']),('Shown',f"{n} letters · {len(m['name'].split())} word{'s' if len(m['name'].split())>1 else ''} in the name"),
          ('Hint 1 (−30)',m['hints'][0]),('Hint 2 (−30)',m['hints'][1]),('Full time',m['blurb']),('Accepted',', '.join(m['aliases']))]
    t=urllib.parse.unquote(m['src'].rsplit('/',1)[1]).replace('_',' ')
    return (f'<section><h2>No. {m["no"]} · {day} · {lv[m["d"]]}</h2><h3>{e(m["name"])}</h3>'
      +''.join(f'<div class="r"><span>{e(a)}</span><span>{e(b)}</span></div>' for a,b in rows)
      +f'<p class="src">Source: <a href="{m["src"]}">Wikipedia: {e(t)}</a> (hints and full-time line). Letters checked: the phrase uses exactly the letters of the name.</p></section>')
body=f'''<h1>In The Mixer <i>sign-off</i></h1>
<p>7 anagrams for No. 61–67, Fri 15 to Thu 21 Jan 2027 (nightly build, Mon 28 Dec). The next seven names on your In The Mixer list. Weekend and the long Shevchenko phrase are Medium; the rest Easy.</p>
<p class="note"><b>Skipped for now:</b> Thierry Henry (next on the list): his letters make no clean phrase (the best were along the lines of "Hey Herr Tiny R"). He stays on the list for a later week; say if you'd rather have a rough phrase now.</p>
<p class="note"><b>Days chosen to avoid clashes:</b> Neymar is Who's That Baller on Fri 15 and a Counter Attack answer on Sun 17, so he goes on Thu 21; Shevchenko is a Fast Break answer on Fri 15, so Wed 20; Beckham is a Tiki-Taka-Toe answer on Thu 14, so Mon 18. Nobody here is an answer in any game on the same day or the day before, and checks.py passes with the week loaded (dry run on a copy).</p>
<p class="note"><b>Please check:</b> Eto'o's name shows as 10 letters, 2 words; "etoo", "eto o" and "eto'o" are all accepted. Xavi's phrase "Via X" is short, like Rodri's "Dr Rio".</p>
{"".join(card(m) for m in MIX)}
<p class="note"><b>Also tonight (wording fixes, already on the preview):</b> 30 players checked for 'Which country did/does X play for'. 9 still play, so their questions now say "does": Alexis Sánchez, N'Golo Kanté, Mason Mount, Romelu Lukaku, Thiago Silva, Álvaro Morata, Philippe Coutinho, Trent Alexander-Arnold, Roberto Firmino (current clubs on Stats Hub). 21 retired, left as "did". Juan Mata and Raheem Sterling held back: no club on Stats Hub since May 2026, status unclear.</p>
<p class="note"><b>Once approved:</b> load with <code>bank/nightly/load_mixer_61_67.py</code>, run checks.py, rebuild and publish. In The Mixer then runs to Thu 21 Jan.</p>'''
open(sys.argv[1],'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>In The Mixer sign-off 15–21 Jan</title>
<meta name="claude:search" content="Sign-off sheet for a week of In The Mixer football anagram puzzles. Each card shows the mixed-up phrase, the two hints and the full-time line with its source, for approval before the puzzles go into the bank.">
{css}</head><body><div class="w">{body}</div></body></html>''')
