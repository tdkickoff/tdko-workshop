// Records a 15-second 1080x1920 reel: stage.html draws one short headline at a time and the end card, and the real site plays in the phone.
// Time is faked and stepped one frame at a time. node make.js <leaderboards|counter-attack> <out.mp4>   (site served at http://localhost:8765)
// Each reel follows its voiceover script (VO below, also in the Social Kit caption) so the words land on the right picture.
const {chromium}=require('playwright'); const {spawn}=require('child_process'); const path=require('path');
const [,,which,out]=process.argv, FPS=30, LEN=15, SITE='http://localhost:8765/', STAGE='file://'+path.join(__dirname,'stage.html');
const NAMES=['Silky Regista 731','Clinical Number 9 482','Box-to-Box Engine 118','Calm Sweeper 904','Late Winner 377','Tidy Pivot 650','Wing Wizard 223','Back-Post Header 561','Rapid Overlap 809','Deep Playmaker 145'];
const MOVES=[0,2,-1,'new',1,-2,0,3,-1,0];
(async()=>{
  const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  const p=await ctx.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.clock.install({time:new Date('2026-12-14T10:00:00')}); await p.clock.pauseAt(new Date('2026-12-14T10:00:00'));
  await ctx.addInitScript(()=>{ try{ localStorage.setItem('tdko-theme','dark'); localStorage.setItem('tdko-nocount','1'); }catch(e){} });
  await ctx.route('**/api/**',r=>{ const u=new URL(r.request().url()), J=o=>r.fulfill({status:200,contentType:'application/json',body:JSON.stringify(o)});   // example data, sent nowhere
    if(u.pathname==='/api/boards'){ const all=u.searchParams.get('span')==='all';
      return J({min:all?10:3,players:all?2418:1032,signedIn:true,rows:NAMES.map((n,k)=>({rank:k+1,name:n,plays:all?60-k*3:3+((k*5)%9),value:all?(91.4-k*1.7).toFixed(1):(97-k*2.4).toFixed(1),mv:all?MOVES[k]:undefined})),me:null}); }
    return J({}); });
  if(which==='counter-attack') await ctx.route('**/counter-attack.html*',async r=>{ const res=await r.fetch(); let h=await res.text();
    const a=h.indexOf('window.CA_DATA=')+15, z=h.indexOf(';</script>',a), D=JSON.parse(h.slice(a,z)), d27=D.days['27'].questions;
    D.days['29'].questions=[d27[0], d27[2], ...D.days['29'].questions.filter(q=>!q.ff).slice(0,8)];   // a pick-one, then Guess the player (days 27-28 were Training Ground only)
    r.fulfill({response:res, body:h.slice(0,a)+JSON.stringify(D)+h.slice(z)}); });
  await p.goto(STAGE); await p.clock.runFor(50);
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out]);
  const frame=()=>p.frames().find(f=>f!==p.mainFrame());
  let n=0; const shot=async()=>{ const buf=await p.screenshot({type:'jpeg',quality:92}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); await p.clock.runFor(1000/FPS); n++; };
  const until=async s=>{ while(n<Math.round(s*FPS)) await shot(); };   // record up to s seconds into the reel
  const scene=s=>p.evaluate(s=>window.scene(s),s), click=sel=>frame().$eval(sel,e=>e.click());
  const load=async u=>{ await p.evaluate(u=>window.frameSrc(u),u); await p.waitForTimeout(1500); await p.clock.runFor(300); };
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
    // VO 0.0  "Ten seconds. Ten questions. Can you handle it?"   2.6 "Counter Attack. Our toughest daily quiz yet."
    //    5.6  "Read the question, then race the clock."   8.8 "Guess the player from his clubs."   12.6 "Counter Attack. Monday. tdko dot app."
    await load(SITE+'counter-attack.html'); await click('#go'); await p.clock.runFor(3200);   // the kick-off countdown starts off camera
    const ready=()=>frame().$eval('#ans',e=>!e.classList.contains('wait')).catch(()=>false);
    await scene({mid:1,hl:[{t:'10'},{t:'seconds.'},{t:'Go.',a:1}],extra:'<div class="bar"><i data-drain="2.6"></i></div>'}); await until(2.6);
    await scene({hl:[{t:'Counter'},{t:'Attack',a:1}],phone:1}); await until(5.6);
    await scene({hl:[{t:'Read fast.'},{t:'Answer faster.',a:1}],phone:1});
    while(!(await ready())) await shot(); await until(Math.max(n/FPS+.8, 7.4)); await click('[data-v="1"]'); await until(8.8);
    await scene({hl:[{t:'Guess the'},{t:'player.',a:1}],phone:1}); await until(12.6);
    await scene({extra:END('Counter','Attack','New daily game<br>Monday')}); await until(LEN);
  }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r));
  console.log(which, (n/FPS).toFixed(1)+'s', errs.length?errs:'no page errors'); await b.close();
})().catch(e=>{ console.error(e); process.exit(1); });
