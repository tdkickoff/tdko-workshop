"""Link Up Play No. 61-67 (Fri 15 - Thu 21 Jan 2027), nightly build Wed 30 Dec 2026.
Owner's method: base -> forgotten link -> base -> forgotten link -> base. Every link checked on a Wikipedia season page
(both players in the squad that season, the second with games); each clue checked unique on position + nationality + seasons."""
W='https://en.wikipedia.org/wiki/'; IP='https://ipfs.ssi.eecc.de/ipns/en.wikipedia-on-ipfs.org/wiki/'
def L(name,pos,nat,club,yrs,src,t='club'): return dict(name=name,pos=pos,nat=nat,t=t,x=f'{club} teammates ({yrs})',src=src)
CHAINS=[
 dict(no=61,d='h',start=('Francesco Totti','Forward','Italy','Roma',W+'Francesco_Totti'),links=[
   L('Medhi Benatia','Defender','Morocco','Roma','2013–14',IP+'2013%E2%80%9314_A.S._Roma_season'),
   L('Franck Ribéry','Midfielder','France','Bayern Munich','2014–15',IP+'2014%E2%80%9315_FC_Bayern_Munich_season'),
   L('Kevin-Prince Boateng','Midfielder','Ghana','Fiorentina','Aug 2019 – Jan 2020',IP+'2019%E2%80%9320_ACF_Fiorentina_season'),
   L('Gareth Bale','Forward','Wales','Tottenham Hotspur','2007–08','https://wiki.sizzltek.com/content/wikipedia_en_all_maxi_2025-08/2007%E2%80%9308_Tottenham_Hotspur_F.C._season')]),
 dict(no=62,d='h',start=('Andrea Pirlo','Midfielder','Italy','Inter Milan, AC Milan, Juventus, New York City FC',W+'Andrea_Pirlo'),links=[
   L('Jack Harrison','Midfielder','England','New York City FC','2017',W+'2017_New_York_City_FC_season'),
   L('Raphinha','Forward','Brazil','Leeds United','2020–22',W+'2020%E2%80%9321_Leeds_United_F.C._season'),
   L('İlkay Gündoğan','Midfielder','Germany','Barcelona','2023–24',W+'2023%E2%80%9324_FC_Barcelona_season'),
   L('Kevin De Bruyne','Midfielder','Belgium','Manchester City','2016–23',W+'2016%E2%80%9317_Manchester_City_F.C._season')]),
 dict(no=63,d='h',start=('Didier Drogba','Forward','Ivory Coast','Marseille, Chelsea, Galatasaray, Montreal Impact',W+'Didier_Drogba'),links=[
   L('Juan Cuadrado','Midfielder','Colombia','Chelsea','2015',W+'2014%E2%80%9315_Chelsea_F.C._season'),
   L('Paulo Dybala','Forward','Argentina','Juventus','2015–16',W+'2015%E2%80%9316_Juventus_FC_season'),
   L('Chris Smalling','Defender','England','Roma','2022–23',W+'2022%E2%80%9323_AS_Roma_season'),
   L('Dimitar Berbatov','Forward','Bulgaria','Manchester United','2011–12',W+'2011%E2%80%9312_Manchester_United_F.C._season')]),
 dict(no=66,d='m',start=('Wayne Rooney','Forward','England','Everton, Manchester United, D.C. United, Derby County',W+'Wayne_Rooney'),links=[
   L('Ángel Di María','Midfielder','Argentina','Manchester United','2014–15',W+'2014%E2%80%9315_Manchester_United_F.C._season'),
   L('Neymar','Forward','Brazil','Paris Saint-Germain','2017–22',W+'2017%E2%80%9318_Paris_Saint-Germain_FC_season'),
   L('Thomas Vermaelen','Defender','Belgium','Barcelona','2015–16',W+'2015%E2%80%9316_FC_Barcelona_season'),
   L('Robin van Persie','Forward','Netherlands','Arsenal','2009–12',W+'2011%E2%80%9312_Arsenal_F.C._season')]),
 dict(no=64,d='m',start=('Steven Gerrard','Midfielder','England','Liverpool, LA Galaxy',W+'Steven_Gerrard'),links=[
   L('Mamadou Sakho','Defender','France','Liverpool','2014–15',W+'2014%E2%80%9315_Liverpool_F.C._season'),
   L('Zlatan Ibrahimović','Forward','Sweden','Paris Saint-Germain','2012–13',IP+'2012%E2%80%9313_Paris_Saint-Germain_F.C._season'),
   L('Matteo Darmian','Defender','Italy','Manchester United','2016–17',W+'2016%E2%80%9317_Manchester_United_F.C._season'),
   L('Romelu Lukaku','Forward','Belgium','Inter Milan','2020–21',W+'2020%E2%80%9321_Inter_Milan_season')]),
 dict(no=65,d='m',start=('Ronaldinho','Forward','Brazil','Grêmio, Paris Saint-Germain, Barcelona, AC Milan',W+'Ronaldinho'),links=[
   L('Klaas-Jan Huntelaar','Forward','Netherlands','AC Milan','2009–10',W+'2009%E2%80%9310_AC_Milan_season'),
   L('Luis Suárez','Forward','Uruguay','Ajax','2007–09',IP+'2007%E2%80%9308_AFC_Ajax_season'),
   L('Kieran Trippier','Defender','England','Atlético Madrid','2020–21',W+'2020%E2%80%9321_Atl%C3%A9tico_Madrid_season'),
   L('Harry Kane','Forward','England','Tottenham Hotspur','2015–16',W+'2015%E2%80%9316_Tottenham_Hotspur_F.C._season')]),
 dict(no=67,d='m',start=('Mohamed Salah','Forward','Egypt','Basel, Chelsea, Roma, Liverpool',W+'Mohamed_Salah'),links=[
   L('Filipe Luís','Defender','Brazil','Chelsea','2014–15',W+'2014%E2%80%9315_Chelsea_F.C._season'),
   L('Antoine Griezmann','Forward','France','Atlético Madrid','2015–16',W+'2015%E2%80%9316_Atl%C3%A9tico_Madrid_season'),
   L('Miralem Pjanić','Midfielder','Bosnia and Herzegovina','Barcelona','2020–21',W+'2020%E2%80%9321_FC_Barcelona_season'),
   L('Cristiano Ronaldo','Forward','Portugal','Juventus','2018–19',W+'2018%E2%80%9319_Juventus_FC_season')]),
]
# extra sources per link (second page used)
EXTRA={'Kevin-Prince Boateng':W+'Kevin-Prince_Boateng','Medhi Benatia':'https://www.uefa.com/','Mamadou Sakho':IP+'2012%E2%80%9313_Paris_Saint-Germain_F.C._season',
 'Jack Harrison':W+'2016_New_York_City_FC_season','Thomas Vermaelen':W+'2014%E2%80%9315_FC_Barcelona_season','Luis Suárez':W+'2008%E2%80%9309_AFC_Ajax_season',
 'Klaas-Jan Huntelaar':W+'Klaas-Jan_Huntelaar','Gareth Bale':W+'Kevin-Prince_Boateng'}
EXTRA.pop('Medhi Benatia')
AL={'Francesco Totti':['totti'],'Medhi Benatia':['benatia','mehdi benatia'],'Franck Ribéry':['ribery','franck ribery'],
 'Kevin-Prince Boateng':['boateng','kevin prince boateng','kp boateng'],'Gareth Bale':['bale'],'Andrea Pirlo':['pirlo'],'Jack Harrison':['harrison'],
 'Raphinha':[],'İlkay Gündoğan':['gundogan','ilkay gundogan'],'Kevin De Bruyne':['de bruyne','debruyne','kdb'],'Didier Drogba':['drogba'],
 'Juan Cuadrado':['cuadrado'],'Paulo Dybala':['dybala'],'Chris Smalling':['smalling'],'Dimitar Berbatov':['berbatov'],'Wayne Rooney':['rooney'],
 'Ángel Di María':['di maria','angel di maria'],'Neymar':['neymar jr'],'Thomas Vermaelen':['vermaelen'],'Robin van Persie':['van persie','rvp','persie'],
 'Steven Gerrard':['gerrard'],'Mamadou Sakho':['sakho'],'Zlatan Ibrahimović':['ibrahimovic','zlatan','ibra'],'Matteo Darmian':['darmian'],
 'Romelu Lukaku':['lukaku'],'Ronaldinho':[],'Klaas-Jan Huntelaar':['huntelaar','klaas jan huntelaar'],'Luis Suárez':['suarez','luis suarez'],
 'Kieran Trippier':['trippier'],'Harry Kane':['kane'],'Mohamed Salah':['salah','mo salah'],'Filipe Luís':['filipe luis'],
 'Antoine Griezmann':['griezmann'],'Miralem Pjanić':['pjanic','miralem pjanic'],'Cristiano Ronaldo':['ronaldo','cristiano','cr7']}
def payload(c):
    s=c['start']
    return dict(d=c['d'],start=dict(p=[s[0],s[1],s[2],AL[s[0]]],clubs=s[3]),
                links=[dict(p=[l['name'],l['pos'],l['nat'],AL[l['name']]],t=l['t'],x=l['x']) for l in c['links']])
