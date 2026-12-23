import { chromium } from '/home/claude/.npm-global/lib/node_modules/playwright/index.mjs';
import fs from 'fs';
const F='/home/claude/workshop/fonts/';
const CSS=`@font-face{font-family:Archivo;src:url(https://fonts.gstatic.com/local/a.ttf);font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:'IBM Plex Mono';src:url(https://fonts.gstatic.com/local/m4.ttf);font-weight:400 500}
@font-face{font-family:'IBM Plex Mono';src:url(https://fonts.gstatic.com/local/m7.ttf);font-weight:600 700}`;
export async function open(vw=390,vh=844,dpr=2.77){
  const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:vw,height:vh},deviceScaleFactor:dpr});
  await ctx.route('https://fonts.googleapis.com/**',r=>r.fulfill({status:200,contentType:'text/css',body:CSS}));
  await ctx.route('https://fonts.gstatic.com/local/*',r=>{const n=r.request().url().split('/').pop();const f={'a.ttf':'Archivo-Variable.ttf','m4.ttf':'IBMPlexMono-Regular.ttf','m7.ttf':'IBMPlexMono-Bold.ttf'}[n];r.fulfill({status:200,contentType:'font/ttf',body:fs.readFileSync(F+f)})});
  await ctx.route(/producthunt|programmerneeds|digivated/,r=>r.abort());
  await ctx.route('**/api/**',r=>r.fulfill({status:200,contentType:'application/json',body:'{}'}));
  return {b,ctx};
}
