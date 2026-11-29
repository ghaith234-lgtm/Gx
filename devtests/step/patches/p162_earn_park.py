# p162 — v3.36.82 🅿️ the idle money is parked in Earn flexible by itself and comes back when a bot needs it (the owner 28-11:
#   «٤ هذا اهم شي بس يكون جاهز يخلي كمية قابلة للتداول مو الكل» · «انا لا اريد ارسل api كثيرة ويضل ينقل ٢ فوقها زيادة ٢٠ اذا وصل ١٠
#   يسحب يسويها ٢٠ واذا نزل السعر وصارت الكمية ٣٠بالماىة يسوها ٢٠ … كذلك الدولار … اذا الدولار قليل او العملة قليلة لازم ما يسحبها …
#   ويجي اشعار عند السحب الترجيع» · «عندما تصل ١٠٠ دولار (دولار او عملة) تخليه بالتداول ويتوقف بعد ما يشتغل الى بموافقة الزبون» ·
#   «تنحسب على مجموع العملة خلي تكدر اتغيره»):
#   · per wallet, every coin and the dollar: the bots' need = what they hold free (their claims) + what they would buy (or sell) if the
#     price moved 15% against them · trading keeps the need + 20% · free ≤ need + 10% ⇒ the gap comes back from Earn at once ·
#     free ≥ need + 30% ⇒ the surplus over need + 20% goes to Earn (once every 12 hours per coin at most)
#   · no extra reads: the balances already read every 30 s and the Earn read every two minutes · a move = two requests
#     (trading ⇄ funding + Earn purchase/redemption) · the parking check every 15 minutes, the return check every 30 s from the
#     same numbers · a bot that logs «not enough dollars» or a dollar watch that sees a shortage ⇒ the return at once
#   · no move under $10 · a coin under $25 in all is never touched · the floor ($100 by default, editable, on the coin's TOTAL =
#     trading + Earn): a parked coin that falls to the floor comes back whole to trading once and parking stops for it until the
#     owner presses ▶️ (even if its value rises again) · a coin under the floor from the start is never parked
#   · Earn flexible only (never fixed/staking, never a bot order) · off by default · a notice for every park, return and stop
#   · safe moves: the transfer carries a clientId · a lost answer is settled from OKX (transfer-state, then the funding balance —
#     no bot touches funding) before anything else · a refused purchase sends the coins back to trading · one move at a time per
#     wallet, saved before it is sent (a restart continues it) · the 🛡️ guard knows these transfers (no false «withdrawal» alert
#     and no difference to approve) · bots on another key of the same account count (by the account number); a key whose account
#     is unknown counts for every wallet
#   python3 devtests/step/patches/p162_earn_park.py Holy_Dashboard.pyw
import os, sys

SERVER = r'''

# ───────────── 🅿️ v3.36.82: الركن التلقائي في Earn المرن — حاجة البوتات + 20% تبقى في التداول ─────────────
PARK_FILE = os.path.join(ROOT, "Holy_EarnPark.json")
_PK_LOCK = threading.RLock()
_PK = {"d": None}
_PK_WAKE = threading.Event()
PARK_URGENT = {}               # {(wid, عملة): {"t", "gap"}} — نقص الآن (مراقبة الدولار · سطر «ما يكفي» من بوت)
WDET_T = {}                    # وقت آخر قراءة لحساب التداول لكل محفظة
PARK_EVERY = 900.0             # فحص الركن (الزائد ⇒ Earn) كل 15 دقيقة
PARK_TICK = 30.0               # فحص الإرجاع (الناقص ⇒ التداول) من نفس الأرقام المقروءة — بلا طلبات
PARK_COOL = 12 * 3600          # الركن مرة كل 12 ساعة على الأكثر لكل عملة
PARK_MIN_USD = 10.0            # لا حركة أقل من 10$
PARK_SMALL_USD = 25.0          # عملة مجموعها أقل من 25$ لا تُلمس أبداً
PARK_DROP = 0.15               # الحاجة = مطالبات البوتات + ما تصرفه إذا تحرك السعر ضدها 15%
PARK_FAIL_COOL = 12 * 3600     # حركة رفضتها المنصة ⇒ هذه العملة تنتظر 12 ساعة (لا طلبات متكررة)
PARK_FRESH = 120.0             # رصيد التداول أقدم من دقيقتين ⇒ لا قرار
PARK_EARN_FRESH = 330.0        # قراءة Earn أقدم من 5.5 دقيقة ⇒ لا قرار
PARK_LOG_N = 200


def park_cfg():
    c = app_cfg().get("park")
    c = c if isinstance(c, dict) else {}

    def f(k, d, lo, hi):
        try:
            v = float(c.get(k, d))
        except Exception:
            return d
        return v if math.isfinite(v) and lo <= v <= hi else d
    keep, low, high = f("keep", 20.0, 1, 300), f("low", 10.0, 0, 299), f("high", 30.0, 2, 600)
    if not (low < keep < high):
        keep, low, high = 20.0, 10.0, 30.0
    return {"on": c.get("on") is True, "keep": keep, "low": low, "high": high, "floor": f("floor", 100.0, PARK_SMALL_USD, 1e7)}


def _pk_load():
    if _PK["d"] is None:
        d = load_json(PARK_FILE)
        d = d if isinstance(d, dict) else {}
        for k in ("coins", "ev", "last", "uid", "scan"):
            if not isinstance(d.get(k), dict):
                d[k] = {}
        for k in ("ops", "log"):
            if not isinstance(d.get(k), list):
                d[k] = []
        _PK["d"] = d
    return _PK["d"]


def _pk_save():
    try:
        save_json_atomic(PARK_FILE, _PK["d"] or {})
    except Exception:
        pass


def _pk_wallets():
    out = {}
    for w in app_cfg().get("wallets") or []:
        k, s, p = str(w.get("api") or "").strip(), str(w.get("sec") or ""), str(w.get("pass") or "")
        if k and s and p:
            out[_gd_wid(k)] = {"name": w.get("name", ""), "keys": (k, s, p)}
    return out


def _pk_amt(q):
    """الكمية للمنصة: لأسفل (6 خانات — 8 للصغيرة) · نص عادي بلا «e-05»"""
    q = max(0.0, float(q or 0))
    d = 8 if q < 0.01 else 6
    return _okx_num(math.floor(q * 10 ** d + 1e-9) / 10 ** d)


def _pk_uid_round(now=None):
    """🔑 رقم الحساب لكل مفتاح (مرة · قراءة فقط) — بوتات على مفتاح آخر لنفس الحساب تُحسب حاجتها"""
    now = time.time() if now is None else now
    keys = {}
    for wid, w in _pk_wallets().items():
        keys[wid] = w["keys"]
    for b in bot_dirs().values():
        c = b.get("cfg") or {}
        k = str(c.get("api_key") or "").strip()
        if c.get("is_demo") or not k or not (c.get("secret_key") and c.get("passphrase")):
            continue
        keys.setdefault(_gd_wid(k), (k, c.get("secret_key"), c.get("passphrase")))
    with _PK_LOCK:
        U = _pk_load()["uid"]
        todo = [(wid, ks) for wid, ks in keys.items() if not (U.get(wid) or {}).get("u") and now - float((U.get(wid) or {}).get("t") or 0) > 3600]
    got = {}
    for wid, ks in todo[:6]:
        u = ""
        try:
            r = _okx_get("/api/v5/account/config", *ks)
            if r and str(r.get("code")) == "0" and (r.get("data") or []):
                u = str((r["data"][0] or {}).get("uid") or "")
        except Exception:
            u = ""
        got[wid] = u
    if got:
        with _PK_LOCK:
            U = _pk_load()["uid"]
            for wid, u in got.items():
                U[wid] = {"u": u, "t": now}
            _pk_save()


def _pk_same(wid, bwid):
    """نفس الحساب؟ نفس المفتاح أو نفس رقم الحساب · رقم مجهول لأحدهما ⇒ نعم (احتياط: حاجته تُحسب)"""
    if wid == bwid:
        return True
    with _PK_LOCK:
        U = _pk_load()["uid"]
        a, b = (U.get(wid) or {}).get("u"), (U.get(bwid) or {}).get("u")
    return (not a or not b) or a == b


def _pk_dca_levels(cfg, cp, buy):
    """مستويات DCA لدورة تبدأ الآن (نفس معادلة المحرك): الأساس + الأمان"""
    try:
        q, aq = float(cfg.get("base_order_qty") or 0), float(cfg.get("avg_order_qty") or 0)
        dev, sm, zm = float(cfg.get("first_deviation") or 0) / 100.0, float(cfg.get("step_multiplier") or 1), float(cfg.get("size_multiplier") or 1)
        n = int(float(cfg.get("max_safety_orders") or 0))
    except Exception:
        return []
    out = [{"price": cp, "qty": q}]
    cum, st_, oq = 0.0, dev, aq
    for _ in range(max(0, min(n, 200))):
        cum += st_
        out.append({"price": cp * (1 - cum) if buy else cp * (1 + cum), "qty": oq})
        st_ *= sm
        oq *= zm
    return out


def _pk_future(b, st, cp, drop=PARK_DROP):
    """🅿️ ما سيصرفه البوت من رصيده الحر إذا تحرك السعر ضده 15% — {عملة: كمية} · تقدير يميل للزيادة · الأوامر الحية محجوزة أصلاً"""
    cfg = b.get("cfg") or {}
    bt = str(cfg.get("bot_type") or "grid")
    base, quote = (str(b.get("symbol") or "").split("-") + ["USDT"])[:2]
    out = {}
    if not isinstance(st, dict) or not (cp > 0):
        return out
    if st.get("destruct_done") or st.get("self_destruct") or st.get("paused"):
        return out
    lo_cp, hi_cp = cp * (1 - drop), cp * (1 + drop)
    if bt in ("grid", "grid_plus", "grid_range", "grid_step"):
        if st.get("pause_buy"):
            return out
        g = float(cfg.get("grid_percentage") or 0) or 0.008
        if bt == "grid_plus":
            g = max(g, float(cfg.get("buy_offset") or 0))
        lo = max(float(cfg.get("min_price") or 0), float(cfg.get("lower_price") or 0) if bt == "grid_range" else 0.0, float(st.get("buy_floor") or 0), lo_cp)
        if lo >= cp or g <= 0:
            return out
        n = int(math.floor(math.log(cp / lo) / math.log(1 + g) + 1e-9))
        lbs = []
        for i in (st.get("limit_buys") or {}).values():
            try:
                lbs.append(float(i.get("target_price") or 0) * float(i.get("locked_qty") or 0))
            except Exception:
                continue
        per = float(cfg.get("usd_value") or 0)
        if bt != "grid_step" and lbs:
            per = max(per, max(lbs))                       # 💠 المعاد استثماره يكبّر أمر المستوى
        out[quote] = max(0.0, per * n - sum(lbs))
    elif bt in ("dca_buy", "dca"):
        buy = bt == "dca_buy"
        ph = str(st.get("phase") or "init")
        if ph in ("init", "finished"):
            if st.get("stop_after_cycle") or cfg.get("stop_after_cycle"):
                return out
            lv = [{"price": cp, "qty": float(cfg.get("base_order_qty") or 0)}] if cfg.get("dca_plus") else _pk_dca_levels(cfg, cp, buy)
        elif ph == "selling":
            lv = [l for l in (st.get("pending_levels") or []) if isinstance(l, dict)]
        else:
            lv = []                                        # الإغلاق جارٍ — لا أوامر أمان جديدة
        try:
            if buy:
                out[quote] = sum(float(l.get("price") or 0) * float(l.get("qty") or 0) for l in lv if float(l.get("price") or 0) >= lo_cp)
            else:
                out[base] = sum(float(l.get("qty") or 0) for l in lv if 0 < float(l.get("price") or 0) <= hi_cp)
        except Exception:
            return {}
    elif bt in ("rec_buy", "rec_sell"):
        if st.get("close"):
            return out
        try:
            amt = float(cfg.get("amount") or 0)
            per = max(3600.0, float(cfg.get("every") or 1) * {"h": 3600, "d": 86400, "m": 30 * 86400}.get(cfg.get("unit") or "d", 86400))
        except Exception:
            return out
        n = min(30, max(2, int(math.ceil(86400 / per))))  # الفترتان القادمتان أو يوم كامل
        if bt == "rec_buy":
            out[quote] = amt * n
        else:
            out[base] = (amt / cp if cfg.get("amt_usd") else amt) * n
    elif bt == "rec_va":
        try:
            mo = max(float(cfg.get("max_order") or 0), float(st.get("max_order") or 0)) or 2 * float(cfg.get("step_usd") or 0)
        except Exception:
            mo = 0.0
        if mo > 0:
            out[quote] = 3 * mo
            out[base] = 3 * mo / cp
    return {k: v for k, v in out.items() if v > 0}


def _pk_needs(wid):
    """🅿️ حاجة البوتات في هذه المحفظة لكل عملة = ما تمسكه حراً (مطالباتها) + مشترياتها/مبيعاتها خلال تحرك 15% ضدها ·
    + المُراكِمات (عملتها وقيد شرائها) + دولار البوتات الموقوفة مؤقتاً ⇒ ({عملة: كمية}, {عملة: [بوتات]})"""
    need, who = {}, {}

    def add(c, q, nm):
        if q > 0:
            need[c] = need.get(c, 0.0) + q
            who.setdefault(c, [])
            if nm not in who[c]:
                who[c].append(nm)
    for b in bot_dirs().values():
        cfg = b.get("cfg") or {}
        k = str(cfg.get("api_key") or "").strip()
        if cfg.get("is_demo") or not k or not _pk_same(wid, _gd_wid(k)):
            continue
        st = _safe(load_json, paths_of(b)[0], default={}) or {}
        cp = float(PX.get(b.get("symbol")) or st.get("current_price") or 0)
        nm = os.path.basename(str(b["dir"]).rstrip("/\\")) or b.get("symbol")
        for src in ((_safe(_gd_free_claims, b, st, default={}) or {}), (_safe(_pk_future, b, st, cp, default={}) or {})):
            for c, q in src.items():
                add(c, float(q or 0), nm)
    try:
        ast = acc_state() or {}
        for a in acc_cfgs() or []:
            if not _pk_same(wid, acc_wid(a) or ""):
                continue
            e = ast.get(a.get("id")) or {}
            bs, qs = (str(a.get("symbol") or "").split("-") + ["USDT"])[:2]
            nm = "🪙 " + str(a.get("name") or a.get("symbol") or "")
            add(bs.upper(), float(e.get("coin") or 0), nm)
            add(qs.upper(), float(e.get("pending") or 0) + float(e.get("pool") or 0), nm)
    except Exception:
        pass
    try:
        for q in sorted(set(need) | {"USDT", "USDC"}):
            add(q, float(_cw_held(wid, q) or 0), "⏳ وقف شراء مؤقت")
    except Exception:
        pass
    return need, who


_PK_OUT = []


def _pk_note(c, kind, text, sym=None):
    """الإشعار ينتظر حتى يُفك القفل (لا شبكة والقفل ممسوك)"""
    _PK_OUT.append((sym or (f"{c}-USDT" if c not in STABLE_CCY else c), text))


def _pk_flush():
    while _PK_OUT:
        try:
            s_, t_ = _PK_OUT.pop(0)
        except IndexError:
            break
        _earn_notify(s_, t_)


def _pk_log(P, op, ok, msg):
    P["log"].insert(0, {"t": time.time(), "w": op.get("w"), "ccy": op.get("ccy"), "kind": op.get("kind"), "amt": op.get("amt"),
                        "usd": op.get("usd"), "ok": bool(ok), "msg": str(msg)[:300]})
    del P["log"][PARK_LOG_N:]


def _pk_ev(P, wid, ccy, q, oid):
    """دليل للرقابة: هذا التحويل منّا (يُطابَق مع حركة الحساب فلا يطلع «سحب» ولا فرق يحتاج اعتماداً)"""
    L = P["ev"].setdefault(wid, [])
    L.append({"ccy": ccy, "q": round(float(q), 12), "t": time.time(), "id": oid, "bill": ""})
    cut = time.time() - 2 * 86400
    P["ev"][wid] = [e for e in L if float(e.get("t") or 0) > cut][-200:]


def _pk_ev_drop(P, wid, oid):
    P["ev"][wid] = [e for e in (P["ev"].get(wid) or []) if e.get("id") != oid]


def park_bill_ours(wid, ccy, q, ts_ms, bill_id):
    """🛡️ الرقابة تسأل: حركة الحساب هذه (تحويل) من الركن التلقائي؟ ⇒ تُعلَّم مستعملة"""
    try:
        q, ts = float(q), float(ts_ms) / 1000.0
    except Exception:
        return False
    with _PK_LOCK:
        P = _pk_load()
        for e in P["ev"].get(wid) or []:
            if e.get("ccy") != ccy or (e.get("bill") and e.get("bill") != bill_id):
                continue
            eq = float(e.get("q") or 0)
            if eq * q <= 0 or abs(abs(eq) - abs(q)) > max(1e-8, 0.002 * abs(eq)):
                continue
            if not (float(e["t"]) - 300 <= ts <= float(e["t"]) + 6 * 3600):
                continue
            if e.get("bill") != bill_id:
                e["bill"] = bill_id
                _pk_save()
            return True
    return False


def _park_cover(wid, q, gap):
    """💵 مراقبة الدولار ترى نقصاً: الركن يعمل والدولار في Earn ⇒ يُسحب الآن (بدل وقف الشراء) · True = يغطي النقص"""
    try:
        if not park_cfg()["on"]:
            return False
        w = _pk_wallets().get(wid)
        if not w:
            return False
        fx = sum(float(it.get("amt") or 0) for it in ((WEARN.get(w["name"]) or {}).get("flex") or []) if str(it.get("ccy") or "").upper() == q)
        now = time.time()
        with _PK_LOCK:
            P = _pk_load()
            S = P["coins"].get(f"{wid}|{q}") or {}
            if now < float(S.get("fail") or 0):
                return False
            if any(o.get("wid") == wid and o.get("ccy") == q and o.get("kind") == "pull" for o in P["ops"]):
                return True
        if fx * _earn_px(q) < 1:
            return False
        PARK_URGENT[(wid, q)] = {"t": now, "gap": max(0.0, float(gap or 0))}
        _PK_WAKE.set()
        return fx >= max(0.0, float(gap or 0)) * 0.999
    except Exception:
        return False


def _pk_scan_short(wid, now):
    """سطر «ما يكفي» جديد في سجل بوت على هذه المحفظة ⇒ العملة التي نقصت (الدولار · أو عملته لو ذكرها البيع)"""
    out = {}
    with _PK_LOCK:
        S = _pk_load()["scan"]
        last = float(S.get(wid) or 0)
    if now - last < 55:
        return out
    if last <= 0:
        with _PK_LOCK:
            _pk_load()["scan"][wid] = now
        return out                                         # أول فحص: نبدأ العد من الآن (لا أسطر قديمة)
    newest = last
    for b in bot_dirs().values():
        cfg = b.get("cfg") or {}
        k = str(cfg.get("api_key") or "").strip()
        if cfg.get("is_demo") or not k or not _pk_same(wid, _gd_wid(k)):
            continue
        base, quote = (str(b.get("symbol") or "").split("-") + ["USDT"])[:2]
        for e in (_safe(load_json, paths_of(b)[1], default=[]) or [])[:25]:
            if not isinstance(e, dict):
                continue
            try:
                t = time.mktime(time.strptime(str(e.get("time") or "")[:19], "%Y-%m-%d %H:%M:%S"))
            except Exception:
                continue
            if t <= last or now - t > 3600:
                continue
            m = str(e.get("msg") or "")
            if any(x in m for x in _CW_FEED):
                c = base if ("Insufficient" in m and base in m and quote not in m) else quote
                out[c] = max(out.get(c, 0.0), 0.0)
                newest = max(newest, t)
    with _PK_LOCK:
        _pk_load()["scan"][wid] = max(newest, now - 1)
    return out


def _pk_flex(name, c):
    return sum(float(it.get("amt") or 0) for it in ((WEARN.get(name) or {}).get("flex") or []) if str(it.get("ccy") or "").upper() == c)


def _pk_fund(name, c):
    return sum(float(it.get("amt") or 0) for it in ((WEARN.get(name) or {}).get("fund") or []) if str(it.get("ccy") or "").upper() == c)


def _pk_read(keys, c):
    """قراءة مباشرة عند ضياع رد فقط: (التمويل، Earn المرن) لهذه العملة — None لو تعذّرت"""
    fu = fx = None
    try:
        r = _okx_get(f"/api/v5/asset/balances?ccy={c}", *keys)
        if r is not None and str(r.get("code")) == "0":
            fu = sum(float(d.get("bal") or 0) for d in (r.get("data") or []) if str(d.get("ccy") or "").upper() == c)
        r = _okx_get(f"/api/v5/finance/savings/balance?ccy={c}", *keys)
        if r is not None and str(r.get("code")) == "0":
            fx = sum(float(d.get("amt") or 0) for d in (r.get("data") or []) if str(d.get("ccy") or "").upper() == c)
    except Exception:
        pass
    return fu, fx


def _pk_xfer_state(keys, cid):
    try:
        r = _okx_get(f"/api/v5/asset/transfer-state?clientId={cid}&type=0", *keys)
        if r is not None and str(r.get("code")) == "0":
            d = (r.get("data") or [])
            return str((d[0] or {}).get("state") or "") if d else "none"
    except Exception:
        pass
    return ""


def _pk_new_op(P, wid, w, c, kind, amt, why, px):
    op = {"id": "pk" + _sc.token_hex(5), "wid": wid, "w": w["name"], "ccy": c, "kind": kind, "amt": _pk_amt(amt),
          "usd": round(float(amt) * px, 2), "stage": "xfer" if kind == "park" else "redeem", "t": time.time(), "t_stage": time.time(),
          "why": str(why)[:300], "fund0": _pk_fund(w["name"], c), "flex0": _pk_flex(w["name"], c), "tries": 0, "unsure": False,
          "cid": "hp" + _sc.token_hex(12)}
    P["ops"].append(op)
    _pk_save()
    return op


def _pk_done(P, op, ok, msg, note=None):
    P["ops"] = [o for o in P["ops"] if o.get("id") != op.get("id")]
    P["last"].setdefault(op["wid"], {})["moved"] = time.time()
    k = f"{op['wid']}|{op['ccy']}"
    S = P["coins"].setdefault(k, {})
    if ok and op["kind"] == "park":
        S.update(parked=True, t_park=time.time())
        S.setdefault("st", "on")
        S.pop("refuse", None)
    if not ok:
        n = int(S.get("refuse") or 0) + 1
        S["refuse"] = n
        S["fail"] = time.time() + min(7 * 86400, (PARK_FAIL_COOL if op["kind"] == "park" else 3600) * 2 ** (n - 1))
    _pk_log(P, op, ok, msg)
    _pk_save()
    WEARN_FORCE["v"] = True                     # قراءة Earn جديدة بالجولة القادمة (قبل أي قرار ثانٍ)
    if note:
        _pk_note(op["ccy"], op["kind"], note)


def _pk_step(op, keys, now):
    """خطوة واحدة (أو اثنتان متتاليتان) من حركة محفوظة · الرد الضائع يُحسم من المنصة قبل أي إرسال ثانٍ ·
    الإعادة والتحقق بمهلة (لا طلب كل 30 ثانية)"""
    if now < float(op.get("t_next") or 0):
        return
    try:
        _pk_step0(op, keys, now)
    finally:
        _pk_flush()


def _pk_step0(op, keys, now):
    c, amt = op["ccy"], op["amt"]
    q = float(amt)
    tol = max(1e-8, 0.02 * q)
    with _PK_LOCK:
        P = _pk_load()
    if now - float(op.get("t") or now) > 3 * 86400:
        with _PK_LOCK:
            _pk_done(P, op, False, "انتهت مهلة الحركة (3 أيام) — راجع حساب التمويل في المنصة",
                     f"⚠️ حركة Earn لم تكتمل — {c}: {amt} · راجع حساب التمويل في المنصة")
        return
    for _ in range(3):
        st_ = op["stage"]
        if st_ in ("xfer", "back", "xfer_in"):
            to_trade = st_ != "xfer"
            if op.get("unsure"):
                s = _pk_xfer_state(keys, op["cid"])
                if s == "pending" or (s == "" and now - float(op["t_stage"]) < 600):
                    op["t_next"] = now + 60
                    return                                   # جارٍ أو ما انقرأت حالته بعد — نسأل بعد دقيقة
                if s == "success":
                    moved = True
                elif s in ("failed", "none"):
                    moved = False                            # لا سجل بهذا الرقم ⇒ لم يُنفَّذ
                else:                                        # الحالة لا تُقرأ ⇒ الرصيد يشهد (التمويل لا يلمسه أي بوت)
                    fu, fx = _pk_read(keys, c)
                    if fu is None:
                        op["t_next"] = now + 120
                        return
                    if to_trade:
                        moved = fu <= float(op["fund0"]) + tol and (st_ == "back" or fx is None or fx <= float(op["flex0"]) - q + tol)
                    else:
                        moved = fu >= float(op["fund0"]) + q - tol
                with _PK_LOCK:
                    op["unsure"] = False
                    if moved:
                        _pk_advance(P, op, st_)
                    else:
                        _pk_ev_drop(P, op["wid"], op["id"] + ":" + st_)
                        op["cid"] = "hp" + _sc.token_hex(12)  # ما وصل ⇒ رقم جديد للمحاولة (الرصيد يشهد أنه لم ينتقل)
                        if st_ == "xfer":
                            _pk_done(P, op, False, "التحويل لم يصل — لم يتغير شيء")
                            return
                    _pk_save()
                if op not in P["ops"]:
                    return
                continue
            body = {"ccy": c, "amt": amt, "from": "6" if to_trade else "18", "to": "18" if to_trade else "6", "type": "0", "clientId": op["cid"]}
            with _PK_LOCK:
                _pk_ev(P, op["wid"], c, q if to_trade else -q, op["id"] + ":" + st_)
                _pk_save()
            r = _okx_post("/api/v5/asset/transfer", body, *keys)
            with _PK_LOCK:
                if r is None:
                    op.update(unsure=True, t_stage=now)
                    _pk_save()
                    return
                if str(r.get("code")) != "0":
                    _pk_ev_drop(P, op["wid"], op["id"] + ":" + st_)
                    why = okx_errmsg(r)
                    if st_ == "xfer":
                        _pk_done(P, op, False, "رفضت المنصة التحويل: " + why, f"⚠️ تعذّر ركن {c} في Earn — {why}\nلا شيء تغيّر · تُعاد المحاولة بعد 12 ساعة")
                        return
                    op["tries"] = int(op.get("tries") or 0) + 1
                    if now - float(op["t_stage"]) > 1800 or op["tries"] > 60:
                        _pk_done(P, op, False, "تعذّر إرجاع العملة إلى التداول: " + why,
                                 f"⚠️ تعذّر نقل {amt} {c} من حساب التمويل إلى التداول — {why}\nهي في حساب التمويل الآن · انقلها من المنصة إن احتاجها بوت")
                    else:
                        op["cid"] = "hp" + _sc.token_hex(12)
                        op["t_next"] = now + 120
                        _pk_save()                          # السحب ما وصل التمويل بعد ⇒ نعيد بعد دقيقتين
                    return
                _pk_advance(P, op, st_)
                _pk_save()
            if op not in P["ops"]:
                return
            continue
        if st_ in ("buy", "redeem"):
            buy = st_ == "buy"
            if op.get("unsure"):
                if now - float(op["t_stage"]) < 45:
                    op["t_next"] = float(op["t_stage"]) + 45
                    return                                   # المنصة تحتاج ثوانٍ لتظهر الحركة في الرصيد
                fu, fx = _pk_read(keys, c)
                if fu is None or fx is None:
                    if now - float(op["t_stage"]) < 900:
                        op["t_next"] = now + 120
                        return
                    fu = fu if fu is not None else float(op["fund0"])
                    fx = fx if fx is not None else float(op["flex0"])
                with _PK_LOCK:
                    op["unsure"] = False
                    if buy:
                        if fu >= float(op["fund0"]) + q - tol:        # ما زالت في التمويل ⇒ الشراء لم يحصل (الشراء يخصم فوراً)
                            if int(op.get("tries") or 0) < 1:
                                op["tries"] = 1
                            else:
                                op.update(stage="back", cid="hp" + _sc.token_hex(12), t_stage=now)
                        else:
                            _pk_advance(P, op, "buy")
                    else:
                        if fu >= float(op["fund0"]) + q - tol or (fx is not None and fx <= float(op["flex0"]) - q + tol):
                            _pk_advance(P, op, "redeem")
                        elif int(op.get("tries") or 0) >= 2:
                            _pk_done(P, op, False, "السحب من Earn لم يحصل")
                        else:
                            op["tries"] = int(op.get("tries") or 0) + 1
                    _pk_save()
                if op not in P["ops"]:
                    return
                continue
            body = {"ccy": c, "amt": amt, "side": "purchase" if buy else "redempt"}
            if buy:
                body["rate"] = "0.01"                          # أقل سعر إقراض (1%) ⇒ تُقرَض دائماً بسعر السوق
            r = _okx_post("/api/v5/finance/savings/purchase-redempt", body, *keys)
            with _PK_LOCK:
                if r is None:
                    op.update(unsure=True, t_stage=now)
                    _pk_save()
                    return
                if str(r.get("code")) != "0":
                    why = okx_errmsg(r)
                    if buy:
                        op.update(stage="back", cid="hp" + _sc.token_hex(12), t_stage=now, err=why)
                        _pk_save()
                        continue                                # الشراء رُفض ⇒ العملة ترجع للتداول الآن
                    _pk_done(P, op, False, "رفضت المنصة السحب من Earn: " + why,
                             f"⚠️ تعذّر سحب {c} من Earn — {why}\nالبوتات قد تنتظر الرصيد · تُعاد المحاولة بعد 12 ساعة أو اسحب من المنصة")
                    return
                _pk_advance(P, op, st_)
                _pk_save()
            if op not in P["ops"]:
                return
            continue
        return


def _pk_advance(P, op, st_):
    """انتهت خطوة بنجاح ⇒ التالية أو الإغلاق مع الإشعار"""
    c, amt, usd = op["ccy"], op["amt"], op.get("usd") or 0
    now = time.time()
    if st_ == "xfer":
        op.update(stage="buy", t_stage=now, tries=0)
    elif st_ == "buy":
        _pk_done(P, op, True, "رُكنت في Earn المرن", f"🅿️ ركن تلقائي — {c}: {amt} (≈ {usd:.2f}$) من التداول إلى Earn المرن\n{op.get('why') or ''}".strip())
    elif st_ == "redeem":
        op.update(stage="xfer_in", t_stage=now, tries=0, cid="hp" + _sc.token_hex(12))
    elif st_ == "xfer_in":
        _pk_done(P, op, True, "عادت إلى التداول", f"↩️ سحب تلقائي — {c}: {amt} (≈ {usd:.2f}$) من Earn إلى التداول\n{op.get('why') or ''}".strip())
    elif st_ == "back":
        _pk_done(P, op, False, "رفضت المنصة الشراء في Earn — عادت العملة إلى التداول: " + str(op.get("err") or ""),
                 f"⚠️ لم تقبل المنصة ركن {c} في Earn — {op.get('err') or ''}\nعادت إلى حساب التداول كما كانت · تُعاد المحاولة لاحقاً")


def _pk_wallet(wid, w, cf, now):
    """🅿️ قرار محفظة واحدة من الأرقام المقروءة أصلاً ⇒ حركة واحدة على الأكثر"""
    name = w["name"]
    E = WEARN.get(name) or {}
    tb, te = float(WDET_T.get(name) or 0), float(E.get("t") or 0)
    with _PK_LOCK:
        P = _pk_load()
        L = P["last"].setdefault(wid, {})
        moved = float(L.get("moved") or 0)
    if now - tb > PARK_FRESH or now - te > PARK_EARN_FRESH or "flex" in (E.get("err") or {}):
        return None                                        # أرقام قديمة أو Earn مرفوض ⇒ لا قرار
    if tb <= moved or te <= moved:
        return None                                        # ننتظر قراءة بعد آخر حركة
    full = now - float(L.get("full") or 0) >= PARK_EVERY
    urg = {c: float(v.get("gap") or 0) for (wd, c), v in list(PARK_URGENT.items()) if wd == wid and now - float(v.get("t") or 0) < 900}
    for c, g in _pk_scan_short(wid, now).items():
        urg[c] = max(urg.get(c, 0.0), g)
    need, who = _pk_needs(wid)
    trade = {str(d.get("ccy") or "").upper(): d for d in (WDET.get(name) or [])}
    flex = {}
    for it in E.get("flex") or []:
        cc = str(it.get("ccy") or "").upper()
        flex[cc] = flex.get(cc, 0.0) + float(it.get("amt") or 0)
    k_, lo_, hi_ = cf["keep"] / 100.0, cf["low"] / 100.0, cf["high"] / 100.0
    cand = []
    stops = []
    pxs = {c: _earn_px(c) for c in set(trade) | set(flex)}
    rated = {c: _earn_apr_of(c) is not None for c in pxs}
    with _PK_LOCK:
        C = P["coins"]
        for c in sorted(pxs):
            px = pxs[c]
            if not (px > 0):
                continue
            d = trade.get(c) or {}
            av = max(0.0, float(d.get("bal") or 0))
            tot = max(float(d.get("tot") or 0), av)
            fx = flex.get(c, 0.0)
            total = (tot + fx) * px
            key = f"{wid}|{c}"
            S = C.setdefault(key, {})
            nd = float(need.get(c) or 0)
            tgt = nd * (1 + k_)
            if S.get("st") == "floor":
                if fx * px >= 1 and now >= float(S.get("fail") or 0):
                    cand.append((0, "pull", c, fx, px, f"توقف الركن تحت حدك — يعود كل ما في Earn ({fx:.8g} {c}) إلى التداول"))
                continue
            if total <= cf["floor"]:
                if S.get("parked") and not S.get("ack"):
                    S.update(st="floor", t_st=now)
                    stops.append((c, total, fx, px))
                    if fx * px >= 1:
                        cand.append((0, "pull", c, fx, px, f"مجموع {c} ≈ {total:.2f}$ وصل حدك {cf['floor']:g}$ — يعود كله إلى التداول ويتوقف ركنه حتى توافق"))
                continue
            if S.get("ack"):
                S.pop("ack", None)                         # ارتفعت فوق الحد ⇒ الحد يعمل من جديد
            if total < PARK_SMALL_USD or now < float(S.get("fail") or 0):
                continue
            short = av < nd
            band = av < tgt and av < nd * (1 + lo_)
            hot = c in urg and now - float(S.get("t_pull") or 0) >= 600
            if fx > 0 and (band or hot):
                gap = max(tgt - av, urg.get(c, 0.0) * 1.2, (25.0 / px) if (hot and not band) else 0.0)
                amt = min(fx, max(gap, PARK_MIN_USD / px))
                S["t_pull"] = now
                if amt * px >= PARK_MIN_USD or (short and amt * px >= 0.5) or hot:
                    nm = "، ".join((who.get(c) or [])[:4])
                    cand.append((1 if (short or c in urg) else 2, "pull", c, amt, px,
                                 (f"الحر {av:.8g} {c} " + (f"أقل من حاجة البوتات {nd:.8g}" if short else f"نزل إلى حدود حاجة البوتات {nd:.8g} + {cf['low']:g}%")
                                  + f" ⇒ يعود إلى {tgt:.8g} (+{cf['keep']:g}%)" + (f" · {nm}" if nm else ""))))
                continue
            if full and S.get("st") != "user" and av > 0 and (nd <= 0 or av >= nd * (1 + hi_)):
                if now - float(S.get("t_park") or 0) < PARK_COOL:
                    continue
                if not rated.get(c):
                    continue                                # لا منتج Earn مرن معروف لهذه العملة
                amt = av - tgt
                if amt * px >= PARK_MIN_USD:
                    cand.append((3, "park", c, amt, px, (f"يبقى في التداول {tgt:.8g} {c} = حاجة البوتات {nd:.8g} + {cf['keep']:g}%" if nd > 0
                                                          else f"لا يستعملها أي بوت — يبقى في التداول 0")))
        if full:
            L["full"] = now
        _pk_save()
    for c, total, fx, px in stops:
        _pk_note(c, "stop", f"⏸️ توقف الركن التلقائي — {c}: مجموعها ≈ {total:.2f}$ (التداول + Earn) وصل حدك {cf['floor']:g}$\n"
                            + (f"يعود ما في Earn ({fx:.8g} {c}) إلى التداول · " if fx * px >= 1 else "")
                            + "لا يُركن بعد إلا بموافقتك (▶️ في 🏦 Earn) — حتى لو ارتفعت قيمتها")
    _pk_flush()
    if not cand:
        return None
    cand.sort(key=lambda t: (t[0], -t[3] * t[4]))
    pr, kind, c, amt, px, why = cand[0]
    with _PK_LOCK:
        op = _pk_new_op(P, wid, w, c, kind, amt, why, px)
        for k in [k for k in PARK_URGENT if k[0] == wid and k[1] == c]:
            PARK_URGENT.pop(k, None)
    _pk_step(op, w["keys"], now)
    return op


def park_tick(now=None):
    """🅿️ جولة: الحركات المعلّقة أولاً (تكمل حتى لو انطفأ الركن) ⇒ ثم قرار كل محفظة"""
    now = time.time() if now is None else now
    W = _pk_wallets()
    with _PK_LOCK:
        ops = [dict(o) for o in _pk_load()["ops"]]
    busy = set()
    for o in ops:
        w = W.get(o.get("wid"))
        busy.add(o.get("wid"))
        if not w:
            continue
        with _PK_LOCK:
            live = next((x for x in _pk_load()["ops"] if x.get("id") == o.get("id")), None)
        if live:
            _pk_step(live, w["keys"], now)
    cf = park_cfg()
    if not cf["on"]:
        return
    _safe(_pk_uid_round, now, default=None)
    for wid, w in W.items():
        with _PK_LOCK:
            if any(x.get("wid") == wid for x in _pk_load()["ops"]):
                continue
        _safe(_pk_wallet, wid, w, cf, now, default=None)


def park_loop():
    while True:
        try:
            park_tick()
        except Exception as ex:
            try:
                log_event(f"⚠️ [الركن] {type(ex).__name__}")
            except Exception:
                pass
        _PK_WAKE.wait(PARK_TICK)
        _PK_WAKE.clear()


def park_view(now=None):
    """🅿️ للعرض: الإعدادات · كل عملة (حاجة البوتات · الحر · في Earn · المجموع · الحالة) · الحركات المعلّقة · آخر الحركات"""
    now = time.time() if now is None else now
    cf = park_cfg()
    W = _pk_wallets()
    rows = []
    with _PK_LOCK:
        P = _pk_load()
        C = {k: dict(v) for k, v in P["coins"].items()}
        ops = [{k: o.get(k) for k in ("w", "ccy", "kind", "amt", "usd", "stage", "t", "unsure")} for o in P["ops"]]
        log = list(P["log"][:20])
    for wid, w in W.items():
        name = w["name"]
        need, who = _safe(_pk_needs, wid, default=({}, {})) or ({}, {})
        trade = {str(d.get("ccy") or "").upper(): d for d in (WDET.get(name) or [])}
        flex = {}
        for it in (WEARN.get(name) or {}).get("flex") or []:
            cc = str(it.get("ccy") or "").upper()
            flex[cc] = flex.get(cc, 0.0) + float(it.get("amt") or 0)
        for c in sorted(set(trade) | set(flex) | {k.split("|", 1)[1] for k in C if k.startswith(wid + "|")}):
            px = _earn_px(c)
            d = trade.get(c) or {}
            av = max(0.0, float(d.get("bal") or 0))
            tot = max(float(d.get("tot") or 0), av)
            fx = flex.get(c, 0.0)
            S = C.get(f"{wid}|{c}") or {}
            total = (tot + fx) * px
            if total < 1 and not S:
                continue
            st = S.get("st") if S.get("st") in ("floor", "user") else ("on" if S.get("parked") else "new")
            rows.append({"wid": wid, "w": name, "ccy": c, "px": px, "free": round(av, 10), "trade": round(tot, 10), "earn": round(fx, 10),
                         "total_usd": round(total, 2), "need": round(float(need.get(c) or 0), 10), "who": (who.get(c) or [])[:6],
                         "st": st, "ack": bool(S.get("ack")), "small": total < PARK_SMALL_USD, "below": total <= cf["floor"],
                         "fail": float(S.get("fail") or 0) > now, "t_park": S.get("t_park"), "rate": _earn_apr_of(c)})
    rows.sort(key=lambda r: (r["w"], -r["total_usd"]))
    return {"cfg": cf, "rows": rows, "ops": ops, "log": log, "small": PARK_SMALL_USD, "min": PARK_MIN_USD, "drop": round(PARK_DROP * 100)}


def park_do(data):
    """🅿️ الإعدادات · ▶️ استئناف عملة · ⏸️ إيقاف ركن عملة · ↩️ أرجع الكل الآن"""
    a = str(data.get("act") or "")
    if a == "cfg":
        c = app_cfg()
        p = c.get("park") if isinstance(c.get("park"), dict) else {}
        if "on" in data:
            p["on"] = bool(data.get("on"))
        nums = {}
        for k in ("keep", "low", "high", "floor"):
            if k in data:
                try:
                    v = float(data.get(k))
                except Exception:
                    return {"ok": False, "msg": "أدخل أرقاماً فقط"}
                if not math.isfinite(v):
                    return {"ok": False, "msg": "أدخل أرقاماً فقط"}
                nums[k] = v
        kp, lw, hg = nums.get("keep", float(p.get("keep", 20))), nums.get("low", float(p.get("low", 10))), nums.get("high", float(p.get("high", 30)))
        if not (0 <= lw < kp < hg <= 600):
            return {"ok": False, "msg": "يجب أن يكون: حد السحب < الإبقاء < حد الركن (مثل 10 < 20 < 30)"}
        if "floor" in nums and not (PARK_SMALL_USD <= nums["floor"] <= 1e7):
            return {"ok": False, "msg": f"الحد الأدنى للعملة {PARK_SMALL_USD:g}$ على الأقل"}
        p.update({k: round(v, 4) for k, v in nums.items()})
        c["park"] = p
        save_app_cfg(c)
        _PK_WAKE.set()
        cf = park_cfg()
        return {"ok": True, "cfg": cf, "msg": ("🅿️ الركن التلقائي يعمل" if cf["on"] else "🅿️ الركن التلقائي متوقف — لا حركات جديدة") + " · حُفظت الإعدادات"}
    wid, ccy = str(data.get("wid") or ""), str(data.get("ccy") or "").upper()
    W = _pk_wallets()
    if wid not in W or not re.fullmatch(r"[A-Z0-9]{1,15}", ccy):
        return {"ok": False, "msg": "محفظة أو عملة غير معروفة"}
    with _PK_LOCK:
        P = _pk_load()
        S = P["coins"].setdefault(f"{wid}|{ccy}", {})
        if a == "resume":
            name = W[wid]["name"]
            d = next((x for x in (WDET.get(name) or []) if str(x.get("ccy") or "").upper() == ccy), {}) or {}
            total = (max(float(d.get("tot") or 0), float(d.get("bal") or 0)) + _pk_flex(name, ccy)) * _earn_px(ccy)
            below = total <= park_cfg()["floor"]
            S.update(st="on", t_st=time.time(), ack=below)
            S.pop("fail", None)
            S.pop("refuse", None)
            _pk_save()
            _PK_WAKE.set()
            return {"ok": True, "msg": f"▶️ عاد ركن {ccy}" + (" — مجموعها تحت الحد الآن، فالحد معلّق حتى ترتفع فوقه مرة" if below else "")}
        if a == "stop":
            S.update(st="user", t_st=time.time())
            _pk_save()
            return {"ok": True, "msg": f"⏸️ أُوقف ركن {ccy} — يبقى السحب عند حاجة البوتات"}
        if a == "pull_all":
            if any(o.get("wid") == wid for o in P["ops"]):
                return {"ok": False, "msg": "حركة جارية في هذه المحفظة — انتظر انتهاءها"}
            fx = _pk_flex(W[wid]["name"], ccy)
            if fx <= 0:
                return {"ok": False, "msg": f"لا يوجد {ccy} في Earn المرن"}
            op = _pk_new_op(P, wid, W[wid], ccy, "pull", fx, "بطلبك من 🏦 Earn", _earn_px(ccy))
    if a == "pull_all":
        _pk_step(op, W[wid]["keys"], time.time())
        return {"ok": True, "msg": f"↩️ يعود {ccy} من Earn إلى التداول الآن — يصلك إشعار حين يكتمل"}
    return {"ok": False, "msg": "طلب غير معروف"}
'''

JS = r'''/* 🅿️ v3.36.82: الركن التلقائي في Earn المرن — داخل نافذة 🏦 Earn */
function parkHtml(r){const P=r.park||{},C=P.cfg||{},R=P.rows||[],O=P.ops||[],G=P.log||[];
  const stl={on:'🟢 يُركن',new:'⚪ لم يُركن بعد',floor:'⏸️ متوقف تحت الحد',user:'⏸️ أوقفته أنت'};
  const kd={park:'🅿️ ركن',pull:'↩️ سحب'};
  let h=`<div class="panel" style="margin-top:12px"><div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap"><b style="font-size:13px">🅿️ الركن التلقائي في Earn المرن</b>
    <button class="${C.on?'on ':''}pkon" onclick="parkSet({on:${!C.on}})">${C.on?'✅ يعمل — اضغط للإيقاف':'⛔ متوقف — اضغط للتشغيل'}</button></div>
   <p class="sthelp" style="margin:6px 0">يترك في حساب التداول <b>حاجة البوتات + ${+C.keep}%</b> لكل عملة وللدولار، ويركن الزائد في Earn المرن ليربح.
    الحاجة = ما تمسكه البوتات حراً + ما ستشتريه (أو تبيعه) إذا تحرك السعر ضدها ${P.drop||15}%.
    إذا نزل الحر إلى الحاجة + ${+C.low}% يعود الفرق من Earn فوراً · وإذا زاد إلى الحاجة + ${+C.high}% يُركن الزائد (مرة كل 12 ساعة لكل عملة على الأكثر).
    لا حركة أقل من ${P.min||10}$ · عملة مجموعها أقل من ${P.small||25}$ لا تُلمس · عملة مجموعها (التداول + Earn) يصل <b>${+C.floor}$</b> تعود كلها إلى التداول ويتوقف ركنها حتى توافق ▶️.
    Earn المرن فقط — لا يلمس الثابت ولا أوامر البوتات · كل حركة طلبان فقط · يصلك إشعار مع كل ركن وسحب وتوقف.</p>
   <div class="pkset"><label>الإبقاء +<input id="pkKeep" type="number" min="1" max="300" step="1" value="${+C.keep}" class="ernin" dir="ltr">%</label>
    <label>السحب عند +<input id="pkLow" type="number" min="0" max="299" step="1" value="${+C.low}" class="ernin" dir="ltr">%</label>
    <label>الركن عند +<input id="pkHigh" type="number" min="2" max="600" step="1" value="${+C.high}" class="ernin" dir="ltr">%</label>
    <label>حد العملة<input id="pkFloor" type="number" min="${P.small||25}" step="5" value="${+C.floor}" class="ernin" dir="ltr">$</label>
    <button onclick="parkSet({keep:+$('#pkKeep').value,low:+$('#pkLow').value,high:+$('#pkHigh').value,floor:+$('#pkFloor').value})">💾 حفظ</button></div>`;
  if(O.length)h+=`<p style="font-size:11.5px;color:var(--amber);margin:8px 0 0">⏳ ${O.map(o=>`${kd[o.kind]||o.kind} ${gEsc(o.ccy)} ${o.amt} — ${o.unsure?'نتحقق من المنصة':'جارٍ'}`).join(' · ')}</p>`;
  const multi=new Set(R.map(x=>x.w)).size>1;
  if(R.length)h+=`<div style="display:flex;flex-direction:column;gap:6px;margin-top:10px">${R.map(x=>`<div class="ernr pkr st-${x.st}">
    <div class="ernr1">${coinTag(x.ccy)}<b>${gEsc(x.ccy)}</b>${multi?`<span class="ernmut">👛 ${gEsc(x.w)}</span>`:''}<span class="pkst">${x.small?'· أقل من '+(P.small||25)+'$ — لا يُلمس':(x.below&&x.st==='new'?'· تحت الحد — لا يُركن':stl[x.st]||'')}${x.ack?' · الحد معلّق':''}${x.fail?' · ⏳ ينتظر بعد رفض':''}</span>
     <b class="num ernv" dir="ltr">$${vaD(x.total_usd)}</b></div>
    <div class="ernr2">🤖 حاجة البوتات <span class="num" dir="ltr">${stN(x.need)}</span> · 🔄 حر <span class="num" dir="ltr">${stN(x.free)}</span> · 🏦 في Earn <span class="num" dir="ltr">${stN(x.earn)}</span>${x.rate!=null?` · ${(+x.rate).toFixed(2)}%`:''}</div>
    ${x.who&&x.who.length?`<div class="ernr2 ernmut">${x.who.map(gEsc).join(' · ')}</div>`:''}
    <div class="ernr2">${x.st==='floor'||x.st==='user'?`<button class="ernbtn" onclick="parkAct('resume','${x.wid}','${gEsc(x.ccy)}')">▶️ استئناف الركن</button>`:
      (!x.small?`<button class="ernbtn" onclick="parkAct('stop','${x.wid}','${gEsc(x.ccy)}')">⏸️ لا تركن هذه العملة</button>`:'')}
     ${+x.earn>0?`<button class="ernbtn" onclick="parkAct('pull_all','${x.wid}','${gEsc(x.ccy)}')">↩️ أرجع ما في Earn الآن</button>`:''}</div></div>`).join('')}</div>`;
  if(G.length)h+=`<details style="margin-top:10px"><summary style="cursor:pointer;font-size:12px">🧾 آخر الحركات (${G.length})</summary><div style="display:flex;flex-direction:column;gap:4px;margin-top:6px">${G.map(g=>
    `<div class="ernr2">${g.ok?'✅':'⚠️'} ${kd[g.kind]||g.kind} ${gEsc(g.ccy)} <span class="num" dir="ltr">${g.amt}</span> (≈ $${vaD(g.usd)}) · ${noteWhen(g.t)} · ${gEsc(g.msg)}</div>`).join('')}</div></details>`;
  return h+'</div>'}
async function parkSet(b){try{const r=await api('/api/park',Object.assign({act:'cfg'},b));toast(r.msg,r.ok)}catch(e){}openEarn()}
async function parkAct(a,w,c){try{const r=await api('/api/park',{act:a,wid:w,ccy:c});toast(r.msg,r.ok)}catch(e){}setTimeout(openEarn,a==='pull_all'?1500:0)}
'''

CSS = '''.pkset{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;font-size:12px}.pkset label{display:flex;gap:4px;align-items:center}
.pkon{padding:4px 10px;border-radius:9px;font-size:12px}.pkon.on{border-color:var(--green);color:var(--green)}
.pkst{font-size:11px;color:var(--mut2)}.pkr.st-on{border-color:rgb(var(--green-rgb)/.5)}.pkr.st-floor,.pkr.st-user{border-color:rgb(var(--amber-rgb)/.6)}
'''

R = [
    # ١ · وقت قراءة حساب التداول (الركن لا يقرر على أرقام قديمة)
    ('''            WDET[w.get("name", "")] = coins[:40]
''',
     '''            WDET[w.get("name", "")] = coins[:40]
            WDET_T[w.get("name", "")] = time.time()          # 🅿️ v3.36.82
'''),
    # ٢ · كود الركن بعد كرت Earn
    ('''def earn_do(data):''', SERVER.lstrip("\n") + '''

def earn_do(data):'''),
    ('''    return {"ok": True, "coins": out, "sums": sums, "cfg": earn_cfg(), "errs": errs, "t": t_last, "n_wallets": len(ws),''',
     '''    return {"ok": True, "coins": out, "sums": sums, "cfg": earn_cfg(), "errs": errs, "t": t_last, "n_wallets": len(ws),
            "park": _safe(park_view, now, default=None),'''),
    # ٣ · المسار
    ('''        if path == "/api/earn":                           # 🏦 v3.36.82: إعدادات كرت Earn والفتات (لا أوامر)''',
     '''        if path == "/api/park":                           # 🅿️ v3.36.82: الركن التلقائي (إعدادات · ▶️ · ⏸️ · ↩️)
            try:
                return self._json(park_do(data))
            except Exception as ex:
                return self._json({"ok": False, "msg": f"تعذّر: {type(ex).__name__}"})
        if path == "/api/earn":                           # 🏦 v3.36.82: إعدادات كرت Earn والفتات (لا أوامر)'''),
    # ٤ · الحلقة
    ('''        threading.Thread(target=notes_remind_loop, daemon=True).start()   # ⏰ v3.36.82: تذكير الملاحظات''',
     '''        threading.Thread(target=notes_remind_loop, daemon=True).start()   # ⏰ v3.36.82: تذكير الملاحظات
        threading.Thread(target=park_loop, daemon=True).start()           # 🅿️ v3.36.82: الركن التلقائي في Earn (متوقف حتى يشغّله المالك)'''),
    # ٥ · مراقبة الدولار: النقص يُسحب من Earn بدل وقف الشراء ورسالة النفاد
    ('''                    short = (un < u or bool(rj)) and i.get("alive")''',
     '''                    short = (un < u or bool(rj)) and i.get("alive")
                    if short and _park_cover(wid, q, u - un):     # 🅿️ v3.36.82: الدولار مركون في Earn ⇒ يعود الآن (لا وقف شراء)
                        short = False'''),
    ('''    if mn > 0 and un < mn:
        rec.pop("ok_since", None)''',
     '''    if mn > 0 and un < mn and _park_cover(wid, q, mn - un):
        return                                          # 🅿️ v3.36.82: الدولار في Earn يعود الآن — لا رسالة نفاد
    if mn > 0 and un < mn:
        rec.pop("ok_since", None)'''),
    # ٦ · الرقابة: تحويلات الركن معروفة ⇒ لا «سحب» ولا فرق للاعتماد
    ('''            t = str(x.get("type") or "")
            if t == "1":
                txt = f"🏦 تحويل {'داخل للحساب' if q > 0 else 'خارج من الحساب'} {q:+.8g} {ccy}"''',
     '''            t = str(x.get("type") or "")
            if t == "1" and _safe(park_bill_ours, wid, ccy, q, x.get("ts") or 0, str(x.get("billId") or ""), default=False):
                new_ev.append({"ccy": ccy, "q": q, "ts": int(x.get("ts") or 0), "id": "park:" + bid,
                               "txt": f"🅿️ ركن Earn تلقائي {q:+.8g} {ccy}"})      # 🅿️ v3.36.82: من اللوحة نفسها ⇒ بلا حدث ولا فرق
                continue
            if t == "1":
                txt = f"🏦 تحويل {'داخل للحساب' if q > 0 else 'خارج من الحساب'} {q:+.8g} {ccy}"'''),
    ('''            for e in new_ev:
                if e["ccy"] == ccy:
                    c["pev"].append({k: e[k] for k in ("q", "ts", "id", "txt")})
            c["pev"] = c["pev"][-40:]''',
     '''            for e in new_ev:
                if e["ccy"] == ccy and str(e.get("id") or "").startswith("park:"):
                    if info.get("mode") not in ("dca", "mixed") and not info.get("inflight"):    # 🅿️ v3.36.82: الركن نقل رصيدك الحر ⇒ المتوقَّع يتحرك معه
                        c["adj"] = round(float(c.get("adj") or 0.0) + float(e["q"]), 12)
                        _gd_hist(c, "park", float(e["q"]), note=e["txt"], by="🅿️ الركن التلقائي", px=float(info.get("px") or 0))
                    continue
                if e["ccy"] == ccy:
                    c["pev"].append({k: e[k] for k in ("q", "ts", "id", "txt")})
            c["pev"] = c["pev"][-40:]'''),
    ('''const kl={accept:'✅ اعتماد',auto:'🤖 تلقائي',reset:'♻️ تصفير',migrate:'🔧 ترحيل',book:'🤖 مطابقة التنفيذات'};''',
     '''const kl={accept:'✅ اعتماد',auto:'🤖 تلقائي',reset:'♻️ تصفير',migrate:'🔧 ترحيل',book:'🤖 مطابقة التنفيذات',park:'🅿️ ركن Earn'};'''),
    # ٧ · الواجهة
    ('''/* 🏦 v3.36.82: كرت Earn — كل العملات من كل المحافظ في كرت واحد''', JS + '''/* 🏦 v3.36.82: كرت Earn — كل العملات من كل المحافظ في كرت واحد'''),
    ('''   ${G('🔊 الأصوات — لهذا الجهاز',''',
     '''   ${G('🏦 Earn',L('🏦','Earn والركن التلقائي','openEarn()','كل عملاتك في Earn · ربح اليوم والشهر · ركن الزائد تلقائياً وإعداداته'))}
   ${G('🔊 الأصوات — لهذا الجهاز','''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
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
    print(f"✅ {len(R)} replacements + CSS · 🅿️ Earn auto-park (band over bots' needs · floor stop · safe moves · guard knows) · {p}")
