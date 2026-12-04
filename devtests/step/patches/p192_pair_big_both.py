# p192 — v3.36.95 (the owner 4-12, a screenshot of a two-coin card in skin ج: «0.287018 XRP» big and white · «اليوم +0.0724495 XRP · +0.215929 XLM»
#   in the pill — «داخل الكرت متكرر xrp مرتين … الكتابة البيضاء خليها فيها العملتين»): the big white profit of «شبكة عملتين» showed the main coin
#   only, whatever «الربح يذهب إلى» said — with «نصفان» the second coin's share (profit_other) never appeared there, while «اليوم» showed both.
#   Now the big profit follows the choice exactly like «اليوم» (pairDay): نصفان ⇒ both coins · one coin ⇒ that coin only · الدولار ⇒ USDT
#   (unchanged) — in the three skins (ج · ب · OKX) and in ⚙ its details. Display only: the engine and its numbers are untouched.
#   python3 devtests/step/patches/p192_pair_big_both.py Holy_Dashboard.pyw
import os, sys

R = [
    # ① the total by the choice — beside «اليوم» (pairDay)
    (r'''function buildPairCard(b,i){
''',
     r'''/* 💎 p192 (المالك 04-12: «الكتابة البيضاء خليها فيها العملتين»): الربح الكلي حسب «الربح يذهب إلى» — مثل «اليوم» (pairDay):
   نصفان ⇒ العملتان · عملة واحدة ⇒ هي وحدها (والأخرى إن كان لها ربح) · [[المبلغ, العملة], …] — الدولار يبقى بمكانه (USDT) */
function pairTot(P,MN,O){const m=+P.profit||0,o=+P.profit_other||0,pt=P.pt||'main',A=[m,MN],B=[o,O];
  return pt==='half'?[A,B]:pt==='other'?(m&&o?[A,B]:m?[A]:[B]):(o?[A,B]:[A])}
function skBig2(M){return M.big2!=null?` <span class="v2"><span class="sk-dot">· </span>${SKE(M.big2)}<small>${SKE(M.unit2||'')}</small></span>`:''}
function buildPairCard(b,i){
'''),
    # ② the skins' model: the big profit by the choice
    (r'''    else{M.big=pairQ(+P.profit||0);M.unit=MN;M.lbl='💎 الربح بالعملة الرئيسية'}
''',
     r'''    else{const T_=pairTot(P,MN,O);M.big=pairQ(T_[0][0]);M.unit=T_[0][1];   // 💎 p192: الكتابة البيضاء حسب «الربح يذهب إلى» — نصفان ⇒ العملتان
      if(T_[1]){M.big2=pairQ(T_[1][0]);M.unit2=T_[1][1]}
      M.lbl=T_[1]?'💎 الربح بالعملتين':T_[0][1]===MN?'💎 الربح بالعملة الرئيسية':'💎 الربح بالعملة الثانية'}
'''),
    # ③ skin ج
    (r'''<div class="sk-big"><span class="v num">${SKE(M.big)}${M.unit?`<small>${SKE(M.unit)}</small>`:''}</span>''',
     r'''<div class="sk-big"><span class="v num${M.big2!=null?' two':''}">${SKE(M.big)}${M.unit?`<small>${SKE(M.unit)}</small>`:''}${skBig2(M)}</span>'''),
    # ④ skin ب
    (r'''<b class="num ${/^[-−]/.test(String(M.big).trim())?'dcaloss':'dcacoin'}">${SKE(M.big)}${M.unit?' '+SKE(M.unit):''}</b></div>''',
     r'''<b class="num ${/^[-−]/.test(String(M.big).trim())?'dcaloss':'dcacoin'}">${SKE(M.big)}${M.unit?' '+SKE(M.unit):''}${M.big2!=null?' · '+SKE(M.big2)+' '+SKE(M.unit2||''):''}</b></div>'''),
    # ⑤ skin OKX — two coins: the units beside their numbers (not one unit in the title)
    (r'''<div class="ok-pnl"><div><small>${SKE(M.lbl)}${M.unit?' ('+SKE(M.unit)+')':''}</small><span class="v num ${neg?'dn':'up'}">${SKE(M.big)}</span></div>''',
     r'''<div class="ok-pnl"><div><small>${SKE(M.lbl)}${M.unit&&M.big2==null?' ('+SKE(M.unit)+')':''}</small><span class="v num ${neg?'dn':'up'}${M.big2!=null?' two':''}">${SKE(M.big)}${M.big2!=null?`<small>${SKE(M.unit)}</small>`+skBig2(M):''}</span></div>'''),
    # ⑥ the sizes — two numbers fit a phone (OKX: its profit column is narrow ⇒ one coin per line)
    (r'''.sk-big .v small{font-size:13px;color:var(--mut);font-weight:500;margin-inline-start:3px}
''',
     r'''.sk-big .v small{font-size:13px;color:var(--mut);font-weight:500;margin-inline-start:3px}
.sk-big .v.two{font-size:21px}.sk-big .v .v2{white-space:nowrap}
'''),
    (r'''.ok-pnl .v{display:block;font-size:24px;font-weight:700;line-height:1.15;letter-spacing:-.3px}.ok-pnl .r{text-align:end;min-width:0}
''',
     r'''.ok-pnl .v{display:block;font-size:24px;font-weight:700;line-height:1.15;letter-spacing:-.3px}.ok-pnl .r{text-align:end;min-width:0}
.ok-pnl .v.two{font-size:19px}.ok-pnl .v small{display:inline;font-size:12px;font-weight:500;color:var(--mut);margin-inline-start:3px}.ok-pnl .v.two .v2{display:block}.ok-pnl .v.two .sk-dot{display:none}
'''),
    # ⑦ ⚙ its details: the same total
    (r''':pairS(P.profit)+' '+MN}</b></div>
      <div class="dnstat"><span>اليوم</span>''',
     r''':pairTot(P,MN,O).map(x=>pairS(x[0])+' '+x[1]).join(' · ')}</b></div>
      <div class="dnstat"><span>اليوم</span>'''),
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
    print(f"✅ {len(R)} replacements · 💎 the two-coin card's big profit follows «الربح يذهب إلى» (both coins with نصفان) · {p}")
