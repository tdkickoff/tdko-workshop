"""Nightly build 28 Dec 2026: In The Mixer No. 61-67 (Fri 15 - Thu 21 Jan 2027), draft for sign-off.
Next seven of the owner's In The Mixer list (bank/queue/wtb_mixer_queue.py), skipping anyone already in the bank.
Thierry Henry (next in order) is held back: his letters make no clean phrase. Days chosen to stay clear of the same
player in any game on the same day or the day before. Facts from each player's Wikipedia page (stored copies 14 and 21 Dec 2026)."""
W='https://en.wikipedia.org/wiki/'
MIX=[
 dict(no=61,d=2,name='Iker Casillas',phrase='Slicker Alias',aliases=['casillas'],
  hints=['Born in Móstoles, near Madrid. Dubbed "San Iker" (Saint Iker).','Left Real Madrid for Porto on a free transfer in 2015, after 25 years at the club.'],
  blurb='Captained Spain to Euro 2008 and their first World Cup, in 2010; holds the record for most international clean sheets (102).',
  src=W+'Iker_Casillas'),
 dict(no=62,d=2,name='Zinedine Zidane',phrase='I Dine In Zen Daze',aliases=['zidane','zizou'],
  hints=['Grew up in La Castellane, Marseille, the youngest of five children of Algerian parents.','Started at Cannes, then Bordeaux, before Juventus signed him in 1996.'],
  blurb='Headed two goals in the 1998 World Cup final, volleyed the winner in the 2002 Champions League final, then won three Champions Leagues in a row as Real Madrid coach.',
  src=W+'Zinedine_Zidane'),
 dict(no=63,d=2,name="Samuel Eto'o",phrase='Mule Sea Too',aliases=["eto'o",'etoo','eto o'],
  hints=['Born in Douala. Trained at the Kadji Sports Academy before Real Madrid signed him aged 16.','Loaned to Leganés, Espanyol and Mallorca; joined Barcelona in 2004.'],
  blurb='The only player to win the treble in consecutive seasons with two different clubs (Barcelona, then Inter); the Africa Cup of Nations\' all-time top scorer (18).',
  src=W+'Samuel_Eto%27o'),
 dict(no=64,d=1,name='David Beckham',phrase='Backed Had Vim',aliases=['beckham','becks'],
  hints=["Born in Leytonstone, London, to parents who were fanatical Manchester United supporters.",'Went on loan to Preston North End in 1994–95.'],
  blurb='Scored from the halfway line against Wimbledon in 1996; the only English player to win a league title in four different countries.',
  src=W+'David_Beckham'),
 dict(no=65,d=1,name='Xavi',phrase='Via X',aliases=['xavi','xavi hernandez','xavier hernandez'],
  hints=['Born in Terrassa. Joined La Masia, the Barcelona academy, aged 11.','Left Barcelona for Al Sadd in 2015.'],
  blurb='Player of the tournament at Euro 2008; played 767 matches for Barcelona, then won La Liga as their manager in 2022–23.',
  src=W+'Xavi_(footballer,_born_1980)'),
 dict(no=66,d=2,name='Andriy Shevchenko',phrase='Vanish Choke Nerdy',aliases=['shevchenko','sheva'],
  hints=['Born in Dvirkivshchyna, Ukraine. Failed a dribbling test for a Kyiv sports school, but a Dynamo Kyiv scout spotted him.','Joined AC Milan in 1999 for a then-record $25 million and was Serie A top scorer in his first season.'],
  blurb="Scored the winning penalty in the 2003 Champions League final, won the 2004 Ballon d'Or and is Ukraine's all-time top scorer (48).",
  src=W+'Andriy_Shevchenko'),
 dict(no=67,d=1,name='Neymar',phrase='Near My',aliases=['neymar','neymar jr'],
  hints=['Born in Mogi das Cruzes, São Paulo. Played youth football for Portuguesa Santista.','Joined Paris Saint-Germain from Barcelona in 2017 for a world-record €222 million.'],
  blurb="Brazil's all-time top goalscorer (80), and won Olympic gold with them in 2016, the nation's first.",
  src=W+'Neymar'),
]
