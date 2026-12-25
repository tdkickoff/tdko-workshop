# Cup Special share cards (owner, 25 Dec 2026): one place that re-colours every game's drawCard to an event's theme.
# Each game keeps its own card layout; the daily palette is swapped for the event's and a ribbon runs along the
# top and bottom edges. make_xmas.py and make_facup.py pass their own palette and ribbon colours.
import re
DAILY=['#0B110E','#EAF0EC','#8A988F','#24302A','#3A443E','#34D27F','#06120B','#F2B53A','#FF6B5A','#2A9E62','#1E5B3D']
#       bg        ink       muted     line      line2     right     right-ink close     wrong     fb-good   fb-ok
def card_theme(t, f, pal, stripe, edge, right='GREEN'):   # right: the word for the 'right' colour on cards that name it
    assert len(pal)==len(DAILY), f
    a=t.find('async function drawCard(){'); assert a>=0, f
    b=t.find('\n}\n', a); assert b>a, f
    body=t[a:b]
    for k,v in zip(DAILY,pal): body=re.sub(re.escape(k), v, body, flags=re.I)
    body=body.replace('GREEN = ', right+' = ')
    m=re.search(r"\n(\s*)return new Promise\((\w+)=>c\.toBlob", body); assert m, f
    rib=("\n%s{ const _x=c.getContext('2d'), _w=c.width, _h=c.height; _x.fillStyle='%s'; _x.fillRect(0,0,_w,14); _x.fillRect(0,_h-14,_w,14);"
         " _x.fillStyle='%s'; _x.fillRect(0,14,_w,4); _x.fillRect(0,_h-18,_w,4); }   // event ribbon") % (m.group(1), stripe, edge)
    return t[:a]+body[:m.start()]+rib+body[m.start():]+t[b:]
