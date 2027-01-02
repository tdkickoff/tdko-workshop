# Research for Squad Goals XIs and Ranked Highly chains. Fetched 2 Jan 2027.
# Every figure below came from a page fetched in this session (URLs given).
# Rows run front (forwards) to back (goalkeeper), each row left to right (LB/LW first).

XI = {
 'avl82': dict(id='avl82', team='Aston Villa', type='club', comp='European Cup final', year=1982,
  cap='Dennis Mortimer',
  score='Aston Villa 1-0 Bayern Munich (De Kuip, Rotterdam, 26 May 1982, att. 46,000)',
  scorers=["Peter Withe 67'"],
  rows=[
   [['Tony Morley','LW','ENG'],['Gary Shaw','FW','ENG'],['Peter Withe','FW','ENG']],
   [['Gordon Cowans','MF','ENG'],['Dennis Mortimer','MF','ENG'],['Des Bremner','MF','SCO']],
   [['Gary Williams','LB','ENG'],['Allan Evans','CB','SCO'],['Ken McNaught','CB','SCO'],['Kenny Swain','RB','ENG']],
   [['Jimmy Rimmer','GK','ENG']]],
  note=("Rimmer started but went off injured (shoulder) in the 9th minute (RSSSF; Wikipedia says 'after 10 minutes'); "
        "Nigel Spink (ENG, born Chelmsford), in only his second first-team game, came on and kept a clean sheet. "
        "Wikipedia's mirror template labels Withe RW and Shaw CF; RSSSF lists Shaw, Withe, Morley as the front three, "
        "so both are coded FW here."),
  story=("In Villa's first season in the European Cup, keeper Jimmy Rimmer went off injured after nine minutes and "
         "reserve Nigel Spink, in only his second first-team game, kept Bayern out. Peter Withe turned in Tony Morley's "
         "cross in the 67th minute to win it 1-0 in Rotterdam."),
  source=['https://ipfs.ssi.eecc.de/ipns/en.wikipedia-on-ipfs.org/wiki/1982_European_Cup_Final',
          'https://rsssf.org/ec/ec198182.html',
          'https://en.wikipedia.org/wiki/1982_European_Cup_final',
          'https://www.uefa.com/uefachampionsleague/news/0254-0d7b1e154752-f2cfb521c62d-1000--1981-82-withe-brings-villa-glory/',
          'https://www.statscrew.com/worldfootball/roster/t-ASTVI909/y-1981']),

 'nfo79': dict(id='nfo79', team='Nottingham Forest', type='club', comp='European Cup final', year=1979,
  cap='John McGovern',
  score='Nottingham Forest 1-0 Malmö FF (Olympiastadion, Munich, 30 May 1979)',
  scorers=['Trevor Francis 45+ (first-half injury time, header)'],
  rows=[
   [['Tony Woodcock','FW','ENG'],['Garry Birtles','FW','ENG']],
   [['John Robertson','LW','SCO'],['Ian Bowyer','MF','ENG'],['John McGovern','MF','SCO'],['Trevor Francis','RW','ENG']],
   [['Frank Clark','LB','ENG'],['Kenny Burns','CB','SCO'],['Larry Lloyd','CB','ENG'],['Viv Anderson','RB','ENG']],
   [['Peter Shilton','GK','ENG']]],
  note=("Wikipedia template shows Robertson LM and Francis RM; the article text says Francis 'started on the right wing', "
        "so RW/LW used. Attendance: infobox 68,500, article text 68,000 (Wikipedia disagrees with itself)."),
  story=("Forest had been in the second tier only two years earlier. Trevor Francis, Britain's first £1 million player, "
         "was playing his first European club game and headed in John Robertson's cross at the far post in first-half "
         "injury time to beat Malmö 1-0 in Munich."),
  source=['https://ipfs.ssi.eecc.de/ipns/en.wikipedia-on-ipfs.org/wiki/1979_European_Cup_Final',
          'https://en.wikipedia.org/wiki/1979_European_Cup_final',
          'https://statscrew.com/worldfootball/roster/t-NOTFO877/y-1978']),

 'sun73': dict(id='sun73', team='Sunderland', type='club', comp='FA Cup final', year=1973,
  cap='Bobby Kerr',
  score='Sunderland 1-0 Leeds United (Wembley, 5 May 1973, att. 100,000)',
  scorers=["Ian Porterfield 32'"],
  rows=[
   [['Dennis Tueart','LW','ENG'],['Vic Halom','FW','ENG'],['Billy Hughes','RW','SCO']],
   [['Ian Porterfield','MF','SCO'],['Micky Horswill','MF','ENG'],['Bobby Kerr','MF','SCO']],
   [['Ron Guthrie','LB','ENG'],['Richie Pitt','CB','ENG'],['Dave Watson','CB','ENG'],['Dick Malone','RB','SCO']],
   [['Jimmy Montgomery','GK','ENG']]],
  note=("Positions from Wikipedia's template (RB Malone, LB Guthrie, CM Horswill, CB Watson, CB Pitt, RCM Kerr, RW Hughes, "
        "ST Halom, LCM Porterfield, LW Tueart). Sub David Young unused. Manager Bob Stokoe."),
  story=("Second Division Sunderland beat holders Leeds in one of the FA Cup's biggest shocks, the first second-tier "
         "winners since West Brom in 1931. Ian Porterfield scored in the 32nd minute, and Jimmy Montgomery's save from "
         "Trevor Cherry's header then Peter Lorimer's follow-up onto the bar kept Leeds out."),
  source=['https://ipfs.ssi.eecc.de/ipns/en.wikipedia-on-ipfs.org/wiki/1973_FA_Cup_Final',
          'https://en.wikipedia.org/wiki/1973_FA_Cup_final',
          'https://www.statscrew.com/worldfootball/roster/t-SUNAF825/y-1972']),
}
# Nationality codes: from birthplace country on statscrew rosters (hometown column; no nationality column exists).

# European Cup / Champions League goals, competition proper (qualifying excluded), per Wikipedia top scorers list
# (includes results through 2025-26). Status: 'retired' = finished; 'active' = still playing (outside UEFA club
# football); 'in UCL' = could still add. Bold active markers did not come through; status inferred from the page's
# career years and NOT separately verified this session.
_G = 'https://en.wikipedia.org/wiki/List_of_UEFA_Champions_League_top_scorers'
UCL_GOALS = [
 ('Cristiano Ronaldo', 140, 'active', _G),   # 2003-2022; not in UEFA club football
 ('Lionel Messi', 129, 'active', _G),        # 2005-2023
 ('Karim Benzema', 90, 'active', _G),        # 2005-2023
 ('Raúl', 71, 'retired', _G),
 ('Ruud van Nistelrooy', 56, 'retired', _G),
 ('Thierry Henry', 50, 'retired', _G),
 ('Alfredo Di Stéfano', 49, 'retired', _G),  # European Cup era
 ('Andriy Shevchenko', 48, 'retired', _G),
 ('Zlatan Ibrahimović', 48, 'retired', _G),
 ('Eusébio', 46, 'retired', _G),             # European Cup era
 ('Filippo Inzaghi', 46, 'retired', _G),
 ('Didier Drogba', 44, 'retired', _G),
 ('Neymar', 43, 'active', _G),               # 2013-2022
 ('Alessandro Del Piero', 42, 'retired', _G),
 ('Sergio Agüero', 41, 'retired', _G),
 ('Ferenc Puskás', 36, 'retired', _G),       # European Cup era
 ('Edinson Cavani', 35, 'active', _G),       # 2011-2022
 ('Gerd Müller', 34, 'retired', _G),         # European Cup era
 ('Fernando Morientes', 33, 'retired', _G),
 ('Arjen Robben', 31, 'retired', _G),
 ("Samuel Eto'o", 30, 'retired', _G),
 ('Wayne Rooney', 30, 'retired', _G),
 ('Kaká', 30, 'retired', _G),
 ('Paco Gento', 30, 'retired', _G),          # European Cup era
 # Still in UEFA club football (can add): Lewandowski 109 (2011-2026), Mbappé 76, Haaland 62, Kane 58,
 # Salah 50 (2013-2026), Vinícius Júnior 35, Dembélé 32. Thomas Müller 57 (2009-2025, left Bayern).
]

# Champions League appearances (this list counts the Champions League era only, from 1992-93, so pre-1992
# European Cup games are NOT included, e.g. Maldini's).
_A = 'https://en.wikipedia.org/wiki/List_of_footballers_with_100_or_more_UEFA_Champions_League_appearances'
UCL_APPS = [
 ('Cristiano Ronaldo', 183, 'active', _A),
 ('Iker Casillas', 177, 'retired', _A),
 ('Lionel Messi', 163, 'active', _A),
 ('Karim Benzema', 152, 'active', _A),
 ('Xavi', 151, 'retired', _A),
 ('Toni Kroos', 151, 'retired', _A),
 ('Raúl', 142, 'retired', _A),
 ('Sergio Ramos', 142, 'active', _A),        # 2005-2023; not in UEFA club football
 ('Ryan Giggs', 141, 'retired', _A),
 ('Andrés Iniesta', 130, 'retired', _A),
 ('Sergio Busquets', 129, 'active', _A),     # 2008-2022
 ('Gerard Piqué', 128, 'retired', _A),
 ('Clarence Seedorf', 125, 'retired', _A),
 ('Paul Scholes', 124, 'retired', _A),
 ('Gianluigi Buffon', 124, 'retired', _A),
 ('Zlatan Ibrahimović', 124, 'retired', _A),
 ('Roberto Carlos', 120, 'retired', _A),
 ('Xabi Alonso', 119, 'retired', _A),
 ('Carles Puyol', 115, 'retired', _A),
 ('Thierry Henry', 112, 'retired', _A),
 ('Philipp Lahm', 112, 'retired', _A),
 ('Petr Čech', 111, 'retired', _A),
 ('Dani Alves', 111, 'retired', _A),
 ('Paolo Maldini', 109, 'retired', _A),
 ('Gary Neville', 109, 'retired', _A),
 ('John Terry', 109, 'retired', _A),
 ('Andrea Pirlo', 108, 'retired', _A),
 ('Víctor Valdés', 106, 'retired', _A),
 ('Frank Lampard', 105, 'retired', _A),
 ('Oliver Kahn', 103, 'retired', _A),
 ('Marcelo', 102, 'retired', _A),
 # Still able to add: Manuel Neuer 164 (2007-), Thomas Müller 163 (2009-2025), Lewandowski 144 (2011-2026),
 # Luka Modrić 142 (2010-2025). Gerrard, Schweinsteiger, Nesta not in the 100+ table.
]

# Stadium capacities. 'infobox' = the stadium article's infobox; 'list' = Wikipedia "List of football stadiums in
# England" (several stadium articles could not be opened this session). Where checked, the list matched the
# infobox except The Hawthorns and Old Trafford (see notes).
_L = 'https://en.wikipedia.org/wiki/List_of_football_stadiums_in_England'
CAPACITY = [
 ('Manchester United', 'Old Trafford', 74244, _L),  # list; wikiwand infobox copy says 74,310 (older copy?)
 ('Tottenham Hotspur', 'Tottenham Hotspur Stadium', 62850, 'https://en.wikipedia.org/wiki/Tottenham_Hotspur_Stadium'),
 ('West Ham United', 'London Stadium', 62500, _L),
 ('Liverpool', 'Anfield', 61276, 'https://en.wikipedia.org/wiki/Anfield'),
 ('Manchester City', 'Etihad Stadium', 61038, _L),   # wikiwand copy still shows old 53,600: ignore
 ('Arsenal', 'Emirates Stadium', 60704, 'https://en.wikipedia.org/wiki/Emirates_Stadium'),
 ('Everton', 'Hill Dickinson Stadium', 52769, 'https://en.wikipedia.org/wiki/Hill_Dickinson_Stadium'),  # home since 2025-26
 ('Newcastle United', "St James' Park", 52719, _L),
 ('Sunderland', 'Stadium of Light', 48095, _L),     # EFL Championship list says 49,000
 ('Aston Villa', 'Villa Park', 43205, 'https://en.wikipedia.org/wiki/Villa_Park'),  # infobox: 'currently reduced to 36,887'
 ('Chelsea', 'Stamford Bridge', 40044, 'https://en.wikipedia.org/wiki/Stamford_Bridge_(stadium)'),
 ('Leeds United', 'Elland Road', 37645, _L),        # Championship list 37,633
 ('Sheffield Wednesday', 'Hillsborough', 34835, _L),  # Championship list 34,845
 ('Derby County', 'Pride Park', 32956, _L),
 ('Coventry City', 'Coventry Building Society Arena', 32609, _L),
 ('Southampton', "St Mary's Stadium", 32384, _L),
 ('Leicester City', 'King Power Stadium', 32259, _L),
 ('Sheffield United', 'Bramall Lane', 32050, _L),
 ('Wolverhampton Wanderers', 'Molineux Stadium', 31750, _L),
 ('Blackburn Rovers', 'Ewood Park', 31363, _L),     # Championship list 31,367
 ('Nottingham Forest', 'City Ground', 30404, _L),
 ('Ipswich Town', 'Portman Road', 29813, _L),       # Championship list 30,294
 ('Bolton Wanderers', 'Toughsheet Community Stadium', 28018, _L),
 ('Charlton Athletic', 'The Valley', 27111, _L),
 ('West Bromwich Albion', 'The Hawthorns', 27087, 'https://en.wikipedia.org/wiki/The_Hawthorns'),  # list 26,688; Championship list 26,868
 ('Crystal Palace', 'Selhurst Park', 25194, _L),
 ('Wigan Athletic', 'Brick Community Stadium', 25133, _L),  # Championship list 25,138
 ('Huddersfield Town', 'Kirklees Stadium', 24329, _L),
 ('Preston North End', 'Deepdale', 23404, _L),
 ('Barnsley', 'Oakwell', 23287, _L),
 ('Burnley', 'Turf Moor', 21990, _L),               # Championship list 21,944
 ('Portsmouth', 'Fratton Park', 20899, _L),         # Championship list 20,867
 ('Blackpool', 'Bloomfield Road', 16616, _L),
 # AFC Wimbledon, Plough Lane 9,150 (list): a different club from the 1988 FA Cup winners Wimbledon FC (not checked this session) - left out.
]
CAPACITY_SOURCES_ALSO = ['https://en.wikipedia.org/wiki/List_of_EFL_Championship_stadiums', 'https://wikiwand.com/EN/Old_Trafford']
