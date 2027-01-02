"""Player-country wording check, nightly run Sat 2 Jan 2027: next 30 players not yet in player_status.json (none on the
calendar; all worded 'did'). Active = current club on Stats Hub and a match since 30 Nov 2026. Held back (status unclear):
Paul Pogba (Stats Hub: no team), Pedro (no clear Stats Hub match for the Spain winger), Oleksandr Zinchenko (last match
14 Feb 2026). Long-retired players: their Wikipedia page."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
W='https://en.wikipedia.org/wiki/'
S='https://www.statshub.com/player/'
R={
 'Mike Maignan':('active',S+'mike-maignan/5937'),
 'Mikel Oyarzabal':('active',S+'mikel-oyarzabal/14839'),
 'Milan Škriniar':('active',S+'milan-skriniar/5759'),
 'Miroslav Klose':('retired',W+'Miroslav_Klose'),
 'Moisés Caicedo':('active',S+'moises-caicedo/31545'),
 'Nahuel Molina':('active',S+'nahuel-molina/15755'),
 'Nathan Aké':('active',S+'nathan-ake/4669'),
 'Nemanja Vidić':('retired',W+'Nemanja_Vidi%C4%87'),
 'Nicolas Anelka':('retired',W+'Nicolas_Anelka'),
 'Nicolás Otamendi':('active',S+'nicolas-otamendi/2046'),
 'Nicolás Tagliafico':('active',S+'nicolas-tagliafico/5144'),
 'Nicolò Barella':('active',S+'nicolo-barella/9674'),
 'Nikola Milenković':('active',S+'nikola-milenkovic/16073'),
 'Noussair Mazraoui':('active',S+'noussair-mazraoui/17441'),
 'Nuno Mendes':('active',S+'nuno-mendes/31924'),
 'Oleg Blokhin':('retired',W+'Oleg_Blokhin'),
 'Omar Marmoush':('active',S+'omar-marmoush/19854'),
 'Ousmane Dembélé':('active',S+'ousmane-dembele/14378'),
 'Paco Gento':('retired',W+'Francisco_Gento'),
 'Paolo Rossi':('retired',W+'Paolo_Rossi'),
 'Patrice Evra':('retired',W+'Patrice_Evra'),
 'Patrik Schick':('active',S+'patrik-schick/7470'),
 'Pavel Nedvěd':('retired',W+'Pavel_Nedv%C4%9Bd'),
 'Pedri':('active',S+'pedri/32492'),
 'Pedro Mendes':('retired',W+'Pedro_Mendes'),
 'Pedro Porro':('active',S+'pedro-porro/23718'),
 'Pep Guardiola':('retired',W+'Pep_Guardiola'),
 'Pervis Estupiñán':('active',S+'pervis-estupinan/13693'),
 'Peter Shilton':('retired',W+'Peter_Shilton'),
 'Phil Neville':('retired',W+'Phil_Neville'),
}
assert len(R)==30
if __name__=='__main__':
    today=datetime.date.today().isoformat()
    st=json.load(open(P)); c=sqlite3.connect('/home/claude/db/tdko.db'); changed=[]
    for n,(s,src) in R.items():
        st[n]={'status':s,'source':src,'checked':today}
        want='does' if s=='active' else 'did'; other='did' if want=='does' else 'does'
        for qid,p,pl in c.execute('select question_id,prompt,payload from fact_question where prompt=?',(f'Which country {other} {n} play for?',)).fetchall():
            c.execute('update fact_question set prompt=?,payload=?,checked_on=? where question_id=?',(p.replace(f' {other} ',f' {want} ',1),pl.replace(f'Which country {other} ',f'Which country {want} ',1),today,qid)); changed.append((qid,n,want))
    c.commit(); json.dump(st,open(P,'w'),ensure_ascii=False,indent=1)
    print(len(R),'checked; changed:',len(changed),changed)
