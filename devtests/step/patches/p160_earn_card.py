# p160 — v3.36.82 🏦 one Earn card for all coins (the owner 28-11: «كل العملات بكرت واحد» · «٢ … فقط نهاية اليوم تحسبه ويجي اشعار» ·
#   «٣ عندما يكون قابل للبيع اتصير اشارة بالكرتي يصير اخضر للعملة لان راح يجمع فتات» · «فقط اذا كانت النسبة عالية يجي التنبيه»):
#   · a «🏦 Earn» window (button beside 💰 محفظتي): every Earn coin of every wallet in one card — flexible · fixed/staking · its
#     trading amount · the real yearly rate · the earned crumbs
#   · the real Earn profit day by day = the growth of OKX's accumulated earnings between two reads (per wallet · section · coin;
#     a drop — a redemption or an ended product — counts nothing) ⇒ today · yesterday · this month · 30 days · one notice at the end
#     of the day (no hourly notice)
#   · the crumbs: the earnings since the last «🧹» — the row turns green when they can be sold (≥ 1.5 × the OKX minimum and > $2) ·
#     a signal only, nothing is sold
#   · the high-rate notice: a held coin's real lending rate ≥ the owner's limit (8% by default) ⇒ once a day per coin
#   · fix: OKX's «rate» in savings/balance is the owner's own minimum lending rate (set at purchase), not the yield ⇒ the yield now
#     comes from the public lending-rate-history (no keys · once an hour per coin · 12 coins a round at most)
#   python3 devtests/step/patches/p160_earn_card.py Holy_Dashboard.pyw
import os, sys

SERVER = r'''

# ───────────── 🏦 v3.36.82: كرت Earn — الربح يوماً بيوم · الفتات · العائد الحقيقي (قراءة فقط · لا أوامر) ─────────────
EARN_BOOK_FILE = os.path.join(ROOT, "Holy_EarnBook.json")
_EB_LOCK = threading.RLock()
_EB = {"d": None}
EARN_APR_EVERY = 3600.0          # العائد الحقيقي لكل عملة مرة بالساعة (رابط OKX العام — بلا مفاتيح)
EARN_APR_MAXN = 12               # عملات بالجولة على الأكثر
EARN_KEEP_DAYS = 400
EARN_CRUMB_USD = 2.0             # الفتات قابل للبيع: فوق 2$ و≥ 1.5 × أقل كمية بالمنصة
EARN_CRUMB_MIN = 1.5


def _eb_load():
    if _EB["d"] is None:
        d = load_json(EARN_BOOK_FILE)
        d = d if isinstance(d, dict) else {}
        for k in ("last", "days", "crumb", "apr_sent", "apr"):
            if not isinstance(d.get(k), dict):
                d[k] = {}
        d["day"] = str(d.get("day") or "")
        d["notified"] = str(d.get("notified") or "")
        _EB["d"] = d
    return _EB["d"]


def _eb_save():
    try:
        save_json_atomic(EARN_BOOK_FILE, _EB["d"] or {})
    except Exception:
        pass


def earn_cfg():
    c = app_cfg().get("earn")
    c = c if isinstance(c, dict) else {}
    try:
        amin = float(c.get("apr_min", 8))
    except Exception:
        amin = 8.0
    if not math.isfinite(amin):
        amin = 8.0
    return {"day_note": c.get("day_note", True) is not False, "apr_on": c.get("apr_on", True) is not False,
            "apr_min": round(min(500.0, max(0.5, amin)), 2)}


def _earn_day(now=None):
    return datetime.fromtimestamp(time.time() if now is None else now).strftime("%Y-%m-%d")


def _earn_notify(sym, text):
    """🏦 إشعار Earn: مركز 🔔 دائماً · تيليغرام والتطبيق حسب زر الكتم"""
    try:
        _dash_event(sym, text)
    except Exception:
        pass
    try:
        tg_send(text)
    except Exception:
        pass


def _earn_apr_of(ccy):
    with _EB_LOCK:
        a = (_eb_load()["apr"].get(str(ccy or "").upper()) or {})
    try:
        return float(a.get("r")) if a.get("r") is not None else None
    except Exception:
        return None


def _eb_tick(name, out, now=None):
    """🏦 ربح Earn الحقيقي يوماً بيوم: فرق «الربح المتجمّع» الذي تعيده OKX بين قراءة وأخرى (لكل محفظة · قسم · عملة) ·
    النقص (سحب أو منتج انتهى) لا يُحسب · أول قراءة لعملة = نقطة بداية فقط · قسم رفضته المنصة يبقى على آخر قيمة"""
    now = time.time() if now is None else now
    _eb_day_close(now)
    day = _earn_day(now)
    with _EB_LOCK:
        B = _eb_load()
        L = B["last"]
        err = out.get("err") or {}
        for src in ("flex", "fixed"):
            if src in err:
                continue
            pre = f"{name}|{src}|"
            seen = set()
            for it in out.get(src) or []:
                try:
                    c = str(it.get("ccy") or "").upper()
                    cur = float(it.get("earn") or 0)
                except Exception:
                    continue
                if not c or not math.isfinite(cur):
                    continue
                k = pre + c
                seen.add(k)
                prev = L.get(k)
                L[k] = cur
                if prev is None:
                    continue
                d = cur - float(prev)
                if not (d > 1e-12):
                    continue
                px = float(it.get("px") or 0) or _earn_px(c)
                D = B["days"].setdefault(day, {"usd": 0.0, "c": {}})
                D["usd"] = round(float(D.get("usd") or 0) + d * px, 6)
                D.setdefault("c", {})[c] = round(float(D["c"].get(c) or 0) + d, 12)
            for k in [k for k in L if k.startswith(pre) and k not in seen]:
                L.pop(k, None)
        if len(B["days"]) > EARN_KEEP_DAYS:
            for k in sorted(B["days"])[:len(B["days"]) - EARN_KEEP_DAYS]:
                B["days"].pop(k, None)
        _eb_save()


def _eb_sums(B, now=None):
    day = _earn_day(now)
    yd = _earn_day((time.time() if now is None else now) - 86400)
    D = B.get("days") or {}
    g = lambda k: round(float((D.get(k) or {}).get("usd") or 0), 4)
    return {"today": g(day), "yesterday": g(yd), "month": round(sum(float((v or {}).get("usd") or 0) for k, v in D.items() if k[:7] == day[:7]), 4),
            "series": [{"d": k, "v": g(k)} for k in sorted(D)[-30:]], "day": day}


def _eb_day_close(now=None):
    """🏦 نهاية اليوم: أول قراءة بعد منتصف الليل ⇒ إشعار واحد بربح Earn أمس (والشهر) · لا إشعار كل ساعة"""
    now = time.time() if now is None else now
    day = _earn_day(now)
    msg = None
    with _EB_LOCK:
        B = _eb_load()
        prev = B.get("day") or ""
        if prev == day:
            return None
        B["day"] = day
        if prev and prev < day and B.get("notified") != prev:
            B["notified"] = prev
            D = B["days"].get(prev) or {}
            usd = float(D.get("usd") or 0)
            if usd > 0.000001 and earn_cfg()["day_note"]:
                cs = sorted(((float(q or 0), c) for c, q in (D.get("c") or {}).items() if float(q or 0) > 0), reverse=True)
                mon = sum(float((v or {}).get("usd") or 0) for k, v in B["days"].items() if k[:7] == prev[:7])
                msg = (f"🏦 ربح Earn ليوم {prev}: ≈ {usd:.2f}$\n"
                       + (" · ".join(f"{c} +{_okx_num(q)}" for q, c in cs[:8]) + (f" · و{len(cs) - 8} غيرها" if len(cs) > 8 else "") + "\n" if cs else "")
                       + f"مجموع الشهر {prev[:7]}: ≈ {mon:.2f}$ — يُحسب من نمو الربح المتجمّع الذي تعيده المنصة")
        _eb_save()
    if msg:
        _earn_notify("USDT", msg)
    return msg


def _earn_held():
    """العملات التي تملكها (كل المحافظ): التداول (≥ 1$) + Earn ⇒ {عملة: {"usd", "earn_usd"}}"""
    out = {}
    for w in app_cfg().get("wallets") or []:
        n = w.get("name", "")
        for d in WDET.get(n) or []:
            try:
                c, u = str(d.get("ccy") or "").upper(), float(d.get("usd") or 0)
            except Exception:
                continue
            if c and u >= 1:
                out.setdefault(c, {"usd": 0.0, "earn_usd": 0.0})["usd"] += u
        E = WEARN.get(n) or {}
        for src in ("flex", "fixed"):
            for it in E.get(src) or []:
                c = str(it.get("ccy") or "").upper()
                if c:
                    o = out.setdefault(c, {"usd": 0.0, "earn_usd": 0.0})
                    o["usd"] += float(it.get("usd") or 0)
                    o["earn_usd"] += float(it.get("usd") or 0)
    return out


def _earn_rates_round(now=None):
    """🏦 العائد السنوي الحقيقي لإقراض Earn المرن — رابط OKX العام (lending-rate-history · آخر ساعة · بلا مفاتيح) ·
    مرة بالساعة لكل عملة تملكها · 12 عملة بالجولة على الأكثر · ثم فحص التنبيه"""
    now = time.time() if now is None else now
    held = _earn_held()
    with _EB_LOCK:
        A = _eb_load()["apr"]
        due = sorted((c for c in held if now - float((A.get(c) or {}).get("t") or 0) >= EARN_APR_EVERY),
                     key=lambda c: -held[c]["usd"])[:EARN_APR_MAXN]
    got = {}
    for c in due:
        r = None
        try:
            j = _okx_pub(f"/api/v5/finance/savings/lending-rate-history?ccy={c}&limit=1")
            if j and str(j.get("code")) == "0" and (j.get("data") or []):
                d0 = j["data"][0]
                r = float(d0.get("lendingRate") or d0.get("rate") or 0) * 100
        except Exception:
            r = None
        got[c] = r
    if got:
        with _EB_LOCK:
            A = _eb_load()["apr"]
            for c, r in got.items():
                if r is not None and math.isfinite(r) and r >= 0:
                    A[c] = {"r": round(r, 3), "t": now}
                else:                                    # لا عائد لهذه العملة (أو تعذّر) ⇒ إعادة بعد 6 ساعات (لا طلبات متكررة)
                    o = A.get(c) or {}
                    A[c] = {"r": o.get("r"), "t": now - EARN_APR_EVERY + 6 * 3600 if o.get("r") is None else now - EARN_APR_EVERY + 600}
            _eb_save()
    _earn_apr_check(held, now)


def _earn_apr_check(held=None, now=None):
    """🏦 عائد مرتفع: عملة تملكها وعائد إقراضها الحقيقي ≥ حدك ⇒ إشعار مرة في اليوم لكل عملة"""
    now = time.time() if now is None else now
    cf = earn_cfg()
    if not cf["apr_on"]:
        return []
    held = _earn_held() if held is None else held
    day = _earn_day(now)
    sent = []
    with _EB_LOCK:
        B = _eb_load()
        for c, h in sorted(held.items(), key=lambda t: -t[1]["usd"]):
            a = B["apr"].get(c) or {}
            try:
                r = float(a.get("r"))
            except Exception:
                continue
            if r < cf["apr_min"] or B["apr_sent"].get(c) == day or now - float(a.get("t") or 0) > 3 * EARN_APR_EVERY:
                continue
            B["apr_sent"][c] = day
            sent.append((c, r, h))
        if sent:
            _eb_save()
    for c, r, h in sent:
        _earn_notify(f"{c}-USDT", f"🏦 عائد Earn مرتفع — {c}: {r:.2f}% سنوياً (Earn المرن · آخر ساعة)\n"
                                  f"لديك {c} ≈ {h['usd']:.2f}$" + (f" · منها في Earn ≈ {h['earn_usd']:.2f}$" if h["earn_usd"] > 0.005 else " · لا شيء منها في Earn")
                                  + f"\nالتنبيه مرة في اليوم لكل عملة · الحد {cf['apr_min']:g}% (من 🏦 Earn)")
    return sent


def earn_view(now=None):
    """🏦 كرت Earn: كل عملات Earn من كل المحافظ في كرت واحد + ربح اليوم وأمس والشهر + الفتات (قراءة فقط)"""
    now = time.time() if now is None else now
    ws = [w for w in (app_cfg().get("wallets") or []) if w.get("api")]
    coins = {}
    with _EB_LOCK:
        B = _eb_load()
        base = dict(B["crumb"])
        apr = dict(B["apr"])
        sums = _eb_sums(B, now)
    errs, t_last = [], 0.0
    for w in ws:
        n = w.get("name", "")
        E = WEARN.get(n) or {}
        t_last = max(t_last, float(E.get("t") or 0))
        for k, e in (E.get("err") or {}).items():
            errs.append({"w": n, "src": k, "msg": str(e)[:160]})
        trade = {str(d.get("ccy") or "").upper(): d for d in (WDET.get(n) or [])}
        for src in ("flex", "fixed"):
            for it in E.get(src) or []:
                c = str(it.get("ccy") or "").upper()
                if not c:
                    continue
                o = coins.setdefault(c, {"ccy": c, "flex": 0.0, "fixed": 0.0, "trade": 0.0, "usd": 0.0, "earn": 0.0, "earn_usd": 0.0,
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
    for c, o in coins.items():
        px = o["px"] or _earn_px(c)
        stable = c in STABLE_CCY
        try:
            mn = 0.0 if stable else float((_safe(_acc_spec, f"{c}-USDT", default={}) or {}).get("minSz") or 0)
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
        a = apr.get(c) or {}
        out.append({"ccy": c, "flex": round(o["flex"], 10), "fixed": round(o["fixed"], 10), "trade": round(o["trade"], 10),
                    "usd": round(o["usd"], 2), "earn": round(o["earn"], 10), "earn_usd": round(o["earn_usd"], 2),
                    "crumb": round(cr, 10), "crumb_usd": round(cr * px, 2), "green": green, "stable": stable,
                    "min_sz": mn, "apr": a.get("r"), "apr_t": a.get("t"), "apr_fixed": round(o["apr_fixed"], 3),
                    "wallets": [{k: (round(v, 10) if isinstance(v, float) else v) for k, v in wk.items()} for wk in o["w"].values()]})
    out.sort(key=lambda x: (not x["green"], -x["usd"]))
    return {"ok": True, "coins": out, "sums": sums, "cfg": earn_cfg(), "errs": errs, "t": t_last, "n_wallets": len(ws),
            "total_usd": round(sum(x["usd"] for x in out), 2), "crumb_usd": EARN_CRUMB_USD, "crumb_min": EARN_CRUMB_MIN}


def earn_do(data):
    """🏦 إعدادات كرت Earn · «🧹 صفّر الفتات» (بعد أن تبيعها بنفسك) — لا يرسل أي أمر"""
    a = str(data.get("act") or "")
    if a == "cfg":
        c = app_cfg()
        e = c.get("earn") if isinstance(c.get("earn"), dict) else {}
        for k in ("day_note", "apr_on"):
            if k in data:
                e[k] = bool(data.get(k))
        if "apr_min" in data:
            try:
                v = float(data.get("apr_min"))
            except Exception:
                return {"ok": False, "msg": "حد العائد يجب أن يكون رقماً"}
            if not (math.isfinite(v) and 0.5 <= v <= 500):
                return {"ok": False, "msg": "حد العائد بين 0.5% و500%"}
            e["apr_min"] = round(v, 2)
        c["earn"] = e
        save_app_cfg(c)
        return {"ok": True, "msg": "✅ حُفظت إعدادات Earn", "cfg": earn_cfg()}
    if a == "crumb_reset":
        ccy = str(data.get("ccy") or "").upper().strip()
        if not re.fullmatch(r"[A-Z0-9]{1,15}", ccy):
            return {"ok": False, "msg": "عملة غير صالحة"}
        n0 = 0
        with _EB_LOCK:
            B = _eb_load()
            for w in app_cfg().get("wallets") or []:
                n = w.get("name", "")
                e = sum(float(it.get("earn") or 0) for src in ("flex", "fixed") for it in ((WEARN.get(n) or {}).get(src) or [])
                        if str(it.get("ccy") or "").upper() == ccy)
                if e > 0:
                    B["crumb"][f"{n}|{ccy}"] = round(e, 12)
                    n0 += 1
            _eb_save()
        return {"ok": bool(n0), "msg": f"🧹 صُفّر فتات {ccy} — يبدأ العد من الآن" if n0 else f"لا ربح متجمّع لـ {ccy} الآن"}
    return {"ok": False, "msg": "طلب غير معروف"}
'''

JS = r'''/* 🏦 v3.36.82: كرت Earn — كل العملات من كل المحافظ في كرت واحد · ربح اليوم وأمس والشهر · الفتات الأخضر · العائد الحقيقي */
let _EARN=null;
async function openEarn(){let r=null;try{r=await api('/api/earn',0,1)}catch(e){}
  if(!r||!r.ok){showModal(`<h2>🏦 Earn — كل العملات</h2><p style="color:var(--mut)">${gEsc((r&&r.msg)||'تعذّر الجلب — أعد المحاولة')}</p><div class="mbtns"><button onclick="hideModal()">إغلاق</button></div>`);return}
  _EARN=r;const S=r.sums||{},C=r.cfg||{};
  const tile=(t,v,c)=>`<div class="ernt"><span>${t}</span><b class="num" dir="ltr"${c?` style="color:${c}"`:''}>$${vaD(v)}</b></div>`;
  let h=`<div class="ernts">${tile('📅 اليوم',S.today,'var(--green)')}${tile('🕘 أمس',S.yesterday)}${tile('🗓️ هذا الشهر',S.month)}${tile('🏦 في Earn الآن',r.total_usd)}</div>
   <p style="color:var(--mut2);font-size:11px;line-height:1.75;margin:4px 0 10px">الربح يُحسب من نمو «الربح المتجمّع» الذي تعيده المنصة بين قراءة وأخرى (كل دقيقتين) — يبدأ من أول قراءة بعد التحديث،
    والسحب أو انتهاء منتج لا يُحسب خسارة. ${C.day_note?'يصلك إشعار واحد بربح اليوم عند نهايته.':'إشعار نهاية اليوم مطفأ.'}</p>`;
  const L=r.coins||[];
  if(!L.length)h+=`<p style="color:var(--mut)">${r.n_wallets?'لا توجد عملات في Earn الآن'+(r.t?'':' — ⏳ جارٍ القراءة من OKX'):'لا توجد محافظ بمفاتيح — أضفها من 🔗 الارتباط'}</p>`;
  else{h+=`<div class="panel earnc"><div style="display:flex;flex-direction:column;gap:6px">${L.map(earnRow).join('')}</div>
   <p style="color:var(--mut2);font-size:10.5px;line-height:1.7;margin:8px 0 0">🟢 <b>أخضر</b> = الفتات (ربح Earn منذ آخر «🧹») صار قابلاً للبيع: أكثر من ${vaD(r.crumb_usd)}$ و≥ ${r.crumb_min} × أقل كمية في المنصة — إشارة فقط، لا يُباع شيء.
    بعد أن تبيعها بنفسك اضغط «🧹» ليبدأ العد من جديد.</p></div>`}
  (r.errs||[]).forEach(e=>{h+=`<p style="color:var(--red);font-size:11px;margin:6px 0 0">⚠️ ${gEsc(e.w)} · ${e.src==='flex'?'Earn المرن':e.src==='fixed'?'Earn الثابت':'التمويل'}: ${gEsc(e.msg)}</p>`});
  h+=`<div class="panel" style="margin-top:12px"><b style="font-size:13px">🔔 إشعارات Earn</b>
   <label class="ernck"><input type="checkbox" id="ernDay" ${C.day_note?'checked':''}> ربح اليوم عند نهايته (إشعار واحد في اليوم)</label>
   <label class="ernck"><input type="checkbox" id="ernApr" ${C.apr_on?'checked':''}> عائد مرتفع لعملة تملكها — مرة في اليوم لكل عملة، إذا وصل عائدها السنوي
     <input id="ernMin" type="number" min="0.5" max="500" step="0.5" value="${+C.apr_min||8}" class="ernin" dir="ltr"> %</label>
   <div class="mbtns" style="margin-top:8px"><button onclick="earnCfgSave()">💾 حفظ</button></div></div>`;
  h+=(typeof parkHtml==='function'?parkHtml(r):'');
  showModal(`<h2>🏦 Earn — كل العملات</h2>${h}<div class="mbtns"><button onclick="(async()=>{toast('🔄 أجلب من OKX…',true);await api('/api/control',{action:'refresh_bal'});setTimeout(openEarn,2500)})()">🔄 تحديث</button><button onclick="hideModal()">إغلاق</button></div>`)}
function earnRow(c){const W=c.wallets||[],multi=(_EARN&&_EARN.n_wallets>1);
  const parts=[+c.flex>0?`🏦 مرن <span class="num" dir="ltr">${stN(c.flex)}</span>`:'',+c.fixed>0?`🔒 ثابت <span class="num" dir="ltr">${stN(c.fixed)}</span>`:'',
    +c.trade>0?`🔄 تداول <span class="num" dir="ltr">${stN(c.trade)}</span>`:''].filter(Boolean).join(' · ');
  const apr=c.apr!=null?`<span class="num" dir="ltr" title="العائد السنوي لإقراض Earn المرن (آخر ساعة)">${(+c.apr).toFixed(2)}%</span>`:(+c.apr_fixed>0?`<span class="num" dir="ltr" title="عائد المنتج الثابت">${+c.apr_fixed}%</span>`:'');
  const cr=c.stable?(+c.crumb>0?`<span class="ernmut">💵 +${stN(c.crumb)} — دولار لا يحتاج بيعاً</span>`:''):
    (+c.crumb>0?`<span class="${c.green?'erngo':'ernmut'}">${c.green?'🟢 قابل للبيع':'🌱 فتات'} +<span class="num" dir="ltr">${stN(c.crumb)}</span> ≈ $${vaD(c.crumb_usd)}</span>`:'');
  return `<div class="ernr${c.green?' green':''}"><div class="ernr1">${coinTag(c.ccy)}<b>${gEsc(c.ccy)}</b>${apr}<b class="num ernv" dir="ltr">$${vaD(c.usd)}</b></div>
   <div class="ernr2">${parts}${+c.earn>0?` · ربح المنصة المتجمّع <span class="num" dir="ltr" style="color:var(--green)">+${stN(c.earn)}</span>`:''}</div>
   ${cr?`<div class="ernr2">${cr}${+c.crumb>0?` <button class="ernbtn" onclick="earnCrumb('${gEsc(c.ccy)}')" title="بعتها بنفسك؟ ابدأ العد من الآن">🧹</button>`:''}</div>`:''}
   ${multi?`<div class="ernr2 ernmut">${W.map(w=>`👛 ${gEsc(w.w)}: ${stN((+w.flex||0)+(+w.fixed||0))}${w.sell?' 🟢':''}`).join(' · ')}</div>`:''}</div>`}
async function earnCrumb(c){try{const r=await api('/api/earn',{act:'crumb_reset',ccy:c});toast(r.msg,r.ok)}catch(e){}openEarn()}
async function earnCfgSave(){try{const r=await api('/api/earn',{act:'cfg',day_note:!!($('#ernDay')||{}).checked,apr_on:!!($('#ernApr')||{}).checked,apr_min:+(($('#ernMin')||{}).value||8)});
  toast(r.msg,r.ok);if(r.ok)openEarn()}catch(e){}}
'''

CSS = '''
/* 🏦 v3.36.82: كرت Earn */
.ernts{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:8px;margin-bottom:6px}
.ernt{background:var(--card2);border:1px solid var(--line);border-radius:12px;padding:8px 10px;display:flex;flex-direction:column;gap:2px}
.ernt span{font-size:11px;color:var(--mut2)}.ernt b{font-size:16px}
.ernr{border:1px solid var(--line);border-radius:12px;padding:8px 10px;display:flex;flex-direction:column;gap:4px}
.ernr.green{border-color:var(--green);background:rgb(var(--green-rgb)/.10)}
.ernr1{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.ernr1 .ernv{margin-inline-start:auto}
.ernr2{font-size:11.5px;color:var(--mut2);display:flex;flex-wrap:wrap;gap:4px;align-items:center}
.erngo{color:var(--green);font-weight:700}.ernmut{color:var(--mut2)}
.ernbtn{padding:2px 8px;font-size:12px;border-radius:8px}
.ernck{display:flex;gap:8px;align-items:center;flex-wrap:wrap;font-size:12px;margin-top:8px;line-height:1.6}
.ernin{width:74px;font:inherit;padding:3px 6px;border-radius:8px;border:1px solid var(--line);background:transparent;color:var(--tx)}
'''

R = [
    # ١ · العائد الحقيقي بدل «rate» (هو أقل سعر إقراض يحدده المالك عند الشراء) + سعر القراءة لحساب الربح
    ('''                out["flex"].append({"ccy": c, "amt": round(amt, 8), "usd": round(amt * p, 2), "earn": round(ern, 8), "earn_usd": round(ern * p, 2),
                                    "apr": round(float(d.get("rate") or 0) * 100, 3)})''',
     '''                _ra = _earn_apr_of(c)               # 🏦 v3.36.82: «rate» هنا = أقل سعر إقراض حدّده المالك عند الشراء — العائد الحقيقي من الرابط العام
                out["flex"].append({"ccy": c, "amt": round(amt, 8), "usd": round(amt * p, 2), "earn": round(ern, 8), "earn_usd": round(ern * p, 2),
                                    "apr": round(_ra, 3) if _ra is not None else 0.0, "min_rate": round(float(d.get("rate") or 0) * 100, 3), "px": p})'''),
    ('''            out["fixed"].append({"ccy": c, "amt": round(a["amt"], 8), "usd": round(a["amt"] * p, 2), "earn": round(a["earn"], 8),''',
     '''            out["fixed"].append({"ccy": c, "px": p, "amt": round(a["amt"], 8), "usd": round(a["amt"] * p, 2), "earn": round(a["earn"], 8),'''),
    ('''    WEARN[name] = out
    return out


def balances_once():''',
     '''    WEARN[name] = out
    try:
        _eb_tick(name, out)                      # 🏦 v3.36.82: ربح Earn يوماً بيوم (من نمو ربح المنصة المتجمّع)
    except Exception:
        pass
    return out
''' + SERVER + '''

def balances_once():'''),
    ('''    WEARN_FORCE["v"] = False
''',
     '''    WEARN_FORCE["v"] = False
    try:
        _earn_rates_round()                      # 🏦 v3.36.82: العائد الحقيقي (رابط عام · مرة بالساعة لكل عملة) + تنبيه العائد المرتفع
    except Exception:
        pass
'''),
    # ٢ · المسارات
    ('''        if u.path == "/api/notes":                        # 📝 v3.36.81
            return self._json(notes_view())''',
     '''        if u.path == "/api/notes":                        # 📝 v3.36.81
            return self._json(notes_view())
        if u.path == "/api/earn":                         # 🏦 v3.36.82: كرت Earn (قراءة فقط)
            return self._json(_safe(earn_view, default={"ok": False, "msg": "تعذّر بناء كرت Earn"}))'''),
    ('''        if path == "/api/notes":                          # 📝 v3.36.81: ملاحظات المالك — لا تُكتب بالسجلات''',
     '''        if path == "/api/earn":                           # 🏦 v3.36.82: إعدادات كرت Earn والفتات (لا أوامر)
            try:
                return self._json(earn_do(data))
            except Exception as ex:
                return self._json({"ok": False, "msg": f"تعذّر: {type(ex).__name__}"})
        if path == "/api/notes":                          # 📝 v3.36.81: ملاحظات المالك — لا تُكتب بالسجلات'''),
    # ٣ · الزر والواجهة
    ('''      <button onclick="openWalletView()">💰 محفظتي</button>
''',
     '''      <button onclick="openWalletView()">💰 محفظتي</button>
      <button id="bEarn" onclick="openEarn()" title="Earn: كل عملاتك في Earn من كل المحافظ في كرت واحد — ربح اليوم والشهر والفتات القابل للبيع">🏦 Earn</button>
'''),
    ('''function earnHtml(E){if(!E||!E.t)return '';''', JS + '''function earnHtml(E){if(!E||!E.t)return '';'''),
]


def _css_anchor(s):
    a = "/* 📝 v3.36.81: الملاحظات */"
    i = s.find(a)
    return a if i >= 0 and s.count(a) == 1 else None


if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    a = _css_anchor(s)
    if not a:
        print("❌ CSS anchor «/* 📝 v3.36.81: الملاحظات */» not found once — nothing written"); sys.exit(1)
    s = s.replace(a, CSS.strip() + "\n" + a, 1)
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
    print(f"✅ {len(R)} replacements + CSS · 🏦 one Earn card · day-end profit · crumbs · real rate · {p}")
