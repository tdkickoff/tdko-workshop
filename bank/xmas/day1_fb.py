"""12 Days of Christmas, Day 1 (Fri 25 Dec 2026): Fast Break, 30 questions (10 easy, 10 medium, 10 hard), same clock for each.
Theme: football in December and at Christmas. Sources fetched 5 Dec 2026."""
W='https://en.wikipedia.org/wiki/'
WC22=W+'2022_FIFA_World_Cup_final'; CWC=W+'List_of_FIFA_Club_World_Cup_finals'; C19=W+'2019_FIFA_Club_World_Cup_final'; C08=W+'2008_FIFA_Club_World_Cup_final'
C16=W+'2016_FIFA_Club_World_Cup_final'; C23=W+'2023_FIFA_Club_World_Cup_final'; BD63='https://nationalfootballmuseum.com/stories/12-games-1963'
XD65='https://nationalfootballmuseum.com/stories/12-games-1965'; TRUCE=W+'Christmas_truce'
JM15='https://www.si.com/soccer/2015/12/17/jose-mourinho-sacked-chelsea-history-firing'; JM18='https://itv.com/news/2018-12-18/jose-mourinho-sacking-timeline-of-spell-in-charge-at-manchester-united'
M91='https://www.fcbarcelona.com/en/football/first-team/news/1670444/-91-/featured'; MBET='https://www.fcbarcelona.com/en/football/first-team/news/1147115/messi-breaks-mllers-record-of-goals-scored-in-a-calendar-year'
Q=[
 # easy
 ("Which country won the World Cup final played on 18 December 2022?","Argentina",["France","Croatia","Brazil"],'E',WC22),
 ("Who scored a hat-trick in the World Cup final on 18 December 2022?","Kylian Mbappé",["Lionel Messi","Ángel Di María","Julián Alvarez"],'E',WC22),
 ("Who won the Golden Glove at the 2022 World Cup, which ended in December?","Emiliano Martínez",["Hugo Lloris","Dominik Livaković","Yassine Bounou"],'E',WC22),
 ("Which club beat Flamengo in the Club World Cup final on 21 December 2019?","Liverpool",["Chelsea","Real Madrid","Bayern Munich"],'E',C19),
 ("In which country did Liverpool win the Club World Cup in December 2019?","Qatar",["Saudi Arabia","United Arab Emirates","Japan"],'E',C19),
 ("Which club won the Club World Cup in Yokohama on 21 December 2008?","Manchester United",["Liverpool","Chelsea","Barcelona"],'E',C08),
 ("Who scored the winner in the Club World Cup final on 21 December 2008?","Wayne Rooney",["Cristiano Ronaldo","Carlos Tevez","Dimitar Berbatov"],'E',C08),
 ("Which Brazilian club did Manchester City beat 4–0 in the Club World Cup final in December 2023?","Fluminense",["Flamengo","Palmeiras","Corinthians"],'E',C23),
 ("Which manager did Manchester United sack on 18 December 2018?","José Mourinho",["Louis van Gaal","David Moyes","Ole Gunnar Solskjær"],'E',JM18),
 ("On what date is Boxing Day?","26 December",["24 December","25 December","27 December"],'E',BD63),
 # medium
 ("Who scored the extra-time winner for Liverpool against Flamengo in December 2019?","Roberto Firmino",["Mohamed Salah","Sadio Mané","Divock Origi"],'M',C19),
 ("Who scored the winning penalty in the World Cup final shoot-out in December 2022?","Gonzalo Montiel",["Leandro Paredes","Paulo Dybala","Lautaro Martínez"],'M',WC22),
 ("Chelsea sacked José Mourinho in December 2015, days after losing 2–1 to which club?","Leicester City",["Bournemouth","Stoke City","Sunderland"],'M',JM15),
 ("Who scored a hat-trick for Real Madrid in the Club World Cup final on 18 December 2016?","Cristiano Ronaldo",["Karim Benzema","Gareth Bale","Álvaro Morata"],'M',C16),
 ("Which Japanese club took Real Madrid to extra time in the Club World Cup final in December 2016?","Kashima Antlers",["Urawa Red Diamonds","Gamba Osaka","Kawasaki Frontale"],'M',C16),
 ("Who was man of the match in Manchester City's Club World Cup final win in December 2023?","Julián Alvarez",["Phil Foden","Rodri","Erling Haaland"],'M',C23),
 ("How many goals did Lionel Messi score in the calendar year 2012?","91",["85","79","96"],'M',M91),
 ("Which Brazilian club beat Liverpool in the Club World Cup final on 18 December 2005?","São Paulo",["Internacional","Corinthians","Flamengo"],'M',CWC),
 ("Which club beat Chelsea in the Club World Cup final on 16 December 2012?","Corinthians",["São Paulo","Santos","Palmeiras"],'M',CWC),
 ("Which club did AC Milan beat 4–2 in the Club World Cup final on 16 December 2007?","Boca Juniors",["River Plate","Internacional","Estudiantes"],'M',CWC),
 # hard
 ("How many goals were scored in England's top flight on Boxing Day 1963?","66",["52","47","71"],'H',BD63),
 ("Which club beat Ipswich Town 10–1 on Boxing Day 1963?","Fulham",["Burnley","Liverpool","Blackburn Rovers"],'H',BD63),
 ("Which Fulham player scored four in the 10–1 win over Ipswich on Boxing Day 1963?","Graham Leggat",["Johnny Haynes","Bobby Robson","Alan Mullery"],'H',BD63),
 ("Burnley beat which club 6–1 on Boxing Day 1963?","Manchester United",["Arsenal","Everton","Tottenham Hotspur"],'H',BD63),
 ("Who did Blackpool play in England's last top-flight game on Christmas Day, in 1965?","Blackburn Rovers",["Preston North End","Burnley","Bolton Wanderers"],'H',XD65),
 ("Which 20-year-old scored for Blackpool in England's last top-flight Christmas Day game, in 1965?","Alan Ball",["Jimmy Armfield","Roger Hunt","Ray Wilson"],'H',XD65),
 ("Which club did Barcelona beat in the Club World Cup final in Abu Dhabi on 19 December 2009?","Estudiantes",["Boca Juniors","River Plate","Pachuca"],'H',CWC),
 ("Which African club lost 3–0 to Inter in the Club World Cup final on 18 December 2010?","TP Mazembe",["Al Ahly","Raja Casablanca","Espérance de Tunis"],'H',CWC),
 ("Where was the 'Football Remembers' memorial to the 1914 Christmas truce unveiled in December 2014?","National Memorial Arboretum",["Wembley Stadium","St George's Park","National Football Museum"],'H',TRUCE),
 ("Against which club did Lionel Messi break Gerd Müller's calendar-year scoring record in December 2012?","Real Betis",["Sevilla","Valencia","Atlético Madrid"],'H',MBET),
]
assert [d for *_,d,_ in Q].count('E')==10 and [d for *_,d,_ in Q].count('M')==10 and [d for *_,d,_ in Q].count('H')==10
