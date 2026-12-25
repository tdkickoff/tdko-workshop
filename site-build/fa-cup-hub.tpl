<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>FA Cup Third Round</title>
<script>/* Cup Special: FA Cup Third Round hub (built by make_facup.py). Players from Fri 8 Jan 2027, closes after Mon 11 Jan; Training Ground any time. All six puzzles open together on Sat 9 Jan 2027, any order, one go each. */
var TEST=false;try{TEST=localStorage.getItem('tdko-tester')==='4'}catch(e){} if(!TEST&&Date.now()<new Date(2027,0,8).getTime())location.replace('./');   /* players from Fri 8 Jan 2027 (owner, 11 Dec 2026) */</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@500;600&display=swap">
<style>
:root{--f-display:"Archivo","Arial Narrow",system-ui,sans-serif;--f-mono:"IBM Plex Mono",ui-monospace,Menlo,monospace}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);font-family:var(--f-display);padding:0 max(16px,env(safe-area-inset-left,0px));-webkit-font-smoothing:antialiased}
.wrap{max-width:560px;margin:0 auto;padding:20px 0 48px;display:flex;flex-direction:column;gap:18px}
.back{font:500 12px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);text-decoration:none}
.k{font:600 12px var(--f-mono);letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
h1{margin:4px 0 0;font-weight:900;font-stretch:68%;text-transform:uppercase;line-height:.88;font-size:clamp(48px,15vw,88px)}
h1 b{display:block;color:var(--gold)}
.lede{margin:0;color:var(--muted);font-size:16px;line-height:1.45}
.prog{font:600 12px var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:#fff}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px 8px}
.pz{all:unset;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;gap:6px;padding:12px 4px 12px;text-align:center;cursor:default;border-radius:10px}
.pz .tr{position:relative;width:min(78px,21vw);aspect-ratio:32/40;color:rgba(255,255,255,.22)}
.pz .tr svg{width:100%;height:100%;display:block}
.pz .tr i{position:absolute;left:0;right:0;top:34%;font:900 15px var(--f-display);font-style:normal;font-stretch:80%;color:var(--bg);text-align:center}
.pz .g{font-weight:700;font-size:13px;line-height:1.2;color:#fff;min-height:2.4em;display:flex;align-items:center}
.pz .w{font:500 11px var(--f-mono);letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.pz.open{cursor:pointer;background:radial-gradient(70% 60% at 50% 30%,rgba(124,196,242,.18),transparent 70%)}
.pz.open .tr{color:#fff;filter:drop-shadow(0 0 10px rgba(124,196,242,.85))}
.pz.open .w{color:var(--accent);font-weight:600}
.pz.done{cursor:pointer}
.pz.done .tr{color:var(--gold);filter:drop-shadow(0 0 6px rgba(213,220,230,.6))}
.pz.done .w{color:var(--gold);font-weight:600}
.pz.open:focus-visible,.pz.done:focus-visible{outline:2px solid var(--accent)}
.rules{background:var(--surface);border:1px solid var(--line);border-top:4px solid var(--red);padding:16px 18px}
.rules summary{font:600 12px var(--f-mono);letter-spacing:.08em;text-transform:uppercase;cursor:pointer}
.rules ul{margin:12px 0 0;padding-left:18px;color:var(--muted);line-height:1.5;font-size:15px}
.reset{all:unset;box-sizing:border-box;text-align:center;padding:14px;border:2px dashed #C98A00;color:#F2C14E;font:600 12px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;cursor:pointer}
.fin[hidden],.reset[hidden]{display:none!important}
.fin{background:var(--surface);border:1px solid var(--line);border-top:4px solid var(--red);padding:20px 18px 22px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px}
.fin h2{margin:0;font-weight:900;font-stretch:68%;text-transform:uppercase;line-height:.9;font-size:clamp(40px,12vw,64px)}
.fin h2 b{color:var(--gold)}
.fin .fs{display:flex;align-items:baseline;gap:8px;margin-top:4px}
.fin .fs b{font-weight:900;font-stretch:75%;font-size:clamp(56px,18vw,84px);line-height:1}
.fin .fs span{font:500 16px var(--f-mono);color:var(--muted)}
.fin .fsub{margin:0;font:500 13px var(--f-mono);letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.fin .fshare{all:unset;box-sizing:border-box;cursor:pointer;width:100%;text-align:center;background:var(--red);color:#fff;font-weight:800;font-stretch:85%;text-transform:uppercase;font-size:18px;padding:15px}
.fin .fmsg{font:500 12px var(--f-mono);color:var(--accent);min-height:1em}
.tg{font:500 11px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--ink);background:#C98A00;padding:4px 8px;align-self:flex-start}
</style>
/*FACUP*/
</head><body>
<div class="wrap">
  <a class="back" href="./">← The Daily Kick Off</a>
  <span class="tg" id="tg" hidden>Training Ground preview</span><script>if(TEST)document.getElementById("tg").hidden=false;</script>
  <div><span class="k">A Cup Special</span><h1>FA Cup<b>Third Round</b></h1></div>
  <p class="lede">Six FA Cup puzzles for third-round weekend. All six are out on Friday 8 January and stay open until Monday 11 January. Play them in any order. One go at each.</p>
  <section class="fin" id="fin" hidden>
    <span class="k">Full time · all six played</span>
    <h2>Into the<br><b>hat!</b></h2>
    <div class="fs"><b id="finTot">0</b><span>/ 600</span></div>
    <p class="fsub" id="finSub"></p>
    <button type="button" class="fshare" id="finShare">Share your FA Cup score</button>
    <span class="fmsg" id="finMsg" role="status"></span>
  </section>
  <div class="prog" id="prog"></div>
  <div class="grid" id="grid"></div>
  <details class="rules"><summary>How it works</summary><ul>
    <li>Six FA Cup puzzles, all out on Friday 8 January.</li>
    <li>Play them in any order. They stay open until Monday 11 January.</li>
    <li>One go at each. Each puzzle is scored out of 100, so the best total is 600.</li>
    <li>It's separate from the daily puzzles, so it doesn't touch your daily scores, streaks or stats.</li>
  </ul></details>
  <button type="button" class="reset" id="reset" hidden>Training Ground: reset the FA Cup puzzles</button>
</div>
/*FLOOD*/
<script>
(function(){
  var GAMES=/*GAMES*/, PAGE=/*PAGE*/, TROPHY=/*TROPHY*/, OPEN=new Date(2027,0,8), CLOSE=new Date(2027,0,12);
  var m=TEST&&/[?&]csdate=(\d{4})-(\d\d)-(\d\d)/.exec(location.search), now=m?new Date(+m[1],m[2]-1,+m[3],12):new Date(), opened=TEST||now>=OPEN, closed=!TEST&&now>=CLOSE;
  function score(n){ try{ var v=JSON.parse(localStorage.getItem('fa27r3:done:g'+n)); if(v&&typeof v.score==='number') return v.score; }catch(e){} return null; }
  var html='', sc=[];
  for(var n=1;n<=6;n++){ var s=score(n), cls='', w, link=false;
    if(s!==null){ sc.push(s); cls='done'; w=s+' / 100'; link=true; }
    else if(!opened) w='Opens Fri 8 Jan';
    else if(closed) w='Closed';
    else { cls='open'; w='Play now'; link=true; }
    html+=(link?'<a href="'+PAGE[n]+'"':'<div')+' class="pz '+cls+'"><span class="tr">'+TROPHY+'</span><span class="g">'+GAMES[n]+'</span><span class="w">'+w+'</span>'+(link?'</a>':'</div>'); }
  document.getElementById('grid').innerHTML=html;
  document.getElementById('prog').textContent=sc.length+' of 6 played';
  var rb=document.getElementById('reset'); if(TEST){ rb.hidden=false; rb.onclick=function(){ var ks=[]; for(var i=0;i<localStorage.length;i++){ var k=localStorage.key(i); if(k&&k.indexOf('fa27r3:')===0) ks.push(k); } ks.forEach(function(k){ localStorage.removeItem(k); }); location.reload(); }; }
  if(sc.length<6) return;
  var tot=sc.reduce(function(a,b){return a+b},0), best=Math.max.apply(null,sc), bg=GAMES[sc.indexOf(best)+1];
  document.getElementById('fin').hidden=false; document.getElementById('finTot').textContent=tot;
  document.getElementById('finSub').textContent='Best: '+bg.replace('’',"'")+' ('+best+')';
  var TXT='🏆 FA Cup Third Round on The Daily Kick Off: all six played, '+tot+'/600.\nCan you beat it? '+location.origin+'/';
  function card(cb){ var W=1080,H=1350,c=document.createElement('canvas'); c.width=W; c.height=H; var x=c.getContext('2d'); try{ x.fontStretch='condensed'; }catch(e){}
    var g=x.createRadialGradient(W/2,-100,50,W/2,0,H*1.1); g.addColorStop(0,'#24519C'); g.addColorStop(.45,'#12306A'); g.addColorStop(1,'#071736'); x.fillStyle=g; x.fillRect(0,0,W,H);
    [[80,1],[W-80,-1]].forEach(function(p){ var lg=x.createLinearGradient(p[0],60,W/2,H); lg.addColorStop(0,'rgba(220,236,255,.22)'); lg.addColorStop(1,'rgba(150,200,255,0)'); x.fillStyle=lg; x.beginPath(); x.moveTo(p[0],60); x.lineTo(W/2-p[1]*260,H); x.lineTo(W/2+p[1]*120,H); x.closePath(); x.fill(); x.fillStyle='#F4F9FF'; x.fillRect(p[0]-30,40,60,26); });
    x.fillStyle='#D7192D'; x.fillRect(0,0,W,16); x.textAlign='center';
    x.fillStyle='#7CC4F2'; x.font='600 34px "IBM Plex Mono",monospace'; x.fillText('THE DAILY KICK OFF · CUP SPECIAL',W/2,150);
    x.fillStyle='#fff'; x.font='900 170px Archivo, "Arial Narrow", sans-serif'; x.fillText('FA CUP',W/2,330); x.fillStyle='#D5DCE6'; x.font='900 120px Archivo, "Arial Narrow", sans-serif'; x.fillText('THIRD ROUND',W/2,460);
    x.fillStyle='#fff'; x.font='900 240px Archivo, "Arial Narrow", sans-serif'; x.fillText(String(tot),W/2,740); x.fillStyle='#B8C7E0'; x.font='500 44px "IBM Plex Mono",monospace'; x.fillText('/ 600 · ALL SIX PLAYED',W/2,820);
    var im=new Image(); im.onload=function(){ for(var k=0;k<6;k++){ var cx=165+k*150; x.drawImage(im,cx-50,890,100,125); x.fillStyle='#fff'; x.font='900 40px Archivo, "Arial Narrow", sans-serif'; x.fillText(String(sc[k]),cx,1070); }
      x.fillStyle='#fff'; x.font='600 44px "IBM Plex Mono",monospace'; x.fillText('tdko.app',W/2,H-70); c.toBlob(cb,'image/png'); };
    im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(TROPHY.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" style="color:#D5DCE6" width="100" height="125" ').replace(/currentColor/g,'#D5DCE6')); }
  var msg=document.getElementById('finMsg');
  document.getElementById('finShare').onclick=function(){ var go=function(){ card(function(b){ var file=null; try{ file=new File([b],'tdko-fa-cup.png',{type:'image/png'}); }catch(e){}
      if(file&&navigator.canShare&&navigator.canShare({files:[file]})) navigator.share({files:[file],text:TXT}).catch(function(){});
      else if(navigator.share) navigator.share({text:TXT}).catch(function(){});
      else { try{ navigator.clipboard.writeText(TXT); msg.textContent='Copied. Paste it anywhere.'; }catch(e){ msg.textContent=TXT; } } }); };
    if(document.fonts&&document.fonts.load) Promise.all([document.fonts.load('900 150px Archivo'),document.fonts.load('600 34px "IBM Plex Mono"')]).then(go,go); else go(); };
})();
</script>
</body></html>
