# p188 — v3.36.93 (the owner 04-12: «اضف الربح يذهب للدولار وجربه بكل التفاصيل اخاف يوجد ثغرات»). The two-coin grid gets a 4th
#   «الربح يذهب إلى» choice: the dollar. The engine (main_pair.py, embedded separately) buys back only what the sale cost in the main
#   coin and leaves the rest as FREE USDT in the wallet (state profit_usd · daily_usd · swaps[].usd · last_trade.usd). Here the dashboard:
#   · the deploy form, its preview, the deploy notice, the archive's re-deploy prefill and the demo accept «usd»
#   · the card, its skins, ⚙ its details, the compact row and «اليوم»: the profit in USDT (the main coin's rounding next to it, if any)
#   · the notice of every sale in USDT (and a sale that closed below its cost says so — not «ربح محقّق»)
#   · the dollar ledger: every sale once by its id on its own day (like DCA الشرائي) ⇒ «ربح التداول» · the reports · the accumulator's
#     share · the archive · the all-time totals; sales older than the bot's own history are booked today from the engine's total
#   · «🧾 سجل اليوم» lists those sales · «📒 الدفتر ⇄ البوتات» checks them · the coin ledger no longer counts a dollar sale with no coin difference
#   python3 devtests/step/patches/p188_pair_usd_profit.py Holy_Dashboard.pyw
import os, sys

R = [
    # ── the coin ledger: a dollar sale with no main-coin difference is not a coin trade
    (r'''            if isinstance(s, dict) and s.get("kind") == "sell":
                out.append((f"pair:{int(round(float(s.get('t') or 0) * 10))}:{int(s.get('j') or 0)}", float(s.get("profit") or 0), float(s.get("t") or 0), "pair"))''',
     r'''            if isinstance(s, dict) and s.get("kind") == "sell" and not (float(s.get("usd") or 0) > 0 and abs(float(s.get("profit") or 0)) < 1e-12):
                out.append((f"pair:{int(round(float(s.get('t') or 0) * 10))}:{int(s.get('j') or 0)}", float(s.get("profit") or 0), float(s.get("t") or 0), "pair"))'''),
    # ── the dollar ledger for a dollar-profit pair bot
    (r'''def _pair_op(st, now=None):''',
     r'''def _pair_usd_book(b, st, led):
    """💵 v3.36.93 («الربح يذهب إلى: الدولار»): ربح كل بيعة USDT حرّ ⇒ الدفتر الدولاري مرة واحدة بمعرّفها، في يومها (مثل DCA الشرائي) ·
    ما فات سجلَّ البوت (أقدم من آخر 300 تبديل) يُقيَّد اليوم من إجمالي المحرك (`profit_usd`) فلا يضيع شيء · فرق الرئيسية يبقى في دفتر العملات"""
    key = os.path.relpath(b["dir"], ROOT)
    ent = led.get(key) if isinstance(led.get(key), dict) else None
    tot = float(st.get("profit_usd") or 0)
    if ent is None and tot <= 0:
        return False
    ch = False
    if ent is None:
        ent = {"symbol": b["symbol"], "dca": True, "type": "grid_pair", "daily": {}, "monthly": {}, "trades_daily": {}, "hourly": {},
               "dca_seen": [], "pair_usd": 0.0}
        ch = True
    _w = _gd_wid(b["cfg"].get("api_key")) if str(b["cfg"].get("api_key") or "").strip() else ""
    if _w and ent.get("w") != _w:                 # 👛 محفظة البوت بسطره (المُراكِم يأخذ من محفظته فقط)
        ent["w"] = _w
        ch = True
    o, mn = _pair_parts(b)
    seen = list(ent.get("dca_seen") or [])
    sset = set(seen)
    booked = float(ent.get("pair_usd") or 0)

    def _book(day, v, sid, txt, n=1):
        ent.setdefault("daily", {})[day] = round(float(ent["daily"].get(day, 0.0)) + v, 6)
        if n:
            ent.setdefault("trades_daily", {})[day] = int(ent["trades_daily"].get(day, 0)) + n
        journal("profit", txt, "ok", bot=key, sym=b["symbol"], cycle=sid, day=day, profit=v)
    for s in (st.get("swaps") or []):
        try:
            if not isinstance(s, dict) or s.get("kind") != "sell" or float(s.get("usd") or 0) <= 0:
                continue
            ts, u, j = float(s.get("t") or 0), float(s.get("usd") or 0), int(s.get("j") or 0)
        except Exception:
            continue
        sid = f"pair:{int(round(ts * 10))}:{j}"
        if sid in sset:
            continue
        day = datetime.fromtimestamp(ts).strftime("%Y-%m-%d")
        _book(day, u, sid, f"💵 شبكة عملتين {o}/{mn} — بيعة المستوى {j}: +{u:.4f}$ ربح بالدولار (USDT حرّ) — يوم {day}")
        booked += u
        seen.append(sid)
        sset.add(sid)
        ch = True
    gap = tot - booked
    if gap > 1e-6:                                # بيعات أقدم من سجل البوت لم تُرَ ⇒ اليوم (لا يضيع منها شيء)
        day = datetime.now().strftime("%Y-%m-%d")
        _book(day, gap, f"pair:gap:{int(time.time())}", f"💵 شبكة عملتين {o}/{mn}: +{gap:.4f}$ ربح بالدولار من بيعات أقدم من سجل البوت — قُيّد اليوم", n=0)
        pg = ent.setdefault("pair_gap", {})        # (سطر في «🧾 سجل اليوم» حتى يجمع السجل رقمه)
        pg[day] = round(float(pg.get(day) or 0) + gap, 10)
        booked += gap
        ch = True
    if abs(booked - float(ent.get("pair_usd") or 0)) > 1e-12:
        ent["pair_usd"] = round(booked, 10)
    ent["dca_seen"] = seen[-600:]
    led[key] = ent
    return ch


def _pair_op(st, now=None):'''),
    # ── the card's data
    (r'''    w_now = f(st.get("main_book")) + f(st.get("other_book")) * r + (f(st.get("usd_booked")) / pm if pm > 0 else 0.0)''',
     r'''    w_now = f(st.get("main_book")) + f(st.get("other_book")) * r + (f(st.get("usd_booked")) / pm if pm > 0 else 0.0) \
        + (f(st.get("profit_usd")) / pm if pm > 0 else 0.0)        # 💵 v3.36.93: ربح الدولار خرج من دفاتره حرّاً ⇒ يُحسب بالرئيسية هنا'''),
    (r'''            "today_other": f((st.get("daily_other") or {}).get(time.strftime("%Y-%m-%d"))),     # 🔀 v3.36.91: ما بقي اليوم بالعملة الثانية''',
     r'''            "today_other": f((st.get("daily_other") or {}).get(time.strftime("%Y-%m-%d"))),     # 🔀 v3.36.91: ما بقي اليوم بالعملة الثانية
            "usd_profit": round(f(st.get("profit_usd")), 10),                                    # 💵 v3.36.93: الربح بالدولار (USDT حرّ)
            "today_usd": f((st.get("daily_usd") or {}).get(time.strftime("%Y-%m-%d"))),
            "per_day_usd": round(f(st.get("profit_usd")) / age, 10) if age >= 0.5 else None,'''),
    # ── the diagnostics report
    (r'''        elif bt == "grid_pair":                              # 🔀 v3.36.79: بالعملة الرئيسية
            pr = float(st.get("total_profit") or 0)
            unit = _pair_parts(b)[1]''',
     r'''        elif bt == "grid_pair":                              # 🔀 v3.36.79: بالعملة الرئيسية
            pr = float(st.get("total_profit") or 0)
            unit = _pair_parts(b)[1]
            if float(st.get("profit_usd") or 0) > 0:          # 💵 v3.36.93: الربح بالدولار (وفرق الرئيسية بعده إن وُجد)
                unit = "USDT" + (f" · {pr:+.8g} {unit}" if abs(pr) > 1e-12 else "")
                pr = float(st.get("profit_usd") or 0)'''),
    # ── ledger_tick: the dollar-profit pair bot books here (the main-coin one stays out)
    (r'''        if b["cfg"].get("is_demo") or b["cfg"].get("bot_type") in ("dca", "grid_pair"):     # 🔀 v3.36.79: ربحه XRP ⇒ دفتر العملات (لا الدولار)
            continue
        sp, _, _ = paths_of(b)
        st = load_json(sp) or {}''',
     r'''        if b["cfg"].get("is_demo") or b["cfg"].get("bot_type") == "dca":
            continue
        sp, _, _ = paths_of(b)
        st = load_json(sp) or {}
        if b["cfg"].get("bot_type") == "grid_pair":       # 🔀 v3.36.79: ربحه بالرئيسية ⇒ دفتر العملات · 💵 v3.36.93: ربحه بالدولار ⇒ هنا (كل بيعة مرة)
            if _safe(_pair_usd_book, b, st, led, default=False):
                changed = True
            continue'''),
    # ── the self-check «📒 الدفتر ⇄ البوتات»
    (r'''            if bt not in _REC_T + ("dca_buy", "grid", "grid_range", "grid_plus", "grid_step"):''',
     r'''            if bt not in _REC_T + ("dca_buy", "grid", "grid_range", "grid_plus", "grid_step", "grid_pair"):'''),
    (r'''            elif bt == "dca_buy":
                nb += 1
                ep = sum(e["n"] for e in ev)''',
     r'''            elif bt == "grid_pair":                          # 💵 v3.36.93: ربحه بالدولار — بيعات اليوم = سطره في الدفتر = دفتر المحرك
                ep = sum(e["n"] for e in ev)
                if ev or abs(dl) > 1e-12:
                    nb += 1
                    ok = near(dl, ep, rt(len(ev))) or near(dl, float((st.get("daily_usd") or {}).get(today) or 0), rt(len(ev)))
                    add(S5, nm(b, k), ok or fresh, f"بيعات اليوم بالدولار {ep:.6f} · الدفتر {dl:.6f}" + (" · بيعة جديدة تنتظر الدفتر" if (fresh and not ok) else ""),
                        None if ok else ("info" if fresh else "err"))
            elif bt == "dca_buy":
                nb += 1
                ep = sum(e["n"] for e in ev)'''),
    # ── the report names of a deleted bot
    (r'''        return "dca_buy" if isinstance(le0, dict) and le0.get("dca") else "grid"''',
     r'''        return str(le0.get("type") or "dca_buy") if isinstance(le0, dict) and le0.get("dca") else "grid"     # 💵 v3.36.93: + شبكة عملتين'''),
    (r'''    return ("DCA شرائي" if le.get("dca") else "جرد"), False''',
     r'''    return (_PV_TYPE_ALL.get(str(le.get("type") or "dca_buy"), "DCA شرائي") if le.get("dca") else "جرد"), False'''),
    # ── the all-time totals
    (r'''        if bt in ("dca", "grid_pair"):''',
     r'''        if bt == "grid_pair":
            card += float(st.get("profit_usd") or 0)    # 💵 v3.36.93: ربحه بالدولار (فرق الرئيسية في دفتر العملات)
        if bt in ("dca", "grid_pair"):'''),
    # ── «🧾 سجل اليوم»: the dollar sales of a pair bot
    (r'''    base = sym.split("-")[0].upper()
    out = []
    if K["src"] == "hist":''',
     r'''    base = sym.split("-")[0].upper()
    out = []
    if bt == "grid_pair":                                   # 💵 v3.36.93: بيعاته بالدولار (الربح يذهب إلى: الدولار) — من سجل تبديلاته نفسه
        st = _safe(load_json, paths_of(b)[0], default={}) or {}
        for s in (st.get("swaps") or []):
            try:
                if not isinstance(s, dict) or s.get("kind") != "sell" or float(s.get("usd") or 0) <= 0:
                    continue
                ts = float(s.get("t") or 0)
                if datetime.fromtimestamp(ts).strftime("%Y-%m-%d") != day:
                    continue
                out.append({"t": datetime.fromtimestamp(ts).strftime("%H:%M:%S"), "ts": ts, "bot": key, "sym": sym, "type": bt, "px": 0.0,
                            "n": float(s.get("usd") or 0), "r": 0.0, "q": 0.0, "qr": 0.0, "ccy": "USDT", "pct": None,
                            "what": f"بيعة · المستوى {int(s.get('j') or 0)}", "manual": False})
            except Exception:
                continue
        try:                                                # ما قيّده الدفتر من بيعات أقدم من سجل البوت (بيومه)
            g_ = float((((_safe(load_json, LEDGER, default={}) or {}).get(key) or {}).get("pair_gap") or {}).get(day) or 0)
        except Exception:
            g_ = 0.0
        if g_ > 0:
            out.append({"t": "00:00:00", "ts": datetime.strptime(day, "%Y-%m-%d").timestamp(), "bot": key, "sym": sym, "type": bt, "px": 0.0, "n": g_,
                        "r": 0.0, "q": 0.0, "qr": 0.0, "ccy": "USDT", "pct": None, "what": "بيعات أقدم من سجل البوت", "manual": False})
        return out
    if K["src"] == "hist":'''),
    (r'''            (crows if K["cur"] == "coin" else rows).append(e)''',
     r'''            (crows if K["cur"] == "coin" and e.get("ccy") != "USDT" else rows).append(e)     # 💵 v3.36.93: بيعة شبكة عملتين بالدولار'''),
    # ── the archive (a deleted bot keeps its dollar profit)
    (r'''    elif bt == "grid_pair":                                # 🔀 v3.36.79: ربحه عملة (الرئيسية)
        e["coin"] = {_pair_parts(b)[1]: round(float(st.get("total_profit") or 0), 10)}''',
     r'''    elif bt == "grid_pair":                                # 🔀 v3.36.79: ربحه عملة (الرئيسية)
        e["coin"] = {_pair_parts(b)[1]: round(float(st.get("total_profit") or 0), 10)}
        e["rel"] = round(float(st.get("profit_usd") or 0), 8)          # 💵 v3.36.93: وربحه بالدولار'''),
    (r'''                    it["coin"] = {_pair_parts({"symbol": cfg.get("symbol")})[1]: round(float(stx.get("total_profit") or 0), 10)}''',
     r'''                    it["coin"] = {_pair_parts({"symbol": cfg.get("symbol")})[1]: round(float(stx.get("total_profit") or 0), 10)}
                    it["rel"] = round(float(stx.get("profit_usd") or 0), 8)     # 💵 v3.36.93'''),
    # ── the deploy: accept «usd» · its notice
    (r'''            "pt": pt if pt in ("main", "other", "half") else "main"}, None''',
     r'''            "pt": pt if pt in ("main", "other", "half", "usd") else "main"}, None'''),
    (r'''                f"ربح الدورة ≈ `{P['cycle_main']:.6g} {a['main']}` بعد العمولات الأربع")''',
     r'''                + (f"ربح الدورة ≈ `{P['cycle_usd']:.4f}` USDT بعد العمولات الأربع — الربح يذهب إلى الدولار" if a["pt"] == "usd" else
                   f"ربح الدورة ≈ `{P['cycle_main']:.6g} {a['main']}` بعد العمولات الأربع"))'''),
    # ── the notice of every sale
    (r'''                            _kp = float(_lt.get("kept") or 0)
                            tg_send(f"🔀 *ربح محقّق — شبكة عملتين `{_o}/{_mn}`* 🤑\n"
                                    f"━━━━━━━━━━━━━\n"
                                    f"🔴 باع: `{float(_lt.get('qty') or 0):.8g}` {_o} ⇐ `{float(_lt.get('main') or 0):.8g}` {_mn}\n"
                                    f"⚖️ النسبة: `{float(_lt.get('ratio') or 0):.8g}` {_mn} لكل {_o}\n"
                                    f"💎 ربح الدورة: `{_p:+.8g}` {_mn}" + (f" + `{_kp:.8g}` {_o}" if _kp > 0 else "")
                                    + (f" (≈ `{_p * _pm:.4f}$`)" if _pm > 0 else "") + "\n"
                                    f"━━━━━━━━━━━━━\n"
                                    f"📊 إجمالي الربح: `{_tp:.8g}` {_mn}" + (f" (≈ `{_tp * _pm:.2f}$`)" if _pm > 0 else ""))''',
     r'''                            _kp = float(_lt.get("kept") or 0)
                            _pu, _put = float(_lt.get("usd") or 0), float(st.get("profit_usd") or 0)     # 💵 v3.36.93: الربح بالدولار
                            _pl = ((f"💎 ربح الدورة: `{_pu:+.4f}` USDT — حرّ في محفظتك" + (f" · `{_p:+.8g}` {_mn}" if abs(_p) > 1e-12 else "")) if _pu > 0 else
                                   (f"💎 ربح الدورة: `{_p:+.8g}` {_mn}" + (f" + `{_kp:.8g}` {_o}" if _kp > 0 else "") + (f" (≈ `{_p * _pm:.4f}$`)" if _pm > 0 else "")))
                            _tl = ((f"📊 إجمالي الربح: `{_put:.4f}` USDT" + (f" · `{_tp:+.8g}` {_mn}" if abs(_tp) > 1e-12 else "")) if _put > 0 else
                                   (f"📊 إجمالي الربح: `{_tp:.8g}` {_mn}" + (f" (≈ `{_tp * _pm:.2f}$`)" if _pm > 0 else "")))
                            _hd = "ربح محقّق — شبكة عملتين" if (_pu > 0 or _p >= 0) else "بيعة اكتملت بفرق سالب — شبكة عملتين"
                            tg_send(f"🔀 *{_hd} `{_o}/{_mn}`* {'🤑' if (_pu > 0 or _p >= 0) else '⚠️'}\n"
                                    f"━━━━━━━━━━━━━\n"
                                    f"🔴 باع: `{float(_lt.get('qty') or 0):.8g}` {_o} ⇐ `{float(_lt.get('main') or 0):.8g}` {_mn}\n"
                                    f"⚖️ النسبة: `{float(_lt.get('ratio') or 0):.8g}` {_mn} لكل {_o}\n"
                                    + _pl + "\n"
                                    f"━━━━━━━━━━━━━\n"
                                    + _tl)'''),
    # ── JS: today · the card · its details · its skins
    (r'''function pairS(v,d){v=+v||0;return (v>0?'+':v<0?'−':'')+pairQ(Math.abs(v),d)}''',
     r'''function pairS(v,d){v=+v||0;return (v>0?'+':v<0?'−':'')+pairQ(Math.abs(v),d)}
function pairU(v){v=+v||0;const a=Math.abs(v);return (v>0?'+':v<0?'−':'')+a.toFixed(a>=100?2:4)+' USDT'}     /* 💵 v3.36.93: الربح بالدولار */'''),
    (r'''  const parts=pt==='half'?''',
     r'''  if(pt==='usd'){const u=+P.today_usd||0;return {v:u+m*(+P.px_main||0),s:[pairU(u)].concat(Math.abs(m)>1e-12?[f(m,MN)]:[]).join(' · ')}}   // 💵 v3.36.93
  const parts=pt==='half'?'''),
    (r'''  const MN=gEsc(pairMN(b)),O=gEsc(pairON(b)),ol=O.toLowerCase();''',
     r'''  const MN=gEsc(pairMN(b)),O=gEsc(pairON(b)),ol=O.toLowerCase(),UPT=(b.pair||{}).pt==='usd';     // 💵 v3.36.93: الربح بالدولار'''),
    (r'''<span class="dl" title="الربح المحقق من بيعات أُغلقت — صافياً بعد العمولات الأربع (رجلا الشراء ورجلا البيع) وفرق السعر">💎 الربح (${MN})</span>''',
     r'''<span class="dl" title="الربح المحقق من بيعات أُغلقت — صافياً بعد العمولات الأربع (رجلا الشراء ورجلا البيع) وفرق السعر${UPT?' — دولار حرّ في محفظتك':''}">💎 الربح (${UPT?'USDT':MN})</span>'''),
    (r'''<div class="rcrow"><span class="dl" title="الربح محسوباً بسعر ${MN} الآن — للعرض فقط: الربح نفسه بالعملة الرئيسية">💵 الربح بالدولار الآن</span><b data-k="usd">—</b></div>''',
     r'''<div class="rcrow">${UPT?`<span class="dl" title="ربح الدولار محسوباً بسعر ${MN} الآن — للعرض فقط: الربح نفسه دولار حرّ في محفظتك">🔁 الربح محسوباً بـ${MN}</span>`:`<span class="dl" title="الربح محسوباً بسعر ${MN} الآن — للعرض فقط: الربح نفسه بالعملة الرئيسية">💵 الربح بالدولار الآن</span>`}<b data-k="usd">—</b></div>'''),
    (r'''  const PT={main:MN,other:O,half:'نصفان'};''',
     r'''  const PT={main:MN,other:O,half:'نصفان',usd:'الدولار'},UPT=P.pt==='usd';'''),
    (r'''  R.profit.innerHTML=`<span dir="ltr">${pairS(P.profit)} ${gEsc(MN)}</span>`;R.profit.className='num '+((+P.profit||0)>=0?'dcacoin':'dcaloss');
  R.usd.innerHTML=P.profit_usd!=null?`<span dir="ltr">≈ ${(+P.profit_usd).toFixed(2)}$${(+P.profit_other||0)>0?` + ${pairQ(P.profit_other)} ${gEsc(O)}`:''}</span>`:'—';''',
     r'''  if(UPT){const u=+P.usd_profit||0,m=+P.profit||0,pm=+P.px_main||0;      // 💵 v3.36.93: الربح بالدولار — وفرق الرئيسية بجانبه إن وُجد
    R.profit.innerHTML=`<span dir="ltr">${gEsc(pairU(u))}</span>`+(Math.abs(m)>1e-12?` <small dir="ltr">· ${pairS(m)} ${gEsc(MN)}</small>`:'');R.profit.className='num '+((u>0||m>=0)?'dcacoin':'dcaloss');
    R.usd.innerHTML=pm>0?`<span dir="ltr">≈ ${pairQ(u/pm+m)} ${gEsc(MN)}</span>`:'—'}
  else{R.profit.innerHTML=`<span dir="ltr">${pairS(P.profit)} ${gEsc(MN)}</span>`;R.profit.className='num '+((+P.profit||0)>=0?'dcacoin':'dcaloss');
  R.usd.innerHTML=P.profit_usd!=null?`<span dir="ltr">≈ ${(+P.profit_usd).toFixed(2)}$${(+P.profit_other||0)>0?` + ${pairQ(P.profit_other)} ${gEsc(O)}`:''}</span>`:'—'}'''),
    (r'''  {const pd=P.per_day;R.rates.innerHTML=pd!=null?`<span dir="ltr">${pairS(pd)} / ${pairS(pd*30)} / ${pairS(pd*365)}</span> ${gEsc(MN)}`:'— <small>(بعد نصف يوم)</small>'}''',
     r'''  {const pd=UPT?P.per_day_usd:P.per_day;R.rates.innerHTML=pd!=null?`<span dir="ltr">${pairS(pd)} / ${pairS(pd*30)} / ${pairS(pd*365)}</span> ${gEsc(UPT?'USDT':MN)}`:'— <small>(بعد نصف يوم)</small>'}'''),
    (r'''· الربح ${pairS(e.profit)} ${MN} · المستوى ${e.j} · ${ts}`''',
     r'''· الربح ${(+e.usd||0)>0?pairU(e.usd)+(Math.abs(+e.profit||0)>1e-12?' · '+pairS(e.profit)+' '+MN:''):pairS(e.profit)+' '+MN} · المستوى ${e.j} · ${ts}`'''),
    (r'''PT={main:MN,other:O,half:'نصفان بين العملتين'};''',
     r'''PT={main:MN,other:O,half:'نصفان بين العملتين',usd:'الدولار (USDT) — حرّ في محفظتك'};'''),
    (r'''<div class="dnstat"><span>💎 الربح</span><b class="bidi" style="color:var(--green)" dir="ltr">${pairS(P.profit)} ${MN}</b></div>''',
     r'''<div class="dnstat"><span>💎 الربح</span><b class="bidi" style="color:var(--green)" dir="ltr">${P.pt==='usd'?gEsc(pairU(P.usd_profit))+(Math.abs(+P.profit||0)>1e-12?' · '+pairS(P.profit)+' '+MN:''):pairS(P.profit)+' '+MN}</b></div>'''),
    (r'''    M.big=pairQ(+P.profit||0);M.unit=MN;M.lbl='💎 الربح بالعملة الرئيسية';''',
     r'''    if(P.pt==='usd'){M.big=(+P.usd_profit||0).toFixed(4);M.unit='USDT';M.lbl='💎 الربح بالدولار'}    // 💵 v3.36.93
    else{M.big=pairQ(+P.profit||0);M.unit=MN;M.lbl='💎 الربح بالعملة الرئيسية'}'''),
    (r'''      ['💵 الربح بالدولار الآن',skText(el,'usd')],['التشغيل',skText(el,'age')],''',
     r'''      [P.pt==='usd'?'🔁 الربح محسوباً بالرئيسية':'💵 الربح بالدولار الآن',skText(el,'usd')],['التشغيل',skText(el,'age')],'''),
    # ── JS: the deploy form · its preview · the re-deploy prefill
    (r'''<label title="الافتراضي: الربح كله يعود بالرئيسية">💎 الربح يذهب إلى</label><select id="pa_pt" onchange="paPreview()"><option value="main">العملة الرئيسية</option><option value="other">العملة الثانية</option><option value="half">نصفان</option></select>''',
     r'''<label title="الافتراضي: الربح كله يعود بالرئيسية · الدولار: يشتري عند كل بيعة ما دفعه من الرئيسية فقط، ويبقى الربح USDT حرّاً في محفظتك">💎 الربح يذهب إلى</label><select id="pa_pt" onchange="paPreview()"><option value="main">العملة الرئيسية</option><option value="other">العملة الثانية</option><option value="half">نصفان</option><option value="usd">الدولار (USDT)</option></select>'''),
    (r'''['main','other','half'].includes(pre.profit_to)''',
     r'''['main','other','half','usd'].includes(pre.profit_to)'''),
    (r'''   <span>💎 ربح كل دورة صافياً (العمولات الأربع ${pc(P.fee)} لكل أمر وفرق السعر) <b dir="ltr">${stN(P.cycle_main)}</b> ${M} ≈ <b>${vaD(P.cycle_usd)}$</b></span>''',
     r'''   ${A.pt==='usd'?`<span>💎 ربح كل دورة صافياً (العمولات الأربع ${pc(P.fee)} لكل أمر وفرق السعر) ≈ <b>${vaD(P.cycle_usd)}$</b> بالدولار — يعود ما دفعه من ${M} كما كان، ويبقى الربح USDT حرّاً في محفظتك</span>`
     :`<span>💎 ربح كل دورة صافياً (العمولات الأربع ${pc(P.fee)} لكل أمر وفرق السعر) <b dir="ltr">${stN(P.cycle_main)}</b> ${M} ≈ <b>${vaD(P.cycle_usd)}$</b></span>`}'''),
    # ── the tutorial
    (r'''ويمكنك عند النشر أن تجعل الربح في الثانية أو نصفين.']''',
     r'''ويمكنك عند النشر أن تجعل الربح في الثانية أو نصفين، أو بالدولار (USDT): يشتري البوت عند كل بيعة ما دفعه من الرئيسية فقط، ويبقى الربح دولاراً حرّاً في محفظتك.']'''),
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
    print(f"✅ {len(R)} replacements · 💵 the two-coin grid's profit to the dollar: the form · the card, its skins and details · the notices · "
          f"the dollar ledger (every sale once, on its day) · «🧾 سجل اليوم» · the self-check · the archive · {p}")
