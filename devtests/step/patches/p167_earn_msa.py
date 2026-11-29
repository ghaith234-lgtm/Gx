# p167 — v3.36.82 🗣️ the Earn card's note read «صار قابلاً للبيع» (t_style: a dialect word in what a customer sees) ⇒ «أصبح قابلاً للبيع»
#   python3 devtests/step/patches/p167_earn_msa.py Holy_Dashboard.pyw
import os, sys

R = [("الفتات (ربح Earn منذ آخر «🧹») صار قابلاً للبيع", "الفتات (ربح Earn منذ آخر «🧹») أصبح قابلاً للبيع")]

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
    print(f"✅ {len(R)} replacement · 🗣️ MSA in the Earn card · {p}")
