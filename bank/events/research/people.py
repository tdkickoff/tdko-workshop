# Research for event puzzles, fetched 2 Jan 2027 (English Wikipedia + chelseafc.com).
# Careers from the Wikipedia infobox; apps/goals = sum of the infobox senior rows
# (each sum matches the infobox's own career total).

WTB = {
 'desailly': dict(
  name='Marcel Desailly', aliases=['marcel desailly', 'desailly'],
  position='Defender', nationality='France', youth='Nantes',
  clubs=[['Nantes', 162, 5], ['Marseille', 47, 1], ['AC Milan', 137, 5],
         ['Chelsea', 158, 6], ['Al-Gharafa', 28, 6], ['Qatar SC', 7, 0]],
  caps=116, capGoals=3,
  apps=539, goals=23,  # sum of infobox rows (= infobox career total 539/23)
  honour=['UEFA Champions League winner (×2, Marseille and AC Milan)', '1993, 1994'],
  award=['FIFA 100', '2004'],
  blurb='The first player to win the Champions League with two different clubs in consecutive seasons: Marseille in 1993 and AC Milan in 1994, scoring in the second final.',
  source='https://en.wikipedia.org/wiki/Marcel_Desailly',
  quotes=['"the first ever player to win the Cup with different clubs in consecutive seasons"',
          '"again won the Cup (scoring in the final himself)"'],
 ),
 'cafu': dict(
  name='Cafu', aliases=['cafu', 'marcos evangelista de morais', 'marcos cafu'],
  position='Defender', nationality='Brazil', youth='São Paulo',
  clubs=[['São Paulo', 216, 33], ['Zaragoza', 16, 0], ['Juventude', 2, 0],
         ['Palmeiras', 41, 2], ['Roma', 163, 5], ['AC Milan', 119, 4]],
  caps=142, capGoals=5,
  apps=557, goals=44,  # sum of infobox rows (= infobox career total 557/44)
  honour=['FIFA World Cup winner (×2)', '1994, 2002'],
  award=['South American Footballer of the Year', '1994'],
  blurb='Brazil\'s most-capped men\'s player finally won the Champions League with AC Milan in 2007, beating Liverpool in a rematch of the 2005 final.',
  source='https://en.wikipedia.org/wiki/Cafu',
  quotes=['"Milan\'s successful Champions League campaign saw Cafu finally pick up a long-awaited winners\' medal, in a rematch of the 2005 final."',
          '"Cafu is the most-capped Brazilian men\'s player of all time with 142 appearances."'],
 ),
 'hughes': dict(
  name='Mark Hughes', aliases=['mark hughes', 'hughes', 'sparky'],
  position='Forward', nationality='Wales', youth='Manchester United',
  clubs=[['Manchester United', 89, 37], ['Barcelona', 28, 4], ['Bayern Munich (loan)', 18, 6],
         ['Manchester United', 256, 83], ['Chelsea', 95, 25], ['Southampton', 52, 2],
         ['Everton', 18, 1], ['Blackburn Rovers', 50, 6]],
  caps=72, capGoals=16,
  apps=606, goals=164,  # sum of infobox rows (= infobox career total 606/164)
  honour=['FA Cup winner (×4, Man Utd and Chelsea)', '1985, 1990, 1994, 1997'],
  award=["PFA Players' Player of the Year (×2)", '1989, 1991'],
  blurb='Won the FA Cup three times with Manchester United (1985, 1990, 1994) and again with Chelsea in 1997, the only player in the 20th century to win it four times.',
  source='https://en.wikipedia.org/wiki/Mark_Hughes',
  quotes=['"In winning the FA Cup, he became the only player in the 20th century to win the trophy four times."'],
 ),
}

SS = {
 'souness': dict(
  clue='Captained Liverpool to the 1984 European Cup, his third',
  source='https://en.wikipedia.org/wiki/Graeme_Souness',
  quote='"Souness was captain at Liverpool between 1982 and 1984." / "Liverpool won the 1984 final after a penalty shoot-out win over Roma" / "During his seven seasons at Anfield he won five league titles and three European Cups."',
 ),
 'salgado': dict(
  clue='Galician right-back, Champions League winner with Real Madrid in 2000 and 2002',
  source='https://en.wikipedia.org/wiki/M%C3%ADchel_Salgado',
  quote='"is a Spanish former professional footballer who played as a right-back" / "Born in As Neves, Province of Pontevedra, Galicia" / honours: "UEFA Champions League: 1999–2000, 2001–02"',
 ),
 'parlour': dict(
  clue="Opened the scoring in the 2002 FA Cup final with a 30-yard strike",
  source='https://en.wikipedia.org/wiki/Ray_Parlour',
  quote='"opened the scoring in the Gunners\' 2–0 FA Cup Final victory over Chelsea" with "a 30-yard strike"',
 ),
}

MIX = {
 'sheringham': dict(
  blurb="Came off the bench to score Manchester United's stoppage-time equaliser against Bayern Munich in the 1999 Champions League final, then flicked on for the winner.",
  hints=['Born in Highams Park, London; started out at Millwall', 'Joined Manchester United from Tottenham in 1997'],
  source='https://en.wikipedia.org/wiki/Teddy_Sheringham',
  quote='"Sheringham scored a dramatic stoppage-time equaliser against Bayern Munich" / "Ole Gunnar Solskjær scored from Sheringham\'s headed flick-on." / "In June 1997, Sheringham agreed to join Manchester United in a £3.5 million deal."',
 ),
 'milito': dict(
  blurb="Scored both goals as Inter beat Bayern Munich in the 2010 Champions League final and was named man of the match.",
  hints=['Born in Bernal, Argentina; started at Racing Club', 'Joined Inter from Genoa in 2009'],
  source='https://en.wikipedia.org/wiki/Diego_Milito',
  quote='"he scored twice to seal a victory in the Champions League Final over Bayern Munich" / "2010 UEFA Champions League Final: UEFA Man of the Match" / "On 20 May 2009, La Gazzetta dello Sport confirmed that Diego Milito was transferred to Inter Milan."',
 ),
 'dimatteo': dict(
  blurb="Scored after 43 seconds of the 1997 FA Cup final as Chelsea beat Middlesbrough 2-0, then the quickest goal in a Wembley FA Cup final.",
  hints=['Born in Schaffhausen, Switzerland, but played for Italy', 'Joined Chelsea from Lazio in 1996'],
  source='https://en.wikipedia.org/wiki/1997_FA_Cup_final',
  quote='"Chelsea took the lead just 43 seconds into the match." / "what was at the time the quickest ever goal in a Wembley FA Cup final" (also https://www.chelseafc.com/en/news/article/roberto-di-matteo-history-maker: "The ball had hit the net after just 43 seconds."; hints from https://en.wikipedia.org/wiki/Roberto_Di_Matteo: "Born in Schaffhausen, Switzerland, to Italian parents from Abruzzo." / "he chose to play for Italy")',
 ),
}
