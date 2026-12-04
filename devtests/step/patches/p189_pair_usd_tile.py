# p189 — v3.36.93 (found by the new phone check ⑨ in ui_pair_card): on a phone (390) the two-coin grid card's «💎 الربح (USDT)» box
#   cut its number — «+2.7500 U…» (101 px in a 92 px box) and the main coin's rounding under it lost its last letter.
#   · the box shows «+2.7500$» (its label already says USDT · the whole «+2.7500 USDT» stays in its title on hover/long-press)
#   · the rounding line under it drops the «·» and may wrap (a longer main coin name such as ASTER)
#   Display only · the profit_to=main/other/half card is untouched.
#   python3 devtests/step/patches/p189_pair_usd_tile.py Holy_Dashboard.pyw
import os, sys

R = [
    (r'''    R.profit.innerHTML=`<span dir="ltr">${gEsc(pairU(u))}</span>`+(Math.abs(m)>1e-12?` <small dir="ltr">· ${pairS(m)} ${gEsc(MN)}</small>`:'');''',
     r'''    R.profit.innerHTML=`<span dir="ltr">${gEsc(pairU(u).replace(' USDT','$'))}</span>`+(Math.abs(m)>1e-12?`<small dir="ltr" style="white-space:normal">${pairS(m)} ${gEsc(MN)}</small>`:'');   /* 📱 p189: يتسع للهاتف — اللافتة فوقه تقول USDT */
    R.profit.title=pairU(u)+(Math.abs(m)>1e-12?` · ${pairS(m)} ${MN}`:'');'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    compile(s, p, "exec")
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        f.write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R)} replacement · 📱 the two-coin grid's dollar profit box fits a phone: «+2.7500$» (the label says USDT) · {p}")
