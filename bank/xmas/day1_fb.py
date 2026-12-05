"""12 Days of Christmas, Day 1 (Fri 25 Dec 2026): Fast Break, 30 questions (10 medium, 10 hard, 10 super hard (badged that way)), same clock for each.
Theme: football in December and at Christmas. Sources fetched 5 Dec 2026."""
W='https://en.wikipedia.org/wiki/'
WC22=W+'2022_FIFA_World_Cup_final'; CWC=W+'List_of_FIFA_Club_World_Cup_finals'; C19=W+'2019_FIFA_Club_World_Cup_final'; C08=W+'2008_FIFA_Club_World_Cup_final'
C16=W+'2016_FIFA_Club_World_Cup_final'; C23=W+'2023_FIFA_Club_World_Cup_final'; BD63='https://nationalfootballmuseum.com/stories/12-games-1963'
XD65='https://nationalfootballmuseum.com/stories/12-games-1965'; TRUCE=W+'Christmas_truce'
JM15='https://www.si.com/soccer/2015/12/17/jose-mourinho-sacked-chelsea-history-firing'; JM18='https://itv.com/news/2018-12-18/jose-mourinho-sacking-timeline-of-spell-in-charge-at-manchester-united'
M91='https://www.fcbarcelona.com/en/football/first-team/news/1670444/-91-/featured'; MBET='https://www.fcbarcelona.com/en/football/first-team/news/1147115/messi-breaks-mllers-record-of-goals-scored-in-a-calendar-year'
Q=[
 # easy
 ("Which country won the 2022 World Cup final?","Argentina",["France","Croatia","Brazil"],'E',WC22),
 ("Who scored a hat-trick in the 2022 World Cup final?","Kylian Mbappé",["Lionel Messi","Ángel Di María","Julián Alvarez"],'E',WC22),
 ("Who won the Golden Glove at the 2022 World Cup?","Emiliano Martínez",["Hugo Lloris","Dominik Livaković","Yassine Bounou"],'E',WC22),
 ("Which club beat Flamengo in the 2019 Club World Cup final?","Liverpool",["Chelsea","Real Madrid","Bayern Munich"],'E',C19),
 ("In which country did Liverpool win the 2019 Club World Cup?","Qatar",["Saudi Arabia","United Arab Emirates","Japan"],'E',C19),
 ("Which English club won the 2008 Club World Cup?","Manchester United",["Liverpool","Chelsea","Barcelona"],'E',C08),
 ("Who scored the winner in the 2008 Club World Cup final?","Wayne Rooney",["Cristiano Ronaldo","Carlos Tevez","Dimitar Berbatov"],'E',C08),
 ("Which Brazilian club did Manchester City beat 4–0 in the 2023 Club World Cup final?","Fluminense",["Flamengo","Palmeiras","Corinthians"],'E',C23),
 ("Which manager did Manchester United sack in 2018?","José Mourinho",["Louis van Gaal","David Moyes","Ole Gunnar Solskjær"],'E',JM18),
 ("In which Japanese city was the 2008 Club World Cup final played?","Yokohama",["Tokyo","Osaka","Nagoya"],'E',C08),
 # medium
 ("Who scored Liverpool's extra-time winner in the 2019 Club World Cup final?","Roberto Firmino",["Mohamed Salah","Sadio Mané","Divock Origi"],'M',C19),
 ("Who scored the winning penalty in the 2022 World Cup final shoot-out?","Gonzalo Montiel",["Leandro Paredes","Paulo Dybala","Lautaro Martínez"],'M',WC22),
 ("Chelsea sacked José Mourinho in 2015, days after losing 2–1 to which club?","Leicester City",["Bournemouth","Stoke City","Sunderland"],'M',JM15),
 ("Who scored a hat-trick for Real Madrid in the 2016 Club World Cup final?","Cristiano Ronaldo",["Karim Benzema","Gareth Bale","Álvaro Morata"],'M',C16),
 ("Which Japanese club took Real Madrid to extra time in the 2016 Club World Cup final?","Kashima Antlers",["Urawa Red Diamonds","Gamba Osaka","Kawasaki Frontale"],'M',C16),
 ("Who was man of the match when Manchester City won the 2023 Club World Cup final?","Julián Alvarez",["Phil Foden","Rodri","Erling Haaland"],'M',C23),
 ("How many goals did Lionel Messi score in the calendar year 2012?","91",["85","79","96"],'M',M91),
 ("Which Brazilian club beat Liverpool in the 2005 Club World Cup final?","São Paulo",["Internacional","Corinthians","Flamengo"],'M',CWC),
 ("Which club beat Chelsea in the 2012 Club World Cup final?","Corinthians",["São Paulo","Santos","Palmeiras"],'M',CWC),
 ("Which club did AC Milan beat 4–2 in the 2007 Club World Cup final?","Boca Juniors",["River Plate","Internacional","Estudiantes"],'M',CWC),
 # hard
 ("On one day in 1963, England's ten top-flight games produced how many goals?","66",["52","47","71"],'H',BD63),
 ("Which club beat Ipswich Town 10–1 in 1963?","Fulham",["Burnley","Liverpool","Blackburn Rovers"],'H',BD63),
 ("Which Fulham player scored four in the 10–1 win over Ipswich in 1963?","Graham Leggat",["Johnny Haynes","Bobby Robson","Alan Mullery"],'H',BD63),
 ("On the day Fulham beat Ipswich 10–1 in 1963, Burnley beat which club 6–1?","Manchester United",["Arsenal","Everton","Tottenham Hotspur"],'H',BD63),
 ("Who scored both of Kashima Antlers' goals against Real Madrid in the 2016 Club World Cup final?","Gaku Shibasaki",["Mu Kanazaki","Yuma Suzuki","Shoma Doi"],'H',C16),
 ("Which 20-year-old scored in Blackpool's 4–2 win over Blackburn in 1965, a date no English top-flight game has been played on since?","Alan Ball",["Jimmy Armfield","Roger Hunt","Ray Wilson"],'H',XD65),
 ("Which club did Barcelona beat in the 2009 Club World Cup final in Abu Dhabi?","Estudiantes",["Boca Juniors","River Plate","Pachuca"],'H',CWC),
 ("Which African club lost 3–0 to Inter in the 2010 Club World Cup final?","TP Mazembe",["Al Ahly","Raja Casablanca","Espérance de Tunis"],'H',CWC),
 ("Where was the 'Football Remembers' memorial to the 1914 Western Front truce unveiled in 2014?","National Memorial Arboretum",["Wembley Stadium","St George's Park","National Football Museum"],'H',TRUCE),
 ("Against which club did Lionel Messi break Gerd Müller's calendar-year scoring record in 2012?","Real Betis",["Sevilla","Valencia","Atlético Madrid"],'H',MBET),
]
LABEL={'E':'Medium','M':'Hard','H':'Super hard'}   # owner, 5 Dec: badge the three tiers as Medium, Hard, Super hard
assert [d for *_,d,_ in Q].count('E')==10 and [d for *_,d,_ in Q].count('M')==10 and [d for *_,d,_ in Q].count('H')==10
