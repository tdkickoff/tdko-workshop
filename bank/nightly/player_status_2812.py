"""Player-country wording check, nightly build Mon 28 Dec 2026: 30 players.
Held back (no current club on Stats Hub, last game May 2026, status unclear): Juan Mata, Raheem Sterling; Nicolas Anelka (no source in hand yet)."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
LONG='long retired (career ended before 2015; managers/pundits since)'
SH='https://www.statshub.com/player/'
R={
 'Claude Makélélé':('retired',LONG),'Marcel Desailly':('retired',LONG),'Ruud Gullit':('retired',LONG),'Hernán Crespo':('retired',LONG),
 'Michael Ballack':('retired',LONG),'Jamie Carragher':('retired',LONG),'Michael Owen':('retired',LONG),'Ian Rush':('retired',LONG),
 'Robbie Fowler':('retired',LONG),'John Barnes':('retired',LONG),'Kevin Keegan':('retired',LONG),'Ryan Giggs':('retired',LONG),'Paul Scholes':('retired',LONG),
 'Petr Čech':('retired','https://www.skysports.com/football/news/11661/11607958/petr-cech-to-retire-at-the-end-of-the-season'),
 'Frank Lampard':('retired','https://www.mlssoccer.com/post/2017/02/02/former-new-york-city-fc-midfielder-frank-lampard-announces-retirement'),
 'John Terry':('retired','https://www.skysports.com/football/news/12040/11520920/john-terry-announces-retirement'),
 'Eden Hazard':('retired','https://www.eurosport.com/football/premier-league/2023-2024/eden-hazard-former-chelsea-and-real-madrid-forward-announces-retirement-from-professional-football_sto9831407/story.shtml'),
 'Fernando Torres':('retired','https://www.itv.com/news/2019-06-21/fernando-torres-retires-from-professional-football'),
 'Steven Gerrard':('retired','https://www.thefa.com/news/2016/nov/24/gerrard-retires-241116'),
 'Xabi Alonso':('retired','https://www.liverpoolfc.com/news/announcements/263969-xabi-alonso-plays-final-game-of-his-glittering-career'),
 'Javier Mascherano':('retired','https://www.fcbarcelona.com/en/news/1897856/javier-mascherano-retires'),
 'Alexis Sánchez':('active',SH+'alexis-sanchez/659'),"N'Golo Kanté":('active',SH+'n-golo-kante/6555'),'Mason Mount':('active',SH+'mason-mount/16109'),
 'Romelu Lukaku':('active',SH+'romelu-lukaku/2142'),'Thiago Silva':('active',SH+'thiago-silva/629'),'Álvaro Morata':('active',SH+'alvaro-morata/3579'),
 'Philippe Coutinho':('active',SH+'philippe-coutinho/3351'),'Trent Alexander-Arnold':('active',SH+'trent-alexander-arnold/12440'),'Roberto Firmino':('active',SH+'roberto-firmino/4413'),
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
