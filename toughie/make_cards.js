// TDKO "Today's Toughie" card maker. Usage: node make_cards.js spec.json out_dir
// spec.json: [{ slug, bg: green|amber|coral|board, tag, headline, question, rows?, stats?, boxes?, days? }]
//   headline/question may contain <b> and <br>. rows: [[label, name, result, dark?]] (a results list)
//   stats: [[number, label, hot?]] (big stat tiles)  boxes: ["Club 1", ...] (mystery "?" tiles)  days: true (Mon–Sun ⚽ grid)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [spec, out] = [JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), process.argv[3] || '.'];
const PAL = { green: ['#34D27F', '#06120B'], amber: ['#F2B53A', '#06120B'], coral: ['#FF6B5A', '#06120B'], board: ['#13221A', '#EAF0EC'] };
const MARK = `<svg viewBox="20 100 480 260" width="74" height="40" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M28 237H484" stroke="#5D6A62" stroke-width="10"/><circle cx="256" cy="237" r="116" stroke="#EAF0EC" stroke-width="12"/><path d="M139 113l23 23M162 113l-23 23" stroke="#EAF0EC" stroke-width="11"/><circle cx="366" cy="338" r="13" stroke="#EAF0EC" stroke-width="10"/><path d="M340 160L358 140M337 140H359V162" stroke="#34D27F" stroke-width="11"/></g><circle cx="256" cy="237" r="28" fill="#34D27F"/><circle cx="288" cy="217" r="6" fill="#34D27F"/><circle cx="306" cy="205" r="6" fill="#34D27F"/><circle cx="324" cy="192" r="6" fill="#34D27F"/></svg>`;
function card(c) {
  const [bg, ink] = PAL[c.bg] || PAL.green, dark = c.bg === 'board', acc = dark ? '#34D27F' : '#06120B', accInk = dark ? '#06120B' : bg;
  const box = dark ? '#0B110E' : '#06120B';
  let extra = '';
  if (c.stats) extra += `<div style="display:grid;grid-template-columns:repeat(${c.stats.length},1fr);gap:14px;margin-top:44px">${c.stats.map(([n, l, hot]) => `<div style="background:${hot ? '#FF6B5A' : (dark ? '#34D27F' : '#06120B')};color:${hot || dark ? '#06120B' : bg};padding:22px 0 18px;display:flex;flex-direction:column;align-items:center;gap:6px"><b style="font-weight:900;font-size:110px;line-height:.9;letter-spacing:-.05em">${n}</b><span class="mono" style="font-size:21px;font-weight:700">${l}</span></div>`).join('')}</div>`;
  if (c.boxes) extra += `<div style="display:flex;gap:18px;margin-top:44px">${c.boxes.map(l => `<div style="flex:1;height:150px;background:${box};color:${dark ? '#34D27F' : bg};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px"><span style="font-weight:900;font-size:80px;line-height:1">?</span><span class="mono" style="font-size:20px;color:#EAF0EC">${l}</span></div>`).join('')}</div>`;
  if (c.days) extra += `<div style="display:flex;gap:12px;margin-top:44px">${['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].map(d => `<div style="flex:1;background:${box};color:${bg};display:flex;flex-direction:column;align-items:center;gap:10px;padding:22px 0"><span class="mono" style="font-size:22px;color:#EAF0EC">${d}</span><span style="font-size:44px;line-height:1">⚽</span></div>`).join('')}</div>`;
  const q = c.question ? `<p style="margin:40px 0 0;font-size:${c.rows ? 40 : 46}px;line-height:1.16;font-weight:600;letter-spacing:-.01em">${c.question}</p>` : '';
  const rows = c.rows ? `<div style="margin-top:30px;display:flex;flex-direction:column;gap:10px">${c.rows.map(([r, t, s, hi]) => `<div style="display:grid;grid-template-columns:210px 1fr auto;align-items:center;gap:18px;background:${hi ? box : (dark ? '#0B110E' : 'rgba(6,18,11,.1)')};color:${hi ? (dark ? '#FF6B5A' : bg) : ink};padding:13px 22px${dark ? ';border:2px solid #24302A' : ''}"><span class="mono" style="font-size:19px">${r}</span><b style="font-size:34px;font-weight:800">${t}</b><span class="mono" style="font-size:22px;font-weight:700">${s}</span></div>`).join('')}</div>` : '';
  const order = c.days || c.boxes ? (c.days ? extra + q : q + extra) : extra + q;
  return `<!doctype html><html><head><meta charset="utf-8"><style>*{box-sizing:border-box}body{margin:0}.mono{font-family:'DejaVu Sans Mono',monospace;letter-spacing:.14em;text-transform:uppercase}b{font-weight:900}</style></head><body>
<div style="width:1080px;height:1350px;overflow:hidden;padding:72px 76px;display:flex;flex-direction:column;font-family:'Inter Display','Inter',sans-serif;color:${ink};background:${bg}">
<div style="display:flex;justify-content:space-between;align-items:center;gap:20px"><span class="mono" style="background:${acc};color:${accInk};font-size:30px;font-weight:700;padding:14px 22px;transform:rotate(-2deg);white-space:nowrap;flex:none">Today's Toughie</span><span class="mono" style="white-space:nowrap;font-size:22px;font-weight:700;border:3px solid ${dark ? '#FF6B5A' : '#06120B'};color:${dark ? '#FF6B5A' : '#06120B'};padding:10px 16px">${c.tag}</span></div>
${c.headline ? `<h1 style="margin:56px 0 0;font-weight:900;font-size:${c.headlineSize || 124}px;line-height:.86;letter-spacing:-.045em;text-transform:uppercase">${c.headline}</h1>` : ''}
${order}${rows}
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div style="font-weight:900;font-size:50px;text-transform:uppercase;letter-spacing:-.02em">Answer below 👇</div><div class="mono" style="display:flex;align-items:center;gap:16px;font-size:26px;font-weight:700"><div style="width:88px;height:88px;background:${dark ? '#0B110E' : '#13221A'};display:grid;place-items:center">${MARK}</div>tdko.app</div></div>
</div></body></html>`;
}
(async () => { fs.mkdirSync(out, { recursive: true }); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const c of spec) { const h = card(c); fs.writeFileSync(path.join(out, c.slug + '.html'), h); await p.setContent(h); await p.waitForTimeout(200);
    const over = await p.evaluate(() => { const r = document.body.firstElementChild; return r.scrollHeight > r.clientHeight + 2; }); if (over) console.log('WARNING: content overflows', c.slug);
    await p.screenshot({ path: path.join(out, c.slug + '.png') }); console.log('made', c.slug); }
  await b.close(); })();
