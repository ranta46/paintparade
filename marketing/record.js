// Records real gameplay of Paint Parade with a simple bot and logs game events with timestamps.
//   node record.js <out_dir> <seconds> [mode normal|daily|story] [seed]
// 12-25: seed 24..29 = Chapter 5 Misty Hills boards 1..6. 12-24: seed 18..23 = Chapter 4 Sunny Harbor boards 1..6 (12-24 late night). seed 12..17 = Chapter 3 Echo Park boards 1..6 (12-24 night). seed 6..11 = Chapter 2 Market Street boards 1..6 (12-24 PM). mode story plays Plink's Chapter 1 (Hue Town grey pictures -> colour) board 0..5 in order, holds each 'joins the parade' card ~2.6 s, logs {k:'story', v:i}
// Output: <out_dir>/session.webm + <out_dir>/events.json  (event t = seconds from video start)
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [out = 'rec', secs = '150', mode = 'normal', seedArg, sloppyArg] = process.argv.slice(2);
  const sloppy = Number(sloppyArg || (Math.random() < .5 ? .3 : .12));   // some sessions play badly on purpose: real near-misses and losses make better clips
  fs.mkdirSync(out, {recursive: true});
  const W = 720, H = 1280;
  const b = await chromium.launch();
  const ctx = await b.newContext({viewport: {width: W, height: H}, recordVideo: {dir: out, size: {width: W, height: H}}});
  const t0 = Date.now();
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.resolve(__dirname, '..', 'index.html') + '#rec');
  const origin = await p.evaluate(() => performance.timeOrigin);
  const offset = (origin - t0) / 1000;               // video starts at t0, page clock at origin
  const seed = seedArg ? Number(seedArg) : (mode === 'daily' ? Number(new Date().toLocaleDateString('en-CA').replace(/-/g, '')) * 7 + 3 : Math.floor(Math.random() * 1e9));
  await p.waitForTimeout(400);
  await p.evaluate(() => setInterval(() => window.__ev.push({t: performance.now() / 1000, k: 'left', v: __bot.left()}), 100));   // 12-19: pixels-left samples drive the live counter in reveal.py
  let si = mode === 'story' ? Number(seedArg || 0) : -1, cardAt = 0;
  const story = async i => { await p.evaluate(i => { window.__ev.push({t: performance.now() / 1000, k: 'story', v: i}); __bot.story(i % 6, Math.floor(i / 6)); }, i); };
  if (si >= 0) await story(si); else await p.evaluate(([m, s]) => __bot.start(m, s), [mode, seed]);
  const end = Date.now() + Number(secs) * 1000;
  let loseAt = 0;
  while (Date.now() < end) {
    const st = await p.evaluate((SLOPPY) => {
      if (__g().RUN && __g().RUN.mode === 'story' && !document.getElementById('ov').hidden) return {card: true};
      const g = __g(), L = g.L, ov = document.getElementById('ov');
      if (!ov.hidden) {
        const ups = [...ov.querySelectorAll('[data-a=up]')].map(b => b.dataset.k);
        if (ups.length) return {offer: ups};
        if (ov.querySelector('[data-a=again]')) return {over: true};
        return {menu: true};
      }
      if (!L || L.done) return {idle: true};
      if (L.t < 1.5) return {wait: true};   // human-like look at a new board (also gives a clean frame for quiz clips)
      if (L.belt.length >= (__g().RUN&&__g().RUN.depth>=5?4:5) || L.belt.some(b => b.s < 34)) return {wait: true};
      const ex = __bot.exposed(), val = c => c === 'x' ? 99 : (ex[c] || 0);
      let best = null, bs = -1;
      L.slots.forEach((s, i) => { if (s && val(s.c) > bs) { bs = val(s.c); best = ['slot', i]; } });
      L.cols.forEach((c, i) => { if (c.length && val(c[0].c) - .5 > bs) { bs = val(c[0].c) - .5; best = ['send', i]; } });
      if (Math.random() < SLOPPY) { const live = L.cols.map((c, i) => c.length ? i : -1).filter(i => i >= 0); if (live.length) best = ['send', live[Math.floor(Math.random() * live.length)]]; }
      if (best) { __bot[best[0]](best[1]); return {sent: true}; }
      return {wait: true};
    }, sloppy);
    if (st.card) { if (!cardAt) cardAt = Date.now(); if (Date.now() - cardAt > 2600) { cardAt = 0; const won = await p.evaluate(() => __g().L && __g().L.done && __bot.left() === 0); si = won ? Math.min(Math.floor(si / 6) * 6 + (Math.floor(si / 6) === 9 ? 2 : 5), si + 1) : si;   /* 12-25: chapter 9 = Snow Day event, 3 boards (seed 54..56) */ await story(si); } await p.waitForTimeout(120); continue; }
    if (st.offer) { await p.waitForTimeout(1600); const pick = st.offer[Math.floor(Math.random() * st.offer.length)]; await p.evaluate(k => __bot.up(k), pick); }
    else if (st.over) { if (!loseAt) loseAt = Date.now(); if (Date.now() - loseAt > 3500) { loseAt = 0; await p.evaluate(m => __bot.start(m), mode === 'daily' ? 'normal' : mode); } }
    else if (st.menu) { await p.evaluate(() => __bot.start('normal')); }
    await p.waitForTimeout(st.sent ? 380 : 120);
  }
  const ev = await p.evaluate(() => window.__ev);
  ev.forEach(e => e.t = +(e.t + offset).toFixed(3));
  const vid = await p.video().path();
  await ctx.close(); await b.close();
  fs.renameSync(vid, path.join(out, 'session.webm'));
  fs.writeFileSync(path.join(out, 'events.json'), JSON.stringify({mode, seed, secs: Number(secs), errs, ev}));
  console.log('recorded', out, 'events', ev.length, 'errors', errs.length);
})();
