"""Player-country wording check, midday task Fri 1 Jan 2027: next 30 players (none on the calendar, none worded 'does';
so the next 30 alphabetically after the nightly run's held-back five). Active = current club and a match since Nov 2026 on
Stats Hub (Almirón: Atlanta United, last match for Paraguay 17 Nov 2026). Held back (status unclear): Martin Dúbravka
(Stats Hub lists Tottenham but no match since 29 Sep 2026). Marcelo retired Feb 2025 (Real Madrid); Hummels retired at the
end of 2024/25 (DFB). Long-retired players: their Wikipedia page."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
W='https://en.wikipedia.org/wiki/'
S='https://www.statshub.com/player/'
R={
 'Lucas Digne':('active',S+'lucas-digne/2609'),
 'Lucas Paquetá':('active',S+'lucas-paqueta/16396'),
 'Luis Díaz':('active',S+'luis-diaz/21022'),
 'Luis Suárez Miramontes':('retired',W+'Luis_Su%C3%A1rez_Miramontes'),
 'Luís Figo':('retired',W+'Lu%C3%ADs_Figo'),
 'Lúcio':('retired',W+'L%C3%BAcio'),
 'Manuel Akanji':('active',S+'manuel-akanji/9931'),
 'Manuel Neuer':('active',S+'manuel-neuer/58'),
 'Marcel Sabitzer':('active',S+'marcel-sabitzer/3836'),
 'Marcelo':('retired','https://www.realmadrid.com/en-US/news/club/announcements/cominicado-oficial-06-02-2025'),
 'Marco van Basten':('retired',W+'Marco_van_Basten'),
 'Marcos Acuña':('active',S+'marcos-acuna/10528'),
 'Mario Kempes':('retired',W+'Mario_Kempes'),
 'Mario Mandžukić':('retired',W+'Mario_Mand%C5%BEuki%C4%87'),
 'Mark Hughes':('retired',W+'Mark_Hughes'),
 'Marko Arnautović':('active',S+'marko-arnautovic/344'),
 'Marquinhos':('active',S+'marquinhos/5029'),
 'Massimo Oddo':('retired',W+'Massimo_Oddo'),
 'Mateo Kovačić':('active',S+'mateo-kovacic/3969'),
 'Mathew Ryan':('active',S+'mathew-ryan/3841'),
 'Mats Hummels':('retired','https://www.dfb.de/news/mats-hummels-to-retire-at-the-end-of-the-season'),
 'Matthias Sammer':('retired',W+'Matthias_Sammer'),
 'Mauro Camoranesi':('retired',W+'Mauro_Camoranesi'),
 'Mehdi Taremi':('active',S+'mehdi-taremi/14033'),
 'Memphis Depay':('active',S+'memphis-depay/4161'),
 'Merih Demiral':('active',S+'merih-demiral/13736'),
 'Michael Carrick':('retired',W+'Michael_Carrick'),
 'Michael Essien':('retired',W+'Michael_Essien'),
 'Michel Platini':('retired',W+'Michel_Platini'),
 'Miguel Almirón':('active',S+'miguel-almiron/8575'),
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
