import {open} from './lib.mjs';
const D=[[1,'Fri 25 Dec','Fast Break','Thirty questions. Twelve seconds each.'],
[2,'Sat 26 Dec',"Who's That Baller",'One mystery footballer. Name him.'],
[3,'Sun 27 Dec','Ranked Highly','Higher or lower? Five calls.'],
[4,'Mon 28 Dec','Squad Goals','One famous XI. Name all eleven.'],
[5,'Tue 29 Dec','Shirt Swap','Guess the name on the back.'],
[6,'Wed 30 Dec','Link Up Play','Five players. One chain.'],
[7,'Thu 31 Dec','Offside','Nine players. One doesn’t belong.'],
[8,'Fri 1 Jan','Clean Sweep','One list. One clock. Name them all.'],
[9,'Sat 2 Jan','Top Four','Four answers. Put them in order.'],
[10,'Sun 3 Jan','In The Mixer','One footballer. All mixed up.'],
[11,'Mon 4 Jan','Cup Run','Follow the run. Name the winners.'],
[12,'Tue 5 Jan','Tiki-Taka-Toe','Fill the grid. Each player once.']];
const only=(process.argv[2]||'1-11').split('-').map(Number);
const {b,ctx}=await open(1080,1920,1); const p=await ctx.newPage();
for(const [n,date,game,tag] of D){ if(n<only[0]||n>(only[1]||only[0]))continue;
  const q=new URLSearchParams({n,date,game,tag,img:`raw-d${n}.jpg`});
  await p.goto('file:///home/claude/social/xmas12s/story.html?'+q); await p.waitForTimeout(700);
  await p.screenshot({path:`tdko-12-days-day-${String(n).padStart(2,'0')}-story.png`});
  console.log('story',n);
}
await b.close();
