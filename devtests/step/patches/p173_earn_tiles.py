# p173 — v3.36.84 🏦 the Earn window as tiles (the owner 29-11: «earn خليه خانات وندخل عليها حسب المنصه او رقم api اذا نفس المنصه»):
#   · the window opens on one tile per wallet: its exchange (icon + short name) and its name — and the first digits of its API key
#     when two wallets share one exchange (the same «abc123…» the settings already show) · on each tile: what is in Earn now · today's
#     profit · the coins · the green crumbs · the auto-park state there · a wallet whose exchange cannot read Earn says so
#   · a tap opens that wallet: back to all wallets · its today / yesterday / month / in Earn · its coin rows (crumbs · 🧹 for that
#     wallet only) · its auto-park rows, moves in progress and last moves
#   · the main page keeps the totals of all wallets, the 🔔 notices settings and the auto-park switch and band (one band for all)
#   · each wallet's day profit is now kept on its own (`days[d]["w"][name]`) — the days before this version have the total only
#     (a single wallet ⇒ its tile shows the total, exactly the same number)
#   · `/api/earn?w=<name>` = one wallet · 🧹 from a wallet's page resets that wallet only · nothing here sends an order
#   python3 devtests/step/patches/p173_earn_tiles.py Holy_Dashboard.pyw
import os, sys

R = [
    # ١ · ربح كل محفظة يوماً بيوم
    ('''                D["usd"] = round(float(D.get("usd") or 0) + d * px, 6)
                D.setdefault("c", {})[c] = round(float(D["c"].get(c) or 0) + d, 12)''',
     '''                D["usd"] = round(float(D.get("usd") or 0) + d * px, 6)
                D.setdefault("c", {})[c] = round(float(D["c"].get(c) or 0) + d, 12)
                Dw = D.setdefault("w", {})                   # 🏦 v3.36.84: ربح كل محفظة وحدها
                Dw[name] = round(float(Dw.get(name) or 0) + d * px, 6)'''),
    ('''def _eb_sums(B, now=None):
    day = _earn_day(now)
    yd = _earn_day((time.time() if now is None else now) - 86400)
    D = B.get("days") or {}
    g = lambda k: round(float((D.get(k) or {}).get("usd") or 0), 4)
    return {"today": g(day), "yesterday": g(yd), "month": round(sum(float((v or {}).get("usd") or 0) for k, v in D.items() if k[:7] == day[:7]), 4),''',
     '''def _eb_sums(B, now=None, w=None):
    """اليوم · أمس · الشهر — لكل المحافظ، أو لمحفظة واحدة (`w`: ما سُجّل لها منذ v3.36.84)"""
    day = _earn_day(now)
    yd = _earn_day((time.time() if now is None else now) - 86400)
    D = B.get("days") or {}

    def u(k):
        x = D.get(k) or {}
        try:
            return float(x.get("usd") or 0) if w is None else float((x.get("w") or {}).get(w) or 0)
        except Exception:
            return 0.0
    g = lambda k: round(u(k), 4)
    return {"today": g(day), "yesterday": g(yd), "month": round(sum(u(k) for k in D if k[:7] == day[:7]), 4),'''),
    # ٢ · /api/earn?w=
    ('''            return self._json(_safe(earn_view, default={"ok": False, "msg": "تعذّر بناء كرت Earn"}))''',
     '''            return self._json(_safe(earn_view, None, (q.get("w") or [None])[0], default={"ok": False, "msg": "تعذّر بناء كرت Earn"}))'''),
    # ٣ · 🧹 من صفحة محفظة ⇒ هي وحدها
    ('''        _ex = str(data.get("ex") or "").strip().lower()
        n0 = 0''',
     '''        _ex = str(data.get("ex") or "").strip().lower()
        _w = str(data.get("w") or "").strip()
        n0 = 0'''),
    ('''                if _ex and ex_id_of_wallet(w) != _ex:
                    continue                              # 🔌 v3.36.83: 🧹 لمنصة الصف وحدها''',
     '''                if _ex and ex_id_of_wallet(w) != _ex:
                    continue                              # 🔌 v3.36.83: 🧹 لمنصة الصف وحدها
                if _w and w.get("name", "") != _w:
                    continue                              # 🏦 v3.36.84: 🧹 من صفحة محفظة ⇒ هي وحدها'''),
    # ٤ · الصفحة: خانة لكل محفظة ⇒ تفاصيلها
    ('''async function parkSet(b){try{const r=await api('/api/park',Object.assign({act:'cfg'},b));toast(r.msg,r.ok)}catch(e){}openEarn()}
async function parkAct(a,w,c){try{const r=await api('/api/park',{act:a,wid:w,ccy:c});toast(r.msg,r.ok)}catch(e){}setTimeout(openEarn,a==='pull_all'?1500:0)}''',
     '''async function parkSet(b){try{const r=await api('/api/park',Object.assign({act:'cfg'},b));toast(r.msg,r.ok)}catch(e){}openEarn()}
async function parkAct(a,w,c){try{const r=await api('/api/park',{act:a,wid:w,ccy:c});toast(r.msg,r.ok)}catch(e){}setTimeout(earnRe,a==='pull_all'?1500:0)}'''),
    ('''function parkHtml(r){const P=r.park||{},C=P.cfg||{},R=P.rows||[],O=P.ops||[],G=P.log||[];''',
     '''function parkHtml(r,part){const P=r.park||{},C=P.cfg||{},R=P.rows||[],O=P.ops||[],G=P.log||[];   // 🏦 v3.36.84: part='cfg' الصفحة الرئيسية · 'rows' صفحة محفظة'''),
    ('''  (P.unsup||[]).forEach(u=>{h+=`<p class="ernmut" style="font-size:11px;margin:6px 0 0">${exBadge(u.ex,1)} 👛 ${gEsc(u.w)}: الركن غير متاح لمنصة ${gEsc(u.ex_name)} بعد</p>`});''',
     '''  if(part==='rows')h=`<div class="panel" style="margin-top:12px"><div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap"><b style="font-size:13px">🅿️ الركن التلقائي في Earn المرن</b>
    <span class="pkst">${C.on?'✅ يعمل':'⛔ متوقف'}</span></div>
   <p class="sthelp" style="margin:6px 0">يبقى في التداول حاجة البوتات + ${+C.keep}% · يعود الفرق من Earn عند +${+C.low}% · يُركن الزائد عند +${+C.high}% · حد العملة ${+C.floor}$ —
    التشغيل والنطاق من صفحة 🏦 Earn الرئيسية (لكل المحافظ).</p>`;
  (P.unsup||[]).forEach(u=>{h+=`<p class="ernmut" style="font-size:11px;margin:6px 0 0">${exBadge(u.ex,1)} 👛 ${gEsc(u.w)}: الركن غير متاح لمنصة ${gEsc(u.ex_name)} بعد</p>`});
  if(part==='cfg')return h+'</div>';'''),
    ('''async function earnCrumb(c,x){try{const r=await api('/api/earn',{act:'crumb_reset',ccy:c,ex:x||''});toast(r.msg,r.ok)}catch(e){}openEarn()}''',
     '''async function earnCrumb(c,x){try{const r=await api('/api/earn',{act:'crumb_reset',ccy:c,ex:x||'',w:_EARNW||''});toast(r.msg,r.ok)}catch(e){}earnRe()}'''),
    ('''.ernr{border:1px solid var(--line);border-radius:12px;padding:8px 10px;display:flex;flex-direction:column;gap:4px}''',
     '''.ernr{border:1px solid var(--line);border-radius:12px;padding:8px 10px;display:flex;flex-direction:column;gap:4px}
.erws{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px;margin-top:4px}
.erw{display:flex;flex-direction:column;align-items:stretch;gap:6px;width:100%;margin:0;text-align:start;font:inherit;font-weight:400;color:var(--tx);background:var(--card2);
  border:1px solid var(--line);border-radius:14px;padding:11px 12px;cursor:pointer;min-width:0;white-space:normal}
.erw:hover,.erw:focus-visible{border-color:var(--vio)}.erw.green{border-color:var(--green)}.erw.off{opacity:.78}
.erw1{display:flex;align-items:center;gap:7px;min-width:0;flex-wrap:wrap}.erw1 b{font-size:14px;font-weight:700;overflow-wrap:anywhere}
.erwgo{margin-inline-start:auto;color:var(--mut2);font-size:18px;line-height:1}.erwk{font-size:11px;color:var(--mut2)}
.erw2{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}.erwv{font-size:19px;font-weight:700}.erw3{font-size:11.5px;color:var(--mut2);line-height:1.6}
.erwhd{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px}.ernback{width:auto;margin:0;padding:5px 11px;font-size:12px;border-radius:9px}'''),
    ('''title="Earn: كل عملاتك في Earn من كل المحافظ في كرت واحد — ربح اليوم والشهر والفتات القابل للبيع">🏦 Earn</button>''',
     '''title="Earn: خانة لكل محفظة (منصتها) — ما في Earn وربح اليوم والشهر والفتات القابل للبيع">🏦 Earn</button>'''),
]

# ٥ · earn_view: صفوف العملات من محافظ معيّنة + خانة لكل محفظة + محفظة واحدة
EV_A = "def earn_view(now=None):\n"
EV_B = "\n\n\n# ───────────── 🅿️ v3.36.82: الركن التلقائي في Earn المرن"
EV_NEW = '''def _earn_coins(ws, base, apr):
    """🏦 صفوف العملات (منصة × عملة) من هذه المحافظ + أخطاء القراءة + آخر قراءة + محافظ لا تقرأ منصتها Earn"""
    coins = {}
    errs, t_last, unsup = [], 0.0, []
    for w in ws:
        n = w.get("name", "")
        _e = ex_id_of_wallet(w)                       # 🔌 v3.36.83
        E = WEARN.get(n) or {}
        if E.get("unsupported") or not ex_get(_e).can("earn_read"):
            unsup.append({"w": n, "ex": _e, "ex_name": ex_get(_e).name})
            continue
        t_last = max(t_last, float(E.get("t") or 0))
        for k, e in (E.get("err") or {}).items():
            errs.append({"w": n, "src": k, "msg": str(e)[:160]})
        trade = {str(d.get("ccy") or "").upper(): d for d in (WDET.get(n) or [])}
        for src in ("flex", "fixed"):
            for it in E.get(src) or []:
                c = str(it.get("ccy") or "").upper()
                if not c:
                    continue
                o = coins.setdefault((_e, c), {"ccy": c, "ex": _e, "flex": 0.0, "fixed": 0.0, "trade": 0.0, "usd": 0.0, "earn": 0.0, "earn_usd": 0.0,
                                         "crumb": 0.0, "crumb_usd": 0.0, "px": 0.0, "apr_fixed": 0.0, "w": {}, "_tw": set()})
                o[src] += float(it.get("amt") or 0)
                o["usd"] += float(it.get("usd") or 0)
                o["earn"] += float(it.get("earn") or 0)
                o["earn_usd"] += float(it.get("earn_usd") or 0)
                o["px"] = float(it.get("px") or 0) or o["px"]
                if src == "fixed":
                    o["apr_fixed"] = max(o["apr_fixed"], float(it.get("apr") or 0))
                wk = o["w"].setdefault(n, {"w": n, "flex": 0.0, "fixed": 0.0, "earn": 0.0})
                wk[src] += float(it.get("amt") or 0)
                wk["earn"] += float(it.get("earn") or 0)
                if n not in o["_tw"] and c in trade:
                    o["_tw"].add(n)
                    o["trade"] += float(trade[c].get("tot") or trade[c].get("bal") or 0)
    out = []
    for (_e, c), o in coins.items():
        px = o["px"] or _earn_px(c)
        stable = c in STABLE_CCY
        try:
            mn = 0.0 if stable else float((_safe(ex_spec, _e, f"{c}-USDT", default={}) or {}).get("minSz") or 0)
        except Exception:
            mn = 0.0
        green, cr = False, 0.0
        for n, wk in o["w"].items():
            q = max(0.0, wk["earn"] - float(base.get(f"{n}|{c}") or 0))
            wk["crumb"] = round(q, 10)
            cr += q
            if not stable and q * px > EARN_CRUMB_USD and q >= EARN_CRUMB_MIN * mn and px > 0:
                wk["sell"] = True
                green = True
        a = apr.get(_earn_key(_e, c)) or {}
        out.append({"ccy": c, "ex": _e, "ex_name": ex_get(_e).name, "flex": round(o["flex"], 10), "fixed": round(o["fixed"], 10), "trade": round(o["trade"], 10),
                    "usd": round(o["usd"], 2), "earn": round(o["earn"], 10), "earn_usd": round(o["earn_usd"], 2),
                    "crumb": round(cr, 10), "crumb_usd": round(cr * px, 2), "green": green, "stable": stable,
                    "min_sz": mn, "apr": a.get("r"), "apr_t": a.get("t"), "apr_fixed": round(o["apr_fixed"], 3),
                    "wallets": [{k: (round(v, 10) if isinstance(v, float) else v) for k, v in wk.items()} for wk in o["w"].values()]})
    out.sort(key=lambda x: (not x["green"], -x["usd"]))
    return out, errs, t_last, unsup


def _earn_wkey(w, ws_all):
    """🔑 أول أرقام مفتاح المحفظة (كما في الإعدادات) — فقط حين تتشارك محفظتان منصة واحدة"""
    e = ex_id_of_wallet(w)
    same = sum(1 for x in ws_all if ex_id_of_wallet(x) == e) > 1
    k = str(w.get("api") or "").strip()
    return (k[:6] + "…") if same and k else ""


def _earn_tiles(ws_all, base, apr, B, now, pk):
    """🏦 v3.36.84: خانة لكل محفظة — منصتها · اسمها · أول رقم مفتاحها حين تتشارك المنصة · ما في Earn · ربح اليوم · الفتات · الركن"""
    rows, ops = (pk or {}).get("rows") or [], (pk or {}).get("ops") or []
    one = len(ws_all) == 1
    tiles = []
    for w in ws_all:
        n, e = w.get("name", ""), ex_id_of_wallet(w)
        ad = ex_get(e)
        out, errs, t_last, unsup = _earn_coins([w], base, apr)
        S = _eb_sums(B, now, None if one else n)          # محفظة واحدة ⇒ ربحها = المجموع (حتى الأيام قبل v3.36.84)
        R = [x for x in rows if x.get("w") == n]
        tiles.append({"w": n, "ex": e, "ex_name": ad.name, "key": _earn_wkey(w, ws_all), "read": not unsup, "move": ad.can("earn_move"),
                      "usd": round(sum(x["usd"] for x in out), 2), "earn_usd": round(sum(x["earn_usd"] for x in out), 2), "n": len(out),
                      "green": sum(1 for x in out if x["green"]), "today": S["today"], "month": S["month"], "errs": len(errs), "t": t_last,
                      "pk_on": sum(1 for x in R if x.get("st") == "on"), "pk_stop": sum(1 for x in R if x.get("st") in ("floor", "user")),
                      "pk_ops": sum(1 for o in ops if o.get("w") == n)})
    return tiles


def earn_view(now=None, wallet=None):
    """🏦 كرت Earn: كل عملات Earn من كل المحافظ + ربح اليوم وأمس والشهر + الفتات (قراءة فقط) ·
    🏦 v3.36.84: خانة لكل محفظة (`wallets`) · `wallet` = اسم محفظة ⇒ صفحتها وحدها (عملاتها · ربحها · ركنها)"""
    now = time.time() if now is None else now
    ws_all = [w for w in (app_cfg().get("wallets") or []) if w.get("api")]
    ws = ws_all
    if wallet is not None:
        ws = [w for w in ws_all if w.get("name", "") == str(wallet)]
        if not ws:
            return {"ok": False, "msg": "محفظة غير معروفة"}
    one = wallet is None or len(ws_all) == 1
    with _EB_LOCK:
        B = _eb_load()
        base = dict(B["crumb"])
        apr = dict(B["apr"])
        Bc = {"days": {k: dict(v) if isinstance(v, dict) else {} for k, v in B["days"].items()}}
    sums = _eb_sums(Bc, now, None if one else ws[0].get("name", ""))
    out, errs, t_last, unsup = _earn_coins(ws, base, apr)
    pk = _safe(park_view, now, default=None)
    tiles = _safe(_earn_tiles, ws_all, base, apr, Bc, now, pk, default=[]) if wallet is None else []
    W = None
    if wallet is not None:
        w0 = ws[0]
        n0, e0 = w0.get("name", ""), ex_id_of_wallet(w0)
        W = {"w": n0, "ex": e0, "ex_name": ex_get(e0).name, "key": _earn_wkey(w0, ws_all), "move": ex_get(e0).can("earn_move")}
        if pk:
            pk = dict(pk, rows=[x for x in pk.get("rows") or [] if x.get("w") == n0], ops=[o for o in pk.get("ops") or [] if o.get("w") == n0],
                      log=[g for g in pk.get("log") or [] if g.get("w") == n0], unsup=[u for u in pk.get("unsup") or [] if u.get("w") == n0])
    return {"ok": True, "coins": out, "sums": sums, "cfg": earn_cfg(), "errs": errs, "t": t_last, "n_wallets": len(ws),
            "unsup": unsup, "exs": sorted({x["ex"] for x in out}), "park": pk, "wallets": tiles, "wallet": W,
            "total_usd": round(sum(x["usd"] for x in out), 2), "crumb_usd": EARN_CRUMB_USD, "crumb_min": EARN_CRUMB_MIN}'''

# ٦ · الصفحة: openEarn (الخانات) + openEarnW (محفظة)
OE_A = "let _EARN=null;\nasync function openEarn(){"
OE_B = "function earnRow(c){"
OE_NEW = '''let _EARN=null,_EARNW=null;
/* 🏦 v3.36.84: Earn خانات — خانة لكل محفظة (منصتها · أول رقم مفتاحها حين تتشارك المنصة) · الضغط يفتح صفحتها */
const ernQ=n=>gEsc(JSON.stringify(String(n)));
function earnRe(){return _EARNW!=null?openEarnW(_EARNW):openEarn()}
function earnSums(S,tot){const tile=(t,v,c)=>`<div class="ernt"><span>${t}</span><b class="num" dir="ltr"${c?` style="color:${c}"`:''}>$${vaD(v)}</b></div>`;
  return `<div class="ernts">${tile('📅 اليوم',S.today,'var(--green)')}${tile('🕘 أمس',S.yesterday)}${tile('🗓️ هذا الشهر',S.month)}${tile('🏦 في Earn الآن',tot)}</div>`}
function earnBtns(){return `<div class="mbtns"><button onclick="(async()=>{toast('🔄 أجلب من المنصات…',true);await api('/api/control',{action:'refresh_bal'});setTimeout(earnRe,2500)})()">🔄 تحديث</button><button onclick="hideModal()">إغلاق</button></div>`}
function earnTile(x,on){
  const pk=!x.move?'🅿️ الركن غير متاح لمنصتها بعد':!on?'🅿️ الركن التلقائي متوقف':`🅿️ يُركن: ${x.pk_on}`+(x.pk_stop?` · ⏸️ متوقف: ${x.pk_stop}`:'')+(x.pk_ops?` · ⏳ حركة جارية`:'');
  return `<button type="button" class="erw${x.green?' green':''}${x.read?'':' off'}" data-w="${gEsc(x.w)}" onclick="openEarnW(${ernQ(x.w)})" title="اضغط لترى عملات هذه المحفظة وربحها والركن فيها">
   <span class="erw1">${exBadge(x.ex)}<b>👛 ${gEsc(x.w)}</b>${x.key?`<span class="num erwk" dir="ltr" title="أول أرقام مفتاح API — محفظتان على المنصة نفسها">🔑 ${gEsc(x.key)}</span>`:''}<span class="erwgo" aria-hidden="true">‹</span></span>
   ${x.read?`<span class="erw2"><b class="num erwv" dir="ltr">$${vaD(x.usd)}</b><span class="ernmut">في Earn · العملات: ${x.n}</span></span>
   <span class="erw3">📅 اليوم <b class="num" dir="ltr" style="color:var(--green)">+$${vaD(x.today)}</b>${x.green?` · <span class="erngo">🟢 فتات قابل للبيع: ${x.green}</span>`:''}${x.errs?` · <span style="color:var(--red)">⚠️ خطأ في القراءة</span>`:''}</span>`:
   `<span class="erw3">قراءة Earn غير متاحة لمنصة ${gEsc(x.ex_name)} بعد</span>`}
   <span class="erw3">${pk}</span></button>`}
async function openEarn(){_EARNW=null;let r=null;await exLoad();try{r=await api('/api/earn',0,1)}catch(e){}
  if(!r||!r.ok){showModal(`<h2>🏦 Earn — كل المحافظ</h2><p style="color:var(--mut)">${gEsc((r&&r.msg)||'تعذّر الجلب — أعد المحاولة')}</p><div class="mbtns"><button onclick="hideModal()">إغلاق</button></div>`);return}
  _EARN=r;const S=r.sums||{},C=r.cfg||{},T=r.wallets||[],on=!!(((r.park||{}).cfg||{}).on);
  let h=earnSums(S,r.total_usd)+`<p style="color:var(--mut2);font-size:11px;line-height:1.75;margin:4px 0 10px">الربح يُحسب من نمو «الربح المتجمّع» الذي تعيده المنصة بين قراءة وأخرى (كل دقيقتين) — يبدأ من أول قراءة بعد التحديث،
    والسحب أو انتهاء منتج لا يُحسب خسارة. ${C.day_note?'يصلك إشعار واحد بربح اليوم عند نهايته.':'إشعار نهاية اليوم مطفأ.'}</p>`;
  if(!T.length)h+=`<p style="color:var(--mut)">لا توجد محافظ بمفاتيح — أضفها من 🔗 الارتباط</p>`;
  else h+=`<div class="erws">${T.map(x=>earnTile(x,on)).join('')}</div>
   <p class="ernmut" style="font-size:11px;margin:6px 0 0">اضغط خانة المحفظة لترى عملاتها والفتات والركن فيها${T.some(x=>x.key)?' · 🔑 أول أرقام مفتاح API يميّز محفظتين على المنصة نفسها':''}.</p>`;
  h+=`<div class="panel" style="margin-top:12px"><b style="font-size:13px">🔔 إشعارات Earn</b>
   <label class="ernck"><input type="checkbox" id="ernDay" ${C.day_note?'checked':''}> ربح اليوم عند نهايته (إشعار واحد في اليوم)</label>
   <label class="ernck"><input type="checkbox" id="ernApr" ${C.apr_on?'checked':''}> عائد مرتفع لعملة تملكها — مرة في اليوم لكل عملة، إذا وصل عائدها السنوي
     <input id="ernMin" type="number" min="0.5" max="500" step="0.5" value="${+C.apr_min||8}" class="ernin" dir="ltr"> %</label>
   <div class="mbtns" style="margin-top:8px"><button onclick="earnCfgSave()">💾 حفظ</button></div></div>`;
  h+=(typeof parkHtml==='function'?parkHtml(r,'cfg'):'');
  showModal(`<h2>🏦 Earn — كل المحافظ</h2>${h}${earnBtns()}`)}
async function openEarnW(n){_EARNW=String(n);let r=null;await exLoad();try{r=await api('/api/earn?w='+encodeURIComponent(n),0,1)}catch(e){}
  const back=`<button type="button" class="ernback" onclick="openEarn()" title="رجوع إلى خانات المحافظ">→ كل المحافظ</button>`;
  if(!r||!r.ok){showModal(`<h2>🏦 Earn — 👛 ${gEsc(n)}</h2><div class="erwhd">${back}</div><p style="color:var(--mut)">${gEsc((r&&r.msg)||'تعذّر الجلب — أعد المحاولة')}</p>${earnBtns()}`);return}
  _EARN=r;const S=r.sums||{},W=r.wallet||{},L=r.coins||[];
  let h=`<div class="erwhd">${back}${exBadge(W.ex)}${W.key?`<span class="num erwk" dir="ltr" title="أول أرقام مفتاح API">🔑 ${gEsc(W.key)}</span>`:''}</div>`+earnSums(S,r.total_usd);
  if((r.unsup||[]).length)h+=`<p class="ernmut" style="font-size:12px;margin:8px 0">${exBadge(W.ex,1)} قراءة Earn غير متاحة لمنصة ${gEsc(W.ex_name||'')} بعد</p>`;
  else if(!L.length)h+=`<p style="color:var(--mut)">لا توجد عملات في Earn الآن${r.t?'':' — ⏳ جارٍ القراءة من المنصة'}</p>`;
  else h+=`<div class="panel earnc"><div style="display:flex;flex-direction:column;gap:6px">${L.map(earnRow).join('')}</div>
   <p style="color:var(--mut2);font-size:10.5px;line-height:1.7;margin:8px 0 0">🟢 <b>أخضر</b> = الفتات (ربح Earn منذ آخر «🧹») أصبح قابلاً للبيع: أكثر من ${vaD(r.crumb_usd)}$ و≥ ${r.crumb_min} × أقل كمية في المنصة — إشارة فقط، لا يُباع شيء.
    بعد أن تبيعها بنفسك اضغط «🧹» ليبدأ العد من جديد.</p></div>`;
  (r.errs||[]).forEach(e=>{h+=`<p style="color:var(--red);font-size:11px;margin:6px 0 0">⚠️ ${e.src==='flex'?'Earn المرن':e.src==='fixed'?'Earn الثابت':'التمويل'}: ${gEsc(e.msg)}</p>`});
  h+=(typeof parkHtml==='function'?parkHtml(r,'rows'):'');
  showModal(`<h2>🏦 Earn — 👛 ${gEsc(W.w||n)}</h2>${h}${earnBtns()}`)}
'''

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    for nm, A, Bm, NEW in (("earn_view", EV_A, EV_B, EV_NEW), ("openEarn", OE_A, OE_B, OE_NEW)):
        if s.count(A) != 1:
            print(f"❌ {nm}: start found {s.count(A)} times — nothing written"); sys.exit(1)
        i = s.index(A)
        j = s.index(Bm, i)
        s = s[:i] + NEW + s[j:]
    compile(s, p, "exec")
    try:
        from pyflakes.api import check as _pf
        from pyflakes.reporter import Reporter as _Rp
        import io as _io
        _o = _io.StringIO()
        _pf(s, p, _Rp(_o, _o))
        und = [ln for ln in _o.getvalue().splitlines() if "undefined name" in ln]
        if und:
            print("❌ undefined:", und[:5]); sys.exit(1)
    except ImportError:
        pass
    open(p + ".tmp", "w", encoding="utf-8").write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R) + 2} replacements · 🏦 Earn as tiles: one per wallet (its exchange · its key's first digits when they share one) ⇒ its own page · {p}")
