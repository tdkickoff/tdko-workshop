"""Top Four No. 61-67 (Fri 15 - Thu 21 Jan 2027), nightly build Fri 1 Jan 2027. 7 new sets (no unplayed reserves left).
Every figure from the source named; all four in each set have finished at that club / with that country, so nothing can change.
Spacing: Liverpool set Fri (Gerrard is Offside's odd one out Tue 19 Jan); Chelsea set Sun (Terry/Lampard in Offside Tue 19 Jan);
Serie A set Wed (Buffon is Who's That Baller Sun 17 Jan); Scotland set Thu 21 (Ranked Highly Thu 14 Jan is a Scotland caps chain)."""
W='https://en.wikipedia.org/wiki/'
TF=[
 (61,'lfc-apps','Appearances for Liverpool','M',[('Ian Callaghan',857),('Jamie Carragher',737),('Steven Gerrard',710),('Ray Clemence',665)],'apps',
  'Wikipedia: List of Liverpool F.C. records and statistics (most appearances, as of 26 Aug 2025)',W+'List_of_Liverpool_F.C._records_and_statistics',
  'Emlyn Hughes also 665 (tied with Clemence), so left out.'),
 (62,'wc-matches','World Cup matches played','H',[('Lothar Matthäus',25),('Miroslav Klose',24),('Paolo Maldini',23),('Cafu',20)],'matches',
  'The Analyst: most World Cup appearances by a player (20 Jul 2026, after the 2026 finals)','https://theanalyst.com/articles/most-world-cup-appearances-by-a-player',
  'Messi (34) and Ronaldo (27) left out: still playing. All four retired.'),
 (63,'chelsea-apps','Appearances for Chelsea','H',[('Ron Harris',795),('Peter Bonetti',729),('John Terry',717),('Frank Lampard',648)],'apps',
  'Wikipedia: List of Chelsea F.C. records and statistics (most appearances, competitive matches)',W+'List_of_Chelsea_F.C._records_and_statistics',
  'The club top four.'),
 (64,'ni-caps','Northern Ireland caps','M',[('Steven Davis',140),('Pat Jennings',119),('Aaron Hughes',112),('David Healy',95)],'caps',
  'Wikipedia: Northern Ireland national football team records and statistics (as of 8 Jun 2026)',W+'Northern_Ireland_national_football_team_records_and_statistics',
  'Jonny Evans (107) left out to keep gaps clear. All four retired from international football.'),
 (65,'mcfc-goals','Goals for Manchester City (all competitions)','H',[('Sergio Agüero',260),('Eric Brook',177),('Tommy Johnson',166),('Francis Lee',148)],'goals',
  "Manchester City: Haaland and Eric Brook, City's top scorers (2 Dec 2026)",'https://www.mancity.com/news/mens/erling-haaland-eric-brook-city-second-top-scorer-63929053',
  'Haaland (178) left out: still at City.'),
 (66,'seriea-apps','Serie A appearances','M',[('Gianluigi Buffon',657),('Paolo Maldini',647),('Francesco Totti',619),('Javier Zanetti',615)],'apps',
  'RSSSF: Italy, all-time most matches played in Serie A (updated 5 Jun 2026)','https://rsssf.org/players/ital-seriea-matches.html',
  'The all-time top four, all retired.'),
 (67,'sco-caps','Scotland caps','M',[('Kenny Dalglish',102),('Jim Leighton',91),('Darren Fletcher',80),('Alex McLeish',77)],'caps',
  'Wikipedia: Scotland national football team records and statistics (as of 13 Nov 2026)',W+'Scotland_national_football_team_records_and_statistics',
  'Robertson (103), McGinn (94), Christie and McTominay left out: still playing. All four retired.'),
]
def payload(t):
    no,i,q,d,items,unit,src,url,note=t
    return dict(id=i,q=q,top='Most',bottom='Fewest',items=[[p,f'{v} {unit}'] for p,v in items],src=src,url=url)
