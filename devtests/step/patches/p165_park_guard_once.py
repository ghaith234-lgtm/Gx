# p165 — v3.36.82 🛡️ the guard counted a park transfer TWICE (found by driving the guard itself with a park bill): the 🛡️ history line
#   (`_gd_hist`) already moves the expected coins by its quantity (adj == Σ history lines — the guard's own rule), and p162 also added it
#   by hand ⇒ after parking 456 XRP the guard expected 912 less ⇒ a false «difference» on that coin. Now the history line alone moves it.
#   python3 devtests/step/patches/p165_park_guard_once.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''                    if info.get("mode") not in ("dca", "mixed") and not info.get("inflight"):    # 🅿️ v3.36.82: الركن نقل رصيدك الحر ⇒ المتوقَّع يتحرك معه
                        c["adj"] = round(float(c.get("adj") or 0.0) + float(e["q"]), 12)
                        _gd_hist(c, "park", float(e["q"]), note=e["txt"], by="🅿️ الركن التلقائي", px=float(info.get("px") or 0))''',
     '''                    if info.get("mode") not in ("dca", "mixed") and not info.get("inflight"):    # 🅿️ v3.36.82: الركن نقل رصيدك الحر ⇒ المتوقَّع يتحرك معه
                        _gd_hist(c, "park", float(e["q"]), note=e["txt"], by="🅿️ الركن التلقائي", px=float(info.get("px") or 0))   # (السطر نفسه يحرّك المتوقَّع — مرة واحدة)'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    compile(s, p, "exec")
    open(p + ".tmp", "w", encoding="utf-8").write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R)} replacement · 🛡️ a park transfer moves the guard's expected coins once · {p}")
