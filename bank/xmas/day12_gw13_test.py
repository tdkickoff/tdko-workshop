# Day 12 Tiki-Taka (gameweek stats) TRAINING GROUND TEST: Premier League gameweek 13, 1–3 Dec 2026.
# Every figure from the Stats Hub connector, getMatchDetails(include players, allPlayers) for the three matches, read 6 Dec 2026:
#   https://www.statshub.com/fixture/liverpool-vs-sunderland-mvxrqw/582718      Liverpool 2-1 Sunderland
#   https://www.statshub.com/fixture/manchester-city-vs-leeds-united-mvxrqu/582715  Man City 2-0 Leeds
#   https://www.statshub.com/fixture/chelsea-vs-crystal-palace-mvxrqw/582717   Chelsea 2-1 Crystal Palace
# Everyone who played in those three games is in the pool (opponents too, so a wrong but real name costs a life). ga = goals + assists, xg, tk = tackles, sot = shots on target.
GW={"label":"Gameweek 13","dates":"1–3 December 2026",
 "rows":[["club","Liverpool"],["club","Man City"],["club","Chelsea"]],
 "cols":[["stat","ga",1,"Scored or assisted"],["stat","xg",0.3,"0.3+ xG"],["stat","tk",2,"2+ tackles"]],
 "players":[
  # Liverpool
  ("Florian Wirtz","Liverpool",1,.23,1,2),("Virgil van Dijk","Liverpool",0,.07,0,1),("Rio Ngumoha","Liverpool",0,0,0,0),("Miloš Kerkez","Liverpool",0,0,1,0),
  ("Jérémy Jacquet","Liverpool",0,.3,1,1),("Bradley Barcola","Liverpool",1,.64,1,1),("Dominik Szoboszlai","Liverpool",0,.19,1,1),("Víctor Muñoz","Liverpool",1,.29,0,0),
  ("Kostas Tsimikas","Liverpool",0,0,1,0),("Trey Nyoni","Liverpool",0,.11,2,0),("Jeremie Frimpong","Liverpool",0,0,0,0),("Ronald Araújo","Liverpool",0,.07,2,0),
  ("Alexis Mac Allister","Liverpool",0,.11,1,0),("Lewis Koumas","Liverpool",0,.1,0,1),("Alexander Isak","Liverpool",0,.6,0,0),("Alisson","Liverpool",0,0,0,0),
  # Sunderland
  ("Nordi Mukiele","Sunderland",0,.04,7,0),("Jules Ahoka","Sunderland",0,.01,1,1),("Reinildo Mandava","Sunderland",0,0,4,0),("Wilson Isidor","Sunderland",1,.47,1,1),
  ("Chris Rigg","Sunderland",0,.08,2,0),("Nilson Angulo","Sunderland",0,0,0,0),("Kevin Danso","Sunderland",0,0,0,0),("Chemsdine Talbi","Sunderland",0,.02,1,0),
  ("Luke O'Nien","Sunderland",0,0,2,0),("Noah Sadiki","Sunderland",0,.1,2,0),("Dayann Methalie","Sunderland",0,0,0,0),("Trai Hume","Sunderland",1,0,1,0),("Robin Roefs","Sunderland",0,0,0,0),
  # Man City
  ("Marc Guéhi","Man City",0,0,4,0),("Jérémy Doku","Man City",1,.06,1,0),("Erling Haaland","Man City",1,.57,0,1),("Abdukodir Khusanov","Man City",0,.07,2,0),
  ("Enzo Fernández","Man City",1,.11,0,1),("Iliman Ndiaye","Man City",1,.09,0,1),("Joško Gvardiol","Man City",0,0,0,0),("Ayyoub Bouaddi","Man City",0,.03,0,0),
  ("Elliot Anderson","Man City",0,.05,0,0),("Gianluigi Donnarumma","Man City",0,0,0,0),("Matheus Nunes","Man City",0,0,4,0),("Antoine Semenyo","Man City",0,.05,0,0),
  ("Mateo Kovačić","Man City",0,0,0,0),("Allan","Man City",0,0,1,0),("Nico O'Reilly","Man City",0,0,0,0),
  # Leeds
  ("Anton Stach","Leeds",0,.04,3,0),("Daniel James","Leeds",0,.06,4,0),("Ao Tanaka","Leeds",0,0,4,0),("Brenden Aaronson","Leeds",0,0,2,0),("Melvin Bard","Leeds",0,0,4,0),
  ("Tarik Muharemović","Leeds",0,.13,2,0),("Ethan Ampadu","Leeds",0,.04,2,0),("Lukas Nmecha","Leeds",0,0,1,0),("Joe Rodon","Leeds",0,.07,4,1),("James Justin","Leeds",0,.14,1,0),
  ("Sean Longstaff","Leeds",0,0,1,0),("Noah Okafor","Leeds",0,.02,0,0),("Harry Wilson","Leeds",0,0,0,0),("Dominic Calvert-Lewin","Leeds",0,0,0,0),("Nico Elvedi","Leeds",0,0,1,0),("James Trafford","Leeds",0,0,0,0),
  # Chelsea
  ("Estêvão","Chelsea",1,.14,2,2),("Levi Colwill","Chelsea",1,.35,1,2),("Pedro Neto","Chelsea",0,.09,3,0),("Cole Palmer","Chelsea",0,.13,1,2),("Moisés Caicedo","Chelsea",0,.05,2,0),
  ("Josh Acheampong","Chelsea",1,.08,1,0),("Morgan Rogers","Chelsea",0,.17,1,2),("Valentín Barco","Chelsea",1,0,0,0),("Emmanuel Emegha","Chelsea",0,.67,1,2),("Pep Chavarría","Chelsea",0,0,0,0),
  ("Jordan Henderson","Chelsea",0,0,1,0),("Roméo Lavia","Chelsea",0,.03,2,0),("Danny Welbeck","Chelsea",0,.09,0,0),("Emiliano Martínez","Chelsea",0,0,0,0),("Malo Gusto","Chelsea",0,.06,0,0),
  # Crystal Palace
  ("Dean Henderson","Crystal Palace",0,0,0,0),("Yéremy Pino","Crystal Palace",0,.07,1,1),("Daichi Kamada","Crystal Palace",0,0,2,0),("Jean-Philippe Mateta","Crystal Palace",1,.71,0,1),
  ("Jefferson Lerma","Crystal Palace",0,0,1,0),("Chris Richards","Crystal Palace",0,0,1,0),("Anan Khalaili","Crystal Palace",0,0,3,0),("Tyrick Mitchell","Crystal Palace",0,0,1,0),
  ("Quinten Timber","Crystal Palace",0,0,2,0),("Jaydee Canvot","Crystal Palace",0,0,0,0),("Will Hughes","Crystal Palace",0,0,0,0),("Jørgen Strand Larsen","Crystal Palace",0,.13,0,0),
  ("Ben Chilwell","Crystal Palace",0,0,2,0),("Dwight McNeil","Crystal Palace",0,.21,0,0),("Adam Wharton","Crystal Palace",0,.11,0,0)]}
