"""Builds the 30 Nov 2026 Fast Break batch from data.py: questions, four options (right answer first), grade, source."""
import json, random, csv, re, sys
sys.path.insert(0, '.'); from data import *
R = random.Random(20261130); Q = []
def add(topic, q, ans, pool, d, src, key, exclude=()):
    opts = [o for o in dict.fromkeys(pool) if o != ans and o not in exclude]
    R.shuffle(opts); Q.append(dict(topic=topic, key=key, q=q, options=[ans] + opts[:3], d=d, src=src))
def yr_opts(y, ys):   # years near the right one, from the list where possible
    near = sorted({str(x) for x in ys if x != y}, key=lambda x: abs(int(x[:4]) - int(str(y)[:4])))[:6]; return near
def seas_near(s, all_s): return sorted([x for x in all_s if x != s], key=lambda x: abs(int(x[:4]) - int(s[:4])))[:5]
once = lambda lst: {w for w in {w for _, w in lst} if sum(1 for _, x in lst if x == w) == 1}

# MLS Cup (2000-2020 hard, rest medium); reverse for clubs that won once in this span
for y, w in MLS:
    d = 'H' if y <= 2020 else 'M'
    add('MLS Cup', f'Which club won the {y} MLS Cup?', w, MLS_POOL, d, 'mls', f'mls:{y}')
    if w in once(MLS): add('MLS Cup', f'In which year since 2000 did {w} win the MLS Cup?', str(y), yr_opts(y, [x for x, _ in MLS]), d, 'mls', f'mls-r:{y}')
# Saudi Pro League (all medium)
for s, w in SAU:
    add('Saudi Pro League', f'Which club won the {s} Saudi Pro League?', w, SAU_POOL, 'M', 'sau', f'sau:{s}')
    if w in once(SAU): add('Saudi Pro League', f'In which season did {w} win the Saudi Pro League title, between 2021–22 and 2025–26?', s, [x for x, _ in SAU], 'M', 'sau', f'sau-r:{s}')
# Scottish champions (2000-2020 hard, rest medium) and records from the last 10 years (medium)
for s, w in SCO:
    d = 'H' if int(s[:4]) <= 2019 else 'M'
    add('Scottish football', f'Which club won the Scottish top flight in {s}?', w, SCO_POOL, d, 'sco', f'sco:{s}')
for key, q, a, opts in [
    ('sco-rec:9', 'How many Scottish league titles in a row did Celtic win from 2011–12 to 2019–20?', '9', ['8', '10', '7']),
    ('sco-rec:55', "Rangers' 2020–21 Scottish title was their what number?", '55th', ['54th', '56th', '50th']),
    ('sco-rec:56', "Celtic's 2025–26 Scottish title was their what number?", '56th', ['55th', '54th', '50th']),
    ('sco-rec:hearts', 'Which club finished runners-up to Celtic in the 2025–26 Scottish Premiership?', 'Heart of Midlothian', ['Rangers', 'Aberdeen', 'Hibernian']),
    ('sco-rec:aberdeen', 'Which club were runners-up in four Scottish Premiership seasons in a row, from 2014–15 to 2017–18?', 'Aberdeen', ['Motherwell', 'Rangers', 'Heart of Midlothian']),
    ('sco-rec:1985', 'No club outside Celtic and Rangers has won the Scottish title since which season?', '1984–85', ['1994–95', '1979–80', '1989–90'])]:
    Q.append(dict(topic='Scottish football', key=key, q=q, options=[a] + opts, d='M', src='sco'))
# Premier League champions (to 2009-10 hard, 2010-11 to 2019-20 medium, 2020-21 on easy)
SEAS = [s for s, _ in PL]
for s, w in PL:
    y = int(s[:4]); d = 'H' if y <= 2009 else 'M' if y <= 2019 else 'E'
    add('Premier League champions', f'Which club won the Premier League in {s}?', w, PL_POOL, d, 'pl', f'pl:{s}')
    if w in once(PL): add('Premier League champions', f'In which season did {w} win the Premier League?', s, seas_near(s, SEAS), d, 'pl', f'pl-r:{s}')
# Championship winners and play-off final winners (2000-2020 hard, rest medium)
for s, w in CH:
    d = 'H' if int(s[:4]) <= 2019 else 'M'; lg = 'the First Division (now the Championship)' if int(s[:4]) <= 2003 else 'the Championship'
    add('Championship', f'Which club won {lg} in {s}?', w, EFL_POOL, d, 'ch', f'ch:{s}')
    if w in once(CH): add('Championship', f'In which season since 2000 did {w} win {lg}?', s, seas_near(s, [x for x, _ in CH]), d, 'ch', f'ch-r:{s}')
for y, w in PO:
    d = 'H' if y <= 2020 else 'M'; lg = 'First Division' if y <= 2004 else 'Championship'
    add('Championship play-offs', f'Which club won the {y} {lg} play-off final?', w, EFL_POOL, d, 'po', f'po:{y}')
    if w in once(PO): add('Championship play-offs', f'In which year since 2000 did {w} win the second-tier play-off final?', str(y), yr_opts(y, [x for x, _ in PO]), d, 'po', f'po-r:{y}')
# AFCON (2000-2020 hard, rest medium)
for y, w in AFC:
    d = 'H' if int(y) <= 2020 else 'M'
    if y == '2025': add('AFCON', 'Which country were awarded the 2025 Africa Cup of Nations title after Senegal walked off in the final?', w, AFC_POOL, d, 'afc', f'afc:{y}', exclude={'Senegal'}); continue
    add('AFCON', f'Which country won the {y} Africa Cup of Nations?', w, AFC_POOL, d, 'afc', f'afc:{y}')
    if w in once(AFC): add('AFCON', f'Which Africa Cup of Nations since 2000 did {w} win?', y, yr_opts(y, [x for x, _ in AFC]), d, 'afc', f'afc-r:{y}')
# Copa America (2000-2020 hard, rest medium)
for y, w in COPA:
    d = 'H' if int(y) <= 2020 else 'M'
    add('Copa América', f'Which country won the {y} Copa América?', w, COPA_POOL, d, 'copa', f'copa:{y}')
    if w in once(COPA): add('Copa América', f'In which year since 2000 did {w} win the Copa América?', y, yr_opts(y, [x for x, _ in COPA]), d, 'copa', f'copa-r:{y}')
# Grounds (all easy)
CLUBS = sorted({c for c, _, _ in GR})
for c, g, cur in GR:
    q = f'Which club plays its home games at {g}?' if cur else f'Which club used to play at {g}?'
    same = {x for x, gg, _ in GR if gg == g}
    add('Grounds', q, c, CLUBS, 'E', 'gr', f'gr:{c}:{g}', exclude=same | ({'Wimbledon'}))
# Nicknames (all medium); clubs sharing a nickname are kept out of each other's options
NCLUBS = [c for c, _ in NICK]
for c, n in NICK:
    add('Nicknames', f"Which club is nicknamed '{n}'?", c, NCLUBS, 'M', 'nick', f'nick:{c}', exclude=SHARED.get(n, set()))
# Badges (all medium)
BCLUBS = [c for c, _ in BADGE]
for c, b in BADGE:
    add('Badges', f"Which club's badge features {b}?", c, BCLUBS, 'M', 'badge', f'badge:{c}', exclude=BADGE_CLASH.get(c, set()))
# Managers who finished each season (2010-11 to 2019-20 medium, 2020-21 on easy); options: other managers that season
for s, m in MGR.items():
    d = 'M' if int(s[:4]) <= 2019 else 'E'
    for c, who in m.items():
        add('Managers', f'Who was in charge of {c} at the end of the {s} Premier League season?', who, list(m.values()), d, 'mgr', f'mgr:{s}:{c}')
for x in Q:
    assert len(x['options']) == 4 and len(set(x['options'])) == 4, x
json.dump(Q, open('batch.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(Q), Counter(x['d'] for x in Q), Counter(x['topic'] for x in Q))
