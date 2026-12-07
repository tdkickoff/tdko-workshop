"""Cup Run No. 47–60 (Fri 1 – Thu 14 Jan 2027), daily (not the FA Cup event). Results from RSSSF, fchd.info, nufc-history, leicsfootball, olympics.com, Wikipedia (1990, 2001).
Scores are from the winner's side; the final has no score on the card (it's the answer), the 'final' field holds it."""
def T(n,code,c=None):
    d={'n':n,'code':code}
    if c: d['c']=c
    return d
def run(id_,no,lvl,ans,comp,year,final,rounds,src,url,a=None):
    return dict(no=no,id=id_,lvl=lvl,answer=dict(ans,a=a or []),comp=comp,year=str(year),final=final,src=src,url=url,
                rounds=[{'r':r,'m':[{'t':t,**({'s':s} if s else {})} for t,s in ms]} for r,ms in rounds])
G='Group stage'
CR=[
 run('frg-wc-1990',47,'M',T('West Germany','FRG'),'World Cup',1990,'1–0',[(G,[(T('Yugoslavia','YUG'),'4–1'),(T('United Arab Emirates','UAE'),'5–1'),(T('Colombia','COL'),'1–1')]),('Round of 16',[(T('Netherlands','NED'),'2–1')]),('Quarter-final',[(T('Czechoslovakia','TCH'),'1–0')]),('Semi-final',[(T('England','ENG'),'1–1 · 4–3 pens')]),('Final',[(T('Argentina','ARG'),None)])],
     'Wikipedia: 1990 FIFA World Cup','https://en.wikipedia.org/wiki/1990_FIFA_World_Cup',['germany']),
 run('zam-afcon-2012',48,'H',T('Zambia','ZAM'),'AFCON',2012,'0–0 aet · 8–7 pens',[(G,[(T('Senegal','SEN'),'2–1'),(T('Libya','LBY'),'2–2'),(T('Equatorial Guinea','EQG'),'1–0')]),('Quarter-final',[(T('Sudan','SDN'),'3–0')]),('Semi-final',[(T('Ghana','GHA'),'1–0')]),('Final',[(T('Ivory Coast','CIV'),None)])],
     'RSSSF: African Nations Cup 2012','https://rsssf.org/tables/2012a.html'),
 run('esp-wc-2026',49,'M',T('Spain','ESP'),'World Cup',2026,'1–0 aet',[(G,[(T('Cape Verde','CPV'),'0–0'),(T('Saudi Arabia','KSA'),'4–0'),(T('Uruguay','URU'),'1–0')]),('Round of 32',[(T('Austria','AUT'),'3–0')]),('Round of 16',[(T('Portugal','POR'),'1–0')]),('Quarter-final',[(T('Belgium','BEL'),'2–1')]),('Semi-final',[(T('France','FRA'),'2–0')]),('Final',[(T('Argentina','ARG'),None)])],
     'RSSSF: World Cup 2026','https://rsssf.org/tables/2026f.html'),
 run('swa-lc-2013',53,'M',T('Swansea City','SWA',['#FFFFFF','#000000']),'League Cup',2013,'5–0',[('Second round',[(T('Barnsley','BAR',['#E2001A','#FFFFFF']),'3–1')]),('Third round',[(T('Crawley Town','CRA',['#C8102E','#FFFFFF']),'3–2')]),('Fourth round',[(T('Liverpool','LIV',['#C8102E','#FFFFFF']),'3–1')]),('Quarter-final',[(T('Middlesbrough','MID',['#E21B23','#FFFFFF']),'1–0')]),('Semi-final',[(T('Chelsea','CHE',['#034694','#FFFFFF']),'2–0 · 0–0')]),('Final',[(T('Bradford City','BFD',['#7D2135','#F5A01A']),None)])],
     'fchd.info: League Cup 2012–13','https://www.fchd.info/cups/leaguecup2012-13.htm',['swans','swansea']),
 run('bra-copa-2004',57,'M',T('Brazil','BRA'),'Copa América',2004,'2–2 · 4–2 pens',[(G,[(T('Chile','CHI'),'1–0'),(T('Costa Rica','CRC'),'4–1'),(T('Paraguay','PAR'),'1–2')]),('Quarter-final',[(T('Mexico','MEX'),'4–0')]),('Semi-final',[(T('Uruguay','URU'),'1–1 · 5–3 pens')]),('Final',[(T('Argentina','ARG'),None)])],
     'RSSSF: Copa América 2004','https://rsssf.org/tables/2004sa.html'),
 run('aus-asian-2015',52,'M',T('Australia','AUS'),'Asian Cup',2015,'2–1 aet',[(G,[(T('Kuwait','KUW'),'4–1'),(T('Oman','OMA'),'4–0'),(T('South Korea','KOR'),'0–1')]),('Quarter-final',[(T('China','CHN'),'2–0')]),('Semi-final',[(T('United Arab Emirates','UAE'),'2–0')]),('Final',[(T('South Korea','KOR'),None)])],
     'RSSSF: Asian Cup 2015','https://rsssf.org/tables/2015asch.html',['socceroos']),
 run('nga-afcon-2013',50,'M',T('Nigeria','NGA'),'AFCON',2013,'1–0',[(G,[(T('Burkina Faso','BFA'),'1–1'),(T('Zambia','ZAM'),'1–1'),(T('Ethiopia','ETH'),'2–0')]),('Quarter-final',[(T('Ivory Coast','CIV'),'2–1')]),('Semi-final',[(T('Mali','MLI'),'4–1')]),('Final',[(T('Burkina Faso','BFA'),None)])],
     'RSSSF: African Nations Cup 2013','https://rsssf.org/tables/2013a.html',['super eagles']),
 run('col-copa-2001',54,'H',T('Colombia','COL'),'Copa América',2001,'1–0',[(G,[(T('Venezuela','VEN'),'2–0'),(T('Ecuador','ECU'),'1–0'),(T('Chile','CHI'),'2–0')]),('Quarter-final',[(T('Peru','PER'),'3–0')]),('Semi-final',[(T('Honduras','HON'),'2–0')]),('Final',[(T('Mexico','MEX'),None)])],
     'Wikipedia: Colombia at the Copa América','https://en.wikipedia.org/wiki/Colombia_at_the_Copa_Am%C3%A9rica'),
 run('qat-asian-2023',55,'H',T('Qatar','QAT'),'Asian Cup',2023,'3–1',[(G,[(T('Lebanon','LBN'),'3–0'),(T('Tajikistan','TJK'),'1–0'),(T('China','CHN'),'1–0')]),('Round of 16',[(T('Palestine','PLE'),'2–1')]),('Quarter-final',[(T('Uzbekistan','UZB'),'1–1 · 3–2 pens')]),('Semi-final',[(T('Iran','IRN'),'3–2')]),('Final',[(T('Jordan','JOR'),None)])],
     'olympics.com: AFC Asian Cup Qatar 2023 results','https://olympics.com/en/news/afc-asian-cup-qatar-2023-football-scores-results-standings-points-table'),
 run('egy-afcon-2010',56,'H',T('Egypt','EGY'),'AFCON',2010,'1–0',[(G,[(T('Nigeria','NGA'),'3–1'),(T('Mozambique','MOZ'),'2–0'),(T('Benin','BEN'),'2–0')]),('Quarter-final',[(T('Cameroon','CMR'),'3–1 aet')]),('Semi-final',[(T('Algeria','ALG'),'4–0')]),('Final',[(T('Ghana','GHA'),None)])],
     'RSSSF: African Nations Cup 2010','https://rsssf.org/tables/2010a-det.html',['pharaohs']),
 run('new-lc-2025',51,'M',T('Newcastle United','NEW',['#241F20','#FFFFFF']),'League Cup',2025,'2–1',[('Second round',[(T('Nottingham Forest','NFO',['#DD0000','#FFFFFF']),'1–1 · 4–3 pens')]),('Third round',[(T('AFC Wimbledon','WIM',['#1C3E8C','#FFD700']),'1–0')]),('Fourth round',[(T('Chelsea','CHE',['#034694','#FFFFFF']),'2–0')]),('Quarter-final',[(T('Brentford','BRE',['#E30613','#FFFFFF']),'3–1')]),('Semi-final',[(T('Arsenal','ARS',['#EF0107','#FFFFFF']),'2–0 · 2–0')]),('Final',[(T('Liverpool','LIV',['#C8102E','#FFFFFF']),None)])],
     'nufc-history.co.uk: Newcastle League Cup results','https://nufc-history.co.uk/nufc-League-Cup-results-all-time.html',['newcastle','toon']),
 run('civ-afcon-2015',58,'H',T('Ivory Coast','CIV'),'AFCON',2015,'0–0 aet · 9–8 pens',[(G,[(T('Guinea','GUI'),'1–1'),(T('Mali','MLI'),'1–1'),(T('Cameroon','CMR'),'1–0')]),('Quarter-final',[(T('Algeria','ALG'),'3–1')]),('Semi-final',[(T('DR Congo','COD'),'3–1')]),('Final',[(T('Ghana','GHA'),None)])],
     'RSSSF: African Nations Cup 2015','https://rsssf.org/tables/2015a-det.html',["cote d'ivoire",'cote divoire']),
 run('lei-facup-2021',59,'M',T('Leicester City','LEI',['#003090','#FDBE11']),'FA Cup',2021,'1–0',[('Third round',[(T('Stoke City','STK',['#E03A3E','#FFFFFF']),'4–0')]),('Fourth round',[(T('Brentford','BRE',['#E30613','#FFFFFF']),'3–1')]),('Fifth round',[(T('Brighton & Hove Albion','BHA',['#0057B8','#FFFFFF']),'1–0')]),('Quarter-final',[(T('Manchester United','MUN',['#DA291C','#FFFFFF']),'3–1')]),('Semi-final',[(T('Southampton','SOU',['#D71920','#FFFFFF']),'1–0')]),('Final',[(T('Chelsea','CHE',['#034694','#FFFFFF']),None)])],
     'leicsfootball.co.uk: FA Cup 2020–21','https://leicsfootball.co.uk/fa-cup-2020-21/',['leicester','foxes']),
 run('bra-copa-2007',60,'M',T('Brazil','BRA'),'Copa América',2007,'3–0',[(G,[(T('Mexico','MEX'),'0–2'),(T('Chile','CHI'),'3–0'),(T('Ecuador','ECU'),'1–0')]),('Quarter-final',[(T('Chile','CHI'),'6–1')]),('Semi-final',[(T('Uruguay','URU'),'2–2 · 5–4 pens')]),('Final',[(T('Argentina','ARG'),None)])],
     'RSSSF: Copa América 2007','https://rsssf.org/tables/2007sa.html'),
]
if __name__=='__main__': print(len(CR),[c['id'] for c in CR])
