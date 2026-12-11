// Records a 1080x1920 reel: stage.html (headlines, captions, end card) with the real site playing inside the phone.
// Time is faked and stepped one frame at a time, so the site's own timers and animations land exactly on each frame.
// node make.js <leaderboards|counter-attack> <out.mp4>
const {chromium}=require('playwright'); const {spawn}=require('child_process'); const fs=require('fs'); const path=require('path');
const [,,which,out]=process.argv, FPS=30, SITE='http://localhost:8765/', STAGE='file://'+path.join(__dirname,'stage.html');
const NAMES=['Silky Regista 731','Clinical Number 9 482','Box-to-Box Engine 118','Calm Sweeper 904','Late Winner 377','Tidy Pivot 650','Wing Wizard 223','Back-Post Header 561','Rapid Overlap 809','Deep Playmaker 145','Golden Glove 712','Far-Post Finish 338'];
(async()=>{
  const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  const p=await ctx.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.clock.install({time:new Date('2026-12-14T10:00:00')}); await p.clock.pauseAt(new Date('2026-12-14T10:00:00'));
  await ctx.addInitScript(()=>{ try{ localStorage.setItem('tdko-theme','dark'); localStorage.setItem('tdko-nocount','1'); }catch(e){} });
  // example data for the pages (nothing is sent anywhere)
  let sug=0;
  await ctx.route('**/api/**',async r=>{ const u=new URL(r.request().url()), m=r.request().method(), J=o=>r.fulfill({status:200,contentType:'application/json',body:JSON.stringify(o)});
    if(u.pathname==='/api/boards'){ const all=u.searchParams.get('span')==='all';
      return J({min:all?10:3,players:all?2418:1032,signedIn:true,rows:NAMES.map((n,k)=>({rank:k+1,name:n,plays:all?60-k*3:3+((k*5)%9),value:all?(91.4-k*1.7).toFixed(1):(97-k*2.4).toFixed(1)})),me:{rank:all?37:12,value:all?'78.2':'70.6'}}); }
    if(u.pathname==='/api/auth') return J({on:true,signedIn:true,clientId:'x'});
    if(u.pathname==='/api/me'){ if(u.searchParams.get('suggest')) return J({name:NAMES[(++sug)%NAMES.length]}); return J({name:'Silky Regista 731',plays:{}}); }
    if(u.pathname==='/api/score') return J({n:840,beat:72});
    return J({}); });
  if(which==='counter-attack') await ctx.route('**/counter-attack.html*',async r=>{ const res=await r.fetch(); let h=await res.text();
    const a=h.indexOf('window.CA_DATA=')+15, z=h.indexOf(';</script>',a), D=JSON.parse(h.slice(a,z));
    const rest=D.days['29'].questions.filter(q=>!q.ff).slice(0,7);
    D.days['29'].questions=[D.days['27'].questions[0], D.days['27'].questions[2], D.days['59'].questions[6], ...rest];   // the reel opens with three kinds (days 27 and 28 were Training Ground only; the goal is from 13 Jan, far from launch)
    r.fulfill({response:res, body:h.slice(0,a)+JSON.stringify(D)+h.slice(z)}); });
  await p.goto(STAGE); await p.clock.runFor(50);
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out+'.video.mp4']);
  const frame=()=>p.frames().find(f=>f!==p.mainFrame());
  let T=0; const shot=async()=>{ const buf=await p.screenshot({type:'jpeg',quality:92}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); await p.clock.runFor(1000/FPS); T+=1/FPS; };
  const hold=async s=>{ const n=Math.round(s*FPS); for(let k=0;k<n;k++) await shot(); };
  const until=async (fn,max=15)=>{ const n=max*FPS; for(let k=0;k<n;k++){ if(await fn().catch(()=>false)) return; await shot(); } throw new Error('timed out'); };
  const scene=s=>p.evaluate(s=>window.scene(s),s);
  const load=async u=>{ await p.evaluate(u=>window.frameSrc(u),u); await p.waitForTimeout(1500); await p.clock.runFor(200); };
  const EB='The Daily Kick Off · <b>tdko.app</b>';
  if(which==='leaderboards'){
    await load(SITE+'leaderboards.html'); await frame().evaluate(()=>scrollTo(0,250));
    await scene({eb:EB,hl:[{t:"Who's top"},{t:'of the'},{t:'table?',a:1}]}); await hold(2.4);
    await scene({eb:EB,size:112,hl:[{t:'Free'},{t:'Leaderboards',a:1}],phone:1,phoneIn:1,cap:'Every game. <b>Today</b> and <b>all-time</b>.'}); await hold(2.6);
    await frame().$eval('[data-s="all"]',e=>e.click()); await hold(.15); await frame().evaluate(()=>scrollTo(0,250)); await hold(2.25);
    await load(SITE+'account.html');
    await scene({eb:EB,hl:[{t:'Sign in'},{t:'free',a:1}],phone:1,cap:'Your streaks follow you to <b>any device</b>.'}); await hold(1.6);
    for(let k=0;k<3;k++){ await frame().$eval('#nmShuf',e=>e.click()); await hold(.7); }
    await scene({eb:EB,hl:[{t:'Pick your'},{t:'name',a:1}],phone:1,cap:'Shuffle till you find <b>the one</b>.'}); await frame().$eval('#nmShuf',e=>e.click()); await hold(1.2);
    await scene({eb:EB,hl:[{t:'How do'},{t:'you',a:1},{t:'compare?'}],extra:`<div class="pct" data-in=".2"><div class="k">Full time · every game</div><div class="n" data-count="72">0%</div><div class="t">You beat <b style="color:var(--acc)">72%</b> of today's players.</div><div class="hist">${[8,14,22,35,52,70,88,100,64,30].map((h,k)=>`<i class="${k===7?'me':''}" data-grow="${h}"></i>`).join('')}</div></div>`}); await hold(3.4);
    await scene({extra:`<div class="end"><div class="logo" data-in=".1">The Daily<i>Kick Off</i></div><div class="big" data-in=".5">Leaderboards<br>Mon 14 Dec</div><div class="btn" data-in=".9">TDKO.APP</div><div class="foot" data-in="1.2">Sign in free. <b>Climb the table.</b></div></div>`}); await hold(3.6);
  }
  if(which==='counter-attack'){
    await load(SITE+'counter-attack.html');
    await scene({eb:EB,hl:[{t:'New'},{t:'game.'}]}); await hold(1.2);
    await scene({eb:EB,hl:[{t:'Counter'},{t:'Attack.',a:1}]}); await hold(1.3);
    await frame().$eval('#go',e=>e.click());
    await scene({eb:EB,hl:[{t:'Counter'},{t:'Attack.',a:1}],phone:1,phoneIn:1,cap:'Ten hard questions. <b>Every day.</b>'}); await hold(5.2);
    const ready=()=>frame().$eval('#ans',e=>!e.classList.contains('wait'));
    await scene({eb:EB,hl:[{t:'Read'},{t:'fast.'}],phone:1,cap:'Each question plays out <b>letter by letter</b>.'});
    await until(ready);
    await scene({eb:EB,hl:[{t:'Answer'},{t:'faster.',a:1}],phone:1,cap:'10 seconds. Up to <b>10 points</b> a question.'}); await hold(1.3); await frame().$eval('[data-v="1"]',e=>e.click()); await hold(1.4);
    await scene({eb:EB,hl:[{t:'Guess the'},{t:'player',a:1}],phone:1,cap:'His clubs, in order. <b>Tap the first letter.</b>'});
    await until(ready); await hold(1.4); await frame().$eval('[data-v="R"]',e=>e.click()); await hold(1.7);
    await scene({eb:EB,hl:[{t:'Who'},{t:'scored?',a:1}],phone:1,cap:'The famous goals, <b>drawn and replayed</b>.'});
    await until(ready); await hold(2.6);
    await scene({extra:`<div class="end"><div class="logo" data-in=".1">Counter<i>Attack</i></div><div class="big" data-in=".5">New daily game<br>Mon 14 Dec</div><div class="btn" data-in=".9">TDKO.APP</div><div class="foot" data-in="1.2">Read fast. <b>Answer faster.</b></div></div>`}); await hold(3.6);
  }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r));
  console.log(which, T.toFixed(1)+'s', errs.length?errs:'no page errors'); await b.close();
})().catch(e=>{ console.error(e); process.exit(1); });
