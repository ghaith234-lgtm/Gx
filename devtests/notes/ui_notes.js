// 📝🏦 v3.36.81 in a real browser (run through ui_notes.py): ① the 📝 button between 🛡️ الرقابة and 🗄️ الأرشيف · ② the window (h2) ·
//   ③ a new note with a title, lines of text and a picture chosen from a file (made smaller in the page) · ④ edit the text, remove the
//   picture, add another · ⑤ pin · search · ⑥ delete (asks first) · ⑦ a phone width · ⑧ 💰 محفظتي: Earn flexible · fixed/staking · Funding
//   apart with the earnings · no page error
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const URL = process.argv[2], DIR = process.argv[3], SHOTS = process.argv[4] && process.argv[4] !== '-' ? process.argv[4] : '', Q = process.argv.includes('-q');
const res = [];
function ok(name, cond, det) { res.push(!!cond); if (!Q || !cond) console.log((cond ? '✅ ' : '❌ ') + name + (cond ? '' : ' — ' + String(JSON.stringify(det)).slice(0, 900))); }
const sleep = ms => new Promise(r => setTimeout(r, ms));
function crc32(b) { let c, t = []; for (let n = 0; n < 256; n++) { c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0 }
  let x = 0xffffffff; for (const v of b) x = t[(x ^ v) & 0xff] ^ (x >>> 8); return (x ^ 0xffffffff) >>> 0 }
function png(w, h, rgb) {            // a real picture (so the page can draw and shrink it)
  const row = Buffer.alloc(1 + w * 3); for (let i = 0; i < w; i++) { row[1 + i * 3] = rgb[0]; row[2 + i * 3] = rgb[1]; row[3 + i * 3] = rgb[2] }
  const raw = Buffer.concat(Array(h).fill(row));
  const ch = (t, d) => { const l = Buffer.alloc(4); l.writeUInt32BE(d.length); const td = Buffer.concat([Buffer.from(t), d]); const c = Buffer.alloc(4); c.writeUInt32BE(crc32(td)); return Buffer.concat([l, td, c]) };
  const ih = Buffer.alloc(13); ih.writeUInt32BE(w, 0); ih.writeUInt32BE(h, 4); ih[8] = 8; ih[9] = 2;
  return Buffer.concat([Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]), ch('IHDR', ih), ch('IDAT', zlib.deflateSync(raw)), ch('IEND', Buffer.alloc(0))]) }
async function open(pg) {
  await pg.goto(URL, { waitUntil: 'domcontentloaded' });
  await pg.waitForFunction(() => typeof DATA !== 'undefined' && DATA && typeof openNotes === 'function', null, { timeout: 30000 });
  await pg.evaluate(() => { const sp = document.getElementById('splash'); if (sp) sp.remove() });
  await sleep(500);
}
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
  const iN = order.indexOf('bNotes'), iG = order.indexOf('bGuard'), iA = order.indexOf('bArch');
  ok('① the 📝 الملاحظات button sits between 🛡️ الرقابة and 🗄️ الأرشيف', iN > 0 && iN === iG + 1 && iA === iN + 1, order);
  await pg.click('#bNotes'); await sleep(600);
  const h2 = await pg.evaluate(() => { const h = document.querySelector('#modal h2, .modal h2'); return h ? h.innerText : '' });
  const empty = await pg.evaluate(() => (document.getElementById('noteList') || {}).innerText || '');
  ok('② the window opens (h2 «📝 الملاحظات») · empty at first, it says so', /الملاحظات/.test(h2) && /لا توجد ملاحظات بعد/.test(empty), { h2, empty });
  const P1 = path.join(DIR, '_p1.png'), P2 = path.join(DIR, '_p2.png');
  fs.writeFileSync(P1, png(2400, 1200, [200, 40, 40])); fs.writeFileSync(P2, png(40, 40, [20, 160, 60]));
  await pg.click('text=➕ ملاحظة جديدة'); await sleep(400);
  await pg.fill('#noteTi', 'تذكير الشراء');
  await pg.fill('#noteTx', 'السطر الأول\nالسطر الثاني <b>ليس وسماً</b>');
  await pg.setInputFiles('#noteIn', P1); await sleep(1500);
  const pre = await pg.evaluate(() => (_NED && _NED.add || []).map(u => u.length));
  await pg.click('#noteSv'); await sleep(1200);
  const card = await pg.evaluate(() => { const n = document.querySelector('#noteList .note'); return n ? { t: n.querySelector('.notet').innerText, x: n.querySelector('.notex').innerText,
    html: n.querySelector('.notex').innerHTML, im: [...n.querySelectorAll('.noteims img')].map(i => ({ src: i.getAttribute('src'), w: i.naturalWidth })) } : null });
  const files = fs.existsSync(path.join(DIR, 'notes_img')) ? fs.readdirSync(path.join(DIR, 'notes_img')) : [];
  const stored = JSON.parse(fs.readFileSync(path.join(DIR, 'Holy_Notes.json'), 'utf8'));
  ok('③ saved: the title · the lines of text as typed (a tag stays text) · the picture shown from the notes folder',
     card && card.t === 'تذكير الشراء' && card.x.includes('السطر الأول\nالسطر الثاني <b>ليس وسماً</b>') && !/<b>/.test(card.html.replace(/&lt;b&gt;/g, ''))
     && card.im.length === 1 && /^\/note_img\/[0-9a-f]{20}\.jpg$/.test(card.im[0].src) && card.im[0].w > 0 && files.length === 1, { card, files });
  const sz = fs.statSync(path.join(DIR, 'notes_img', files[0])).size;
  ok('③ the big picture (2400×1200) was made smaller in the page before it was sent (≤ 1600 px · JPEG)', card && card.im[0].w <= 1600 && sz < fs.statSync(P1).size + 1, { w: card && card.im[0].w, sz, pre });
  if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, 'notes_list.png') });
  await pg.click('#noteList .note button:has-text("تعديل")'); await sleep(500);
  const edIms = await pg.locator('#noteIms .noteim').count();
  await pg.fill('#noteTx', 'نص بعد التعديل');
  await pg.click('#noteIms .noteim button'); await sleep(200);
  await pg.setInputFiles('#noteIn', P2); await sleep(1000);
  await pg.click('#noteSv'); await sleep(1200);
  const card2 = await pg.evaluate(() => { const n = document.querySelector('#noteList .note'); return n ? { x: n.querySelector('.notex').innerText, im: [...n.querySelectorAll('.noteims img')].map(i => i.getAttribute('src')) } : null });
  const files2 = fs.readdirSync(path.join(DIR, 'notes_img'));
  ok('④ edited: the editor showed its picture · the text changed · the old picture removed (its file too) · a new one added',
     edIms === 1 && card2 && card2.x === 'نص بعد التعديل' && card2.im.length === 1 && card2.im[0] !== card.im[0].src && files2.length === 1 && !files2.includes(files[0]), { edIms, card2, files2 });
  await pg.click('text=➕ ملاحظة جديدة'); await sleep(300);
  await pg.fill('#noteTi', 'ملاحظة ثانية'); await pg.fill('#noteTx', 'عن بوت XRP'); await pg.click('#noteSv'); await sleep(1000);
  const firstT = await pg.evaluate(() => document.querySelector('#noteList .note .notet').innerText);
  await pg.click('#noteList .note:has-text("تذكير الشراء") button:has-text("تثبيت")'); await sleep(900);
  const pinT = await pg.evaluate(() => document.querySelector('#noteList .note .notet').innerText);
  await pg.fill('#noteQ', 'XRP'); await sleep(300);
  const found = await pg.evaluate(() => [...document.querySelectorAll('#noteList .note .notet')].map(x => x.innerText));
  await pg.fill('#noteQ', ''); await sleep(200);
  ok('⑤ the newest on top · 📌 pinned goes above it · the search finds by the text', /ملاحظة ثانية/.test(firstT) && /📌/.test(pinT) && /تذكير الشراء/.test(pinT)
     && found.length === 1 && /ملاحظة ثانية/.test(found[0]), { firstT, pinT, found });
  await pg.click('#noteList .note:has-text("ملاحظة ثانية") button:has-text("حذف")'); await sleep(400);
  const ask = await pg.evaluate(() => { const h = document.querySelector('#modal h2, .modal h2'); return h ? h.innerText : '' });
  await pg.click('button:has-text("🗑 احذف")'); await sleep(900);
  const left = await pg.evaluate(() => [...document.querySelectorAll('#noteList .note .notet')].map(x => x.innerText));
  ok('⑥ delete asks first, then only that note goes', /حذف الملاحظة/.test(ask) && left.length === 1 && /تذكير الشراء/.test(left[0]), { ask, left });
  // ⑧ the wallet: Earn and Funding apart
  await pg.evaluate(() => { try { hideModal() } catch (e) {} }); await sleep(300);
  await pg.evaluate(() => openWalletView()); await sleep(1200);
  const wv = await pg.evaluate(() => { const m = document.querySelector('#modal') || document.body; return m.innerText });
  ok('⑧ 💰 محفظتي: Earn flexible (XRP 1000 · +12.5 earned · 3.1%) · Earn fixed/staking (SOL 3 · 6.8%) · Funding (DOT 30) — each apart, marked display only',
     /Earn المرن/.test(wv) && /Earn الثابت والستيكنغ/.test(wv) && /حساب التمويل/.test(wv) && /\+12\.5/.test(wv) && /3\.1%/.test(wv) && /6\.8%/.test(wv)
     && /للعرض فقط/.test(wv) && /\$2000/.test(wv) && /\$450/.test(wv) && /\$120/.test(wv), wv.slice(0, 1200));
  if (SHOTS) await pg.screenshot({ path: path.join(SHOTS, 'wallet_earn.png') });
  // ⑦ a phone
  const ph = await ctx.newPage(); ph.on('pageerror', e => errs.push(String(e)));
  await ph.setViewportSize({ width: 390, height: 840 });
  await ph.route('**/*', rt => (/^https?:\/\/127\.0\.0\.1[:/]/.test(rt.request().url()) ? rt.continue() : rt.abort()));
  await ph.routeWebSocket(/.*/, () => {});
  await open(ph);
  await ph.evaluate(() => openNotes()); await sleep(1000);
  const ov = await ph.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  await ph.evaluate(() => noteEdit(_NOTES[0].id)); await sleep(700);
  const ov2 = await ph.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok('⑦ a phone width (390): the list and the editor fit (no sideways scroll)', ov <= 1 && ov2 <= 1, { ov, ov2 });
  if (SHOTS) await ph.screenshot({ path: path.join(SHOTS, 'notes_edit_390.png') });
  ok('no page error', errs.length === 0, errs.slice(0, 3));
  await br.close();
  const n = res.filter(Boolean).length;
  console.log(`${n === res.length ? '✅' : '❌'} ui_notes: ${n}/${res.length}`);
  process.exit(n === res.length ? 0 : 1);
})().catch(e => { console.log('❌ ui_notes crashed: ' + e); process.exit(1) });
