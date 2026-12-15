
/* Counter Attack question drawing, copied from counter-attack.src.html by make_mp.py */
window.CAX=(function(){
const esc = s => String(s==null?'':s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
/* guess the player: club history in order, each club as our own plain shield in its colours (the same crest as Cup Run) */
function crest(t){ const a=t.c1, b=t.c2, light=(h=>{ const n=parseInt(h.slice(1),16); return ((n>>16)*299+((n>>8)&255)*587+(n&255)*114)/1000>150; })(a);
  return `<svg class="crest" viewBox="0 0 26 30" aria-hidden="true"><path d="M2 2h22v12c0 7-5 11-11 14C7 25 2 21 2 14z" fill="${a}" stroke="${b}" stroke-width="2"/><path d="M2 20c3 0 8-1 22-6v0c0 6-5 10-11 14C8 26 3 23 2 20z" fill="${b}" opacity=".35"/>
    <text x="13" y="15" text-anchor="middle" font-family="IBM Plex Mono,monospace" font-weight="600" font-size="7" fill="${light?'#0E1712':'#fff'}">${esc(t.code)}</text></svg>`; }
function clubCard(cs,part){
  const ag=cs.some(c=>c.a!=null);   /* league apps (goals) on the right, from the Wikipedia infobox (owner, 14 Dec 2026) */
  return `<ol class="cc${ag?' ag':''}">${ag?'<li class="cch"><span></span><b>Apps (Gls)</b></li>':''}${cs.map((c,k)=>`<li${c.loan?' class="ln"':''}>${crest(c)}<span>${esc(c.n)}${c.loan?' <small>(loan)</small>':''}</span>${ag?`<b>${c.a!=null?c.a+' ('+c.g+')':''}</b>`:''}</li>`).join('')}${part?`<li class="cpart">${esc(String(part))} only</li>`:''}</ol>`;
}
/* who scored? an illustrated freeze frame that plays the last pass and the finish, then holds. The dots are our drawing
   (the card says so); the match, minute, score, teams, keeper and how the goal went in are sourced. */
function ffCard(f){
  const dot=(p,fill,line,id)=>`<circle ${id?`id="${id}" `:''}cx="${p[0]}" cy="${p[1]}" r="6.5" fill="${fill}" stroke="${line}" stroke-width="2"/>`;
  const [sn,s1,s2]=f.shoot, [dn,d1,d2]=f.defend;
  return `<div class="ffw"><svg class="ff" id="ff" viewBox="0 0 340 172" role="img" aria-label="Illustration of the goal">
    <rect width="340" height="172" fill="#1F7A45"/>${[0,1,2,3].map(k=>`<rect y="${k*44}" width="340" height="22" fill="#000" opacity=".06"/>`).join('')}
    <g fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="2"><rect x="134" y="-6" width="72" height="8" stroke-width="3"/><rect x="110" y="1" width="120" height="33"/><rect x="58" y="1" width="224" height="111"/><path d="M134 112 A44 44 0 0 0 206 112"/><circle cx="170" cy="76" r="1.6" fill="#fff"/></g>
    <path id="ffpath" fill="none" stroke="#FFE066" stroke-width="2" stroke-dasharray="5 5" opacity="0"/>
    ${f.dfn.map(p=>dot(p,d1,d2)).join('')}${f.att.map(p=>dot(p,s1,s2)).join('')}
    ${dot(f.passer,s1,s2)}${dot(f.kp,'#E8F04A','#0E1712','ffk')}${dot(f.s0,s1,s2,'ffs')}
    <circle id="ffr" r="12" fill="none" stroke="#fff" stroke-width="2.2" cx="${f.s0[0]}" cy="${f.s0[1]}"/>
    <text x="334" y="166" text-anchor="end" font-family="IBM Plex Mono,monospace" font-size="8" letter-spacing=".08em" fill="#fff" opacity=".75">ILLUSTRATION</text>
    <circle id="ffb" r="3.4" fill="#fff" stroke="#0E1712" stroke-width="1.2" cx="${f.passer[0]}" cy="${f.passer[1]}"/>
  </svg>
  <div class="ffl"><span>${esc(f.comp)} · ${esc(f.city)} · ${f.year}</span><span>${esc(f.min)} · ${esc(f.score)}</span></div>
  <div class="ffk"><span><i style="background:${s1};border-color:${s2}"></i>${esc(sn)}</span><span><i style="background:${d1};border-color:${d2}"></i>${esc(dn)}</span><span><i style="background:#E8F04A;border-color:#0E1712"></i>${esc(f.keeper)}</span></div></div>`;
}
let ffRaf = 0;
function playFF(f){
  cancelAnimationFrame(ffRaf);
  const b=document.getElementById('ffb'), s=document.getElementById('ffs'), r=document.getElementById('ffr'), path=document.getElementById('ffpath'); if(!b) return;
  const [px,py]=f.passer, [ax,ay]=f.s0, [sx,sy]=f.s1, [tx,ty]=f.target;
  const cx = f.pass_==='cross' ? (px+sx)/2 + (sx>170?-30:30) : (px+sx)/2, cy = f.pass_==='cross' ? Math.min(py,sy)-40 : (py+sy)/2;   // a cross bends, a pass runs straight
  path.setAttribute('d', `M${px} ${py} Q${cx} ${cy} ${sx} ${sy}`);
  const T=[1100, 600, 1100, 500], L=T.reduce((a,b)=>a+b), t0=performance.now();
  const ease=k=>k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2, set=(el,x,y)=>{ el.setAttribute('cx',x); el.setAttribute('cy',y); };
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const step=now=>{
    let e = still ? T[0] : (now-t0) % L, x, y;
    if(e < T[0]){ const k=ease(e/T[0]); x=(1-k)*(1-k)*px+2*(1-k)*k*cx+k*k*sx; y=(1-k)*(1-k)*py+2*(1-k)*k*cy+k*k*sy; set(s, ax+(sx-ax)*k, ay+(sy-ay)*k); path.setAttribute('opacity', .9); }
    else if((e-=T[0]) < T[1]){ const k=ease(e/T[1]); x=sx+(tx-sx)*k; y=sy+(ty-sy)*k; set(s,sx,sy); }
    else { x=tx; y=ty; set(s,sx,sy); if(e-T[1] > T[2]) path.setAttribute('opacity', 0); }
    set(b,x,y); set(r, +s.getAttribute('cx'), +s.getAttribute('cy'));
    if(!still) ffRaf=requestAnimationFrame(step);
  };
  ffRaf=requestAnimationFrame(step);
}
function matchCard(c){
  return `<div class="mc"><div class="mch"><span>${esc(c.comp)}</span><span>${esc(c.venue)}</span></div>
    <div class="mcs"><b>?</b><strong>${esc(c.score)}</strong><b>?</b></div><p class="mcn">${esc(c.note)}</p>
    <ol class="mce">${c.events.map(e=>`<li class="${e[1]}"><span>${esc(e[0])}</span><i aria-hidden="true"></i>${esc(e[2])}</li>`).join('')}</ol></div>`;
}
function keys(q){
  if(q.type==='tf') return `<div class="keys tf"><button class="key" data-v="true" type="button">True</button><button class="key" data-v="false" type="button">False</button></div>`;
  if(q.type==='pick') return `<div class="keys pk">${q.opts.map((o,k)=>`<button class="key" data-v="${k}" type="button">${esc(o)}</button>`).join('')}</div>`;
  if(q.type==='letter') return `<div class="keys az">${'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').map(l=>`<button class="key" data-v="${l}" type="button">${l}</button>`).join('')}</div>`;
  return `<div class="npv" id="npv">&nbsp;</div><div class="keys np">${'123456789'.split('').map(n=>`<button class="key" data-n="${n}" type="button">${n}</button>`).join('')}
    <button class="key dim" data-n="del" type="button">Del</button><button class="key" data-n="0" type="button">0</button><button class="key go" data-n="ok" type="button">Go</button></div>`;
}

return { crest, clubCard, ffCard, playFF, matchCard, keys, stop: () => cancelAnimationFrame(ffRaf) };
})();
/* The Daily Kick Off · Multiplayer (Phase 1). One script for the phone page (multiplayer.html) and the TV page (tv.html).
   The server owns the clock and every result; this file only sends actions and draws the view it is given. */
(function () {
  'use strict';
  const TV = document.body.dataset.mp === 'tv';
  const $ = s => document.querySelector(s);
  const app = $('#mp');
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const GAMES = { fb: 'Fast Break', ca: 'Counter Attack', wtb: "Who's That Baller", cs: 'Clean Sweep', rh: 'Ranked Highly' };
  // game titles styled as on the Daily Puzzles page: condensed capitals, second word in the accent colour
  const TT = { fb: ['Fast', 'Break'], ca: ['Counter', 'Attack'], wtb: ["Who's That", 'Baller'], cs: ['Clean', 'Sweep'], rh: ['Ranked', 'Highly'] };
  const GT = g => `<span class="gt">${TT[g][0]} <i>${TT[g][1]}</i></span>`;
  /* the other daily games, shown locked so hosts can see what's coming (owner, 13 Dec 2026) */
  const TGON = () => !!store.get('tdko-tester');   // Counter Attack and 10-player rooms: Training Ground only until go live (owner, 15 Dec 2026)
  const SOON = [['Squad','Goals'],['Link Up','Play'],['In The','Mixer'],['Offside',''],['Top','Four'],['Tiki-Taka','-Toe'],['Shirt','Swap'],['Cup','Run']];
  const LOCKED = () => (TGON() ? SOON : [['Counter','Attack'], ...SOON]).map(([a, b]) => `<div class="game soon" aria-disabled="true"><div class="gh"><label><span class="lkbox">${LOCK}</span><span class="gt">${a}${b.startsWith('-') ? '' : ' '}<i>${b}</i></span></label><span class="lk">Soon</span></div></div>`).join('');
  const LAUNCH = Date.UTC(2026, 10, 30);  // Multiplayer opens to everyone at UK midnight on 30 Nov 2026 (the server checks too)
  const DESC = { fb: "You all get the same question and the same 10-second clock. A right answer scores 100, plus up to 50 more the quicker you are. When the clock hits zero, the next question starts.",
    ca: "Hard questions, typed out letter by letter on every phone at once. When it finishes you have 10 seconds: true or false, pick one, the first letter, or a year. A right answer scores 100, plus up to 50 more the quicker you are.",
    wtb: "A new clue about the mystery player appears every 10 seconds. Name him on the first clue for 1,000, with 100 less for each clue after. Guess as often as you like; his surname is enough, his first name isn't.",
    cs: "Name the players on the list before anyone else does. Each name is worth 1,000 at the start, dropping to 100 as the clock runs down, and once a name is taken it's gone.",
    rh: "Call higher or lower before the 10 seconds run out. A right call scores up to 100, more the quicker you are; a wrong one puts you out of the round. It starts easy and gets harder." };
  const INFO = new Set(); // games whose details are open in the lobby
  const SHUT = new Set(['players', 'quiz']); // lobby sections the viewer has collapsed; both start collapsed (owner, 6 Dec 2026), tap a heading to open
  const ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 6l4.5 4.5L12.5 6"/></svg>';
  const sec = (id, title, body, foot = '') => `<section class="card fold${SHUT.has(id) ? ' shut' : ''}"><h3 class="sech"><button type="button" data-a="sec" data-s="${id}" aria-expanded="${!SHUT.has(id)}">${title}${ARROW}</button></h3>${SHUT.has(id) ? '' : body}${foot}</section>`;
  const infoBtn = g => `<button class="info" type="button" data-a="info" data-g="${g}" aria-expanded="${INFO.has(g)}" aria-controls="d-${g}" aria-label="${INFO.has(g) ? 'Hide' : 'Show'} how ${GAMES[g]} works"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 6l4.5 4.5L12.5 6"/></svg></button>`;
  const infoBox = g => INFO.has(g) ? `<div class="gdesc" id="d-${g}"><p>${DESC[g]}</p><button class="link" type="button" data-a="info" data-g="${g}">Hide details ▴</button></div>` : '';
  const fmt = n => (n || 0).toLocaleString('en-GB');
  const LENS = { fb: { s: 10, m: 15, l: 20, u: 'questions' }, ca: { s: 5, m: 10, l: 15, u: 'questions' }, wtb: { s: 1, m: 3, l: 5, u: 'players' }, cs: { s: 1, m: 3, l: 5, u: 'lists' }, rh: { s: 1, m: 3, l: 5, u: 'rounds' } };
  // rough running time in seconds, from the engine's clocks plus kick-offs, reveals and host taps (Clean Sweep's clock grows with the number of players)
  const EST = (g, l, n) => { const k = LENS[g][l];
    if (g === 'fb') return 5 + k * 10;
    if (g === 'ca') return 5 + k * 18;
    if (g === 'wtb') return k * 90;
    if (g === 'cs') return k * (20 + (n >= 6 ? 150 : n >= 4 ? 120 : 90));
    return k * 70; };
  const MIN = s => `${Math.max(1, Math.round(s / 60))} min`;
  const TOTAL = (games, n) => games.reduce((a, x) => a + EST(x.g, x.len, n) + 15, 0);
  const LN = { s: 'Short', m: 'Standard', l: 'Long' };
  const store = { get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }, del(k) { try { localStorage.removeItem(k); } catch (e) {} } };
  let pid = TV ? 'tv' : store.get('tdko-mp-pid');
  if (!pid) { pid = 'p-' + (crypto.randomUUID ? crypto.randomUUID() : (Date.now().toString(36) + Math.random().toString(36).slice(2))).replace(/[^A-Za-z0-9-]/g, '').slice(0, 40); store.set('tdko-mp-pid', pid); }
  let pend = null; const qkey = () => V && V.game ? [V.round, V.gi, V.game.type, V.game.n, V.game.i, V.game.qn, V.game.cur && V.game.cur.n].join('|') : '';
  let code = null, V = null, offset = 0, polls = 0, timer = null, busy = false, flash = '', flashSeen = '', flashAt = 0, draftKey = '', typed = '';

  const now = () => Date.now() + offset;
  // the TV never scrolls: scale up to fill the screen, then shrink the whole page until it fits
  let fitT = 0;
  function tvFit() {
    if (!TV) return; const R = document.documentElement, H = () => Math.max(R.scrollHeight, document.body.scrollHeight);
    R.style.setProperty('--z', Math.max(1, Math.min(2.4, innerWidth / 760, innerHeight / 500)).toFixed(2));
    let f = 1; R.style.setProperty('--fit', 1);
    // in a game: spread the screen out vertically (never past the screen) so it isn't all packed into the top half
    const ig = $('.tvgame.ingame'); R.style.setProperty('--sp', 1);
    if (ig) { const want = innerHeight * .84; let lo = 1, hi = 2.6;
      const B = () => Math.max(ig.getBoundingClientRect().bottom, ...[...ig.querySelectorAll('*')].map(e => e.getBoundingClientRect().bottom));
      if (B() < want) { for (let i = 0; i < 8; i++) { const m = (lo + hi) / 2; R.style.setProperty('--sp', m.toFixed(3)); if (B() <= want) lo = m; else hi = m; } R.style.setProperty('--sp', lo.toFixed(3)); } }
    for (let i = 0; i < 6 && H() > innerHeight + 1; i++) { f = Math.max(.4, f * innerHeight / H() * .99); R.style.setProperty('--fit', f.toFixed(3)); }
    if (ig) { const B = () => Math.max(...[...ig.querySelectorAll('*')].map(e => e.getBoundingClientRect().bottom)); for (let i = 0; i < 4 && B() > innerHeight * .9; i++) { f = Math.max(.4, f * innerHeight * .89 / B()); R.style.setProperty('--fit', f.toFixed(3)); } }  // a busy screen still keeps some space below
    clearTimeout(fitT); fitT = setTimeout(() => { if (H() > innerHeight + 1) tvFit(); }, 400); // fonts and images can land late
  }
  // phones: the screens between rounds and games shrink to fit, so Ready is always on screen without scrolling
  function phoneFit() {
    if (TV || !V) return; const R = document.documentElement, g = V.game, mp = $('#mp');
    const on = V.phase === 'between' || V.phase === 'tiebreak' || (V.phase === 'game' && g && g.step === 'reveal' && g.wait);
    R.style.setProperty('--pfit', 1);
    if (on) { const need = mp.offsetHeight + 8; if (need > innerHeight) R.style.setProperty('--pfit', Math.max(.6, innerHeight / need * .99).toFixed(3)); }
    // the site's header and footer stay on the page, but each new screen of a quiz lands on the game itself
    const key = V.phase === 'lobby' ? 'lobby' : [V.phase, V.gi, g && g.type, g && g.n, g && g.step].join('|');
    if (key !== landKey) { landKey = key; if (V.phase !== 'lobby') scrollTo(0, Math.max(0, mp.getBoundingClientRect().top + scrollY - 6)); }
  }
  let landKey = '', waitT = 0;
  if (!TV) addEventListener('resize', () => phoneFit());
  if (TV) { tvFit(); addEventListener('resize', tvFit); if (document.fonts) document.fonts.ready.then(tvFit); }
  async function call(path, body) {
    const opt = body ? { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) } : {};
    const r = await fetch('/api/mp/' + path, opt); let j = {};
    try { j = await r.json(); } catch (e) { j = { error: 'Connection problem. Trying again…' }; }
    if (j.view) { offset = j.view.now - Date.now(); V = j.view; }
    return { ok: r.ok, ...j };
  }
  function go(c) { app.classList.remove('autohost'); code = c; lastSig = ''; if (TV && !(history.state && history.state.tv === c)) { history.replaceState(null, '', '/tv.html'); history.pushState({ tv: c }, '', '/tv.html?c=' + c); } if (!TV) { store.set('tdko-mp-code', c); history.replaceState(null, '', '/multiplayer.html?c=' + c); } poll(); }
  async function poll() {
    clearTimeout(timer); if (!code) return;
    try {
      const r = await call(`state?code=${code}&pid=${encodeURIComponent(pid)}${polls++ % 4 === 0 ? '&ping=1' : ''}`);
      if (r.error && !r.view) { if (r.ok === false && /exist|finished/.test(r.error)) { leave(r.error); return; } flash = r.error; }
      else if (Date.now() - flashAt > 4000) flash = '';   // messages stay up for at least 4 seconds
    } catch (e) { flash = 'Connection lost. Reconnecting…'; }
    draw();
    // in a question, every second counts (900 ms; the TV, which only shows, 1.2 s); the lobby, between rounds and full time can be slower
    const busy = V && V.phase === 'game' || V && (V.phase === 'countdown' || V.phase === 'wheel');
    timer = setTimeout(poll, document.hidden ? 2500 : busy ? (TV ? 1200 : 900) : (V && V.phase === 'between' || V && V.phase === 'tiebreak' ? 1300 : 1800));
  }
  async function send(a, answer) {
    if (busy && !answer) return; busy = true;
    try { const r = await call('act', { code, pid, ...a }); flash = r.error || ''; if (r.error && answer) pend = null; }
    catch (e) { flash = 'Connection problem. Try again.'; if (answer) pend = null; }
    busy = false; draw();
  }
  function leave(msg) { clearTimeout(timer); code = null; V = null; lastSig = ''; if (TV && new URLSearchParams(location.search).get('c')) history.replaceState(null, '', '/tv.html'); if (!TV) { store.del('tdko-mp-code'); history.replaceState(null, '', '/multiplayer.html'); } home(msg); tvHome(); chatSync(); }

  // ---------- small parts ----------
  const me = () => V && V.players.find(p => p.pid === pid);
  const inPlay = () => V.players.filter(p => !p.w);
  // Training Ground: "Test as paid" switch (until sign-in and payments exist)
  // TDKO Pro options are shown to everyone, locked and badged coming soon (3 Dec 2026); only Training Ground testers can switch them on
  const PRO_UI = () => true;   // from 3 Dec 2026 everyone sees the locked Pro options, badged coming soon
  // The host pass only goes with the request while this device is in the Training Ground: those quizzes are left out of the
  // Performance numbers. Out of the Training Ground every quiz counts, whoever hosts it.
  const TGPASS = () => store.get('tdko-tester') ? store.get('tdko-mp-pass') : null;
  const PAID = () => store.get('tdko-tester') && store.get('tdko-paid-test') === '1';
  const LOCK = '<svg class="lk" viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M7 10V7a5 5 0 0 1 10 0v3M5 10h14v11H5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>';
  const PERKS = { host20: ['Host bigger quizzes', 'Run a quiz for up to 20 players, and choose whether you play or just host. Perfect for pub quiz nights.'],
    teams6: ['More teams', 'Split the room into up to 6 teams.'] };
  /* free-account features (owner, 15 Dec 2026): a guest host who taps one is asked to sign in, which is free */
  const ACCT = { ca: ['Counter Attack', 'Sign in with a free account to host Counter Attack.'], host10: ['Up to 10 players', 'Sign in with a free account to host up to 10 players.'] };
  function signIn(k) {
    const [h, t] = ACCT[k];
    const m = document.createElement('div'); m.className = 'upsell'; m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true');
    m.innerHTML = `<div class="upbox"><span class="eb">Free account</span><h2>${esc(h)}</h2><p>${esc(t)} Then host a new quiz.</p>
      <a class="btn big" href="account.html">Sign in</a><button class="btn ghost" id="upx" type="button">Not now</button></div>`;
    document.body.appendChild(m);
    const close = () => m.remove(); m.onclick = e => { if (e.target === m) close(); };
    m.querySelector('#upx').onclick = close; m.querySelector('#upx').focus();
  }
  const ACCT_OK = () => V && (V.acct || V.pro);
  // a paid feature that a free player tries to use: say what it is and how to get it
  function upsell(k) {
    const [h, t] = PERKS[k] || ['A TDKO Pro feature', ''];
    const m = document.createElement('div'); m.className = 'upsell'; m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true');
    m.innerHTML = `<div class="upbox"><span class="eb">${LOCK} TDKO Pro <span class="soon">Coming soon</span></span><h2>${esc(h)}</h2><p>${esc(t)}</p>
      <ul class="upl"><li>Every past puzzle</li><li>Your stats, streaks and leaderboards on every device</li><li>Extra Time to save a streak</li><li>Unlimited Multiplayer, up to 20 players</li></ul>
      <button class="btn big" id="upx">Got it</button>
      ${store.get('tdko-tester') ? '<p class="note">Training Ground: to try these now, switch "Test as" to TDKO Pro on the Training Ground page.</p>' : ''}</div>`;
    document.body.appendChild(m);
    const close = () => m.remove(); m.onclick = e => { if (e.target === m) close(); };
    m.querySelector('#upx').onclick = close; m.querySelector('#upx').focus();
  }
  const sideName = id => (V.sides.find(s => s.id === id) || {}).name || (V.players.find(p => p.pid === id) || {}).name || '?';
  const mySide = () => V && (V.mode === 'teams' ? (me() || {}).side : pid);
  const secs = until => Math.max(0, Math.ceil((until - now()) / 1000));
  const bar = (until, total) => `<div class="clock" data-until="${until}" data-total="${total}"><i style="width:${Math.max(0, Math.min(100, (until - now()) / total * 100))}%"></i></div>`;
  const cd = until => `<span class="secs" data-until="${until}">${secs(until)}</span>`;
  const teamCls = id => V.mode === 'teams' ? ' t-' + esc(id) : '';
  // big rooms: tables during the quiz show the top places (and you, if you're further down) so nothing scrolls
  const TOPN = () => TV ? 12 : 5;
  function cut(lis, rows) {
    if (rows.length <= TOPN() + 1) return lis.join('');
    const keep = lis.filter((_, i) => i < TOPN() || rows[i].id === mySide()), more = rows.length - keep.length;
    return keep.join('') + `<li class="more"><span class="nm">+ ${more} more</span></li>`;
  }
  function standings(pointsOf) {
    const tw = V.tb && V.tb.winner;
    return V.sides.slice().sort((a, b) => (pointsOf(b.id) - pointsOf(a.id)) || ((b.id === tw) - (a.id === tw)) || ((V.correct[b.id] || 0) - (V.correct[a.id] || 0)));
  }
  function table(title) {
    const rows = standings(id => V.quiz[id] || 0);
    const tw = V.tb && V.tb.winner, pos = s => rows.findIndex(x => (V.quiz[x.id] || 0) === (V.quiz[s.id] || 0) && (V.correct[x.id] || 0) === (V.correct[s.id] || 0) && (x.id === tw) === (s.id === tw)) + 1;
    return `<section class="card"><h3>${esc(title)}</h3><ol class="table">${rows.map((s, i) => `<li class="${s.id === mySide() ? 'me' : ''}${teamCls(s.id)}"><span class="pos">${i && pos(s) === pos(rows[i - 1]) ? '=' : pos(s)}</span><span class="nm">${esc(s.name)}</span><b>${fmt(V.quiz[s.id])}</b></li>`).join('')}</ol></section>`;
  }
  function hostBar() {
    if (TV || !V.isHost || V.phase !== 'game') return '';
    return `<div class="hostbar"><button data-a="pause">${V.game && V.game.paused ? 'Resume' : 'Pause'}</button><button data-a="skip">Skip</button><button data-a="end">End quiz</button></div>`;
  }
  function log(g) {
    if (!g.log || !g.log.length) return '';
    return `<ul class="log">${g.log.slice().reverse().map(l => `<li class="${l.t}"><b>${esc(l.who || sideName(l.side))}</b> ${l.t === 'right' ? '✓ ' + esc(l.text) + (l.pts ? ` <em>+${fmt(l.pts)}</em>` : '') : l.t === 'wrong' ? '✗ ' + esc(l.text) : l.t === 'dup' ? esc(l.text) + ' · already found' : l.t === 'time' ? 'ran out of time' : l.t === 'skip' ? 'skipped' : 'nobody got it'}</li>`).join('')}</ul>`;
  }

  // ---------- screens ----------
  function home(msg, joinOpen) {
    app.classList.remove('autohost');
    // the old Multiplayer landing page is gone (6 Dec 2026): Host and Join live in the home page's Multiplayer menu.
    // Anything that would show it (Leave, a wrong code, a failed or cancelled host, an empty visit) goes back there, carrying any message.
    if (!TV && Date.now() >= LAUNCH && !/[?&]host=1/.test(location.search) && location.hash !== '#host') {
      clearTimeout(timer); try { sessionStorage.setItem('tdko-mp-msg', JSON.stringify({ m: msg || '', j: !!joinOpen })); } catch (_) {}
      app.innerHTML = ''; location.replace('./#mpmenu'); return; }
    if (TV) {
      app.innerHTML = `<section class="tvjoin"><h1>The Daily Kick Off <i>on the TV</i></h1><p>Type the 4-letter room code from the host's phone.</p>
        <form id="tvf"><input id="tvc" maxlength="4" autocapitalize="characters" autocomplete="off" placeholder="CODE"><button>Show quiz</button></form><p class="err">${esc(msg || '')}</p></section>`;
      $('#tvf').onsubmit = e => { e.preventDefault(); const c = $('#tvc').value.trim().toUpperCase(); if (/^[A-Z]{4}$/.test(c)) go(c); };
      return;
    }
    app.innerHTML = `<section class="hero"><span class="eb">Multiplayer</span><h1>Play <i>together</i></h1><p class="lede">${PAID() ? 'Host up to 20 players, each on their own phone.' : 'Play with up to five friends, each on your own phone.'} Host a quiz, share your room code so they can join, then kick off. Got a TV? <b>Make it a watch party:</b> open <b>tdko.app/tv</b> on it and type in your room code.</p></section>
      <section class="card" id="hostcard"><button class="btn big" id="host">Host a quiz</button></section>
      <section class="card" id="joincard"><button class="btn big" id="joinbtn" type="button" aria-expanded="${joinOpen ? 'true' : 'false'}" aria-controls="jf">Join a quiz</button><form id="jf" class="row"${joinOpen ? '' : ' hidden'}><input id="jc" maxlength="4" autocapitalize="characters" autocomplete="off" placeholder="CODE" aria-label="Room code"><button class="btn">Join</button></form></section>
      <p class="mplinks"><a href="how-to-host.html">How to host</a><a href="faq.html#multiplayer">FAQ</a></p><p class="err">${esc(msg || '')}</p>`;
    const askPass = m => {
      $('#hostcard').innerHTML = `<p class="lede">Multiplayer is in the Training Ground for now. Enter your Training Ground code to host. Anyone can join with a room code.</p>
        <form id="pf" class="row"><input id="pc" autocapitalize="characters" autocomplete="off" spellcheck="false" placeholder="TDKO-XXXXX" aria-label="Training Ground code"><button class="btn">Unlock</button></form><p class="err">${esc(m || '')}</p>`;
      $('#pf').onsubmit = async e => { e.preventDefault();
        try { const r = await fetch('/api/tester', { headers: { 'x-tdko-tester': $('#pc').value.trim().toUpperCase() } }); const j = await r.json();
          if (!j.pass) return askPass("That code isn't right."); store.set('tdko-mp-pass', j.pass); store.set('tdko-tester', Date.now() >= LAUNCH ? '4' : '3'); home(); } catch (_) { askPass('Could not check the code. Try again.'); } };
    };
    // all pitches full: a holding screen that tries again every 20 seconds and opens the room as soon as one's free
    const holding = pass => {
      clearTimeout(waitT); let n = 20;
      $('#hostcard').innerHTML = `<div class="busy"><span class="eb">Busy kick-off</span><h2>All our pitches are full</h2><p>Hang tight. We'll start your room as soon as one's free. Keep this page open; there's no need to refresh.</p>
        <p class="busyn" aria-live="polite">Trying again in <b id="busys">20</b>s</p><button class="link" id="busyx" type="button">Cancel</button><p class="note">Already got a room code from a friend? Joining works as normal: <a href="./#mpmenu">join from the Multiplayer menu</a>.</p></div>`;
      $('#busyx').onclick = () => { clearTimeout(waitT); home(); };
      const tick = async () => { const el = $('#busys'); if (!el) return;   // left the screen: stop
        if (--n > 0) { el.textContent = n; waitT = setTimeout(tick, 1000); return; }
        el.parentNode.innerHTML = 'Checking for a free pitch…'; await tryHost(pass, true); };
      waitT = setTimeout(tick, 1000);
    };
    const tryHost = async (pass, retry) => {
      const r = await call('create', { pid, pass, paid: PAID() });
      if (r.code) { clearTimeout(waitT); go(r.code); }
      else if (r.busy) { if (!retry || $('#busys') || $('.busy')) holding(pass); }
      else if (r.needPass) { store.del('tdko-mp-pass'); askPass(r.error); } else home(r.error); };
    $('#host').onclick = async () => { const pass = TGPASS(); if (!pass && Date.now() < LAUNCH) return askPass(); tryHost(pass); };
    $('#joinbtn').onclick = () => { const f = $('#jf'), open = f.hidden; f.hidden = !open; $('#joinbtn').setAttribute('aria-expanded', String(open)); if (open) $('#jc').focus(); };
    $('#jf').onsubmit = async e => { e.preventDefault(); const c = $('#jc').value.trim().toUpperCase(); if (!/^[A-Z]{4}$/.test(c)) return home('That code needs 4 letters.', true); join(c); };
    // the home page's Multiplayer menu links here with #host (start hosting straight away) or #join (code box open)
    // the home page's Multiplayer menu links here with ?host=1 (or #host): go straight to setting up a room, showing only that,
    // never the Host/Join page in between. Any error comes back to the normal page with the message.
    const sp = new URLSearchParams(location.search), wantHost = sp.get('host') === '1' || location.hash === '#host', wantJoin = sp.get('join') === '1' || location.hash === '#join';
    if (wantHost || wantJoin) history.replaceState(null, '', location.pathname);
    if (wantHost) { app.classList.add('autohost'); $('#hostcard').innerHTML = `<div class="busy"><span class="eb">Host a quiz</span><h2>Setting up your room…</h2><p>Your room code will be ready in a moment.</p></div><button class="btn big" id="host" hidden>Host a quiz</button>`;
      $('#host').onclick = async () => { const pass = TGPASS(); if (!pass && Date.now() < LAUNCH) { app.classList.remove('autohost'); return askPass(); } tryHost(pass); };
      $('#host').click(); }
    else if (wantJoin && $('#jf').hidden) $('#joinbtn').click();
  }
  async function join(c, quiet) {
    const r = await call('join', { code: c, pid });
    if (r.view) { if (r.error) flash = r.error; go(c); } else { if (quiet) store.del('tdko-mp-code'); home(quiet ? '' : r.error, !quiet); }
  }

  function lobby() {
    const host = V.isHost, link = `tdko.app/m/${V.code}`;
    const games = V.config.games, on = g => games.find(x => x.g === g);
    const np = Math.max(2, inPlay().length), cap = V.cap || 6, qt = `The quiz${games.length ? ` <small>about ${MIN(TOTAL(games, np))}</small>` : ''}`;   // the quiz length sits in the heading, like Players' count
    const pl = p => `<li class="${p.pid === pid ? 'me' : ''}${teamCls(p.side)}">${p.here ? '' : '<span class="away">away</span>'}<span class="nm">${esc(p.name)}</span>${p.pid === V.host ? `<em>${p.w ? 'quiz master' : 'host'}</em>` : ''}
        ${host && !TV && V.mode === 'teams' ? `<button class="mini" data-a="team" data-p="${esc(p.pid)}">Move</button>` : ''}${host && !TV && p.pid !== V.host ? `<button class="mini x" data-a="kick" data-p="${esc(p.pid)}" aria-label="Remove ${esc(p.name)}">✕</button>` : ''}</li>`;
    const players = V.mode === 'teams'
      ? V.teams.map(t => `<div class="team t-${esc(t.id)}"><h4>${esc(t.name)}${host && !TV ? ` <button class="mini" data-a="teamname" data-t="${esc(t.id)}">Rename</button>` : ''}</h4><ul class="people">${V.players.filter(p => p.side === t.id).map(pl).join('') || '<li class="empty">Nobody yet</li>'}</ul></div>`).join('') + (V.players.some(p => p.w) ? `<ul class="people">${V.players.filter(p => p.w).map(pl).join('')}</ul>` : '')
      : `<ul class="people">${V.players.map(pl).join('')}</ul>`;
    if (TV) {
      app.innerHTML = `<section class="tvlobby"><div class="big-code"><span>Join at</span><b>${esc(link)}</b><span>or tdko.app → Multiplayer → code</span><strong>${esc(V.code)}</strong></div>
        <div class="tvpeople"><h2>${inPlay().length} of ${cap} in</h2>${players}<p class="tvgames">${games.map(x => GT(x.g)).join('')}</p><p class="tvlen">${games.length ? `Quiz length: about ${MIN(TOTAL(games, np))}` : ''}</p></div></section>`;
      return;
    }
    const tb = n => `<button data-a="mode" data-m="teams" data-n="${n}" class="${V.mode === 'teams' && V.teams.length === n ? 'on' : ''}">${n} teams</button>`;
    const more = V.pro ? [4, 5, 6].map(tb).join('') : !PRO_UI() ? '' : `<button class="locked" data-a="locked" data-f="teams6">${LOCK} 4–6 teams</button>`;
    const playOpt = !PRO_UI() && !V.pro ? '' : V.pro ? `<label class="chatopt"><input type="checkbox" data-a="play" ${(me() || {}).w ? '' : 'checked'}> <span><b>I'm playing too</b><small>Untick to run the quiz as quiz master. Up to 20 players can then join.</small></span></label>`
      : `<button class="chatopt locked" data-a="locked" data-f="host20">${LOCK} <span><b>Host only, up to 20 players</b><small>Run the quiz without playing. TDKO Pro</small></span></button>`;
    const acctOpt = V.acct || V.pro || !TGON() ? '' : `<button class="chatopt locked" data-a="acct" data-f="host10">${LOCK} <span><b>Up to 10 players</b><small>Free account</small></span></button>`;
    const cfg = host ? `${sec('players', `Players <small>${inPlay().length} of ${cap}</small>`, `${acctOpt}${playOpt}<div class="seg wide"><button data-a="mode" data-m="solo" class="${V.mode === 'solo' ? 'on' : ''}">Everyone for themselves</button>${tb(2)}${tb(3)}${more}</div>
        ${V.mode === 'teams' ? '<button class="mini" data-a="shuffle">Shuffle teams</button>' : ''}${players}
        <label class="chatopt"><input type="checkbox" data-a="chat" ${V.chatOn !== false ? 'checked' : ''}> <span><b>Quick chat</b><small>Tap-to-send messages and emoji during the quiz</small></span></label>`)}
      ${sec('quiz', qt, `${Object.keys(GAMES).map(g => { const x = on(g);
        if (g === 'ca' && !TGON()) return '';
        if (g === 'ca' && !ACCT_OK()) return `<button class="game soon acct" type="button" data-a="acct" data-f="ca"><div class="gh"><span class="lbl"><span class="lkbox">${LOCK}</span>${GT(g)}</span><span class="lk">Sign in</span></div></button>`;
        return `<div class="game ${x ? 'on' : ''}"><div class="gh"><label><input type="checkbox" data-a="g" data-g="${g}" ${x ? 'checked' : ''}> ${GT(g)}</label>${infoBtn(g)}</div>${infoBox(g)}
        <div class="seg">${['s', 'm', 'l'].map(l => `<button data-a="len" data-g="${g}" data-l="${l}" class="${x && x.len === l ? 'on' : ''}" ${x ? '' : 'disabled'}>${LN[l]}<small>${LENS[g][l]} ${LENS[g][l] === 1 ? LENS[g].u.slice(0, -1) : LENS[g].u}</small><small class="t">about ${MIN(EST(g, l, np))}</small></button>`).join('')}</div></div>`; }).join('')}${LOCKED()}`)}`
      : `${sec('players', `Players <small>${inPlay().length} of ${cap}</small>`, players)}${sec('quiz', qt, `<ol class="plan">${games.map(x => `<li><div class="gh"><span>${GT(x.g)}<small class="pm">${LN[x.len]}, ${LENS[x.g][x.len]} ${LENS[x.g][x.len] === 1 ? LENS[x.g].u.slice(0, -1) : LENS[x.g].u} · about ${MIN(EST(x.g, x.len, np))}</small></span>${infoBtn(x.g)}</div>${infoBox(x.g)}</li>`).join('')}</ol>`)}<p class="note wait">Waiting for the host to kick off.</p>`;
    app.innerHTML = `<section class="codebox"><span class="eb">Room code</span><strong>${esc(V.code)}</strong>
        <button class="btn ghost" id="share">Share invite</button><p class="note">Others join at <b>${esc(link)}</b>. TV: open <b>tdko.app/tv</b>${V.tv ? ' · <span class="ok">TV connected</span>' : ''}</p></section>
      ${host ? `<button class="btn big" data-a="start" ${inPlay().length < 2 ? 'disabled' : ''}>${inPlay().length < 2 ? 'Waiting for players…' : 'Kick off'}</button>` : ''}
      ${(me() || {}).w ? `<section class="card you"><span class="eb">You're the quiz master</span><p class="note">You run the quiz from this phone. Players answer on theirs.</p></section>` : `<section class="card you"><span class="eb">You're playing as</span><button class="namebtn" data-a="rename">${esc((me() || {}).name || '')} <small>Change</small></button></section>`}
      ${cfg}<p class="err">${esc(flash)}</p><button class="btn big" id="leave">Leave room</button>`;
    $('#share').onclick = () => { const url = `https://${link}`, text = `Join my football quiz on The Daily Kick Off. Code ${V.code}`; if (navigator.share) navigator.share({ title: 'The Daily Kick Off', text, url }).catch(() => {}); else { navigator.clipboard && navigator.clipboard.writeText(`${text}: ${url}`); flash = 'Invite copied.'; draw(true); } };
    $('#leave').onclick = () => { leave(''); if (!TV) location.href = './#mpmenu'; };   // back to the home page with the Multiplayer menu open (6 Dec 2026)
  }

  function gameHead(g) {
    const cfg = V.config.games[V.gi], total = g.type === 'ca' ? (g.step === 'q' ? 10000 : 3500) : g.type === 'fb' ? (g.step === 'q' ? 10000 : 4000) : g.step === 'kick' ? 5000 : g.type === 'rh' ? (g.step === 'q' ? 10000 : g.step === 'res' ? 3500 : 4500) : g.type === 'cs' ? (g.step === 'play' ? g.dur : 10000) : g.type === 'wtb' ? ({ clue: 10000, final: 30000 }[g.step] || 7000) : (g.step === 'ready' ? 5000 : g.step === 'turn' ? 10000 : 4500);
    return `<header class="ghead"><span class="eb">${V.tb && V.tb.live ? 'Tie-breaker · sudden death' : `Game ${V.gi + 1} of ${V.config.games.length}`} · ${esc(GAMES[g.type])}</span><span class="eb">${g.n} / ${g.of}</span></header>${g.paused ? '<p class="paused">Paused by the host</p>' : g.wait || g.type === 'ca' ? '' : bar(g.until, total)}`;
    void cfg;
  }
  function turnBanner(g) {
    const who = sideName(g.turn), mine = g.myTurn;
    if (g.step === 'ready') return `<div class="turn ${mine ? 'mine' : ''}"><span>${mine ? 'Your turn next' : esc(who) + ' next'}</span><b>${cd(g.until)}</b></div>`;
    if (g.step === 'turn') return `<div class="turn live ${mine ? 'mine' : ''}"><span>${mine ? 'Your turn' : esc(who) + "'s turn"}</span><b>${cd(g.until)}</b></div>`;
    return '';
  }
  // Touch phones: our own keyboard in a dock pinned to the bottom, so the phone's keyboard never covers the game.
  const OSK = !TV && window.matchMedia && matchMedia('(pointer: coarse)').matches;
  let dockPh = null;
  const KEYS = ['qwertyuiop', 'asdfghjkl', 'zxcvbnm'];
  function syncDock() {
    let d = $('#dock');
    if (!dockPh) { if (d) d.hidden = true; document.body.classList.remove('osk'); return; }
    if (!d) {
      d = document.createElement('div'); d.id = 'dock';
      d.innerHTML = `<form id="af" class="answer"><input id="ai" readonly tabindex="-1" autocomplete="off" spellcheck="false" aria-label="Your answer"></form>
        <div class="kbd" role="group" aria-label="Keyboard">${KEYS.map((r, i) => `<div class="r">${i === 2 ? '<button type="button" data-k="\'">’</button>' : ''}${[...r].map(c => `<button type="button" data-k="${c}">${c}</button>`).join('')}${i === 2 ? '<button type="button" data-k="del" class="wide" aria-label="Delete">⌫ Del</button>' : ''}</div>`).join('')}
        <div class="r"><button type="button" data-k="clear" class="clr">Clear</button><button type="button" data-k="-">-</button><button type="button" data-k=" " class="space" aria-label="Space">Space</button><button type="button" data-k="go" class="go">Enter</button></div></div>`;
      document.body.appendChild(d);
      const ai = d.querySelector('#ai');
      const press = k => {
        let v = ai.value;
        if (k === 'del') v = v.slice(0, -1);
        else if (k === 'clear') v = '';
        else if (k === 'go') { const f = $('#af'); if (f && f.requestSubmit) f.requestSubmit(); else if (f) f.dispatchEvent(new Event('submit', { cancelable: true })); return; }
        else if (k === ' ') { if (v && !/[ -]$/.test(v)) v += ' '; }
        else v += (!v || /[ -]$/.test(v)) ? k.toUpperCase() : k;
        ai.value = v.slice(0, 40); typed = ai.value;
      };
      d.querySelectorAll('[data-k]').forEach(btn => {
        btn.addEventListener('pointerdown', e => { e.preventDefault(); btn.classList.add('dn'); press(btn.dataset.k); });
        ['pointerup', 'pointerleave', 'pointercancel'].forEach(t => btn.addEventListener(t, () => btn.classList.remove('dn')));
        btn.addEventListener('click', e => { if (e.detail === 0) press(btn.dataset.k); }); // keyboard / switch access
      });
    }
    d.hidden = false; document.body.classList.add('osk');
    const ai = d.querySelector('#ai'); ai.placeholder = dockPh; if (ai.value !== typed) ai.value = typed;
    document.documentElement.style.setProperty('--dockh', d.offsetHeight + 'px');
  }
  function inputBox(ph) {
    if (OSK) { dockPh = ph; return ''; }
    return `<form id="af" class="row answer"><input id="ai" autocomplete="off" autocapitalize="words" spellcheck="false" placeholder="${esc(ph)}" value="${esc(typed)}"><button class="btn">Go</button></form>`;
  }
  function scores(g) {
    const pts = id => g.score[id] || 0, rows = standings(pts), ask = (g.type === 'fb' || g.type === 'rh' || g.type === 'ca') && g.step === 'q' && Array.isArray(g.ansd);
    return `<section class="lbwrap"><span class="eb">Leaderboard</span><ol class="table live">${cut(rows.map((s, i) => `<li class="${s.id === mySide() ? 'me' : ''}${teamCls(s.id)}${g.alive && !g.alive.includes(s.id) ? ' out' : ''}${ask && (!g.alive || g.alive.includes(s.id)) ? (g.ansd.includes(s.id) ? ' in' : ' wait') : ''}"><span class="pos">${i && pts(rows[i - 1].id) === pts(s.id) ? '=' : i + 1}</span><span class="nm">${esc(s.name)}</span><b>${fmt(pts(s.id))}</b></li>`), rows)}</ol></section>`;
  }

  function fb(g) {
    const mine = g.mine || (pend && pend.k === qkey() ? { o: pend.o } : null), done = mine && 'ok' in mine;
    const opts = g.o.map(o => `<button class="opt ${mine && mine.o === o ? (done ? (mine.ok ? 'right' : 'wrong') : 'picked') : ''}" data-a="fb" data-o="${esc(o)}" ${mine || TV ? 'disabled' : ''}>${esc(o)}</button>`).join('');
    const res = done ? (mine.ok ? `<span class="ok">✓ Right · +${fmt(mine.pts)}</span>` : `<span class="bad">✗ Wrong · 0</span>`) : mine ? 'Locked in' : `${g.answered} of ${V.tb && V.tb.live ? V.players.filter(tbIn).length : inPlay().length} answered`;
    return `<h2 class="q">${esc(g.q)}</h2><div class="opts">${opts}</div>${TV ? '' : `<p class="status"><b>${cd(g.until)}s</b> · ${res}</p>`}${scores(g)}`;
  }
  function wtb(g) {
    const rev = g.step === 'reveal', live = g.step === 'clue' || g.step === 'final';
    if (g.step === 'kick') return roundKick(g);
    const clues = `<ol class="clues">${(rev ? g.clues : g.clues.slice().reverse()).map(([k, v], i) => `<li class="${i === 0 && !rev ? 'new' : ''}"><span>${esc(k)}</span><b>${esc(v)}</b></li>`).join('')}</ol>`;
    const gotList = (g.got || []).map(x => `<span class="${x.side === mySide() ? 'me' : ''}${teamCls(x.side)}"><b>${esc(V.mode === 'teams' ? sideName(x.side) : x.who)}</b> +${fmt(x.pts)}</span>`).join('');
    let top;
    if (rev) top = `<div class="answer-card"><span class="eb">${g.got && g.got.length ? 'It was' : 'Nobody got him · 0 points'}</span><h2>${esc(g.answer)}</h2><p>${esc(g.blurb || '')}</p>${gotList ? `<p class="gotlist">${gotList}</p>` : ''}</div>`;
    else {
      const worth = g.step === 'final' ? `<div class="turn live ${g.mine ? '' : 'mine'}"><span>Last chance · ${fmt(g.pts)} pts</span><b>${cd(g.until)}</b></div>`
        : `<div class="wtbhead"><div><span class="eb">${esc(g.position || '')} · clue ${g.clue} of ${g.total}</span><b class="worth">${fmt(g.pts)}</b><small>points if you name him now</small></div><div class="nextclue">${g.clue < g.total ? 'Next clue' : 'Last guess'} in <b>${cd(g.until)}s</b></div></div>`;
      const mineCard = g.mine && !TV ? `<div class="gotit"><b>✓ ${V.mode === 'teams' && g.mine.who !== (me() || {}).name ? esc(g.mine.who) + ' got him for your team' : 'You got him'} · +${fmt(g.mine.pts)}</b><span>Waiting for ${g.left} other${g.left === 1 ? '' : 's'}…</span></div>` : '';
      top = worth + mineCard + (gotList ? `<p class="gotlist">${gotList}</p>` : '');
    }
    const box = live && !TV && !g.mine ? inputBox('Who is it? Surname is fine') : '';
    const mine = live && !g.mine && g.wrong && g.wrong.length ? `<p class="wrongs">${g.wrong.slice().reverse().map(w => `<span>✗ ${esc(w)}</span>`).join('')}</p>` : '';
    const count = live ? `<p class="note">${g.guesses} guess${g.guesses === 1 ? '' : 'es'} so far</p>` : '';
    return `${top}${rev && g.wait ? nextBar('Start the next player') : ''}${box}${mine}${count}${clues}${scores(g)}`;
  }
  function cs(g) {
    if (g.step === 'kick') return roundKick(g);
    const rev = g.step === 'reveal', live = g.step === 'play';
    const slots = `<ol class="slots">${g.slots.map((s, i) => `<li class="${s.n ? (s.missed ? 'missed' : 'found' + teamCls(s.by) + (s.by === mySide() ? ' mine' : '')) : ''}"><span class="no">${i + 1}</span>${s.n ? `<b>${esc(s.n)}</b>${s.l ? `<small>${esc(s.l)}</small>` : ''}${s.who && !s.missed ? `<em>${esc(V.mode === 'teams' ? sideName(s.by) : s.who)} +${fmt(s.pts)}</em>` : ''}` : '<b>&nbsp;</b>'}</li>`).join('')}</ol>`;
    const head = live ? `<div class="wtbhead"><div><span class="eb">${g.found} of ${g.total} found</span><b class="worth">${fmt(g.pts)}</b><small>points per name right now</small></div><div class="nextclue">Time left <b>${cd(g.until)}s</b></div></div>`
      : rev ? `<div class="answer-card"><span class="eb">${g.found} of ${g.total} found</span><h2>List over</h2></div>` : '';
    const box = live && !TV ? inputBox('Name a player on the list') : '';
    const mine = live && g.wrong && g.wrong.length ? `<p class="wrongs">${g.wrong.slice().reverse().map(w => `<span>✗ ${esc(w)}</span>`).join('')}</p>` : '';
    return `${rev && g.wait ? nextBar('Start the next list') : ''}<h2 class="q">${esc(g.q)}</h2>${g.note ? `<p class="note">${esc(g.note)}</p>` : ''}${head}${box}${mine}${slots}${scores(g)}`;
  }
  /* ---------- Counter Attack (owner, 15 Dec 2026): the daily game's drawing (CAX, shared from counter-attack.src.html) and timings.
     The server sets when each question opens, when typing ends (ready) and the buzzer (until); every phone and the TV work the
     letters, the pulse and the clock out from the shared clock, so they stay in step and a redraw never restarts them. */
  const CA_HOLD = 2000, CA_CHAR = 66;
  let caVal = '', caValKey = '';
  const caKey = g => [V.round, V.gi, g.n, g.step, g.mine ? (('ok' in g.mine) ? (g.mine.ok ? 'r' : 'w') : 'l') : pend && pend.k === qkey() ? 'p' : ''].join('|');
  function ca(g) {
    const q = g.q, res = g.step === 'res', mine = g.mine || (pend && pend.k === qkey() ? { v: pend.o } : null);
    if (caValKey !== qkey()) { caValKey = qkey(); caVal = ''; }
    const words = q.q.split(' ');
    const sub = `<p class="sub" id="ca-sub" aria-label="${esc(q.q)}">${words.map(w => `<span class="w">${[...w].map(c => `<span class="c">${esc(c)}</span>`).join('')}</span>`).join(' ')}</p>`;
    const cards = (q.card ? CAX.matchCard(q.card) : '') + (q.clubs ? CAX.clubCard(q.clubs, q.part) : '') + (q.ff ? CAX.ffCard(q.ff) : '');
    const who = res ? (g.who || []).map(p => V.mode === 'teams' ? null : sideName(p)).filter(Boolean) : [];
    let foot;
    if (res) {
      const my = TV ? null : (g.res || {})[pid];
      foot = `<div class="flash ${TV ? '' : my && my.ok ? 'ok' : 'no'}"><b>${TV ? 'The answer' : my ? (my.ok ? `Right · +${fmt(my.pts)}` : 'Wrong') : 'Time up'}</b><p>${esc(g.show)}</p>${(g.who || []).length ? `<p class="cawho">${V.mode === 'teams' ? `${g.who.length} got it` : `Got it: ${who.map(esc).join(', ')}`}</p>` : '<p class="cawho">Nobody got it</p>'}</div>`;
    } else if (TV) foot = `<p class="status">${g.answered} of ${V.tb && V.tb.live ? V.players.filter(tbIn).length : inPlay().length} answered</p>`;
    else if (mine) foot = `<div class="flash ${'ok' in mine ? (mine.ok ? 'ok' : 'no') : ''}"><b>${'ok' in mine ? (mine.ok ? `Right · +${fmt(mine.pts)}` : 'Wrong') : 'Locked in'}</b><p>${esc(g.answered)} of ${V.tb && V.tb.live ? V.players.filter(tbIn).length : inPlay().length} answered</p></div>`;
    else foot = `<div class="ans wait" id="ca-ans">${CAX.keys(q).replace(/data-v=/g, 'data-a="ca" data-v=').replace(/data-n=/g, 'data-a="can" data-n=').replace('<div class="npv" id="npv">&nbsp;</div>', `<div class="npv" id="npv">${caVal ? esc(caVal) : '&nbsp;'}</div>`)}</div>`;
    const tag = `${esc(q.label)} · ${q.d === 'S' ? 'Super hard' : 'Hard'}`;
    return `<div class="cax" id="cax" data-k="${esc(caKey(g))}"><div class="q"><span class="tag" id="ca-tag">${tag}</span>${cards}${sub}</div>
      ${res ? '' : `<div class="secs" id="ca-secs">Get ready</div><div class="clock" aria-hidden="true"><i id="ca-bar"></i></div>`}${foot}</div>${scores(g)}`;
  }
  function caSend(v) {
    const g = V && V.game; if (!g || g.type !== 'ca' || g.step !== 'q' || g.mine || (pend && pend.k === qkey()) || now() < g.ready - 300) return;
    pend = { k: qkey(), o: v }; send({ type: 'answer', v }, true); draw(true);
  }
  function caPad(n) {
    const g = V && V.game; if (!g || g.type !== 'ca' || now() < g.ready - 300) return;
    if (n === 'ok') { if (caVal) caSend(caVal); return; }
    caVal = n === 'del' ? caVal.slice(0, -1) : (caVal + n).slice(0, g.q.type === 'year' ? 4 : 3);
    const el = $('#npv'); if (el) el.innerHTML = caVal ? esc(caVal) : '&nbsp;';
  }
  // the letters, the pulse, the 'Get ready' line and the clock, worked out from the shared clock every frame
  let caRaf = 0;
  function caTick() {
    cancelAnimationFrame(caRaf);
    const g = V && V.phase === 'game' && V.game; if (!g || g.type !== 'ca' || !$('#cax')) return;
    const t = now(), shown = Math.floor((t - g.open - CA_HOLD) / CA_CHAR) + 1;
    const cs = app.querySelectorAll('#ca-sub .c'); for (let k = 0; k < cs.length; k++) cs[k].classList.toggle('on', g.step === 'res' || k < shown);
    const tag = $('#ca-tag'); if (tag) tag.classList.toggle('pulse', g.step === 'q' && t < g.open + CA_HOLD);
    const live = g.step === 'q' && t >= g.ready, left = Math.max(0, (g.until - t) / 1000);
    const ans = $('#ca-ans'); if (ans) ans.classList.toggle('wait', !live);
    const st = $('#ca-secs'); if (st) st.textContent = g.step === 'q' ? (live ? left.toFixed(1) + 's' : 'Get ready') : '';
    const b = $('#ca-bar'); if (b) { const w = live ? Math.min(100, left / 10 * 100) : 100; b.style.width = w + '%'; b.className = !live || left > 5 ? '' : left > 2.5 ? 'mid' : 'low'; }
    caRaf = requestAnimationFrame(caTick);
  }
  function rh(g) {
    if (g.step === 'kick') return roundKick(g);
    const rev = g.step === 'reveal', q = g.step === 'q', res = g.step === 'res';
    const picked = g.mine ? g.mine.call : (pend && pend.k === qkey() ? pend.o : null);
    const nextV = g.next && g.next.v != null ? `<b>${fmt(g.next.v)}</b>` : '<b>?</b>';
    const card = g.cur && !rev ? `<div class="rh"><div class="rcard"><span class="eb">Now</span><h3>${esc(g.cur.n)}</h3><b>${fmt(g.cur.v)}</b><small>${esc(g.unit)}</small></div>
      <div class="rcard next ${res && g.last ? (g.last.v >= g.cur.v ? 'up' : 'down') : ''}"><span class="eb">Next</span><h3>${g.next ? esc(g.next.n) : '…'}</h3>${nextV}<small>${res ? esc(g.unit) : 'Higher or lower?'}</small></div></div>` : '';
    let top;
    if (rev) top = `<div class="answer-card"><span class="eb">Round ${g.n} of ${g.of} · ${esc(g.theme)}</span><h2>${g.winner ? esc(sideName(g.winner)) + (V.mode === 'teams' ? ' are' : ' is') + ' the last one standing' : g.alive && g.alive.length ? 'Made it to the end' : 'Everyone is out'}</h2>
      <p class="gotlist">${standings(id => (g.rpts || {})[id] || 0).map(s => `<span class="${s.id === mySide() ? 'me' : ''}${teamCls(s.id)}"><b>${esc(s.name)}</b> +${fmt((g.rpts || {})[s.id] || 0)}</span>`).join('')}</p></div>`;
    else top = `<div class="wtbhead"><div><span class="eb">${esc(g.theme)} · ${g.qn} of ${g.qs}</span><b class="worth">${q ? fmt(g.pts) : g.last && g.cur ? (g.last.v === g.cur.v ? 'Level' : g.last.v > g.cur.v ? '▲ Higher' : '▼ Lower') : ''}</b><small>${q ? 'points for a right call now' : 'next call coming up'}</small></div><div class="nextclue">${q ? `Time left <b>${cd(g.until)}s</b>` : ''}</div></div>`;
    let mid = '';
    if (q && !TV && !V.watching) mid = g.out ? `<p class="status bad">You're out this round. Watch on…</p>`
      : picked ? `<div class="hl"><button class="btn ${picked === 'higher' ? 'picked' : ''}" disabled>▲ Higher</button><button class="btn ${picked === 'lower' ? 'picked' : ''}" disabled>▼ Lower</button></div><p class="status">Locked in. ${g.answered} of ${g.alive.length} called…</p>`
      : `<div class="hl"><button class="btn" data-a="rh" data-c="higher">▲ Higher</button><button class="btn" data-a="rh" data-c="lower">▼ Lower</button></div>`;
    if (res && g.last) mid = `<p class="gotlist">${Object.entries(g.last.res).map(([s, r]) => `<span class="${r.right ? '' : 'outx '}${s === mySide() ? 'me' : ''}${teamCls(s)}"><b>${esc(V.mode === 'teams' ? sideName(s) : r.who || sideName(s))}</b> ${r.right ? '✓ +' + fmt(r.pts) : r.call ? '✗ out' : 'no call · out'}</span>`).join('')}</p>`;
    const outs = !rev && g.start ? `<p class="note">${g.alive.length} of ${g.start.length} still in</p>` : '';
    return `${top}${rev && g.wait ? nextBar('Start the next round') : ''}${card}${mid}${outs}${scores(g)}`;
  }

  function countdown() {
    if (V.tb && V.tb.game) return `<section class="kick"><span class="eb">Tie-breaker in</span><b class="secs" data-until="${V.until}">${secs(V.until)}</b><span class="eb">Sudden death</span><h2 class="gt big">${TT[V.tb.game][0]} <i>${TT[V.tb.game][1]}</i></h2><p class="note">${esc(V.tb.sides.map(id => sideName(id)).join(' v '))}. Win a round outright to win the quiz.${V.tb.sides.includes(mySide()) || TV ? '' : ' You\'re watching this one.'}</p></section>`;
    const gi = Math.max(0, V.gi), cfg = V.config.games[gi];
    return `<section class="kick"><span class="eb">${gi ? 'Next game in' : 'Kick off in'}</span><b class="secs" data-until="${V.until}">${secs(V.until)}</b><span class="eb">Game ${gi + 1} of ${V.config.games.length}</span><h2 class="gt big">${TT[cfg.g][0]} <i>${TT[cfg.g][1]}</i></h2><p class="note">${esc(DESC[cfg.g])}</p></section>`;
  }
  // the same 5-second countdown before every round (a new player, a new list, a new Ranked Highly round)
  const ROUND = { wtb: 'Player', cs: 'List', rh: 'Round' };
  function roundKick(g) {
    const sub = g.type === 'wtb' ? "Who's that baller?" : g.type === 'cs' ? esc(g.q) : g.type === 'rh' ? esc(g.theme) : g.myTurn ? 'You start' : esc(sideName(g.turn)) + ' starts';
    return `<section class="kick wkick"><span class="eb">${ROUND[g.type]} ${g.n} of ${g.of} · starts in</span><b class="secs" data-until="${g.until}">${secs(g.until)}</b><h2>${sub}</h2></section>${scores(g)}`;
  }
  // the host moves the quiz on: after each round's reveal, and from Full time to the next game
  // between rounds and games: everyone taps Ready (shown to all and on the TV); once all are in, the game moves on by itself.
  // The host can still start straight away.
  function nextBar(label, only) {
    const here = V.players.filter(p => !p.w && p.here !== false && (!only || only(p))), R = new Set(V.ready || []), mine = R.has(V.me), n = here.filter(p => R.has(p.pid)).length, inIt = !only || here.some(p => p.pid === V.me);
    const chips = here.length > 8 ? '' : `<ul class="readyl">${here.map(p => `<li class="${R.has(p.pid) ? 'on' : ''}${p.pid === V.me ? ' me' : ''}">${R.has(p.pid) ? '✓ ' : ''}${esc(p.name)}</li>`).join('')}</ul>`;
    const head = `<p class="readyh">${V.allReady ? "Everyone's ready" : `Ready: <b>${n} of ${here.length}</b>`}</p>`;
    const btn = TV || V.allReady || V.master ? '' : !inIt ? `<p class="status">You're watching the tie-breaker.</p>` : mine ? `<p class="status">You're ready. Waiting for the others…</p>` : `<button class="btn big" data-a="ready">I'm ready</button>`;
    const host = !TV && V.isHost && !V.allReady ? `<button class="link startnow" data-a="next">${esc(label)} now</button>` : '';
    return `<section class="readybox">${head}${chips}${btn}${host}</section>`;
  }
  // ---------- tie-breaker ----------
  const tbIn = p => V.tb && V.tb.sides.includes(V.mode === 'teams' ? p.side : p.pid);
  function tiebreak() {
    const names = V.tb.sides.map(id => `<b>${esc(sideName(id))}</b>`), pts = fmt(V.quiz[V.tb.sides[0]] || 0);
    return `<section class="hero tbh"><span class="eb">Final whistle · level on ${pts}</span><h1>Tie-<i>breaker</i></h1><p class="lede">${names.slice(0, -1).join(', ')} and ${names.at(-1)} can't be split. A spin of the wheel picks one of tonight's games, then it's sudden death: win a round outright to win the quiz. Everyone else watches.</p></section>${table('Quiz table')}${nextBar('Spin the wheel', tbIn)}`;
  }
  const WCOL = { fb: 'var(--s1)', ca: 'var(--s5)', wtb: 'var(--s2)', cs: 'var(--s3)', rh: 'var(--s4)' };
  function wheel() {
    const o = V.tb.options, n = o.length, seg = 360 / n, R = 120, C = 130;
    const arcs = o.map((g, i) => { const a0 = (i * seg - 90) * Math.PI / 180, a1 = ((i + 1) * seg - 90) * Math.PI / 180, mid = ((i + .5) * seg - 90) * Math.PI / 180;
      const p = n === 1 ? `<circle cx="${C}" cy="${C}" r="${R}" fill="${WCOL[g]}"/>` : `<path d="M${C},${C} L${C + R * Math.cos(a0)},${C + R * Math.sin(a0)} A${R},${R} 0 ${seg > 180 ? 1 : 0} 1 ${C + R * Math.cos(a1)},${C + R * Math.sin(a1)} Z" fill="${WCOL[g]}" stroke="var(--surface)" stroke-width="3"/>`;
      const tx = C + R * .62 * Math.cos(mid), ty = C + R * .62 * Math.sin(mid);
      return p + `<text x="${tx}" y="${ty}" class="wl" text-anchor="middle" dominant-baseline="middle" transform="rotate(${(i + .5) * seg} ${tx} ${ty})">${({ fb: 'FAST BREAK', ca: 'COUNTER', wtb: 'BALLER', cs: 'SWEEP', rh: 'RANKED' })[g]}</text>`; }).join('');
    return `<section class="hero tbh"><span class="eb">Tie-breaker</span><h1>Spin the <i>wheel</i></h1></section>
      <div class="wheelw"><svg viewBox="0 0 260 270" class="wheelsvg"><g id="wheel" style="transform-origin:130px 130px">${arcs}<circle cx="${C}" cy="${C}" r="16" fill="var(--ink)"/></g><path d="M130,2 L118,-0 L130,26 L142,0 Z" fill="var(--hi)" stroke="var(--ink)" stroke-width="2"/></svg></div>
      <p class="status tbwho">${V.tb.sides.map(id => esc(sideName(id))).join(' v ')}</p>`;
  }
  // the wheel turns on the shared clock, so every phone and the TV land together
  (function spin() {
    const w = document.getElementById('wheel');
    if (w && V && V.phase === 'wheel' && V.tb) {
      const o = V.tb.options, seg = 360 / o.length, k = o.indexOf(V.tb.game), dur = 5600, t = Math.min(1, Math.max(0, (now() - (V.until - 6000)) / dur));
      const target = 360 * 6 + (360 - (k + .5) * seg), e = 1 - Math.pow(1 - t, 4);
      w.style.transform = `rotate(${target * e}deg)`;
    }
    requestAnimationFrame(spin);
  })();
  function between() {
    const last = V.results[V.results.length - 1], next = V.config.games[V.gi + 1];
    const pts = id => last.score[id] || 0, st = last ? standings(pts) : [];
    const rows = st.map((s, i) => `<li class="${s.id === mySide() ? 'me' : ''}${teamCls(s.id)}"><span class="pos">${i && pts(st[i - 1].id) === pts(s.id) ? '=' : i + 1}</span><span class="nm">${esc(s.name)}</span><b>+${fmt(pts(s.id))}</b></li>`).join('');
    // one table for phones and TV: last round's points beside the running total
    // phones: one table (this game and the quiz total side by side) so the whole screen fits without scrolling
    const tot = id => V.quiz[id] || 0, qt = standings(tot);
    const one = cut(qt.map((s, i) => `<li class="${s.id === mySide() ? 'me' : ''}${teamCls(s.id)}"><span class="pos">${i && tot(qt[i - 1].id) === tot(s.id) ? '=' : i + 1}</span><span class="nm">${esc(s.name)}</span><small class="gp">+${fmt(pts(s.id))}</small><b>${fmt(tot(s.id))}</b></li>`), qt);
    return `<section class="card ftc"><h3>Full time · ${esc(GAMES[last.g])}</h3><p class="cols"><span></span><span></span><span>Last round</span><span>Total</span></p><ol class="table">${one}</ol></section>${upNext(next)}${nextBar('Start ' + GAMES[next.g])}`;
  }
  // what's coming, so everyone can read it before the host starts the countdown
  function upNext(x) {
    const n = Math.max(2, inPlay().length), k = LENS[x.g][x.len];
    return `<section class="card upnext"><span class="eb"><b class="un">Up next</b> · Game ${V.gi + 2} of ${V.config.games.length}</span>${GT(x.g)}<p class="unmeta">${LN[x.len]} · ${k} ${k === 1 ? LENS[x.g].u.replace(/s$/, '') : LENS[x.g].u} · about ${MIN(EST(x.g, x.len, n))}</p><p>${DESC[x.g]}</p></section>`;
  }
  // Final whistle graph: running quiz totals after every score, one line per player or team
  const lineColour = id => V.mode === 'teams' ? `var(--${id})` : `var(--s${(V.sides.findIndex(s => s.id === id) % 6) + 1})`;
  // Final whistle: "The race", positions through the quiz (who led, who climbed), drawn like a game's leaderboard race
  function graph() {
    const tl = V.tl || []; if (tl.length < 2) return '';
    const ids = V.sides.map(s => s.id), games = V.config.games.slice(0, (V.results || []).length || 1), n = ids.length;
    // three checkpoints a game (a third in, two thirds in, full time) from the running totals
    const cps = []; let lastT = tl[0].t;
    games.forEach((_, gi) => { const ps = tl.filter(p => p.gi === gi); const pick = f => ps.length ? ps[Math.min(ps.length - 1, Math.max(0, Math.round(f * ps.length) - 1))].t : lastT;
      [1 / 3, 2 / 3, 1].forEach(f => cps.push({ gi, t: pick(f) })); if (ps.length) lastT = ps[ps.length - 1].t; });
    let prevOrder = ids.slice();
    const rankAt = t => { const o = ids.slice().sort((a, b) => ((t[b] || 0) - (t[a] || 0)) || (prevOrder.indexOf(a) - prevOrder.indexOf(b))); prevOrder = o; return Object.fromEntries(o.map((id, i) => [id, i])); };
    const ranks = cps.map(c => rankAt(c.t));
    // the last column follows the final table exactly (same tie-break), and players level on points share a medal
    const ft = standings(id => V.quiz[id] || 0), pts = id => V.quiz[id] || 0;
    ranks[ranks.length - 1] = Object.fromEntries(ft.map((x, i) => [x.id, i]));
    const tw = V.tb && V.tb.winner, place = Object.fromEntries(ft.map((x, i) => [x.id, ft.findIndex(y => pts(y.id) === pts(x.id) && (y.id === tw) === (x.id === tw))]));
    // lead changes across every score, and the biggest climb from after the first game to the end
    let leads = 0, leader = null; prevOrder = ids.slice();
    tl.slice(1).forEach(p => { const r = rankAt(p.t), top = ids.find(id => r[id] === 0); if ((p.t[top] || 0) > 0) { if (leader && top !== leader) leads++; leader = top; } });
    const firstEnd = ranks[2] || ranks[0], fin = ranks[ranks.length - 1];
    const climb = ids.map(id => ({ id, up: firstEnd[id] - fin[id] })).sort((a, b) => b.up - a.up)[0];
    const W = 480, L = 40, R = 118, T = 10, RH = 34, B = 30, H = T + RH * n + B, iw = W - L - R;
    const x = i => L + iw * (i + 0.5) / cps.length, y = r => T + RH * r + RH / 2;
    let svg = `<defs><filter id="glow" filterUnits="userSpaceOnUse" x="0" y="0" width="${W}" height="${H}"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>`;
    const bw = iw / games.length;
    games.forEach((g, gi) => { svg += `<rect x="${L + bw * gi}" y="${T - 4}" width="${bw}" height="${RH * n + 8}" rx="8" class="band${gi % 2 ? ' alt' : ''}"/><text x="${L + bw * (gi + .5)}" y="${H - 10}" class="gn" text-anchor="middle">${({ fb: 'Fast Break', wtb: 'Baller', cs: 'Sweep', rh: 'Ranked' })[g.g]}</text>`; });
    for (let r = 0; r < n; r++) svg += `<text x="${L - 10}" y="${y(r) + 5}" class="rk" text-anchor="end">${r + 1}${['st', 'nd', 'rd'][r] || 'th'}</text>`;
    for (const id of ids.slice().sort((a, b) => fin[b] - fin[a])) {
      const c = lineColour(id); let d = `M${x(0)},${y(ranks[0][id])}`;
      for (let i = 1; i < cps.length; i++) { const x0 = x(i - 1), x1 = x(i), y0 = y(ranks[i - 1][id]), y1 = y(ranks[i][id]), m = (x0 + x1) / 2; d += ` C${m},${y0} ${m},${y1} ${x1},${y1}`; }
      if (pts(id) > 0) svg += `<path d="${d}" fill="none" stroke="${c}" stroke-width="${fin[id] === 0 ? 7 : 5}" stroke-linecap="round" filter="url(#glow)" opacity="${fin[id] === 0 ? 1 : .85}"/>`;
      cps.forEach((cp, i) => { if (i % 3 === 2) svg += `<circle cx="${x(i)}" cy="${y(ranks[i][id])}" r="${i === cps.length - 1 ? 8 : 5}" fill="${c}" stroke="var(--surface)" stroke-width="2.5"/>`; });
      const md = ['#E8B923', '#B8C0CC', '#C8793A'][place[id]], lx = W - R + 16, ly = y(fin[id]);
      if (md) svg += `<g aria-hidden="true"><path d="M${lx + 3},${ly - 14} L${lx + 6},${ly - 6} M${lx + 13},${ly - 14} L${lx + 10},${ly - 6}" stroke="${['#1D4ED8', '#1D4ED8', '#1D4ED8'][place[id]]}" stroke-width="3"/><circle cx="${lx + 8}" cy="${ly + 1}" r="7" fill="${md}" stroke="rgba(0,0,0,.25)"/><text x="${lx + 8}" y="${ly + 4.5}" class="mdn" text-anchor="middle">${place[id] + 1}</text></g>`;
      svg += `<text x="${lx + (md ? 20 : 0)}" y="${ly + 5}" class="lb${id === mySide() ? ' me' : ''}" fill="${c}">${esc(sideName(id))}</text>`;
    }
    const chips = [`<span>Lead changes <b>${leads}</b></span>`].concat(climb && climb.up > 0 ? [`<span>Biggest climb <b>${esc(sideName(climb.id))} ↑${climb.up}</b></span>`] : []).join('');
    return `<section class="card graph race"><h3>The race</h3><div class="chips">${chips}</div><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Positions through the quiz">${svg}</svg></section>`;
  }
  function final() {
    const rows = standings(id => V.quiz[id] || 0), w = rows[0];
    const shareText = `⚽ The Daily Kick Off · Multiplayer\n${rows.map((s, i) => `${['🥇', '🥈', '🥉'][i] || (i + 1) + '.'} ${s.name} ${fmt(V.quiz[s.id])}`).join('\n')}\nHost your own at https://tdko.app`;
    return `<section class="hero"><span class="eb">Final whistle${V.tb && V.tb.winner ? " · won on the tie-breaker" : ""}</span><h1>${w && w.id === mySide() && !TV ? (V.mode === 'teams' ? esc(w.name) : 'You') : esc(w ? w.name : '')} <i>win${V.mode === 'teams' || (w && w.id === mySide() && !TV) ? '' : 's'}</i></h1></section><div class="finw">${table('Final table')}${graph()}</div>
      ${TV ? '' : `<button class="btn big" id="sharefin">Share the result</button>${V.isHost ? '<button class="btn ghost" data-a="rematch">Rematch</button>' : '<p class="note">Waiting for the host to start a rematch…</p>'}<button class="btn ghost" id="leave">Leave room</button>`}
      <span hidden id="sharetext">${esc(shareText)}</span>`;
  }

  // ---------- draw ----------
  let lastSig = '';
  // Quick chat: a chat button (phones) opens set phrases and 5 emoji; tap the button again to close it, so the game
  // stays in view. Everyone's messages pop up briefly on every phone and on the TV.
  const QUICK = ['Get in!', 'Robbed!', 'Never a pen!', 'Lucky!', 'GG', 'Ready?', 'Hurry up!', 'Too easy', 'Rematch?', 'Back in a sec', 'Nice one!', 'So close!'], EMO = ['😂', '😲', '☺️', '🤫', '😡', '👍', '👎', '👏', '🫶', '👊', '♥️', '⚽', '👀', '🔥', '🐐'];
  const seenChat = new Set(); let chatPrimed = false, chatWait = 0;
  function chatSync() {
    let feed = $('#chatfeed');
    if (!feed) { feed = document.createElement('div'); feed.id = 'chatfeed'; feed.setAttribute('aria-live', 'polite'); document.body.appendChild(feed); }
    const msgs = (V && V.chat) || [];
    if (!chatPrimed && V) { msgs.forEach(m => seenChat.add(m.id)); chatPrimed = true; }   // a refresh doesn't replay old messages
    for (const m of msgs) {
      if (seenChat.has(m.id)) continue; seenChat.add(m.id);
      const el = document.createElement('div'); el.className = 'bub' + (m.me ? ' me' : '') + (EMO.includes(m.k) ? ' emo' : '') + teamCls(m.side);
      el.innerHTML = `<b>${esc(m.me && !TV ? 'You' : m.who)}</b><span>${esc(m.k)}</span>`;
      feed.appendChild(el); while (feed.children.length > 3) feed.firstChild.remove();
      setTimeout(() => { el.classList.add('out'); setTimeout(() => el.remove(), 400); }, 4000);
    }
    if (TV) return;
    let btn = $('#chatbtn'), pan = $('#chatp');
    if (!btn) {
      btn = document.createElement('button'); btn.id = 'chatbtn'; btn.type = 'button'; btn.setAttribute('aria-label', 'Quick chat'); btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-controls', 'chatp');
      btn.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 5h16v10H9l-5 4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>';
      pan = document.createElement('div'); pan.id = 'chatp'; pan.hidden = true; pan.setAttribute('role', 'group'); pan.setAttribute('aria-label', 'Quick chat');
      pan.innerHTML = `<div class="qc">${QUICK.map(q => `<button type="button" data-q="${esc(q)}">${esc(q)}</button>`).join('')}</div><div class="qe">${EMO.map(q => `<button type="button" data-q="${q}" aria-label="Send ${q}">${q}</button>`).join('')}</div>`;
      btn.onclick = () => { const open = pan.hidden; pan.hidden = !open; btn.setAttribute('aria-expanded', String(open)); btn.classList.toggle('on', open); document.body.classList.toggle('chat-open', open); };
      pan.addEventListener('click', async e => { const b = e.target.closest('[data-q]'); if (!b || Date.now() < chatWait || !code) return;
        chatWait = Date.now() + 1300; pan.classList.add('wait'); setTimeout(() => pan.classList.remove('wait'), 1300);
        b.classList.add('sent'); setTimeout(() => b.classList.remove('sent'), 500);
        try { await call('act', { code, pid, type: 'chat', k: b.dataset.q }); } catch (_) {} draw(); });
      document.body.appendChild(btn); document.body.appendChild(pan);
    }
    const show = !!(V && code && V.chatOn !== false && V.players.some(p => p.pid === pid));
    btn.hidden = !show; if (!show) { pan.hidden = true; btn.setAttribute('aria-expanded', 'false'); btn.classList.remove('on'); document.body.classList.remove('chat-open'); }
  }
  // TV: a Home button in the top-right corner (lobby and full time) goes back to the code screen
  function tvHome() {
    if (!TV) return; let b = $('#tvhome');
    if (!b) { b = document.createElement('button'); b.id = 'tvhome'; b.type = 'button'; b.setAttribute('aria-label', 'Home: back to the code screen');
      b.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M3 11.5 12 4l9 7.5M5.5 10v10h5v-6h3v6h5V10" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg><span>Home</span>';
      b.onclick = () => { if (history.state && history.state.tv) history.back(); else leave(''); }; document.body.appendChild(b); }
    b.hidden = !(V && (V.phase === 'lobby' || V.phase === 'final'));
  }
  function draw(force) {
    tvHome(); chatSync(); if (!V) return;
    if (flash !== flashSeen) { flashSeen = flash; flashAt = Date.now(); }
    const sig = JSON.stringify({ ...V, now: 0 }) + flash;
    if (!force && sig === lastSig) return; lastSig = sig;
    const ai = $('#ai'); if (ai) typed = ai.value;
    const key = [V.phase, V.gi, V.game && V.game.type, V.game && V.game.n, V.game && V.game.step, V.game && V.game.turn].join('|');
    if (key !== draftKey) { typed = ''; draftKey = key; }
    let html = ''; dockPh = null;
    if (V.phase === 'lobby') { syncDock(); lobby(); bind(); tvFit(); return; }
    if (V.phase === 'game' && V.game) { const g = V.game, body = ({ fb, ca, wtb, cs, rh }[g.type])(g);
      if (V.watching) { dockPh = null; html = gameHead(g) + `<p class="watchb">${V.master ? "You're the quiz master. Players answer on their phones." : `You're watching the tie-breaker: ${esc(V.tb.sides.map(id => sideName(id)).join(' v '))}`}</p><div class="watching">${body}</div>` + hostBar(); }
      else html = gameHead(g) + body + hostBar(); }
    else if (V.phase === 'countdown') html = countdown();
    else if (V.phase === 'between') html = between();
    else if (V.phase === 'tiebreak') html = tiebreak();
    else if (V.phase === 'wheel') html = wheel();
    else if (V.phase === 'final') html = final();
    const focus = document.activeElement && document.activeElement.id === 'ai';
    const keepCa = $('#cax'), wantCa = V.phase === 'game' && V.game && V.game.type === 'ca' ? caKey(V.game) : null;
    app.innerHTML = `<div class="${TV ? 'tvgame' : 'pgame'}${TV && V.phase === 'game' ? ' ingame' : ''}">${html}</div><p class="err">${esc(flash)}</p>`;
    if (wantCa) { const fresh = $('#cax'); if (keepCa && fresh && keepCa.dataset.k === wantCa) fresh.replaceWith(keepCa); else if (V.game.q.ff && fresh) CAX.playFF(V.game.q.ff); caTick(); }
    else CAX.stop();
    syncDock();
    if (OSK) {}
    else if (focus && $('#ai')) { const el = $('#ai'); el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
    else if (!TV && $('#ai') && V.game && (V.game.myTurn || (V.game.type === 'wtb' && V.game.clue === 1) || (V.game.type === 'cs' && V.game.found === 0))) $('#ai').focus();
    bind(); tvFit(); phoneFit();
  }
  function bind() {
    app.querySelectorAll('[data-a]').forEach(el => {
      const a = el.dataset.a;
      if (el.tagName === 'INPUT') { el.onchange = () => a === 'chat' ? send({ type: 'chatset', on: el.checked }) : a === 'play' ? send({ type: 'play', on: el.checked }) : toggleGame(el.dataset.g, el.checked); return; }
      const fire = e => {
        e.preventDefault();
        if (a === 'sec') { const k = el.dataset.s; SHUT.has(k) ? SHUT.delete(k) : SHUT.add(k); lobby(); bind(); const b = app.querySelector(`[data-a="sec"][data-s="${k}"]`); if (b) b.focus(); return; }
        if (a === 'info') { const g = el.dataset.g; INFO.has(g) ? INFO.delete(g) : INFO.add(g); lobby(); bind(); const b = app.querySelector(`.info[data-g="${g}"]`); if (b) b.focus(); return; }
        if (a === 'locked') return upsell(el.dataset.f);
        if (a === 'acct') return signIn(el.dataset.f);
        if (a === 'ca') return caSend(el.dataset.v);
        if (a === 'can') return caPad(el.dataset.n);
        if (a === 'len') return setLen(el.dataset.g, el.dataset.l);
        if (a === 'mode') return send({ type: 'mode', mode: el.dataset.m, teams: +el.dataset.n || 2 });
        if (a === 'team') { const p = V.players.find(p => p.pid === el.dataset.p), ids = V.teams.map(t => t.id); return send({ type: 'team', pid: el.dataset.p, team: ids[(ids.indexOf(p.side) + 1) % ids.length] }); }
        if (a === 'kick') return send({ type: 'kick', pid: el.dataset.p });
        if (a === 'teamname') { const n = prompt('Team name (16 characters max)', (V.teams.find(t => t.id === el.dataset.t) || {}).name || ''); if (n && n.trim().length > 16) { flash = 'Team names can be 16 characters at most.'; draw(true); return; } if (n) send({ type: 'teamname', team: el.dataset.t, name: n }); return; }
        if (a === 'rename') { const n = prompt('Your name (2 to 16 characters)', (me() || {}).name || ''); if (n && n.trim().replace(/\s+/g, ' ').length > 16) { flash = 'Names can be 16 characters at most.'; draw(true); return; } if (n) send({ type: 'name', name: n }); return; }
        // show the press straight away; the server confirms on the next reply
        if (a === 'fb') { if (pend && pend.k === qkey()) return; pend = { k: qkey(), o: el.dataset.o }; app.querySelectorAll('.opt').forEach(b => { b.disabled = true; if (b === el) b.classList.add('picked'); }); const st = $('.status'); if (st) st.textContent = 'Locked in. Waiting for the others…'; return send({ type: 'answer', o: el.dataset.o }, true); }
        if (a === 'rh') { if (pend && pend.k === qkey()) return; pend = { k: qkey(), o: el.dataset.c }; app.querySelectorAll('.hl .btn').forEach(b => { b.disabled = true; if (b === el) b.classList.add('picked'); }); return send({ type: 'answer', call: el.dataset.c }, true); }
        if (a === 'end' && !confirm('End the quiz now?')) return;
        send({ type: a });
      };
      // answers fire on touch-down so a screen refresh between press and release never swallows them
      if (a === 'fb' || a === 'rh' || a === 'ca' || a === 'can') el.onpointerdown = fire; else el.onclick = fire;
    });
    const f = $('#af'); if (f) f.onsubmit = e => { e.preventDefault(); const t = $('#ai').value.trim(); if (t) { typed = ''; $('#ai').value = ''; send({ type: 'answer', text: t }); } };
    const s = $('#sharefin'); if (s) s.onclick = () => { const text = $('#sharetext').textContent; if (navigator.share) navigator.share({ text }).catch(() => {}); else if (navigator.clipboard) { navigator.clipboard.writeText(text); flash = 'Result copied.'; draw(true); } };
    const l = $('#leave'); if (l) l.onclick = () => { leave(''); if (!TV) location.href = './#mpmenu'; };
  }
  function toggleGame(g, on) {
    let games = V.config.games.filter(x => x.g !== g);
    if (on) games.push({ g, len: 'm' });
    const order = Object.keys(GAMES); games.sort((a, b) => order.indexOf(a.g) - order.indexOf(b.g));
    if (!games.length) { flash = 'Pick at least one game.'; return draw(true); }
    send({ type: 'config', games });
  }
  function setLen(g, l) { send({ type: 'config', games: V.config.games.map(x => x.g === g ? { g, len: l } : x) }); }

  // countdowns tick between polls
  setInterval(() => {
    app.querySelectorAll('.secs[data-until]').forEach(el => { el.textContent = secs(+el.dataset.until); });
    app.querySelectorAll('.clock[data-until]').forEach(el => { el.firstChild.style.width = Math.max(0, Math.min(100, (+el.dataset.until - now()) / +el.dataset.total * 100)) + '%'; });
  }, 250);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) poll(); });

  if (TV) addEventListener('popstate', () => { const c = new URLSearchParams(location.search).get('c'); if (!c && code) leave(''); else if (c && c !== code) go(c.toUpperCase()); });
  // start: a link like /m/KICK or ?c=KICK joins that room; a saved room rejoins after a refresh
  const q = new URLSearchParams(location.search).get('c'), saved = TV ? null : store.get('tdko-mp-code');
  // join only once the page is actually on screen (pages loaded in the background by link previews never join)
  const whenSeen = f => { if (document.visibilityState === 'visible') return f(); const h = () => { if (document.visibilityState === 'visible') { document.removeEventListener('visibilitychange', h); f(); } }; document.addEventListener('visibilitychange', h); };
  if (!TV && q && /^[A-Z]{4}$/i.test(q)) { app.innerHTML = `<section class="card"><div class="busy"><span class="eb">Join a quiz</span><h2>Joining room ${esc(q.toUpperCase())}…</h2></div></section>`; whenSeen(() => join(q.toUpperCase())); }
  else if (TV && q && /^[A-Z]{4}$/i.test(q)) go(q.toUpperCase());
  else if (saved && !/[?&]host=1/.test(location.search)) join(saved, true);   // Host from the home menu always starts a new room
  else home('');
})();
