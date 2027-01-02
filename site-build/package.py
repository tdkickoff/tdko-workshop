"""Copies the built site into the tdko-site repository folder, ready to commit and push."""
import os, shutil
R='/home/claude/site-build/'; OUT='/home/claude/tdko-site/'
ICONS='<link rel="icon" type="image/png" href="/icon-512.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#13221A">'
HEAD=('<!doctype html><html lang="en"><head><meta charset="utf-8">'
      '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'+ICONS+
      '<meta name="description" content="Free football puzzles every day, new at midnight. Play solo, or take on your mates live in Multiplayer.">'
      '<meta property="og:title" content="The Daily Kick Off"><meta property="og:description" content="Free football puzzles every day, new at midnight. Play solo, or take on your mates live in Multiplayer.">'
      '<meta property="og:image" content="https://tdko.app/og-image-v3.png"><meta property="og:url" content="https://tdko.app/"><meta name="twitter:card" content="summary_large_image">')
import subprocess; subprocess.run(['python3',R+'make_xmas.py'],check=True); subprocess.run(['python3',R+'make_cupsp.py'],check=True)
h=open(R+'the-daily-kick-off.html').read()
open(OUT+'index.html','w').write(HEAD+'</head><body>'+h+'</body></html>')
CUPS=[e+x for e in ('fa-cup','ucl-md7','ucl-md8','fa-cup-r4') for x in ['']+['-%d'%n for n in range(1,7)]]   # Cup Special pages (make_cupsp.py EVENTS)
for f in CUPS+['fast-break','whos-that-baller','in-the-mixer','link-up-play','squad-goals','shirt-swap','tiki-taka-toe','offside','top-four','ranked-highly','clean-sweep','cup-run','twelve-days','twelve-days-1','twelve-days-2','twelve-days-3','twelve-days-4','twelve-days-5','twelve-days-6','twelve-days-7','twelve-days-8','twelve-days-9','twelve-days-10','twelve-days-11','twelve-days-12','contact','privacy','tester','training-ground','stats-login','terms','multiplayer','tv','how-to-host','multiplayer-faq','faq','account','leaderboards']:
    s=open(R+f+'.html').read(); assert s.startswith('<!doctype html>'), f
    open(OUT+f+'.html','w').write(s.replace('<meta charset="utf-8">','<meta charset="utf-8">'+ICONS,1))
shutil.copy(R+'mp-built.js', OUT+'mp.js')   # mp.js plus Counter Attack's shared drawing, joined by make_mp.py
shutil.copy(R+'osk.js', OUT+'osk.js')
os.makedirs(OUT+'img/host',exist_ok=True)
for f in os.listdir(R+'img/host'): shutil.copy(R+'img/host/'+f, OUT+'img/host/'+f)
# live/: the Tiki-Taka-Toe stats grid files, published on their own by bank/stats/publish.sh and never cached long (_headers)
os.makedirs(OUT+'live',exist_ok=True)
for f in os.listdir(R+'live'): shutil.copy(R+'live/'+f, OUT+'live/'+f)
os.makedirs(OUT+'data',exist_ok=True)
for f in os.listdir(R+'data'): shutil.copy(R+'data/'+f, OUT+'data/'+f)
# Stats and Scheduler are separate pages (owner, 1 Jan 2027); the old Performance address sends bookmarks to the right one
for f in ('stats', 'scheduler'): shutil.copy(R+f+'.built.html', OUT+f+'.html')
open(OUT+'performance.html','w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>TDKO stats</title><script>location.replace(location.hash==="#scheduler"?"scheduler.html":"stats.html")</script><meta http-equiv="refresh" content="0;url=stats.html"></head><body></body></html>')
# every page uses the same theme start-up (pages built elsewhere, like 12 Days and Performance, still carry the old one)
_old=open(R+'theme-init.old.html').read(); _new=open(R+'theme-init.html').read()
for f in os.listdir(OUT):
    if f.endswith('.html'):
        x=open(OUT+f).read()
        if _old in x: open(OUT+f,'w').write(x.replace(_old,_new))
print('packaged into', OUT)
# Training Ground game concepts (Counter Attack): built from the packaged Cup Run page's head
subprocess.run(['python3',R+'make_concepts.py'],check=True)
