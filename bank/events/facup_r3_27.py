"""Cup Special: FA Cup Third Round, Fri 8 – Mon 11 Jan 2027 (moved from 9–10 Jan, owner 11 Dec 2026). 6 puzzles, all released on 8 Jan (owner's 2027 schedule). Approved by the owner 8 Dec 2026.
Games: Fast Break, Who's That Baller, Squad Goals, Ranked Highly, Shirt Swap (7 letters), In The Mixer. Colours: Dark Blue, Red, Silver, White, Light Blue."""
SHOCKS=('The FA: classic FA Cup third round upsets (Jan 2023)','https://www.thefa.com/news/2023/jan/04/fa-cup-third-round-classic-upsets-20230401')
STEVENAGE=('Sky Sports: Toon sent tumbling out (9 Jan 2011)','https://www.skysports.com/football/news/11678/6641957/toon-sent-tumbling-out')
# Held out of the daily (Fast Break and Counter Attack re-asks) and Squad Goals until the event ends: db/scheduler.py reads HOLD_UNTIL, db/checks.py tests it.
# 1 Jan 2027: 11 bank questions swapped out because the daily had since used them (or re-asked them in Counter Attack), one on 11 Jan itself; Man City no longer the answer twice.
HOLD_UNTIL='2027-01-11'
# Fast Break: 20 questions. bank = approved question already in the bank (never used in the daily); new = written for this event
FB={'e':[('bank',707),('bank',737),('bank',755),('bank',765),('bank',2234),('bank',2238),
         ('new','Which reigning league champions lost 2–1 at Wrexham in the 1992 FA Cup third round?',['Arsenal','Liverpool','Leeds United','Manchester United'],SHOCKS)],
    'm':[('bank',778),('bank',779),('bank',784),('bank',812),('bank',2244),
         ('new','Which League Two club beat Newcastle 3–1 in the FA Cup third round in January 2011?',['Stevenage','Burton Albion','Accrington Stanley','Morecambe'],STEVENAGE),
         ('new','Which League One club won 1–0 at Old Trafford in the 2010 FA Cup third round?',['Leeds United','Norwich City','Southampton','Charlton Athletic'],SHOCKS)],
    'h':[('bank',720),('bank',742),('bank',2246),
         ('new',"Which non-league club knocked Newcastle out of the 1972 FA Cup, helped by Ronnie Radford's long-range goal?",['Hereford United','Yeovil Town','Altrincham','Telford United'],SHOCKS),
         ('new','Which non-league club beat 1987 FA Cup winners Coventry City in the 1989 third round?',['Sutton United','Woking','Kidderminster Harriers','Enfield'],SHOCKS),
         ('new',"Which Isthmian League club won 4–2 at West Brom in the 1991 third round, with a Tim Buzaglo hat-trick?",['Woking','Sutton United','Enfield','Barnet'],SHOCKS)]}
WTB=dict(name='Ashley Cole',aliases=['ashley cole','cole'],position='Defender',nationality='England',youth='Arsenal',
 clubs=[['Arsenal',156,8],['Crystal Palace (loan)',14,1],['Chelsea',229,7],['Roma',11,0],['LA Galaxy',89,3],['Derby County',9,0]],
 caps=107,capGoals=0,apps=508,goals=19,honour=['FA Cup winner (a record 7 times)','2002–2010'],award=['Premier League champion (3 times)','2002–2010'],
 blurb='Won the FA Cup seven times, three with Arsenal and four with Chelsea: more than any other player in history.')
# Wikipedia infobox (league apps/goals); FotMob career in numbers (league titles)
SQUAD='squad:wim88'   # Wimbledon, 1988 FA Cup final (approved, held back for this event)
SQUAD_STORY=("Wimbledon 1–0 Liverpool, 1988 FA Cup final. Lawrie Sanchez headed in Dennis Wise's free kick after 37 minutes, and Dave Beasant became "
             "the first keeper to save a penalty in a Wembley FA Cup final, from John Aldridge. Liverpool were the league champions; Wimbledon had been "
             "in the Football League for only 11 years, and it is still their only FA Cup.")   # https://en.wikipedia.org/wiki/1988_FA_Cup_final
RH=dict(id='facup-wins',theme='FA Cup wins',unit='FA Cups',d='M',asof='16 May 2026 (after the 2026 final)',
 chain=[['Everton',5],['Arsenal',14],['Newcastle United',6],['Manchester United',13],['Aston Villa',7],['Manchester City',8]])
# LiveScore (Apr 2026) most FA Cup wins by club; Man City 8 after the 2026 final (confirmed by the owner 8 Dec 2026)
SS=dict(len=7,name='Jesse Lingard',clue='Scored the winner in the 2016 FA Cup final')   # https://www.thefa.com/news/2016/may/21/palace-v-man-united-report
MIX=dict(name='Aaron Ramsey',phrase='Aroma Yearns',aliases=['ramsey'],blurb='Scored the FA Cup final winner twice: in extra time against Hull in 2014 and against Chelsea in 2017.',
 hints=['Born in Caerphilly and came through at Cardiff City.','Joined Arsenal in 2008.'])   # https://en.wikipedia.org/wiki/Aaron_Ramsey
