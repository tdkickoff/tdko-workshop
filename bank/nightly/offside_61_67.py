"""Offside No. 61-67 (Fri 15 - Thu 21 Jan 2027), nightly build Thu 31 Dec 2026.
4 approved, never-played reserves (re-sourced tonight) + 3 new. Order: tougher at the weekend, easier Mon/Tue, Chelsea on Tue not Mon (Gerrard starts Link Up Play on Mon 18 Jan),
no two final-XI puzzles on consecutive days, no World Cup theme next to No. 60 (France 2022 final)."""
W='https://en.wikipedia.org/wiki/'
def T(head,eight,odd,body_odd): return dict(kind='text',head=head,body_eight=f"Eight {head[0].lower()+head[1:]}.",body_odd=body_odd,eight=eight,odd=odd)
WEEK=[
 dict(no=61,d='h',qid=2159,src='Wikipedia: Italy national football team records and statistics (most capped, as of 2 Oct 2026; Del Piero 91)',url=W+'Italy_national_football_team_records_and_statistics',
      note='Reserve (approved, never played).'),
 dict(no=62,d='h',qid=2954,src='Stats Hub: Borussia Dortmund v Real Madrid, 1 Jun 2024, Dortmund line-up (Reus on 72\' for Adeyemi)',url='https://www.statshub.com/fixture/borussia-dortmund-vs-real-madrid-m6td1a/7364',
      note='Reserve (approved, never played).'),
 dict(no=63,d='h',new=T('Scored in a World Cup final',
      ['Pelé','Geoff Hurst','Gerd Müller','Mario Kempes','Zinedine Zidane','Ronaldo','Andrés Iniesta','Lionel Messi'],
      'Diego Maradona',"{odd} never scored in a final (1986, 1990)."),
      src='Wikipedia: List of FIFA World Cup final goalscorers (1986: Brown, Valdano, Burruchaga, Rummenigge, Völler; 1990: Brehme)',url=W+'List_of_FIFA_World_Cup_final_goalscorers',
      note='New. Pelé 1958 & 1970, Hurst 1966, Müller 1974, Kempes 1978, Zidane 1998 & 2006, Ronaldo 2002, Iniesta 2010, Messi 2022.'),
 dict(no=65,d='e',new=T('Made 100 or more appearances for Chelsea',
      ['Frank Lampard','John Terry','Didier Drogba','Gianfranco Zola','Eden Hazard','Petr Čech','Ashley Cole','Juan Mata'],
      'Steven Gerrard',"{odd} turned Chelsea down and never played for them."),
      src='Wikipedia: List of Chelsea F.C. players (100+ appearances) + Steven Gerrard (clubs: Liverpool, LA Galaxy; turned down Chelsea 2005)',url=W+'List_of_Chelsea_F.C._players',
      url2=W+'Steven_Gerrard',
      note='New. Apps: Terry 717, Lampard 648, Čech 494, Drogba 381, Hazard 352, Cole 338, Zola 312, Mata 135.'),
 dict(no=64,d='m',qid=2738,src='Wikipedia: 2019 UEFA Champions League final, line-ups (Alisson; Alexander-Arnold, Matip, Van Dijk, Robertson; Henderson, Fabinho, Wijnaldum; Salah, Firmino, Mané)',url='https://www.wikiwand.com/en/articles/2019_Champions_League_Final',
      body_odd="{odd} didn't start the final.",
      note="Reserve (approved, never played). Odd-one note changed from 'only joined Liverpool in 2022' to 'didn't start the final' (what the source shows)."),
 dict(no=66,d='m',new=T('Scored 100 or more Premier League goals',
      ['Wayne Rooney','Sergio Agüero','Frank Lampard','Jermain Defoe','Robin van Persie','Steven Gerrard','Peter Crouch','Didier Drogba'],
      'Fernando Torres',"{odd} never reached 100."),
      src='Wikipedia: List of footballers with 100 or more Premier League goals (as of 26 Dec 2026)',url=W+'List_of_footballers_with_100_or_more_Premier_League_goals',
      note='New. Rooney 208, Agüero 184, Lampard 177, Defoe 162, Van Persie 144, Gerrard 120, Crouch 108, Drogba 104; Torres not on the list. All retired, nothing live.'),
 dict(no=67,d='m',qid=2955,src='Wikipedia: List of goalkeepers with 100 or more Premier League clean sheets (Čech 202, James 169, Schwarzer 152, Seaman 141, Martyn 137, Reina 136, Van der Sar 132, Schmeichel 128; Lehmann not listed)',url=W+'List_of_goalkeepers_with_100_or_more_Premier_League_clean_sheets',
      note='Reserve (approved, never played). All eight retired, nothing live.'),
]
