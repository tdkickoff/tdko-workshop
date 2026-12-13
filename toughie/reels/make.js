// Records a 15-second 1080x1920 reel: stage.html draws one short headline at a time and the end card, and the real site plays in the phone.
// Time is faked and stepped one frame at a time. node make.js <leaderboards|counter-attack> <out.mp4>   (site served at http://localhost:8765)
// Each reel follows its voiceover script (VO below, also in the Social Kit caption) so the words land on the right picture.
const {chromium}=require('playwright'); const {spawn}=require('child_process'); const path=require('path');
const [,,which,out]=process.argv, FPS=30, LEN=which==='leaderboards'?15:20, SITE='http://localhost:8765/', STAGE='file://'+path.join(__dirname,'stage.html');
const NAMES=['Silky Regista 731','Clinical Number 9 482','Box-to-Box Engine 118','Calm Sweeper 904','Late Winner 377','Tidy Pivot 650','Wing Wizard 223','Back-Post Header 561','Rapid Overlap 809','Deep Playmaker 145'];
const MOVES=[0,2,-1,'new',1,-2,0,3,-1,0];
(async()=>{
  const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  const p=await ctx.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.clock.install({time:new Date('2026-12-14T10:00:00')}); await p.clock.pauseAt(new Date('2026-12-14T10:00:00'));
  await ctx.addInitScript(()=>{ try{ localStorage.setItem('tdko-theme','dark'); localStorage.setItem('tdko-nocount','1'); localStorage.setItem('tdko-signhint','2026-12-14'); }catch(e){} });
  await ctx.route('**/api/**',r=>{ const u=new URL(r.request().url()), J=o=>r.fulfill({status:200,contentType:'application/json',body:JSON.stringify(o)});   // example data, sent nowhere
    if(u.pathname==='/api/boards'){ const all=u.searchParams.get('span')==='all';
      return J({min:all?10:3,players:all?2418:1032,signedIn:true,rows:NAMES.map((n,k)=>({rank:k+1,name:n,plays:all?60-k*3:3+((k*5)%9),value:all?(91.4-k*1.7).toFixed(1):(97-k*2.4).toFixed(1),mv:all?MOVES[k]:undefined})),me:null}); }
    return J({}); });
  if(which==='counter-attack') await ctx.route('**/counter-attack.html*',async r=>{ const res=await r.fetch(); let h=await res.text();
    const a=h.indexOf('window.CA_DATA=')+15, z=h.indexOf(';</script>',a), D=JSON.parse(h.slice(a,z)), A=D.days['27'].questions, B=D.days['28'].questions;
    // one of every kind, from days 27-28 (Training Ground only, so no spoilers) plus a Who scored? from Wed 13 Jan
    D.days['29'].questions=[A[0], A[8], B[4], B[9], A[4], A[2], D.days['59'].questions.find(q=>q.ff), A[1], A[3], A[5]];
    h=h.slice(0,a)+JSON.stringify(D)+h.slice(z);
    h=h.replace('const CHAR = 66,','let CHAR = 66,').replace('const wait = i ? HOLD : 0;','const wait = i && !window.__reel ? HOLD : 0;')
     .replace('function ask(){','window.__jump=(k,ms)=>{ cancelAnimationFrame(timer); cancelAnimationFrame(ffRaf); CHAR=ms; S=Array.from({length:k},()=>({ok:true,p:9})); i=k; ask(); };\nfunction ask(){');   // the reel can speed up the typing and skip the pause
    r.fulfill({response:res, body:h}); });
  if(which==='overview'){   // a Multiplayer room with four mates in it, drawn by the real room engine (example names)
    const E=await import(path.join(__dirname,'../../../../tdko-site/functions/api/mp/_engine.js')), room=E.newRoom('KICK','host-pid','Number 9',Date.now(),'1.1.1.1');
    ['Playmaker','Super Sub','Target Man'].forEach((n,k)=>room.players.push({...room.players[0],pid:'p'+k,name:n}));
    await ctx.addInitScript(()=>{ try{ localStorage.setItem('tdko-mp-pid','host-pid'); localStorage.setItem('tdko-mp-code','KICK'); }catch(e){} });
    await ctx.route('**/api/mp/**',r=>r.fulfill({status:200,contentType:'application/json',body:JSON.stringify({ok:true,view:E.view(room,Date.now(),'host-pid')})})); }
  await p.goto(STAGE); await p.clock.runFor(50);
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out]);
  const frame=()=>p.frames().find(f=>f!==p.mainFrame());
  let n=0; const shot=async()=>{ const buf=await p.screenshot({type:'jpeg',quality:92}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); await p.clock.runFor(1000/FPS); n++; };
  const until=async s=>{ while(n<Math.round(s*FPS)) await shot(); };   // record up to s seconds into the reel
  const scene=s=>p.evaluate(s=>window.scene(s),s), click=sel=>frame().$eval(sel,e=>e.click());
  const load=async u=>{ await p.evaluate(u=>new Promise(res=>{ const f=document.getElementById('f'); f.onload=()=>res(); window.frameSrc(u); }),u); await p.waitForTimeout(800); await p.clock.runFor(300); await p.evaluate(()=>window.hold(300)); };
  const swap=async(s,go)=>{ const img=(await (await p.$('#phone .scr')).screenshot({type:'jpeg',quality:92})).toString('base64'); await p.evaluate(u=>window.cover(u),'data:image/jpeg;base64,'+img); await scene({...s,swap:1}); for(let j=0;j<Math.round(.22*FPS);j++) await shot(); await go(); };   // go() changes the page under a still of the old one, which then fades
  const xfade=async go=>{ const img=(await (await p.$('#phone .scr')).screenshot({type:'jpeg',quality:92})).toString('base64'); await p.evaluate(u=>window.cover(u),'data:image/jpeg;base64,'+img); await go(); await p.evaluate(()=>window.fade()); };   // same headline, the page crossfades
  const glide=async(dy,sec)=>{ const k=Math.round(sec*FPS); for(let j=1;j<=k;j++){ const e=j/k, prev=(j-1)/k, ez=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2; await frame().evaluate(d=>scrollBy(0,d),Math.round(dy*(ez(e)-ez(prev)))); await shot(); } };
  const END=(a,b,line)=>`<div class="layer end"><div class="logo">${a}<i>${b}</i></div><div class="big">${line}</div><div class="btn">TDKO.APP</div></div>`;
  if(which==='leaderboards'){
    // VO 0.0  "Think you know more football than your mates?"   2.4 "Now you can prove it."   4.6 "Free leaderboards for every game, every day."
    //    8.2  "Climb the table."   9.6 "Sign in free and your streak goes with you."   12.6 "Leaderboards. Monday. tdko dot app."
    await load(SITE+'leaderboards.html'); await frame().evaluate(()=>scrollTo(0,250));
    await scene({mid:1,hl:[{t:'Better'},{t:'than your'},{t:'mates?',a:1}],extra:'<div class="pod"><div data-rise="70">2</div><div class="one" data-rise="100">1</div><div data-rise="50">3</div></div>'}); await until(2.4);
    await scene({hl:[{t:'Prove'},{t:'it.',a:1}],phone:1}); await until(4.6);
    await scene({hl:[{t:'Every game.'},{t:'Every day.',a:1}],phone:1}); await until(7.4);
    await click('[data-s="all"]'); await p.clock.runFor(100); await frame().evaluate(()=>scrollTo(0,250)); await until(8.2);
    await scene({hl:[{t:'Climb the'},{t:'table.',a:1}],phone:1}); await until(9.6);
    await scene({hl:[{t:'Keep your'},{t:'streak.',a:1}],extra:'<div class="card"><div class="row"><div class="cell"><div class="k">Streak</div><div class="n on">12<small>DAYS</small></div></div><div class="cell"><div class="k">Best</div><div class="n">31<small>DAYS</small></div></div></div><div class="foot">On <b>every device</b>. Sign in free.</div></div>'}); await until(12.6);
    await scene({extra:END('Leader','boards','Live Monday')}); await until(LEN);
  }
  if(which==='counter-attack'){
    // VO 0.0  "Ten seconds. Ten questions. Can you handle it?"   2.4 "Counter Attack. Our toughest daily quiz yet."
    //    5.4  "Read the question, then race the clock."   7.8 "True or false, first letters, years, famous matches."
    //    12.6 "Guess the player from his clubs."   14.6 "Name who scored."   17.6 "Counter Attack. Monday. tdko dot app."
    await load(SITE+'counter-attack.html');
    await frame().evaluate(()=>{ window.__ids=[]; const st=window.setTimeout; window.setTimeout=(f,ms,...a)=>{ const id=st(f,ms,...a); __ids.push(id); return id; }; });   // so the reel can cancel a question's pending timers
    await click('#go'); await p.clock.runFor(3200);   // the kick-off countdown runs off camera
    const ready=()=>frame().$eval('#ans',e=>!e.classList.contains('wait')).catch(()=>false);
    // jump the phone to question k (with a quick dip of the screen), typing at ms a letter
    const jumpNow=(k,ms)=>frame().evaluate(([k,ms])=>{ __ids.splice(0).forEach(clearTimeout); window.__reel=true; __jump(k,ms); },[k,ms]);
    const jump=async(k,ms)=>{ await p.evaluate(()=>window.blink()); for(let j=0;j<4;j++) await shot();
      await frame().evaluate(([k,ms])=>{ __ids.splice(0).forEach(clearTimeout); window.__reel=true; __jump(k,ms); },[k,ms]); };
    await scene({mid:1,hl:[{t:'10'},{t:'seconds.'},{t:'Go.',a:1}],extra:'<div class="bar"><i data-drain="2.4"></i></div>'}); await until(2.4);
    await frame().evaluate(()=>{ __ids.splice(0).forEach(clearTimeout); window.__reel=true; __jump(0,66); });
    await scene({hl:[{t:'Counter'},{t:'Attack',a:1}],phone:1}); await until(5.4);
    await scene({hl:[{t:'Read fast.'},{t:'Answer faster.',a:1}],phone:1});
    for(let g=0; g<240 && !(await ready()); g++) await shot(); await until(Math.max(n/FPS+.5, 6.8)); await click('[data-v="1"]'); await until(7.8);
    await swap({hl:[{t:'Every kind'},{t:'of question.',a:1}],phone:1}, ()=>jumpNow(1,14)); await until(9.0);
    await jump(2,14); await until(10.2); await jump(3,14); await until(11.4); await jump(4,14); await until(12.6);
    await swap({hl:[{t:'Guess the'},{t:'player.',a:1}],phone:1}, ()=>jumpNow(5,18)); await until(14.6);
    await swap({hl:[{t:'Who'},{t:'scored?',a:1}],phone:1}, ()=>jumpNow(6,18)); await until(17.6);
    await scene({extra:END('Counter','Attack','New daily game<br>Monday')}); await until(LEN);
  }
  if(which==='overview'){
    // VO 0.0  "Reckon you've got ball knowledge?"          2.5  "Thirteen new football puzzles, every day."
    //    5.3  "Take on your mates in Multiplayer."           8.1  "Cup Specials for the big moments."
    //    10.9 "Climb the leaderboards."                      13.7 "And keep your streak alive."
    //    16.5 "The Daily Kick Off. Prove it at tdko dot app."
    await load(SITE); await click('#dpBtn'); await p.clock.runFor(400); await p.evaluate(()=>window.hold(400)); await frame().evaluate(()=>{ const d=document.getElementById('daily'); scrollTo(0,(d?d.getBoundingClientRect().top+scrollY:300)-90); });
    await scene({mid:1,fs:128,hl:[{t:'Got'},{t:'ball'},{t:'knowledge?',a:1}],extra:'<div class="pod"><div data-rise="70">2</div><div class="one" data-rise="100">1</div><div data-rise="50">3</div></div>'}); await until(2.5);
    await scene({hl:[{t:'13 puzzles.'},{t:'Every day.',a:1}],phone:1}); await glide(380,.8);   // the list, then a peek at three of the games
    for(const [g,at] of [['tiki-taka-toe',3.3],['whos-that-baller',4.0],['cup-run',4.65]]){ await until(at); await xfade(async()=>{ await load(SITE+g+'.html'); await click('#go'); await p.clock.runFor(600); await p.evaluate(()=>window.hold(600)); }); }
    await until(5.3);
    await swap({hl:[{t:'Play your'},{t:'mates.',a:1}],phone:1}, async()=>{ await load(SITE+'multiplayer.html');
      await frame().evaluate(()=>{ const h=[...document.querySelectorAll('button,summary')].find(e=>/^players/i.test(e.textContent.trim())); if(h) h.click(); }); await p.clock.runFor(100); await p.evaluate(()=>window.hold(100)); }); await until(8.1);
    // the FA Cup Third Round page itself (it opens to players on Fri 8 Jan; the reel opens it early, as the Training Ground can, with its tester bar hidden)
    await swap({hl:[{t:'Cup'},{t:'Specials.',a:1}],phone:1}, async()=>{ await frame().evaluate(()=>localStorage.setItem('tdko-tester','4')); await load(SITE+'fa-cup.html');
      await frame().evaluate(()=>{ localStorage.removeItem('tdko-tester'); const s=document.createElement('style'); s.textContent='#tg,#reset,.testerrow,.testertag{display:none!important}'; document.head.appendChild(s); }); }); await until(9.0); await glide(300,1.2); await until(10.9);
    await swap({hl:[{t:'Top the'},{t:'table.',a:1}],phone:1}, async()=>{ await load(SITE+'leaderboards.html'); await frame().evaluate(()=>scrollTo(0,250)); }); await until(13.7);
    await scene({hl:[{t:'Keep your'},{t:'streak.',a:1}],extra:'<div class="card"><div class="row"><div class="cell"><div class="k">Streak</div><div class="n on">12<small>DAYS</small></div></div><div class="cell"><div class="k">Best</div><div class="n">31<small>DAYS</small></div></div></div><div class="foot">Brag to <b>your mates</b>.</div></div>'}); await until(16.5);
    await scene({extra:END('The Daily','Kick Off','Ball knowledge?<br>Prove it.')}); await until(LEN);
  }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r));
  console.log(which, (n/FPS).toFixed(1)+'s', errs.length?errs:'no page errors'); await b.close();
})().catch(e=>{ console.error(e); process.exit(1); });
