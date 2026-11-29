# p164 — v3.36.82 🅿️ the second trial with the REAL engines (after p163): two more things found and fixed —
#   ① 📈📉 DCA: the moment a cycle closes its live safety orders are cancelled (their dollars/coins come free) while its state still
#     says «mid-cycle» ⇒ that money looked idle, was parked, and the next cycle's base order was refused 7 times (DCA buy on a rise ·
#     DCA sell on an oscillation · 333 trades ⇒ 329) ⇒ a DCA bot now always keeps one whole new cycle (its base + its safety orders —
#     DCA+: all its rows) on top of what its current cycle still needs
#   ② a grid in a choppy market parked, needed it back, parked again… (17–32 moves in 4 days) ⇒ a coin that needed money back in the
#     last 24 hours waits 24 hours (not 12) before it is parked again — fewer moves, no change to the band
#   python3 devtests/step/patches/p164_park_dca_cycle.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''    elif bt in ("dca_buy", "dca"):
        buy = bt == "dca_buy"
        ph = str(st.get("phase") or "init")
        if ph in ("init", "finished", "buying"):               # 📈📉 p163: الإغلاق ⇒ دورة جديدة بعده مباشرة (أساسها ينحسب)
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
            return {}''',
     '''    elif bt in ("dca_buy", "dca"):
        buy = bt == "dca_buy"
        ph = str(st.get("phase") or "init")
        stop = bool(st.get("stop_after_cycle") or cfg.get("stop_after_cycle"))
        if cfg.get("dca_plus"):                                # ⚡ DCA+: كل صفوفه بسعر الآن (تقدير يميل للزيادة)
            _pr, _pw = _plus_rows_ok(cfg.get("plus_rows"))
            nxt = [{"price": cp, "qty": float(r.get("q") or 0)} for r in (_pr or [])] or [{"price": cp, "qty": float(cfg.get("base_order_qty") or 0)}]
        else:
            nxt = _pk_dca_levels(cfg, cp, buy)
        cur = [l for l in (st.get("pending_levels") or []) if isinstance(l, dict)] if ph == "selling" else []

        def _sum(lv, cut):
            try:
                if buy:
                    return sum(float(l.get("price") or 0) * float(l.get("qty") or 0) for l in lv if not cut or float(l.get("price") or 0) >= lo_cp)
                return sum(float(l.get("qty") or 0) for l in lv if 0 < float(l.get("price") or 0) and (not cut or float(l.get("price") or 0) <= hi_cp))
            except Exception:
                return 0.0
        # 📈📉 p164: لحظة إغلاق الدورة تنلغي أوامر أمانها وحالتها ما زالت «بالدورة» ⇒ دورة جديدة كاملة محجوزة دائماً (إلا «أوقف بعد الدورة»)
        v = _sum(cur, True) + (0.0 if stop else _sum(nxt, True))
        if v > 0:
            out[quote if buy else base] = v'''),
    ('''                if now - float(S.get("t_park") or 0) < PARK_COOL:
                    continue''',
     '''                if now - float(S.get("t_park") or 0) < PARK_COOL * (2 if _pk_pulled(P, name, c, now, 24 * 3600) > 0 else 1):
                    continue                                # 🔁 p164: احتاجت سحباً آخر 24 ساعة ⇒ تنتظر 24 ساعة قبل الركن الجاي'''),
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
    print(f"✅ {len(R)} replacements · 🅿️ DCA keeps a whole new cycle · a coin pulled in 24 h waits 24 h · {p}")
