"""Player-country wording check, nightly build Tue 29 Dec 2026: 30 players (next 30 alphabetically; none of the
remaining players' questions are on the calendar yet, none worded 'does'). Active = current club and a match since Nov 2026 on Stats Hub."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
SH='https://www.statshub.com/player/'
R={
 'Adrien Rabiot':('active',SH+'adrien-rabiot/6973'),'Akram Afif':('active',SH+'akram-afif/12314'),
 'Aleksandar Mitrović':('active',SH+'aleksandar-mitrovic/5945'),'Alexander Sørloth':('active',SH+'alexander-srloth/7984'),
 'Alexis Mac Allister':('active',SH+'alexis-mac-allister/22421'),'Alphonso Davies':('active',SH+'alphonso-davies/16914'),
 'Andrej Kramarić':('active',SH+'andrej-kramaric/1817'),'Andriy Yarmolenko':('active',SH+'andriy-yarmolenko/967'),
 'Andy Robertson':('active',SH+'andy-robertson/7305'),'Antoine Griezmann':('active',SH+'antoine-griezmann/2294'),
 'Antonee Robinson':('active',SH+'antonee-robinson/13421'),'Antonio Rüdiger':('active',SH+'antonio-rudiger/4368'),
 'Antonín Barák':('active',SH+'antonin-barak/8508'),'Axel Witsel':('active',SH+'axel-witsel/716'),
 'Aymeric Laporte':('active',SH+'aymeric-laporte/4685'),'Aïssa Mandi':('active',SH+'aissa-mandi/3458'),
 'Benjamin Pavard':('active',SH+'benjamin-pavard/11435'),'Breel Embolo':('active',SH+'breel-embolo/9178'),
 'Brenden Aaronson':('active',SH+'brenden-aaronson/29386'),
 'Alan Shearer':('retired','https://www.fourfourtwo.com/news/on-this-day-in-2006-alan-shearer-announces-his-retirement-1650538352000'),
 'Alessandro Del Piero':('retired','https://www.fourfourtwo.com/news/del-piero-confirms-sydney-playing-career-over'),
 'Alessandro Nesta':('retired','https://www.nbcsports.com/soccer/news/did-alessandro-nesta-just-announce-his-retirement'),
 'Allan Simonsen':('retired','https://en.wikipedia.org/wiki/Allan_Simonsen'),
 'Andreas Brehme':('retired','https://www.skysports.com/football/news/12040/13076012/andreas-brehme-germany-legend-and-world-cup-winner-dies-aged-63'),
 'Bastian Schweinsteiger':('retired','https://www.skysports.com/football/news/11095/11830862/bastian-schweinsteiger-announces-retirement-from-football'),
 'Benedikt Höwedes':('retired','https://dfb.de/news/detail/world-cup-winner-hoewedes-retires-from-professional-football-217789'),
 'Bixente Lizarazu':('retired','https://www.skysports.com/football/news/2375215/lizarazu-announces-retirement'),
 'Blaise Matuidi':('retired','https://www.mlssoccer.com/news/former-inter-miami-midfielder-blaise-matuidi-announces-retirement'),
 'Bobby Charlton':('retired','https://www.cbssports.com/soccer/news/sir-bobby-charlton-manchester-united-legend-and-england-world-cup-winner-dies-aged-86'),
 'Bobby Moore':('retired','https://en.wikipedia.org/wiki/Bobby_Moore'),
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
