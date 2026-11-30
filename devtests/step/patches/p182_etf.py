# p182 — v3.36.88 (the owner 30-11: «هل هناك مؤشرات لصناديق etf»): 🏦 the US spot ETFs' daily net flows for Bitcoin, Ethereum and Solana
#   (Farside's public tables — checked from the program in ci/news_check.py: Bitcoin from Jan 2024 · Ethereum · Solana · XRP has no page yet).
#   · every 3 hours · the last published day and the last 5 days · «(569.7)» = an outflow of 569.7 million dollars · the newest day that is
#     still 0.0 = not published yet (left out until it is) · a table that stopped for 6 days is not shown
#   · in 🌐 the market (a row per fund, with its guide entry) and in «📰 شريط السوق والأحداث» («🏦 صناديق البيتكوين الأمريكية (ETF): خروج
#     −389 مليون $»)
#   · a fact, not a forecast: not in the general mood and no accuracy claimed (it has not been measured on history yet)
#   Public pages only · no key · nothing personal in the request.
#   python3 devtests/step/patches/p182_etf.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''MKT_EVERY = {"st": 6 * 3600, "cg": 15 * 60, "cb": 5 * 60, "cbd": 12 * 3600}   # كل مصدر بوقته (حدود المواقع المجانية)''',
     '''MKT_EVERY = {"st": 6 * 3600, "cg": 15 * 60, "cb": 5 * 60, "cbd": 12 * 3600, "etf": 3 * 3600}   # كل مصدر بوقته (حدود المواقع المجانية)
ETF_A = (("btc", "البيتكوين", "https://farside.co.uk/btc/"), ("eth", "الإيثيريوم", "https://farside.co.uk/eth/"),
         ("sol", "سولانا", "https://farside.co.uk/sol/"))        # 🏦 v3.36.88: صناديق ETF الأمريكية — جداول Farside العامة (XRP بلا صفحة بعد)
_ETF_MON = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}


def _etf_parse(b):
    """🏦 جدول Farside ⇒ {بداية اليوم UTC: صافي التدفق بملايين الدولارات} — «(569.7)» خروج · صفوف الإجمالي والمعدل تُترك"""
    out = {}
    try:
        t = (b or b"").decode("utf-8", "replace")
    except Exception:
        return out
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        cells = [re.sub(r"<[^>]+>", "", c).replace("&nbsp;", " ").strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
        if len(cells) < 2:
            continue
        m_ = re.match(r"^(\\d{1,2}) ([A-Z][a-z]{2}) (\\d{4})$", cells[0])
        if not m_ or m_.group(2) not in _ETF_MON:
            continue
        v = cells[-1].replace(",", "").strip()
        neg = v.startswith("(") and v.endswith(")")
        try:
            x = float(v.strip("()"))
            import calendar as _cal
            day = int(_cal.timegm((int(m_.group(3)), _ETF_MON[m_.group(2)], int(m_.group(1)), 0, 0, 0)))     # بداية اليوم UTC (أي توقيت للجهاز)
        except Exception:
            continue
        if math.isfinite(x):
            out[str(day)] = round(-x if neg else x, 1)
    return out


def _mkt_etf(db, now):
    """🏦 صافي تدفق صناديق ETF الأمريكية يوماً بيوم (Farside — عام بلا مفتاح) — كل 3 ساعات"""
    e = db.setdefault("etf", {})
    if now - float(e.get("ts") or 0) < MKT_EVERY["etf"] and any(e.get(a) for a, _n, _u in ETF_A):
        return False
    e["ts"] = now
    ch = False
    for a, _nm, u in ETF_A:
        d = _etf_parse(_pro_bytes(u, timeout=25))
        if len(d) < 3:
            continue
        ks = sorted(d, key=int)
        if d[ks[-1]] == 0.0:
            d.pop(ks[-1])                                    # آخر يوم لم يُنشر بعد (الجدول يكتبه صفراً)
        old = dict(e.get(a) or {})
        old.update(d)
        e[a] = {k: old[k] for k in sorted(old, key=int)[-800:]}
        ch = True
    return ch'''),
    ('''        for f in (_mkt_stable, _mkt_cb, _mkt_cg):''',
     '''        for f in (_mkt_stable, _mkt_cb, _mkt_cg, _mkt_etf):'''),
    ('''    up, dn = sum(1 for s in sc if s > 0), sum(1 for s in sc if s < 0)
    mood = ("p", "🟢 الجو العام إيجابي") if up - dn >= 2 else ("n", "🔴 الجو العام سلبي")''',
     '''    ef = db.get("etf") or {}
    for a, nm, _u in ETF_A:                                   # 🏦 v3.36.88: معلومة لا توقّع — خارج الجو العام وبلا نسبة صدق (لم يُقس بعد)
        d = ef.get(a) or {}
        ks = sorted(d, key=int)
        if not ks or now - int(ks[-1]) > 6 * 86400:
            continue
        last, s5 = float(d[ks[-1]]), sum(float(d[k]) for k in ks[-5:])

        def _mm(x):
            return f"{abs(x) / 1000:,.2f} مليار $" if abs(x) >= 1000 else f"{abs(x):,.0f} مليون $"
        g = time.gmtime(int(ks[-1]))
        rows.append({"k": "etf_" + a, "ico": "🏦", "name": f"صناديق {nm} الأمريكية (ETF)", "s": 1 if last > 0 else -1 if last < 0 else 0,
                     "val": ("+" if last > 0 else "−" if last < 0 else "") + _mm(last),
                     "txt": "دخول" if last > 0 else "خروج" if last < 0 else "بلا حركة",
                     "sub": f"آخر يوم منشور {g.tm_mday}-{g.tm_mon} · آخر 5 أيام: " + ("دخول " if s5 > 0 else "خروج " if s5 < 0 else "") + _mm(s5),
                     "what": f"صافي ما دخل صناديق {nm} الأمريكية المتداولة أو خرج منها في يوم (Farside) — الدخول شراء مؤسسي، والخروج بيع مؤسسي · "
                             "معلومة لم تُقس على التاريخ بعد", "acc": None})
    up, dn = sum(1 for s in sc if s > 0), sum(1 for s in sc if s < 0)
    mood = ("p", "🟢 الجو العام إيجابي") if up - dn >= 2 else ("n", "🔴 الجو العام سلبي")'''),
    ('''            "ts": max([float((db.get(k) or {}).get("ts") or 0) for k in ("st", "cb", "cg")] or [0]) or None}''',
     '''            "ts": max([float((db.get(k) or {}).get("ts") or 0) for k in ("st", "cb", "cg", "etf")] or [0]) or None}'''),
    ('''        if r.get("k") in ("st", "btcd", "usdtd", "cb", "mc") and "يسجّل" not in str(r.get("txt") or ""):''',
     '''        if r.get("k") in ("st", "btcd", "usdtd", "cb", "mc", "etf_btc", "etf_eth", "etf_sol") and "يسجّل" not in str(r.get("txt") or ""):'''),
    ('''    # ── ➕ العملة ──''',
     '''    **{"etf_" + _a: {"sec": "mkt", "ico": "🏦", "name": f"صناديق {_n} الأمريكية (ETF)", "lead": "l",       # 🏦 v3.36.88
                     "idea": f"صافي ما دخل صناديق {_n} الأمريكية المتداولة في البورصة أو خرج منها في يوم واحد. الدخول يعني أن مؤسسات "
                             "ومستثمرين اشتروا عبر هذه الصناديق، والخروج يعني أنهم باعوا.",
                     "calc": "من جداول Farside العامة (مجموع كل الصناديق بملايين الدولارات) كل ثلاث ساعات: آخر يوم منشور ومجموع آخر خمسة أيام.",
                     "read": "دخول: شراء مؤسسي · خروج: بيع مؤسسي.", "meas": "وصفي؛ لم يُقس كتوقع بعد.",
                     "limit": "يُنشر بعد إغلاق السوق الأمريكية فيتأخر يوماً، ولا يُنشر في العطل؛ يصف ما حدث ولا يتنبأ وحده."}
       for _a, _n in (("btc", "البيتكوين"), ("eth", "الإيثيريوم"), ("sol", "سولانا"))},
    # ── ➕ العملة ──'''),
    ('''"ls tk dv pc mv cal vix dxy us10 epu gpr tone move").split()''',
     '''"ls tk dv pc mv cal vix dxy us10 epu gpr tone move etf_btc etf_eth etf_sol").split()'''),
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
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        f.write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R)} replacements · 🏦 ETF flows (Bitcoin · Ethereum · Solana) in 🌐 the market and the strip — a fact, not a forecast · {p}")
