// 🔀 «شبكة عملتين» — its card in a real browser (run through ui_pair_card.py · a LINK/XRP bot planted as its engine leaves it):
//   ① the card: LINK/XRP · 🔀 · the profit in XRP (≈ $ beside it — never «$» on the XRP number) · the ratio · the next buy/sell · today ·
//     what it holds (with the dollar of the swap in flight) · the status «⏳ تبديل جارٍ»
//   ② ⏸ pause buy ⇒ the state file gets the floor at the ratio · the button turns «▶️ استئناف الشراء» · ▶️ asks first, then clears it
//   ③ 🪜 the levels window (the ratio row between them) · ④ ⚙ its own details window
//   ⑤ the skins ج · ب · OKX: the card reads its own data (LINK/XRP · XRP · the next buy) · ⑥ the compact row: today in XRP
//   ⑧ v3.36.92: a swap stuck 25 minutes — the card, ⚙ its details and a skin say since when and why · the skins' «اليوم» by the choice
//   ⑨ v3.36.93: «الربح يذهب إلى: الدولار» — the card, ⚙ its details, a skin and the compact row in USDT
//   ⑩ v3.36.95: the big white profit by «الربح يذهب إلى» — نصفان ⇒ both coins (skins ج · ب · OKX · ⚙ details · a phone) · one coin ⇒ that one
//   ⑪ v3.36.96: the map 🗺️ — the node «🔀 اليوم» by the choice (a coin per line) · «📍 الربح داخل البوت» · no dollar line · its window
//   ⑫ v3.36.97: 🛡️ the guard page — the coin audit row carries «🔀 شبكة عملتين» (its second coin) and its wait reason
//   ⑬ v3.37.2: «الربح يذهب إلى» on the card (old card + every skin): ask → request → ⏳ → taken · the profit and the green «اليوم» keep every
//     coin (the destination first) · three coins on a phone · an older engine asks for the update · 💣 disables the chips · the map node
//   ⑦ a phone width: no sideways scroll · no page error
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const URL = process.argv[2], DIR = process.argv[3], SHOTS = process.argv[4] && process.argv[4] !== '-' ? process.argv[4] : '', Q = process.argv.includes('-q');
const SP = path.join(DIR, 'pair_link_ui', 'grid_state_LINK-XRP.json');
const res = [];
function ok(name, cond, det) { res.push(!!cond); if (!Q || !cond) console.log((cond ? '✅ ' : '❌ ') + name + (cond ? '' : ' — ' + String(JSON.stringify(det)).slice(0, 900))); }
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function page(br, errs, o) {
  o = o || {};
  const ctx = await br.newContext({ viewport: o.vp || { width: 1280, height: 900 }, deviceScaleFactor: SHOTS ? 2 : 1 });
  await ctx.addInitScript(v => { try { localStorage.setItem('dash_stick', 'off'); localStorage.setItem('dash_anim', 'none');
    if (v.skin) localStorage.setItem('dash_skin', v.skin); else localStorage.removeItem('dash_skin');
    if (v.cmp) localStorage.setItem('dash_cmp', 'on'); else localStorage.removeItem('dash_cmp') } catch (e) {} }, { skin: o.skin || '', cmp: !!o.cmp });
  const pg = await ctx.newPage();
  pg.on('pageerror', e => errs.push(String(e)));
  await pg.route('**/*', rt => (/^https?:\/\/127\.0\.0\.1[:/]/.test(rt.request().url()) ? rt.continue() : rt.abort()));
  await pg.routeWebSocket(/.*/, () => {});
  await pg.goto(URL, { waitUntil: 'domcontentloaded' });
  await pg.waitForFunction(() => typeof DATA !== 'undefined' && DATA && DATA.bots && document.querySelector('.card[data-dir]'), null, { timeout: 30000 });
  await pg.evaluate(() => { const sp = document.getElementById('splash'); if (sp) sp.remove() });
  await sleep(1500);
  return { ctx, pg };
}
const cardText = pg => pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); return el ? el.innerText.replace(/\s+/g, ' ') : '' });
(async () => {
  const br = await chromium.launch();
  const errs = [];
  let { ctx, pg } = await page(br, errs);
  // ① the card
  const t = await cardText(pg);
  const pr = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); return el && el._r ? { p: el._r.profit.innerText, u: el._r.usd.innerText } : {} });
  ok('① the card «🔀 شبكة عملتين» LINK/XRP · the profit +1.2 XRP with ≈ 2.40$ beside it (no «$» on the XRP number)',
     /LINK\/XRP/.test(t) && /شبكة عملتين/.test(t) && /\+1\.2 XRP/.test(pr.p || '') && !/\$/.test(pr.p || '') && /2\.40\$/.test(pr.u || ''), { t: t.slice(0, 300), pr });
  ok('① the ratio 7.52 · the next buy 7.352941 · the next sell 7.65 · today +0.4', /7\.52/.test(t) && /7\.352941/.test(t) && /7\.65/.test(t) && /\+0\.4/.test(t), t.slice(0, 600));
  ok('① what it holds: 100 XRP · 3 LINK · 1.2500 USDT between the legs · its value in XRP vs the start', /100 XRP · 3 LINK/.test(t) && /1\.2500 USDT/.test(t) && /123\.185 XRP · [-+][0-9.]+%/.test(t), t);
  ok('① the status: a swap in flight through the dollar', /تبديل جارٍ عبر الدولار/.test(t), t.slice(-200));
  ok('① 6 buy · 5 sell levels · 3 completed sales', /6 شراء · 5 بيع · 3 بيعة مكتملة/.test(t), t);
  if (SHOTS) { await pg.locator('.card.pair[data-dir]').scrollIntoViewIfNeeded(); await sleep(2500);
    await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, 'pair_card.png') }) }
  // ② ⏸ / ▶️
  await pg.click('.card.pair[data-dir] [data-k="ab"]');
  await sleep(1800);
  let s = JSON.parse(fs.readFileSync(SP));
  ok('② ⏸ pause buy ⇒ the state file: the floor at the ratio (7.52) — the control fields only', Math.abs((+s.buy_floor || 0) - 7.52) < 1e-9 && !s.pause_buy, { bf: s.buy_floor, pb: s.pause_buy });
  await pg.evaluate(() => tick()); await sleep(1500);
  const ab = await pg.evaluate(() => document.querySelector('.card.pair[data-dir] [data-k="ab"]').innerText);
  ok('② … the button now says «▶️ استئناف الشراء» and the next buy «⏸ موقوف»', /استئناف الشراء/.test(ab) && /⏸ موقوف/.test(await cardText(pg)), ab);
  await pg.click('.card.pair[data-dir] [data-k="ab"]');
  await sleep(600);
  const dlg = await pg.evaluate(() => { const h = [...document.querySelectorAll('h2')].map(x => x.innerText).join(' | '); return h });
  s = JSON.parse(fs.readFileSync(SP));
  ok('② ▶️ resume asks first (a confirm window) — nothing changed yet', /استئناف الشراء/.test(dlg) && Math.abs((+s.buy_floor || 0) - 7.52) < 1e-9, dlg);
  await pg.click('#pa_rs'); await sleep(1800);
  s = JSON.parse(fs.readFileSync(SP));
  ok('② ✅ yes ⇒ the floor cleared', !(+s.buy_floor) && !s.pause_buy, { bf: s.buy_floor });
  // ③ the levels
  await pg.evaluate(() => tick()); await sleep(1200);
  await pg.click('.card.pair[data-dir] [data-k="lddr"]'); await sleep(600);
  const lv = await pg.evaluate(() => ({ h: ([...document.querySelectorAll('h2')].pop() || {}).innerText || '', rows: document.querySelectorAll('.pairlv tbody tr').length,
    mid: (document.querySelector('.pairlv tr.pmid') || {}).innerText || '' }));
  ok('③ 🪜 the levels: 11 levels + the ratio row between them', /مستويات/.test(lv.h) && lv.rows === 12 && /7\.52/.test(lv.mid), lv);
  await pg.evaluate(() => hideModal()); await sleep(400);
  // ④ details
  await pg.click('.card.pair[data-dir] .cset'); await sleep(600);
  const dt = await pg.evaluate(() => document.querySelector('#modal') ? document.querySelector('#modal').innerText : '');
  ok('④ ⚙ its own details window (the settings in XRP · the step · 6 · 5 · the guard switch)', /تفاصيل «شبكة عملتين»/.test(dt) && /20 XRP/.test(dt) && /6 · 5/.test(dt) && /الحارس/.test(dt), dt.slice(0, 400));
  await pg.evaluate(() => hideModal());
  if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, 'pair_page.png') });
  await ctx.close();
  // ⑤ the skins
  for (const [sk, nm] of [['c', 'ج'], ['b', 'ب'], ['o', 'OKX']]) {
    ({ ctx, pg } = await page(br, errs, { skin: sk }));
    const k = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); if (!el) return {};
      const b = botOf(el.dataset.dir), sk = el.querySelector('.skin'); return { kind: skKind(el, b), txt: sk ? sk.innerText.replace(/\s+/g, ' ') : '' } });
    ok(`⑤ skin ${nm}: the card reads its own data (LINK/XRP · XRP · the next buy · today in XRP) — not the grid's`,
       k.kind === 'pair' && /LINK\/XRP/.test(k.txt) && /XRP/.test(k.txt) && /الشراء القادم/.test(k.txt) && /\+0\.4 XRP/.test(k.txt) && !/\+0\.4\d*\$/.test(k.txt), k);
    if (SHOTS) { await pg.locator('.card.pair[data-dir]').scrollIntoViewIfNeeded(); await sleep(2500);
      await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, `pair_skin_${sk}.png`) }) }
    await ctx.close();
  }
  // ⑥ the compact row
  ({ ctx, pg } = await page(br, errs, { cmp: true }));
  const cm = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); const r = el && el._cmr; return r ? r.innerText.replace(/\s+/g, ' ') : '' });
  ok('⑥ the compact row: «🔀 شبكة عملتين» · today +0.4 XRP (not dollars)', /شبكة عملتين/.test(cm) && /\+0\.4 XRP/.test(cm), cm);
  // 🔀 v3.36.91: «الربح يذهب إلى» نصفان ⇒ الربحان · الثانية ⇒ الثانية (المالك: «الكرت المختصر يبين الربحين يعني حسب الاختيار»)
  const S0 = fs.readFileSync(SP, 'utf8'), day = Object.keys(JSON.parse(S0).daily)[0];
  const setPt = async (pt, m, o) => { await sleep(1200);          // (the server re-reads the state when its time changes — a new second)
    const J = JSON.parse(fs.readFileSync(SP, 'utf8')); J.pair.pt = pt; J.daily = { [day]: m }; J.daily_other = { [day]: o };
    fs.writeFileSync(SP, JSON.stringify(J)); await pg.evaluate(() => tick()); await sleep(1800);
    return pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); return el && el._cmr ? el._cmr.innerText.replace(/\s+/g, ' ') : '' }) };
  const cH = await setPt('half', 0.2, 0.4), cO = await setPt('other', 0, 0.8);
  ok(`⑥ half and half ⇒ both profits in the row («${(cH.match(/[+−][^ ]+ XRP · [+−][^ ]+ LINK/) || [''])[0]}») · the second coin ⇒ that one only («${(cO.match(/[+−][^ ]+ LINK/) || [''])[0]}»)`,
     /\+0\.2 XRP · \+0\.4 LINK/.test(cH) && /\+0\.8 LINK/.test(cO) && !/XRP ·/.test(cO), { cH, cO });
  await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); el._cmr.click() }); await sleep(900);
  const full = await pg.evaluate(() => (document.querySelector('.card.pair[data-dir]') || {}).innerText || '');
  ok('⑥ … and the full card says the same (today +0.8 LINK)', /\+0\.8 LINK/.test(full), full.slice(0, 300));
  await pg.setViewportSize({ width: 390, height: 840 }); await setPt('half', 0.2345, 0.4567);
  const ovc = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); el.classList.remove('cmpo'); const r = el._cmr;
    return { ov: document.documentElement.scrollWidth - innerWidth, rw: r.scrollWidth - r.clientWidth } });
  ok(`⑥ a phone (390): the row with both profits fits (page ${ovc.ov} · row ${ovc.rw})`, ovc.ov <= 1 && ovc.rw <= 1, ovc);
  fs.writeFileSync(SP, S0);
  await ctx.close();
  // ⑧ 🔀 v3.36.92: a swap whose second leg has not completed for 25 minutes (OKX refused it 12 times) — since when and why · the skins' today by the choice
  { await sleep(1200);
    const J = JSON.parse(S0); J.op = { id: 99, k: '0', kind: 'sell', ts: Date.now() / 1000 - 1500, sold: 2.6, usd: 39.95, tries: 12 }; J.usd_booked = 39.952;
    J.pair.pt = 'half'; J.daily = { [day]: 0.2 }; J.daily_other = { [day]: 0.4 };
    fs.writeFileSync(SP, JSON.stringify(J)) }
  ({ ctx, pg } = await page(br, errs));
  const tS = await cardText(pg);
  ok('⑧ the card: «⚠️ تبديل لم يكتمل منذ 25 دقيقة: رفضت المنصة شراء XRP 12 مرة — يعيد المحاولة تلقائياً · الدولار (39.9520 USDT) محجوز للبوت»',
     /⚠️ تبديل لم يكتمل منذ 25 دقيقة: رفضت المنصة شراء XRP 12 مرة — يعيد المحاولة تلقائياً · الدولار \(.?39\.9520 USDT.?\) محجوز للبوت/.test(tS), tS.slice(-260));
  await pg.evaluate(() => pairDetails(botOf(document.querySelector('.card.pair[data-dir]').dataset.dir))); await sleep(700);
  const dS = await pg.evaluate(() => ([...document.querySelectorAll('.modal, #modal, .mdl')].pop() || document.body).innerText.replace(/\s+/g, ' '));
  ok('⑧ ⚙ its details: a row «⏳ التبديل الجاري» with the same words', /⏳ التبديل الجاري ⚠️ تبديل لم يكتمل منذ 25 دقيقة/.test(dS), dS.slice(0, 400));
  await ctx.close();
  ({ ctx, pg } = await page(br, errs, { skin: 'c' }));
  const kS = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'), sk = el && el.querySelector('.skin'); return sk ? sk.innerText.replace(/\s+/g, ' ') : '' });
  ok('⑧ the skin: the chip «⚠️ تبديل لم يكتمل منذ 25 دقيقة» · and «اليوم» by «الربح يذهب إلى» (half ⇒ +0.2 XRP · +0.4 LINK)',
     /⚠️ تبديل لم يكتمل منذ 25 دقيقة/.test(kS) && /\+0\.2 XRP · \+0\.4 LINK/.test(kS), kS.slice(0, 500));
  await ctx.close();
  ({ ctx, pg } = await page(br, errs, { vp: { width: 390, height: 840 } }));
  const ov8 = await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok(`⑧ a phone (390) with the long warning: the page fits (${ov8})`, ov8 <= 1, ov8);
  if (SHOTS) { await pg.locator('.card.pair[data-dir]').scrollIntoViewIfNeeded(); await sleep(2500);
    await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, 'pair_card_stuck_390.png') }) }
  await ctx.close();
  fs.writeFileSync(SP, S0);
  // ⑨ 💵 v3.36.93: «الربح يذهب إلى: الدولار» — the profit in USDT everywhere (the XRP rounding beside it), its value in XRP, the rates in USDT
  { await sleep(1200);
    const J = JSON.parse(S0); J.pair.pt = 'usd'; J.op = null; J.usd_booked = 0.01; J.total_profit = -0.010009; J.profit_usd = 2.75;
    J.daily = { [day]: -0.000009 }; J.daily_usd = { [day]: 0.62 };
    J.swaps = J.swaps.concat([{ t: Date.now() / 1000 - 60, kind: 'sell', j: 0, sold: 2.6, got: 19.999991, profit: -0.000009, usd: 0.55 }]);
    fs.writeFileSync(SP, JSON.stringify(J)) }
  ({ ctx, pg } = await page(br, errs));
  const tU = await cardText(pg);
  const pU = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); return el && el._r ? { p: el._r.profit.innerText.replace(/\s+/g, ' '),
    u: el._r.usd.innerText, lb: el._r.profit.parentNode.querySelector('.dl').innerText, ul: el._r.usd.parentNode.querySelector('.dl').innerText,
    td: el._r.today.innerText, rt: el._r.rates.innerText, md: el._r.mode.innerText, ti: el._r.profit.title,
    on: ((el._r.ptrow.querySelector('.ptc.on') || {}).innerText || '') } : {} });
  // v3.37.2: more than one coin ⇒ the label is «💎 الربح» (each number carries its coin — nothing cut on a phone) · «💎 إلى …» left the mode line — the chip «💵 الدولار» is lit instead
  ok('⑨ the card: «💎 الربح» (each number with its coin) +2.7500$ (the whole «+2.7500 USDT» in its title · its XRP rounding −0.010009 under it) · «🔁 الربح محسوباً بـXRP» ≈ 1.36 XRP · the lit chip «💵 الدولار»',
     /^(💎 )?الربح$/.test(pU.lb.trim()) && /\+2\.7500\$/.test(pU.p) && /−0\.010009 XRP/.test(pU.p) && /^\+2\.7500 USDT · −0\.010009 XRP$/.test(pU.ti) && /الربح محسوباً بـXRP/.test(pU.ul) && /≈ 1\.36\d* XRP/.test(pU.u)
     && !/💎 إلى/.test(pU.md) && /الدولار/.test(pU.on), pU);
  ok('⑨ today +0.6200 USDT · −0.000009 XRP · the rates per day / month / year in USDT · the last sale «الربح +0.5500 USDT»',
     /\+0\.6200 USDT · −0\.000009 XRP/.test(pU.td) && /USDT/.test(pU.rt) && !/XRP/.test(pU.rt) && /الربح \+0\.5500 USDT · −0\.000009 XRP/.test(tU), { pU, s: tU.slice(-220) });
  await pg.evaluate(() => pairDetails(botOf(document.querySelector('.card.pair[data-dir]').dataset.dir))); await sleep(700);
  const dU = await pg.evaluate(() => ([...document.querySelectorAll('.modal, #modal, .mdl')].pop() || document.body).innerText.replace(/\s+/g, ' '));
  ok('⑨ ⚙ its details: the profit +2.7500 USDT · «الربح يذهب إلى الدولار (USDT) — حرّ في محفظتك»', /\+2\.7500 USDT/.test(dU) && /الربح يذهب إلى الدولار \(USDT\) — حرّ في محفظتك/.test(dU),
     dU.slice(0, 900));
  await ctx.close();
  ({ ctx, pg } = await page(br, errs, { skin: 'c' }));
  const kU = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'), sk = el && el.querySelector('.skin'); return sk ? sk.innerText.replace(/\s+/g, ' ') : '' });
  ok('⑨ the skin: «💎 الربح بعملاته» 2.7500 USDT · −0.010009 XRP (v3.37.2: the rounding beside it, as on the card) · today +0.6200 USDT · «🔁 الربح محسوباً بالرئيسية»',
     /الربح بعملاته/.test(kU) && /2\.7500 ?USDT · -0\.010009 ?XRP/.test(kU) && /\+0\.6200 USDT/.test(kU) && /الربح محسوباً بالرئيسية/.test(kU), kU.slice(0, 700));
  if (SHOTS) { await pg.locator('.card.pair[data-dir]').scrollIntoViewIfNeeded(); await sleep(2500);
    await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, 'pair_skin_c_usd.png') }) }
  await ctx.close();
  ({ ctx, pg } = await page(br, errs, { cmp: true, vp: { width: 390, height: 840 } }));
  const cU = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); const r = el && el._cmr; return r ? r.innerText.replace(/\s+/g, ' ') : '' });
  const ovU = await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok(`⑨ the compact row: today +0.6200 USDT · a phone (390) fits (${ovU})`, /\+0\.6200 USDT/.test(cU) && ovU <= 1, { cU, ovU });
  await ctx.close();
  ({ ctx, pg } = await page(br, errs, { vp: { width: 390, height: 840 } }));
  await pg.locator('.card.pair[data-dir]').scrollIntoViewIfNeeded(); await sleep(1200);
  const cutU = await pg.evaluate(() => [...document.querySelectorAll('.card.pair[data-dir] .dcacell b')].filter(b => b.offsetParent && b.scrollWidth > b.clientWidth + 1)
    .map(b => `${(b.parentNode.querySelector('.dl') || {}).innerText || '?'}: ${b.innerText.replace(/\s+/g, ' ')} (${b.scrollWidth} > ${b.clientWidth})`));
  const pW = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'); return el && el._r ? el._r.profit.innerText.replace(/\s+/g, ' ') : '' });
  ok(`⑨ a phone (390): every number box of the card shows its whole number — none cut with «…» (the profit ${pW})`, !cutU.length && /\+2\.7500/.test(pW) && /−0\.010009 XRP/.test(pW), cutU);
  if (SHOTS) { await sleep(1300); await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, 'pair_card_usd_390.png') }) }
  await ctx.close();
  fs.writeFileSync(SP, S0);
  // ⑩ 💎 p192 (v3.36.95 · the owner: «الكتابة البيضاء خليها فيها العملتين»): the big white profit by «الربح يذهب إلى» like «اليوم» —
  //   نصفان ⇒ both coins in the big number of every skin (it was XRP only) · one coin ⇒ that coin only · ⚙ its details the same
  const BIG = { c: '.sk-big .v', b: '.sk-kpi>div:first-child>b', o: '.ok-pnl .v' };
  const bigOf = sk => pg.evaluate(q => { const el = document.querySelector('.card.pair[data-dir]'), n = el && el.querySelector(q), s = el && el.querySelector('.skin');
    return { v: n ? n.innerText.replace(/\s+/g, ' ').trim() : '', t: s ? s.innerText.replace(/\s+/g, ' ') : '', fit: n ? n.scrollWidth - n.clientWidth : 99 } }, BIG[sk]);
  const setTot = async (pt, m, o) => { await sleep(1200); const J = JSON.parse(S0); J.pair.pt = pt; J.op = null; J.usd_booked = 0; J.total_profit = m; J.profit_other = o;
    fs.writeFileSync(SP, JSON.stringify(J)) };
  await setTot('half', 0.287018, 0.215929);
  for (const [sk, nm] of [['c', 'ج'], ['b', 'ب'], ['o', 'OKX']]) {
    ({ ctx, pg } = await page(br, errs, { skin: sk }));
    const k = await bigOf(sk);
    ok(`⑩ skin ${nm} · نصفان: the big profit holds both coins «${k.v}» · «💎 الربح بالعملتين»`,
       (sk === 'o' ? /^0\.287018 ?XRP 0\.215929 ?LINK$/ : /^0\.287018 ?XRP · 0\.215929 ?LINK$/).test(k.v) && /💎 الربح بالعملتين/.test(k.t) && !/الربح بالعملة الرئيسية/.test(k.t), k);
    if (sk === 'c') {
      await pg.evaluate(() => pairDetails(botOf(document.querySelector('.card.pair[data-dir]').dataset.dir))); await sleep(700);
      const dT = await pg.evaluate(() => ([...document.querySelectorAll('.modal, #modal, .mdl')].pop() || document.body).innerText.replace(/\s+/g, ' '));
      ok('⑩ ⚙ its details: «💎 الربح +0.287018 XRP · +0.215929 LINK»', /💎 الربح \+0\.287018 XRP · \+0\.215929 LINK/.test(dT), dT.slice(0, 400)) }
    await ctx.close() }
  ({ ctx, pg } = await page(br, errs, { skin: 'c', vp: { width: 390, height: 840 } }));
  { const k = await bigOf('c'), ovB = await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    ok(`⑩ a phone (390), skin ج: both coins fit — nothing cut, no sideways scroll (big ${k.fit} · page ${ovB})`, /0\.215929 ?LINK/.test(k.v) && k.fit <= 1 && ovB <= 1, { k, ovB });
    if (SHOTS) { await pg.locator('.card.pair[data-dir]').scrollIntoViewIfNeeded(); await sleep(2500);
      await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, 'pair_skin_c_half_390.png') }) } }
  await ctx.close();
  ({ ctx, pg } = await page(br, errs, { skin: 'o', vp: { width: 390, height: 840 } }));
  { const k = await bigOf('o'), ovO = await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    ok(`⑩ a phone (390), skin OKX: both coins fit — one coin per line (big ${k.fit} · page ${ovO})`, /0\.215929 ?LINK/.test(k.v) && k.fit <= 1 && ovO <= 1, { k, ovO });
    if (SHOTS) { await pg.locator('.card.pair[data-dir]').scrollIntoViewIfNeeded(); await sleep(2500);
      await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, 'pair_skin_o_half_390.png') }) } }
  await ctx.close();
  await setTot('other', 0, 0.8);
  ({ ctx, pg } = await page(br, errs, { skin: 'c' }));
  { const k = await bigOf('c');
    ok(`⑩ the second coin only ⇒ the big profit «${k.v}» in LINK only · «💎 الربح بالعملة الثانية»`, /^0\.8 ?LINK$/.test(k.v) && /💎 الربح بالعملة الثانية/.test(k.t), k) }
  await ctx.close();
  fs.writeFileSync(SP, S0); await sleep(1200);
  ({ ctx, pg } = await page(br, errs, { skin: 'c' }));
  { const k = await bigOf('c');
    ok(`⑩ the main coin ⇒ the big profit «${k.v}» in XRP only · «💎 الربح بالعملة الرئيسية» (as before)`, /^1\.2 ?XRP$/.test(k.v) && /💎 الربح بالعملة الرئيسية/.test(k.t), k) }
  await ctx.close();
  // ⑪ 🗺️ p193 (v3.36.96 · the owner: «قصدي ينحسب بالخريطة»): the two-coin bot in the map — «🔀 اليوم» by «الربح يذهب إلى» (one coin per
  //   line) · «📍 الربح داخل البوت» · no «💵 اليوم» and no dollar line to «📥 الربح المحرر» · its window: the choice, today and the total
  { const J = JSON.parse(S0), td = new Date(), day = td.getFullYear() + '-' + String(td.getMonth() + 1).padStart(2, '0') + '-' + String(td.getDate()).padStart(2, '0');
    J.pair.pt = 'half'; J.op = null; J.usd_booked = 0; J.total_profit = 0.287018; J.profit_other = 0.215929;
    J.daily = Object.assign({}, J.daily || {}, { [day]: 0.0724495 }); J.daily_other = { [day]: 0.215929 };
    await sleep(1200); fs.writeFileSync(SP, JSON.stringify(J)) }
  const flNode = () => pg.evaluate(() => { const n = [...document.querySelectorAll('.fl-b')].find(x => /LINK/.test(x.innerText));
    return n ? { t: n.innerText.replace(/\s+/g, ' '), u: n.dataset.u, fit: n.scrollWidth - n.clientWidth } : null });
  for (const vp of [null, { width: 390, height: 840 }]) {
    ({ ctx, pg } = await page(br, errs, vp ? { vp } : {}));
    await pg.evaluate(() => openFlow());
    await pg.waitForFunction(() => [...document.querySelectorAll('.fl-b')].some(x => /LINK/.test(x.innerText)), null, { timeout: 20000 }).catch(() => {});
    const fn = await flNode(), w = vp ? vp.width : 1280;
    ok(`⑪ 🗺️ the map (${w}): the two-coin node «🔀 اليوم +0.0724495 XRP · +0.215929 LINK» (a coin per line) · «📍 الربح داخل البوت» · no «💵» — nothing cut`,
       fn && /🔀 اليوم/.test(fn.t) && /\+0\.0724495 XRP/.test(fn.t) && /\+0\.215929 LINK/.test(fn.t) && /📍 الربح ?داخل البوت/.test(fn.t) && !/💵/.test(fn.t)
       && fn.u === '0' && fn.fit <= 1, fn);
    if (!vp) {
      const nl = await pg.evaluate(() => ((FL.data || {}).lines || []).filter(l => /^b:/.test(l.from) && l.k === 'usd').map(l => l.id));
      ok('⑪ … no dollar line from it to «📥 الربح المحرر»', nl.length === 0, nl);
      await pg.evaluate(() => { const n = [...document.querySelectorAll('.fl-b')].find(x => /LINK/.test(x.innerText)); if (n) n.click() }); await sleep(800);
      const fw = await pg.evaluate(() => ([...document.querySelectorAll('.modal, #modal, .mdl')].pop() || document.body).innerText.replace(/\s+/g, ' '));
      ok('⑪ … its window: «الربح يذهب إلى نصفان بين العملتين» · today in both coins · «الربح الكلي +0.287018 XRP · +0.215929 LINK» · stays inside the bot · no «💵 ربح اليوم»',
         /الربح يذهب إلى ?نصفان بين العملتين/.test(fw) && /ربح اليوم ?\+0\.0724495 XRP · \+0\.215929 LINK/.test(fw)
         && /الربح الكلي ?\+0\.287018 XRP · \+0\.215929 LINK/.test(fw) && /تبقى داخل البوت/.test(fw) && !/💵 ربح اليوم/.test(fw), fw.slice(0, 700));
      if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, 'pair_map_window.png') });
    } else {
      const ovM = await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      ok(`⑪ … a phone (390): the map page has no sideways scroll (${ovM})`, ovM <= 1, ovM);
      if (SHOTS) { const n = pg.locator('.fl-b', { hasText: 'LINK' }).first(); await n.scrollIntoViewIfNeeded(); await sleep(1500);
        await n.screenshot({ path: path.join(SHOTS, 'pair_map_node_390.png') }) } }
    await ctx.close() }
  fs.writeFileSync(SP, S0); await sleep(1200);
  // ⑫ 🛡️ p194 (v3.36.97 · the owner's notice «🧮 عملة خرجت من دفتر البوتات بلا تنفيذ — SOL» · «صلحه»): the guard page's coin audit row
  //   carries the two-coin bot's second coin («🔀 شبكة عملتين») and its wait reason — at 1280 and a phone (390), nothing cut
  for (const vp of [null, { width: 390, height: 840 }]) {
    ({ ctx, pg } = await page(br, errs, vp ? { vp } : {}));
    const gq = await pg.evaluate(() => {
      showModal('<h2>🛡️ الرقابة — المطابقة مع المنصة</h2><div id="gv_body"></div>');
      GV = { ok: true, scan_ts: Date.now() / 1000, every: 600, wallets: [], qa: { coins: [
        { wid: 'w1', label: 'main', ccy: 'SOL', st: 'ok', q2: 'ok', own: 0.382956, bought: 0.2, ph: 0.182956, inv: 0, cap: 0, fd: 0, ho: 0, acc: 0,
          transit: 0, cash: 1, free: 0.617044, px: 63.5, d: 0, drift: 0, lim: [] },
        { wid: 'w1', label: 'main', ccy: 'LINK', st: 'wait', q2: 'wait', own: 2.5, bought: 0, ph: 2.5, inv: 0, cap: 0, fd: 0, ho: 0, acc: 0,
          transit: 0, cash: 4, free: 1.5, px: 14, d: 0, drift: 0, lim: ['pair'] }] } };
      guardRender();
      const b = document.getElementById('gv_body');
      return { t: b.innerText.replace(/\s+/g, ' '), ov: document.documentElement.scrollWidth - window.innerWidth };
    });
    const w = vp ? vp.width : 1280;
    ok(`⑫ 🛡️ the guard page (${w}): SOL «🪙 عملة البوتات 0.382956 (مشتراة 0.2 · 🔀 شبكة عملتين 0.182956)» · ✅ ثابتة · a LINK round waits with `
       + '«بوت «شبكة عملتين» في منتصف تبديل أو لم يبدأ بعد أو يُحذف» · no sideways scroll',
       /عملة البوتات ?0\.382956 ?\(مشتراة 0\.2 · 🔀 شبكة عملتين 0\.182956\)/.test(gq.t) && /✅ ثابتة/.test(gq.t)
       && /⏳ بوت «شبكة عملتين» في منتصف تبديل أو لم يبدأ بعد أو يُحذف/.test(gq.t) && gq.ov <= 1, gq);
    if (SHOTS && !vp) await pg.screenshot({ path: path.join(SHOTS, 'pair_guard_row.png') });
    if (SHOTS && vp) await pg.screenshot({ path: path.join(SHOTS, 'pair_guard_row_390.png') });
    await ctx.close() }
  // ⑬ 💎 v3.37.2 (the owner 05-12: «خلي الكرت مباشر موجود فيه الثلاث، العملتين والدولار والربح اليومي الي بالاخضر كذلك حسب الربح»):
  //   «الربح يذهب إلى» on the card itself (old card + skins ج · ب · OKX) — ask first, then a request the engine takes from the next sale ·
  //   ⏳ while it waits · the profit keeps every coin it was made in (the destination first) · the green «اليوم» the same · the map node too
  const CF = path.join(DIR, 'pair_link_ui', 'config_LINK-XRP.json'), C0 = fs.readFileSync(CF, 'utf8');
  const chips = sel => pg.evaluate(q => [...document.querySelectorAll(q + ' .ptc')].map(b => ({ t: b.innerText.trim(), on: b.classList.contains('on'), wt: b.classList.contains('wt'),
    dis: b.disabled, k: b.dataset.pt || b.dataset.sk })), sel);
  const dlg13 = () => pg.evaluate(() => ([...document.querySelectorAll('.modal, #modal, .mdl')].pop() || document.body).innerText.replace(/\s+/g, ' '));
  ({ ctx, pg } = await page(br, errs));
  { const c = await chips('.card.pair[data-dir] [data-k="ptrow"]'), md = await pg.evaluate(() => document.querySelector('.card.pair[data-dir]')._r.mode.innerText);
    ok('⑬ the card: four chips «💎 الربح إلى XRP · LINK · نصفان · 💵 الدولار» — XRP lit (the bot\'s choice) · the mode line has no «💎 إلى»',
       c.map(x => x.t).join('|') === 'XRP|LINK|نصفان|💵 الدولار' && c[0].on && c.filter(x => x.on).length === 1 && !c.some(x => x.dis) && !/💎 إلى/.test(md), { c, md }) }
  await pg.click('.card.pair[data-dir] [data-pt="other"]'); await sleep(700);
  { const d = await dlg13(), cf = JSON.parse(fs.readFileSync(CF, 'utf8'));
    ok('⑬ a tap asks first: «💎 الربح يذهب إلى LINK (العملة الثانية)؟» · from the next sale · the earlier profit stays in its coin — nothing written yet',
       /💎 الربح يذهب إلى LINK \(العملة الثانية\)؟/.test(d) && /من البيعة القادمة/.test(d) && /يبقى بعملته/.test(d) && !cf.pt_req, d.slice(0, 500)) }
  await pg.click('#pt_ok'); await sleep(1500);
  { const cf = JSON.parse(fs.readFileSync(CF, 'utf8')), tt = await pg.evaluate(() => document.getElementById('toast').innerText);
    ok('⑬ ✅ ⇒ the config gets the request {pt: other} (and profit_to) · the toast «💎 الربح يذهب إلى LINK (العملة الثانية) من البيعة القادمة»',
       cf.pt_req && cf.pt_req.pt === 'other' && /^pt\d+$/.test(cf.pt_req.id) && cf.profit_to === 'other' && /💎 الربح يذهب إلى LINK \(العملة الثانية\) من البيعة القادمة/.test(tt), { r: cf.pt_req, tt }) }
  await pg.evaluate(() => tick()); await sleep(1600);
  { const c = await chips('.card.pair[data-dir] [data-k="ptrow"]');
    ok('⑬ … the engine has not taken it yet ⇒ «⏳ LINK» waits · XRP still lit', c[1].wt && /^⏳/.test(c[1].t) && c[0].on && !c[1].on, c) }
  await pg.evaluate(() => { const x = document.getElementById('pt_ok'); if (x) x.remove() });
  await pg.click('.card.pair[data-dir] [data-pt="other"]'); await sleep(600);
  { const tt = await pg.evaluate(() => document.getElementById('toast').innerText), open = await pg.evaluate(() => !!document.getElementById('pt_ok'));
    ok('⑬ … LINK again while it waits ⇒ no second ask (the toast says it is the choice already)', !open && /الربح يذهب إلى LINK/.test(tt), { tt, open }) }
  { const o = await pg.evaluate(() => { const b = botOf(document.querySelector('.card.pair[data-dir]').dataset.dir); b.eng_old = true; pairPtAsk(b.dir, 'half');
      const t = ([...document.querySelectorAll('.modal, #modal, .mdl')].pop() || document.body).innerText.replace(/\s+/g, ' '), u = !!document.getElementById('pt_up');
      b.eng_old = false; hideModal(); return { t, u } });
    ok('⑬ an older engine ⇒ «🧬 حدّث محرك البوت أولاً» with the update button — no request', /🧬 حدّث محرك البوت أولاً/.test(o.t) && o.u, o.t.slice(0, 300)) }
  await ctx.close();
  // the engine takes it (pt_done) — and a sale since: 0.05 LINK today on top of the XRP made before the change
  const reqId = JSON.parse(fs.readFileSync(CF, 'utf8')).pt_req.id;
  const plantMix = async (pt, extra) => { await sleep(1200); const J = JSON.parse(S0); J.pair.pt = pt; J.pt_done = reqId; J.op = null; J.usd_booked = 0;
    J.total_profit = 1.2; J.profit_other = 0.05; J.daily = { [day]: 0.4 }; J.daily_other = { [day]: 0.05 }; Object.assign(J, extra || {});
    fs.writeFileSync(SP, JSON.stringify(J)) };
  await plantMix('other');
  ({ ctx, pg } = await page(br, errs));
  { const c = await chips('.card.pair[data-dir] [data-k="ptrow"]');
    const r = await pg.evaluate(() => { const R = document.querySelector('.card.pair[data-dir]')._r; return { p: R.profit.innerText.replace(/\s+/g, ' '),
      lb: R.profit.parentNode.querySelector('.dl').innerText, td: R.today.innerText, tc: R.today.className, rt: R.rates.innerText } });
    ok('⑬ taken ⇒ LINK lit, no ⏳ · the profit «+0.05 LINK» first, «+1.2 XRP» (made before) under it · the label «💎 الربح» (each number with its coin)',
       c[1].on && !c.some(x => x.wt) && /^\+0\.05 LINK \+1\.2 XRP$/.test(r.p) && /^(💎 )?الربح$/.test(r.lb.trim()), { c, r });
    ok('⑬ the green «اليوم» follows: «+0.05 LINK · +0.4 XRP» (green) · the rates in LINK', /^\+0\.05 LINK · \+0\.4 XRP$/.test(r.td) && /dcacoin/.test(r.tc) && /LINK/.test(r.rt) && !/XRP/.test(r.rt), r) }
  await ctx.close();
  for (const [sk, nm] of [['c', 'ج'], ['b', 'ب'], ['o', 'OKX']]) {
    ({ ctx, pg } = await page(br, errs, { skin: sk }));
    const c = await chips('.card.pair[data-dir] .ptrow.sk'), k = await bigOf(sk);
    ok(`⑬ skin ${nm}: the four chips (LINK lit) · the big profit «${k.v}» LINK first then XRP · today «+0.05 LINK · +0.4 XRP»`,
       c.length === 4 && c[1].on && c[1].k === 'pt:other' && (sk === 'o' ? /^0\.05 ?LINK 1\.2 ?XRP$/ : /^0\.05 ?LINK · 1\.2 ?XRP$/).test(k.v) && /\+0\.05 LINK · \+0\.4 XRP/.test(k.t)
       && /💎 الربح بالعملتين/.test(k.t), { c, k });
    if (sk === 'o') {
      await pg.click('.card.pair[data-dir] .ptrow.sk [data-sk="pt:usd"]'); await sleep(700);
      const d = await dlg13();
      await pg.click('#pt_ok'); await sleep(1500);
      const cf = JSON.parse(fs.readFileSync(CF, 'utf8'));
      ok('⑬ skin OKX: «💵 الدولار» asks «💎 الربح يذهب إلى الدولار (USDT)؟» · ✅ ⇒ a new request {pt: usd}', /الربح يذهب إلى الدولار \(USDT\)؟/.test(d) && /دولاراً \(USDT\) حرّاً/.test(d)
         && cf.pt_req && cf.pt_req.pt === 'usd' && cf.pt_req.id !== reqId, { d: d.slice(0, 300), r: cf.pt_req }) }
    if (SHOTS) { await pg.locator('.card.pair[data-dir]').scrollIntoViewIfNeeded(); await sleep(2500);
      await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, `pair_pt_${sk}.png`) }) }
    await ctx.close() }
  // all three: a dollar destination now, with LINK and XRP from before — the big profit and «اليوم» carry the three, the dollar first
  await plantMix('usd', { profit_usd: 0.3, daily_usd: { [day]: 0.1 } });
  fs.writeFileSync(CF, C0);
  for (const vp of [null, { width: 390, height: 840 }]) {
    ({ ctx, pg } = await page(br, errs, vp ? { vp } : {}));
    const r = await pg.evaluate(() => { const el = document.querySelector('.card.pair[data-dir]'), R = el._r, pr = R.ptrow;
      return { p: R.profit.innerText.replace(/\s+/g, ' '), td: R.today.innerText, ov: document.documentElement.scrollWidth - window.innerWidth,
        fit: pr.scrollWidth - pr.clientWidth, cut: [...el.querySelectorAll('.dcacell b')].filter(b => b.offsetParent && b.scrollWidth > b.clientWidth + 1)
          .map(b => `${(b.parentNode.querySelector('.dl') || {}).innerText || '?'}: ${b.scrollWidth} > ${b.clientWidth} · ${getComputedStyle(b).whiteSpace} · ${getComputedStyle(b).overflow}`) } });
    const w = vp ? vp.width : 1280;
    ok(`⑬ three coins (${w}): the profit «+0.3000$» then «+1.2 XRP» and «+0.05 LINK» · today «+0.1000 USDT · +0.4 XRP · +0.05 LINK» · nothing cut, no sideways scroll`,
       /^\+0\.3000\$ \+1\.2 XRP \+0\.05 LINK$/.test(r.p) && /^\+0\.1000 USDT · \+0\.4 XRP · \+0\.05 LINK$/.test(r.td) && r.ov <= 1 && r.fit <= 1 && !r.cut.length, r);
    if (SHOTS && vp) { await pg.locator('.card.pair[data-dir]').scrollIntoViewIfNeeded(); await sleep(1500);
      await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, 'pair_pt_three_390.png') }) }
    await ctx.close() }
  ({ ctx, pg } = await page(br, errs, { skin: 'c', vp: { width: 390, height: 840 } }));
  { const k = await bigOf('c'), ov = await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    ok(`⑬ skin ج on a phone: the three in the big profit «${k.v}» · «💎 الربح بعملاته» · fits (${k.fit} · page ${ov})`,
       /^0\.3000 ?USDT · 1\.2 ?XRP · 0\.05 ?LINK$/.test(k.v) && /💎 الربح بعملاته/.test(k.t) && k.fit <= 1 && ov <= 1, { k, ov }) }
  await ctx.close();
  // the map: LINK destination with XRP from before — «🔀 اليوم» LINK first, then XRP
  await plantMix('other');
  ({ ctx, pg } = await page(br, errs));
  await pg.evaluate(() => openFlow());
  await pg.waitForFunction(() => [...document.querySelectorAll('.fl-b')].some(x => /LINK/.test(x.innerText)), null, { timeout: 20000 }).catch(() => {});
  { const fn = await flNode();
    ok('⑬ 🗺️ the map node: «🔀 اليوم +0.05 LINK» first, «+0.4 XRP» after (made before the change) · «📍 الربح داخل البوت»',
       fn && /🔀 اليوم ?\+0\.05 LINK ?\+0\.4 XRP/.test(fn.t) && /📍 الربح ?داخل البوت/.test(fn.t), fn) }
  await ctx.close();
  // leaving: destructing ⇒ the chips are off
  await plantMix('main', { self_destruct: true });
  ({ ctx, pg } = await page(br, errs));
  { const c = await chips('.card.pair[data-dir] [data-k="ptrow"]');
    ok('⑬ the bot is leaving (💣) ⇒ every chip disabled', c.length === 4 && c.every(x => x.dis), c) }
  await ctx.close();
  fs.writeFileSync(SP, S0); fs.writeFileSync(CF, C0); await sleep(1200);
  // ⑦ the phone
  ({ ctx, pg } = await page(br, errs, { vp: { width: 390, height: 840 } }));
  const ov = await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok('⑦ a phone width (390): the page with the card fits (no sideways scroll)', ov <= 1, ov);
  if (SHOTS) await pg.locator('.card.pair[data-dir]').screenshot({ path: path.join(SHOTS, 'pair_card_390.png') });
  await ctx.close();
  ok('no page error', errs.length === 0, errs.slice(0, 3));
  await br.close();
  const n = res.filter(Boolean).length;
  console.log(`${n === res.length ? '✅' : '❌'} ui_pair_card: ${n}/${res.length}`);
  process.exit(n === res.length ? 0 : 1);
})().catch(e => { console.log('❌ ui_pair_card crashed: ' + e); process.exit(1) });
