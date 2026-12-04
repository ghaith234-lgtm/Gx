# p193 — v3.36.96 (the owner 4-12: «نعم يعني قصدي ينحسب بالخريطة» · «السجل يحسب العملتين ربحهم اذا خليت ربح عملتين» · «اوكي بعد الفحص سويها»):
#   the two-coin bot («شبكة عملتين») counted only its MAIN-coin profit in the books, and the map drew it as a dollar bot:
#   · 🪙 the coin ledger and «🪙 ربح تداول العملات» booked each sale's main-coin profit — the second coin kept with «الثانية» / «نصفان»
#     (the engine's `daily_other`) was never booked ⇒ the XLM half of the profit was missing from both books
#   · 🗺️ the map gave it a 💵 line to «📥 الربح المحرر» and «💵 اليوم 0» — its profit is a coin that stays inside the bot
#   Now: the second coin's share is booked on its own day (per-day increments of the engine's `daily_other` — once, never twice; a day
#   before «بداية جديدة للحسابات» is skipped) into the coin ledger and into a row of its own in «🪙 ربح تداول العملات»; the map node shows
#   «🔀 اليوم» by «الربح يذهب إلى» (one coin per line) and «📍 الربح داخل البوت» — a dollar line only with «الدولار» (or its past dollars).
#   Books and display only: the engine, its state and its numbers are untouched.
#   python3 devtests/step/patches/p193_pair_books.py Holy_Dashboard.pyw
import os, sys

R = [
    # ① the helpers: the second coin's not-yet-booked per-day increments · today by the choice (Python twin of pairDay)
    (r'''

def _pair_usd_book(b, st, led):
''',
     r'''

def _pair_other_inc(st, booked, since=""):
    """🔀 p193: ما بقي بالعملة الثانية («الثانية» · «نصفان») — `daily_other` من المحرك يوماً بيوم (لا يُقصّ) — ولم يُقيَّد بعد ⇒
    [(اليوم، الزيادة)] · `booked` = {اليوم: ما قُيّد} ويتحدّث هنا ⇒ كل جزء مرة واحدة · يوم قبل «بداية جديدة للحسابات» يُعلَّم ولا يُقيَّد ·
    رقم أصغر مما قُيّد = حالة جديدة للبوت بنفس المجلد ⇒ يُقيَّد كله"""
    out = []
    do = st.get("daily_other") if isinstance(st.get("daily_other"), dict) else {}
    for day in sorted(do):
        try:
            cur, b0 = float(do.get(day) or 0), float(booked.get(day) or 0)
        except Exception:
            continue
        if abs(cur - b0) <= 1e-12:
            continue
        inc = cur - b0 if cur > b0 else cur
        booked[day] = round(cur, 12)
        if (since and day < since) or inc <= 1e-12:
            continue
        out.append((day, round(inc, 12)))
    for d in sorted(booked)[:-800]:
        booked.pop(d, None)
    return out


def _pair_day_parts(m, x, mn, o, pt):
    """🔀 p193: ربح اليوم حسب «الربح يذهب إلى» — قاعدة الواجهة نفسها (pairDay): نصفان ⇒ العملتان · عملة ⇒ هي (والأخرى إن كان لها ربح)"""
    A, B = (m, mn), (x, o)
    if pt == "half":
        return [A, B]
    if pt == "other":
        return [A, B] if (m and x) else ([A] if m else [B])
    return [A, B] if x else [A]


def _pair_usd_book(b, st, led):
'''),
    # ② the coin ledger: «بداية جديدة للحسابات» for the second coin's days
    (r'''    changed = False
    live_g = set()                                     # 🔢 v3.25.4: كل حدث لسه بسجل بوت
''',
     r'''    changed = False
    live_g = set()                                     # 🔢 v3.25.4: كل حدث لسه بسجل بوت
    since_o = _safe(_books_since, default="") or ""     # 🔀 p193: أيام العملة الثانية قبل «بداية جديدة» لا تُقيَّد
'''),
    # ③ the coin ledger: the second coin's share on its own day
    (r'''                    bot=key, sym=b["symbol"], event=eid, coin=q, base=base, day=day)
    if changed:
        cl["seen"] = list(dict.fromkeys([x for x in seen_l if x in live_g] + seen_l[-30000:]))   # 🔢 v3.25.4: اللي لسه بسجلات البوتات ما ينمسح
''',
     r'''                    bot=key, sym=b["symbol"], event=eid, coin=q, base=base, day=day)
        if c0.get("bot_type") == "grid_pair":          # 🔀 p193: حصة العملة الثانية («الثانية» · «نصفان») بيومها — من دفتر المحرك
            o_ = _pair_parts(b)[0]
            bk = cl.setdefault("pair_o", {}).setdefault(key, {})
            b_old = dict(bk)
            for day, q in _pair_other_inc(st, bk, since_o):
                e = daily.setdefault(day, {}).setdefault(o_, {"dca": 0.0, "ri": 0.0})
                e["pair"] = round(float(e.get("pair") or 0) + q, 10)
                tot["pair"][o_] = round(float(tot["pair"].get(o_) or 0) + q, 10)
                be = bots.setdefault(key, {"sym": b["symbol"], "type": "grid_pair"})
                be["pair_o"] = round(float(be.get("pair_o") or 0) + q, 10)
                journal("profit", f"🪙 {q:+.8g} {o_} ربح بالعملة الثانية — شبكة عملتين {o_}/{base} (يبقى داخل البوت) · يوم {day}", "ok",
                        bot=key, sym=b["symbol"], event="pair_o:" + day, coin=q, base=o_, day=day)
            if bk != b_old:
                changed = True
    if changed:
        cl["seen"] = list(dict.fromkeys([x for x in seen_l if x in live_g] + seen_l[-30000:]))   # 🔢 v3.25.4: اللي لسه بسجلات البوتات ما ينمسح
'''),
    # ④ «🪙 ربح تداول العملات»: a row of its own for the second coin («البوت|o»)
    (r'''            e["c"] = int(e.get("c") or 0) + 1
    if _safe(_ct_earn_book, T, daily, meta, since, default=False):
''',
     r'''            e["c"] = int(e.get("c") or 0) + 1
        if bt == "grid_pair":                           # 🔀 p193: حصة العملة الثانية — سطر خاص بها بعملتها (البيعات بيومها)
            o_, ko = _pair_parts(b)[0], key + "|o"
            bk = T.setdefault("pair_o", {}).setdefault(key, {})
            b_old = dict(bk)
            inc = _pair_other_inc(st, bk, since)
            if inc or ko in meta:
                m1 = {"sym": b["symbol"], "type": bt, "b": o_, "pk": key}
                if meta.get(ko) != m1:
                    meta[ko] = m1
                    changed = True
            nd = {}
            for s in (st.get("swaps") or []) if inc else []:
                try:
                    if isinstance(s, dict) and s.get("kind") == "sell":
                        nd[_ct_day(s.get("t"))] = nd.get(_ct_day(s.get("t")), 0) + 1
                except Exception:
                    continue
            for day, q in inc:
                e = daily.setdefault(day, {}).setdefault(ko, {"b": o_, "q": 0.0, "qr": 0.0, "c": 0})
                e["q"] = round(float(e.get("q") or 0) + q, 10)
                e["c"] = max(int(e.get("c") or 0), nd.get(day, 0), 1)
            if bk != b_old:
                changed = True
    if _safe(_ct_earn_book, T, daily, meta, since, default=False):
'''),
    # ⑤ its name and «deleted» by its bot (not by the row key)
    (r'''    return f"{base} · {t}" + (" · " + k if dup else "") + ("" if k in live else " (محذوف)")
''',
     r'''    pk = m.get("pk") or k                               # 🔀 p193: سطر العملة الثانية («البوت|o») باسم بوته
    return f"{base} · {t}" + (" · " + pk if dup else "") + ("" if pk in live else " (محذوف)")
'''),
    (r'''"live": k in live or m.get("type") == "earn"''',
     r'''"live": (m.get("pk") or k) in live or m.get("type") == "earn"'''),
    # ⑥ the link audit (🪙 العملات): the second coin today = the engine's own day number
    (r'''            if bt == "grid_pair":                     # 🔀 v3.36.79
                for _eid, q, ts, _s in _pair_coin_events(_safe(load_json, paths_of(b)[0], default={}) or {}):
                    if datetime.fromtimestamp(float(ts or 0)).strftime("%Y-%m-%d") == today:
                        evs.append(("pair", float(q or 0), float(ts or 0)))
''',
     r'''            if bt == "grid_pair":                     # 🔀 v3.36.79
                _sp6 = _safe(load_json, paths_of(b)[0], default={}) or {}
                for _eid, q, ts, _s in _pair_coin_events(_sp6):
                    if datetime.fromtimestamp(float(ts or 0)).strftime("%Y-%m-%d") == today:
                        evs.append(("pair", float(q or 0), float(ts or 0)))
                try:                                  # 🔀 p193: حصة العملة الثانية اليوم = رقم المحرك نفسه (بيعة عمرها أقل من 3 دقائق تنتظر الدفتر)
                    _xo = float((_sp6.get("daily_other") or {}).get(today) or 0)
                    if abs(_xo) > 1e-12:
                        _ob = _pair_parts(b)[0]
                        any_c = True
                        ev_all[(_ob, "pair")] = ev_all.get((_ob, "pair"), 0.0) + _xo
                        if now - float((_sp6.get("last_trade") or {}).get("ts") or 0) >= 180:
                            ev_old[(_ob, "pair")] = ev_old.get((_ob, "pair"), 0.0) + _xo
                except Exception:
                    pass
'''),
    # ⑦ the map (Python): its profit stays inside the bot — the main coin as its coin · a dollar line only with «الدولار»
    (r'''            base = str(b["symbol"]).split("-")[0].upper()
            nid = "b:" + key
''',
     r'''            base = str(b["symbol"]).split("-")[0].upper()
            pr_ = None
            if bt == "grid_pair":                        # 🔀 p193: ربحه عملة تبقى داخل البوت ⇒ لا خط دولار إلا مع «الدولار» (أو ما سبق منه)
                o_, base = _pair_parts(b)
                pt_ = str((st.get("pair") or {}).get("pt") or "main")
                usd_flow = pt_ == "usd" or kt.get(key, 0.0) > 1e-12 or abs(u_today) > 1e-12 or u_wait > 1e-12
                coin_bot = False
                _fz = lambda x: float(x or 0)
                pr_ = {"pt": pt_, "mn": base, "o": o_, "m": round(_fz((st.get("daily") or {}).get(today)), 12),
                       "x": round(_fz((st.get("daily_other") or {}).get(today)), 12), "tm": round(_fz(st.get("total_profit")), 12),
                       "tx": round(_fz(st.get("profit_other")), 12)}
            nid = "b:" + key
'''),
    (r'''"dca_paused": bool(st.get("paused"))})''',
     r'''"dca_paused": bool(st.get("paused")), "pair": pr_})'''),
    # ⑧ the map node (JS): «🔀 اليوم» by the choice — one coin per line · «📍 الربح داخل البوت»
    (r'''  if(b.usd){rows.push(`<div class="r"><span>💵 اليوم</span><b class="u">+${fl$(b.u_today)}</b></div>`);
''',
     r'''  const P_=b.pair;   // 🔀 p193: شبكة عملتين — ربحها عملة داخل البوت (حسب «الربح يذهب إلى») · الدولار يبقى بمكانه
  if(P_&&P_.pt!=='usd'){pairDay({today:P_.m,today_other:P_.x,pt:P_.pt},P_.mn,P_.o).s.split(' · ').forEach((x,i)=>rows.push(`<div class="r"><span>${i?'':'🔀 اليوم'}</span><b class="c" dir="ltr">${flE(x)}</b></div>`));
    rows.push(`<div class="r" title="ربح شبكة عملتين يبقى داخل البوت بعملته — لا يذهب إلى «📥 الربح المحرر» ولا إلى المُراكِمات"><span>📍 الربح</span><b>داخل البوت</b></div>`);
    if(b.usd&&Math.abs(+b.u_today||0)>1e-12)rows.push(`<div class="r"><span>💵 اليوم</span><b class="u">+${fl$(b.u_today)}</b></div>`)}
  else if(b.usd){rows.push(`<div class="r"><span>💵 اليوم</span><b class="u">+${fl$(b.u_today)}</b></div>`);
'''),
    # ⑨ its window in the map
    (r'''    h=(R?flRec(bb,R):'')+`<table class="pf-tab"><tr><td>💵 ربح اليوم</td>''',
     r'''    const P_=b.pair;   // 🔀 p193
    if(P_&&P_.pt!=='usd'){const ptl={main:'العملة الرئيسية ('+P_.mn+')',other:'العملة الثانية ('+P_.o+')',half:'نصفان بين العملتين'}[P_.pt]||P_.pt;
      h=`<p style="font-size:12.5px;color:var(--mut);line-height:1.9">📍 ربح «شبكة عملتين» عملةٌ تبقى داخل البوت — لا يذهب إلى «📥 الربح المحرر» ولا إلى المُراكِمات، ويُسجَّل يوماً بيوم بعملته في «🪙 ربح تداول العملات».</p>
      <table class="pf-tab"><tr><td>💎 الربح يذهب إلى</td><td class="n">${flE(ptl)}</td></tr><tr><td>🔀 ربح اليوم</td><td class="n"><span dir="ltr">${flE(pairDay({today:P_.m,today_other:P_.x,pt:P_.pt},P_.mn,P_.o).s)}</span></td></tr>
      <tr><td>💎 الربح الكلي</td><td class="n"><span dir="ltr">${flE(pairTot({profit:P_.tm,profit_other:P_.tx,pt:P_.pt},P_.mn,P_.o).map(x=>pairS(x[0])+' '+x[1]).join(' · '))}</span></td></tr></table>`}
    else h=(R?flRec(bb,R):'')+`<table class="pf-tab"><tr><td>💵 ربح اليوم</td>'''),
    # ⑩ the report's map snapshot
    (r'''            sub = (f'اليوم {L("+%.4f$" % float(b.get("u_today") or 0))}' if b.get("usd") else "")
''',
     r'''            sub = (f'اليوم {L("+%.4f$" % float(b.get("u_today") or 0))}' if b.get("usd") else "")
            _P = b.get("pair") or {}
            if _P and _P.get("pt") != "usd":           # 🔀 p193: شبكة عملتين — ربح اليوم بعملته حسب «الربح يذهب إلى»
                sub = "اليوم " + " · ".join(L(f"{float(v or 0):+.4g} {c}") for v, c in
                                            _pair_day_parts(float(_P.get("m") or 0), float(_P.get("x") or 0), _P.get("mn"), _P.get("o"), _P.get("pt")))
'''),
    # ⑪ «🪙 ربح تداول العملات»: say that the two-coin bot is in it (both coins)
    (r'''مثل «ربح التداول اليومي» بالدولار لكن للبوتات التي ربحها عملة: DCA البيعي (صافي كل دورة بعد العمولة) والدوري البيعي (المحرر + المعاد استثماره من كل صفقة) — في يوم تحقيقه''',
     r'''مثل «ربح التداول اليومي» بالدولار لكن للبوتات التي ربحها عملة: DCA البيعي (صافي كل دورة بعد العمولة) والدوري البيعي (المحرر + المعاد استثماره من كل صفقة) وشبكة عملتين (ربح كل بيعة بالعملة الرئيسية، وحصة العملة الثانية في سطر خاص بها حسب «الربح يذهب إلى») — في يوم تحقيقه'''),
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
    print(f"✅ {len(R)} replacements · 🔀 the two-coin bot: the second coin's profit in the coin books · the map by «الربح يذهب إلى» · {p}")
