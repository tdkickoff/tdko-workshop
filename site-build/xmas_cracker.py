# Christmas cracker shown before each 12 Days game: tap to pull, then a joke, a festive footballer name and a Christmas football fact.
# Pulled once per day per device (xmas12:cracker:dN); the Training Ground reset clears it with everything else.
import importlib.util, json, html as H
_s=importlib.util.spec_from_file_location('cr','/home/claude/bank/xmas/crackers.py'); _c=importlib.util.module_from_spec(_s); _s.loader.exec_module(_c)
CRACK_CSS="""<style id="xcrk">
#xcr{position:fixed;inset:0;z-index:9999;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;padding:24px 16px;
  background:radial-gradient(120% 70% at 50% 30%,#17623C 0%,#0F4D2E 45%,#062A17 100%);color:#fff;text-align:center;touch-action:manipulation;-webkit-user-select:none;user-select:none;overflow-y:auto}
#xcr .k{font:600 12px var(--f-mono,monospace);letter-spacing:.14em;text-transform:uppercase;color:#E9C25A}
#xcr h2{margin:0;font-family:var(--f-display,sans-serif);font-weight:900;font-stretch:70%;text-transform:uppercase;font-size:clamp(34px,10vw,52px);line-height:.95}
#xcr .stage{position:relative;width:min(340px,90vw);height:120px;cursor:pointer}
#xcr .half{position:absolute;top:0;height:120px;width:50%;transition:transform .18s cubic-bezier(.2,.9,.3,1.3)}
#xcr .half.l{left:0}#xcr .half.r{right:0}
#xcr .stage.shake{animation:xsh .18s}
@keyframes xsh{25%{transform:rotate(-2deg)}75%{transform:rotate(2deg)}}
#xcr .bar{width:min(260px,70vw);height:8px;border-radius:4px;background:rgba(255,255,255,.15);overflow:hidden}
#xcr .bar i{display:block;height:100%;width:0;background:#E9C25A;transition:width .15s}
#xcr .hint{font:500 13px var(--f-mono,monospace);letter-spacing:.06em;text-transform:uppercase;color:#B9CFC2}
#xcr .bang{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) scale(.2);font-family:var(--f-display,sans-serif);font-weight:900;font-stretch:70%;font-size:64px;color:#FFD34D;opacity:0;pointer-events:none;text-shadow:0 0 24px rgba(255,211,77,.8)}
#xcr .bang.go{animation:xbg .7s ease-out forwards}
@keyframes xbg{0%{opacity:1;transform:translate(-50%,-50%) scale(.3)}40%{opacity:1;transform:translate(-50%,-50%) scale(1.15)}100%{opacity:0;transform:translate(-50%,-50%) scale(1.4)}}
#xcr .prize{display:none;flex-direction:column;gap:14px;width:min(420px,100%)}
#xcr .prize.on{display:flex;animation:xin .45s ease-out}
@keyframes xin{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
#xcr .slip{background:#FFFDF5;color:#1D1D1D;padding:16px 18px;text-align:left;box-shadow:0 8px 0 rgba(0,0,0,.25)}
#xcr .slip .lab{font:600 11px var(--f-mono,monospace);letter-spacing:.12em;text-transform:uppercase;color:#B3122F;margin-bottom:6px}
#xcr .slip p{margin:0;font-size:17px;line-height:1.4}
#xcr .slip .ans{margin-top:8px;font-weight:700}
#xcr .slip .nm{font-family:var(--f-display,sans-serif);font-weight:900;font-stretch:75%;text-transform:uppercase;font-size:30px;line-height:1;color:#0F4D2E}
#xcr .go2{all:unset;cursor:pointer;background:#C8193A;color:#fff;font-family:var(--f-display,sans-serif);font-weight:800;text-transform:uppercase;letter-spacing:.02em;font-size:18px;padding:16px;text-align:center}
#xcr .go2:focus-visible{outline:3px solid #E9C25A}
@media (prefers-reduced-motion: reduce){#xcr .half,#xcr .prize.on,#xcr .stage.shake{animation:none;transition:none}}
</style>"""
def _half(side):
    # one half of a red-and-gold cracker, drawn so the two halves meet in the middle with a jagged tear
    if side=='l':
        return ('<svg class="half l" viewBox="0 0 170 120" aria-hidden="true">'
          '<path d="M6 34 L40 46 L40 74 L6 86 Z" fill="#E9C25A"/><path d="M40 40 L170 40 L162 50 L170 60 L162 70 L170 80 L40 80 Z" fill="#C8193A"/>'
          '<rect x="40" y="40" width="10" height="40" fill="#E9C25A"/><path d="M70 40 L82 80 M100 40 L112 80 M130 40 L142 80" stroke="#FFD34D" stroke-width="5"/></svg>')
    return ('<svg class="half r" viewBox="0 0 170 120" aria-hidden="true">'
      '<path d="M0 40 L8 50 L0 60 L8 70 L0 80 L130 80 L130 40 Z" fill="#C8193A"/><path d="M130 46 L164 34 L164 86 L130 74 Z" fill="#E9C25A"/>'
      '<rect x="120" y="40" width="10" height="40" fill="#E9C25A"/><path d="M28 40 L40 80 M58 40 L70 80 M88 40 L100 80" stroke="#FFD34D" stroke-width="5"/></svg>')
def CRACKER(n):
    q,a,name,fact,src=_c.C[n-1]
    e=H.escape
    return CRACK_CSS+f"""<div id="xcr" role="dialog" aria-modal="true" aria-label="Christmas cracker" hidden>
  <span class="k">12 Days of Christmas · Day {n}</span>
  <h2>Pull your<br>cracker!</h2>
  <div class="stage" id="xst" role="button" tabindex="0" aria-label="Tap to pull the cracker">{_half('l')}{_half('r')}<span class="bang" id="xbang">BANG!</span></div>
  <div class="bar" aria-hidden="true"><i id="xbar"></i></div>
  <span class="hint" id="xhint">Tap, tap, tap to pull</span>
  <div class="prize" id="xprize">
    <div class="slip"><div class="lab">Cracker joke</div><p>{e(q)}</p><p class="ans">{e(a)}</p></div>
    <div class="slip"><div class="lab">Your festive football name</div><div class="nm" id="xnm"></div></div>
    <div class="slip"><div class="lab">Christmas football fact</div><p>{e(fact)}</p></div>
    <button type="button" class="go2" id="xgo">On to Day {n}</button>
  </div>
</div>
<script>(function(){{var K='xmas12:cracker:d{n}';try{{if(localStorage.getItem(K))return;}}catch(e){{}}
var NAMES={json.dumps(_c.NAMES,ensure_ascii=False)},used=[];try{{used=JSON.parse(localStorage.getItem('xmas12:names')||'[]')}}catch(e){{}}
var left=NAMES.filter(function(x){{return used.indexOf(x)<0}});if(!left.length){{left=NAMES.slice();used=[];}}
var NM=left[Math.floor(Math.random()*left.length)];document.getElementById('xnm').textContent=NM;
var o=document.getElementById('xcr');o.hidden=false;document.documentElement.style.overflow='hidden';
var st=document.getElementById('xst'),L=st.querySelector('.l'),R=st.querySelector('.r'),bar=document.getElementById('xbar'),N=8,t=0,done=false;
function pull(){{if(done)return;t++;var p=t/N;L.style.transform='translateX('+(-p*26)+'px) rotate('+(-p*4)+'deg)';R.style.transform='translateX('+(p*26)+'px) rotate('+(p*4)+'deg)';bar.style.width=(p*100)+'%';
  st.classList.remove('shake');void st.offsetWidth;st.classList.add('shake');try{{navigator.vibrate&&navigator.vibrate(12)}}catch(e){{}}
  if(t>=N){{done=true;document.getElementById('xbang').classList.add('go');try{{navigator.vibrate&&navigator.vibrate([30,40,60])}}catch(e){{}}
    L.style.transform='translateX(-140px) rotate(-28deg)';R.style.transform='translateX(140px) rotate(28deg)';L.style.opacity=R.style.opacity='0';L.style.transition=R.style.transition='transform .6s ease-out,opacity .6s';
    setTimeout(function(){{st.style.display='none';bar.parentNode.style.display='none';document.getElementById('xhint').style.display='none';o.querySelector('h2').innerHTML='Cracker<br>pulled!';document.getElementById('xprize').classList.add('on');document.getElementById('xgo').focus();}},650);
    try{{localStorage.setItem(K,NM);used.push(NM);localStorage.setItem('xmas12:names',JSON.stringify(used))}}catch(e){{}} }} }}
st.addEventListener('click',pull);st.addEventListener('keydown',function(e){{if(e.key==='Enter'||e.key===' '){{e.preventDefault();pull();}}}});
document.getElementById('xgo').addEventListener('click',function(){{o.remove();document.documentElement.style.overflow='';}});
}})();</script>"""
