"""Player-country wording check, midday task Thu 31 Dec 2026: next 30 players (none on the calendar yet, none worded 'does';
so the next 30 alphabetically). Active = current club and a match since Nov 2026 on Stats Hub, except:
Ismaïla Sarr (Crystal Palace, last match 22 Oct: groin injury, beIN Sports 25 Nov 2026) and Javi Martínez (Stats Hub lists
Al Bidda SC but no matches since Apr 2025; playmakerstats lists him at Al Bidda for 2025/26, no retirement report found).
Rakitić retired Jul 2025 (ESPN); Milner retired Jun 2026 (Sky Sports). Long-retired players: their Wikipedia page."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
W='https://en.wikipedia.org/wiki/'
S='https://www.statshub.com/player/'
R={
 'Hugo Lloris':('active',S+'hugo-lloris/62'),
 'Hwang Hee-chan':('active',S+'hwang-hee-chan/11407'),
 'Ianis Hagi':('active',S+'ianis-hagi/11133'),
 'Ibrahim Sangaré':('active',S+'ibrahim-sangare/16925'),
 'Idrissa Gueye':('active',S+'idrissa-gana-gueye/2954'),
 'Igor Belanov':('retired',W+'Igor_Belanov'),
 'Iker Casillas':('retired',W+'Iker_Casillas'),
 'Iliman Ndiaye':('active',S+'iliman-ndiaye/23817'),
 'Illya Zabarnyi':('active',S+'illia-zabarnyi/37235'),
 'Ismaïla Sarr':('active','https://www.beinsports.com/en-us/soccer/uefa-europa-league/articles/sarr-injury-still-touch-and-go-reveals-palace-boss-frank-2026-11-25'),
 'Ivan Perišić':('active',S+'ivan-perisic/851'),
 'Ivan Rakitić':('retired','https://global.espn.com/football/story/_/id/45687827/ex-barcelona-croatia-star-ivan-rakitic-announces-retirement'),
 'Jack Grealish':('active',S+'jack-grealish/5824'),
 'Jamal Musiala':('active',S+'jamal-musiala/35320'),
 'James Milner':('retired','https://www.skysports.com/football/news/11095/13549725/james-milner-premier-league-record-appearance-holder-announces-retirement-at-age-of-40-after-24-year-top-flight-career'),
 'James Rodríguez':('active',S+'james-rodriguez/2989'),
 'Jamie Vardy':('active',S+'jamie-vardy/5486'),
 'Jan Bednarek':('active',S+'jan-bednarek/7656'),
 'Jan Oblak':('active',S+'jan-oblak/1894'),
 'Javi Martínez':('active','https://www.playmakerstats.com/player/javi-martinez/29045'),
 'Javier Zanetti':('retired',W+'Javier_Zanetti'),
 'Jermain Defoe':('retired',W+'Jermain_Defoe'),
 'Jimmy Floyd Hasselbaink':('retired',W+'Jimmy_Floyd_Hasselbaink'),
 'Jimmy Greaves':('retired',W+'Jimmy_Greaves'),
 'Joan Capdevila':('retired',W+'Joan_Capdevila'),
 'John McGinn':('active',S+'john-mcginn/6957'),
 'John Stones':('active',S+'john-stones/4829'),
 'Jonathan David':('active',S+'jonathan-david/26266'),
 'Jonathan Tah':('active',S+'jonathan-tah/6382'),
 'Jordan Ayew':('active',S+'jordan-ayew/2864'),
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
