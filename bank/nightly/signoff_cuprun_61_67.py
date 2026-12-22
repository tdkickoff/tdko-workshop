import json,re,datetime,sys
from cuprun_61_67 import CR
s=open('/home/claude/bank/jan/cuprun-signoff.html').read()
d0=datetime.date(2026,11,16)
for c in CR: c['day']=(d0+datetime.timedelta(days=c['no']-1)).strftime('%a %-d %b')
s=s.replace('<title>Cup Run Sign-off Jan</title>','<title>Cup Run sign-off 15–21 Jan</title>')
a=s.index('<h1>'); b=s.index('<div id="list">')
intro='''<h1>Cup Run <i>sign-off</i></h1><p>7 cup runs for No. 61–67, Fri 15 to Thu 21 Jan 2027 (nightly build, 22 Dec). Players see every team the winner beat (in order, with scores) and guess the winner. Tap a day to see the full run.</p>
<p class="note"><b>From the owner's Cup Run list:</b> Galatasaray (UEFA Cup 2000), Liverpool (Champions League 2005), Roma (Conference League 2022) and Middlesbrough (League Cup 2004). <b>Gaps filled:</b> Argentina (World Cup 1978) and West Germany (Euro 1980), the next missing World Cup and Euros. <b>New competition:</b> Chelsea (Club World Cup 2025), because every other competition was used in the last 2 weeks. Say if you'd rather not add the Club World Cup.</p>
<p class="note"><b>How they were checked:</b> every result comes from the page linked under each run (RSSSF for six; Chelsea from 101greatgoals, checked against 11v11). Scores are from the winner's side, so a defeat shows as 1–3. European group games show both results; two-legged ties show the aggregate. Galatasaray's run starts in the UEFA Cup third round (they came down from the Champions League groups). <b>Hard:</b> Galatasaray, Argentina 1978 and West Germany 1980 (2000 or earlier); the rest Medium.</p>
<p class="note"><b>Spacing:</b> no competition repeats within 2 weeks (League Cup last on 7 Jan, World Cup 3 Jan, FA Cup 13 Jan). <b>Next:</b> once approved, the Squad Goals list gains these 7 finals (rule: every Cup Run winner gets its XI).</p>
'''
s=s[:a]+intro+s[b:]
s=re.sub(r'const D=\[.*?\];',lambda m:'const D='+json.dumps(CR,ensure_ascii=False)+';',s,count=1,flags=re.S)
assert 'che-cwc-2025' in s
open(sys.argv[1],'w').write(s)
