"""Players batch from the owner's list (5 Dec 2026): puzzles about the players, not the award. Every fact from the player's Wikipedia page (fetched 5 Dec 2026)."""
W='https://en.wikipedia.org/wiki/'
S={'Terry':W+'John_Terry','Kompany':W+'Vincent_Kompany','Vidic':W+'Nemanja_Vidi%C4%87','Tevez':W+'Carlos_Tevez','Berbatov':W+'Dimitar_Berbatov','Pires':W+'Robert_Pires',
   'Hyypia':W+'Sami_Hyypi%C3%A4','DSilva':W+'David_Silva','Walker':W+'Kyle_Walker','Watkins':W+'Ollie_Watkins','Trippier':W+'Kieran_Trippier','Dias':W+'R%C3%BAben_Dias',
   'Cancelo':W+'Jo%C3%A3o_Cancelo','Mahrez':W+'Riyad_Mahrez','Eriksen':W+'Christian_Eriksen','Isak':W+'Alexander_Isak','Gundogan':W+'%C4%B0lkay_G%C3%BCndo%C4%9Fan',
   'Sterling':W+'Raheem_Sterling','BSilva':W+'Bernardo_Silva'}
def tot(cl): return sum(c[1] for c in cl), sum(c[2] for c in cl)
def P(name,al,pos,nat,youth,clubs,caps,cg,honour,award,blurb,d,s):
    a,g=tot(clubs); return dict(name=name,aliases=al,position=pos,nationality=nat,youth=youth,clubs=clubs,caps=caps,capGoals=cg,apps=a,goals=g,honour=honour,award=award,blurb=blurb,d=d,src=S[s])
WTB=[
 P('John Terry',['terry','jt'],'Centre-back','England','West Ham United',[['Chelsea',492,41],['Nottingham Forest (loan)',6,0],['Aston Villa',32,1]],78,6,
   ['UEFA Champions League winner (Chelsea)','2011–12'],["PFA Players' Player of the Year",'2005'],"Captained Chelsea for the 500th time in October 2014, then finished his career at Aston Villa.",'E','Terry'),
 P('Vincent Kompany',['kompany'],'Centre-back','Belgium','Anderlecht',[['Anderlecht',73,5],['Hamburger SV',29,1],['Manchester City',265,18],['Anderlecht',15,1]],89,4,
   ['First Premier League title (Manchester City)','2011–12'],['Premier League Player of the Season','2011–12'],"Made his Belgium debut aged 17, in February 2004; Hamburg paid a reported €10 million for him two years later.",'E','Kompany'),
 P('Nemanja Vidić',['vidic'],'Centre-back','Serbia','Jedinstvo Užice',[['Red Star Belgrade',67,12],['Spartak Subotica (loan)',27,6],['Spartak Moscow',39,4],['Manchester United',211,15],['Inter Milan',23,1]],56,2,
   ['UEFA Champions League winner (Manchester United)','2007–08'],['Premier League Player of the Season','2008–09'],"Was sent off four times against Liverpool, a Premier League record against one club; Manchester United captain from 2010.",'M','Vidic'),
 P('Carlos Tevez',['tevez','carlitos'],'Forward','Argentina','All Boys',[['Boca Juniors',75,26],['Corinthians',58,38],['West Ham United',26,7],['Manchester United (loan)',63,19],['Manchester City',113,58],['Juventus',66,39],['Boca Juniors',34,14],['Shanghai Shenhua',16,4],['Boca Juniors',66,22]],76,13,
   ['Copa Libertadores winner (Boca Juniors)','2003'],['South American Footballer of the Year','2003'],"Top scorer at the 2004 Olympics with eight goals. His move to West Ham led to a record £5.5 million fine for the club.",'E','Tevez'),
 P('Dimitar Berbatov',['berbatov','berba'],'Striker','Bulgaria','Pirin Blagoevgrad',[['CSKA Sofia',50,26],['Bayer Leverkusen',154,69],['Tottenham Hotspur',70,27],['Manchester United',108,48],['Fulham',51,19],['Monaco',38,13],['PAOK',17,4],['Kerala Blasters',9,1]],78,48,
   ['League Cup winner (Tottenham Hotspur)','2008'],['Bulgarian Footballer of the Year','2010 (a record seventh win)'],"Scored five in Manchester United's 7–1 win over Blackburn in 2010, and is Bulgaria's record scorer with 48 goals.",'M','Berbatov'),
 P('Robert Pires',['pires'],'Winger','France','Reims Sainte-Anne',[['Reims',5,2],['Metz',162,43],['Marseille',66,8],['Arsenal',189,62],['Villarreal',103,13],['Aston Villa',9,0],['Goa',8,1]],79,14,
   ['FIFA World Cup winner','1998'],['FWA Footballer of the Year','2001–02'],"Arsenal paid £6 million for him in 2000 to replace Marc Overmars; scored 14 league goals in the unbeaten 2003–04 season.",'M','Pires'),
 P('Sami Hyypiä',['hyypia'],'Centre-back','Finland','Kumu',[['PaPe',3,0],['Kumu',19,0],['MyPa',96,8],['Willem II',100,3],['Liverpool',318,22],['Bayer Leverkusen',53,3]],105,5,
   ['UEFA Champions League winner (Liverpool)','2004–05'],['UEFA Team of the Year','2001'],"Liverpool signed him from Willem II for £2.6 million in 1999, and he played 464 times for them.",'H','Hyypia'),
 P('David Silva',['david silva','silva'],'Midfielder','Spain','San Fernando',[['Valencia',119,21],['Eibar (loan)',35,4],['Celta (loan)',34,4],['Manchester City',309,60],['Real Sociedad',74,6]],125,35,
   ['FIFA World Cup winner','2010'],['FIFA U-17 World Championship Bronze Ball','2003'],"Scored 60 Premier League goals for Manchester City, including in the record 100-point season of 2017–18.",'E','DSilva'),
]
MIX=[
 ('Kyle Walker','Weekly Lark',['walker'],["Born in Sheffield and joined Sheffield United aged seven.","Tottenham signed him in July 2009, with Kyle Naughton, for a combined £9 million."],"Manchester City paid an initial £45 million for him in July 2017.",'E','Walker'),
 ('Ollie Watkins','Tall Kiwi Nose',['watkins'],["Born in Torquay and started his career at Exeter City.","Brentford signed him in 2017 for a reported £1.8 million."],"Scored a perfect hat-trick in Aston Villa's 7–2 win over Liverpool in October 2020.",'E','Watkins'),
 ('Ruben Dias','Sundae Rib',['dias'],["Born in Amadora, near Lisbon, and came through Benfica.","Named man of the match in the 2019 Nations League final."],"In 2020–21 he became the first defender to win the FWA Footballer of the Year since Steve Nicol in 1988–89.",'M','Dias'),
 ('Riyad Mahrez','Hazy Admirer',['mahrez'],["Born in Clichy, France, and played for Quimper and Le Havre.","Leicester signed him in January 2014 for around £450,000."],"Became the first Algerian to score a Premier League hat-trick, against Swansea in December 2015.",'E','Mahrez'),
 ('Alexander Isak','Relaxed Kansai',['isak'],["Born in Stockholm and came through AIK's academy.","Became the youngest scorer in Allsvenskan history, aged 16 years and 199 days."],"Scored 12 goals in his first 12 Eredivisie games, on loan at Willem II in 2019.",'M','Isak'),
 ('Ilkay Gundogan','Young King Lada',['gundogan','ilkay'],["Born in Gelsenkirchen and played for Nürnberg before Borussia Dortmund.","Scored a penalty for Dortmund in the 2013 Champions League final."],"Scored the quickest goal in FA Cup final history, after 12 seconds, in 2023.",'M','Gundogan'),
 ('Raheem Sterling','German Shelter I',['sterling'],["Born in Kingston, Jamaica.","Liverpool signed him from Queens Park Rangers as a teenager in 2010."],"Joined Manchester City in 2015 for an initial £44 million, then the most paid for an English player.",'E','Sterling'),
 ('Joao Cancelo','Ja Cool Canoe',['cancelo'],["Born in Barreiro, Portugal, and came through Benfica.","Scored on his Portugal debut, a 5–0 win over Gibraltar in 2016."],"Left Manchester City on loan twice: to Bayern Munich in 2022–23, then Barcelona in 2023–24.",'M','Cancelo'),
 ('Bernardo Silva','Brave Lords Ian',['bernardo','bernardo silva'],["Born in Lisbon and came through Benfica's academy.","Joined Monaco in 2015, first on loan."],"In 2021 he became the first player to complete every pass in a Champions League match, against PSG.",'M','BSilva'),
 ('Kieran Trippier','Kipper Train Ire',['trippier'],["Born in Bury and joined Manchester City's academy aged nine.","Played for Burnley before Tottenham signed him in 2015."],"Scored a free kick against Croatia in the 2018 World Cup semi-final.",'E','Trippier'),
]
def T(head, eight, odd, odd_txt, d, src, key):
    return dict(kind='text', head=head, body_eight=f"Eight {head[0].lower()+head[1:]}.", body_odd='{odd} '+odd_txt, eight=eight, odd=odd, d=d, src=src, key=key)
OFF=[T('Played for Manchester City',['Vincent Kompany','Carlos Tevez','David Silva','Kyle Walker','Rúben Dias','João Cancelo','Raheem Sterling','Riyad Mahrez'],
       'Christian Eriksen',"never did. His English clubs were Tottenham, Brentford and Manchester United.",'E',S['Eriksen'],'off:played-mancity-eriksen')]
SS=[('Jurriën Timber','M'),('Rayan Cherki','M'),('Antoine Semenyo','H'),('Milos Kerkez','M'),('Kyle Walker','E'),('Ollie Watkins','H'),('Ederson','H'),('Çağlar Söyüncü','H'),
    ('Aymeric Laporte','H'),('Wes Morgan','M'),('Alexis Sánchez','H'),('Nemanja Matić','E'),('Séamus Coleman','H'),('Adam Lallana','H'),('Leighton Baines','M'),('Scott Parker','M'),
    ('Bacary Sagna','E'),('Richard Dunne','E'),('Ashley Young','E'),('David James','E'),('Gaël Clichy','M'),('Shay Given','E'),('William Gallas','M'),('Tim Howard','M'),
    ('Brad Friedel','H'),('Steve Finnan','M'),('Wayne Bridge','M'),('Wes Brown','E')]
FB=[
 dict(q="Which club did John Terry finish his playing career with?",a="Aston Villa",wrong=["West Ham United","Fulham","LA Galaxy"],d='M',s='Terry'),
 dict(q="Who scored five goals in Manchester United's 7–1 win over Blackburn in November 2010?",a="Dimitar Berbatov",wrong=["Wayne Rooney","Javier Hernández","Michael Owen"],d='M',s='Berbatov'),
 dict(q="Who is Bulgaria's all-time top goalscorer?",a="Dimitar Berbatov",wrong=["Hristo Stoichkov","Martin Petrov","Stiliyan Petrov"],d='M',s='Berbatov'),
 dict(q="Which German club did Dimitar Berbatov play for before joining Tottenham?",a="Bayer Leverkusen",wrong=["Hamburger SV","Schalke 04","Werder Bremen"],d='M',s='Berbatov'),
 dict(q="Which club's academy did Kyle Walker come through?",a="Sheffield United",wrong=["Leeds United","Sheffield Wednesday","Tottenham Hotspur"],d='M',s='Walker'),
 dict(q="Which club did Aston Villa sign Ollie Watkins from in 2020?",a="Brentford",wrong=["Exeter City","Swansea City","Fulham"],d='E',s='Watkins'),
 dict(q="Who scored a perfect hat-trick in Aston Villa's 7–2 win over Liverpool in October 2020?",a="Ollie Watkins",wrong=["Jack Grealish","Ross Barkley","Anwar El Ghazi"],d='M',s='Watkins'),
 dict(q="Which club did Alexander Isak come through the academy of?",a="AIK",wrong=["Malmö FF","IFK Göteborg","Djurgården"],d='H',s='Isak'),
 dict(q="Who scored after 12 seconds in the 2023 FA Cup final?",a="İlkay Gündoğan",wrong=["Kevin De Bruyne","Bruno Fernandes","Erling Haaland"],d='E',s='Gundogan'),
 dict(q="Who scored after 11 seconds for Tottenham against Manchester United in January 2018?",a="Christian Eriksen",wrong=["Dele Alli","Harry Kane","Son Heung-min"],d='M',s='Eriksen'),
 dict(q="Who is Denmark's most-capped player?",a="Christian Eriksen",wrong=["Peter Schmeichel","Simon Kjær","Michael Laudrup"],d='E',s='Eriksen'),
 dict(q="Which club did Liverpool sign Raheem Sterling from as a teenager?",a="Queens Park Rangers",wrong=["Fulham","Arsenal","Watford"],d='M',s='Sterling'),
 dict(q="In which country was Raheem Sterling born?",a="Jamaica",wrong=["Trinidad and Tobago","Barbados","Ghana"],d='M',s='Sterling'),
 dict(q="Who scored England's free kick against Croatia in the 2018 World Cup semi-final?",a="Kieran Trippier",wrong=["Harry Kane","Harry Maguire","John Stones"],d='E',s='Trippier'),
 dict(q="Which Spanish club did Kieran Trippier play for?",a="Atlético Madrid",wrong=["Valencia","Sevilla","Villarreal"],d='E',s='Trippier'),
 dict(q="Which club did Arsenal sign Robert Pires from in 2000?",a="Marseille",wrong=["Lyon","Monaco","Paris Saint-Germain"],d='M',s='Pires'),
 dict(q="Which club did Liverpool sign Sami Hyypiä from in 1999?",a="Willem II",wrong=["Ajax","PSV","Feyenoord"],d='H',s='Hyypia'),
 dict(q="Which country did Sami Hyypiä play for?",a="Finland",wrong=["Norway","Sweden","Denmark"],d='E',s='Hyypia'),
 dict(q="Which club did Manchester United sign Nemanja Vidić from in January 2006?",a="Spartak Moscow",wrong=["CSKA Moscow","Partizan","Dynamo Kyiv"],d='M',s='Vidic'),
 dict(q="Which Brazilian club did Carlos Tevez play for before moving to England?",a="Corinthians",wrong=["Santos","Flamengo","São Paulo"],d='M',s='Tevez'),
 dict(q="Who was the top scorer at the 2004 Olympic football tournament?",a="Carlos Tevez",wrong=["Javier Saviola","Ronaldinho","Fernando Torres"],d='H',s='Tevez'),
 dict(q="Which club did Manchester City sign David Silva from in 2010?",a="Valencia",wrong=["Real Madrid","Sevilla","Atlético Madrid"],d='E',s='DSilva'),
 dict(q="Which club did Vincent Kompany join from Anderlecht in 2006?",a="Hamburger SV",wrong=["PSV","Ajax","Bayer Leverkusen"],d='M',s='Kompany'),
 dict(q="Which German club did João Cancelo join on loan from Manchester City in 2022–23?",a="Bayern Munich",wrong=["Borussia Dortmund","RB Leipzig","Bayer Leverkusen"],d='M',s='Cancelo'),
 dict(q="Which club did Manchester City sign Bernardo Silva from?",a="Monaco",wrong=["Porto","Lille","Sporting CP"],d='E',s='BSilva'),
 dict(q="Which club did Manchester City sign Rúben Dias from?",a="Benfica",wrong=["Porto","Sporting CP","Braga"],d='E',s='Dias'),
]
