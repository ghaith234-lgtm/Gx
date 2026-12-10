// 🌐 v3.38.0 in a real browser (through ui_i18n.py — every card kind, English): the page is English and left-to-right · every window ·
//   the phone · the untranslated texts (window.I18N_MISS) counted against a ceiling · no page error
const { chromium, devices } = require('playwright');
const fs = require('fs');
const URL = process.argv[2], Q = process.argv.includes('-q');
const arg = k => { const a = process.argv.find(x => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : null };
const DUMP = arg('dump'), SHOTS = arg('shots'), MAX = +(arg('max') || 12);
const res = [];
function ok(name, cond, det) {
  res.push(!!cond);
  if (!Q || !cond) console.log((cond ? '✅ ' : '❌ ') + name + (cond ? '' : ' — ' + String(JSON.stringify(det)).slice(0, 1500)));
}
const FULL = [
  ['settings', 'openSettings()'], ['archive', 'openArchive()'], ['losses', 'openLosses()'], ['guard', 'openGuard()'],
  ['android', 'openAppPanel()'], ['windows', 'openWinPanel()'], ['indicators', 'openInd()'], ['forecast', 'openFc()'],
  ['ticker', 'openTicker()'], ['news', 'openNews()'], ['early', "openNews('early')"], ['daylog', 'openDayLog()'], ['guide', 'openGuide()'],
  ['export', 'openExport()'], ['boot', 'openBoot()'], ['security', 'openSecurity()'], ['deploy grid', 'openDeploy()'],
  ['deploy dca', 'openDeployDca()'], ['deploy dca+', "openDeployDca('plus')"], ['deploy step', 'openDeployStep()'], ['deploy rec', 'openDeployRec()'],
  ['deploy va', 'openDeployVa()'], ['deploy pair', 'openDeployPair()'], ['wallets', 'openWallets()'], ['wallet view', 'openWalletView()'],
  ['earn', 'openEarn()'], ['notes', 'openNotes()'], ['accumulator', 'accEdit()'],
  ['grid details', "gridDetails(DATA.bots.find(b=>b.bot_type==='grid'))"], ['dca details', "dcaDetails(DATA.bots.find(b=>b.bot_type==='dca'))"],
  ['rec details', "recDetails(DATA.bots.find(b=>b.bot_type==='rec_buy'))"], ['va details', "vaDetails(DATA.bots.find(b=>b.bot_type==='rec_va'))"],
  ['bot history', "botHist(DATA.bots.find(b=>b.bot_type==='grid'))"], ['dca table', "dcaTable(DATA.bots.find(b=>b.bot_type==='dca'))"],
  ['confirm', "askConfirm('🗑 حذف البوت؟','سيُلغى كل أوامره.',()=>{})"], ['dca shield', "dcaShield(DATA.bots.find(b=>b.bot_type==='dca'))"],
  ['dca last', "dcaLast(DATA.bots.find(b=>b.bot_type==='dca'))"], ['rec now', "recNow(DATA.bots.find(b=>b.bot_type==='rec_buy'))"],
  ['rec range', "recRange(DATA.bots.find(b=>b.bot_type==='rec_buy'))"],
];
const PAGES = [['reports', 'openReports()'], ['logs', 'openLogs()'], ['flow', 'openFlow()']];
async function open(br, opts, errs) {
  const ctx = await br.newContext(opts);
  await ctx.addInitScript(() => { try { localStorage.setItem('dash_stick', 'off'); localStorage.setItem('dash_anim', 'none') } catch (e) {} });
  const pg = await ctx.newPage();
  pg.on('pageerror', e => errs.push(String(e)));
  await pg.route('**/*', rt => (/^https?:\/\/127\.0\.0\.1[:/]/.test(rt.request().url()) ? rt.continue() : rt.abort()));
  await pg.routeWebSocket(/.*/, () => {});
  await pg.goto(URL, { waitUntil: 'domcontentloaded' });
  await pg.waitForFunction(() => typeof DATA !== 'undefined' && DATA && DATA.bots && DATA.bots.length >= 9, null, { timeout: 30000 });
  await pg.evaluate(() => { const sp = document.getElementById('splash'); if (sp) sp.remove() });
  await pg.waitForTimeout(1500);
  return { ctx, pg };
}
// the Arabic still showing (text nodes + the translatable attributes) — the owner's own texts (data-notr) and input fields aside
const AR_LEFT = () => { const AR = /[؀-ۿ]/, out = new Set(), ATT = ['title', 'aria-label', 'placeholder', 'alt', 'data-s', 'data-x'];
  const skip = e => { for (; e && e.nodeType === 1; e = e.parentNode) if (/^(SCRIPT|STYLE|TEXTAREA|NOSCRIPT)$/.test(e.nodeName) || e.hasAttribute('data-notr')) return true; return false };
  const w = document.createTreeWalker(document.body, 5); let n;
  while (n = w.nextNode()) {
    if (n.nodeType === 3) { if (AR.test(n.data) && !skip(n.parentNode)) out.add(n.data.trim().slice(0, 200)) }
    else for (const a of ATT) { const v = n.getAttribute(a); if (v && AR.test(v) && !skip(n)) out.add(v.slice(0, 200)) } }
  return [...out] };
(async () => {
  const br = await chromium.launch();
  const errs = [], left = {};
  let { ctx, pg } = await open(br, { viewport: { width: 1440, height: 900 } }, errs);
  const h = await pg.evaluate(() => ({ lang: document.documentElement.lang, dir: document.documentElement.dir, d: typeof I18N === 'object' ? Object.keys(I18N).length : -1, hl: HLANG,
    btn: (document.getElementById('bLang') || {}).textContent || '' }));
  ok(`🌐 English by default: <html lang="en" dir="ltr"> · the dictionary loaded (${h.d}) · the top bar offers «🌐 العربية»`, h.lang === 'en' && h.dir === 'ltr' && h.d >= 0 && h.hl === 'en' && /العربية/.test(h.btn), h);
  if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await pg.screenshot({ path: SHOTS + '/main.png' }) }
  left.main = await pg.evaluate(AR_LEFT);
  for (const [nm, js] of FULL) {
    try { await pg.evaluate(js) } catch (e) { errs.push(nm + ': ' + e) }
    await pg.waitForTimeout(350);
    if (SHOTS) await pg.screenshot({ path: SHOTS + '/w_' + nm.replace(/\W+/g, '_') + '.png' });
    left[nm] = await pg.evaluate(AR_LEFT);
    await pg.evaluate(() => { try { hideModal() } catch (e) {} });
  }
  for (const [nm, js] of PAGES) {
    try { await pg.evaluate(js) } catch (e) { errs.push(nm + ': ' + e) }
    await pg.waitForTimeout(500);
    if (SHOTS) await pg.screenshot({ path: SHOTS + '/p_' + nm + '.png' });
    left['page ' + nm] = await pg.evaluate(AR_LEFT);
    await pg.evaluate(() => { try { holyBack() } catch (e) {} }); await pg.waitForTimeout(200);
  }
  const miss = await pg.evaluate(() => [...(window.I18N_MISS || [])]);
  await ctx.close();
  ({ ctx, pg } = await open(br, { ...devices['iPhone 13'] }, errs));
  if (SHOTS) await pg.screenshot({ path: SHOTS + '/phone.png' });
  left.phone = await pg.evaluate(AR_LEFT);
  const miss2 = await pg.evaluate(() => [...(window.I18N_MISS || [])]);
  await ctx.close();
  // 🔒 the login page (shown only with a password) — the server's own English login page, served at the dashboard's address
  const LOGIN = arg('login');
  if (LOGIN) {
    ({ ctx, pg } = await open(br, { viewport: { width: 1280, height: 800 } }, errs));
    await pg.route(URL + '__login_en', r => r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: fs.readFileSync(LOGIN) }));
    await pg.goto(URL + '__login_en'); await pg.waitForTimeout(1200);
    const lg = await pg.evaluate(() => ({ lang: document.documentElement.lang, dir: document.documentElement.dir, h: window.HLANG,
      btn: (document.querySelector('button') || {}).textContent || '', ph: (document.querySelector('input[type=password]') || {}).placeholder || '' }));
    const lgLeft = await pg.evaluate(AR_LEFT);
    if (SHOTS) await pg.screenshot({ path: SHOTS + '/login.png' });
    ok(`🔒 the login page in English: lang=${lg.lang} dir=${lg.dir} · «${lg.btn.trim()}» · nothing left in Arabic (${lgLeft.length})`,
       lg.lang === 'en' && lg.dir === 'ltr' && lg.h === 'en' && !lgLeft.length, { lg, lgLeft });
    await ctx.close();
  }
  const all = new Set([...miss, ...miss2]);
  // the guide (its long explanations) is phase 3 — counted and shown, not held to the ceiling yet
  const nLeft = Object.entries(left).reduce((s, [k, a]) => s + (k === 'guide' ? 0 : a.length), 0), nGuide = (left.guide || []).length;
  if (DUMP) fs.writeFileSync(DUMP, JSON.stringify({ miss: [...all], left }, null, 0));
  ok(`🌐 untranslated texts still showing: ${nLeft} on ${Object.keys(left).length - 1} screens (ceiling ${MAX}) · the guide ${nGuide} (phase 3) · ${all.size} distinct misses`, nLeft <= MAX,
     Object.fromEntries(Object.entries(left).map(([k, v]) => [k, v.slice(0, 4)])));
  ok(`no page error (${errs.length})`, errs.length === 0, errs);
  await br.close();
  console.log(`${res.every(Boolean) ? '✅' : '❌'} ui_i18n: ${res.filter(Boolean).length}/${res.length}`);
  process.exit(res.every(Boolean) ? 0 : 1);
})();
