"""Player-country wording check, midday task Wed 30 Dec 2026: 30 players (next 30 alphabetically; none on the calendar yet,
none worded 'does'). Active = current club and a match since Nov 2026 on Stats Hub (Muslera: Estudiantes, last match 28 Nov;
Hysaj: no club listed, but played for Albania 15 Nov 2026, so still playing). Ederson = the goalkeeper (Fenerbahçe), answer Brazil."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
R={
 'Davinson Sánchez':('active','https://www.statshub.com/player/davinson-sanchez/10414'),
 'Denis Law':('retired','https://www.skysports.com/football/news/11095/13290974/denis-law-manchester-united-man-city-and-scotland-great-dies-aged-84'),
 'Denis Zakaria':('active','https://www.statshub.com/player/denis-zakaria/11219'),
 'Denzel Dumfries':('active','https://www.statshub.com/player/denzel-dumfries/11180'),
 'Dida':('retired','https://en.wikipedia.org/wiki/Dida_(footballer,_born_1973)'),
 'Didier Deschamps':('retired','https://www.irishtimes.com/news/deschamps-hangs-up-boots-1.386498'),
 'Dimitar Berbatov':('retired','https://www.skysports.com/football/news/11095/11814249/dimitar-berbatov-former-manchester-united-striker-confirms-retirement'),
 'Dino Zoff':('retired','https://en.wikipedia.org/wiki/Dino_Zoff'),
 'Diogo Costa':('active','https://www.statshub.com/player/diogo-costa/16842'),
 'Dominik Livaković':('active','https://www.statshub.com/player/dominik-livakovic/5884'),
 'Dunga':('retired','https://en.wikipedia.org/wiki/Dunga'),
 'Dušan Tadić':('active','https://www.statshub.com/player/dusan-tadic/839'),
 'Dwight Yorke':('retired','https://www.skysports.com/football/news/5538069/yorke-retires-from-football'),
 'Ederson':('active','https://www.statshub.com/player/ederson/7114'),
 'Edin Džeko':('active','https://www.statshub.com/player/edin-dzeko/159'),
 'Edmílson':('retired','https://en.wikipedia.org/wiki/Edm%C3%ADlson'),
 'Edson Álvarez':('active','https://www.statshub.com/player/edson-alvarez/17463'),
 'Edwin van der Sar':('retired','https://www.aljazeera.com/sports/2011/1/27/van-der-sar-to-hang-up-his-gloves'),
 'Elseid Hysaj':('active','https://www.statshub.com/player/elseid-hysaj/3953'),
 'Enner Valencia':('active','https://www.statshub.com/player/enner-valencia/2959'),
 'Enzo Fernández':('active','https://www.statshub.com/player/enzo-fernandez/29580'),
 'Eric Cantona':('retired','https://gulfnews.com/today-history/may-18-1997-french-footballer-cantona-bids-adieu-1.2028767'),
 'Fabien Barthez':('retired','https://www.skysports.com/football/news/2391108/barthez-announces-retirement'),
 'Fabio Grosso':('retired','https://forzaitalianfootball.com/2012/12/fabio-grosso-retires-from-football/'),
 'Fabián Ruiz':('active','https://www.statshub.com/player/fabian-ruiz/11314'),
 'Federico Chiesa':('active','https://www.statshub.com/player/federico-chiesa/17154'),
 'Federico Valverde':('active','https://www.statshub.com/player/federico-valverde/15756'),
 'Fernando Muslera':('active','https://www.statshub.com/player/fernando-muslera/509'),
 'Ferran Torres':('active','https://www.statshub.com/player/ferran-torres/17971'),
 'Filip Kostić':('active','https://www.statshub.com/player/filip-kostic/3644'),
}
assert len(R)==30
today=datetime.date.today().isoformat()
st=json.load(open(P)); c=sqlite3.connect('/home/claude/db/tdko.db'); changed=[]
for n,(s,src) in R.items():
    st[n]={'status':s,'source':src,'checked':today}
    want='does' if s=='active' else 'did'; other='did' if want=='does' else 'does'
    for qid,p,pl in c.execute('select question_id,prompt,payload from fact_question where prompt=?',(f'Which country {other} {n} play for?',)).fetchall():
        c.execute('update fact_question set prompt=?,payload=?,checked_on=? where question_id=?',(p.replace(f' {other} ',f' {want} ',1),pl.replace(f'Which country {other} ',f'Which country {want} ',1),today,qid)); changed.append((qid,n,want))
c.commit(); json.dump(st,open(P,'w'),ensure_ascii=False,indent=1)
print(len(R),'checked; changed:',len(changed),changed)
