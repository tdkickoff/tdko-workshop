"""Builds multiplayer.html and tv.html from mp.css + mp.js (shared by both). Run before package.py.
Counter Attack's question drawing (styles and functions) comes from counter-attack.src.html, between its ca-core markers,
so the daily game and Multiplayer always draw the same thing (owner, 15 Dec 2026). Styles are scoped under .cax here."""
import hashlib, re
R='/home/claude/site-build/'
theme=open(R+'theme-init.html').read()
ca=open(R+'counter-attack.src.html').read()
def between(s,a,b): i=s.index(a); return s[s.index('\n',i)+1:s.index(b)]
def scope(css, pre='.cax '):
    """prefix every selector with .cax; keyframes stay as they are, @media blocks are scoped inside"""
    out, i = [], 0
    while i < len(css):
        j = css.find('{', i)
        if j < 0: break
        head = css[i:j].strip()
        if head.startswith('@keyframes'):
            d, k = 1, j + 1
            while d: d += {'{': 1, '}': -1}.get(css[k], 0); k += 1
            out.append(css[i:k].strip()); i = k; continue
        if head.startswith('@media'):
            d, k = 1, j + 1
            while d: d += {'{': 1, '}': -1}.get(css[k], 0); k += 1
            out.append(head + '{' + scope(css[j+1:k-1], pre) + '}'); i = k; continue
        k = css.index('}', j)
        sel = re.sub(r'/\*.*?\*/', '', head, flags=re.S).strip()
        if sel: out.append(','.join(pre + s.strip() for s in sel.split(',')) + css[j:k+1])
        i = k + 1
    return '\n'.join(out)
CA_CSS = '.cax{--f-display:var(--f-d);--f-mono:var(--f-m)}\n' + scope(re.sub(r'/\*.*?\*/', '', between(ca,'/*ca-core:','/*/ca-core*/'), flags=re.S))
CA_JS = ("\n/* Counter Attack question drawing, copied from counter-attack.src.html by make_mp.py */\nwindow.CAX=(function(){\n"
         "const esc = s => String(s==null?'':s).replace(/[&<>\"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c]));\n"
         + between(ca,'/*ca-core-js:','/*/ca-core-js*/') + "\nreturn { crest, clubCard, ffCard, playFF, matchCard, keys, stop: () => cancelAnimationFrame(ffRaf) };\n})();\n")
css=open(R+'mp.css').read()+'\n'+CA_CSS; js=CA_JS+open(R+'mp.js').read()
open(R+'mp-built.js','w').write(js)
v=hashlib.md5((css+js).encode()).hexdigest()[:8]
FOOT=open(R+'footer.html').read()
FONTS='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@500;600;700&display=swap">'
def page(title,desc,kind,top):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://tdko.app/og-image-v3.png">
{theme}{FONTS}<style>{css}</style></head><body data-mp="{kind}"><div class="wrap">{top}<main id="mp"></main></div><script src="/mp.js?v={v}"></script>{FOOT if kind=='phone' else ''}</body></html>'''
open(R+'multiplayer.html','w').write(page('Multiplayer · The Daily Kick Off','Play The Daily Kick Off with friends, each on your own phone.','phone','<div class="top"><a href="./">← The Daily Kick Off</a></div>'))
open(R+'tv.html','w').write(page('TV · The Daily Kick Off','Show a Daily Kick Off quiz on the big screen.','tv',''))
print('built multiplayer.html, tv.html', v)
