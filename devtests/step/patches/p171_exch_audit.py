# p171 — v3.36.83 🔌 batch 4: what still assumed OKX (the audit of every place the dashboard talks to an exchange):
#   · «the three keys» checks (fee rate · the guard's wallets · its coins · the balance round · the accumulator's keys · the delete
#     purge) now ask the key's exchange whether it needs a passphrase (`ex_keys_ok`) — a passphrase-less exchange was silently skipped
#   · an answer from another exchange carries its name (`_ex`) ⇒ the refusal texts say that exchange, not «OKX» (OKX's own answers
#     unchanged)
#   · the 🪙 accumulator sizes its sells with its OWN exchange's minimum and step (`_acc_spec(sym, ex)`) and its texts name it
#   · 🛡️ the guard asks for fills and account moves only where the exchange gives them — elsewhere it says «balances only» and
#     checks the balances (no refused requests every round)
#   · public market data (prices on cards · signals · indicators · forecasts) stays OKX's: the market's numbers, not a wallet's
#   python3 devtests/step/patches/p171_exch_audit.py Holy_Dashboard.pyw
import os, sys

R = [
    # ١ · المفاتيح: المنصة تقول هل تحتاج Passphrase
    ('''def ex_for_key(key):
    return ex_get(ex_id_of_key(key))''',
     '''def ex_for_key(key):
    return ex_get(ex_id_of_key(key))


def ex_keys_ok(k, s, p):
    """🔑 المفاتيح كاملة لمنصة هذا المفتاح (منصة بلا Passphrase يكفيها اثنان)"""
    return bool(k and s and (p or not ex_for_key(k).can("passphrase")))'''),
    ('''        s = b["cfg"].get("secret_key") or ""
        p = b["cfg"].get("passphrase") or ""
        if not (k and s and p):
            return None''',
     '''        s = b["cfg"].get("secret_key") or ""
        p = b["cfg"].get("passphrase") or ""
        if not ex_keys_ok(k, s, p):
            return None'''),
    ('''        if not c.get("is_demo") and c.get("api_key") and c.get("secret_key") and c.get("passphrase"):
            return c["api_key"], c["secret_key"], c["passphrase"], b["symbol"]''',
     '''        if not c.get("is_demo") and ex_keys_ok(c.get("api_key"), c.get("secret_key"), c.get("passphrase")):
            return c["api_key"], c["secret_key"], c.get("passphrase") or "", b["symbol"]'''),
    ('''        if c.get("is_demo") or not (c.get("api_key") and c.get("secret_key") and c.get("passphrase")):
            continue
        by_sym.setdefault(b["symbol"], []).append(b)''',
     '''        if c.get("is_demo") or not ex_keys_ok(c.get("api_key"), c.get("secret_key"), c.get("passphrase")):
            continue
        by_sym.setdefault(b["symbol"], []).append(b)'''),
    ('''        k = str(cfg.get("api_key") or "").strip()
        s, p = cfg.get("secret_key") or "", cfg.get("passphrase") or ""
        if not (k and s and p):
            continue''',
     '''        k = str(cfg.get("api_key") or "").strip()
        s, p = cfg.get("secret_key") or "", cfg.get("passphrase") or ""
        if not ex_keys_ok(k, s, p):
            continue'''),
    ('''        k, s, p = cfg.get("api_key", ""), cfg.get("secret_key", ""), cfg.get("passphrase", "")
        if not (k and s and p):
            continue
        sym = b["symbol"]; base = sym.split("-")[0]''',
     '''        k, s, p = cfg.get("api_key", ""), cfg.get("secret_key", ""), cfg.get("passphrase", "")
        if not ex_keys_ok(k, s, p):
            continue
        sym = b["symbol"]; base = sym.split("-")[0]'''),
    ('''    if not bid:
        return 0                                          # ما اشتغل أبداً ⇒ ما عنده أوامر
    if not (k and s and p):
        return None''',
     '''    if not bid:
        return 0                                          # ما اشتغل أبداً ⇒ ما عنده أوامر
    if not ex_keys_ok(k, s, p):
        return None'''),
    ('''        if k and s and p and bid:
            r = _okx_get(f"/api/v5/trade/orders-pending?instType=SPOT&instId={sym}", k, s, p)''',
     '''        if ex_keys_ok(k, s, p) and bid:
            r = _okx_get(f"/api/v5/trade/orders-pending?instType=SPOT&instId={sym}", k, s, p)'''),
    # ٢ · ردود المنصات الأخرى تحمل اسمها ⇒ نص الرفض يسمّيها
    ('''def _okx_get(path, key, sec, pas):
    """🔌 v3.36.83: طلب موقّع بلغة OKX ⇒ منصة هذا المفتاح (OKX: كما كان تماماً)"""
    return ex_for_key(key).get(path, key, sec, pas)


def _okx_post(path, payload, key, sec, pas):
    """🔌 v3.36.83: أمر موقّع بلغة OKX ⇒ منصة هذا المفتاح (OKX: كما كان — مضيف واحد · لا إعادة على ضياع الرد)"""
    return ex_for_key(key).post(path, payload, key, sec, pas)


def _okx_get_on(host, path, key, sec, pas):
    return ex_for_key(key).get_on(host, path, key, sec, pas)''',
     '''def _ex_tag(ad, r):
    """رد منصة غير OKX يحمل اسمها (`_ex`) ⇒ نصوص الرفض تسمّيها · OKX كما هو"""
    if ad.id != EX_DEFAULT and isinstance(r, dict):
        r.setdefault("_ex", ad.name)
    return r


def _okx_get(path, key, sec, pas):
    """🔌 v3.36.83: طلب موقّع بلغة OKX ⇒ منصة هذا المفتاح (OKX: كما كان تماماً)"""
    ad = ex_for_key(key)
    return _ex_tag(ad, ad.get(path, key, sec, pas))


def _okx_post(path, payload, key, sec, pas):
    """🔌 v3.36.83: أمر موقّع بلغة OKX ⇒ منصة هذا المفتاح (OKX: كما كان — مضيف واحد · لا إعادة على ضياع الرد)"""
    ad = ex_for_key(key)
    return _ex_tag(ad, ad.post(path, payload, key, sec, pas))


def _okx_get_on(host, path, key, sec, pas):
    ad = ex_for_key(key)
    return _ex_tag(ad, ad.get_on(host, path, key, sec, pas))'''),
    ('''    try:
        d = (r.get("data") or [{}])[0] if isinstance(r.get("data"), list) and r.get("data") else {}
        m = f"OKX {c}: {d.get('sMsg') or r.get('msg') or 'رفض الطلب'}".strip()
    except Exception:
        m = f"OKX {c}: رد غير مفهوم"''',
     '''    _xn = str(r.get("_ex") or "OKX") if isinstance(r, dict) else "OKX"     # 🔌 v3.36.83: اسم المنصة التي ردّت
    try:
        d = (r.get("data") or [{}])[0] if isinstance(r.get("data"), list) and r.get("data") else {}
        m = f"{_xn} {c}: {d.get('sMsg') or r.get('msg') or 'رفض الطلب'}".strip()
    except Exception:
        m = f"{_xn} {c}: رد غير مفهوم"'''),
    # ٣ · المُراكِم يبيع بمواصفة منصته
    ('''def _acc_spec(sym):
    """📏 مواصفة العملة (حد أدنى · وحدة الكمية) — لازمة حتى لا يُرفض البيع"""
    c = _INST_CACHE.get(sym)''',
     '''def _acc_spec(sym, ex=None):
    """📏 مواصفة العملة (حد أدنى · وحدة الكمية) — لازمة حتى لا يُرفض البيع · 🔌 v3.36.83: منصة غير OKX ⇒ مواصفتها هي"""
    if ex and str(ex).lower() != EX_DEFAULT:
        return ex_spec(ex, sym)
    c = _INST_CACHE.get(sym)'''),
    ('''def _acc_fmt_qty(sym, q):
    """يقرّب الكمية لأسفل لوحدة العملة"""
    sp = _acc_spec(sym); lot = sp["lotSz"] or 0.00000001''',
     '''def _acc_fmt_qty(sym, q, ex=None):
    """يقرّب الكمية لأسفل لوحدة العملة (على منصتها)"""
    sp = _acc_spec(sym, ex); lot = sp["lotSz"] or 0.00000001'''),
    ('''    sellable = _acc_fmt_qty(sym, coin)
    sp = _acc_spec(sym)
    if sellable <= 0 or (sp["minSz"] and sellable < sp["minSz"]):
        return {"ok": False, "msg": f"الكمية أقل من حد OKX ({sp['minSz']} {sym.split('-')[0]})"}''',
     '''    _ax = _acc_ex(a)                                  # 🔌 v3.36.83: منصة المُراكِم
    sellable = _acc_fmt_qty(sym, coin, _ax)
    sp = _acc_spec(sym, _ax)
    if sellable <= 0 or (sp["minSz"] and sellable < sp["minSz"]):
        return {"ok": False, "msg": f"الكمية أقل من حد {ex_get(_ax).name} ({sp['minSz']} {sym.split('-')[0]})"}'''),
    ('''    sell_q = _acc_fmt_qty(sym, want)
    sp = _acc_spec(sym)
    if sell_q <= 0 or (sp["minSz"] and sell_q < sp["minSz"]):
        return False, f"الكمية {want} أقل من حد OKX ({sp['minSz']})"''',
     '''    _ax = _acc_ex(a)                                  # 🔌 v3.36.83: منصة المُراكِم
    sell_q = _acc_fmt_qty(sym, want, _ax)
    sp = _acc_spec(sym, _ax)
    if sell_q <= 0 or (sp["minSz"] and sell_q < sp["minSz"]):
        return False, f"الكمية {want} أقل من حد {ex_get(_ax).name} ({sp['minSz']})"'''),
]

GUARD_OLD = '''    else:
        begin = max(cur - 120000, now_ms - 3 * 86400000 + 60000)   # التنفيذات متاحة 3 أيام'''
GUARD_NEW = '''    elif not (ex_for_key(keys[0]).can("fills") and ex_for_key(keys[0]).can("bills")):   # 🔌 v3.36.83: منصة لا تعطي الأدلة ⇒ الأرصدة فقط
        snap["err"].append(f"أدلة المنصة (التنفيذات والتحويلات) غير متاحة في {ex_for_key(keys[0]).name} — فحص الأرصدة فقط")
    else:
        begin = max(cur - 120000, now_ms - 3 * 86400000 + 60000)   # التنفيذات متاحة 3 أيام'''

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R + [(GUARD_OLD, GUARD_NEW)]):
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
    print(f"✅ {len(R) + 1} replacements · 🔌 the audit: keys per exchange · named refusals · the accumulator's own spec · the guard asks only what exists · {p}")
