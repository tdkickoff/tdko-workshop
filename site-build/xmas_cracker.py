# Christmas cracker shown before each 12 Days game: tap to pull, then a joke, a festive footballer name and a Christmas football fact.
# Pulled once per day per device (xmas12:cracker:dN); the Training Ground reset clears it with everything else.
import importlib.util, json, html as H
_s=importlib.util.spec_from_file_location('cr','/home/claude/bank/xmas/crackers.py'); _c=importlib.util.module_from_spec(_s); _s.loader.exec_module(_c)
CRACK_CSS="""<style id="xcrk">
#xcr{position:fixed;inset:0;z-index:9999;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;padding:24px 16px;
  background:radial-gradient(120% 70% at 50% 30%,#17623C 0%,#0F4D2E 45%,#062A17 100%);color:#fff;text-align:center;touch-action:manipulation;-webkit-user-select:none;user-select:none;overflow-y:auto}
#xcr .xc-k{font:600 12px var(--f-mono,monospace);letter-spacing:.14em;text-transform:uppercase;color:#E9C25A}
#xcr h2{margin:0;font-family:var(--f-display,sans-serif);font-weight:900;font-stretch:70%;text-transform:uppercase;font-size:clamp(34px,10vw,52px);line-height:.95}
#xcr .xc-stage{position:relative;width:min(340px,90vw);height:120px;cursor:pointer;filter:saturate(.15) brightness(.5);transition:filter .2s}   /* starts dim; each tap lights it up (owner, 6 Dec 2026) */
#xcr .xc-half{position:absolute;top:0;height:120px;width:50%;transition:transform .18s cubic-bezier(.2,.9,.3,1.3)}
#xcr .xc-half.xc-l{left:0}#xcr .xc-half.xc-r{right:0}
#xcr .xc-stage.xc-shake{animation:xsh .18s}
@keyframes xsh{25%{transform:rotate(-2deg)}75%{transform:rotate(2deg)}}
#xcr .xc-hint{font:500 13px var(--f-mono,monospace);letter-spacing:.06em;text-transform:uppercase;color:#B9CFC2}
#xcr .xc-bang{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) scale(.2);font-family:var(--f-display,sans-serif);font-weight:900;font-stretch:70%;font-size:64px;color:#FFD34D;opacity:0;pointer-events:none;text-shadow:0 0 24px rgba(255,211,77,.8)}
#xcr .xc-bang.xc-go{animation:xbg .7s ease-out forwards}
@keyframes xbg{0%{opacity:1;transform:translate(-50%,-50%) scale(.3)}40%{opacity:1;transform:translate(-50%,-50%) scale(1.15)}100%{opacity:0;transform:translate(-50%,-50%) scale(1.4)}}
#xcr .xc-prize{display:none;flex-direction:column;gap:14px;width:min(420px,100%)}
#xcr .xc-prize.xc-on{display:flex;animation:xin .45s ease-out}
@keyframes xin{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
#xcr .xc-slip{background:#FFFDF5;color:#1D1D1D;padding:16px 18px;text-align:left;box-shadow:0 8px 0 rgba(0,0,0,.25)}
#xcr .xc-slip .xc-lab{font:600 11px var(--f-mono,monospace);letter-spacing:.12em;text-transform:uppercase;color:#B3122F;margin-bottom:6px}
#xcr .xc-slip p{margin:0;font-size:17px;line-height:1.4}
#xcr .xc-slip .xc-ans{margin-top:8px;font-weight:700}
#xcr .xc-slip .xc-nm{font-family:var(--f-display,sans-serif);font-weight:900;font-stretch:75%;text-transform:uppercase;font-size:30px;line-height:1;color:#0F4D2E}
#xcr .xc-go2{all:unset;cursor:pointer;background:#C8193A;color:#fff;font-family:var(--f-display,sans-serif);font-weight:800;text-transform:uppercase;letter-spacing:.02em;font-size:18px;padding:16px;text-align:center}
#xcr .xc-go2:focus-visible{outline:3px solid #E9C25A}
@media (prefers-reduced-motion: reduce){#xcr .xc-half,#xcr .xc-prize.xc-on,#xcr .xc-stage.xc-shake{animation:none;transition:none}}
</style>"""
def _half(side):
    # one half of a red-and-gold cracker, drawn so the two halves meet in the middle with a jagged tear
    if side=='l':
        return ('<svg class="xc-half xc-l" viewBox="0 0 170 120" aria-hidden="true">'
          '<path d="M6 34 L40 46 L40 74 L6 86 Z" fill="#E9C25A"/><path d="M40 40 L170 40 L162 50 L170 60 L162 70 L170 80 L40 80 Z" fill="#C8193A"/>'
          '<rect x="40" y="40" width="10" height="40" fill="#E9C25A"/><path d="M70 40 L82 80 M100 40 L112 80 M130 40 L142 80" stroke="#FFD34D" stroke-width="5"/></svg>')
    return ('<svg class="xc-half xc-r" viewBox="0 0 170 120" aria-hidden="true">'
      '<path d="M0 40 L8 50 L0 60 L8 70 L0 80 L130 80 L130 40 Z" fill="#C8193A"/><path d="M130 46 L164 34 L164 86 L130 74 Z" fill="#E9C25A"/>'
      '<rect x="120" y="40" width="10" height="40" fill="#E9C25A"/><path d="M28 40 L40 80 M58 40 L70 80 M88 40 L100 80" stroke="#FFD34D" stroke-width="5"/></svg>')
def CRACKER(n):
    q,a,name,fact,src=_c.C[n-1]
    e=H.escape
    return CRACK_CSS+f"""<div id="xcr" role="dialog" aria-modal="true" aria-label="Christmas cracker" hidden>
  <span class="xc-k">12 Days of Christmas · Day {n}</span>
  <h2>Pull your<br>cracker!</h2>
  <div class="xc-stage" id="xst" role="button" tabindex="0" aria-label="Tap to pull the cracker">{_half('l')}{_half('r')}<span class="xc-bang" id="xbang">BANG!</span></div>
  <span class="xc-hint" id="xhint">Tap, tap, tap to pull</span>
  <div class="xc-prize" id="xprize">
    <div class="xc-slip"><div class="xc-lab">Cracker joke</div><p>{e(q)}</p><p class="xc-ans">{e(a)}</p></div>
    <div class="xc-slip"><div class="xc-lab">Your festive football name</div><div class="xc-nm">{e(_c.NAMES[n-1])}</div></div>
    <div class="xc-slip"><div class="xc-lab">Christmas football fact</div><p>{e(fact)}</p></div>
    <button type="button" class="xc-go2" id="xgo">On to Day {n}</button>
  </div>
</div>
<script>(function(){{var K='xmas12:cracker:d{n}';try{{if(localStorage.getItem(K))return;}}catch(e){{}}
var o=document.getElementById('xcr');o.hidden=false;document.documentElement.style.overflow='hidden';
var st=document.getElementById('xst'),L=st.querySelector('.xc-l'),R=st.querySelector('.xc-r'),N=8,t=0,done=false;
function pull(){{if(done)return;t++;var p=t/N;L.style.transform='translateX('+(-p*26)+'px) rotate('+(-p*4)+'deg)';R.style.transform='translateX('+(p*26)+'px) rotate('+(p*4)+'deg)';st.style.filter='saturate('+(.15+.85*p).toFixed(2)+') brightness('+(.5+.5*p).toFixed(2)+') drop-shadow(0 0 '+Math.round(p*22)+'px rgba(255,211,77,'+(p*.75).toFixed(2)+'))';
  st.classList.remove('xc-shake');void st.offsetWidth;st.classList.add('xc-shake');try{{navigator.vibrate&&navigator.vibrate(12)}}catch(e){{}}
  if(t>=N){{done=true;document.getElementById('xbang').classList.add('xc-go');try{{navigator.vibrate&&navigator.vibrate([30,40,60])}}catch(e){{}}
    L.style.transform='translateX(-140px) rotate(-28deg)';R.style.transform='translateX(140px) rotate(28deg)';L.style.opacity=R.style.opacity='0';L.style.transition=R.style.transition='transform .6s ease-out,opacity .6s';
    setTimeout(function(){{st.style.display='none';document.getElementById('xhint').style.display='none';o.querySelector('h2').innerHTML='Cracker<br>pulled!';document.getElementById('xprize').classList.add('xc-on');document.getElementById('xgo').focus();}},650);
    try{{localStorage.setItem(K,'1')}}catch(e){{}} }} }}
st.addEventListener('click',pull);st.addEventListener('keydown',function(e){{if(e.key==='Enter'||e.key===' '){{e.preventDefault();pull();}}}});
document.getElementById('xgo').addEventListener('click',function(){{o.remove();document.documentElement.style.overflow='';}});
}})();</script>"""
