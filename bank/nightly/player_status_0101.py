"""Player-country wording check, nightly build Fri 1 Jan 2027: next 30 players (none on the calendar; next 30 alphabetically
after the midday run). Active = current club and a match since Nov 2026 on Stats Hub. Held back (status unclear):
Juan Mata, Jérôme Boateng, Karim Benzema, Kasper Schmeichel (Stats Hub: 'No team') and Khvicha Kvaratskhelia (PSG, no match
since 20 Oct 2026). Julián Alvarez is in the bank under two spellings (one player). Long-retired players: their Wikipedia page."""
import json,sqlite3,datetime
P='/home/claude/bank/queue/player_status.json'
W='https://en.wikipedia.org/wiki/'
S='https://www.statshub.com/player/'
R={
 'Jordan Henderson':('active',S+'jordan-henderson/1043'),
 'Jordan Pickford':('active',S+'jordan-pickford/4129'),
 'Josef Masopust':('retired',W+'Josef_Masopust'),
 'Joshua Kimmich':('active',S+'joshua-kimmich/7255'),
 'Josip Iličić':('active',S+'josip-ilicic/976'),
 'José María Giménez':('active',S+'jose-maria-gimenez/8335'),
 'João Cancelo':('active',S+'joao-cancelo/4169'),
 'João Félix':('active',S+'joao-felix/17848'),
 'Joško Gvardiol':('active',S+'josko-gvardiol/28660'),
 'Jules Koundé':('active',S+'jules-kounde/15279'),
 'Julián Alvarez':('active',S+'julian-alvarez/27297'),
 'Julián Álvarez':('active',S+'julian-alvarez/27297'),
 'Juninho Paulista':('retired',W+'Juninho_Paulista'),
 'Jérémy Doku':('active',S+'jeremy-doku/26194'),
 'Kalidou Koulibaly':('active',S+'kalidou-koulibaly/3609'),
 'Kerem Aktürkoğlu':('active',S+'kerem-akturkoglu/22946'),
 'Kevin Phillips':('retired',W+'Kevin_Phillips_(footballer)'),
 'Kieran Tierney':('active',S+'kieran-tierney/9727'),
 'Kléberson':('retired',W+'Kl%C3%A9berson'),
 'Konrad Laimer':('active',S+'konrad-laimer/9324'),
 'Laurent Blanc':('retired',W+'Laurent_Blanc'),
 'Lautaro Martínez':('active',S+'lautaro-martinez/14884'),
 'Leandro Paredes':('active',S+'leandro-paredes/7169'),
 'Leandro Trossard':('active',S+'leandro-trossard/3931'),
 'Lee Kang-in':('active',S+'kang-in-lee/24047'),
 'Leon Goretzka':('active',S+'leon-goretzka/5700'),
 'Leroy Sané':('active',S+'leroy-sane/7803'),
 'Lev Yashin':('retired',W+'Lev_Yashin'),
 'Lilian Thuram':('retired',W+'Lilian_Thuram'),
 'Lothar Matthäus':('retired',W+'Lothar_Matth%C3%A4us'),
 'Luca Toni':('retired',W+'Luca_Toni'),
}
assert len(R)==31
today=datetime.date.today().isoformat()
st=json.load(open(P)); c=sqlite3.connect('/home/claude/db/tdko.db'); changed=[]
for n,(s,src) in R.items():
    st[n]={'status':s,'source':src,'checked':today}
    want='does' if s=='active' else 'did'; other='did' if want=='does' else 'does'
    for qid,p,pl in c.execute('select question_id,prompt,payload from fact_question where prompt=?',(f'Which country {other} {n} play for?',)).fetchall():
        c.execute('update fact_question set prompt=?,payload=?,checked_on=? where question_id=?',(p.replace(f' {other} ',f' {want} ',1),pl.replace(f'Which country {other} ',f'Which country {want} ',1),today,qid)); changed.append((qid,n,want))
c.commit(); json.dump(st,open(P,'w'),ensure_ascii=False,indent=1)
print(len(R),'checked; changed:',len(changed),changed)
