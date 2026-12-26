"""Squad Goals rule from the owner (16 Dec 2026): every cup winner on Cup Run must also have its
final XI on Squad Goals. Once Cup Run is up to date, cross-check the two pools and build the
missing XIs (starting XI, formation, positions and clubs at the time; source-checked; sign-off page).
Match on competition + year: Squad Goals says "European Championship" for the Euros and
"European Cup" for the old Champions League; UEFA Cup = Europa League.
Squad Goals is stocked to Thu 14 Jan 2027 with no spares, so these also stock it past 14 Jan.

Gaps on 16 Dec 2026 (33): new Cup Run winners from cup_run_queue.py add to this list."""

GAPS = [
    "AFCON 2010 Egypt", "AFCON 2012 Zambia", "AFCON 2013 Nigeria", "AFCON 2015 Ivory Coast",
    "AFCON 2017 Cameroon", "AFCON 2019 Algeria", "AFCON 2021 Senegal", "AFCON 2023 Ivory Coast",
    "Asian Cup 2015 Australia", "Asian Cup 2019 Qatar", "Asian Cup 2023 Qatar",
    "Conference League 2023 West Ham United",
    "Copa América 2001 Colombia", "Copa América 2004 Brazil", "Copa América 2007 Brazil",
    "Copa América 2011 Uruguay", "Copa América 2015 Chile", "Copa América 2016 Chile",
    "Copa América 2019 Brazil", "Copa América 2024 Argentina",
    "Europa League 2017 Manchester United",
    "Euros 1984 France", "Euros 1988 Netherlands", "Euros 1992 Denmark", "Euros 2004 Greece",
    "FA Cup 2014 Arsenal", "FA Cup 2022 Liverpool", "FA Cup 2025 Crystal Palace",
    "League Cup 2013 Swansea City",
    "World Cup 1982 Italy", "World Cup 1986 Argentina", "World Cup 1990 West Germany", "World Cup 1994 Brazil",
    # added 26 Dec 2026 from the Cup Run No. 61-67 runs:
    "Euros 1980 West Germany", "World Cup 1978 Argentina", "Conference League 2022 Roma", "League Cup 2004 Middlesbrough", "UEFA Cup 2000 Galatasaray",
]
# 26 Dec 2026: drafted for No. 61-67 (bank/nightly/squad_61_67.py, waiting for approval): Euros 1988 Netherlands, World Cup 1986 Argentina,
# Euros 1992 Denmark, FA Cup 2014 Arsenal, League Cup 2013 Swansea City, Conference League 2023 West Ham United, FA Cup 2022 Liverpool.
# Crystal Palace FA Cup 2025 is retired on Cup Run (promo), so it is low priority. Greece Euro 2004: never.

