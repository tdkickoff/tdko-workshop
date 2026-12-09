"""Shirt-number puzzles (owner's idea, 9 Dec 2026): 5 Offside (one club's No. 7/8/9/10/11) + 6 Fast Break.
English clubs only fixed squad numbers from 1993-94, so every Offside list counts from then ("Premier League era").
The odd one out never wore that number at that club: each list's source is a complete list of its wearers, and the odd
one's own number is sourced too. Load with load_numbers.py after sign-off."""

SH = lambda m, u: ('Stats Hub: ' + m, u)
PF7 = ('Planet Football: every Man Utd No.7 in the Premier League (5 Jul 2023)', 'https://www.planetfootball.com/quick-reads/ranking-every-player-to-wear-no-7-for-man-utd-in-the-premier-league')
SI10MU = ('SI: History of Man Utd No.10 shirt', 'https://www.si.com/soccer/history-of-man-utd-no-10-shirt-matheus-cunha-joins-illustrious-list')
PF8 = ('Planet Football: every Arsenal No.8 in the Premier League (12 Apr 2023)', 'https://www.planetfootball.com/quick-reads/a-ranking-of-every-arsenal-number-eight-in-the-pl-from-worst-to-best')
PF9 = ('Planet Football: every Newcastle No.9 in the Premier League (30 Jan 2023)', 'https://www.planetfootball.com/quick-reads/ranking-every-player-to-wear-no-9-for-newcastle-in-the-premier-league')
SI10 = ('SI: Arsenal No.10 shirt history, complete lineage (21 Aug 2025)', 'https://www.si.com/soccer/arsenal-no-10-shirt-history')
TIA11 = ('This Is Anfield: every Liverpool No.11 in the Premier League', 'https://www.thisisanfield.com/?p=188575')
LFC7 = ("Liverpool FC: Liverpool's No.7s through the years", 'https://liverpoolfc.com/news/cally-kenny-and-now-diaz-liverpools-no7s-through-years')
SH_TOT = SH('Tottenham v Arsenal, 6 Dec 2026 line-ups (Ødegaard 8, Eze 10, Rice 41)', 'https://www.statshub.com/fixture/tottenham-hotspur-vs-arsenal-mvxrr6/582733')
SH_NEW = SH('Newcastle v Chelsea, 11 May 2025 line-ups (Isak 14)', 'https://www.statshub.com/fixture/newcastle-united-vs-chelsea-mebxp4/8713')
SH_LIV = SH('Liverpool v Arsenal, 11 May 2025 line-ups (Salah 11)', 'https://www.statshub.com/fixture/liverpool-vs-arsenal-mebuk2/8708')
HENRY = ('90min: Henry\'s No.12 on his 2012 return, as No.14 was taken (24 Oct 2024)', 'https://www.90min.com/thierry-henry-mind-blowing-number-12-shirt-coincidence-arsenal')
FOWLER = ('LFC History: Robbie Fowler (No.23, then No.9 from 1996-97)', 'https://www.lfchistory.net/Players/Player/Profile/301')

OFFSIDE = [
  dict(no=7, club='Manchester United', head="Wore Manchester United's No. 7", diff='H',
       eight=['Eric Cantona', 'David Beckham', 'Cristiano Ronaldo', 'Michael Owen', 'Antonio Valencia', 'Ángel Di María', 'Alexis Sánchez', 'Edinson Cavani'],
       odd='Wayne Rooney', odd_fact='{odd} wore 8, then 10.', src=[PF7, SI10MU]),
  dict(no=8, club='Arsenal', head="Wore Arsenal's No. 8", diff='H',
       eight=['Ian Wright', 'Freddie Ljungberg', 'Lassana Diarra', 'Samir Nasri', 'Mikel Arteta', 'Aaron Ramsey', 'Dani Ceballos', 'Martin Ødegaard'],
       odd='Declan Rice', odd_fact='{odd} wears 41.', src=[PF8, SH_TOT]),
  dict(no=9, club='Newcastle United', head="Wore Newcastle's No. 9", diff='H',
       eight=['Andy Cole', 'Les Ferdinand', 'Alan Shearer', 'Obafemi Martins', 'Andy Carroll', 'Papiss Cissé', 'Salomón Rondón', 'Callum Wilson'],
       odd='Alexander Isak', odd_fact='{odd} wore 14.', src=[PF9, SH_NEW]),
  dict(no=10, club='Arsenal', head="Wore Arsenal's No. 10", diff='H',
       eight=['Paul Merson', 'Dennis Bergkamp', 'William Gallas', 'Robin van Persie', 'Jack Wilshere', 'Mesut Özil', 'Emile Smith Rowe', 'Eberechi Eze'],
       odd='Thierry Henry', odd_fact='{odd} wore 14, and 12 on his 2012 return.', src=[SI10, HENRY, SH_TOT]),
  dict(no=11, club='Liverpool', head="Wore Liverpool's No. 11", diff='H',
       eight=['Jamie Redknapp', 'Vladimír Šmicer', 'Robbie Fowler', 'Yossi Benayoun', 'Albert Riera', 'Maxi Rodríguez', 'Roberto Firmino', 'Mohamed Salah'],
       odd='Luis Suárez', odd_fact='{odd} wore 7.', src=[TIA11, LFC7, SH_LIV]),
]

FAST = [
  dict(q='Which shirt number did Thierry Henry wear in his first spell at Arsenal (1999–2007)?', a='14', wrong=['12', '10', '9'], d='H',
       src=[SI10, HENRY], note='Spell starts 1999, so Hard under the 2000-or-earlier rule.'),
  dict(q='Which shirt number did Thierry Henry wear on his loan return to Arsenal in 2012?', a='12', wrong=['14', '17', '30'], d='M', src=[HENRY]),
  dict(q='Which shirt number did Robbie Fowler wear when he broke into the Liverpool team in 1993?', a='23', wrong=['9', '11', '15'], d='H', src=[FOWLER]),
  dict(q='Which shirt number did Robbie Fowler wear on his return to Liverpool in 2006?', a='11', wrong=['9', '23', '17'], d='M', src=[TIA11]),
  dict(q='Which shirt number did David Beckham wear at Real Madrid?', a='23', wrong=['7', '10', '32'], d='E',
       src=[('Sky Sports: Becks to be number 23', 'https://www.skysports.com/football/news/2269592/becks-to-be-number-23')]),
  dict(q='Which shirt number did Cristiano Ronaldo wear in his first season at Real Madrid (2009–10)?', a='9', wrong=['7', '11', '17'], d='M',
       src=[('Goal: Cristiano Ronaldo takes squad number 9 at Real Madrid (6 Jul 2009)', 'https://www.goal.com/en-my/news/cristiano-ronaldo-takes-squad-number-9-at-real-madrid/blt4a73cde714557a86')]),
]

# Calendar (clash-checked 9 Dec: no shown name is a single-answer puzzle's answer that day, and the odd one out isn't an answer in any
# game the day before, of or after). Offside on weekends, all Hard, about a week apart; Fast Break every Wednesday, Hard ones in the Q20 slot.
# Fowler 2006 (FAST[3]) stays in the bank for after Thu 14 Jan.
PLAN = {'offside': {27: 8, 35: 10, 42: 11, 48: 9, 55: 7},
        'fast-break': {31: 0, 38: 4, 45: 2, 52: 1, 59: 5}}
