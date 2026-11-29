# p163 — v3.36.82 🅿️ what the trial with the REAL engines found (the owner 28-11: «ابدي وجربه مع التداول البوتات وشوف شنو مشاكل اتصير»):
#   ① on a rise the infinity / plus / range / step grids sell from the FREE coins of the wallet — the need counted the dollars only, so
#     the coins went to Earn and the bot nearly stopped (123 trades ⇒ 7 on a 45% rise · 370 ⇒ 168 on random gaps) ⇒ the need now
#     also holds the coins for the sells within a 15% rise (the range grid up to its upper price), minus those already in live sells
#   ② ➕ plus counted its buys at its buy offset (1.2%) instead of its step (0.6%) ⇒ half the need ⇒ 83 pulls in 3.5 days of a crash
#   ③ OKX's free amount «0» was read as the whole amount (the old wallet line falls back to the cash) ⇒ a park of coins locked in
#     orders, refused ⇒ the free amount = total − locked
#   ④ 📈📉 DCA while closing its cycle needed nothing ⇒ the next cycle's base order was refused (7 times on a rise) ⇒ the next cycle
#     is counted while closing (unless «stop after the cycle»)
#   ⑤ a falling market pulled every hour or so (each pull back to only need + 20%) ⇒ a pull adds what this coin needed in the last
#     6 hours (at most twice its need) — fewer pulls, and the surplus goes back to Earn later as usual
#   ⑥ a bot just started (no state yet, or under 30 minutes) ⇒ no parking on its wallet yet (returns still work)
#   python3 devtests/step/patches/p163_park_engine_fixes.py Holy_Dashboard.pyw
import os, sys

R = [
    # ① + ② الشبكات: عملات البيع بالصعود · خطوة الشراء الحقيقية
    ('''    if bt in ("grid", "grid_plus", "grid_range", "grid_step"):
        if st.get("pause_buy"):
            return out
        g = float(cfg.get("grid_percentage") or 0) or 0.008
        if bt == "grid_plus":
            g = max(g, float(cfg.get("buy_offset") or 0))
        lo = max(float(cfg.get("min_price") or 0), float(cfg.get("lower_price") or 0) if bt == "grid_range" else 0.0, float(st.get("buy_floor") or 0), lo_cp)
        if lo >= cp or g <= 0:
            return out
        n = int(math.floor(math.log(cp / lo) / math.log(1 + g) + 1e-9))''',
     '''    if bt in ("grid", "grid_plus", "grid_range", "grid_step"):
        g = float(cfg.get("grid_percentage") or 0) or 0.008     # ➕ v3.36.82 (p163): خطوة الشبكة نفسها (لا إزاحة الشراء — كانت نصف الحاجة)
        if g <= 0:
            return out
        per0 = float(cfg.get("usd_value") or 0)
        hi = hi_cp
        if bt == "grid_range" and float(cfg.get("upper_price") or 0) > 0:
            hi = min(hi, float(cfg.get("upper_price") or 0))
        if hi > cp and per0 > 0 and not st.get("pause_sell"):  # 🪙 p163: الشبكة تبيع من عملاتك الحرة بالصعود ⇒ عملات البيعات خلال 15% صعود
            n_up = int(math.floor(math.log(hi / cp) / math.log(1 + g) + 1e-9))
            lss = 0.0
            for i in (st.get("limit_sells") or {}).values():
                try:
                    lss += float(i.get("locked_qty") or 0)
                except Exception:
                    continue
            if n_up > 0:
                out[base] = max(0.0, per0 / cp * n_up - lss)
        if st.get("pause_buy"):
            return {k: v for k, v in out.items() if v > 0}
        lo = max(float(cfg.get("min_price") or 0), float(cfg.get("lower_price") or 0) if bt == "grid_range" else 0.0, float(st.get("buy_floor") or 0), lo_cp)
        if lo >= cp:
            return {k: v for k, v in out.items() if v > 0}
        n = int(math.floor(math.log(cp / lo) / math.log(1 + g) + 1e-9))'''),
    # ④ DCA يغلق دورته ⇒ الدورة الجاية
    ('''        ph = str(st.get("phase") or "init")
        if ph in ("init", "finished"):''',
     '''        ph = str(st.get("phase") or "init")
        if ph in ("init", "finished", "buying"):               # 📈📉 p163: الإغلاق ⇒ دورة جديدة بعده مباشرة (أساسها ينحسب)'''),
    # ③ الحر = الكلي − المحجوز (OKX «0» كان يُقرأ كل الرصيد)
    ('''            d = trade.get(c) or {}
            av = max(0.0, float(d.get("bal") or 0))
            tot = max(float(d.get("tot") or 0), av)
            fx = flex.get(c, 0.0)
            total = (tot + fx) * px
            key = f"{wid}|{c}"''',
     '''            d = trade.get(c) or {}
            av, tot = _pk_free(d)
            fx = flex.get(c, 0.0)
            total = (tot + fx) * px
            key = f"{wid}|{c}"'''),
    ('''            d = trade.get(c) or {}
            av = max(0.0, float(d.get("bal") or 0))
            tot = max(float(d.get("tot") or 0), av)
            fx = flex.get(c, 0.0)
            S = C.get(f"{wid}|{c}") or {}''',
     '''            d = trade.get(c) or {}
            av, tot = _pk_free(d)
            fx = flex.get(c, 0.0)
            S = C.get(f"{wid}|{c}") or {}'''),
    ('''def _pk_flex(name, c):''',
     '''def _pk_free(d):
    """(الحر، الكلي) لعملة بحساب التداول — الحر = الكلي − المحجوز بأوامر (OKX «0» كان يُقرأ كل الرصيد)"""
    try:
        bal = max(0.0, float(d.get("bal") or 0))
        tot = max(float(d.get("tot") or 0), 0.0) or bal
        lock = max(0.0, float(d.get("lock") or 0))
    except Exception:
        return 0.0, 0.0
    return max(0.0, min(bal, tot - lock)), max(tot, bal)


def _pk_young(wid, now=None, age=1800.0):
    """🆕 بوت بدأ للتو على هذه المحفظة (لا حالة بعد · أو أقل من نصف ساعة) ⇒ لا ركن الآن (يأخذ ما يحتاجه للبداية أولاً)"""
    now = time.time() if now is None else now
    for b in bot_dirs().values():
        cfg = b.get("cfg") or {}
        k = str(cfg.get("api_key") or "").strip()
        if cfg.get("is_demo") or not k or not _pk_same(wid, _gd_wid(k)):
            continue
        sp = paths_of(b)[0]
        if not os.path.exists(sp):
            return True
        try:
            if now - os.path.getmtime(b.get("cfg_path") or sp) < age:
                return True
        except Exception:
            pass
    return False


def _pk_pulled(P, w, c, now, span=6 * 3600):
    """ما سُحب لهذه العملة في آخر 6 ساعات (السوق ينزل ⇒ السحب الجاي يأخذ مثله — سحبات أقل)"""
    s = 0.0
    for x in P.get("log") or []:
        if now - float(x.get("t") or 0) > span:
            break
        if x.get("ok") and x.get("kind") == "pull" and x.get("w") == w and x.get("ccy") == c:
            try:
                s += float(x.get("amt") or 0)
            except Exception:
                pass
    return s


def _pk_flex(name, c):'''),
    # ⑤ السحب يأخذ ما احتاجته العملة آخر 6 ساعات · ⑥ لا ركن والبوت جديد
    ('''            if fx > 0 and (band or hot):
                gap = max(tgt - av, urg.get(c, 0.0) * 1.2, (25.0 / px) if (hot and not band) else 0.0)
                amt = min(fx, max(gap, PARK_MIN_USD / px))''',
     '''            if fx > 0 and (band or hot):
                gap = max(tgt - av, urg.get(c, 0.0) * 1.2, (25.0 / px) if (hot and not band) else 0.0)
                gap += min(_pk_pulled(P, name, c, now), 2 * nd)         # 📉 p163: نزول مستمر ⇒ سحب أكبر (لا سحب كل ساعة)
                amt = min(fx, max(gap, PARK_MIN_USD / px))'''),
    ('''            if full and S.get("st") != "user" and av > 0 and (nd <= 0 or av >= nd * (1 + hi_)):''',
     '''            if full and not young and S.get("st") != "user" and av > 0 and (nd <= 0 or av >= nd * (1 + hi_)):'''),
    ('''    need, who = _pk_needs(wid)
    trade = {str(d.get("ccy") or "").upper(): d for d in (WDET.get(name) or [])}
    flex = {}
    for it in E.get("flex") or []:
        cc = str(it.get("ccy") or "").upper()
        flex[cc] = flex.get(cc, 0.0) + float(it.get("amt") or 0)
    k_, lo_, hi_ = cf["keep"] / 100.0, cf["low"] / 100.0, cf["high"] / 100.0''',
     '''    need, who = _pk_needs(wid)
    young = _pk_young(wid, now)                                       # 🆕 p163
    trade = {str(d.get("ccy") or "").upper(): d for d in (WDET.get(name) or [])}
    flex = {}
    for it in E.get("flex") or []:
        cc = str(it.get("ccy") or "").upper()
        flex[cc] = flex.get(cc, 0.0) + float(it.get("amt") or 0)
    k_, lo_, hi_ = cf["keep"] / 100.0, cf["low"] / 100.0, cf["high"] / 100.0'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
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
    print(f"✅ {len(R)} replacements · 🅿️ park fixes from the real-engine trial (sell coins · plus step · free amount · DCA close · bigger pulls · new bot) · {p}")
