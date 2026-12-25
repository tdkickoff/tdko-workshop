<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>12 Days of Christmas</title>
<script>/* 12 Days of Christmas hub. Players from Fri 25 Dec 2026; Training Ground any time. Day N opens at midnight on 25 Dec + (N-1). Every opened day stays playable, so a newcomer on Day 12 can play all 12. One go each. */
var TEST=false;try{TEST=localStorage.getItem('tdko-tester')==='4'}catch(e){} if(!TEST&&Date.now()<new Date(2026,11,25).getTime())location.replace('./');   /* players from Fri 25 Dec 2026 (owner, 8 Dec 2026) */</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@500;600&display=swap">
<style>
:root{--f-display:"Archivo","Arial Narrow",system-ui,sans-serif;--f-mono:"IBM Plex Mono",ui-monospace,Menlo,monospace}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);font-family:var(--f-display);padding:0 max(16px,env(safe-area-inset-left,0px));-webkit-font-smoothing:antialiased}
.wrap{max-width:560px;margin:0 auto;padding:20px 0 48px;display:flex;flex-direction:column;gap:18px}
.back{font:500 12px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);text-decoration:none}
.k{font:600 12px var(--f-mono);letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
h1{margin:4px 0 0;font-weight:900;font-stretch:68%;text-transform:uppercase;line-height:.88;font-size:clamp(48px,15vw,88px)}
h1 b{display:block;color:var(--gold)}
.lede{margin:0;color:var(--muted);font-size:16px;line-height:1.45}
.prog{font:600 12px var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:#fff}
.grid{position:relative;display:grid;grid-template-columns:repeat(3,1fr);gap:22px 8px;padding:0 16px}
.day{position:relative;z-index:1}
#lights{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none;z-index:2}
#lights .wire{fill:none;stroke:#062214;stroke-width:2.2;stroke-linecap:round}
#lights .bulb{fill:#2E4A3A;stroke:#0A2A18;stroke-width:.8}
#lights .on .bulb{stroke:none;filter:drop-shadow(0 0 3px currentColor) drop-shadow(0 0 7px currentColor);animation:tw 2.4s ease-in-out infinite}
#lights .on .bulb.c0{fill:#FF4D6A;color:#FF4D6A}#lights .on .bulb.c1{fill:#FFD34D;color:#FFD34D}#lights .on .bulb.c2{fill:#5BE38A;color:#5BE38A}#lights .on .bulb.c3{fill:#6FB7FF;color:#6FB7FF}
#lights .cap{fill:#1A3326}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.55}}
@media (prefers-reduced-motion: reduce){#lights .on .bulb{animation:none}}
.day{all:unset;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;gap:6px;padding:10px 4px 12px;border-radius:14px;text-align:center;cursor:default}
.day .ball{position:relative;width:min(84px,22vw);aspect-ratio:1;border-radius:50%;border:3px solid rgba(255,255,255,.28);display:grid;place-items:center;font-weight:900;font-stretch:75%;font-size:30px;color:rgba(255,255,255,.5);margin-top:10px}
.day .ball::before{content:'';position:absolute;top:-11px;left:50%;width:18px;height:10px;margin-left:-9px;background:#cfcfcf;border-radius:3px 3px 0 0}
.day .g{font-weight:700;font-size:13px;line-height:1.2;color:#fff;min-height:2.4em;display:flex;align-items:center}
.day .w{font:500 11px var(--f-mono);letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.day.open{cursor:pointer}
.day.open .ball{border-color:#fff;background:radial-gradient(circle at 35% 30%,#FF8095 0,#D41F43 40%,#8A0B22 100%);color:#fff;box-shadow:0 0 22px rgba(212,31,67,.55)}
.day.open .w{color:#fff;font-weight:600}
.day.done{cursor:pointer}
.day.wait .ball{border-color:rgba(255,255,255,.7);color:#fff}
.day.wait .w{color:#fff}
.day.done .ball{border-color:var(--gold);background:radial-gradient(circle at 35% 30%,#FFF1BE 0,#E9C25A 40%,#B98A1E 100%);color:#3A2A00}
.day.done .w{color:var(--gold);font-weight:600}
.day.open:focus-visible,.day.done:focus-visible{outline:2px solid var(--gold)}
.rules{background:var(--surface);border:1px solid var(--line);border-top:4px solid var(--red);padding:16px 18px}
.rules summary{font:600 12px var(--f-mono);letter-spacing:.08em;text-transform:uppercase;cursor:pointer}
.rules ul{margin:12px 0 0;padding-left:18px;color:var(--muted);line-height:1.5;font-size:15px}
.reset{all:unset;box-sizing:border-box;text-align:center;padding:14px;border:2px dashed #C98A00;color:#F2C14E;font:600 12px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;cursor:pointer}
.avgs{display:flex;gap:10px}.avgs div{flex:1;border:1px solid var(--line);background:var(--surface);padding:10px 12px}.avgs b{display:block;font-weight:900;font-stretch:75%;font-size:30px;line-height:1;color:var(--gold)}.avgs span{font:500 11px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.day .avg{color:var(--muted);font-weight:500}
.fin[hidden],.reset[hidden]{display:none!important}   /* hidden until all 12 are done (8 Dec 2026 fix) */
.fin{background:var(--surface);border:1px solid var(--line);border-top:4px solid var(--red);padding:20px 18px 22px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px}
.fin .k{font:600 12px var(--f-mono);letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
.fin h2{margin:0;font-weight:900;font-stretch:68%;text-transform:uppercase;line-height:.9;font-size:clamp(40px,12vw,64px)}
.fin h2 b{color:var(--gold)}
.fin .fs{display:flex;align-items:baseline;gap:8px;margin-top:4px}
.fin .fs b{font-weight:900;font-stretch:75%;font-size:clamp(56px,18vw,84px);line-height:1}
.fin .fs span{font:500 16px var(--f-mono);color:var(--muted)}
.fin .fsub{margin:0;font:500 13px var(--f-mono);letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.fin .fbb{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;width:100%;max-width:340px;margin:4px 0}
.fin .fbb span{aspect-ratio:1;border-radius:50%;display:grid;place-items:center;font:800 12px var(--f-display);background:radial-gradient(circle at 35% 30%,#FFF1BE 0,#E9C25A 40%,#B98A1E 100%);color:#3A2A00}
.fin .fshare{all:unset;box-sizing:border-box;cursor:pointer;width:100%;text-align:center;background:var(--red);color:#fff;font-weight:800;font-stretch:85%;text-transform:uppercase;font-size:18px;padding:15px}
.fin .fshare:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
.fin .fmsg{font:500 12px var(--f-mono);color:var(--gold);min-height:1em}
.fin .fnext{margin:4px 0 0;font-size:15px;line-height:1.45;color:var(--muted)}
.tg{font:500 11px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--ink);background:#C98A00;padding:4px 8px;align-self:flex-start}
</style>
/*FESTIVE*/
</head><body>
<div class="wrap">
  <a class="back" href="./">← The Daily Kick Off</a>
  <span class="tg" id="tg" hidden>Training Ground preview</span><script>if(TEST)document.getElementById("tg").hidden=false;</script>
  <div><span class="k">A Cup Special</span><h1>12 Days of<b>Christmas</b></h1></div>
  <p class="lede">A new football puzzle every day from Christmas Day to 5 January. Play them in order: finish a day to unlock the next. Missed some? Opened days stay open, so you can catch up any time. One go at each.</p>
  <section class="fin" id="fin" hidden>
    <span class="k">Full time · all 12 days</span>
    <h2>Thanks for<br><b>playing!</b></h2>
    <div class="fs"><b id="finTot">0</b><span>/ 1200</span></div>
    <p class="fsub" id="finSub"></p>
    <div class="fbb" id="finBB"></div>
    <button type="button" class="fshare" id="finShare">Share your 12 Days</button>
    <span class="fmsg" id="finMsg" role="status"></span>
    <p class="fnext">Stay tuned: more themed days are coming in 2027, starting with the FA Cup Third Round on 9–10 January.</p>
  </section>
  <div class="prog" id="prog"></div>
  <div class="avgs" id="avgs" hidden></div>
  <div class="grid" id="grid"></div>
  <details class="rules"><summary>How it works</summary><ul>
    <li>A new puzzle opens at midnight every day, 25 December to 5 January.</li>
    <li>Play them in order: finish a day to unlock the next one.</li>
    <li>Days you've missed stay open. Join on Day 12 and you can still play all 12.</li>
    <li>One go at each day. Finished days show your score.</li>
    <li>It's separate from the daily puzzles, so it doesn't touch your daily scores, streaks or stats.</li>
  </ul></details>
  <button type="button" class="reset" id="reset" hidden>Training Ground: reset to Day 1</button>
</div>
/*SNOW*/
<script>
(function(){
  var GAMES=/*GAMES*/, BUILT=/*BUILT*/, START=new Date(2026,11,25);
  var m=TEST&&/[?&]csdate=(\d{4})-(\d\d)-(\d\d)/.exec(location.search), now=m?new Date(+m[1],m[2]-1,+m[3],12):new Date();
  var DOW=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'], MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  function score(n){ try{ var v=JSON.parse(localStorage.getItem('xmas12:done:d'+n)); if(v&&typeof v.score==='number') return v.score; }catch(e){} return null; }
  var html='', played=0, mine=[];
  for(var n=1;n<=12;n++){
    /* Day n opens at midnight on its date (Training Ground: every day is open). Days are played in order: Day n needs Day n-1 complete. */
    var d=new Date(START.getFullYear(),START.getMonth(),START.getDate()+n-1), opened=TEST || now>=d, sc=score(n), prevDone=n===1 || score(n-1)!==null;
    var cls='', w, link=false;
    if(sc!==null){ played++; mine.push(sc); cls='done'; w=sc+' / 100<br><span class="avg" data-avg="'+n+'"></span>'; link=!!BUILT[n]; }
    else if(!opened) w='Opens '+DOW[d.getDay()]+' '+d.getDate()+' '+MON[d.getMonth()];
    else if(!prevDone){ cls='wait'; w='Open<br>after Day '+(n-1); }
    else if(!BUILT[n]) w='Coming soon';
    else { cls='open'; w='Play now'; link=true; }
    var tag=link?'a href="'+BUILT[n]+'"':'div';
    var row=Math.floor((n-1)/3), col=row%2?2-(n-1)%3:(n-1)%3;
    html+='<'+tag+' class="day '+cls+'" data-n="'+n+'" style="grid-row:'+(row+1)+';grid-column:'+(col+1)+'"><span class="ball">'+n+'</span><span class="g">'+(GAMES[n]&&opened?GAMES[n]:'Day '+n)+'</span><span class="w">'+w+'</span></'+(link?'a':'div')+'>';
  }
  var grid=document.getElementById('grid'); grid.innerHTML=html;
  /* Christmas lights: one string hangs through the baubles in play order (rows snake left-right, right-left).
     The stretch from Day n to Day n+1 lights up once Day n is complete. */
  function lights(){
    var old=document.getElementById('lights'); if(old) old.remove();
    var G=grid.getBoundingClientRect(), NS='http://www.w3.org/2000/svg', svg=document.createElementNS(NS,'svg'); svg.id='lights';
    var P=[]; for(var n=1;n<=12;n++){ var b=grid.querySelector('[data-n="'+n+'"] .ball').getBoundingClientRect(); P[n]={x:b.left-G.left+b.width/2,y:b.top-G.top-11,r:b.width/2}; }
    var k=0;
    for(var n=1;n<12;n++){
      var a=P[n], c=P[n+1], d;
      if(Math.abs(a.y-c.y)<4){ var sag=Math.min(9,Math.abs(c.x-a.x)*.08); d='M'+a.x+' '+a.y+' Q'+((a.x+c.x)/2)+' '+(a.y+sag*2)+' '+c.x+' '+c.y; }
      else { var side=a.x>G.width/2?1:-1, ox=a.x+side*(a.r+24); d='M'+a.x+' '+a.y+' C'+ox+' '+(a.y-6)+' '+ox+' '+(c.y+6)+' '+c.x+' '+c.y; }
      var g=document.createElementNS(NS,'g'); if(score(n)!==null) g.setAttribute('class','on');
      var w=document.createElementNS(NS,'path'); w.setAttribute('d',d); w.setAttribute('class','wire'); g.appendChild(w); svg.appendChild(g);
      var L=w.getTotalLength(), m=Math.max(1,Math.round((L-26)/24));
      for(var i=1;i<=m;i++){ var pt=w.getPointAtLength(13+(L-26)*i/(m+1)), u=document.createElementNS(NS,'g');
        u.setAttribute('transform','translate('+pt.x.toFixed(1)+' '+pt.y.toFixed(1)+')');
        u.innerHTML='<rect class="cap" x="-2" y="-2" width="4" height="4" rx="1"/><ellipse class="bulb c'+(k%4)+'" cx="0" cy="5.5" rx="3.6" ry="5" style="animation-delay:'+((k*0.37)%2.4).toFixed(2)+'s"/>'; k++;
        g.appendChild(u); }
    }
    grid.appendChild(svg);
  }
  lights(); var rt; addEventListener('resize',function(){ clearTimeout(rt); rt=setTimeout(lights,120); });
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(lights);
  var rb=document.getElementById('reset'); if(TEST){ rb.hidden=false; rb.onclick=function(){ /* Training Ground only: wipes this device's 12 Days progress (xmas12:*) so every day is unplayed again */
    var ks=[]; for(var i=0;i<localStorage.length;i++){ var k=localStorage.key(i); if(k&&k.indexOf('xmas12:')===0) ks.push(k); } ks.forEach(function(k){ localStorage.removeItem(k); }); location.reload(); }; }
  document.getElementById('prog').textContent=played+' of 12 complete';
  /* averages: yours (from this device) and everyone's (stored on the server; Training Ground plays have their own) */
  var you=mine.length?Math.round(mine.reduce(function(a,b){return a+b},0)/mine.length):null;
  function showAvgs(all){ var el=document.getElementById('avgs'), o=all&&all.overall;
    if(you===null && !(o&&o.avg!==null)) return;
    el.innerHTML='<div><b>'+(you===null?'–':you)+'</b><span>Your average</span></div><div><b>'+(o&&o.avg!==null?o.avg:'–')+'</b><span>Everyone’s average'+(TEST?' (TG)':'')+'</span></div>'; el.hidden=false;
    if(all&&all.days) [].forEach.call(document.querySelectorAll('[data-avg]'),function(sp){ var d=all.days[sp.getAttribute('data-avg')]; if(d&&d.avg!==null) sp.textContent='Avg '+d.avg; }); }

  /* Full time: all 12 done -> thanks card with the total out of 1200, every day's score, a share card and button, and what's next */
  (function(){ var sc=[]; for(var n=1;n<=12;n++){ var v=score(n); if(v===null) return; sc.push(v); }
    var tot=sc.reduce(function(a,b){return a+b},0), avg=Math.round(tot/12), best=Math.max.apply(null,sc), bd=sc.indexOf(best)+1;
    var f=document.getElementById('fin'); f.hidden=false;
    document.getElementById('finTot').textContent=tot;
    document.getElementById('finSub').textContent='Average '+avg+' a day · best Day '+bd+' ('+best+')';
    document.getElementById('finBB').innerHTML=sc.map(function(v,i){return '<span title="Day '+(i+1)+'">'+v+'</span>'}).join('');
    var TXT='🎄 12 Days of Christmas on The Daily Kick Off: all 12 done, '+tot+'/1200 (average '+avg+' a day).\nCan you beat it? '+location.origin+'/';
    function card(cb){ var W=1080,H=1350,c=document.createElement('canvas'); c.width=W; c.height=H; var x=c.getContext('2d'); try{ x.fontStretch='condensed'; }catch(e){}
      var g=x.createRadialGradient(W/2,0,50,W/2,0,H*1.1); g.addColorStop(0,'#17623C'); g.addColorStop(.45,'#0F4D2E'); g.addColorStop(1,'#0A3520'); x.fillStyle=g; x.fillRect(0,0,W,H);
      var sd=7,rn=function(){sd=(sd*16807)%2147483647;return sd/2147483647}; x.fillStyle='rgba(255,255,255,.55)'; for(var i=0;i<110;i++){x.beginPath();x.arc(rn()*W,rn()*H,1.5+rn()*4,0,7);x.fill()}
      x.fillStyle='#C8193A'; x.fillRect(0,0,W,16); x.textAlign='center';
      x.fillStyle='#E9C25A'; x.font='600 34px "IBM Plex Mono",monospace'; x.fillText('THE DAILY KICK OFF · CUP SPECIAL',W/2,120);
      x.fillStyle='#fff'; x.font='900 150px Archivo, "Arial Narrow", sans-serif'; x.fillText('12 DAYS OF',W/2,290); x.fillStyle='#E9C25A'; x.fillText('CHRISTMAS',W/2,430);
      x.fillStyle='#fff'; x.font='900 230px Archivo, "Arial Narrow", sans-serif'; x.fillText(String(tot),W/2,690); x.fillStyle='#B9CFC2'; x.font='500 44px "IBM Plex Mono",monospace'; x.fillText('/ 1200 · ALL 12 DONE',W/2,770);
      for(var k=0;k<12;k++){ var cx=150+(k%6)*156, cy=880+Math.floor(k/6)*205, rg=x.createRadialGradient(cx-18,cy-20,6,cx,cy,64); rg.addColorStop(0,'#FFF1BE'); rg.addColorStop(.45,'#E9C25A'); rg.addColorStop(1,'#B98A1E');
        x.fillStyle='#cfcfcf'; x.fillRect(cx-14,cy-80,28,18); x.fillStyle=rg; x.beginPath(); x.arc(cx,cy,64,0,7); x.fill();
        x.fillStyle='#3A2A00'; x.font='900 44px Archivo, "Arial Narrow", sans-serif'; x.fillText(String(sc[k]),cx,cy+16); x.fillStyle='#B9CFC2'; x.font='500 22px "IBM Plex Mono",monospace'; x.fillText('DAY '+(k+1),cx,cy+100); }
      x.fillStyle='#fff'; x.font='600 44px "IBM Plex Mono",monospace'; x.fillText('tdko.app',W/2,H-70);
      c.toBlob(cb,'image/png'); }
    var msg=document.getElementById('finMsg');
    document.getElementById('finShare').onclick=function(){
      var go=function(){ card(function(b){ var file=null; try{ file=new File([b],'tdko-12-days.png',{type:'image/png'}); }catch(e){}
        if(file && navigator.canShare && navigator.canShare({files:[file]})) navigator.share({files:[file],text:TXT}).catch(function(){});
        else if(navigator.share) navigator.share({text:TXT}).catch(function(){});
        else { try{ navigator.clipboard.writeText(TXT); msg.textContent='Copied. Paste it anywhere.'; }catch(e){ msg.textContent=TXT; } } }); };
      if(document.fonts&&document.fonts.load) Promise.all([document.fonts.load('900 150px Archivo'),document.fonts.load('600 34px "IBM Plex Mono"')]).then(go,go); else go(); };
  })();
  showAvgs(null);
  fetch('/api/xmas'+(TEST?'?test=1':''),{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(showAvgs).catch(function(){});
})();
</script>
</body></html>
