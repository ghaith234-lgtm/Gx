// 🏦🅿️💰⏰ v3.36.82 in a real browser (run through ui_earn.py): ① 🏦 Earn sits right after 💰 محفظتي · ② the Earn window (h2) with
//   today / yesterday / month / in Earn now · one row per coin · XRP green (crumbs sellable) · USDT not · ③ 🧹 ⇒ not green · ④ the notices
//   settings saved · ⑤ the auto-park section: off at first · switched on · a wrong band refused · the floor saved · each coin with the
//   bots' need · ⑥ 💰 محفظتي: the whole wallet in one figure (trading 700 + Earn flexible 2300 + fixed 450 + funding 120 = 3570) with
//   its parts · ⑦ ⚙️ has the 🏦 Earn row and it opens the window · ⑧ «⏰ ذكّرني» in the note editor · the card shows it · ⑨ a phone
//   width · no page error
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const URL = process.argv[2], DIR = process.argv[3], SHOTS = process.argv[4] && process.argv[4] !== '-' ? process.argv[4] : '', Q = process.argv.includes('-q');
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
  const order = await pg.evaluate(() => [...document.querySelectorAll('#navAct button')].map(b => b.id || b.textContent.trim().slice(0, 12)));
  const iW = order.findIndex(x => /محفظتي/.test(x)), iE = order.indexOf('bEarn');
  ok('① the 🏦 Earn button sits right after 💰 محفظتي', iE > 0 && iE === iW + 1, order);
  await pg.click('#bEarn'); await sleep(1000);
  let t = await mtext(pg);
  // 🏦 v3.36.84: the window opens on one tile per wallet — the coins are inside the wallet's page
  const tl = await pg.evaluate(() => [...document.querySelectorAll('#modal .erw')].map(b => ({ w: b.dataset.w, t: b.innerText, ex: (b.querySelector('.exb') || {}).textContent || '' })));
  ok('② the window: h2 · today $0.42 · yesterday $1.25 · this month · in Earn now · one tile for the one wallet (OKX · no key digits) · no coin rows here',
     /🏦 Earn — كل المحافظ/.test(t) && /اليوم[\s\S]*\$0\.42/.test(t) && /أمس[\s\S]*\$1\.25/.test(t) && /هذا الشهر/.test(t) && /في Earn الآن/.test(t)
     && tl.length === 1 && tl[0].w === 'W1' && tl[0].ex.trim() === 'OKX' && !/🔑/.test(tl[0].t) && /\$2750/.test(tl[0].t) && /\+\$0\.42/.test(tl[0].t)
     && !(await pg.$('#modal .earnc .ernr')), { t: t.slice(0, 600), tl });
  await pg.click('#modal .erw'); await sleep(1000);
  t = await mtext(pg);
  const rows = await pg.evaluate(() => [...document.querySelectorAll('.earnc .ernr')].map(r => ({ t: r.innerText, g: r.classList.contains('green') })));
  const rx = rows.find(r => /XRP/.test(r.t)) || {}, ru = rows.find(r => /USDT/.test(r.t)) || {};
  ok('② a tap on the tile opens the wallet: «🏦 Earn — 👛 W1» · back to all wallets · its today $0.42 · one row per coin',
     /🏦 Earn — 👛 W1/.test(t) && /كل المحافظ/.test(t) && /اليوم[\s\S]*\$0\.42/.test(t) && rows.length === 3, { t: t.slice(0, 600), rows });
  ok('② XRP: green «🌾 حصاد 🟢 جاهز للبيع» (12.5 earned ≈ $25) · its real rate 3.10% (not the 1% minimum) · USDT: not green (dollars)',
     rx.g && /حصاد 🟢 جاهز للبيع/.test(rx.t) && !/فتات/.test(rx.t) && /✅ بعته/.test(rx.t) && /3\.10%/.test(rx.t) && !/1\.00%/.test(rx.t) && !ru.g && /4\.50%/.test(ru.t), { rx, ru });
  if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, 'earn_card.png'), fullPage: false });
  await pg.click('.earnc .ernr.green .ernbtn'); await sleep(1200);
  const g2 = await pg.evaluate(() => [...document.querySelectorAll('.earnc .ernr')].filter(r => r.classList.contains('green')).length);
  ok('③ 🧹 ⇒ the count starts again (no green row)', g2 === 0, g2);
  ok('③ … still on the wallet\'s page after 🧹', /🏦 Earn — 👛 W1/.test(await mtext(pg)), '');
  await pg.click('.ernback'); await sleep(1000);
  await pg.fill('#ernMin', '12'); await pg.click('#ernDay'); await pg.click('button[onclick="earnCfgSave()"]'); await sleep(1200);
  const cf = JSON.parse(fs.readFileSync(path.join(DIR, 'monitor_config.json'), 'utf8')).earn || {};
  ok('④ the notices settings saved (end-of-day off · high rate 12%)', cf.apr_min === 12 && cf.day_note === false, cf);
  t = await mtext(pg);
  ok('⑤ the auto-park section: off at first, says what it does (held coins whole + movement need + 20% · +10% back · +30% parked · $10 · $25 · the floor $100)',
     /الركن التلقائي في Earn المرن/.test(t) && /متوقف — اضغط للتشغيل/.test(t) && /يبقى في التداول كله/.test(t) && /حاجة الحركة \+ 20%/.test(t) && /أمرٌ واحد على الأقل/.test(t) && /\$100|100\$/.test(t) && /10\$/.test(t) && !/فتات/.test(t), t.slice(t.indexOf('الركن'), t.indexOf('الركن') + 700));
  await pg.click('.pkon'); await sleep(1300);
  t = await mtext(pg);
  const pk1 = (JSON.parse(fs.readFileSync(path.join(DIR, 'monitor_config.json'), 'utf8')).park || {});
  ok('⑤ switched on from the window', pk1.on === true && /✅ يعمل/.test(t), pk1);
  await pg.fill('#pkKeep', '5'); await pg.click('.pkset button'); await sleep(1000);
  const toastT = await pg.evaluate(() => (document.querySelector('#toast, .toast') || {}).innerText || '');
  const pk2 = (JSON.parse(fs.readFileSync(path.join(DIR, 'monitor_config.json'), 'utf8')).park || {});
  ok('⑤ a wrong band (keep 5 < pull 10) is refused and nothing changes', /حد السحب < الإبقاء < حد الركن/.test(toastT) && pk2.keep === undefined, { toastT, pk2 });
  await pg.fill('#pkFloor', '150'); await pg.click('.pkset button'); await sleep(1300);
  const pk3 = (JSON.parse(fs.readFileSync(path.join(DIR, 'monitor_config.json'), 'utf8')).park || {});
  t = await mtext(pg);
  await pg.click('#modal .erw'); await sleep(1000);
  const prow = await pg.evaluate(() => [...document.querySelectorAll('.pkr')].map(r => r.innerText));
  ok('⑤ the floor saved ($150) · each coin with the bots\' need · free · in Earn · ⏸️ / ↩️ buttons',
     pk3.floor === 150 && prow.length >= 2 && prow.every(x => /حاجة البوتات/.test(x) && /في Earn/.test(x)) && prow.some(x => /أرجع ما في Earn/.test(x)), { pk3, prow });
  const per = await pg.evaluate(() => [...document.querySelectorAll('.pkr .pkper')].map(r => r.innerText));
  ok(`⑤ 🤖 each park row shows each bot's share of the need («${(per[0] || '').slice(0, 60)}») — how the bots share the dollars`, per.length >= 1 && per.every(x => /حصة كل بوت/.test(x)) && per.some(x => /XRP-USDT/.test(x) && /SOL-USDT/.test(x)), per);
  if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, 'earn_park.png'), fullPage: false });
  await pg.evaluate(() => { try { hideModal() } catch (e) {} }); await sleep(300);
  await pg.evaluate(() => openWalletView()); await sleep(1200);
  const wv = await pg.evaluate(() => { const p = document.querySelector('#modal .panel'); return p ? p.innerText : '' });
  ok('⑥ 💰 محفظتي: the whole wallet $3570 (trading 700 + Earn flexible 2300 + fixed 450 + funding 120) with each part',
     /\$3570/.test(wv) && /التداول[\s\S]*\$700/.test(wv) && /Earn المرن[\s\S]*\$2300/.test(wv) && /Earn الثابت والستيكنغ[\s\S]*\$450/.test(wv) && /التمويل[\s\S]*\$120/.test(wv), wv.slice(0, 700));
  if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, 'wallet_total.png'), fullPage: false });
  await pg.evaluate(() => { try { hideModal() } catch (e) {} }); await sleep(300);
  await pg.evaluate(() => openSettings()); await sleep(800);
  const hasRow = await pg.evaluate(() => [...document.querySelectorAll('#modal .sitem, #modal .sgt')].some(b => /Earn/.test(b.innerText)));
  const bar = await pg.evaluate(() => !!document.getElementById('bEarn'));
  ok('⑦ v3.36.86: ⚙️ has no Earn group or row any more (the owner: «earn زيله من الاعدادات») — the 🏦 Earn button in the top bar still opens it', !hasRow && bar, { hasRow, bar });
  await pg.evaluate(() => { try { hideModal() } catch (e) {} }); await sleep(300);
  await pg.evaluate(() => openNotes()); await sleep(700);
  await pg.click('text=➕ ملاحظة جديدة'); await sleep(400);
  const hasRem = await pg.evaluate(() => { const i = document.getElementById('noteRem'); return i ? i.type : '' });
  const when = await pg.evaluate(() => { const d = new Date(Date.now() + 3 * 3600e3), p = x => String(x).padStart(2, '0');
    return d.getFullYear() + '-' + p(d.getMonth() + 1) + '-' + p(d.getDate()) + 'T' + p(d.getHours()) + ':' + p(d.getMinutes()) });
  await pg.fill('#noteTi', 'دفع الفاتورة'); await pg.fill('#noteTx', 'تفاصيل'); await pg.fill('#noteRem', when);
  await pg.click('#noteSv'); await sleep(1200);
  const chip = await pg.evaluate(() => { const n = document.querySelector('#noteList .note .noterem'); return n ? n.innerText : '' });
  const st = JSON.parse(fs.readFileSync(path.join(DIR, 'Holy_Notes.json'), 'utf8')).notes[0] || {};
  ok('⑧ «⏰ ذكّرني» (date and time) in the editor · saved · the card shows «⏰ تذكير»',
     hasRem === 'datetime-local' && /⏰ تذكير/.test(chip) && Math.abs(st.rem - (Date.now() / 1000 + 3 * 3600)) < 120, { hasRem, chip, rem: st.rem });
  await pg.click('#noteList .note button:has-text("تعديل")'); await sleep(500);
  const back = await pg.evaluate(() => (document.getElementById('noteRem') || {}).value || '');
  await pg.click('button:has-text("✕ بلا تذكير")'); await pg.click('#noteSv'); await sleep(1100);
  const st2 = JSON.parse(fs.readFileSync(path.join(DIR, 'Holy_Notes.json'), 'utf8')).notes[0] || {};
  ok('⑧ editing shows the same time · «✕ بلا تذكير» removes it', back === when && !st2.rem, { back, when, rem: st2.rem });
  // 💲 v3.36.86: «ذكّرني عند سعر»
  await pg.click('#noteList .note button:has-text("تعديل")'); await sleep(500);
  const pxF = await pg.evaluate(() => ({ s: !!document.getElementById('notePxS'), p: !!document.getElementById('notePxP'), d: [...((document.getElementById('notePxD') || {}).options || [])].map(o => o.text) }));
  await pg.fill('#notePxS', 'XRP'); await pg.fill('#notePxP', '2.5'); await pg.click('#noteSv'); await sleep(1100);
  const chip2 = await pg.evaluate(() => [...document.querySelectorAll('#noteList .note .noterem')].map(x => x.innerText).join(' | '));
  const st3 = JSON.parse(fs.readFileSync(path.join(DIR, 'Holy_Notes.json'), 'utf8')).notes[0] || {};
  ok(`⑧ «💲 ذكّرني عند سعر» in the editor (coin · «حين يصل إليه» / up / down · price) · saved (XRP 2.5 while XRP is 2 ⇒ up to it) · the card shows «${chip2}»`,
     pxF.s && pxF.p && pxF.d.length === 3 && pxF.d[0] === 'حين يصل إليه' && st3.px && st3.px.sym === 'XRP-USDT' && st3.px.op === '>=' && st3.px.p === 2.5
     && /💲 تذكير بالسعر/.test(chip2) && /XRP-USDT ≥ 2\.5/.test(chip2), { pxF, chip2, px: st3.px });
  // 🔁 v3.36.87: وصل السعر ⇒ يذكّر كل ساعة حتى «🔕 أوقف تذكير السعر»
  { const J = JSON.parse(fs.readFileSync(path.join(DIR, 'Holy_Notes.json'), 'utf8')); J.notes[0].px_done = J.notes[0].px_last = Date.now() / 1000;
    fs.writeFileSync(path.join(DIR, 'Holy_Notes.json'), JSON.stringify(J)) }
  await pg.evaluate(() => openNotes()); await sleep(1100);
  const chip3 = await pg.evaluate(() => [...document.querySelectorAll('#noteList .note .noterem')].map(x => x.innerText).join(' | '));
  await pg.click('#noteList .note button:has-text("🔕 أوقف تذكير السعر")'); await sleep(1100);
  const chip4 = await pg.evaluate(() => [...document.querySelectorAll('#noteList .note .noterem')].map(x => x.innerText).join(' | '));
  const st4 = JSON.parse(fs.readFileSync(path.join(DIR, 'Holy_Notes.json'), 'utf8')).notes[0] || {};
  ok(`⑧ 🔁 reached ⇒ the card says «${chip3}» with «🔕 أوقف تذكير السعر» · pressing it stops it (saved) ⇒ «${chip4}» · no button`,
     /🔁 وصل السعر — يذكّرك كل ساعة/.test(chip3) && /🔕 أوقف تذكير السعر/.test(chip3) && st4.px_off > 0 && /🔕 أُوقف تذكير السعر/.test(chip4)
     && !(await pg.$('#noteList .note button:has-text("🔕 أوقف تذكير السعر")')), { chip3, chip4, off: st4.px_off });
  // 🗺️ v3.36.85: Earn كأنه بوت في الخريطة
  await pg.evaluate(() => { try { hideModal() } catch (e) {} }); await sleep(300);
  await pg.evaluate(() => ctModal()); await sleep(1500);
  const ct = await mtext(pg);
  ok('🪙 the coin trading window lists Earn like a bot: «XRP · 🏦 Earn · 👛 W1» (yesterday +0.6 XRP added at the day\'s end) · USDT too', /XRP · 🏦 Earn · 👛 W1/.test(ct) && /USDT · 🏦 Earn · 👛 W1/.test(ct), ct.slice(0, 600));
  await pg.evaluate(() => { try { hideModal() } catch (e) {} }); await sleep(300);
  await pg.evaluate(() => openFlow()); await sleep(2500);
  const fe = await pg.evaluate(() => { const n = document.querySelector('#flBody .fl-e'); return n ? n.innerText : '' });
  if (SHOTS) { const el = await pg.$('#flBody .fl-lane'); if (el) await el.screenshot({ path: path.join(SHOTS, 'map_earn.png') }) }
  const feBox = await pg.evaluate(() => { const n = document.querySelector('#flBody .fl-e'); if (!n) return null; const r = n.getBoundingClientRect();
    return { h: Math.round(r.height), over: [...n.querySelectorAll('*')].some(x => { const q = x.getBoundingClientRect(); return q.width && (q.left < r.left - 1 || q.right > r.right + 1) }) } });
  ok(`🗺️ v3.36.86: the map's «🏦 Earn» node is small and simple — today in $ (+0.42) · added to coin trading in $ (≈ 1.25) · in Earn — no list of coins, nothing spills out (${feBox && feBox.h} px)`,
     /🏦 Earn/.test(fe) && /\+\$?0\.42/.test(fe) && /أُضيف للتداول/.test(fe) && /1\.25/.test(fe) && !/XRP/.test(fe) && !/USDT/.test(fe)
     && feBox && !feBox.over && feBox.h < 150, { fe, feBox });
  await pg.click('#flBody .fl-e'); await sleep(1200);
  ok('🗺️ … a tap on it opens that wallet\'s Earn page', /🏦 Earn — 👛 W1/.test(await mtext(pg)), '');
  await pg.evaluate(() => { try { hideModal(); closeFlow() } catch (e) {} }); await sleep(400);
  // 🔌 v3.36.83: المنصة — شارة OKX بصفوف Earn وبمحفظتي · 🔗 الارتباط يختار منصة المحفظة الجديدة
  await pg.evaluate(() => { try { hideModal() } catch (e) {} }); await sleep(300);
  await pg.evaluate(() => openEarnW('W1')); await sleep(1000);
  const eb = await pg.evaluate(() => [...document.querySelectorAll('.earnc .ernr')].map(r => (r.querySelector('.exb') || {}).textContent || ''));
  await pg.evaluate(() => openWalletView()); await sleep(900);
  const wb = await pg.evaluate(() => { const x = document.querySelector('#modal .panel .exb'); return x ? x.textContent.trim() : '' });
  ok('🔌 every Earn row and the wallet show their exchange (OKX)', eb.length >= 2 && eb.every(t => t.trim() === 'OKX') && wb === 'OKX', { eb, wb });
  await pg.evaluate(() => { try { hideModal() } catch (e) {} }); await sleep(300);
  await pg.evaluate(() => openWallets()); await sleep(1200);
  const sel = await pg.evaluate(() => { const s = document.getElementById('nw_ex'); return s ? { v: s.value, o: [...s.options].map(o => o.value), pass: (document.getElementById('nw_pass').closest('.fld') || {}).style.display } : null });
  const lst = await pg.evaluate(() => [...document.querySelectorAll('#wlist .wline')].map(l => (l.querySelector('.exb') || {}).textContent || ''));
  ok('🔌 🔗 الارتباط: adding a wallet chooses its exchange (OKX listed · OKX keeps its passphrase field) · each saved wallet shows its exchange',
     sel && sel.v === 'okx' && sel.o.includes('okx') && sel.pass !== 'none' && lst.length >= 1 && lst.every(t => t.trim() === 'OKX'), { sel, lst });
  await pg.evaluate(() => { try { closePage && closePage() } catch (e) {} });
  const ph = await ctx.newPage(); ph.on('pageerror', e => errs.push(String(e)));
  await ph.setViewportSize({ width: 390, height: 840 });
  await ph.route('**/*', rt => (/^https?:\/\/127\.0\.0\.1[:/]/.test(rt.request().url()) ? rt.continue() : rt.abort()));
  await ph.routeWebSocket(/.*/, () => {});
  await open(ph);
  await ph.evaluate(() => openEarn()); await sleep(1200);
  const ov = await ph.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  await ph.evaluate(() => openEarnW('W1')); await sleep(1000);
  const ov1 = await ph.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  await ph.evaluate(() => openWalletView()); await sleep(1000);
  const ov2 = await ph.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok('⑨ a phone width (390): the Earn window (tiles and a wallet\'s page) and 💰 محفظتي fit (no sideways scroll)', ov <= 1 && ov1 <= 1 && ov2 <= 1, { ov, ov1, ov2 });
  if (SHOTS) { await ph.evaluate(() => openEarn()); await sleep(1000); await ph.screenshot({ path: path.join(SHOTS, 'earn_390.png') }) }
  ok('no page error', errs.length === 0, errs.slice(0, 3));
  await br.close();
  const n = res.filter(Boolean).length;
  console.log(`${n === res.length ? '✅' : '❌'} ui_earn: ${n}/${res.length}`);
  process.exit(n === res.length ? 0 : 1);
})().catch(e => { console.log('❌ ui_earn crashed: ' + e); process.exit(1) });
