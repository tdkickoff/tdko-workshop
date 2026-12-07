"""Extra starting XIs from Stats Hub getLineups (who played), used only as Link Up evidence (not Squad Goals puzzles).
Nationalities of club players are editor knowledge (flagged on the sign-off page)."""
SH='https://www.statshub.com/fixture/'
EXTRA=[
 dict(id='sh:liv22',team='Liverpool',type='club',comp='Champions League final',year=2022,url=SH+'liverpool-vs-real-madrid-mp9uxg/172492',players=[
  ('Alisson','Goalkeeper','Brazil'),('Trent Alexander-Arnold','Defender','England'),('Ibrahima Konaté','Defender','France'),('Virgil van Dijk','Defender','Netherlands'),('Andrew Robertson','Defender','Scotland'),
  ('Fabinho','Midfielder','Brazil'),('Jordan Henderson','Midfielder','England'),('Thiago','Midfielder','Spain'),('Mohamed Salah','Forward','Egypt'),('Sadio Mané','Forward','Senegal'),('Luis Díaz','Forward','Colombia')]),
 dict(id='sh:int23',team='Inter Milan',type='club',comp='Champions League final',year=2023,url=SH+'manchester-city-vs-inter-mp43hq/159845',players=[
  ('André Onana','Goalkeeper','Cameroon'),('Matteo Darmian','Defender','Italy'),('Francesco Acerbi','Defender','Italy'),('Alessandro Bastoni','Defender','Italy'),('Denzel Dumfries','Defender','Netherlands'),
  ('Nicolò Barella','Midfielder','Italy'),('Marcelo Brozović','Midfielder','Croatia'),('Hakan Çalhanoğlu','Midfielder','Turkey'),('Federico Dimarco','Defender','Italy'),('Edin Džeko','Forward','Bosnia and Herzegovina'),('Lautaro Martínez','Forward','Argentina')]),
 dict(id='sh:bvb24',team='Borussia Dortmund',type='club',comp='Champions League final',year=2024,url=SH+'borussia-dortmund-vs-real-madrid-m6td1a/7364',players=[
  ('Gregor Kobel','Goalkeeper','Switzerland'),('Julian Ryerson','Defender','Norway'),('Mats Hummels','Defender','Germany'),('Nico Schlotterbeck','Defender','Germany'),('Ian Maatsen','Defender','Netherlands'),
  ('Emre Can','Midfielder','Germany'),('Marcel Sabitzer','Midfielder','Austria'),('Julian Brandt','Midfielder','Germany'),('Jadon Sancho','Forward','England'),('Karim Adeyemi','Forward','Germany'),('Niclas Füllkrug','Forward','Germany')]),
 dict(id='sh:eng24',team='England',type='intl',comp='European Championship final',year=2024,url=SH+'spain-vs-england-mbh8cw/5918',players=[(n,p,'England') for n,p in [
  ('Jordan Pickford','Goalkeeper'),('Kyle Walker','Defender'),('John Stones','Defender'),('Marc Guéhi','Defender'),('Luke Shaw','Defender'),('Declan Rice','Midfielder'),('Kobbie Mainoo','Midfielder'),
  ('Bukayo Saka','Forward'),('Phil Foden','Midfielder'),('Jude Bellingham','Midfielder'),('Harry Kane','Forward')]]),
 dict(id='sh:eng20',team='England',type='intl',comp='European Championship final',year=2020,url=SH+'italy-vs-england-mpdfh3/177782',players=[(n,p,'England') for n,p in [
  ('Jordan Pickford','Goalkeeper'),('Kyle Walker','Defender'),('John Stones','Defender'),('Harry Maguire','Defender'),('Kieran Trippier','Defender'),('Luke Shaw','Defender'),('Declan Rice','Midfielder'),
  ('Kalvin Phillips','Midfielder'),('Mason Mount','Midfielder'),('Raheem Sterling','Forward'),('Harry Kane','Forward')]]),
 dict(id='sh:fra22',team='France',type='intl',comp='World Cup final',year=2022,url=SH+'argentina-vs-france-mozkx6/150111',players=[(n,p,'France') for n,p in [
  ('Hugo Lloris','Goalkeeper'),('Jules Koundé','Defender'),('Raphaël Varane','Defender'),('Dayot Upamecano','Defender'),('Theo Hernández','Defender'),('Aurélien Tchouaméni','Midfielder'),('Adrien Rabiot','Midfielder'),
  ('Ousmane Dembélé','Forward'),('Antoine Griezmann','Forward'),('Kylian Mbappé','Forward'),('Olivier Giroud','Forward')]]),
 dict(id='sh:cro18',team='Croatia',type='intl',comp='World Cup final',year=2018,url=SH+'france-vs-croatia-mp2rzp/155067',players=[(n,p,'Croatia') for n,p in [
  ('Danijel Subašić','Goalkeeper'),('Šime Vrsaljko','Defender'),('Dejan Lovren','Defender'),('Domagoj Vida','Defender'),('Ivan Strinić','Defender'),('Marcelo Brozović','Midfielder'),('Ivan Rakitić','Midfielder'),
  ('Luka Modrić','Midfielder'),('Ante Rebić','Forward'),('Ivan Perišić','Forward'),('Mario Mandžukić','Forward')]]),
]
