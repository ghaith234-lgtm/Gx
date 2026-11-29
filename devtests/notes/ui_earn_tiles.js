// 🏦 v3.36.84 the Earn window as tiles, in a real browser (run through `ui_earn.py --tiles`) — the owner 29-11: «earn خليه خانات وندخل
//   عليها حسب المنصه او رقم api اذا نفس المنصه». Three wallets: W1 and W2 on OKX, W3 on a test exchange that cannot read Earn.
//   ① the window opens on one tile per wallet: its exchange and its name · the two OKX tiles show their API keys' first digits (they share
//   one exchange) · W3 none, and it says its exchange cannot read Earn yet · each tile: in Earn $ · today's profit · green crumbs · park
//   state · the main page keeps the totals, the notices and the park switch, and no coin rows · ② a tap opens that wallet: its title,
//   «→ كل المحافظ», its key, its own today / yesterday, its coin rows, its park rows · ③ 🧹 there resets that wallet only · ④ W3's page
//   says so · back to the tiles · ⑤ a phone width · no page error
const { chromium } = require('playwright');
const path = require('path');
const URL = process.argv[2], SHOTS = process.argv[4] && process.argv[4] !== '-' ? process.argv[4] : '', Q = process.argv.includes('-q');
const res = [];
function ok(name, cond, det) { res.push(!!cond); if (!Q || !cond) console.log((cond ? '✅ ' : '❌ ') + name + (cond ? '' : ' — ' + String(JSON.stringify(det)).slice(0, 900))); }
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function open(pg) {
  await pg.goto(URL, { waitUntil: 'domcontentloaded' });
  await pg.waitForFunction(() => typeof DATA !== 'undefined' && DATA && typeof openEarn === 'function', null, { timeout: 30000 });
  await pg.evaluate(() => { const sp = document.getElementById('splash'); if (sp) sp.remove() });
  await sleep(500);
}
const mtext = pg => pg.evaluate(() => { const m = document.querySelector('#modal') || document.body; return m.innerText });
const tiles = pg => pg.evaluate(() => [...document.querySelectorAll('#modal .erw')].map(b => ({ w: b.dataset.w, t: b.innerText, ex: ((b.querySelector('.exb') || {}).textContent || '').trim(),
  green: b.classList.contains('green'), off: b.classList.contains('off'), h: Math.round(b.getBoundingClientRect().height) })));
(async () => {
  const br = await chromium.launch();
  const errs = [];
  const ctx = await br.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: SHOTS ? 2 : 1 });
  await ctx.addInitScript(() => { try { localStorage.setItem('dash_stick', 'off'); localStorage.setItem('dash_anim', 'none') } catch (e) {} });
  const pg = await ctx.newPage();
  pg.on('pageerror', e => errs.push(String(e)));
  await pg.route('**/*', rt => (/^https?:\/\/127\.0\.0\.1[:/]/.test(rt.request().url()) ? rt.continue() : rt.abort()));
  await pg.routeWebSocket(/.*/, () => {});
  await open(pg);
  await pg.click('#bEarn'); await sleep(1100);
  let t = await mtext(pg), T = await tiles(pg);
  const by = Object.fromEntries(T.map(x => [x.w, x]));
  ok(`① one tile per wallet (${T.map(x => x.w).join(' · ')}) · each with its exchange (OKX · OKX · TX)`,
     T.length === 3 && by.W1 && by.W2 && by.W3 && by.W1.ex === 'OKX' && by.W2.ex === 'OKX' && by.W3.ex === 'TX', T);
  ok('① the two OKX wallets show their API keys\' first digits («FAKE-K…» · «FAKE2-…») · W3 (alone on its exchange) none',
     /🔑\s*FAKE-K…/.test(by.W1.t) && /🔑\s*FAKE2-…/.test(by.W2.t) && !/🔑/.test(by.W3.t), { W1: by.W1.t, W2: by.W2.t, W3: by.W3.t });
  ok('① each OKX tile: in Earn $2750 · the coins (3) · its own today (W1 +$0.30 · W2 +$0.12) · green crumbs · the park state',
     /\$2750/.test(by.W1.t) && /العملات: 3/.test(by.W1.t) && /\+\$0\.30/.test(by.W1.t) && /\+\$0\.12/.test(by.W2.t) && /فتات قابل للبيع: 1/.test(by.W1.t) && by.W1.green
     && /الركن التلقائي متوقف/.test(by.W1.t), { W1: by.W1.t, W2: by.W2.t });
  ok('① W3: «قراءة Earn غير متاحة لمنصة تست إكس بعد» · park not available there · shown dimmed',
     /قراءة Earn غير متاحة لمنصة تست إكس بعد/.test(by.W3.t) && /الركن غير متاح لمنصتها بعد/.test(by.W3.t) && by.W3.off, by.W3);
  ok('① the main page: «🏦 Earn — كل المحافظ» · the totals of all wallets (today $0.42 · yesterday $1.25) · the notices · the park switch and band · no coin rows',
     /🏦 Earn — كل المحافظ/.test(t) && /اليوم[\s\S]*\$0\.42/.test(t) && /أمس[\s\S]*\$1\.25/.test(t) && !!(await pg.$('#ernDay')) && !!(await pg.$('.pkon')) && !!(await pg.$('#pkKeep'))
     && !(await pg.$('#modal .earnc')) && !(await pg.$('#modal .pkr')), t.slice(0, 500));
  ok(`① the tiles sit side by side on a computer (${T.map(x => x.h).join(' · ')} px)`, await pg.evaluate(() => { const b = [...document.querySelectorAll('#modal .erw')].map(e => e.getBoundingClientRect().top); return new Set(b.map(Math.round)).size < b.length }), T.map(x => x.h));
  if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, 'earn_tiles.png') });
  // ② W2's page
  await pg.click('#modal .erw[data-w="W2"]'); await sleep(1100);
  t = await mtext(pg);
  const rows = await pg.evaluate(() => [...document.querySelectorAll('#modal .earnc .ernr')].map(r => ({ t: r.innerText, g: r.classList.contains('green') })));
  const prow = await pg.evaluate(() => [...document.querySelectorAll('#modal .pkr')].map(r => r.innerText));
  ok('② a tap opens W2: «🏦 Earn — 👛 W2» · «→ كل المحافظ» · its OKX badge and key «FAKE2-…» · its own today $0.12 · yesterday $0.25',
     /🏦 Earn — 👛 W2/.test(t) && !!(await pg.$('#modal .ernback')) && /FAKE2-…/.test(t) && /اليوم[\s\S]*\$0\.12/.test(t) && /أمس[\s\S]*\$0\.25/.test(t) && !/FAKE-K…/.test(t), t.slice(0, 500));
  ok(`② … its coin rows (${rows.length}: XRP green · USDT · SOL) and its own park rows (${prow.length}) — no other wallet named`,
     rows.length === 3 && rows.some(r => /XRP/.test(r.t) && r.g) && prow.length >= 2 && !/W1|W3/.test(t.replace(/👛 W2/g, '')), { rows, prow });
  if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, 'earn_wallet.png') });
  // ③ 🧹 there ⇒ W2 only
  await pg.click('#modal .earnc .ernr.green .ernbtn'); await sleep(1300);
  t = await mtext(pg);
  const g2 = await pg.evaluate(() => [...document.querySelectorAll('#modal .earnc .ernr.green')].length);
  ok('③ 🧹 on W2\'s page: W2\'s XRP is no longer green · still on W2\'s page', g2 === 0 && /🏦 Earn — 👛 W2/.test(t), { g2 });
  await pg.click('#modal .ernback'); await sleep(1100);
  T = await tiles(pg);
  const by2 = Object.fromEntries(T.map(x => [x.w, x]));
  ok('③ back on the tiles: W1 still has its green crumbs · W2 none', T.length === 3 && by2.W1.green && /فتات قابل للبيع: 1/.test(by2.W1.t) && !by2.W2.green && !/فتات قابل للبيع/.test(by2.W2.t), { W1: by2.W1.t, W2: by2.W2.t });
  // ④ W3's page
  await pg.click('#modal .erw[data-w="W3"]'); await sleep(1100);
  t = await mtext(pg);
  ok('④ W3\'s page: says its exchange cannot read Earn yet · park not available there · no coin rows', /🏦 Earn — 👛 W3/.test(t) && /قراءة Earn غير متاحة لمنصة تست إكس بعد/.test(t)
     && /الركن غير متاح لمنصة تست إكس بعد/.test(t) && !(await pg.$('#modal .earnc')), t.slice(0, 500));
  await pg.click('#modal .ernback'); await sleep(1000);
  ok('④ «→ كل المحافظ» brings the tiles back', (await tiles(pg)).length === 3 && /🏦 Earn — كل المحافظ/.test(await mtext(pg)), '');
  // ⑤ phone
  const ph = await ctx.newPage(); ph.on('pageerror', e => errs.push(String(e)));
  await ph.setViewportSize({ width: 390, height: 840 });
  await ph.route('**/*', rt => (/^https?:\/\/127\.0\.0\.1[:/]/.test(rt.request().url()) ? rt.continue() : rt.abort()));
  await ph.routeWebSocket(/.*/, () => {});
  await open(ph);
  await ph.evaluate(() => openEarn()); await sleep(1200);
  const ov = await ph.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  const pw = await ph.evaluate(() => [...document.querySelectorAll('#modal .erw')].map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.right)] }));
  if (SHOTS) await ph.screenshot({ path: path.join(SHOTS, 'earn_tiles_390.png') });
  await ph.evaluate(() => openEarnW('W1')); await sleep(1200);
  const ov2 = await ph.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  if (SHOTS) await ph.screenshot({ path: path.join(SHOTS, 'earn_wallet_390.png') });
  ok(`⑤ a phone width (390): the tiles one under another, inside the screen (${pw.map(x => x.join('–')).join(' · ')}) · a wallet's page fits · no sideways scroll`,
     ov <= 1 && ov2 <= 1 && pw.length === 3 && pw.every(([l, r]) => l >= 0 && r <= 390) && new Set(pw.map(x => x[0])).size === 1, { ov, ov2, pw });
  ok('no page error', errs.length === 0, errs.slice(0, 3));
  await br.close();
  const n = res.filter(Boolean).length;
  console.log(`${n === res.length ? '✅' : '❌'} ui_earn_tiles: ${n}/${res.length}`);
  process.exit(n === res.length ? 0 : 1);
})().catch(e => { console.log('❌ ui_earn_tiles crashed: ' + e); process.exit(1) });
