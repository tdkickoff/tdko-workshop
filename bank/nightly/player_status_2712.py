"""Player-country wording check, nightly build Sun 27 Dec 2026: 30 players."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
LONG='long retired (career ended before 2015; managers/pundits since)'
SH='https://www.statshub.com/player/'
R={
 'Michael Laudrup':('retired',LONG),'Jay-Jay Okocha':('retired',LONG),'Hristo Stoichkov':('retired',LONG),'Jürgen Klinsmann':('retired',LONG),
 'Gheorghe Hagi':('retired',LONG),'Peter Schmeichel':('retired',LONG),'Gianfranco Zola':('retired',LONG),'Dennis Bergkamp':('retired',LONG),
 'Patrick Vieira':('retired',LONG),'Roy Keane':('retired',LONG),'Kenny Dalglish':('retired',LONG),'Emmanuel Petit':('retired',LONG),
 'Sol Campbell':('retired',LONG),'Gilberto Silva':('retired',LONG),
 'Kaká':('retired','https://www.mlssoccer.com/news/kaka-announces-retirement-calls-time-sparkling-career'),
 'Gareth Bale':('retired','https://www.premierleague.com/news/3014385'),
 'Diego Forlán':('retired','https://www.skysports.com/football/news/11095/11779205/diego-forlan-retires-former-man-utd-atletico-madrid-striker-announces-retirement'),
 'Andrea Pirlo':('retired','https://newyorkcityfc.com/news/graziemaestro-pirlo-retires-soccer'),
 'Xavi':('retired','https://www.uefa.com/uefachampionsleague/news/0253-0d7f8b860241-675b50769fce-1000--xavi-retires-how-will-he-be-remembered'),
 'Arjen Robben':('retired','https://www.skysports.com/football/news/11906/12356442/arjen-robben-former-chelsea-real-madrid-and-bayern-munich-winger-retires-for-second-time-aged-37'),
 'Cesc Fàbregas':('retired','https://www.chelseafc.com/en/news/article/cesc-fabregas-announces-retirement'),
 'Robin van Persie':('retired','https://www.eurosport.co.uk/football/football-news-robin-van-persie-announces-he-will-retire-at-end-of-season_sto6985175/story.shtml'),
 'Mesut Özil':('retired','https://www.premierleague.com/news/3118777'),
 'Lukas Podolski':('retired','https://www.bundesliga.com/en/bundesliga/news/lukas-podolski-announces-retirement-from-football-bayern-munich-cologne-37524'),
 'Ashley Cole':('retired','https://dcfc.co.uk/news/2019/08/ashley-cole-announces-retirement'),
 'Emiliano Martínez':('active',SH+'emiliano-martinez/5149'),'Declan Rice':('active',SH+'declan-rice/18100'),
 'Kai Havertz':('active',SH+'kai-havertz/16116'),'Jorginho':('active',SH+'jorginho/3818'),'Olivier Giroud':('active',SH+'olivier-giroud/866'),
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
print(len(R),'checked; changed:',changed)
