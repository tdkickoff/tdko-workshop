import {createRequire} from 'module'; const {chromium}=createRequire(import.meta.url)('playwright'); const D=process.argv[2];
const b=await chromium.launch();
for(const [f,w,h] of [['x',1500,500],['fb',1640,924],['tt',1080,1920],['tb',1920,1080]]){ const p=await b.newPage({viewport:{width:w,height:h}});
  await p.goto('file://'+process.cwd()+'/cover.html?f='+f); await p.waitForTimeout(300);
  const over=await p.evaluate(()=>[...document.querySelectorAll('.t b,.t small,.logo,.tag')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent));
  await p.screenshot({path:`${D}/tdko-cover-${f}.png`}); console.log(f,over); await p.close(); }
await b.close();
