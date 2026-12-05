// ↕️ v3.36.99 in a real browser — the extension window. node ui_extend.js URL XRPDIR ADADIR SOLDIR SUIDIR PAIRDIR PAIR2DIR [-q]   (see ui_extend.py)
const { chromium, devices } = require('playwright');
const URL = process.argv[2], XRP = process.argv[3], ADA = process.argv[4], SOL = process.argv[5], SUI = process.argv[6], PAIR = process.argv[7], PAIR2 = process.argv[8], Q = process.argv.includes('-q');
const res = [];
function ok(name, cond, det) {
  res.push(!!cond);
  if (!Q || !cond) console.log((cond ? '✅ ' : '❌ ') + name + (cond ? '' : ' — ' + String(JSON.stringify(det)).slice(0, 900)));
}
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const br = await chromium.launch();
  const errs = [];
  async function open(opt) {
    const ctx = await br.newContext(opt || { viewport: { width: 1280, height: 900 } });
    await ctx.addInitScript(() => { try { localStorage.setItem('dash_stick', 'off'); localStorage.setItem('dash_anim', 'none') } catch (e) {} });
    const pg = await ctx.newPage();
    pg.on('pageerror', e => errs.push(String(e).slice(0, 200)));
    await pg.route('**/*', rt => (/^https?:\/\/127\.0\.0\.1[:/]/.test(rt.request().url()) ? rt.continue() : rt.abort()));
    await pg.routeWebSocket(/.*/, () => {});
    await pg.goto(URL, { waitUntil: 'domcontentloaded' });
    await pg.waitForFunction(() => typeof DATA !== 'undefined' && DATA && DATA.bots && DATA.bots.length, null, { timeout: 30000 });
    await pg.evaluate(() => { const sp = document.getElementById('splash'); if (sp) sp.remove() });
    await pg.waitForTimeout(2500);
    await pg.evaluate(() => { const o = window.api; window.api = async (...a) => { const r = await o(...a); if (a[0] === '/api/control') window.__ctl = r; return r } });
    return { ctx, pg };
  }
  const dirOf = (pg, rel) => pg.evaluate(rel => (DATA.bots.find(b => b.dir === rel || b.dir.endsWith(rel)) || {}).dir, rel);
  const modal = pg => pg.evaluate(() => { const m = document.getElementById('modal'); const h = m.querySelector('.hwb') || m;
    return { first: (h.firstElementChild || {}).tagName, h2: (m.querySelector('h2') || {}).textContent || '', txt: m.textContent,
             prev: (document.getElementById('ext_prev') || {}).textContent || '', go: document.getElementById('ext_go') ? document.getElementById('ext_go').disabled : null,
             btn: [...m.querySelectorAll('button')].map(b => b.textContent) } });
  const setv = (pg, id, v) => pg.evaluate(([id, v]) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })) }, [id, v]);
  let { ctx, pg } = await open();
  const xd = await dirOf(pg, XRP), ad = await dirOf(pg, ADA), sd = await dirOf(pg, SOL), ud = await dirOf(pg, SUI);
  // ① XRP ♾️: ⚙ details ⇒ «↕️ التمديد»
  await pg.evaluate(dir => openDrawer(dir), xd);
  await sleep(500);
  const d1 = await modal(pg);
  ok(`① XRP ♾️ ⚙ details has «↕️ التمديد»`, d1.btn.some(t => /↕️ التمديد/.test(t)), d1.btn);
  await pg.evaluate(() => document.getElementById('gd_ext').click());
  await sleep(1200);
  const w1 = await modal(pg);
  const fr1 = await pg.evaluate(() => EXT.I.free);
  ok(`… its window (rule 14: <h2> first · «${w1.h2}»): the price · the min 1.8 · the free dollars ${fr1} USDT (137.50 in the wallet − the needs of the other bots on it) · a calm hint, the apply button off`,
    w1.first === 'H2' && /تمديد الشبكة للأسفل — XRP-USDT/.test(w1.h2) && /1\.8/.test(w1.txt) && fr1 > 0 && fr1 < 137.5 && w1.txt.includes(`${fr1.toFixed(2)} USDT`)
    && /✅ تطبيق التمديد/.test(w1.btn.join('|')) && /اختر عدد الدرجات/.test(w1.prev) && w1.go === true, w1);
  await pg.evaluate(() => [...document.querySelectorAll('#modal button')].find(b => /−10 درجات/.test(b.textContent)).click());
  await sleep(300);
  const v10 = await pg.evaluate(() => document.getElementById('ext_min').value);
  const w2 = await modal(pg);
  ok(`… «−10 درجات» ⇒ ${v10} (1.8 ÷ 1.006¹⁰) · the preview: «${w2.prev.slice(0, 160)}»`,
    Math.abs(+v10 - 1.8 / Math.pow(1.006, 10)) < 1e-4 && /10 درجة جديدة/.test(w2.prev) && /250\.00 USDT/.test(w2.prev) && w2.prev.includes(`الدولار الحر يكفي نحو ${Math.floor(fr1 / 25)} درجة`) && w2.go === false, w2.prev);
  await setv(pg, 'ext_min', '1.9');
  const w3 = await modal(pg);
  ok(`… a higher min (1.9) ⇒ «${w3.prev.slice(0, 90)}» · the apply button off`, /للأسفل فقط/.test(w3.prev) && w3.go === true, w3);
  await setv(pg, 'ext_min', 'x');
  const w3b = await modal(pg);
  ok(`… not a number ⇒ the apply button off`, /اكتب سعراً صحيحاً/.test(w3b.prev) && w3b.go === true, w3b.prev);
  await setv(pg, 'ext_min', '1.7');
  await pg.evaluate(() => document.getElementById('ext_go').click());
  await sleep(1500);
  const t1 = await pg.evaluate(() => ((window.__ctl || {}).msg || ''));
  const open1 = await pg.evaluate(() => document.getElementById('modal').classList.contains('show') || getComputedStyle(document.getElementById('mbg') || document.body).display !== 'none');
  ok(`… «✅ تطبيق التمديد»: «${t1.slice(0, 120)}»`, /تم التمديد/.test(t1) && /أدنى سعر 1\.7 \(كان 1\.8\)/.test(t1), t1);
  // ② ADA 🎚️: both bounds
  await pg.evaluate(dir => openDrawer(dir), ad);
  await sleep(500);
  await pg.evaluate(() => document.getElementById('gd_ext').click());
  await sleep(1200);
  const r1 = await modal(pg);
  ok(`② ADA 🎚️: «${r1.h2}» · both bounds 0.6 ↔ 0.9 · the free ADA (50) for the new sell levels`,
    r1.first === 'H2' && /توسيع المدى — ADA-USDT/.test(r1.h2) && /0\.6 ↔ 0\.9/.test(r1.txt) && /ADA الحر في المحفظة/.test(r1.txt) && /50\.0000 ADA/.test(r1.txt), r1.txt.slice(0, 600));
  await setv(pg, 'ext_lo', '0.55');
  await setv(pg, 'ext_up', '1.0');
  const r2 = await modal(pg);
  ok(`… 0.55 ↔ 1.0 ⇒ «${r2.prev.slice(0, 220)}»`, /درجة جديدة تحت الحد الحالي/.test(r2.prev) && /درجة بيع جديدة فوق الحد الأعلى/.test(r2.prev)
    && /ADA الحرة/.test(r2.prev) && r2.go === false, r2.prev);
  await setv(pg, 'ext_up', '0.85');
  const r3 = await modal(pg);
  ok(`… a lower upper bound (0.85) ⇒ refused in the preview · the apply button off`, /يوسّع المدى فقط/.test(r3.prev) && r3.go === true, r3.prev);
  await setv(pg, 'ext_up', '1.0');
  await pg.evaluate(() => document.getElementById('ext_go').click());
  await sleep(1500);
  const t2 = await pg.evaluate(() => ((window.__ctl || {}).msg || ''));
  ok(`… applied: «${t2.slice(0, 140)}»`, /تم التمديد/.test(t2) && /الحد الأدنى 0\.55/.test(t2) && /الحد الأعلى 1 /.test(t2), t2);
  // ③ SOL ➕ the button and «بلا حد» · 🪜 SUI no button
  await pg.evaluate(dir => openDrawer(dir), sd);
  await sleep(500);
  await pg.evaluate(() => document.getElementById('gd_ext').click());
  await sleep(1200);
  await pg.evaluate(() => [...document.querySelectorAll('#modal button')].find(b => /بلا حد/.test(b.textContent)).click());
  const s1 = await modal(pg);
  ok(`③ SOL ➕: «${s1.h2}» · «بلا حد» ⇒ «${s1.prev.slice(0, 80)}»`, /تمديد الشبكة للأسفل — SOL-USDT/.test(s1.h2) && /بلا حد — يكمل الشراء/.test(s1.prev) && s1.go === false, s1);
  await pg.evaluate(() => hideModal());
  await pg.evaluate(dir => openDrawer(dir), ud);
  await sleep(500);
  const u1 = await pg.evaluate(() => !!document.getElementById('gd_ext'));
  const u2 = await pg.evaluate(dir => api('/api/control', { dir, action: 'extend', value: { min: '1' } }), ud);
  ok(`… 🪜 SUI: no «↕️ التمديد» (later) · the server refuses it too («${(u2 || {}).msg}»)`, !u1 && u2 && !u2.ok && /غير متاح/.test(u2.msg), { u1, u2 });
  await pg.evaluate(() => hideModal());
  // ④ 🔀 SOL-XRP: levels below and above
  const pd = await dirOf(pg, PAIR);
  await pg.evaluate(dir => openDrawer(dir), pd);
  await sleep(500);
  const pd1 = await modal(pg);
  ok(`④ 🔀 SOL-XRP ⚙ details has «↕️ التمديد»`, pd1.btn.some(t => /↕️ التمديد/.test(t)), pd1.btn);
  await pg.evaluate(() => document.getElementById('gd_ext').click());
  await sleep(1200);
  const p1 = await modal(pg);
  const PI = await pg.evaluate(() => EXT.I);
  ok(`… its window (<h2> first · «${p1.h2}»): the ratio · levels 3 · 2 · the ladder ends · the free XRP ${PI.free_m} and SOL ${(+PI.free_o).toFixed(6)} (after the bots' needs) · a calm hint`,
    p1.first === 'H2' && /تمديد «شبكة عملتين» — SOL\/XRP/.test(p1.h2) && /3 · 2/.test(p1.txt) && PI.free_m > 0 && PI.free_m < 100 && PI.free_o > 0 && PI.free_o < 1
    && /اختر من الأزرار/.test(p1.prev) && p1.go === true, { p1, PI });
  await pg.evaluate(() => [...document.querySelectorAll('#modal button')].filter(b => b.textContent === '+5')[0].click());
  const p2 = await modal(pg);
  const fitM = Math.floor(PI.free_m / 20 + 1e-9);
  ok(`… +5 below (100 XRP > ${PI.free_m} free) ⇒ «${p2.prev.slice(0, 120)}» · the apply button off`,
    p2.prev.includes(`يكفي ${fitM} مستوى تحت`) && /5<\/b>|5 مستوى شراء/.test(p2.prev + '') && p2.go === true, p2.prev);
  await setv(pg, 'ext_dn', String(fitM));
  await setv(pg, 'ext_upn', '1');
  const p3 = await modal(pg);
  ok(`… ${fitM} below + 1 above ⇒ «${p3.prev.slice(0, 200)}» · the apply button on`,
    /مستوى شراء جديد/.test(p3.prev) && /مستوى بيع جديد/.test(p3.prev) && /✅ الحر في محفظتك يكفي/.test(p3.prev) && p3.go === false, p3.prev);
  await pg.evaluate(() => document.getElementById('ext_go').click());
  await sleep(1500);
  const t3 = await pg.evaluate(() => ((window.__ctl || {}).msg || ''));
  ok(`… applied: «${t3.slice(0, 140)}»`, /تم طلب التمديد/.test(t3) && new RegExp(`${fitM} مستوى تحت`).test(t3) && /1 مستوى فوق/.test(t3), t3);
  await pg.evaluate(dir => extOpen(dir), pd);
  await sleep(1200);
  const p4 = await modal(pg);
  ok(`… reopened before the engine applies it ⇒ «waits for the bot» · no inputs`, /طلب تمديد سابق ينتظر/.test(p4.txt) && !p4.btn.some(t => /تطبيق/.test(t)), p4.txt.slice(0, 300));
  await pg.evaluate(() => hideModal());
  // ⑥ 🧬 an old engine: the card says it, with the button (v3.37.0)
  const od = await dirOf(pg, PAIR2);
  const line = dir => pg.evaluate(dir => { const c = document.querySelector(`.card[data-dir="${dir}"]`), e = c && c.querySelector('[data-k="eng"]');
    return e ? { shown: e.style.display !== 'none', cls: e.className, txt: e.textContent, btn: [...e.querySelectorAll('button')].map(b => b.textContent) } : null }, dir);
  const o1 = await line(od);
  ok(`⑥ SUI-XRP old engine + a waiting request ⇒ a red line on its card: «${(o1 || {}).txt}»`, o1 && o1.shown && /plxred/.test(o1.cls)
    && /طلب التمديد \(2 مستوى تحت · 1 مستوى فوق\) ينتظر/.test(o1.txt) && /أقدم من ميزة التمديد/.test(o1.txt) && o1.btn.join() === '🧬 تحديث محرك البوت', o1);
  const o0 = await line(pd);
  ok(`… SOL-XRP (no engine file to be old · its own request waits) ⇒ only the calm amber line «${(o0 || {}).txt}» · no button`,
    o0 && o0.shown && /plxamb/.test(o0.cls) && /متوقف: يطبّقه حين تشغّله/.test(o0.txt) && !o0.btn.length, o0);
  await pg.evaluate(dir => extOpen(dir), od);
  await sleep(1200);
  const ow = await modal(pg);
  ok(`… its extension window says why (no inputs): «${ow.txt.slice(ow.txt.indexOf('محرك هذا'), ow.txt.indexOf('محرك هذا') + 110)}» · the button`,
    ow.first === 'H2' && /محرك هذا البوت أقدم من ميزة التمديد فلا يطبّق الطلب/.test(ow.txt) && ow.btn.includes('🧬 تحديث محرك البوت')
    && !(await pg.evaluate(() => !!document.getElementById('ext_dn'))), ow);
  await pg.evaluate(() => [...document.querySelectorAll('#modal button')].find(b => b.textContent === '🧬 تحديث محرك البوت').click());
  await sleep(600);
  const oc = await modal(pg);
  ok(`… the button ⇒ a confirm («${oc.h2}» · <h2> first): what it does · memory not touched`, /تحديث محرك البوت/.test(oc.h2) && /SUI-XRP/.test(oc.txt)
    && /نسخة احتياطية/.test(oc.txt) && /لا تُلمس/.test(oc.txt), oc);
  await pg.evaluate(() => { const b = [...document.querySelectorAll('#modal button, .modal button')].find(b => /تأكيد|نعم|موافق/.test(b.textContent)); b.click() });
  await sleep(1500);
  const om = await pg.evaluate(() => ((window.__ctl || {}).msg || ''));
  ok(`… confirmed ⇒ «${om}»`, /تحدّث محرك SUI-XRP/.test(om) && /متوقف/.test(om), om);
  await pg.waitForFunction(dir => { const b = DATA.bots.find(x => x.dir === dir); return b && !b.eng_old }, od, { timeout: 15000 }).catch(() => {});
  await sleep(800);
  const o2 = await line(od);
  ok(`… after the update the line follows: «${(o2 || {}).txt}» (the request waits for the bot to start · no button)`,
    o2 && o2.shown && /plxamb/.test(o2.cls) && /متوقف: يطبّقه حين تشغّله/.test(o2.txt) && !o2.btn.length, o2);
  const xc = await pg.evaluate(dir => { const c = document.querySelector(`.card[data-dir="${dir}"]`);
    const ch = c && [...c.querySelectorAll('.chip')].find(x => /محرك قديم/.test(x.textContent)); if (ch) ch.click(); return ch ? ch.textContent : null }, xd);
  await sleep(600);
  const xm = await modal(pg);
  ok(`… XRP ♾️ old engine: the chip «${xc}» opens the same confirm («${xm.h2}»)`, xc === '🧬 محرك قديم — حدّثه' && /تحديث محرك البوت/.test(xm.h2) && /XRP-USDT/.test(xm.txt), xm);
  await pg.evaluate(() => hideModal());
  ok(`no page error on the computer (${errs.length})`, errs.length === 0, errs);
  await ctx.close();
  // ⑤ the phone
  const e0 = errs.length;
  ({ ctx, pg } = await open({ ...devices['iPhone 13'] }));
  const xd2 = await dirOf(pg, XRP);
  await pg.evaluate(dir => extOpen(dir), xd2);
  await sleep(1200);
  const ph = await pg.evaluate(() => { const m = document.getElementById('modal'), r = m.getBoundingClientRect(), i = document.getElementById('ext_min').getBoundingClientRect();
    return { h2: (m.querySelector('h2') || {}).textContent, w: r.width, iw: innerWidth, il: i.left, ir: i.right, sw: document.documentElement.scrollWidth } });
  ok(`⑤ the phone: the window fits (${Math.round(ph.w)}px of ${ph.iw}) · the input inside it · no sideways scroll`,
    /تمديد الشبكة للأسفل/.test(ph.h2 || '') && ph.w <= ph.iw + 1 && ph.il >= 0 && ph.ir <= ph.iw + 1 && ph.sw <= ph.iw + 1, ph);
  ok(`no page error on the phone (${errs.length - e0})`, errs.length === e0, errs.slice(e0));
  await ctx.close();
  await br.close();
  console.log((res.every(Boolean) ? '✅' : '❌') + ` ui_extend.js: ${res.filter(Boolean).length}/${res.length}`);
  process.exit(res.every(Boolean) ? 0 : 1);
})().catch(e => { console.log('❌ ui_extend.js crashed: ' + String(e && e.stack || e).slice(0, 1500)); process.exit(1) });
