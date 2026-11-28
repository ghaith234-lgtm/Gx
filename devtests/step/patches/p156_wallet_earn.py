# p156 — v3.36.81 🏦 the wallet reads Earn and the Funding account (the owner 28-11: «المحفظة ما تقرأ الي واضعهم بالearn خليها تقراهم
#   واتفرق بينهم») — read only (GET): Simple Earn flexible (/finance/savings/balance) · Earn fixed and staking (/finance/staking-defi/
#   orders-active) · the Funding account (/asset/balances) · every part on its own in 💰 محفظتي with its value, the earnings OKX reports
#   and the yearly rate · every two minutes (🔄 forces it) · never counted free for any bot, never in a profit total, never in a log line
#   python3 devtests/step/patches/p156_wallet_earn.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''def balances_once():''',
     '''WEARN = {}                    # 🏦 v3.36.81: Earn والتمويل لكل محفظة — عرض فقط (لا يحسبه أي بوت حراً ولا يدخل أي مجموع ربح)
WEARN_FORCE = {"v": False}
EARN_EVERY = 120.0


def _earn_px(ccy):
    c = str(ccy or "").upper()
    if c in STABLE_CCY:
        return 1.0
    try:
        return float(_acc_price(f"{c}-USDT") or 0)
    except Exception:
        return 0.0


def _wallet_earn(w, force=False):
    """🏦 v3.36.81 (المالك: «المحفظة ما تقرأ الي واضعهم بالearn خليها تقراهم واتفرق بينهم»): قراءة فقط (GET) —
    Earn المرن (savings) · Earn الثابت والستيكنغ (staking-defi) · حساب التمويل (asset/balances) · كل قسم وحده ·
    الربح المتجمّع كما تعيده OKX · كل دقيقتين (🔄 يجبره) · لا يدخل رصيداً حراً لأي بوت ولا أي مجموع ربح ولا أي سطر سجل"""
    name = w.get("name", "")
    old = WEARN.get(name) or {}
    if not (force or WEARN_FORCE["v"]) and time.time() - float(old.get("t") or 0) < EARN_EVERY:
        return old
    keys = (w.get("api", ""), w.get("sec", ""), w.get("pass", ""))
    if not keys[0]:
        return old
    out = {"t": time.time(), "flex": [], "fixed": [], "fund": [], "err": {}}
    pxc = {}

    def px(c):
        if c not in pxc:
            pxc[c] = _earn_px(c)
        return pxc[c]

    def bad(r):
        return "تعذر الاتصال بـ OKX — أعد المحاولة بعد قليل" if r is None else okx_errmsg(r)
    r = _okx_get("/api/v5/finance/savings/balance", *keys)
    if r is not None and str(r.get("code")) == "0":
        for d in r.get("data") or []:
            try:
                c = str(d.get("ccy") or "").upper()
                amt = float(d.get("amt") or 0)
                if not c or amt <= 0:
                    continue
                ern, p = float(d.get("earnings") or 0), px(c)
                out["flex"].append({"ccy": c, "amt": round(amt, 8), "usd": round(amt * p, 2), "earn": round(ern, 8), "earn_usd": round(ern * p, 2),
                                    "apr": round(float(d.get("rate") or 0) * 100, 3)})
            except Exception:
                continue
    else:
        out["err"]["flex"] = bad(r)
    r = _okx_get("/api/v5/finance/staking-defi/orders-active", *keys)
    if r is not None and str(r.get("code")) == "0":
        agg = {}

        def slot(c):
            return agg.setdefault(c, {"ccy": c, "amt": 0.0, "earn": 0.0, "apr": 0.0, "n": 0})
        for o in r.get("data") or []:
            try:
                c0 = str(o.get("ccy") or "").upper()
                for inv in o.get("investData") or []:
                    slot(str(inv.get("ccy") or c0).upper())["amt"] += float(inv.get("amt") or 0)
                for e in o.get("earningData") or []:
                    slot(str(e.get("ccy") or c0).upper())["earn"] += float(e.get("earnings") or 0)
                if c0:
                    s0 = slot(c0)
                    s0["n"] += 1
                    s0["apr"] = max(s0["apr"], float(o.get("apy") or 0) * 100)
            except Exception:
                continue
        for c, a in agg.items():
            if not c or (a["amt"] <= 0 and a["earn"] <= 0):
                continue
            p = px(c)
            out["fixed"].append({"ccy": c, "amt": round(a["amt"], 8), "usd": round(a["amt"] * p, 2), "earn": round(a["earn"], 8),
                                 "earn_usd": round(a["earn"] * p, 2), "apr": round(a["apr"], 3), "n": a["n"]})
    else:
        out["err"]["fixed"] = bad(r)
    r = _okx_get("/api/v5/asset/balances", *keys)
    if r is not None and str(r.get("code")) == "0":
        for d in r.get("data") or []:
            try:
                c = str(d.get("ccy") or "").upper()
                bal = float(d.get("bal") or 0)
                if not c or bal <= 0:
                    continue
                out["fund"].append({"ccy": c, "amt": round(bal, 8), "usd": round(bal * px(c), 2)})
            except Exception:
                continue
    else:
        out["err"]["fund"] = bad(r)
    for k in ("flex", "fixed", "fund"):
        out[k].sort(key=lambda x: -x["usd"])
        out[k] = out[k][:40]
    out["usd"] = {k: round(sum(x["usd"] for x in out[k]), 2) for k in ("flex", "fixed", "fund")}
    out["earn_usd"] = round(sum(x.get("earn_usd", 0.0) for x in out["flex"] + out["fixed"]), 2)
    WEARN[name] = out
    return out


def balances_once():'''),
    ('''            WFX[w.get("name", "")] = {"usd": round(_fs, 2), "n": _fn}
    try:
        _bot_fx()''',
     '''            WFX[w.get("name", "")] = {"usd": round(_fs, 2), "n": _fn}
            try:
                _wallet_earn(w)                          # 🏦 v3.36.81: Earn + التمويل (قراءة فقط · كل دقيقتين)
            except Exception:
                pass
    WEARN_FORCE["v"] = False
    try:
        _bot_fx()'''),
    ('''            if act == "refresh_bal":
                balances_once()''',
     '''            if act == "refresh_bal":
                WEARN_FORCE["v"] = True                  # 🏦 v3.36.81: 🔄 يقرأ Earn والتمويل الآن أيضاً
                balances_once()'''),
    ('''                         "fx": WFX.get(w.get("name", "")), "acc":''',
     '''                         "fx": WFX.get(w.get("name", "")), "earn": WEARN.get(w.get("name", "")), "acc":'''),
    ('''  else if(!w.err)h+='<p style="color:var(--mut);font-size:12px">⏳ جارٍ الجلب من OKX… (يتحدث كل 30 ثانية — أو اضغط 🔄)</p>';
  h+='</div>'});''',
     '''  else if(!w.err)h+='<p style="color:var(--mut);font-size:12px">⏳ جارٍ الجلب من OKX… (يتحدث كل 30 ثانية — أو اضغط 🔄)</p>';
  h+=earnHtml(w.earn);
  h+='</div>'});'''),
    ('''async function openWalletView(){let s={wallets:[]};try{s=await api('/api/settings')}catch(e){}''',
     '''/* 🏦 v3.36.81: Earn المرن · Earn الثابت والستيكنغ · حساب التمويل — كل قسم وحده تحت حساب التداول (قراءة فقط) */
function earnHtml(E){if(!E||!E.t)return '';
  const er=E.err||{},U=E.usd||{},tot=(+U.flex||0)+(+U.fixed||0)+(+U.fund||0);
  const row=(c,earn)=>`<div class="fxr nofx earnr">${coinTag(c.ccy)}<b class="fxn">${gEsc(c.ccy)}</b>
    <span class="fxq"><span class="num" dir="ltr">${stN(c.amt)}</span></span>
    <span class="fxp">${earn&&+c.apr>0?`<span class="num" dir="ltr" title="العائد السنوي الآن">${+c.apr}%</span>`:''}</span>
    <span class="fxc">${earn&&+c.earn>0?`<span class="num" dir="ltr" style="color:var(--green)" title="الربح المتجمّع كما تعيده المنصة">+${stN(c.earn)} ≈ $${vaD(c.earn_usd)}</span>`:''}</span>
    <b class="num fxv" dir="ltr">$${vaD(c.usd)}</b></div>`;
  const sec=(ico,t,L,earn,e,u)=>(L&&L.length)||e?`<div class="earnsec" style="margin-top:10px"><div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:6px">
    <b style="font-size:13px">${ico} ${t}</b><span class="num" dir="ltr" style="color:var(--mut)">$${vaD(u)}</span></div>
    ${e?`<p style="color:var(--red);font-size:11px;margin:0 0 6px">⚠️ ${gEsc(e)}</p>`:''}
    <div style="display:flex;flex-direction:column;gap:6px">${(L||[]).map(c=>row(c,earn)).join('')}</div></div>`:'';
  let h=sec('🏦','Earn المرن',E.flex,true,er.flex,U.flex)+sec('🔒','Earn الثابت والستيكنغ',E.fixed,true,er.fixed,U.fixed)+sec('💼','حساب التمويل',E.fund,false,er.fund,U.fund);
  if(!h)return '';
  return `<div class="earnbox" style="margin-top:12px;border-top:1px solid var(--line);padding-top:8px">
    <p style="color:var(--mut2);font-size:11px;line-height:1.7;margin:0">🏦 خارج حساب التداول — للعرض فقط: لا يستخدمها أي بوت ولا تدخل في أي ربح${tot>0?` · مجموعها <b class="num" dir="ltr">$${vaD(tot)}</b>`:''}${+E.earn_usd>0?` · ربح Earn المتجمّع ≈ <b class="num" dir="ltr" style="color:var(--green)">$${vaD(E.earn_usd)}</b>`:''}</p>${h}</div>`}
async function openWalletView(){let s={wallets:[]};try{s=await api('/api/settings')}catch(e){}'''),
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
    print(f"✅ {len(R)} replacements · 🏦 the wallet reads Earn (flexible · fixed and staking) and the Funding account — apart, read only · {p}")
