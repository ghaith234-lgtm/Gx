# p186 — v3.36.91 (the owner 04-12: «شبكه عملتين اذا سويت الربح يذهب الى عملتين الكرت المختصر يبين الربحين يعني حسب الاختيار»):
#   «🔀 شبكة عملتين» keeps part of its profit in the second coin when «الربح يذهب إلى» is the second coin or half and half (the engine
#   books it in daily_other / profit_other) — the compact row showed today's main-coin profit only. Now «اليوم» follows the choice:
#   · the main coin ⇒ «+0.4 XRP» (and the second coin too if some was kept today, e.g. after the choice changed)
#   · the second coin ⇒ «+0.8 LINK»
#   · half and half ⇒ «+0.2 XRP · +0.4 LINK»
#   the same on the full card and in ⚙ its details · its colour from both (the second coin valued at the ratio). Display only.
#   python3 devtests/step/patches/p186_pair_two_profits.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''            "today": f((st.get("daily") or {}).get(time.strftime("%Y-%m-%d"))),''',
     '''            "today": f((st.get("daily") or {}).get(time.strftime("%Y-%m-%d"))),
            "today_other": f((st.get("daily_other") or {}).get(time.strftime("%Y-%m-%d"))),     # 🔀 v3.36.91: ما بقي اليوم بالعملة الثانية'''),
    ('''function pairS(v,d){v=+v||0;return (v>0?'+':v<0?'−':'')+pairQ(Math.abs(v),d)}''',
     '''function pairS(v,d){v=+v||0;return (v>0?'+':v<0?'−':'')+pairQ(Math.abs(v),d)}
/* 🔀 v3.36.91: ربح اليوم حسب «الربح يذهب إلى» — الرئيسية · الثانية · نصفان (المالك: «الكرت المختصر يبين الربحين يعني حسب الاختيار») */
function pairDay(P,MN,O){const m=+P.today||0,o=+P.today_other||0,pt=P.pt||'main',f=(x,c)=>`${pairS(x)} ${c}`;
  const parts=pt==='half'?[f(m,MN),f(o,O)]:pt==='other'?(m&&o?[f(m,MN),f(o,O)]:m?[f(m,MN)]:[f(o,O)]):(o?[f(m,MN),f(o,O)]:[f(m,MN)]);
  return {v:m+o*(+P.ratio||0),s:parts.join(' · ')}}'''),
    ('''  const coin=t==='dca'?((b.dca||{}).base_coin||b.symbol.split('-')[0]):t==='rec_sell'?((b.rec||{}).base||b.symbol.split('-')[0]):t==='grid_pair'?((b.pair||{}).main||b.symbol.split('-')[1]||''):'';''',
     '''  if(t==='grid_pair')return pairDay(b.pair||{},pairMN(b),pairON(b));      // 🔀 v3.36.91: الربحان حسب الاختيار
  const coin=t==='dca'?((b.dca||{}).base_coin||b.symbol.split('-')[0]):t==='rec_sell'?((b.rec||{}).base||b.symbol.split('-')[0]):'';'''),
    ('''  R.today.innerHTML=`<span dir="ltr">${pairS(P.today)}</span>`;R.today.className='num '+((+P.today||0)>0?'dcacoin':((+P.today||0)<0?'dcaloss':''));R.today.style.fontSize='12.5px';''',
     '''  {const D=pairDay(P,MN,O);R.today.innerHTML=`<span dir="ltr">${gEsc(D.s)}</span>`;R.today.className='num '+(D.v>0?'dcacoin':(D.v<0?'dcaloss':''));R.today.style.fontSize='12.5px'}'''),
    ('''      <div class="dnstat"><span>اليوم</span><b dir="ltr">${pairS(P.today)} ${MN}</b></div>''',
     '''      <div class="dnstat"><span>اليوم</span><b dir="ltr">${gEsc(pairDay(P,pairMN(b),pairON(b)).s)}</b></div>'''),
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
    print(f"✅ {len(R)} replacements · 🔀 today's profit by «الربح يذهب إلى» (main · second · half) in the compact row, the card and its details · {p}")
