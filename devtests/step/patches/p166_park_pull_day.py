# p166 — v3.36.82 🅿️ the third real-engine trial: a pull now adds what this coin needed in the last 24 hours (was 6) — on violent grid
#   paths 29 ⇒ 22 · 28 ⇒ 21 · 22 ⇒ 17 moves in four days, the same trades, no refused order (at most twice the need, as before)
#   python3 devtests/step/patches/p166_park_pull_day.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''                gap += min(_pk_pulled(P, name, c, now), 2 * nd)         # 📉 p163: نزول مستمر ⇒ سحب أكبر (لا سحب كل ساعة)''',
     '''                gap += min(_pk_pulled(P, name, c, now, 24 * 3600), 2 * nd)   # 📉 p163/p166: ما احتاجته آخر 24 ساعة ⇒ سحبات أقل'''),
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
    print(f"✅ {len(R)} replacement · 🅿️ a pull adds the last 24 hours' need · {p}")
