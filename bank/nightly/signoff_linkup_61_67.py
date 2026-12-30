"""Sign-off page for the nightly Link Up Play week No. 61-67. python3 signoff_linkup_61_67.py out.html"""
import sys, datetime, html, urllib.parse
from linkup_61_67 import CHAINS, AL
e=html.escape; d0=datetime.date(2026,11,16)
css=open('/home/claude/bank/jan/cuprun-signoff.html').read()
css=css[css.index('<link'):css.index('</head>')]
lv={'m':'Medium','h':'Hard','e':'Easy'}
# what the source shows for each link (both in that season's squad; the second player's games)
NOTE={
 'Medhi Benatia':'Both in Roma\'s 2013–14 squad; Benatia 37 games, Totti 29. Other defenders listed: Tolói, Dodô, Castán, Maicon, Jedvaj, Torosidis, Balzaretti, Romagnoli (the page shows no nationalities, so glance at this one).',
 'Franck Ribéry':'Benatia joined Bayern from Roma (announced 27 Aug 2014); Ribéry 23 games, 9 goals in 2014–15. Coman (French) only joined in 2015.',
 'Kevin-Prince Boateng':'Boateng joined Fiorentina 31 Jul 2019, Ribéry 21 Aug 2019, Boateng loaned to Beşiktaş 31 Jan 2020: 15 games together. Months given because Alfred Duncan (Ghana) arrived the day Boateng left.',
 'Gareth Bale':'Bale joined Spurs 25 May 2007, Boateng 31 Jul 2007; both played 2007–08 (Bale 12 games). Clued as a forward (winger): Chris Gunter, also Welsh, was a defender.',
 'Jack Harrison':'Harrison at NYCFC 2016–17 (37 games, 10 goals in 2017); Pirlo played until 5 Nov 2017. "2017" because Lampard (English midfielder) was there in 2016.',
 'Raphinha':'Raphinha joined Leeds 5 Oct 2020; with Harrison through 2021–22 (31 + 36 games). Only Brazilian in both squads.',
 'İlkay Gündoğan':'Gündoğan at Barcelona 2023–24 (51 games) with Raphinha (37). The only other German was ter Stegen (goalkeeper).',
 'Kevin De Bruyne':'Gündoğan joined City 2 Jun 2016; De Bruyne 48 games in 2016–17 and 49 in 2022–23. Kompany (Belgian) was a defender.',
 'Juan Cuadrado':'Cuadrado joined Chelsea from Fiorentina 2 Feb 2015: 14 games with Drogba to May 2015. The only Colombian.',
 'Paulo Dybala':'Cuadrado on loan at Juventus 2015–16; Dybala 46 games. Pereyra (Argentine) was a midfielder.',
 'Chris Smalling':'Both at Roma 2022–23; Smalling 47 games. Tammy Abraham (English) was a forward.',
 'Dimitar Berbatov':'Both at Manchester United 2011–12; Berbatov 21 games, 9 goals. The only Bulgarian.',
 'Mamadou Sakho':'Both in Liverpool\'s 2014–15 squad (Gerrard\'s last season). Only French defender (Cissokho left in 2014).',
 'Zlatan Ibrahimović':'Both in PSG\'s 2012–13 squad (Sakho 34 games, Ibrahimović 46). The only Swede.',
 'Matteo Darmian':'Both at Manchester United 2016–17; Darmian 29 games. The only Italian.',
 'Romelu Lukaku':'Both at Inter 2020–21; Lukaku 44 games, 30 goals. Only Belgian forward.',
 'Klaas-Jan Huntelaar':'Huntelaar at Milan 6 Aug 2009 – 31 Aug 2010 (30 games, 7 goals); Ronaldinho there 2008–Jan 2011. Seedorf (Dutch) was a midfielder.',
 'Luis Suárez':'Suárez joined Ajax for 2007–08 (40 games, 19 goals); Huntelaar left for Real Madrid 1 Jan 2009. Bruno Silva (Uruguay) was a defender.',
 'Kieran Trippier':'Both in Atlético\'s 2020–21 title squad: Trippier 35 games, Suárez 38 (21 goals). Trippier the only Englishman.',
 'Harry Kane':'Trippier joined Spurs 19 Jun 2015; Kane 50 games in 2015–16. The only English forward.',
 'Ángel Di María':'Di María at Manchester United 26 Aug 2014 – Aug 2015 (24 games). Rojo (Argentine) was a defender.',
 'Neymar':'Neymar joined PSG 3 Aug 2017; Di María there to May 2022. Lucas Moura left in Jan 2018.',
 'Thomas Vermaelen':'Vermaelen at Barcelona from Aug 2014 (1 game in 2014–15, 20 in 2015–16), on loan at Roma 2016–17; Neymar left Aug 2017. The only Belgian.',
 'Robin van Persie':'Vermaelen joined Arsenal 19 Jun 2009; Van Persie sold Aug 2012 (48 games, 37 goals in 2011–12).',
 'Filipe Luís':'Filipe Luís joined Chelsea 16 Jul 2014 (26 games); Salah there until his loan to Fiorentina on 2 Feb 2015. Only Brazilian defender.',
 'Antoine Griezmann':'Both at Atlético 2015–16; Griezmann 54 games. Only French forward.',
 'Miralem Pjanić':'Pjanić joined Barcelona 1 Jul 2020: 30 games with Griezmann in 2020–21. The only Bosnian.',
 'Cristiano Ronaldo':'Both at Juventus 2018–19; Ronaldo 42 games, 28 goals. Cancelo (Portuguese) was a defender.',
}
def lname(u): return urllib.parse.unquote(u.rstrip('/').rsplit('/',1)[1]).replace('_',' ')
def card(c):
    day=(d0+datetime.timedelta(days=c['no']-1)).strftime('%a %-d %b')
    s=c['start']; ppl=[s[0]]+[l['name'] for l in c['links']]
    rows=[f'<div class="r"><span>1. {e(s[0])}</span><span>{e(s[1])}, {e(s[2])} · His clubs: {e(s[3])}<br><small>Source: <a href="{s[4]}">Wikipedia: {e(lname(s[4]))}</a></small></span></div>']
    for i,l in enumerate(c['links'],2):
        rows.append(f'<div class="r"><span>{i}. {e(l["name"])}</span><span>{e(l["pos"])}, {e(l["nat"])} · <b>{e(l["x"])}</b><br>{e(NOTE[l["name"]])}<br>'
                    f'<small>Accepted: {e(", ".join([l["name"]]+AL[l["name"]]))} · Source: <a href="{l["src"]}">Wikipedia: {e(lname(l["src"]))}</a></small></span></div>')
    return (f'<section><h2>No. {c["no"]} · {day} · {lv[c["d"]]}</h2><h3>{" → ".join(e(p) for p in ppl)}</h3>'+''.join(rows)+'</section>')
body=f'''<h1>Link Up Play <i>sign-off</i></h1>
<p>7 chains for No. 61–67, Fri 15 to Thu 21 Jan 2027 (nightly build, Wed 30 Dec). Each follows your method: a big name, a forgotten link, a big name, a forgotten link, a big name (e.g. Totti → Benatia → Ribéry → Boateng → Bale). Weekend chains are Hard, Mon–Thu Medium.</p>
<p class="note"><b>How each link was checked:</b> both players in the same squad that season on its Wikipedia season page (or a Wikipedia mirror where the main site failed), and the second player played games in that spell. Each clue (position, nationality and the seasons shown) was checked to fit one player only; where a compatriot in the same position was there, the seasons are narrowed (noted under the link).</p>
<p class="note"><b>Swapped out while checking:</b> Gerrard → Balotelli (Borini was also an Italian forward at Liverpool in 2014–15), so Sakho is the link; Kaká → Altıntop (Nuri Şahin was also a Turkish midfielder at Real Madrid in 2011–12), so that chain now starts with Totti → Benatia.</p>
<p class="note"><b>Days chosen to avoid clashes:</b> no player here is an answer in any other game on the same day or the day before (e.g. Neymar is Counter Attack's answer on Sun 17, so his chain is Wed 20; Ronaldinho is a Fast Break answer on Wed 20, so his is Tue 19). checks.py passes with the week loaded (dry run on a copy).</p>
<p class="note"><b>Please check:</b> Salah's and Ronaldinho's "His clubs" lists stop at Liverpool and Milan (their Wikipedia pages now show 2026 moves I haven't checked). Benatia is spelt "Medhi" as on Wikipedia; "Mehdi" is accepted too.</p>
{"".join(card(c) for c in sorted(CHAINS,key=lambda c:c['no']))}
<p class="note"><b>Also tonight (wording fixes, already on the preview):</b> 30 more players checked for 'Which country did/does X play for'. 13 still play, so their questions now say "does": Bruno Fernandes, Bruno Guimarães, Cristante, Casemiro, Chris Wood, Gakpo, Cristian Romero, Larin, Kamada, Dani Olmo, Daniel Muñoz, Alaba, Raya. The other 17 are retired (incl. Eriksen, 9 Dec 2026; Ospina, 4 Nov 2026; Craig Gordon, Jul 2026; Kramer, no club since 2024) and stay "did". Sources in bank/queue/player_status.json.</p>
<p class="note"><b>Once approved:</b> load with <code>bank/nightly/load_linkup_61_67.py</code>, run checks.py, rebuild and publish. Link Up Play then runs to Thu 21 Jan.</p>'''
out=f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Link Up Play sign-off · No. 61–67</title><meta name="claude:search" content="Sign-off sheet for seven Link Up Play football puzzle chains, each five players linked by shared clubs or countries, with the clue, accepted answers and source for every link.">{css}</head><body><main>{body}</main></body></html>'
open(sys.argv[1] if len(sys.argv)>1 else 'linkup-signoff-61-67.html','w').write(out); print('ok',len(out))
