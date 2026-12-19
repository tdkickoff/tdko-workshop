"""Link Up Play (owner, 16 Dec 2026): no gap list from the owner. Build as many as are safe,
every link source-checked (each pair genuinely played together for the same club or country).
Benchmark for a good puzzle, the owner's favourites so far:
    Erling Haaland -> Bukayo Saka, Edgar Davids -> Michael Ballack, Frank Rijkaard -> Gianfranco Zola,
    Paolo Maldini -> Sadio Mané, Marcel Desailly -> Cafu, Casemiro -> Jordan Pickford.
What they share: two well-known players from different eras, leagues or countries, with no
obvious single link, joined by a short chain of famous team-mates. Avoid same-club or
same-generation pairs that are too easy, and obscure links nobody would know.

THE METHOD (owner, 17 Dec 2026): five players, three of them "base" players and two "forgotten" links.
    Base 1 (start)  ->  forgotten link  ->  Base 2 (middle)  ->  forgotten link  ->  Base 3 (end)
  * Base players: big, well-known names, picked on the benchmark rules above.
  * Forgotten links: players people forget, who joined the two base players by a short time together
    (roughly one season, or a short loan or international spell). Not so short (a handful of games) that
    the link is unguessable.
  * Teaching moment: the game should remind or teach people links they forgot, because football moves so fast.
    Example: Salah's spells at Chelsea, Fiorentina, Roma and Liverpool link him to Eden Hazard, Micah Richards
    (Fiorentina) and Ragnar Klavan (Liverpool) alike.
  * Keep some easier puzzles in the mix for replay value, but most should hit this sweet spot.

The query idea (owner, 17 Dec): from a base player, find team-mates he played with least (bottom 10-20 by games
together, so it isn't skewed by one-off subs), then from that player the team-mates he played with most, and so on:
least -> most -> least -> most. Checked 19 Dec: StatsHub can't do this. It only keeps recent seasons (no Salah at Roma)
and returns at most 20 games a query. So use season squad lists instead (club season pages, Transfermarkt or
Wikipedia "played together"), counting overlapping seasons: one shared season = a forgotten link, several = a strong
link. Every link still source-checked.
BENCHMARK = [("Erling Haaland","Bukayo Saka"),("Edgar Davids","Michael Ballack"),
             ("Frank Rijkaard","Gianfranco Zola"),("Paolo Maldini","Sadio Mané"),
             ("Marcel Desailly","Cafu"),("Casemiro","Jordan Pickford")]
