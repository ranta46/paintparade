// 12-25: run before every push. `node marketing/qa_journey.js "http://localhost:8765/index.html?s=tt" 390 844 /tmp/qa 120` (serve the repo with python3 -m http.server 8765). Env: HOME1=1 = leave to the Bandstand after board 1; SL=0.7 = sloppy taps.
// Full new-player journey QA: real taps, follows the main button on every card, logs the trail.
// node qa.js <url> <w> <h> <outdir> [maxSteps]
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
(async () => {
  const [url, W, H, out, maxS = '400'] = process.argv.slice(2);
  fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch();
  const ctx = await b.newContext({viewport: {width: +W, height: +H}});
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push('PAGEERR ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('CONSOLE ' + m.text()); });
  await p.goto(url);
  await p.waitForTimeout(800);
  if (process.env.SL) await p.evaluate(v => window.__SL = +v, process.env.SL);
  const trail = []; let last = '', same = 0, shots = 0;
  const tapLogical = async (x, y) => {
    const pt = await p.evaluate(([x, y]) => { const cv = document.getElementById('cv'), r = cv.getBoundingClientRect(), d = devicePixelRatio || 1, W = cv.width, H = cv.height, sc = Math.min(W / 360, H / 640), ox = (W - 360 * sc) / 2, oy = (H - 640 * sc) / 2; return {x: r.left + (x * sc + ox) / d, y: r.top + (y * sc + oy) / d}; }, [x, y]);
    await p.mouse.click(pt.x, pt.y);
  };
  for (let step = 0; step < +maxS; step++) {
    const st = await p.evaluate(() => {
      const g = __g(), L = g.L, ov = document.getElementById('ov');
      if (!ov.hidden) {
        const btns = [...ov.querySelectorAll('button')].filter(b => b.offsetParent !== null).map(b => b.textContent.trim().slice(0, 40));
        const h = (ov.querySelector('h1,h2,h3,.ttl,b') || ov).textContent.trim().slice(0, 60);
        return {ov: true, h, btns, input: !!ov.querySelector('input'), txt: ov.innerText.slice(0, 200)};
      }
      if (!L || L.done) return {idle: true};
      if (L.belt.length >= 4 || L.belt.some(b => b.s < 34)) return {wait: true};
      const ex = {}; for (let i = 0; i < 12; i++) for (const sd of [0, 1, 2, 3]) { const t = g.target(sd, i); if (t) { const c = L.grid[t[0]][t[1]]; ex[c] = (ex[c] || 0) + 1; } }
      const val = c => c === 'x' ? 99 : (ex[c] || 0);
      let best = null, bs = -1;
      L.slots.forEach((s, i) => { if (s && val(s.c) > bs) { bs = val(s.c); const r = g.slotRect(i); best = [r.x + r.w / 2, r.y + r.h / 2]; } });
      L.cols.forEach((c, i) => { if (c.length && val(c[0].c) - .5 > bs) { bs = val(c[0].c) - .5; const r = g.colRect(i); best = [r.x + r.w / 2, r.y + 30]; } });
      if (window.__SL && Math.random() < window.__SL) { const live = L.cols.map((c, i) => c.length ? i : -1).filter(i => i >= 0); if (live.length) { const r = g.colRect(live[Math.floor(Math.random() * live.length)]); best = [r.x + r.w / 2, r.y + 30]; } }
      return best ? {tap: best, run: g.RUN && g.RUN.mode} : {wait: true};
    });
    if (st.tap) { await tapLogical(...st.tap); await p.waitForTimeout(300); continue; }
    if (st.wait || st.idle) { await p.waitForTimeout(250); if (st.idle) { same++; if (same > 40) { trail.push('STUCK idle (no card, no board)'); break; } } continue; }
    same = 0;
    const key = st.h + '|' + st.btns.join(',');
    if (key !== last) { trail.push(`[${st.h}] {${st.btns.join(' / ')}}`); last = key; await p.screenshot({path: `${out}/s${String(shots++).padStart(2, '0')}.png`}); } else { await p.waitForTimeout(400); }
    if (!st.btns.length) { await p.waitForTimeout(600); continue; }
    if (st.input) { await p.fill('#ov input', 'Mia'); }
    // pick the main forward button
    const pref = process.env.HOME1 ? [/^Map/, /Bandstand|Home|⌂/, /That.s me/, /Story/, /Next/, /Later|Not now/] : [/^Next/, /Continue/, /That's me/, /^Play/, /Story/, /Let's/, /Follow/, /Go/, /Paint/, /Yay/, /OK/, /Collect/, /Start/, /Plink helps/, /Try again/, /Later|Not now|Close|Back/];
    let idx = -1;
    for (const r of pref) { idx = st.btns.findIndex(t => r.test(t)); if (idx >= 0) break; }
    if (idx < 0) idx = 0;
    const btn = p.locator('#ov button:visible').nth(idx);
    await btn.click({timeout: 3000}).catch(e => trail.push('CLICKFAIL ' + st.btns[idx]));
    await p.waitForTimeout(500);
    const s = await p.evaluate(() => ({ch1: __g().S.ch1, ch2: __g().S.ch2}));
    if (s.ch1 >= 6 && trail.length > 5 && !trail.includes('CH1 DONE')) trail.push('CH1 DONE');
  }
  const S = await p.evaluate(() => JSON.stringify({ch1: __g().S.ch1, ch2: __g().S.ch2, nm: __g().S.nm}));
  console.log(trail.join('\n')); console.log('STATE', S); console.log('ERRS', errs.length, errs.slice(0, 5).join('\n'));
  await b.close();
})();
