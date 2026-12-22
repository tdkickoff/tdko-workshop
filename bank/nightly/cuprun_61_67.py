"""Nightly build 22 Dec 2026: Cup Run No. 61-67 (Fri 15 - Thu 21 Jan 2027). DRAFT, waiting for sign-off.
Same shape as bank/jan/cuprun_jan.py. Scores from the winner's side; European group games show both results;
two-legged ties show the aggregate. Spread: no competition repeats within 2 weeks of its last day
(FA Cup 13 Jan, League Cup 7 Jan, World Cup 3 Jan, Copa 14 Jan, AFCON 12 Jan, Asian Cup 9 Jan)."""
import sys; sys.path.insert(0,'/home/claude/bank/jan')
from cuprun_jan import T, run
G='Group stage'
CR=[
 run('che-cwc-2025',61,'M',T('Chelsea','CHE',['#034694','#FFFFFF']),'Club World Cup',2025,'3–0',
     [(G,[(T('Los Angeles FC','LAF',['#000000','#C39E6D']),'2–0'),(T('Flamengo','FLA',['#C52613','#000000']),'1–3'),(T('Espérance de Tunis','EST',['#E30613','#F7D417']),'3–0')]),
      ('Round of 16',[(T('Benfica','BEN',['#E83030','#FFFFFF']),'4–1 aet')]),('Quarter-final',[(T('Palmeiras','PAL',['#006437','#FFFFFF']),'2–1')]),
      ('Semi-final',[(T('Fluminense','FLU',['#8B1A3A','#00613C']),'2–0')]),('Final',[(T('Paris Saint-Germain','PSG',['#004170','#DA291C']),None)])],
     '101greatgoals: Club World Cup 2025 results (checked with 11v11)','https://www.101greatgoals.com/club-world-cup/fifa-club-world-cup-2025-fixtures-schedule-results-teams-how-to-watch-on-tv-live-stream/',['chelsea fc']),
 run('gal-uefa-2000',62,'H',T('Galatasaray','GAL',['#A90432','#FDB912']),'UEFA Cup',2000,'0–0 aet · 4–1 pens',
     [('Third round',[(T('Bologna','BFC',['#1A2F48','#A21C26']),'agg 3–2')]),('Fourth round',[(T('Borussia Dortmund','BVB',['#FDE100','#000000']),'agg 2–0')]),
      ('Quarter-final',[(T('Mallorca','MLL',['#E20613','#000000']),'agg 6–2')]),('Semi-final',[(T('Leeds United','LEE',['#FFFFFF','#1D428A']),'agg 4–2')]),
      ('Final',[(T('Arsenal','ARS',['#EF0107','#FFFFFF']),None)])],
     'RSSSF: UEFA European Competitions 1999-2000','https://rsssf.org/ec/ec199900.html',['gala','cimbom']),
 run('arg-wc-1978',63,'H',T('Argentina','ARG'),'World Cup',1978,'3–1 aet',
     [(G,[(T('Hungary','HUN'),'2–1'),(T('France','FRA'),'2–1'),(T('Italy','ITA'),'0–1')]),
      ('Second group stage',[(T('Poland','POL'),'2–0'),(T('Brazil','BRA'),'0–0'),(T('Peru','PER'),'6–0')]),('Final',[(T('Netherlands','NED'),None)])],
     'RSSSF: World Cup 1978','https://rsssf.org/tables/78f.html'),
 run('liv-ucl-2005',64,'M',T('Liverpool','LIV',['#C8102E','#FFFFFF']),'Champions League',2005,'3–3 aet · 3–2 pens',
     [('Third qualifying round',[(T('Grazer AK','GAK',['#C8102E','#FFFFFF']),'agg 2–1')]),
      (G,[(T('Monaco','ASM',['#E2001A','#FFFFFF']),'2–0, 0–1'),(T('Olympiacos','OLY',['#E2001A','#FFFFFF']),'0–1, 3–1'),(T('Deportivo La Coruña','DEP',['#0067B1','#FFFFFF']),'0–0, 1–0')]),
      ('Round of 16',[(T('Bayer Leverkusen','B04',['#E32221','#000000']),'agg 6–2')]),('Quarter-final',[(T('Juventus','JUV',['#FFFFFF','#000000']),'agg 2–1')]),
      ('Semi-final',[(T('Chelsea','CHE',['#034694','#FFFFFF']),'agg 1–0')]),('Final',[(T('AC Milan','ACM',['#FB090B','#000000']),None)])],
     'RSSSF: UEFA European Competitions 2004-05','https://rsssf.org/ec/ec200405.html',['lfc','reds']),
 run('rom-uecl-2022',65,'M',T('Roma','ROM',['#8E1F2F','#F0BC42']),'Conference League',2022,'1–0',
     [('Play-off',[(T('Trabzonspor','TRA',['#7A1E32','#5CB8E6']),'agg 5–1')]),
      (G,[(T('CSKA Sofia','CSK',['#E30613','#FFFFFF']),'5–1, 3–2'),(T('Zorya Luhansk','ZOR',['#111111','#FFFFFF']),'3–0, 4–0'),(T('Bodø/Glimt','BOD',['#FFD200','#000000']),'1–6, 2–2')]),
      ('Round of 16',[(T('Vitesse','VIT',['#FFD200','#000000']),'agg 2–1')]),('Quarter-final',[(T('Bodø/Glimt','BOD',['#FFD200','#000000']),'agg 5–2')]),
      ('Semi-final',[(T('Leicester City','LEI',['#003090','#FDBE11']),'agg 2–1')]),('Final',[(T('Feyenoord','FEY',['#E30613','#FFFFFF']),None)])],
     'RSSSF: UEFA European Competitions 2021-22','https://rsssf.org/ec/ec202122.html',['as roma']),
 run('frg-euro-1980',66,'H',T('West Germany','FRG'),'Euros',1980,'2–1',
     [(G,[(T('Czechoslovakia','TCH'),'1–0'),(T('Netherlands','NED'),'3–2'),(T('Greece','GRE'),'0–0')]),('Final',[(T('Belgium','BEL'),None)])],
     'RSSSF: European Championship 1980','https://rsssf.org/tables/80e.html',['germany']),
 run('mid-lc-2004',67,'M',T('Middlesbrough','MID',['#E21B23','#FFFFFF']),'League Cup',2004,'2–1',
     [('Second round',[(T('Brighton & Hove Albion','BHA',['#0057B8','#FFFFFF']),'1–0 aet')]),('Third round',[(T('Wigan Athletic','WIG',['#1D59AF','#FFFFFF']),'2–1')]),
      ('Fourth round',[(T('Everton','EVE',['#003399','#FFFFFF']),'0–0 aet · 5–4 pens')]),('Quarter-final',[(T('Tottenham Hotspur','TOT',['#FFFFFF','#132257']),'1–1 aet · 5–4 pens')]),
      ('Semi-final',[(T('Arsenal','ARS',['#EF0107','#FFFFFF']),'1–0 · 2–1')]),('Final',[(T('Bolton Wanderers','BOL',['#FFFFFF','#263C7E']),None)])],
     'RSSSF: England League Cup 2003/04','https://rsssf.org/tablese/engleagcup04.html',['boro']),
]
if __name__=='__main__': print(len(CR),[c['id'] for c in CR])
