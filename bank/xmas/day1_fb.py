"""12 Days of Christmas, Day 1 (Fri 25 Dec 2026): Fast Break, 30 questions (10 medium, 10 hard, 10 super hard (badged that way)), same clock for each.
Theme: football in December and at Christmas. Sources fetched 5 Dec 2026."""
W='https://en.wikipedia.org/wiki/'
WC22=W+'2022_FIFA_World_Cup_final'; CWC=W+'List_of_FIFA_Club_World_Cup_finals'; C19=W+'2019_FIFA_Club_World_Cup_final'; C08=W+'2008_FIFA_Club_World_Cup_final'
C16=W+'2016_FIFA_Club_World_Cup_final'; C23=W+'2023_FIFA_Club_World_Cup_final'; BD63='https://nationalfootballmuseum.com/stories/12-games-1963'
XD65='https://nationalfootballmuseum.com/stories/12-games-1965'; TRUCE=W+'Christmas_truce'
JM15='https://www.si.com/soccer/2015/12/17/jose-mourinho-sacked-chelsea-history-firing'; JM18='https://itv.com/news/2018-12-18/jose-mourinho-sacking-timeline-of-spell-in-charge-at-manchester-united'
M91='https://www.fcbarcelona.com/en/football/first-team/news/1670444/-91-/featured'; MBET='https://www.fcbarcelona.com/en/football/first-team/news/1147115/messi-breaks-mllers-record-of-goals-scored-in-a-calendar-year'
Q=[
 ('Which country won the 2022 World Cup final?', 'Argentina', ['France', 'Croatia', 'Brazil'], 'E', 'https://en.wikipedia.org/wiki/2022_FIFA_World_Cup_final'),
 ('Who scored a hat-trick in the 2022 World Cup final?', 'Kylian Mbappé', ['Lionel Messi', 'Ángel Di María', 'Julián Alvarez'], 'E', 'https://en.wikipedia.org/wiki/2022_FIFA_World_Cup_final'),
 ('Who won the Golden Glove at the 2022 World Cup?', 'Emiliano Martínez', ['Hugo Lloris', 'Dominik Livaković', 'Yassine Bounou'], 'E', 'https://en.wikipedia.org/wiki/2022_FIFA_World_Cup_final'),
 ('Which club beat Flamengo in the 2019 Club World Cup final?', 'Liverpool', ['Chelsea', 'Real Madrid', 'Bayern Munich'], 'E', 'https://en.wikipedia.org/wiki/2019_FIFA_Club_World_Cup_final'),
 ('Who scored the winner in the 2008 Club World Cup final?', 'Wayne Rooney', ['Cristiano Ronaldo', 'Carlos Tevez', 'Dimitar Berbatov'], 'E', 'https://en.wikipedia.org/wiki/2008_FIFA_Club_World_Cup_final'),
 ('Which manager did Manchester United sack in 2018?', 'José Mourinho', ['Louis van Gaal', 'David Moyes', 'Ole Gunnar Solskjær'], 'E', 'https://itv.com/news/2018-12-18/jose-mourinho-sacking-timeline-of-spell-in-charge-at-manchester-united'),
 ('Who scored twice for Tottenham in their 5–3 win over Chelsea in 2015?', 'Harry Kane', ['Nacer Chadli', 'Andros Townsend', 'Christian Eriksen'], 'E', 'https://www.thefa.com/news/2015/jan/01/premier-league-round-up-kane-lampard-johnson-ings-colback-rodwell-berahino'),
 ("Who scored a 'scorpion kick' for Arsenal against Crystal Palace in 2017, later winning the Puskás Award?", 'Olivier Giroud', ['Alexis Sánchez', 'Mesut Özil', 'Theo Walcott'], 'E', 'https://www.premierleague.com/en/news/4509800/ten-memorable-moments-from-the-festive-fixtures'),
 ("Who chipped Sunderland's goalkeeper in 1996, then turned slowly on the spot to celebrate?", 'Eric Cantona', ['Ryan Giggs', 'Ole Gunnar Solskjær', 'David Beckham'], 'E', 'https://www.premierleague.com/en/news/4509800/ten-memorable-moments-from-the-festive-fixtures'),
 ('Liverpool scored six against which club in a 6–3 win in 2024?', 'Tottenham Hotspur', ['Manchester City', 'Newcastle United', 'Aston Villa'], 'E', 'https://www.premierleague.com/en/news/4509800/ten-memorable-moments-from-the-festive-fixtures'),
 ('Who scored the winning penalty in the 2022 World Cup final shoot-out?', 'Gonzalo Montiel', ['Leandro Paredes', 'Paulo Dybala', 'Lautaro Martínez'], 'M', 'https://en.wikipedia.org/wiki/2022_FIFA_World_Cup_final'),
 ('Chelsea sacked José Mourinho in 2015, days after losing 2–1 to which club?', 'Leicester City', ['Bournemouth', 'Stoke City', 'Sunderland'], 'M', 'https://www.si.com/soccer/2015/12/17/jose-mourinho-sacked-chelsea-history-firing'),
 ('Who scored a hat-trick for Real Madrid in the 2016 Club World Cup final?', 'Cristiano Ronaldo', ['Karim Benzema', 'Gareth Bale', 'Álvaro Morata'], 'M', 'https://en.wikipedia.org/wiki/2016_FIFA_Club_World_Cup_final'),
 ('How many goals did Lionel Messi score in the calendar year 2012?', '91', ['85', '79', '96'], 'M', 'https://www.fcbarcelona.com/en/football/first-team/news/1670444/-91-/featured'),
 ('Whose Premier League calendar-year record of 36 goals did Harry Kane break in 2017?', 'Alan Shearer', ['Thierry Henry', 'Andy Cole', 'Mohamed Salah'], 'M', 'https://www.skysports.com/football/news/11661/11184841/tottenham-5-2-southampton-harry-kane-hits-hat-trick-to-break-premier-league-calendar-year-goals-record'),
 ('Whose calendar-year goals record did Lionel Messi break in 2012?', 'Gerd Müller', ['Pelé', 'Cristiano Ronaldo', 'Ferenc Puskás'], 'M', 'https://www.fcbarcelona.com/en/football/first-team/news/1147115/messi-breaks-mllers-record-of-goals-scored-in-a-calendar-year'),
 ("Who scored a hat-trick in Arsenal's 7–3 win over Newcastle in 2012?", 'Theo Walcott', ['Olivier Giroud', 'Lukas Podolski', 'Santi Cazorla'], 'M', 'https://www.premierleague.com/en/news/4509800/ten-memorable-moments-from-the-festive-fixtures'),
 ('Which goalkeeper scored from his own box for Everton against Wigan in 2012?', 'Tim Howard', ['Petr Čech', 'Pepe Reina', 'Shay Given'], 'M', 'https://www.premierleague.com/en/news/4509800/ten-memorable-moments-from-the-festive-fixtures'),
 ('Which Hull manager gave his half-time team talk on the pitch while 4–0 down at Manchester City in 2008?', 'Phil Brown', ['Steve Bruce', 'Sam Allardyce', 'Tony Pulis'], 'M', 'https://www.premierleague.com/en/news/4509800/ten-memorable-moments-from-the-festive-fixtures'),
 ("Who scored an acrobatic 'scorpion' flick for Manchester United against Sunderland in 2016?", 'Henrikh Mkhitaryan', ['Zlatan Ibrahimović', 'Paul Pogba', 'Juan Mata'], 'M', 'https://www.skysports.com/football/news/11661/10726867/henrikh-mkhitaryan-wins-december-goal-award-for-scorpion-kick-volley'),
 ("On one day in 1963, England's ten top-flight games produced how many goals?", '66', ['52', '47', '71'], 'H', 'https://nationalfootballmuseum.com/stories/12-games-1963'),
 ('Which club beat Ipswich Town 10–1 in 1963?', 'Fulham', ['Burnley', 'Liverpool', 'Blackburn Rovers'], 'H', 'https://nationalfootballmuseum.com/stories/12-games-1963'),
 ('Which Fulham player scored four in the 10–1 win over Ipswich in 1963?', 'Graham Leggat', ['Johnny Haynes', 'Bobby Robson', 'Alan Mullery'], 'H', 'https://nationalfootballmuseum.com/stories/12-games-1963'),
 ('On the day Fulham beat Ipswich 10–1 in 1963, Burnley beat which club 6–1?', 'Manchester United', ['Arsenal', 'Everton', 'Tottenham Hotspur'], 'H', 'https://nationalfootballmuseum.com/stories/12-games-1963'),
 ("Which 20-year-old scored in Blackpool's 4–2 win over Blackburn in 1965, a date no English top-flight game has been played on since?", 'Alan Ball', ['Jimmy Armfield', 'Roger Hunt', 'Ray Wilson'], 'H', 'https://nationalfootballmuseum.com/stories/12-games-1965'),
 ("Where was the 'Football Remembers' memorial to the 1914 Western Front truce unveiled in 2014?", 'National Memorial Arboretum', ['Wembley Stadium', "St George's Park", 'National Football Museum'], 'H', 'https://en.wikipedia.org/wiki/Christmas_truce'),
 ("Who scored nine goals in Tranmere's 13–4 win over Oldham in 1935?", 'Bunny Bell', ['Dixie Dean', 'Ted Drake', 'Joe Payne'], 'H', 'https://en.wikipedia.org/wiki/Bunny_Bell'),
 ('Which Sunderland substitute scored a stoppage-time winner against league leaders Manchester City in 2012?', 'Ji Dong-won', ['Stéphane Sessègnon', 'Nicklas Bendtner', 'Seb Larsson'], 'H', 'https://www.premierleague.com/en/news/4509800/ten-memorable-moments-from-the-festive-fixtures'),
 ('Chelsea drew 4–4 with which club in 2007, in a game with three red cards?', 'Aston Villa', ['Tottenham Hotspur', 'Everton', 'Newcastle United'], 'H', 'https://www.premierleague.com/en/news/4509800/ten-memorable-moments-from-the-festive-fixtures'),
 ("Who scored Manchester United's 90th-minute winner in a 4–3 win over Newcastle in 2012?", 'Javier Hernández', ['Robin van Persie', 'Wayne Rooney', 'Jonny Evans'], 'H', 'https://www.premierleague.com/news/4199286'),
]
LABEL={'E':'Medium','M':'Hard','H':'Super hard'}   # owner, 5 Dec: badge the three tiers as Medium, Hard, Super hard
assert [d for *_,d,_ in Q].count('E')==10 and [d for *_,d,_ in Q].count('M')==10 and [d for *_,d,_ in Q].count('H')==10
