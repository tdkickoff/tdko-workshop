"""Nightly build Wed 23 Dec 2026: Fast Break No. 61-67 (Fri 15 - Thu 21 Jan 2027).
NEW = 14 new Easy transfer questions (owner's queue: bank/queue/fast_break_queue.py, players from wtb_mixer_queue.py), status draft until approved.
PINS = which day each new question is placed on (two a day, so the Easy block has fewer 'which country' questions).
The rest of each day is picked by scheduler.py from approved bank questions (6-week reuse gap). Plan in fastbreak_61_67_plan.json."""
NEW = [
 dict(id='fast-break:2301', q="Which club did Karim Benzema join from Lyon in 2009?", a="Real Madrid", o=["Barcelona","Manchester United","Arsenal"],
      src="Sky Sports: Lyon confirm Benzema deal (2009)", url="https://www.skysports.com/football/news/5410725/lyon-confirm-benzema-deal", day=61),
 dict(id='fast-break:2302', q="Which club did Kylian Mbappé leave to join Real Madrid in 2024?", a="Paris Saint-Germain", o=["Monaco","Lyon","Marseille"],
      src="ESPN: Kylian Mbappé completes Real Madrid transfer after PSG exit (3 Jun 2024)", url="https://global.espn.com/football/story/_/id/40121124/kylian-mbappe-completes-real-madrid-transfer-psg-exit", day=61),
 dict(id='fast-break:2303', q="Which club did Robert Lewandowski leave to join Barcelona in 2022?", a="Bayern Munich", o=["Borussia Dortmund","RB Leipzig","Bayer Leverkusen"],
      src="ESPN: Robert Lewandowski completes Barcelona move from Bayern Munich (2022)", url="https://global.espn.com/football/story/_/id/37630151/robert-lewandowski-completes-barcelona-move-bayern-munich", day=62),
 dict(id='fast-break:2304', q="Which club did Mohamed Salah join from Roma in 2017?", a="Liverpool", o=["Chelsea","Arsenal","Tottenham Hotspur"],
      src="Liverpool FC: Liverpool FC complete signing of Mohamed Salah (22 Jun 2017)", url="https://www.liverpoolfc.com/news/first-team/266595-liverpool-fc-complete-signing-of-mohamed-salah", day=62),
 dict(id='fast-break:2305', q="Which club did Harry Kane leave to join Bayern Munich in 2023?", a="Tottenham Hotspur", o=["Arsenal","Chelsea","Leicester City"],
      src="ESPN: Bayern Munich sign Harry Kane from Tottenham (Aug 2023)", url="https://global.espn.com/football/story/_/id/38169371/bayern-munich-sign-harry-kane-transfer-tottenham", day=63),
 dict(id='fast-break:2306', q="Which club did Edinson Cavani join after leaving Paris Saint-Germain in 2020?", a="Manchester United", o=["Chelsea","Juventus","Atlético Madrid"],
      src="Manchester United: Edinson Cavani signs for Manchester United (Oct 2020)", url="https://www.manutd.com/en/news/detail/man-utd-confirms-the-signing-of-former-psg-striker-edinson-cavani", day=63),
 dict(id='fast-break:2307', q="Which club did Erling Haaland join from Borussia Dortmund in 2022?", a="Manchester City", o=["Real Madrid","Bayern Munich","Chelsea"],
      src="Manchester City: Erling Haaland transfer complete (13 Jun 2022)", url="https://live.mancity.com/news/mens/erling-haaland-manchester-city-transfer-complete-63790702", day=64),
 dict(id='fast-break:2308', q="Which club did Thibaut Courtois join on loan from Chelsea in 2011?", a="Atlético Madrid", o=["Real Betis","Valencia","Sevilla"],
      src="UEFA.com: Courtois loaned to Atlético after Chelsea move (2011)", url="https://www.uefa.com/uefachampionsleague/news/0252-0cd3f179f3db-0ade5e633e5b-1000--courtois-loaned-to-atletico-after-chelsea-move/", day=64),
 dict(id='fast-break:2309', q="Which club did Radamel Falcao join on loan from Monaco in 2014?", a="Manchester United", o=["Chelsea","Arsenal","Real Madrid"],
      src="Sky Sports: Radamel Falcao joins Manchester United on loan (Sep 2014)", url="https://www.skysports.com/transfer/news/11667/9452780/transfer-news-radamel-falcao-joins-manchester-united-on-loan", day=65),
 dict(id='fast-break:2310', q="Which club did Luis Suárez join from Liverpool in 2014?", a="Barcelona", o=["Real Madrid","Juventus","Atlético Madrid"],
      src="Sky Sports: Luis Suárez completes his transfer to Barcelona (Jul 2014)", url="https://www.skysports.com/football/news/11669/9383840/transfer-news-luis-suarez-completes-his-transfer-to-barcelona-to-liverpool", day=65),
 dict(id='fast-break:2311', q="Which club did Virgil van Dijk join from Southampton in January 2018?", a="Liverpool", o=["Manchester City","Chelsea","Arsenal"],
      src="Sky Sports: Virgil van Dijk seals move to Liverpool from Southampton (Jan 2018)", url="https://www.skysports.com/football/news/11669/11191413/virgil-van-dijk-seals-perfect-move-to-liverpool-from-southampton", day=66),
 dict(id='fast-break:2312', q="Which club did Antonio Rüdiger leave to join Real Madrid in 2022?", a="Chelsea", o=["Roma","Tottenham Hotspur","Borussia Dortmund"],
      src="Sky Sports: Real Madrid confirm Rüdiger signing on four-year deal (Jun 2022)", url="https://www.skysports.com/football/news/11095/12626023/real-madrid-confirm-rudiger-signing-on-four-year-deal", day=66),
 dict(id='fast-break:2313', q="Which club did Robin van Persie leave to join Manchester United in 2012?", a="Arsenal", o=["Feyenoord","Chelsea","Tottenham Hotspur"],
      src="ITV News: Robin van Persie joins Manchester United (17 Aug 2012)", url="https://itv.com/news/granada/2012-08-17/robin-van-persie-joins-manchester-united", day=67),
 dict(id='fast-break:2314', q="Which club did Rodri join from Atlético Madrid in 2019?", a="Manchester City", o=["Real Madrid","Barcelona","Manchester United"],
      src="Manchester City: Man City sign Rodri from Atlético Madrid (Jul 2019)", url="https://www.mancity.com/news/first-team/first-team-news/2019/july/man-city-sign-rodri-transfer-news-atletico-madrid", day=67),
]

# kept off this week (planner)
EXCLUDE = {'fast-break:1855': "same fact as fast-break:1856 (Nottingham Forest, 2022 play-off final), kept apart so the same fact is never asked twice in one week",
           'fast-break:1640': "duplicate of fast-break:1406 (which country has Julián Álvarez played for); 1406 can be used",
           'fast-break:1090': "Mohamed Salah already appears twice this week (No. 62 and No. 65)"}

# reused bank questions that had no source stored: checked 23 Dec 2026, stored with the week when it's loaded
SRC_EXTRA = {
 'fast-break:66': ("Wikipedia: Brentford F.C. (nickname 'The Bees')", "https://en.wikipedia.org/wiki/Brentford_F.C."),
 'fast-break:13': ("Everton FC: The story of the Blues, why 'the Toffees'", "https://Evertonfc.com/news/2736475/the-story-of-the-blues-why-the-toffees"),
 'fast-break:105': ("ESPN: Argentina cement place in history with Copa América triumph (14 Jul 2024)", "https://global.espn.com/football/story/_/id/40565900/argentina-cements-place-history-copa-america-triumph"),
 'fast-break:84': ("Wikipedia: Hat-trick", "https://en.wikipedia.org/wiki/Hat-trick"),
 'fast-break:99': ("UEFA.com: England 2-1 Germany (aet), Women's EURO 2022 final at Wembley", "https://www.uefa.com/womenseuro/news/0277-15c1d9745f40-baafd6e58b36-1000--england-2-1-germany-aet-kelly-gives-lionesses-wembley-fin/"),
 'fast-break:35': ("Wikipedia: 2006 FIFA World Cup final (Italy beat France on penalties)", "https://en.wikipedia.org/wiki/2006_FIFA_World_Cup_final"),
 'fast-break:623': ("UEFA.com: 2017 UEFA Champions League final, Cardiff (National Stadium of Wales / Millennium Stadium)", "https://uefa.com/uefachampionsleague/news/0253-0d0438575b75-691a9948b51b-1000--2017-uefa-champions-league-final-cardiff"),
}
