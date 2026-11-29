# p177 — v3.36.85 🏦🗺️ Earn as a bot (the owner 29-11: «الearn ادمجه مع الخريطه وارباحه تنحسب تداول عملات كل عملة بعملتها نهاية اليوم
#   ينضاف وينحسب كانه بوت»):
#   · each wallet's Earn profit is now kept per coin too (`days[d]["wc"][wallet][coin]`)
#   · 🪙 «ربح تداول العملات»: when a day is over, that day's Earn profit is added ONCE, per wallet and per coin, in its own coin — a row
#     «XRP · 🏦 Earn · 👛 W1» beside the sell DCA and the sell periodic bots (the same book, the same writer: `coin_trade_tick`) · days
#     before this version (no per-wallet split) go to the one Earn wallet, or to «🏦 Earn» alone when there are several · «a fresh start
#     of the books» is respected · today's Earn is added tomorrow (the end of the day), like a bot's day
#   · 🗺️ the map: each wallet with Earn gets a «🏦 Earn» node beside its bots — today per coin (and in dollars) · what was added to coin
#     trading so far · a tap opens that wallet's Earn page · no line (the coins stay in Earn — nothing is moved)
#   · display and books only — no order, no transfer
#   python3 devtests/step/patches/p177_earn_map.py Holy_Dashboard.pyw
import os, sys

R = [
    # ١ · ربح كل محفظة لكل عملة
    ('''                Dw = D.setdefault("w", {})                   # 🏦 v3.36.84: ربح كل محفظة وحدها
                Dw[name] = round(float(Dw.get(name) or 0) + d * px, 6)''',
     '''                Dw = D.setdefault("w", {})                   # 🏦 v3.36.84: ربح كل محفظة وحدها
                Dw[name] = round(float(Dw.get(name) or 0) + d * px, 6)
                Dc = D.setdefault("wc", {}).setdefault(name, {})   # 🏦 v3.36.85: … ولكل عملة بعملتها (⇐ تداول العملات · الخريطة)
                Dc[c] = round(float(Dc.get(c) or 0) + d, 12)'''),
    # ٢ · تداول العملات: Earn كأنه بوت — يوم انتهى ⇒ مرة واحدة
    ('''    if first:
        _ct_backfill(T, booked, rel_live, live_k, since)
        T["v"] = 1''',
     '''    if _safe(_ct_earn_book, T, daily, meta, since, default=False):
        changed = True
    if first:
        _ct_backfill(T, booked, rel_live, live_k, since)
        T["v"] = 1'''),
    ('''def _ct_name(k, m, live, dup):
    base = m.get("b") or "?"
    t = _CT_TL.get(m.get("type"), "")''',
     '''def _ct_earn_book(T, daily, meta, since):
    """🏦 v3.36.85: ربح Earn في «تداول العملات» كأنه بوت — كل يوم انتهى يُضاف مرة واحدة: لكل محفظة ولكل عملة بعملتها ·
    يوم قبل هذه النسخة (بلا تقسيم المحافظ) ⇒ لمحفظة Earn الوحيدة، أو «🏦 Earn» وحده حين تتعدد"""
    today = datetime.now().strftime("%Y-%m-%d")
    done = set(T.get("earn_days") or [])
    with _EB_LOCK:
        EBD = {d: dict(v) for d, v in (_eb_load().get("days") or {}).items() if isinstance(v, dict)}
    one = [w.get("name", "") for w in _earn_wallets()]
    hit = False
    for d in sorted(EBD):
        if d >= today or d in done:
            continue
        done.add(d)
        hit = True
        if since and d < since:
            continue
        D = EBD[d]
        wc = D.get("wc") if isinstance(D.get("wc"), dict) and D.get("wc") else None
        src = wc or {(one[0] if len(one) == 1 else ""): (D.get("c") or {})}
        for nm, cs in src.items():
            for c, q in (cs or {}).items():
                try:
                    q = float(q or 0)
                except Exception:
                    continue
                if not (q > 0):
                    continue
                cu = str(c).upper()
                k = f"earn|{nm}|{cu}"
                e = daily.setdefault(d, {}).setdefault(k, {"b": cu, "q": 0.0, "qr": 0.0, "c": 0})
                e["q"] = round(float(e.get("q") or 0) + q, 10)
                e["c"] = int(e.get("c") or 0) + 1
                meta[k] = {"sym": f"{cu}-USDT", "type": "earn", "b": cu, "w": nm}
    if hit:
        T["earn_days"] = sorted(done)[-800:]
    return hit


def _ct_name(k, m, live, dup):
    base = m.get("b") or "?"
    if m.get("type") == "earn":                         # 🏦 v3.36.85
        return f"{base} · 🏦 Earn" + (f" · 👛 {m.get('w')}" if m.get("w") else "")
    t = _CT_TL.get(m.get("type"), "")'''),
    ('''_CT_TL = {k: _BOT_KINDS[k]["lbl"] for k in _CT_T}''',
     '''_CT_TL = {k: _BOT_KINDS[k]["lbl"] for k in _CT_T}
_CT_TL["earn"] = "🏦 Earn"                    # 🏦 v3.36.85: ربح Earn كأنه بوت (ليس نوع بوت للنشر)'''),
    ('''"live": k in live, "old": bool(m.get("old")), "q": round(B["q"], 10),''',
     '''"live": k in live or m.get("type") == "earn", "old": bool(m.get("old")), "q": round(B["q"], 10),'''),
    # ٣ · الخريطة: عقدة 🏦 Earn لكل محفظة
    ('''def flow_view():''',
     '''def _flow_earn_wallets():
    """🏦 v3.36.85: محافظ الخريطة التي فيها Earn (أو أُضيف ربحها لتداول العملات) ⇒ {بصمة المفتاح: اسمها}"""
    T = load_json(COINTR_FILE) or {}
    booked = {str(m.get("w") or "") for m in ((T.get("bots") or {}) if isinstance(T, dict) else {}).values()
              if isinstance(m, dict) and m.get("type") == "earn"}
    out = {}
    for w in _earn_wallets():
        n = w.get("name", "")
        E = WEARN.get(n) or {}
        if E.get("unsupported"):
            continue
        has = any(float(it.get("amt") or 0) > 0 for src in ("flex", "fixed") for it in (E.get(src) or []))
        if has or n in booked:
            out[_gd_wid(str(w.get("api") or "").strip())] = n
    return out


def _flow_earn_node(wid, name, today):
    """🏦 v3.36.85: عقدة Earn بالخريطة — اليوم لكل عملة (يُضاف نهاية اليوم) · ما أُضيف لتداول العملات حتى الآن · ما في Earn الآن"""
    with _EB_LOCK:
        D = dict(_eb_load()["days"].get(today) or {})
    one = len(_earn_wallets()) == 1
    tq = dict(((D.get("wc") or {}).get(name)) or (D.get("c") if one else {}) or {})   # محفظة Earn وحيدة ⇒ مجموع اليوم نفسه
    tu = float(((D.get("w") or {}).get(name)) or (D.get("usd") if one else 0) or 0)
    T = load_json(COINTR_FILE) or {}
    tot = {}
    for _d, row in ((T.get("daily") or {}) if isinstance(T, dict) else {}).items():
        for k, e in (row or {}).items():
            if str(k).startswith(f"earn|{name}|") and isinstance(e, dict):
                b = e.get("b") or k.rsplit("|", 1)[-1]
                tot[b] = tot.get(b, 0.0) + float(e.get("q") or 0)
    E = WEARN.get(name) or {}
    usd = sum(float(it.get("usd") or 0) for src in ("flex", "fixed") for it in (E.get(src) or []))
    return {"id": "e:" + wid, "w": name, "today": {c: round(float(q), 10) for c, q in tq.items() if float(q or 0) > 0},
            "today_usd": round(tu, 6), "tot": {c: round(q, 10) for c, q in tot.items() if q > 0}, "usd": round(usd, 2)}


def flow_view():'''),
    ('''    order = sorted(set(wbots) | set((pb.get("W") or {})) | aws | {w for w in ltd if w},''',
     '''    _ewm = _safe(_flow_earn_wallets, default={}) or {}     # 🏦 v3.36.85
    for _w, _n in _ewm.items():
        wlab.setdefault(_w, _n)
    order = sorted(set(wbots) | set((pb.get("W") or {})) | aws | {w for w in ltd if w} | set(_ewm),'''),
    ('''        wallets.append({"wid": wid, "label": wlab.get(wid) or ("محفظة غير معروفة" if wid == "?" else wid), "ci": wi, "acc": wid in aws,''',
     '''        wallets.append({"earn": (_safe(_flow_earn_node, wid, _ewm[wid], today, default=None) if wid in _ewm else None),
                        "wid": wid, "label": wlab.get(wid) or ("محفظة غير معروفة" if wid == "?" else wid), "ci": wi, "acc": wid in aws,'''),
    ('''    const t=[w.bots.length?w.bots.map(flBot).join(''):'',w.rel?flRel(w):'',''',
     '''    const t=[w.bots.length||w.earn?w.bots.map(flBot).join('')+(w.earn?flEarn(w):''):'',w.rel?flRel(w):'','''),
    ('''  if(!r.wallets.some(w=>w.bots.length)&&!r.accs.length)h='<div class="fl-empty">لا توجد بوتات حقيقية بعد</div>';''',
     '''  if(!r.wallets.some(w=>w.bots.length||w.earn)&&!r.accs.length)h='<div class="fl-empty">لا توجد بوتات حقيقية بعد</div>';'''),
    ('''function flAcc(a,r){''',
     '''/* 🏦 v3.36.85: Earn كأنه بوت في الخريطة — ربحه يبقى في Earn ويُضاف إلى «ربح تداول العملات» بعملته نهاية اليوم */
function flEarn(w){const E=w.earn||{},td=Object.entries(E.today||{}),tt=Object.entries(E.tot||{});
  return `<div class="fl-n fl-b fl-e" data-id="${flE(E.id)}" data-u="0" data-c="1" onclick="openEarnW(${ernQ(E.w)})" title="اضغط: صفحة Earn لهذه المحفظة">
    <h4><span class="dot on"></span>🏦 Earn <small>${flE(E.w)}</small></h4>
    <div class="r"><span>🪙 اليوم</span><b class="c">${td.length?td.map(([k,v])=>`+${stN(+v)} ${flE(k)}`).join(' · '):'—'}</b></div>
    <div class="r"><span>💵 بالدولار اليوم</span><b class="u">+${fl$(E.today_usd)}</b></div>
    <div class="r"><span>📒 أُضيف لتداول العملات حتى الآن</span></div><div class="fl-ec" dir="ltr">${tt.length?tt.map(([k,v])=>`${stN(+v)} ${flE(k)}`).join(' · '):'—'}</div>
    <div class="r"><span>🏦 في Earn الآن</span><b>${fl$(E.usd)}</b></div>
    <div class="fl-why">يبقى في Earn ويُضاف إلى «🪙 ربح تداول العملات» بعملته في نهاية اليوم — كأنه بوت</div></div>`}
function flAcc(a,r){'''),
    ('''.pkex{margin:8px 0;font-size:12px;line-height:1.7}''',
     '''.fl-ec{font-size:12px;font-weight:700;color:var(--amber);margin:-2px 0 6px;text-align:right;overflow-wrap:anywhere}
.pkex{margin:8px 0;font-size:12px;line-height:1.7}'''),
    # ٤ · الشرح والإشعار
    ('''    <p><b>🏦 في Earn الآن:</b> قيمة ما في Earn المرن والثابت بسعر العملة الآن · <b>العائد %:</b> عائد الإقراض السنوي الحقيقي للعملة في آخر ساعة.</p></details></div>`;''',
     '''    <p><b>🏦 في Earn الآن:</b> قيمة ما في Earn المرن والثابت بسعر العملة الآن · <b>العائد %:</b> عائد الإقراض السنوي الحقيقي للعملة في آخر ساعة.</p>
    <p><b>🪙 في نهاية اليوم:</b> ربح Earn لكل عملة يُضاف إلى «ربح تداول العملات» بعملتها — كأنه بوت، ويظهر في 🗺️ الخريطة بجانب بوتات المحفظة.</p></details></div>`;'''),
    ('''                       + f"مجموع الشهر {prev[:7]}: ≈ {mon:.2f}$ — يُحسب من نمو الربح المتجمّع الذي تعيده المنصة")''',
     '''                       + f"مجموع الشهر {prev[:7]}: ≈ {mon:.2f}$ — يُحسب من نمو الربح المتجمّع الذي تعيده المنصة\\n"
                       + "🪙 يُضاف ربح كل عملة إلى «ربح تداول العملات» بعملتها — كأنه بوت")'''),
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
    print(f"✅ {len(R)} replacements · 🏦 Earn as a bot: its day's profit added to coin trading per coin at the day's end · a «🏦 Earn» node per wallet on the map · {p}")
