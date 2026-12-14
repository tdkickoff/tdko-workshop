"""Question bank to a spreadsheet for gap analysis (owner, 14 Dec 2026).
One sheet per game (every approved or retired item), plus Read me and Summary (live COUNTIFS formulas).
Usage: python3 bank_xlsx.py <out.xlsx>"""
import sqlite3, json, re, sys, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = sys.argv[1] if len(sys.argv) > 1 else 'tdko-bank.xlsx'
c = sqlite3.connect('/home/claude/db/tdko.db'); c.row_factory = sqlite3.Row

GAMES = [r for r in c.execute('select * from dim_game order by menu_order')]
DIFF = {r['difficulty_id']: r['label'] for r in c.execute('select * from dim_difficulty')}
QT = {r['qtype_id']: r['label'] for r in c.execute('select * from dim_question_type')}
COMP = {r['competition_id']: r['name'] for r in c.execute('select * from dim_competition')}
SEAS = {r['season_id']: r['label'] for r in c.execute('select * from dim_season')}
SRC = {r['source_id']: (r['title'], r['url']) for r in c.execute('select * from dim_source')}
DAY = {r['date_key']: (r['day_no'], r['date']) for r in c.execute('select * from dim_date')}
SCHED = {}
for r in c.execute('select * from fact_schedule order by date_key'):
    SCHED.setdefault(r['question_id'], []).append(r['date_key'])
def names(sql, qid):
    return ', '.join(x[0] for x in c.execute(sql, (qid,)))
P_SQL = 'select p.name from bridge_question_player b join dim_player p using(player_id) where question_id=?'
C_SQL = 'select k.name from bridge_question_club b join dim_club k using(club_id) where question_id=?'
N_SQL = 'select n.name from bridge_question_nation b join dim_nation n using(nation_id) where question_id=?'
WRONG = 'select text from fact_answer where question_id=? and is_correct=0 order by seq'

# competitions / topics spotted in the wording (auto, a guide only)
TAGS = [('World Cup', r'world cup(?! qualif)'), ('Euros', r'\beuros?\b|european championship'), ('Champions League', r'champions league|european cup'),
        ('UEFA Cup / Europa League', r'uefa cup|europa league'), ('Conference League', r'conference league'), ('FA Cup', r'\bfa cup'),
        ('League Cup', r'league cup|carabao|efl cup|milk cup|coca-cola cup|worthington'), ('Premier League', r'premier league|\bpl\b'),
        ('La Liga', r'la liga|spanish league'), ('Serie A', r'serie a'), ('Bundesliga', r'bundesliga'), ('Ligue 1', r'ligue 1'),
        ('Scottish football', r'scottish|celtic|rangers|old firm'), ('MLS', r'\bmls\b'), ('AFCON', r'afcon|africa cup of nations'),
        ('Copa América', r'copa am[eé]rica'), ('Olympics', r'olympic'), ("Ballon d'Or / awards", r"ballon d'or|golden boot|golden shoe|player of the year|pfa|fwa|golden ball"),
        ('Transfers', r'transfer|signed|signing|fee|£|€'), ('Managers', r'manager|managed|coach'), ('Grounds', r'stadium|ground|home ground|played at'),
        ('Records', r'record|most |first |youngest|oldest|fastest')]
def tags(text):
    t = text.lower(); return ', '.join(n for n, rx in TAGS if re.search(rx, t))
def years(text):
    ys = sorted({int(y) for y in re.findall(r'\b(18[6-9]\d|19\d\d|20[0-2]\d)\b', text)})
    return ys
def decade(ys):
    return ('' if not ys else 'Before 1950' if ys[0] < 1950 else f"{(ys[0]//10)*10}s")

def fmt_details(slug, p, qid):
    """A short, readable view of the puzzle's own data, game by game."""
    try:
        if slug == 'fast-break': return ' | '.join(x[0] for x in c.execute(WRONG, (qid,))) or ' | '.join(o for o in p.get('options', [])[1:])
        if slug == 'counter-attack':
            o = p.get('opts'); return (('Options: ' + ' | '.join(o)) if o else '') + (f" | Card: {p['card']}" if p.get('card') and isinstance(p['card'], str) else '')
        if slug == 'offside': return f"Eight: {', '.join(p.get('eight', []))} | Link: {p.get('x','')}"
        if slug == 'tiki-taka-toe': return f"Rows: {' / '.join(p.get('rl', []))} | Columns: {' / '.join(p.get('cl', []))}"
        if slug == 'clean-sweep': return f"{len(p.get('names', []))} names, {p.get('secs','')}s | {p.get('note','')}"
        if slug == 'squad-goals': return f"{p.get('team','')} · {p.get('comp','')} {p.get('year','')} · captain {p.get('cap','')}"
        if slug == 'cup-run': return f"{p.get('comp','')} {p.get('year','')} · final {p.get('final','')} · {len(p.get('rounds', []))} rounds"
        if slug == 'whos-that-baller': return f"{p.get('position','')}, {p.get('nationality','')} · clubs: {', '.join(x[0] for x in p.get('clubs', []))}"
        if slug == 'top-four': return ' > '.join(f"{a} ({b})" for a, b in p.get('items', []))
        if slug == 'ranked-highly': return f"{p.get('theme','')} ({p.get('unit','')})"
        if slug == 'link-up-play': return ' → '.join([p.get('start', {}).get('p', [''])[0]] + [l.get('p', [''])[0] + f" [{l.get('x','')}]" for l in p.get('links', [])])
        if slug == 'in-the-mixer': return f"Phrase: {p.get('phrase','')} | {p.get('blurb','')}"
        if slug == 'shirt-swap': return f"{p.get('len','')} letters"
    except Exception: pass
    return ''
def fmt_format(slug, p, qtype):
    if slug == 'counter-attack': return p.get('label') or p.get('type') or qtype
    if slug == 'offside': return f"Link: {p.get('kind','')}"
    if slug == 'tiki-taka-toe': return 'Stats grid' if p.get('kind') == 'stat' else 'Classic grid'
    return qtype

HEAD = ['ID', 'Status', 'In use?', 'Day No.', 'Date', 'Difficulty', 'Question type', 'Format', 'Competition (bank)', 'Season (bank)',
        'Topics (auto)', 'Years mentioned', 'Decade (auto)', 'Question / puzzle', 'Answer', 'Options / details', 'Players', 'Clubs', 'Nations',
        'Live stat?', 'Source', 'Source link', 'Checked on']
WIDTH = [7, 10, 9, 8, 11, 11, 15, 16, 18, 11, 26, 12, 11, 60, 34, 60, 30, 24, 16, 9, 30, 30, 11]
F = 'Arial'
hfont = Font(name=F, bold=True, color='FFFFFF'); hfill = PatternFill('solid', fgColor='0F3D2A'); body = Font(name=F, size=10)
thin = Side(style='thin', color='D0D7D2')

wb = Workbook(); wb.remove(wb.active)
readme = wb.create_sheet('Read me'); summ = wb.create_sheet('Summary')
sheetnames = {}
for g in GAMES:
    slug, name = g['slug'], g['name']
    ws = wb.create_sheet(name[:31]); sheetnames[slug] = ws.title
    ws.append(HEAD)
    for i, w in enumerate(WIDTH, 1): ws.column_dimensions[get_column_letter(i)].width = w
    for cell in ws[1]: cell.font = hfont; cell.fill = hfill; cell.alignment = Alignment(vertical='center', wrap_text=True)
    ws.row_dimensions[1].height = 30
    rows = c.execute('select * from fact_question where game_id=? order by question_id', (g['game_id'],)).fetchall()
    for q in rows:
        try: p = json.loads(q['payload'] or '{}')
        except Exception: p = {}
        qid = q['question_id']; dk = SCHED.get(qid, [])
        dn = ', '.join(str(DAY[d][0]) for d in dk if d in DAY); dt = ', '.join(DAY[d][1] for d in dk if d in DAY)
        text = ' '.join(str(x or '') for x in (q['prompt'], q['answer'], COMP.get(q['competition_id'], ''), p.get('comp', '') if isinstance(p, dict) else ''))   # wording only, not wrong options or sources
        ys = years(f"{q['prompt']} {q['answer']} " + (str(p.get('year', '')) if isinstance(p, dict) else ''))
        src = SRC.get(q['source_id'], (None, None))
        if not src[0] and isinstance(p, dict) and isinstance(p.get('src'), list) and p['src']: src = (p['src'][0], p['src'][1] if len(p['src']) > 1 else '')
        qt = QT.get(q['qtype_id'], '')
        ws.append([qid, q['status'], 'Scheduled' if dk else 'Spare', dn, dt, DIFF.get(q['difficulty_id'], ''), qt, fmt_format(slug, p, qt),
                   COMP.get(q['competition_id'], ''), SEAS.get(q['season_id'], ''), tags(text), ', '.join(map(str, ys)), decade(ys),
                   q['prompt'], q['answer'], fmt_details(slug, p, qid), names(P_SQL, qid), names(C_SQL, qid), names(N_SQL, qid),
                   'Yes' if q['live'] else '', src[0] or '', src[1] or '', q['checked_on'] or ''])
        for cell in ws[ws.max_row]:
            if cell.value == '': cell.value = None   # truly empty, so blanks count the same everywhere
    for row in ws.iter_rows(min_row=2):
        for cell in row: cell.font = body; cell.alignment = Alignment(vertical='top', wrap_text=cell.column in (11, 14, 15, 16, 17))
    ws.freeze_panes = 'C2'; ws.auto_filter.ref = f"A1:{get_column_letter(len(HEAD))}{ws.max_row}"
    sheetnames[slug] = (ws.title, ws.max_row)

# ---------- Summary: live formulas over the game sheets ----------
B = Font(name=F, bold=True); T = Font(name=F, bold=True, size=14); N = Font(name=F, size=10)
def ref(slug, col):
    t, n = sheetnames[slug]; L = get_column_letter(HEAD.index(col) + 1); t = t.replace("'", "''"); return f"'{t}'!${L}$2:${L}${max(n, 2)}"
r = 1
summ['A1'] = 'TDKO question bank: summary'; summ['A1'].font = T
summ['A2'] = f'Built {datetime.date.today():%a %d %b %Y} from the bank. Counts below are formulas over the game sheets, so they update if you edit or filter-and-delete rows.'
summ['A2'].font = N
def table(title, cols, colfn, start, total=True):
    summ.cell(start, 1, title).font = B
    hdr = ['Game'] + cols + (['Total'] if total else [])
    for j, h in enumerate(hdr, 1):
        x = summ.cell(start + 1, j, h); x.font = hfont; x.fill = hfill; x.alignment = Alignment(horizontal='center', wrap_text=True)
    for i, g in enumerate(GAMES):
        rr = start + 2 + i; summ.cell(rr, 1, g['name']).font = N
        for j, col in enumerate(cols, 2): summ.cell(rr, j, colfn(g['slug'], col)).font = N
        if total: summ.cell(rr, len(cols) + 2, f"=SUM({get_column_letter(2)}{rr}:{get_column_letter(len(cols)+1)}{rr})").font = B
    tr = start + 2 + len(GAMES); summ.cell(tr, 1, 'All games').font = B
    for j in range(2, len(cols) + (3 if total else 2)):
        L = get_column_letter(j); summ.cell(tr, j, f"=SUM({L}{start+2}:{L}{tr-1})").font = B
    return tr + 2
r = table('By difficulty (approved only)', list(DIFF.values()) + ['None set'],
          lambda s, col: f'=COUNTIFS({ref(s,"Difficulty")},"{col}",{ref(s,"Status")},"approved")' if col != 'None set'
          else f'=COUNTIFS({ref(s,"Status")},"approved")-COUNTIFS({ref(s,"Difficulty")},"<>",{ref(s,"Status")},"approved")', 4)
r = table('Scheduled v spare (approved only)', ['Scheduled', 'Spare'],
          lambda s, col: f'=COUNTIFS({ref(s,"In use?")},"{col}",{ref(s,"Status")},"approved")', r)
DEC = ['Before 1950','1950s','1960s','1970s','1980s','1990s','2000s','2010s','2020s']
r = table('By decade mentioned (auto, from the first year in the wording; blank = no year)', DEC + ['No year'],
          lambda s, col: f'=COUNTIFS({ref(s,"Decade (auto)")},"{col}",{ref(s,"Status")},"approved")' if col != 'No year'
          else f'=COUNTIFS({ref(s,"Status")},"approved")-COUNTIFS({ref(s,"Decade (auto)")},"<>",{ref(s,"Status")},"approved")', r)
TOP = [t for t, _ in TAGS]
r = table('By topic mentioned (auto; one item can count under several topics, so rows do not add up to the bank size)', TOP,
          lambda s, col: f'=COUNTIFS({ref(s,"Topics (auto)")},"*{col}*",{ref(s,"Status")},"approved")', r, total=False)
r = table('Source and checks (approved only)', ['Approved', 'Source given', 'No source in bank', 'Live stat'],
          lambda s, col: {'Approved': f'=COUNTIFS({ref(s,"Status")},"approved")', 'Source given': f'=COUNTIFS({ref(s,"Source")},"<>",{ref(s,"Status")},"approved")',
                          'No source in bank': f'=COUNTIFS({ref(s,"Status")},"approved")-COUNTIFS({ref(s,"Source")},"<>",{ref(s,"Status")},"approved")',
                          'Live stat': f'=COUNTIFS({ref(s,"Live stat?")},"Yes",{ref(s,"Status")},"approved")'}[col], r, total=False)
summ.column_dimensions['A'].width = 22
for j in range(2, 26): summ.column_dimensions[get_column_letter(j)].width = 12
summ.freeze_panes = 'B4'

# ---------- Read me ----------
lines = [('TDKO question bank, for gap analysis', T), (f'Built {datetime.date.today():%a %d %b %Y} from the bank (tdko.db).', N), ('', N),
 ('Sheets', B), ('Summary: counts by game against difficulty, in use v spare, decade, topic and sources. All are formulas over the game sheets.', N),
 ('One sheet per game: every item in the bank, oldest first. Filters are on every column.', N), ('', N),
 ('Columns', B),
 ('ID: the bank number. Status: approved or retired. In use?: Scheduled (has a day) or Spare. Day No. / Date: the day(s) it is set for (No. 1 = Mon 16 Nov 2026).', N),
 ('Difficulty and Question type: as stored in the bank. Format: the game-specific kind (Counter Attack question type, Offside link type, Tiki-Taka-Toe classic or stats grid).', N),
 ('Competition (bank) / Season (bank): filled only where the bank tags them (mostly Squad Goals, Cup Run and some Fast Break).', N),
 ('Topics (auto), Years mentioned, Decade (auto): read from the wording by keyword, so a guide for spotting gaps, not exact. A question about the 1966 final counts under the 1960s.', N),
 ('Question / puzzle, Answer, Options / details: the puzzle itself (Fast Break shows the three wrong options; other games show their own key details).', N),
 ('Players / Clubs / Nations: the bank links for each item. Live stat?: Yes if the figure can still change and is re-checked the day before.', N),
 ('Source / Source link / Checked on: where the fact was checked. A blank source means it is not stored in the bank (it may be on the batch sign-off page).', N)]
for i, (t, f) in enumerate(lines, 1): readme.cell(i, 1, t).font = f
readme.column_dimensions['A'].width = 140
wb.save(OUT); print(OUT, {k: v[1]-1 for k, v in sheetnames.items()})
