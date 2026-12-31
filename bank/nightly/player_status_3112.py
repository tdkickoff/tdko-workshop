"""Player-country wording check, nightly build Thu 31 Dec 2026: next 30 players (none on the calendar yet; all worded 'did').
Active = current club on Stats Hub (Dec 2026). Ochoa: Stats Hub shows no club; retirement confirmed Al Jazeera 22 Jul 2026.
Long-retired players: their Wikipedia page."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
W='https://en.wikipedia.org/wiki/'
R={
 'Filippo Inzaghi':('retired',W+'Filippo_Inzaghi'),
 'Flórián Albert':('retired',W+'Fl%C3%B3ri%C3%A1n_Albert'),
 'Francesco Totti':('retired',W+'Francesco_Totti'),
 'Franck Kessié':('active','https://www.statshub.com/player/franck-kessie/9501'),
 'Franck Ribéry':('retired','https://www.si.com/soccer/2022/10/21/franck-ribery-retires-france-bayern-munich'),
 'Frank Leboeuf':('retired',W+'Frank_Leboeuf'),
 'Frank Rijkaard':('retired',W+'Frank_Rijkaard'),
 'Frank de Boer':('retired',W+'Frank_de_Boer'),
 'Franz Beckenbauer':('retired',W+'Franz_Beckenbauer'),
 'Frenkie de Jong':('active','https://www.statshub.com/player/frenkie-de-jong/12475'),
 'Gary Cahill':('retired','https://www.chelseafc.com/en/news/article/gary-cahill-announces-retirement'),
 'Gary Lineker':('retired',W+'Gary_Lineker'),
 'Gavi':('active','https://www.statshub.com/player/gavi/42467'),
 'Gennaro Gattuso':('retired',W+'Gennaro_Gattuso'),
 'George Weah':('retired',W+'George_Weah'),
 'Gerard Piqué':('retired','https://www.skysports.com/football/news/11095/12737514/gerard-pique-barcelona-defender-announces-retirement-from-football'),
 'Gerd Müller':('retired',W+'Gerd_M%C3%BCller'),
 'Gianluca Zambrotta':('retired',W+'Gianluca_Zambrotta'),
 'Gianluigi Donnarumma':('active','https://www.statshub.com/player/gianluigi-donnarumma/14919'),
 'Gianni Rivera':('retired',W+'Gianni_Rivera'),
 'Giovani Lo Celso':('active','https://www.statshub.com/player/lo-celso-giovani/13048'),
 'Giovanni Di Lorenzo':('active','https://www.statshub.com/player/giovanni-di-lorenzo/4906'),
 'Glenn Hoddle':('retired',W+'Glenn_Hoddle'),
 'Gordon Banks':('retired',W+'Gordon_Banks'),
 'Granit Xhaka':('active','https://www.statshub.com/player/granit-xhaka/3326'),
 'Guillermo Ochoa':('retired','https://www.aljazeera.com/sports/2026/7/22/mexico-goalkeeper-guillermo-ochoa-retires-after-22-year-career'),
 'Hakan Çalhanoğlu':('active','https://www.statshub.com/player/hakan-calhanoglu/3934'),
 'Hannibal Mejbri':('active','https://www.statshub.com/player/hannibal-mejbri/35115'),
 'Harry Kewell':('retired',W+'Harry_Kewell'),
 'Henrik Larsson':('retired',W+'Henrik_Larsson'),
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
