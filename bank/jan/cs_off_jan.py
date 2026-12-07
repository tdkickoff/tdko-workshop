"""Clean Sweep and Offside No. 54–60 (Fri 8 – Thu 14 Jan 2027)."""
def N(n,l,*a): d={'n':n,'l':l}; 
def N(n,l,*a):
    d={'n':n,'l':l}
    if a: d['a']=list(a)
    return d
CS=[
 (54,'pl-pots-1995-2008','Every Premier League Player of the Season from 1994–95 to 2007–08','M',
  "12 players. Labels show each player's first win.",240,
  [N('Alan Shearer','94–95'),N('Peter Schmeichel','95–96'),N('Juninho','96–97','juninho paulista'),N('Michael Owen','97–98'),N('Dwight Yorke','98–99'),N('Kevin Phillips','99–00'),
   N('Patrick Vieira','00–01'),N('Freddie Ljungberg','01–02','fredrik ljungberg'),N('Ruud van Nistelrooy','02–03','van nistelrooy','van nistelrooij'),N('Thierry Henry','03–04'),N('Frank Lampard','04–05'),N('Cristiano Ronaldo','06–07','ronaldo')],
  'Wikipedia: Premier League Player of the Season','https://en.wikipedia.org/wiki/Premier_League_Player_of_the_Season',0,None),
 (55,'ucl-managers-2000','Every Champions League-winning manager since 2000','M',
  "15 managers, up to 2026. Labels show each manager's first win in that time.",240,
  [N('Vicente del Bosque','2000','del bosque'),N('Ottmar Hitzfeld','2001'),N('Carlo Ancelotti','2003'),N('José Mourinho','2004'),N('Rafael Benítez','2005','rafa benitez','benitez'),N('Frank Rijkaard','2006'),
   N('Alex Ferguson','2008','sir alex ferguson','sir alex'),N('Pep Guardiola','2009'),N('Roberto Di Matteo','2012','di matteo'),N('Jupp Heynckes','2013'),N('Luis Enrique','2015','enrique'),N('Zinedine Zidane','2016'),
   N('Jürgen Klopp','2019'),N('Hansi Flick','2020'),N('Thomas Tuchel','2021')],
  'UEFA: Champions League-winning coaches, all the records','https://www.uefa.com/uefachampionsleague/news/0275-15407684c988-5b733e851bf5-1000--champions-league-winning-coaches-all-the-records/',0,None),
 (56,'golden-shoe-1997-2007','Every European Golden Shoe winner from 1996–97 to 2006–07','H',
  "10 players, joint winners count. Labels show each player's first win in that time.",240,
  [N('Ronaldo','96–97','ronaldo nazario'),N('Nikos Machlas','97–98','mahlas'),N('Mário Jardel','98–99'),N('Kevin Phillips','99–00'),N('Henrik Larsson','00–01'),N('Roy Makaay','02–03'),
   N('Thierry Henry','03–04'),N('Diego Forlán','04–05'),N('Luca Toni','05–06'),N('Francesco Totti','06–07')],
  'RSSSF: Golden Boot ("Soulier d\'Or") Awards','https://rsssf.org/miscellaneous/gboot.html',0,None),
 (57,'barca-500-apps','Every player with 500 or more appearances for Barcelona','M',
  "8 players, all competitions. Labels show appearances.",180,
  [N('Lionel Messi','778'),N('Xavi','767','xavi hernandez'),N('Sergio Busquets','722'),N('Andrés Iniesta','674'),N('Gerard Piqué','616'),N('Carles Puyol','593'),N('Migueli','550'),N('Víctor Valdés','536')],
  'Sports Illustrated: Barcelona all-time appearance leaders (Jul 2025)','https://www.si.com/barcelona/barcelona-all-time-appearance-leaders-top-15-players',1,
  "Marc-André ter Stegen had 422 Barcelona appearances in July 2025 and is still at the club; check he hasn't reached 500."),
 (58,'pfa-poty-1986-2000','Every PFA Players\' Player of the Year from 1985–86 to 1999–2000','H',
  "13 players. Labels show each player's first win in that time.",240,
  [N('Gary Lineker','85–86'),N('Clive Allen','86–87'),N('John Barnes','87–88'),N('Mark Hughes','88–89'),N('David Platt','89–90'),N('Gary Pallister','91–92'),N('Paul McGrath','92–93'),
   N('Eric Cantona','93–94'),N('Alan Shearer','94–95'),N('Les Ferdinand','95–96'),N('Dennis Bergkamp','97–98'),N('David Ginola','98–99'),N('Roy Keane','99–00')],
  "Wikipedia: PFA Players' Player of the Year","https://en.wikipedia.org/wiki/PFA_Players%27_Player_of_the_Year",0,None),
 (59,'wc-managers-1970','Every World Cup-winning manager since 1970','M',
  "15 managers, up to 2026.",240,
  [N('Mário Zagallo','1970','zagallo'),N('Helmut Schön','1974'),N('César Luis Menotti','1978','menotti'),N('Enzo Bearzot','1982'),N('Carlos Bilardo','1986'),N('Franz Beckenbauer','1990'),
   N('Carlos Alberto Parreira','1994','parreira'),N('Aimé Jacquet','1998'),N('Luiz Felipe Scolari','2002','scolari','felipao'),N('Marcello Lippi','2006'),N('Vicente del Bosque','2010','del bosque'),
   N('Joachim Löw','2014','loew'),N('Didier Deschamps','2018'),N('Lionel Scaloni','2022'),N('Luis de la Fuente','2026','de la fuente')],
  'Wikipedia: List of FIFA World Cup winning managers','https://en.wikipedia.org/wiki/List_of_FIFA_World_Cup_winning_managers',0,None),
 (60,'pl-title-managers','Every manager to win the Premier League','M',
  "13 managers, 1992–93 to 2025–26. Labels show each manager's first title.",240,
  [N('Alex Ferguson','92–93','sir alex ferguson','sir alex'),N('Kenny Dalglish','94–95'),N('Arsène Wenger','97–98'),N('José Mourinho','04–05'),N('Carlo Ancelotti','09–10'),N('Roberto Mancini','11–12'),
   N('Manuel Pellegrini','13–14'),N('Claudio Ranieri','15–16'),N('Antonio Conte','16–17'),N('Pep Guardiola','17–18'),N('Jürgen Klopp','19–20'),N('Arne Slot','24–25'),N('Mikel Arteta','25–26')],
  'The Football Faithful: every Premier League title-winning manager (to 2024–25); The Analyst (May 2026): Arteta, 2025–26','https://thefootballfaithful.com/every-manager-to-have-won-the-premier-league-title/',0,None),
]
SH='https://www.statshub.com/fixture/'
def T(head,eight,odd,body_odd,src,url): return dict(kind='text',head=head,body_eight=f"Eight {head[0].lower()+head[1:]}.",body_odd=body_odd,eight=eight,odd=odd,src=src,url=url)
OFF=[
 (54,'M',T('Started the Euro 2020 final for England',['Jordan Pickford','Kyle Walker','John Stones','Harry Maguire','Luke Shaw','Declan Rice','Raheem Sterling','Harry Kane'],'Bukayo Saka',"{odd} didn't start the final.",'Stats Hub: Italy v England line-ups',SH+'italy-vs-england-mpdfh3/177782')),
 (55,'M',T('Started the 2022 Champions League final for Liverpool',['Alisson','Trent Alexander-Arnold','Virgil van Dijk','Andrew Robertson','Fabinho','Thiago','Mohamed Salah','Sadio Mané'],'Diogo Jota',"{odd} didn't start the final.",'Stats Hub: Liverpool v Real Madrid line-ups',SH+'liverpool-vs-real-madrid-mp9uxg/172492')),
 (56,'H',dict(kind='trophy',x='won the European Championship as a manager',nx='never won the European Championship as a manager',
   eight=['Michel Hidalgo','Rinus Michels','Berti Vogts','Otto Rehhagel','Luis Aragonés','Fernando Santos','Roberto Mancini','Luis de la Fuente'],odd='Joachim Löw',
   src='Wikipedia: List of UEFA European Championship winning managers',url='https://en.wikipedia.org/wiki/List_of_UEFA_European_Championship_winning_managers')),
 (57,'M',T('Started the 2023 Champions League final for Inter',['André Onana','Alessandro Bastoni','Francesco Acerbi','Nicolò Barella','Hakan Çalhanoğlu','Marcelo Brozović','Edin Džeko','Lautaro Martínez'],'Romelu Lukaku',"{odd} didn't start the final.",'Stats Hub: Manchester City v Inter line-ups',SH+'manchester-city-vs-inter-mp43hq/159845')),
 (58,'H',T('Started the 2018 World Cup final for Croatia',['Danijel Subašić','Dejan Lovren','Domagoj Vida','Ivan Rakitić','Luka Modrić','Marcelo Brozović','Ivan Perišić','Mario Mandžukić'],'Mateo Kovačić',"{odd} didn't start the final.",'Stats Hub: France v Croatia line-ups',SH+'france-vs-croatia-mp2rzp/155067')),
 (59,'M',T('Started the 2022 World Cup final for France',['Hugo Lloris','Raphaël Varane','Theo Hernández','Aurélien Tchouaméni','Adrien Rabiot','Antoine Griezmann','Kylian Mbappé','Olivier Giroud'],'Kingsley Coman',"{odd} didn't start the final.",'Stats Hub: Argentina v France line-ups',SH+'argentina-vs-france-mozkx6/150111')),
 (60,'H',T('Started the 2024 Champions League final for Borussia Dortmund',['Gregor Kobel','Mats Hummels','Nico Schlotterbeck','Emre Can','Marcel Sabitzer','Julian Brandt','Jadon Sancho','Niclas Füllkrug'],'Marco Reus',"{odd} didn't start the final.",'Stats Hub: Borussia Dortmund v Real Madrid line-ups',SH+'borussia-dortmund-vs-real-madrid-m6td1a/7364')),
]
