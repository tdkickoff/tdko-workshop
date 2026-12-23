import {open} from './lib.mjs';
const n=+process.argv[2], clicks=(process.argv[3]||'').split('|').filter(Boolean);
const {b,ctx}=await open(); const p=await ctx.newPage();
await p.goto('http://localhost:8765/twelve-days.html');
await p.evaluate((n)=>{localStorage.clear();localStorage.setItem('tdko-tester','4');for(let i=1;i<n;i++)localStorage.setItem('xmas12:done:d'+i,'{"score":80}');localStorage.setItem('xmas12:cracker:d'+n,'1');localStorage.setItem('tdko-motion','0');},n);
await p.goto(`http://localhost:8765/twelve-days-${n}.html`); await p.waitForTimeout(1500);
const hide=()=>p.evaluate(()=>{const c=document.getElementById('xcr');if(c)c.hidden=true;document.querySelectorAll('#xsnow,canvas').forEach(e=>{if(e.id==='xsnow'||getComputedStyle(e).position==='fixed')e.remove()});[...document.querySelectorAll('body *')].forEach(e=>{const t=(e.textContent||'').trim();if(/^Exit Training Ground$/i.test(t)&&e.children.length===0){let x=e;while(x.parentElement&&x.parentElement.textContent.trim()===t)x=x.parentElement;x.style.display='none'}else if(/^Training Ground$/i.test(t)&&e.children.length===0)e.style.visibility='hidden'});});
await hide();
for(const sel of clicks){ try{await p.click(sel,{timeout:3000}); await p.waitForTimeout(n===1?9000:2500);}catch(e){console.log('noclick',sel)} }
await p.mouse.move(2,2); await p.evaluate(()=>document.activeElement&&document.activeElement.blur()); await hide(); await p.evaluate(()=>scrollTo(0,0)); await p.waitForTimeout(300);
await p.screenshot({path:`raw-d${n}.jpg`,quality:92});
console.log(n, await p.evaluate(()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).slice(0,8).map(b=>(b.id||'')+':'+b.textContent.trim().slice(0,24)).join(' | ')));
await b.close();
