# p169 — v3.36.83 🔌🏦 batch 2: Earn follows the wallet's exchange (the owner 29-11: «والearn خليه يعتمد على api المربوط بالمحفظة يعني
#   earn يصير بداخلة عدة منصات»):
#   · each wallet's Earn is read through ITS exchange's translator · an exchange that cannot read Earn yet ⇒ the wallet says so (no
#     request sent) · the real yearly rate is asked of each exchange for its own coins (OKX: its public endpoint, as before)
#   · the Earn card keeps one row per exchange × coin (the same coin on two exchanges = two rows, each with its exchange) · the
#     crumbs' minimum comes from that exchange · 🧹 resets that exchange only · the high-rate notice names the exchange when there
#     are several
#   · 🅿️ the auto-park works only on wallets whose exchange can move Earn · a wallet's need counts only the bots ON THAT exchange
#     (a bot on another exchange never holds money back here, never pulls here) · an exchange without account numbers is not asked
#   · `ex_spec` — a coin's minimum / step on a given exchange (OKX = `_acc_spec` as before)
#   · the page: `EXS` (from /api/exchanges) · `exBadge` (the exchange's own icon, loaded from its site at view time — never stored in
#     the program — with its short name always beside it) on every Earn and auto-park row
#   python3 devtests/step/patches/p169_earn_per_exchange.py Holy_Dashboard.pyw
import os, sys

EARN_FUNCS = r'''def _earn_wallets():
    """🔌 v3.36.83: المحافظ التي تقرأ منصتُها Earn"""
    return [w for w in (app_cfg().get("wallets") or []) if w.get("api") and ex_get(ex_id_of_wallet(w)).can("earn_read")]


def _earn_held():
    """العملات التي تملكها لكل منصة: التداول (≥ 1$) + Earn ⇒ {(منصة، عملة): {"usd", "earn_usd"}} — منصات تقرأ Earn فقط"""
    out = {}
    for w in _earn_wallets():
        n, e = w.get("name", ""), ex_id_of_wallet(w)
        for d in WDET.get(n) or []:
            try:
                c, u = str(d.get("ccy") or "").upper(), float(d.get("usd") or 0)
            except Exception:
                continue
            if c and u >= 1:
                out.setdefault((e, c), {"usd": 0.0, "earn_usd": 0.0})["usd"] += u
        E = WEARN.get(n) or {}
        for src in ("flex", "fixed"):
            for it in E.get(src) or []:
                c = str(it.get("ccy") or "").upper()
                if c:
                    o = out.setdefault((e, c), {"usd": 0.0, "earn_usd": 0.0})
                    o["usd"] += float(it.get("usd") or 0)
                    o["earn_usd"] += float(it.get("usd") or 0)
    return out


def _earn_rates_round(now=None):
    """🏦 العائد السنوي الحقيقي لإقراض Earn المرن — من منصة كل عملة (OKX: رابطها العام lending-rate-history · آخر ساعة · بلا مفاتيح) ·
    مرة بالساعة لكل عملة تملكها · 12 عملة بالجولة على الأكثر · ثم فحص التنبيه"""
    now = time.time() if now is None else now
    held = _earn_held()
    with _EB_LOCK:
        A = _eb_load()["apr"]
        due = sorted((k for k in held if now - float((A.get(_earn_key(*k)) or {}).get("t") or 0) >= EARN_APR_EVERY),
                     key=lambda k: -held[k]["usd"])[:EARN_APR_MAXN]
    got = {}
    for e, c in due:
        r = None
        try:
            j = ex_get(e).pub(f"/api/v5/finance/savings/lending-rate-history?ccy={c}&limit=1")
            if j and str(j.get("code")) == "0" and (j.get("data") or []):
                d0 = j["data"][0]
                r = float(d0.get("lendingRate") or d0.get("rate") or 0) * 100
        except Exception:
            r = None
        got[_earn_key(e, c)] = r
    if got:
        with _EB_LOCK:
            A = _eb_load()["apr"]
            for k, r in got.items():
                if r is not None and math.isfinite(r) and r >= 0:
                    A[k] = {"r": round(r, 3), "t": now}
                else:                                    # لا عائد لهذه العملة (أو تعذّر) ⇒ إعادة بعد 6 ساعات (لا طلبات متكررة)
                    o = A.get(k) or {}
                    A[k] = {"r": o.get("r"), "t": now - EARN_APR_EVERY + 6 * 3600 if o.get("r") is None else now - EARN_APR_EVERY + 600}
            _eb_save()
    _earn_apr_check(held, now)


def _earn_apr_check(held=None, now=None):
    """🏦 عائد مرتفع: عملة تملكها وعائد إقراضها الحقيقي (على منصتها) ≥ حدك ⇒ إشعار مرة في اليوم لكل عملة ومنصة"""
    now = time.time() if now is None else now
    cf = earn_cfg()
    if not cf["apr_on"]:
        return []
    held = _earn_held() if held is None else held
    multi = len({e for e, _c in held}) > 1
    day = _earn_day(now)
    sent = []
    with _EB_LOCK:
        B = _eb_load()
        for (e, c), h in sorted(held.items(), key=lambda t: -t[1]["usd"]):
            k = _earn_key(e, c)
            a = B["apr"].get(k) or {}
            try:
                r = float(a.get("r"))
            except Exception:
                continue
            if r < cf["apr_min"] or B["apr_sent"].get(k) == day or now - float(a.get("t") or 0) > 3 * EARN_APR_EVERY:
                continue
            B["apr_sent"][k] = day
            sent.append((e, c, r, h))
        if sent:
            _eb_save()
    for e, c, r, h in sent:
        _earn_notify(f"{c}-USDT", f"🏦 عائد Earn مرتفع — {c}" + (f" على {ex_get(e).name}" if multi else "") + f": {r:.2f}% سنوياً (Earn المرن · آخر ساعة)\n"
                                  f"لديك {c} ≈ {h['usd']:.2f}$" + (f" · منها في Earn ≈ {h['earn_usd']:.2f}$" if h["earn_usd"] > 0.005 else " · لا شيء منها في Earn")
                                  + f"\nالتنبيه مرة في اليوم لكل عملة · الحد {cf['apr_min']:g}% (من 🏦 Earn)")
    return sent


'''

JS = r'''/* 🔌 v3.36.83: المنصات — الاسم والأيقونة (من موقع المنصة وقت العرض · لا تُخزَّن) · اسمها المختصر دائماً بجانبها */
let EXS={okx:{id:'okx',name:'OKX',short:'OKX',logo:'https://www.okx.com/favicon.ico',features:{}}};
async function exLoad(){try{const r=await api('/api/exchanges',0,1);if(r&&r.ok)(r.exchanges||[]).forEach(e=>{EXS[e.id]=e})}catch(e){}}
function exBadge(id,sm){const e=EXS[id||'okx']||{id:id,short:String(id||'').toUpperCase(),name:String(id||'')};
  return `<span class="exb${sm?' sm':''}" title="${gEsc(e.name||e.short)}" data-ex="${gEsc(e.id||'')}">${e.logo?`<img src="${gEsc(e.logo)}" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">`:''}<b>${gEsc(e.short||e.name||'')}</b></span>`}
setTimeout(()=>{try{exLoad()}catch(e){}},900);
'''

CSS = '''.exb{display:inline-flex;align-items:center;gap:3px;padding:1px 6px;border:1px solid var(--line);border-radius:7px;font-size:10.5px;color:var(--mut2);line-height:1.5;vertical-align:middle;white-space:nowrap}
.exb img{width:13px;height:13px;border-radius:3px;object-fit:contain}.exb b{font-weight:700;letter-spacing:.2px}.exb.sm{font-size:9.5px;padding:0 5px}.exb.sm img{width:11px;height:11px}
'''

R = [
    # ١ · قراءة Earn من منصة المحفظة
    ('''    keys = (w.get("api", ""), w.get("sec", ""), w.get("pass", ""))
    if not keys[0]:
        return old
    out = {"t": time.time(), "flex": [], "fixed": [], "fund": [], "err": {}}
    pxc = {}''',
     '''    keys = (w.get("api", ""), w.get("sec", ""), w.get("pass", ""))
    if not keys[0]:
        return old
    _ad = ex_get(ex_id_of_wallet(w))                  # 🔌 v3.36.83: Earn من منصة المحفظة
    if not _ad.can("earn_read"):
        out = {"t": time.time(), "flex": [], "fixed": [], "fund": [], "err": {}, "usd": {"flex": 0.0, "fixed": 0.0, "fund": 0.0},
               "earn_usd": 0.0, "ex": _ad.id, "unsupported": True}
        WEARN[name] = out
        return out                                    # لا طلب: المنصة لا تقرأ Earn بعد
    out = {"t": time.time(), "flex": [], "fixed": [], "fund": [], "err": {}, "ex": _ad.id}
    pxc = {}'''),
    ('''                _ra = _earn_apr_of(c)               # 🏦 v3.36.82:''',
     '''                _ra = _earn_apr_of(c, _ad.id)       # 🏦 v3.36.82:'''),
    ('''def _earn_apr_of(ccy):
    with _EB_LOCK:
        a = (_eb_load()["apr"].get(str(ccy or "").upper()) or {})''',
     '''def _earn_key(eid, ccy):
    """🔌 مفتاح العملة بالدفتر: OKX باسم العملة وحده (كما كان) · غيرها «منصة|عملة»"""
    c, e = str(ccy or "").upper(), str(eid or EX_DEFAULT).lower()
    return c if e == EX_DEFAULT else f"{e}|{c}"


def _earn_apr_of(ccy, eid=None):
    with _EB_LOCK:
        a = (_eb_load()["apr"].get(_earn_key(eid, ccy)) or {})'''),
    # ٢ · كرت Earn: صف لكل منصة × عملة
    ('''    errs, t_last = [], 0.0
    for w in ws:
        n = w.get("name", "")
        E = WEARN.get(n) or {}
        t_last = max(t_last, float(E.get("t") or 0))''',
     '''    errs, t_last, unsup = [], 0.0, []
    for w in ws:
        n = w.get("name", "")
        _e = ex_id_of_wallet(w)                       # 🔌 v3.36.83
        E = WEARN.get(n) or {}
        if E.get("unsupported") or not ex_get(_e).can("earn_read"):
            unsup.append({"w": n, "ex": _e, "ex_name": ex_get(_e).name})
            continue
        t_last = max(t_last, float(E.get("t") or 0))'''),
    ('''                o = coins.setdefault(c, {"ccy": c, "flex": 0.0, "fixed": 0.0, "trade": 0.0, "usd": 0.0, "earn": 0.0, "earn_usd": 0.0,''',
     '''                o = coins.setdefault((_e, c), {"ccy": c, "ex": _e, "flex": 0.0, "fixed": 0.0, "trade": 0.0, "usd": 0.0, "earn": 0.0, "earn_usd": 0.0,'''),
    ('''    for c, o in coins.items():
        px = o["px"] or _earn_px(c)''',
     '''    for (_e, c), o in coins.items():
        px = o["px"] or _earn_px(c)'''),
    ('''            mn = 0.0 if stable else float((_safe(_acc_spec, f"{c}-USDT", default={}) or {}).get("minSz") or 0)''',
     '''            mn = 0.0 if stable else float((_safe(ex_spec, _e, f"{c}-USDT", default={}) or {}).get("minSz") or 0)'''),
    ('''        a = apr.get(c) or {}
        out.append({"ccy": c, "flex": round(o["flex"], 10),''',
     '''        a = apr.get(_earn_key(_e, c)) or {}
        out.append({"ccy": c, "ex": _e, "ex_name": ex_get(_e).name, "flex": round(o["flex"], 10),'''),
    ('''    return {"ok": True, "coins": out, "sums": sums, "cfg": earn_cfg(), "errs": errs, "t": t_last, "n_wallets": len(ws),''',
     '''    return {"ok": True, "coins": out, "sums": sums, "cfg": earn_cfg(), "errs": errs, "t": t_last, "n_wallets": len(ws),
            "unsup": unsup, "exs": sorted({x["ex"] for x in out}),'''),
    ('''        ccy = str(data.get("ccy") or "").upper().strip()
        if not re.fullmatch(r"[A-Z0-9]{1,15}", ccy):
            return {"ok": False, "msg": "عملة غير صالحة"}
        n0 = 0
        with _EB_LOCK:
            B = _eb_load()
            for w in app_cfg().get("wallets") or []:
                n = w.get("name", "")''',
     '''        ccy = str(data.get("ccy") or "").upper().strip()
        if not re.fullmatch(r"[A-Z0-9]{1,15}", ccy):
            return {"ok": False, "msg": "عملة غير صالحة"}
        _ex = str(data.get("ex") or "").strip().lower()
        n0 = 0
        with _EB_LOCK:
            B = _eb_load()
            for w in app_cfg().get("wallets") or []:
                if _ex and ex_id_of_wallet(w) != _ex:
                    continue                              # 🔌 v3.36.83: 🧹 لمنصة الصف وحدها
                n = w.get("name", "")'''),
    # ٣ · مواصفة العملة على منصة معيّنة
    ('''def _earn_px(ccy):''',
     '''_EX_SPEC = {}


def ex_spec(eid, sym):
    """📏 v3.36.83: مواصفة العملة على منصة معيّنة بلغة OKX (minSz · lotSz) — OKX: `_acc_spec` كما كان"""
    e = str(eid or EX_DEFAULT).strip().lower()
    if e == EX_DEFAULT:
        return _acc_spec(sym)
    c = _EX_SPEC.get((e, sym))
    if c and time.time() - c["t"] < 3600:
        return c["v"]
    v = {"lotSz": 0.00000001, "minSz": 0.0}
    try:
        r = ex_get(e).pub(f"/api/v5/public/instruments?instType=SPOT&instId={sym}")
        if r and str(r.get("code")) == "0" and (r.get("data") or []):
            d = r["data"][0]
            v = {"lotSz": float(d.get("lotSz") or 0.00000001), "minSz": float(d.get("minSz") or 0)}
    except Exception:
        pass
    _EX_SPEC[(e, sym)] = {"t": time.time(), "v": v}
    return v


def _earn_px(ccy):'''),
    # ٤ · الركن: محافظ منصاتٍ تنقل Earn · حاجة المحفظة من بوتات منصتها فقط
    ('''def _pk_wallets():
    out = {}
    for w in app_cfg().get("wallets") or []:
        k, s, p = str(w.get("api") or "").strip(), str(w.get("sec") or ""), str(w.get("pass") or "")
        if k and s and p:
            out[_gd_wid(k)] = {"name": w.get("name", ""), "keys": (k, s, p)}
    return out''',
     '''def _pk_wallets():
    """🅿️ المحافظ التي تنقل منصتُها Earn (🔌 v3.36.83) — {بصمة المفتاح: {"name", "keys", "ex"}}"""
    out = {}
    for w in app_cfg().get("wallets") or []:
        k, s, p = str(w.get("api") or "").strip(), str(w.get("sec") or ""), str(w.get("pass") or "")
        e = ex_id_of_wallet(w)
        ad = ex_get(e)
        if k and s and (p or not ad.can("passphrase")) and ad.can("earn_move"):
            out[_gd_wid(k)] = {"name": w.get("name", ""), "keys": (k, s, p), "ex": e}
    return out


def _pk_bot_on(wid, eid, b):
    """بوت حقيقي على هذه المحفظة: نفس المنصة ونفس الحساب (🔌 بوت على منصة أخرى لا يحجز هنا شيئاً)"""
    cfg = b.get("cfg") or {}
    k = str(cfg.get("api_key") or "").strip()
    if cfg.get("is_demo") or not k:
        return False
    if eid and ex_id_of_bot(b) != eid:
        return False
    return _pk_same(wid, _gd_wid(k))'''),
    ('''def _pk_needs(wid):''', '''def _pk_needs(wid, eid=None):'''),
    ('''        if cfg.get("is_demo") or not k or not _pk_same(wid, _gd_wid(k)):
            continue
        st = _safe(load_json, paths_of(b)[0], default={}) or {}''',
     '''        if not _pk_bot_on(wid, eid, b):
            continue
        st = _safe(load_json, paths_of(b)[0], default={}) or {}'''),
    ('''def _pk_scan_short(wid, now):''', '''def _pk_scan_short(wid, now, eid=None):'''),
    ('''        if cfg.get("is_demo") or not k or not _pk_same(wid, _gd_wid(k)):
            continue
        base, quote = (str(b.get("symbol") or "").split("-") + ["USDT"])[:2]''',
     '''        if not _pk_bot_on(wid, eid, b):
            continue
        base, quote = (str(b.get("symbol") or "").split("-") + ["USDT"])[:2]'''),
    ('''def _pk_young(wid, now=None, age=1800.0):''', '''def _pk_young(wid, now=None, age=1800.0, eid=None):'''),
    ('''        if cfg.get("is_demo") or not k or not _pk_same(wid, _gd_wid(k)):
            continue
        sp = paths_of(b)[0]''',
     '''        if not _pk_bot_on(wid, eid, b):
            continue
        sp = paths_of(b)[0]'''),
    ('''    for c, g in _pk_scan_short(wid, now).items():''', '''    for c, g in _pk_scan_short(wid, now, w.get("ex")).items():'''),
    ('''    need, who = _pk_needs(wid)
    young = _pk_young(wid, now)                                       # 🆕 p163''',
     '''    need, who = _pk_needs(wid, w.get("ex"))
    young = _pk_young(wid, now, eid=w.get("ex"))                      # 🆕 p163 · 🔌 بوتات منصتها'''),
    ('''    rated = {c: _earn_apr_of(c) is not None for c in pxs}''', '''    rated = {c: _earn_apr_of(c, w.get("ex")) is not None for c in pxs}'''),
    ('''        need, who = _safe(_pk_needs, wid, default=({}, {})) or ({}, {})''',
     '''        need, who = _safe(_pk_needs, wid, w.get("ex"), default=({}, {})) or ({}, {})'''),
    ('''                         "fail": float(S.get("fail") or 0) > now, "t_park": S.get("t_park"), "rate": _earn_apr_of(c)})''',
     '''                         "fail": float(S.get("fail") or 0) > now, "t_park": S.get("t_park"), "rate": _earn_apr_of(c, w.get("ex")), "ex": w.get("ex")})'''),
    ('''    return {"cfg": cf, "rows": rows, "ops": ops, "log": log, "small": PARK_SMALL_USD, "min": PARK_MIN_USD, "drop": round(PARK_DROP * 100)}''',
     '''    unsup = [{"w": w.get("name", ""), "ex": ex_id_of_wallet(w), "ex_name": ex_get(ex_id_of_wallet(w)).name}
             for w in (app_cfg().get("wallets") or []) if w.get("api") and not ex_get(ex_id_of_wallet(w)).can("earn_move")]
    return {"cfg": cf, "rows": rows, "ops": ops, "log": log, "small": PARK_SMALL_USD, "min": PARK_MIN_USD, "drop": round(PARK_DROP * 100),
            "unsup": unsup}'''),
    ('''    for wid, ks in todo[:6]:
        u = ""
        try:''',
     '''    for wid, ks in todo[:6]:
        u = ""
        if not ex_for_key(ks[0]).can("uid"):
            got[wid] = ""                                 # 🔌 منصة بلا رقم حساب ⇒ لا طلب
            continue
        try:'''),
    # ٥ · الصفحة: الشارة على صفوف Earn والركن · ملاحظة المنصة التي لا تدعم
    ('''/* 🅿️ v3.36.82: الركن التلقائي في Earn المرن — داخل نافذة 🏦 Earn */''', JS + '''/* 🅿️ v3.36.82: الركن التلقائي في Earn المرن — داخل نافذة 🏦 Earn */'''),
    ('''  return `<div class="ernr${c.green?' green':''}"><div class="ernr1">${coinTag(c.ccy)}<b>${gEsc(c.ccy)}</b>${apr}''',
     '''  return `<div class="ernr${c.green?' green':''}" data-ex="${gEsc(c.ex||'okx')}"><div class="ernr1">${coinTag(c.ccy)}<b>${gEsc(c.ccy)}</b>${exBadge(c.ex,1)}${apr}'''),
    ('''<button class="ernbtn" onclick="earnCrumb('${gEsc(c.ccy)}')" title="بعتها بنفسك؟ ابدأ العد من الآن">🧹</button>''',
     '''<button class="ernbtn" onclick="earnCrumb('${gEsc(c.ccy)}','${gEsc(c.ex||'')}')" title="بعتها بنفسك؟ ابدأ العد من الآن">🧹</button>'''),
    ('''async function earnCrumb(c){try{const r=await api('/api/earn',{act:'crumb_reset',ccy:c});toast(r.msg,r.ok)}catch(e){}openEarn()}''',
     '''async function earnCrumb(c,x){try{const r=await api('/api/earn',{act:'crumb_reset',ccy:c,ex:x||''});toast(r.msg,r.ok)}catch(e){}openEarn()}'''),
    ('''  (r.errs||[]).forEach(e=>{h+=`<p style="color:var(--red);font-size:11px;margin:6px 0 0">⚠️ ${gEsc(e.w)} · ''',
     '''  (r.unsup||[]).forEach(u=>{h+=`<p class="ernmut" style="font-size:11px;margin:6px 0 0">${exBadge(u.ex,1)} 👛 ${gEsc(u.w)}: قراءة Earn غير متاحة لمنصة ${gEsc(u.ex_name)} بعد</p>`});
  (r.errs||[]).forEach(e=>{h+=`<p style="color:var(--red);font-size:11px;margin:6px 0 0">⚠️ ${gEsc(e.w)} · '''),
    ('''async function openEarn(){let r=null;try{r=await api('/api/earn',0,1)}catch(e){}''',
     '''async function openEarn(){let r=null;await exLoad();try{r=await api('/api/earn',0,1)}catch(e){}'''),
    ('''    <div class="ernr1">${coinTag(x.ccy)}<b>${gEsc(x.ccy)}</b>${multi?`<span class="ernmut">👛 ${gEsc(x.w)}</span>`:''}''',
     '''    <div class="ernr1">${coinTag(x.ccy)}<b>${gEsc(x.ccy)}</b>${exBadge(x.ex,1)}${multi?`<span class="ernmut">👛 ${gEsc(x.w)}</span>`:''}'''),
    ('''  if(O.length)h+=`<p style="font-size:11.5px;color:var(--amber);margin:8px 0 0">⏳ ''',
     '''  (P.unsup||[]).forEach(u=>{h+=`<p class="ernmut" style="font-size:11px;margin:6px 0 0">${exBadge(u.ex,1)} 👛 ${gEsc(u.w)}: الركن غير متاح لمنصة ${gEsc(u.ex_name)} بعد</p>`});
  if(O.length)h+=`<p style="font-size:11.5px;color:var(--amber);margin:8px 0 0">⏳ '''),
    ('''function earnHtml(E){if(!E||!E.t)return '';''',
     '''function earnHtml(E){if(!E||!E.t)return '';
  if(E.unsupported)return `<p class="ernmut" style="font-size:11px;margin:10px 0 0">${exBadge(E.ex,1)} 🏦 قراءة Earn والتمويل غير متاحة لمنصة هذه المحفظة بعد</p>`;'''),
]


def region(s):
    a, b = "def _earn_held():", "def earn_view(now=None):"
    i, j = s.find(a), s.find(b)
    if s.count(a) != 1 or s.count(b) != 1 or not (0 < i < j):
        return None
    return s[:i] + EARN_FUNCS + s[j:]


if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    s2 = region(s)
    if s2 is None:
        print("❌ the Earn region (_earn_held … earn_view) not found once — nothing written"); sys.exit(1)
    s = s2
    a = "/* 🏦 v3.36.82: كرت Earn */"
    if s.count(a) != 1:
        print("❌ CSS anchor not found once — nothing written"); sys.exit(1)
    s = s.replace(a, a + "\n" + CSS.strip(), 1)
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
    print(f"✅ {len(R)} replacements + the Earn region + CSS · 🔌🏦 Earn follows the wallet's exchange · {p}")
