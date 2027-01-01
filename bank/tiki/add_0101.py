"""1 Jan 2027 (owner: fill the thin Tiki-Taka-Toe squares in the 2-14 Jan grids, e.g. Arsenal x Brazil 3).
Adds 97 full senior careers (loans included, B/reserve teams left out) from each player's English Wikipedia infobox
to added.json; 30 of them were already in the pool with part careers (clubs from honours lists only). Club names in
the game's spelling; West Germany counted as Germany, as elsewhere in the list. Data gathered 1 Jan 2027 in
add_0101.json (same folder). Run once after sign-off, then build_players.py."""
import json, datetime, os
D = os.path.dirname(os.path.abspath(__file__))
NEW = json.load(open(D + '/add_0101.json'))
A = json.load(open(D + '/added.json')); today = datetime.date.today().isoformat()
for n, v in NEW.items():
    A[n] = {'nat': v['nat'], 'clubs': v['clubs'], 'src': v['src'], 'checked': today}
json.dump(A, open(D + '/added.json', 'w'), ensure_ascii=False, indent=1); print(len(NEW), 'players written; added.json now', len(A) - 1)
