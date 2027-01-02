"""Ranked Highly No. 61-67 (Fri 15 - Thu 21 Jan 2027), nightly build Sat 2 Jan 2027. One approved, never-played reserve
(rh:bundesliga-goals-v2, banked 31 Dec) + 6 new chains. Every chain meets the owner's gap rule (calls 1-3: 20-30%, calls 4-5:
5-10%, measured |next - previous| / previous; mixed directions; no ties next to each other). Every value from the source named.
Days placed so no chain player is an answer in another game that day (e.g. the Champions League apps chain avoids Ronaldo's
Fast Break / Who's That Baller days; the Champions League goals chain avoids Benzema's Who's That Baller day, Sat 16 Jan).
live=1: a player is still playing, though outside the competition counted, so the figure should not move (the daily live-stat
check re-checks it the day before)."""
W='https://en.wikipedia.org/wiki/'
# (no, ext_id, theme, unit, difficulty, chain, source title, url, live, note)
RH=[
 (61,'rh:bundesliga-goals-v2',None,None,'M',None,None,None,0,'Approved reserve (banked 31 Dec 2026, never played).'),
 (62,'rh:cl-apps','Champions League appearances','apps','H',
  [['Cristiano Ronaldo',183],['Raúl',142],['Iker Casillas',177],['Andrés Iniesta',130],['Roberto Carlos',120],['Gerard Piqué',128]],
  'Wikipedia: List of footballers with 100 or more UEFA Champions League appearances',W+'List_of_footballers_with_100_or_more_UEFA_Champions_League_appearances',1,
  'Ronaldo still plays, outside Europe, so 183 is fixed unless he returns; flagged live. The other five are retired.'),
 (63,'rh:mufc-goals','Goals for Manchester United (all competitions)','goals','S',
  [['Wayne Rooney',253],['George Best',179],['Tommy Taylor',131],['Mark Hughes',163],['Dennis Viollet',179],['Joe Spence',168]],
  'Wikipedia: List of Manchester United F.C. records and statistics (top goalscorers)',W+'List_of_Manchester_United_F.C._records_and_statistics',0,
  'All six long gone from United. Best and Viollet share 179 but are never next to each other.'),
 (64,'rh:pl-goals-v3','Premier League goals','goals','M',
  [['Alan Shearer',260],['Sergio Agüero',184],['Robin van Persie',144],['Ian Wright',113],['Didier Drogba',104],['Dion Dublin',111]],
  'Wikipedia: List of footballers with 100 or more Premier League goals',W+'List_of_footballers_with_100_or_more_Premier_League_goals',0,
  'None of the six from the 1 Jan chain (Owen, Cole, Sheringham, Lampard, Defoe, Henry). All retired.'),
 (65,'rh:pl-assists','Premier League assists','assists','M',
  [['Ryan Giggs',162],['Kevin De Bruyne',119],['David Silva',93],['Thierry Henry',74],['David Beckham',80],['Teddy Sheringham',75]],
  'The Analyst (Opta): most Premier League assists in history (6 Dec 2026)','https://theanalyst.com/2025/04/most-premier-league-assists-in-history',1,
  'De Bruyne still plays, outside England, so 119 is fixed unless he returns; flagged live. Opta figures (the Premier League site can differ by one or two).'),
 (66,'rh:pl-clean-sheets','Premier League clean sheets','clean sheets','H',
  [['Petr Čech',202],['Mark Schwarzer',152],['Shay Given',113],['David Seaman',141],['Peter Schmeichel',128],['Nigel Martyn',137]],
  'Wikipedia: List of goalkeepers with 100 or more Premier League clean sheets',W+'List_of_goalkeepers_with_100_or_more_Premier_League_clean_sheets',0,
  'All six retired. Left out the 132 cluster (Van der Sar, Howard, Friedel).'),
 (67,'rh:cl-goals','Champions League goals','goals','H',
  [['Karim Benzema',90],['Raúl',71],['Ruud van Nistelrooy',56],['Sergio Agüero',41],['Didier Drogba',44],['Andriy Shevchenko',48]],
  'Wikipedia: List of UEFA Champions League top scorers',W+'List_of_UEFA_Champions_League_top_scorers',1,
  'Champions League era only. Benzema still plays, outside Europe, so 90 is fixed unless he returns; flagged live. The rest are retired.'),
]
BANDS=[(20,30)]*3+[(5,10)]*2
def gaps(ch): return [abs(b[1]-a[1])/a[1]*100 for a,b in zip(ch,ch[1:])]
def ok(ch):
    g=gaps(ch); ups=sum(b[1]>a[1] for a,b in zip(ch,ch[1:]))
    return len(g)==5 and all(lo<=x<=hi for x,(lo,hi) in zip(g,BANDS)) and ups not in (0,5) and all(a[1]!=b[1] for a,b in zip(ch,ch[1:]))
