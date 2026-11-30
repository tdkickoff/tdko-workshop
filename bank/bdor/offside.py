def T(head, eight, odd, odd_txt, d, src, key):
    return dict(kind='text', head=head, body_eight=f"Eight {head[0].lower()+head[1:]}.", body_odd='{odd} '+odd_txt, eight=eight, odd=odd, d=d, src=src, key=key)
OFF = [
 T('Started the 2025 Champions League final for PSG', ['Gianluigi Donnarumma','Achraf Hakimi','Marquinhos','Willian Pacho','Nuno Mendes','João Neves','Vitinha','Ousmane Dembélé'],
   'Kylian Mbappé', 'had already left PSG for Real Madrid.', 'E', 'https://www.wikiwand.com/en/articles/2025_UEFA_Champions_League_Final', 'off:ucl2025-psg'),
 T('Started the Euro 2024 final for Spain', ['Dani Carvajal','Aymeric Laporte','Marc Cucurella','Rodri','Fabián Ruiz','Lamine Yamal','Dani Olmo','Nico Williams'],
   'Pedri', "didn't play in the final.", 'M', 'https://www.uefa.com/uefaeuro/history/news/028f-1b5e5c2b7b67-d5faab9be20b-1000--spain-2-1-england-late-oyarzabal-winner-earns-la-roja-reco/', 'off:euro2024-esp'),
 T('Started the 2024 Champions League final for Real Madrid', ['Thibaut Courtois','Dani Carvajal','Antonio Rüdiger','Eduardo Camavinga','Federico Valverde','Toni Kroos','Jude Bellingham','Vinícius Júnior'],
   'Luka Modrić', 'came off the bench in the 85th minute.', 'H', 'https://wikiwand.com/en/articles/2024_UEFA_Champions_League_final', 'off:ucl2024-rma'),
 T('Started the 2019 Champions League final for Liverpool', ['Alisson','Trent Alexander-Arnold','Virgil van Dijk','Jordan Henderson','Fabinho','Georginio Wijnaldum','Mohamed Salah','Sadio Mané'],
   'Luis Díaz', 'only joined Liverpool in 2022.', 'M', 'https://www.wikiwand.com/en/articles/2019_Champions_League_Final', 'off:ucl2019-liv'),
 T('Started the 2026 World Cup final for Spain', ['Pau Cubarsí','Aymeric Laporte','Marc Cucurella','Rodri','Fabián Ruiz','Lamine Yamal','Dani Olmo','Mikel Oyarzabal'],
   'Nico Williams', "didn't start the final.", 'M', 'https://www.si.com/soccer/spain-vs-argentina-confirmed-lineups-2026-world-cup-final', 'off:wc2026-esp'),
 T('Started the 2026 World Cup final for Argentina', ['Emiliano Martínez','Cristian Romero','Lisandro Martínez','Rodrigo De Paul','Enzo Fernández','Alexis Mac Allister','Lionel Messi','Julián Alvarez'],
   'Lautaro Martínez', "didn't start the final.", 'M', 'https://www.si.com/soccer/spain-vs-argentina-confirmed-lineups-2026-world-cup-final', 'off:wc2026-arg'),
]
