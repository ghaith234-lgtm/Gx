# p180 — v3.36.88 (the owner 30-11: «اقصد تقوية المؤشرات اقصد النظام اخاف فيه خلل»): what the audit of the indicators found and fixes.
#   The audit (devtests/t_ind_audit.py): no reading looks at a later candle (49–53 signals × 3 frames · the 🔮/📊 readings) · the record
#   counts an outcome only once it was known · the ranges are graded at their end · every reading is the same in every time zone.
#   Fixed here:
#   ① the pivot signals («كسر مقاومة اليوم السابق» · «فوق محور اليوم» · «قاع محلي فوق المحور») took «the previous day» as blocks counted
#     from where the stored history begins — every new candle moved the blocks, so the same candle had another level in the record than now
#     (17: 68% of its events changed when one old candle left the file) ⇒ the blocks follow the clock (UTC)
#   ② «أقرب 8 حالات» (Lorentzian) picked every 4th candle counted from the file's start ⇒ 83–90% of its readings changed with one candle
#     ⇒ every 4th candle on the clock
#   ③ a crossing made by computer rounding (two equal lines 0.0000000000001 apart) counted as a signal ⇒ a tie is not a crossing · the
#     moving average sums its own window (no rounding drift)
#   ④ one bad number (NaN) from a source would stop the page from updating ⇒ the answer is cleaned
#   ⑤ the economy rows kept a source that stopped up to 14 days as «now» (the record drops it after its publication delay + 4 days) ⇒ the
#     same rule
#   The group record and the forecasts' record are rebuilt once with the fixed signals (GP_VER 2 · FC_VER 6).
#   Both copies of the signals library change together (the dashboard and ci/sig_check6.py — devtests/t_sigs.py checks they are one code).
#   python3 devtests/step/patches/p180_ind_audit.py Holy_Dashboard.pyw [ci/sig_check6.py]
import os, sys

LIB = [
    ('''def sma(x, n):
    out, s, q = [None] * len(x), 0.0, 0
    for i, v in enumerate(x):
        if v is None:
            s, q = 0.0, 0; continue
        s += v; q += 1
        if q > n:
            s -= x[i - n]; q = n
        if q == n:
            out[i] = s / n
    return out''',
     '''def sma(x, n):
    """the window's own sum every candle (a running sum drifts by computer rounding: equal windows would not be equal)"""
    out, q = [None] * len(x), 0
    for i, v in enumerate(x):
        if v is None:
            q = 0; continue
        q += 1
        if q >= n:
            out[i] = sum(x[i - n + 1:i + 1]) / n
    return out'''),
    ('''def pivots_prev(D, blk):
    """classic pivot of the previous «day» (block of blk candles): P · R1 · S1 — known from the block's first candle"""
    H, L, C = D["H"], D["L"], D["C"]
    n = len(C)
    P, R1, S1 = [None] * n, [None] * n, [None] * n
    for i in range(blk * 2, n):''',
     '''def pivots_prev(D, blk):
    """classic pivot of the previous «day» (block of blk candles): P · R1 · S1 — known from the block's first candle ·
    with the candles' times the blocks follow the clock (UTC), not where the history begins (the same candle = the same level always)"""
    H, L, C = D["H"], D["L"], D["C"]
    n = len(C)
    P, R1, S1 = [None] * n, [None] * n, [None] * n
    T = D.get("T")
    if T and n > 2:
        dx = min((b - a for a, b in zip(T[:60], T[1:61]) if b > a), default=0)
        if dx > 0:
            bid = [int(t) // (dx * blk) for t in T]
            agg = {}
            for i in range(n):
                g = agg.get(bid[i])
                if g is None:
                    agg[bid[i]] = [H[i], L[i], C[i], 1]
                else:
                    g[0] = max(g[0], H[i]); g[1] = min(g[1], L[i]); g[2] = C[i]; g[3] += 1
            for i in range(n):
                g = agg.get(bid[i] - 1)
                if g is None or g[3] != blk:
                    continue
                p = (g[0] + g[1] + g[2]) / 3
                P[i], R1[i], S1[i] = p, 2 * p - g[1], 2 * p - g[0]
            return P, R1, S1
    for i in range(blk * 2, n):'''),
    ('''def xup(a, b, i):
    """a crosses above b at i (b may be a number)"""
    if i < 1:
        return False
    a0, a1 = a[i - 1], a[i]
    b0, b1 = (b, b) if isinstance(b, (int, float)) else (b[i - 1], b[i])
    return None not in (a0, a1, b0, b1) and a0 <= b0 and a1 > b1''',
     '''def xup(a, b, i):
    """a crosses above b at i (b may be a number) · a tie, or a difference of computer rounding, is not a crossing"""
    if i < 1:
        return False
    a0, a1 = a[i - 1], a[i]
    b0, b1 = (b, b) if isinstance(b, (int, float)) else (b[i - 1], b[i])
    if None in (a0, a1, b0, b1):
        return False
    e = 1e-9 * max(abs(a0), abs(a1), abs(b0), abs(b1)) + 1e-12
    return a0 <= b0 + e and a1 > b1 + e'''),
    ('''    return {"O": [1 / x for x in D["O"]], "H": [1 / x for x in D["L"]], "L": [1 / x for x in D["H"]], "C": [1 / x for x in D["C"]],
            "V": D["V"], "n": D["n"], "blk": D["blk"]}''',
     '''    return {"O": [1 / x for x in D["O"]], "H": [1 / x for x in D["L"]], "L": [1 / x for x in D["H"]], "C": [1 / x for x in D["C"]],
            "V": D["V"], "n": D["n"], "blk": D["blk"], "T": D.get("T")}'''),
]

DASH_ONLY = [
    ('''    j0 = max(0, t - back)
    j0 += (-j0) % step
    best = []
    lg = math.log1p
    for j in range(j0, t - H + 1, step):
        fj = F[j]
        if fj is None:
            continue''',
     '''    j0 = max(0, t - back)
    TT, dx = P["D"]["t"], int(P.get("dx") or 0) or 1
    best = []
    lg = math.log1p
    for j in range(j0, t - H + 1):
        if (int(TT[j]) // dx) % step:                       # 🧭 v3.36.88: كل 4 شموع على الساعة (لا من بداية الملف — كانت كل شمعة جديدة تبدّل الحالات)
            continue
        fj = F[j]
        if fj is None:
            continue'''),
    ('''        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        gz = len(body) > 1400 and self._gz_ok()''',
     '''        try:
            body = json.dumps(obj, ensure_ascii=False, allow_nan=False).encode("utf-8")
        except ValueError:                                  # 🧹 v3.36.88: رقم غير صالح (NaN) من مصدر ما كان يوقف تحديث الصفحة كلها
            body = json.dumps(_no_nan(obj), ensure_ascii=False).encode("utf-8")
        gz = len(body) > 1400 and self._gz_ok()'''),
    ('''def tg_send(text, force=False, plain=False, nolog=False):''',
     '''def _no_nan(o):
    """🧹 v3.36.88: NaN/∞ ⇒ None (المتصفح يرفض الرد كله إن وُجد واحد)"""
    if isinstance(o, float):
        return o if math.isfinite(o) else None
    if isinstance(o, dict):
        return {k: _no_nan(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_no_nan(v) for v in o]
    return o


def tg_send(text, force=False, plain=False, nolog=False):'''),
    ('''        ks, vs = _pro_sorted(db.get(k), 21 if k == "gpr" else 14)''',
     '''        ks, vs = _pro_sorted(db.get(k), SG_MLAG.get(k, 0) + 4)     # 🧭 v3.36.88: نفس قاعدة السجل (تأخر النشر + 4 أيام) — مصدر توقف لا يُعدّ «الآن»'''),
    ('''FC_VER = 5                       # 🧮''', '''FC_VER = 6                       # 🧮 v3.36.88: «أقرب 8 حالات» على الساعة ⇒ يُعاد فحص الماضي مرة · 🧮'''),
    ('''GP_VER = 1''', '''GP_VER = 2                       # 🧭 v3.36.88: إشارات المحور على الساعة · لا تقاطع من التقريب ⇒ يُعاد بناء السجل مرة'''),
]


def apply(p, R):
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ {os.path.basename(p)} replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    return s


if __name__ == "__main__":
    p = sys.argv[1]
    s = apply(p, LIB + DASH_ONLY)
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
    ci = sys.argv[2] if len(sys.argv) > 2 else None
    c = apply(ci, LIB) if ci else None
    if c is not None:
        compile(c, ci, "exec")
    open(p + ".tmp", "w", encoding="utf-8").write(s)
    os.replace(p + ".tmp", p)
    if c is not None:
        open(ci + ".tmp", "w", encoding="utf-8").write(c)
        os.replace(ci + ".tmp", ci)
    print(f"✅ {len(LIB + DASH_ONLY)} replacements · pivots and «أقرب 8 حالات» on the clock · no crossing from rounding · no NaN stops the page · "
          f"stale economy rows · records rebuilt once · {p}" + (f" + {ci}" if ci else ""))
