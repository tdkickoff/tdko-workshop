"""Counter Attack 'Guess the player': 34 retired players, club spells in order from each player's Wikipedia infobox
(Senior career; checked 11 Dec 2026). Loans are left out unless the player had fewer than five permanent spells; a return
to a club is a new spell. Nationality from the infobox or FIFA 100 page grouping; honours from the Tiki-Taka-Toe
honours lists (Ballon d'Or, World Cup, Champions League winners), already sourced. Answer: first letter of the surname
(both letters count where the player is known by two names)."""
W = 'https://en.wikipedia.org/wiki/'
PLAYERS = [
 # name, letters, clue, spells (club, loan?), source page
 ("Hernán Crespo", "C", "Argentine striker", ["River Plate","Parma","Lazio","Inter","Chelsea","Inter","Genoa","Parma"], "Hern%C3%A1n_Crespo"),
 ("Claude Makélélé", "M", "French defensive midfielder, Champions League winner", ["Nantes","Marseille","Celta Vigo","Real Madrid","Chelsea","Paris Saint-Germain"], "Claude_Mak%C3%A9l%C3%A9l%C3%A9"),
 ("Ruud Gullit", "G", "Dutch midfielder, Ballon d'Or winner", ["Haarlem","Feyenoord","PSV","AC Milan","Sampdoria","Chelsea"], "Ruud_Gullit"),
 ("Javier Mascherano", "M", "Argentine midfielder and centre-back, Champions League winner", ["River Plate","Corinthians","West Ham United","Liverpool","Barcelona","Hebei China Fortune","Estudiantes"], "Javier_Mascherano"),
 ("Lukas Podolski", "P", "German forward, World Cup winner", ["1. FC Köln","Bayern Munich","1. FC Köln","Arsenal","Galatasaray","Vissel Kobe","Antalyaspor","Górnik Zabrze"], "Lukas_Podolski"),
 ("Gabriel Batistuta", "B", "Argentine striker", ["Newell's Old Boys","River Plate","Boca Juniors","Fiorentina","Roma","Al-Arabi"], "Gabriel_Batistuta"),
 ("Javier Saviola", "S", "Argentine forward", ["River Plate","Barcelona","Real Madrid","Benfica","Málaga","Olympiacos","Verona","River Plate"], "Javier_Saviola"),
 ("Davor Šuker", "S", "Croatian striker, Champions League winner", ["Osijek","Dinamo Zagreb","Sevilla","Real Madrid","Arsenal","West Ham United","1860 Munich"], "Davor_%C5%A0uker"),
 ("Michael Laudrup", "L", "Danish attacking midfielder, European Cup winner", ["KB","Brøndby","Lazio","Juventus","Barcelona","Real Madrid","Vissel Kobe","Ajax"], "Michael_Laudrup"),
 ("Peter Schmeichel", "S", "Danish goalkeeper, Champions League winner", ["Gladsaxe-Hero","Hvidovre","Brøndby","Manchester United","Sporting CP","Aston Villa","Manchester City"], "Peter_Schmeichel"),
 ("Eric Cantona", "C", "French forward", ["Auxerre","Marseille","Nîmes","Leeds United","Manchester United"], "Eric_Cantona"),
 ("Marcel Desailly", "D", "French centre-back, World Cup winner", ["Nantes","Marseille","AC Milan","Chelsea","Al-Gharafa","Qatar SC"], "Marcel_Desailly"),
 ("David Beckham", "B", "English midfielder, Champions League winner", ["Manchester United",("Preston North End",1),"Real Madrid","LA Galaxy",("AC Milan",1),"Paris Saint-Germain"], "David_Beckham"),
 ("David Trezeguet", "T", "French striker, World Cup winner", ["Platense","Monaco","Juventus","Hércules","Baniyas","River Plate","Newell's Old Boys","Pune City"], "David_Trezeguet"),
 ("Jürgen Klinsmann", "K", "German striker, World Cup winner", ["Stuttgarter Kickers","VfB Stuttgart","Inter","Monaco","Tottenham Hotspur","Bayern Munich","Sampdoria","Orange County Blue Star"], "J%C3%BCrgen_Klinsmann"),
 ("Michael Ballack", "B", "German midfielder", ["Chemnitzer FC","1. FC Kaiserslautern","Bayer Leverkusen","Bayern Munich","Chelsea","Bayer Leverkusen"], "Michael_Ballack"),
 ("Roberto Baggio", "B", "Italian forward, Ballon d'Or winner", ["Vicenza","Fiorentina","Juventus","AC Milan","Bologna","Inter","Brescia"], "Roberto_Baggio"),
 ("Patrick Kluivert", "K", "Dutch striker, Champions League winner", ["Ajax","AC Milan","Barcelona","Newcastle United","Valencia","PSV","Lille"], "Patrick_Kluivert"),
 ("Edgar Davids", "D", "Dutch midfielder, Champions League winner", ["Ajax","AC Milan","Juventus","Inter","Tottenham Hotspur","Ajax","Crystal Palace","Barnet"], "Edgar_Davids"),
 ("Clarence Seedorf", "S", "Dutch midfielder who won the Champions League with three clubs", ["Ajax","Sampdoria","Real Madrid","Inter","AC Milan","Botafogo"], "Clarence_Seedorf"),
 ("Jay-Jay Okocha", "O", "Nigerian attacking midfielder", ["Borussia Neunkirchen","Eintracht Frankfurt","Fenerbahçe","Paris Saint-Germain","Bolton Wanderers","Qatar SC","Hull City","Durgapur Vox Champions"], "Jay-Jay_Okocha"),
 ("Luís Figo", "F", "Portuguese winger, Ballon d'Or winner", ["Sporting CP","Barcelona","Real Madrid","Inter"], "Lu%C3%ADs_Figo"),
 ("Gheorghe Hagi", "H", "Romanian attacking midfielder", ["FC Constanța","Sportul Studențesc","Steaua București","Real Madrid","Brescia","Barcelona","Galatasaray"], "Gheorghe_Hagi"),
 ("Andriy Shevchenko", "S", "Ukrainian striker, Ballon d'Or winner", ["Dynamo Kyiv","AC Milan","Chelsea",("AC Milan",1),"Dynamo Kyiv"], "Andriy_Shevchenko"),
 ("Iván Zamorano", "Z", "Chilean striker", ["Cobresal","St. Gallen","Sevilla","Real Madrid","Inter","América","Colo-Colo"], "Iv%C3%A1n_Zamorano"),
 ("Enzo Francescoli", "F", "Uruguayan attacking midfielder", ["Wanderers","River Plate","RC Paris","Marseille","Cagliari","Torino","River Plate"], "Enzo_Francescoli"),
 ("Gary Lineker", "L", "English striker", ["Leicester City","Everton","Barcelona","Tottenham Hotspur","Nagoya Grampus"], "Gary_Lineker"),
 ("Kevin Keegan", "K", "English forward, Ballon d'Or winner", ["Scunthorpe United","Liverpool","Hamburger SV","Southampton","Newcastle United","Blacktown City"], "Kevin_Keegan"),
 ("Michael Owen", "O", "English striker, Ballon d'Or winner", ["Liverpool","Real Madrid","Newcastle United","Manchester United","Stoke City"], "Michael_Owen"),
 ("Patrick Vieira", "V", "French midfielder, World Cup winner", ["Cannes","AC Milan","Arsenal","Juventus","Inter","Manchester City"], "Patrick_Vieira"),
 ("Rui Costa", "C|R", "Portuguese attacking midfielder, Champions League winner", ["Benfica",("Fafe",1),"Fiorentina","AC Milan","Benfica"], "Rui_Costa"),
 ("Fernando Torres", "T", "Spanish striker, World Cup winner", ["Atlético Madrid","Liverpool","Chelsea","AC Milan","Atlético Madrid","Sagan Tosu"], "Fernando_Torres"),
 ("Arjen Robben", "R", "Dutch winger, Champions League winner", ["Groningen","PSV","Chelsea","Real Madrid","Bayern Munich","Groningen"], "Arjen_Robben"),
 ("Xabi Alonso", "A|X", "Spanish midfielder, World Cup winner", ["Real Sociedad",("Eibar",1),"Liverpool","Real Madrid","Bayern Munich"], "Xabi_Alonso"),
]

# Parked by the owner on 14 Dec 2026 (shown too often on the site, or too old and hard): not used before 15 Jan 2027; careers.py swapped in
# Lallana, Mertens, Barry, Hummels and Vertonghen (apps_raw.py) on their days.
PARKED = ['Fernando Torres', 'Ruud Gullit', 'Gheorghe Hagi', 'Jürgen Klinsmann', 'Enzo Francescoli']
