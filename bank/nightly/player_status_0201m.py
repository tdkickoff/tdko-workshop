"""Player-country wording check, midday task Sat 2 Jan 2027: 30 players (none on the calendar, none worded 'does'; the
earlier held-back nine left for now, so the next names alphabetically). Active = current club and a match since Nov 2026 on
Stats Hub (Leão: Galatasaray, last match 7 Nov 2026; Ricardo Rodríguez: Torino, played for Switzerland 16 Nov 2026).
Held back (status unclear): Raúl Jiménez (Wolves, no match since 16 Sep 2026) and Raheem Sterling (Stats Hub: 'No team',
last match 17 May 2026). Varane retired Sep 2024 (Real Madrid). Long-retired players: their Wikipedia page."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
W='https://en.wikipedia.org/wiki/'
S='https://www.statshub.com/player/'
R={
 'Phil Foden':('active',S+'phil-foden/18402'),
 'Philipp Lahm':('retired',W+'Philipp_Lahm'),
 'Piero Hincapié':('active',S+'piero-hincapie/34010'),
 'Pierre-Emerick Aubameyang':('active',S+'pierre-emerick-aubameyang/1458'),
 'Pierre-Emile Højbjerg':('active',S+'pierre-emile-hjbjerg/4662'),
 'Piotr Zieliński':('active',S+'piotr-zielinski/4149'),
 'Péter Gulácsi':('active',S+'peter-gulacsi/773'),
 'Rafael Leão':('active',S+'rafael-leao/17798'),
 'Raphaël Varane':('retired','https://www.realmadrid.com/en-US/news/club/announcements/comunicado-oficial-retirada-de-raphael-varane-25-09-2024'),
 'Raymond Kopa':('retired',W+'Raymond_Kopa'),
 'Raí':('retired',W+'Ra%C3%AD'),
 'Raúl':('retired',W+'Ra%C3%BAl_(footballer)'),
 'Ricardo Rodriguez':('active',S+'ricardo-rodriguez/1822'),
 'Ritsu Dōan':('active',S+'ritsu-doan/11857'),
 'Rivaldo':('retired',W+'Rivaldo'),
 'Riyad Mahrez':('active',S+'riyad-mahrez/5139'),
 'Robbie Keane':('retired',W+'Robbie_Keane'),
 'Roberto Baggio':('retired',W+'Roberto_Baggio'),
 'Roberto Carlos':('retired',W+'Roberto_Carlos'),
 'Rodrigo De Paul':('active',S+'rodrigo-de-paul/6917'),
 'Roger Hunt':('retired',W+'Roger_Hunt'),
 'Romário':('retired',W+'Rom%C3%A1rio'),
 'Roque Júnior':('retired',W+'Roque_J%C3%BAnior'),
 'Rúben Dias':('active',S+'ruben-dias/8228'),
 'Rúben Neves':('active',S+'ruben-neves/7499'),
 'Salem Al-Dawsari':('active',S+'salem-al-dawsari/5229'),
 'Sami Hyypiä':('retired',W+'Sami_Hyypi%C3%A4'),
 'Sami Khedira':('retired',W+'Sami_Khedira'),
 "Samuel Eto'o":('retired',W+'Samuel_Eto%27o'),
 'Santiago Giménez':('active',S+'santiago-gimenez/22037'),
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
