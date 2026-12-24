"""Sign-off page for the nightly Counter Attack build, No. 61-67 (Fri 15 - Thu 21 Jan 2027): reuses bank/counter/signoff.py's
layout and helpers with this week's plan, and adds league apps (goals) on the Guess the player cards."""
import json
src = open('/home/claude/bank/counter/signoff.py').read()
src = src.replace("/home/claude/bank/counter/plan.json", "/home/claude/bank/nightly/counter_61_67_plan.json")
src = src.replace("{e(c['n'])}{' <small>loan</small>' if c.get('loan') else ''}", "{e(c['n'])} {c.get('a', '')} ({c.get('g', '')}){' <small>loan</small>' if c.get('loan') else ''}")
src = src.replace("if no == '27'", "if no == '61'")
src = src.replace("""    return 'Fast Break bank' if q.get('from_qid') else 'Written new'""",
                  """    return ('Fast Break bank (re-asked, last played by 4 Dec)' if q.get('reused') else 'Fast Break bank') if q.get('from_qid') else 'Written new (draft)'""")
head, _ = src.split('page = f"""', 1)
exec(compile(head, 'signoff.py', 'exec'))
pl = [next(q for q in v['questions'] if 'clubs' in q) for v in P.values()]
parts = [f"{e(q['show'])} ({q['part']}, first 8 spells)" for q in pl if q.get('part')]
page = f"""<!DOCTYPE html>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Counter Attack sign-off · No. 61–67</title>
<meta name="claude:search" content="Sign-off page for a week of daily football quiz questions. Each day lists ten questions with their answers, the club careers and goal illustrations they use, and a source link for every item, for the owner to approve before loading.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@500;600&display=swap">
<style>{CSS}</style>
<div class=wrap>
<h1>Counter <i>Attack</i> · No. 61–67</h1>
<p class=lede>Nightly build, Thu 24 Dec. Ten questions a day for Fri 15 – Thu 21 Jan. Approve and it goes in the bank and live. Tap a day to open it.</p>
<div class=figs><div><b>{len(allq)}</b><span>questions, 7 days</span></div><div><b>{oc['Fast Break bank']}</b><span>from the Fast Break bank</span></div><div><b>{oc['Written new (draft)']}</b><span>written new</span></div><div><b>7</b><span>new players</span></div><div><b>7</b><span>new Who scored? goals</span></div><div><b>{dc['S']}</b><span>Super hard, the rest Hard</span></div></div>
<ul class=rules>
<li><b>Guess the player (question 3):</b> seven new players from your wish list, all retired: Milner, Vela, Ramsey, Oscar, Payet, Alderweireld, Ashley Young. Every senior spell from the Wikipedia infobox, in order, with league apps (goals); loans marked. Longer than 8 spells shows the first 8 with years: {'; '.join(parts) or 'none'}. Mata (not retired: a free agent since Sep 2026) and Marcelo (page couldn't be read in full) were left out.</li>
<li><b>Who scored? (question 7), one a day from Fri 15 Jan:</b> Origi 2019, Di María 2022, Coman 2020, Mbappé 2018, Bale 2018, Mandžukić 2017, Éder 2016. Dot positions are our drawing; the rest is sourced. Stats Hub has no Champions League finals, so those keepers and passers come from UEFA / Sky / ESPN / FourFourTwo reports. Check: Bale's 64' is from ESPN only, and Mbappé's passer (Lucas Hernández) from Stats Hub only.</li>
<li><b>No match cards this week:</b> every unused card is a final that already has a Who scored? goal.</li>
<li><b>Forms:</b> {tc['letter']} first letter (players and goals included), {tc['tf']} true or false, {tc['pick']} pick one, {tc['year']} year.</li>
<li><b>New questions:</b> the spare Hard Fast Break questions ran short on Tue 19 – Thu 21 Jan (their answers are mostly the big countries and clubs Fast Break uses on those days), so 11 are written new, each checked on the linked page. People asked by first letter now go by surname (Aubameyang A, Ibrahimović I, Cúper C, Odejayi O).</li>
<li><b>Rules held:</b> no answer twice in a day or on the next day; no answer any other game uses that day or the day before; one question per niche competition a day, two at most for big ones; no question on the same final as that day's Who scored? goal. checks.py passes.</li>
<li><b>Spare Hard Fast Break questions left after this:</b> 76, nearly all with answers Fast Break uses often. Future weeks will need more new Hard questions.</li>
</ul>
{days}
</div>"""
open('/home/claude/bank/nightly/counter-signoff-61-67.html', 'w').write(page); print(len(page), oc)
