// 🔔 v3.36.85 the notices window (run through ui_feed.py) — the page is fed a scripted list instead of the server's:
//   ① first load fills the window quietly · ② a new line (a bigger number) comes on top, with its toast
//   ③ THE OWNER'S SCREENSHOT: a bot deleted ⇒ its lines leave and 15 older lines of other bots enter (old numbers, the highest number
//      unchanged) ⇒ nothing added, the new line stays on top · ④ a new line after that is added · ⑤ a line hidden earlier shows now with a
//      number the page was told ⇒ not added · ⑥ a new run of the dashboard (another run mark): its new lines are new, its first-read lines
//      are not · ⑦ an older server (lines without numbers) still works as before · no page error
const { chromium } = require('playwright');
const URL = process.argv[2], Q = process.argv.includes('-q');
const res = [];
function ok(name, cond, det) { res.push(!!cond); if (!Q || !cond) console.log((cond ? '✅ ' : '❌ ') + name + (cond ? '' : ' — ' + String(JSON.stringify(det)).slice(0, 900))); }
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const br = await chromium.launch();
  const errs = [];
  const ctx = await br.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(() => { try { localStorage.setItem('dash_stick', 'off'); localStorage.setItem('dash_anim', 'none') } catch (e) {} });
  const pg = await ctx.newPage();
  pg.on('pageerror', e => errs.push(String(e)));
  await pg.route('**/*', rt => (/^https?:\/\/127\.0\.0\.1[:/]/.test(rt.request().url()) ? rt.continue() : rt.abort()));
  await pg.routeWebSocket(/.*/, () => {});
  await pg.goto(URL, { waitUntil: 'domcontentloaded' });
  await pg.waitForFunction(() => typeof DATA !== 'undefined' && DATA && typeof pollNotif === 'function', null, { timeout: 30000 });
  await pg.evaluate(() => { const sp = document.getElementById('splash'); if (sp) sp.remove() });
  await sleep(800);
  // the scripted server: window.__F is what /api/feed returns · the real api for everything else
  await pg.evaluate(() => {
    const real = api;
    window.__F = [];
    api = async (p, b, q) => (p === '/api/feed' ? JSON.parse(JSON.stringify(window.__F)) : real(p, b, q));
    window.__T = []; const rt = toast; toast = (m, g) => { window.__T.push(String(m)); try { rt(m, g) } catch (e) {} };
    NOTIFS = []; NSEEN = new Set(); npReady = false; NBOOT = null; NMAXN = 0;
  });
  const L = (base, t, msg, n, m, b) => ({ sym: base + '-USDT', base, time: t, msg, n, m, b, dir: 'x_' + base.toLowerCase() });
  const sui = [...Array(25)].map((_, i) => L('SUI', `2026-11-2${2 - Math.floor(i / 12)} ${String(23 - (i % 12)).padStart(2, '0')}:10:00`, `⚡ البوت الدوري انطلق — 🧩 كل أمر على حدة #${i}`, 0, 0, 'B1'));
  const xrp = [...Array(25)].map((_, i) => L('XRP', `2026-11-2${2 - Math.floor(i / 12)} ${String(23 - (i % 12)).padStart(2, '0')}:05:00`, `⏸️ الأمر الدوري متوقف — الموعد القادم #${i}`, 0, 0, 'B1'));
  const xlm = [...Array(25)].map((_, i) => L('XLM', `2026-11-29 08:${String(59 - i).padStart(2, '0')}:00`, `🟢 [شراء] XLM #${i}`, 0, 0, 'B1'));
  const win = arr => arr.slice().sort((a, b) => (a.time < b.time ? 1 : -1)).slice(0, 60);
  const step = async (feed) => pg.evaluate(async f => { window.__F = f; window.__T = []; await pollNotif(); return { n: NOTIFS.length, top: NOTIFS.slice(0, 3).map(x => x.msg), max: NMAXN, boot: NBOOT, toasts: window.__T.slice() } }, feed);

  // ①
  const all1 = win(xlm.concat(sui, xrp));
  const s1 = await step(all1);
  ok(`① first load: the window fills quietly with the newest 20 (no toast) · starting point ${s1.max}`, s1.n === 20 && s1.toasts.length === 0 && s1.top[0].includes('XLM #0') && s1.boot === 'B1', s1);
  // ②
  const fresh = L('XLM', '2026-11-29 09:00:00', '💹 عاد المسار — الشبكة (فترة #16) انتهت: 7 بيعات رابحة', 1, 1, 'B1');
  const s2 = await step(win([fresh].concat(xlm, sui, xrp)).map(e => Object.assign(e, { m: 1 })));
  ok('② a new line (number 1) comes on top with its toast', s2.top[0].includes('عاد المسار') && s2.toasts.length === 1 && s2.max === 1, s2);
  // ③ the screenshot
  const after = win(sui.concat(xrp)).map(e => Object.assign({}, e, { m: 1 }));
  const entering = after.filter(e => !all1.some(x => x.msg === e.msg)).length;
  const s3 = await step(after);
  ok(`③ THE SCREENSHOT: the bot deleted ⇒ ${entering} older lines of the other bots enter the list — none is added, no toast · the new line stays on top`,
     entering === 15 && s3.n === 20 && s3.toasts.length === 0 && s3.top[0].includes('عاد المسار') && !s3.top.some(m => /#2[0-4]/.test(m)), s3);
  // ④
  const buy = L('SUI', '2026-11-29 09:05:00', '🟢 [شراء دوري] 12 SUI', 2, 2, 'B1');
  const s4 = await step(win([buy].concat(sui, xrp)).map(e => Object.assign({}, e, { m: 2 })));
  ok('④ a really new line after that (number 2) is added on top', s4.top[0].includes('شراء دوري') && s4.toasts.length === 1, s4);
  // ⑤ hidden earlier (number 3 given while hidden — the page was told 4 since)
  const s5a = await step(win([buy].concat(sui, xrp)).map(e => Object.assign({}, e, { m: 4 })));
  const hidden = L('SUI', '2026-11-29 09:06:00', '⏭️ تخطّى الشراء — الرصيد لا يكفي', 3, 4, 'B1');
  const s5 = await step(win([hidden, buy].concat(sui, xrp)).map(e => Object.assign({}, e, { m: 4 })));
  ok('⑤ a line that was hidden and shows now (its number given while hidden) is not added', s5a.max === 4 && s5.toasts.length === 0 && !s5.top.some(m => m.includes('تخطّى')), s5);
  // ⑥ a new run
  const run2 = win([L('SUI', '2026-11-29 10:00:00', '🟢 [شراء دوري] بعد التشغيل', 1, 1, 'B2'), Object.assign({}, buy, { n: 0, m: 1, b: 'B2' })]
    .concat(sui.map(e => Object.assign({}, e, { m: 1, b: 'B2' })), xrp.map(e => Object.assign({}, e, { m: 1, b: 'B2' }))));
  const s6 = await step(run2);
  ok('⑥ a new run of the dashboard (another mark): its new line (1) is new — the lines of its first read (0) are not', s6.boot === 'B2' && s6.toasts.length === 1 && s6.top[0].includes('بعد التشغيل') && s6.max === 1, s6);
  // ⑦ an older server
  const s7 = await step([{ sym: 'ADA-USDT', base: 'ADA', time: '2026-11-29 11:00:00', msg: '🟢 [شراء] ADA' }].concat(run2.map(e => { const x = Object.assign({}, e); delete x.n; delete x.m; delete x.b; return x })));
  ok('⑦ lines without numbers (an older server) still work as before: the unseen one is added', s7.top[0].includes('ADA') && s7.toasts.length === 1, s7);
  await pg.evaluate(() => toggleNotif()); await sleep(500);
  const shown = await pg.evaluate(() => [...document.querySelectorAll('#npBody .nitem')].length);
  ok(`⑦ the window shows them (${shown})`, shown === 20, shown);
  ok('no page error', errs.length === 0, errs.slice(0, 3));
  await br.close();
  const n = res.filter(Boolean).length;
  console.log(`${n === res.length ? '✅' : '❌'} ui_feed: ${n}/${res.length}`);
  process.exit(n === res.length ? 0 : 1);
})().catch(e => { console.log('❌ ui_feed crashed: ' + e); process.exit(1) });
