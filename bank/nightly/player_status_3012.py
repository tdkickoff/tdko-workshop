"""Player-country wording check, nightly build Wed 30 Dec 2026: 30 players (next 30 alphabetically; none on the calendar yet,
none worded 'does'). Active = current club and a match since Nov 2026 on Stats Hub (Casemiro: Inter Miami, last match 28 Nov, MLS off-season).
Kramer: no club since 2024, now a TV pundit (retired in practice). Eriksen retired 9 Dec 2026, Ospina 4 Nov 2026, Craig Gordon Jul 2026."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
SH='https://www.statshub.com/player/'
R={
 'Bruno Fernandes':('active','https://www.statshub.com/player/bruno-fernandes/7720'),
 'Bruno Guimarães':('active','https://www.statshub.com/player/bruno-guimaraes/18982'),
 'Bryan Cristante':('active','https://www.statshub.com/player/bryan-cristante/5741'),
 'Cafu':('retired','https://en.wikipedia.org/wiki/Cafu'),
 'Carles Puyol':('retired','https://nbcsports.com/soccer/news/carles-puyol-retires-after-14-year-career-with-barcelona-citing-knee-issues'),
 'Carlos Alberto':('retired','https://www.skysports.com/football/news/11095/10632031/carlos-alberto-brazils-1970-world-cup-winning-captain-dies-aged-72'),
 'Carlos Tevez':('retired','https://www.skysports.com/football/news/11095/12627590/carlos-tevez-ex-manchester-united-man-city-and-west-ham-striker-retires'),
 'Casemiro':('active','https://www.statshub.com/player/casemiro/3471'),
 'Chris Sutton':('retired','https://www.skysports.com/football/news/2494089/sutton-forced-to-call-it-quits'),
 'Chris Wood':('active','https://www.statshub.com/player/chris-wood/1407'),
 'Christian Eriksen':('retired','https://www.aljazeera.com/sports/2026/12/9/denmarks-eriksen-who-collapsed-on-pitch-twice-retires-from-football'),
 'Christian Karembeu':('retired','https://www.irishexaminer.com/sport/soccer/arid-10078579.html'),
 'Christoph Kramer':('retired','https://en.wikipedia.org/wiki/Christoph_Kramer'),
 'Clarence Seedorf':('retired','https://www.uefa.com/insideuefa/news/newsid=2044264.html'),
 'Cody Gakpo':('active','https://www.statshub.com/player/cody-gakpo/18694'),
 'Craig Gordon':('retired','https://africa.espn.com/football/story/_/id/49375156/hearts-scotland-goalkeeper-craig-gordon-announces-retirement-gloves-off'),
 'Cristian Romero':('active','https://www.statshub.com/player/cristian-romero/15546'),
 'Cyle Larin':('active','https://www.statshub.com/player/cyle-larin/11798'),
 'Daichi Kamada':('active','https://www.statshub.com/player/daichi-kamada/12282'),
 'Dani Olmo':('active','https://www.statshub.com/player/dani-olmo/11609'),
 'Daniel Muñoz':('active','https://www.statshub.com/player/daniel-munoz/19453'),
 'Daniel Passarella':('retired','https://en.wikipedia.org/wiki/Daniel_Passarella'),
 'Daniele De Rossi':('retired','https://www.skysports.com/football/news/11065/11902542/roma-legend-daniele-de-rossi-retires-after-leaving-boca-juniors'),
 'David Alaba':('active','https://www.statshub.com/player/david-alaba/1796'),
 'David Beckham':('retired','https://www.aljazeera.com/sports/2013/5/16/beckham-announces-his-retirement'),
 'David Ospina':('retired','https://emisorasunidas.com/deportes/2026/11/04/el-portero-colombiano-david-ospina-anuncia-su-retiro/'),
 'David Raya':('active','https://www.statshub.com/player/david-raya/10585'),
 'David Silva':('retired','https://global.espn.com/football/story/_/id/38081533/man-city-legend-david-silva-retires-37-knee-injury'),
 'David Trezeguet':('retired','https://www.fourfourtwo.com/news/striker-trezeguet-confirms-retirement'),
 'David Villa':('retired','https://skysports.com/football/news/12024/11860220/david-villa-announces-retirement'),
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
