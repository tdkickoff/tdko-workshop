"""Cup Run ideas from the owner (16 Dec 2026). Cup Run is stocked to Thu 14 Jan 2027 with no spares.
Build winners' runs from these (every round's opponent source-checked; sign-off page first).
Already in the bank on 16 Dec 2026 (year = final): FA Cup 2008, 2013, 2014, 2021, 2022, 2024, 2025;
League Cup 2013, 2025; Europa League 2017; Conference League 2023. Skip those.
Europa League before 2009-10 was the UEFA Cup: label it UEFA Cup for those years.
Spread them out: no two runs of the same competition within 2 weeks, mixed with the international ones."""

QUEUE = {
    "FA Cup":            list(range(2000, 2027)),   # fill the gaps from 2000
    "League Cup":        list(range(2000, 2027)),   # fill the gaps from 2000
    "Champions League":  list(range(2000, 2027)),
    "Europa League":     list(range(2000, 2027)),   # UEFA Cup until 2009
    "Conference League": list(range(2022, 2027)),   # since it began
}
