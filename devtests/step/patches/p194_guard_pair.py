# p194 — v3.36.97 (the owner 4-12, a notice from the guard: «🔴 🧮 عملة خرجت من دفتر البوتات بلا تنفيذ — SOL · +0.12394393 SOL ≈ +7.8196$
#   أصبحت حرة في المحفظة بلا تنفيذ ولا تحويل ولا حقن … البوتات: pair_sol_358b3e، sol» — «ما هذا الاشعار … هل له علاقة في التداول» · «صلحه»):
#   the amount = exactly the two SOL buys of his SOL-XRP «شبكة عملتين» bot (21:15 0.061579359 + 22:01 0.062364573). A false alarm:
#   the guard's free-coin audit (🧮 ٣ · `_gd_qty_audit`) counts each bot's coins from its sell orders — the pair bot puts no order on
#   the exchange, its second coin is free in the wallet and its book is in its state (the slots + the kept profit ± the swap in flight).
#   Its sales slipped through as «hidden inventory sold» (usf), its buys looked like coins appearing from nowhere.
#   Now: the pair bot's second-coin book counts as the bots' coins (🪙 own — must be in the wallet: a real shortage still alerts) ·
#   waits (no comparison) while a swap leg is unresolved / before its birth / while it is being deleted · its own sales no longer widen the
#   «hidden inventory» budget · «~» in the bots' signature ⇒ the first audit after this update takes a new baseline (no false «نقصت»).
#   The main coin needs nothing: it is the pair's quote ⇒ «عملة تسعير» (mixed) — never in this audit. Read-only: no order touched.
#   python3 devtests/step/patches/p194_guard_pair.py Holy_Dashboard.pyw
import os, sys

R = [
    # ① the pair bot's second-coin book for the audit
    (r'''def _gd_qa_event(g, live, key, sev, title, detail, wid="", sym="", amt=None, tg=True):
''',
     r'''def _gd_qa_pair(b, st):
    """🔀 p194 (المالك 04-12: «🧮 عملة خرجت من دفتر البوتات بلا تنفيذ — SOL» بعد شراءين لبوت SOL-XRP): «شبكة عملتين» لا يضع أوامر بيع —
    عملته الثانية حرّة بالمحفظة ودفترها في حالته (الخانات + ربحها الباقي ± التبديل الجاري) ⇒ تدقيق «العملة الحرة» يحسبها للبوتات.
    {"q": كمية الثانية · "wait": سبب التأجيل أو ""} — born: لم يبدأ بعد (دفتره تقدير من إعداده) · op: رجل تبديل لم يُحسم (المنصة
    سبقت الدفتر) · del: الحذف جارٍ (يكمل التبديل الأخير ثم تتحرر عملته)."""
    oth = _pair_parts(b)[0]
    if st.get("destruct_done"):
        return {"q": 0.0, "wait": ""}            # 💣 انسحب ⇒ عملته صارت حرة لك
    if st.get("self_destruct"):
        return {"q": 0.0, "wait": "del"}
    if not isinstance(st.get("pair"), dict):
        return {"q": 0.0, "wait": "born"}
    op = st.get("op") if isinstance(st.get("op"), dict) else None
    busy = bool(op) and ((op.get("a") or {}).get("st") != "done" or bool(op.get("b")))
    return {"q": float((_gd_free_claims(b, st) or {}).get(oth) or 0.0), "wait": "op" if busy else ""}


def _gd_qa_event(g, live, key, sev, title, detail, wid="", sym="", amt=None, tg=True):
'''),
    # ② the guard's snapshot: the pair bot carries its book
    (r'''                    snap["qa_bots"][name] = _gd_qa_bot(st, cfg, sym, cp, seen_ho, _mt0, _ms)
''',
     r'''                    snap["qa_bots"][name] = _gd_qa_bot(st, cfg, sym, cp, seen_ho, _mt0, _ms)
                    if bt == "grid_pair":            # 🔀 p194: عملته الثانية حرّة بالمحفظة (لا أوامر بيع) — دفترها من حالته
                        snap["qa_bots"][name]["pair"] = _gd_qa_pair(b, st)
'''),
    # ③ every bot fill carries its bot's name (by the clOrdId prefix)
    (r'''                    snap.setdefault("bot_fills", []).append([oid, str(f.get("side") or ""), _sz, _b, (_fee if str(f.get("feeCcy") or "") == _b else 0.0)])   # 🧮 v3.21.5: للتدقيق (تعليق باللقطة بس)
''',
     r'''                    snap.setdefault("bot_fills", []).append([oid, str(f.get("side") or ""), _sz, _b, (_fee if str(f.get("feeCcy") or "") == _b else 0.0),
                                                             next((bn for p, bn in prefixes if p and cl.startswith(p)), "")])   # 🧮 v3.21.5: للتدقيق (تعليق باللقطة بس) · p194: + اسم البوت
'''),
    # ④ the audit: the pair's second coin = the bots' coin
    (r'''            bought = inv = fd = cap = ho = transit = t_apx = 0.0
''',
     r'''            bought = inv = fd = cap = ho = transit = t_apx = ph = 0.0
'''),
    (r'''                bsig.append(name + ("!" if q.get("destruct") else ""))
''',
     r'''                bsig.append(name + ("!" if q.get("destruct") else "") + ("~" if isinstance(q.get("pair"), dict) else ""))   # 🔀 p194: «~» ⇒ أول فحص بعد التحديث خط أساس جديد
                _pq = q.get("pair")
                if isinstance(_pq, dict):              # 🔀 p194: «شبكة عملتين» — عملته الثانية حرّة بالمحفظة بدفتره (لا أوامر)
                    if _pq.get("wait"):
                        lim.append("pair")
                    ph += float(_pq.get("q") or 0)
'''),
    (r'''            own = bought + fd + ho + acc + transit           # 🪙 لازم تكون موجودة بالمحفظة
''',
     r'''            own = bought + fd + ho + acc + transit + ph      # 🪙 لازم تكون موجودة بالمحفظة (🔀 p194: + دفتر «شبكة عملتين»)
'''),
    (r'''                                 + (f" · المُراكِم {acc:.8g}" if acc > 0 else "") + (f" · شراء منفّذ جزئياً {transit:.8g}" if transit > 0 else "")
''',
     r'''                                 + (f" · المُراكِم {acc:.8g}" if acc > 0 else "") + (f" · شراء منفّذ جزئياً {transit:.8g}" if transit > 0 else "")
                                 + (f" · شبكة عملتين {ph:.8g}" if ph > 0 else "")
'''),
    # ⑤ its own sales are explained by its book — not «hidden inventory sold»
    (r'''            C["usf"] = float(C.get("usf") or 0) + sum(float(_sz or 0) for _oid, _sd, _sz, _b in [x[:4] for x in s.get("bot_fills") or []]
                                                       if _b == ccy and _sd == "sell" and _oid not in old_all
                                                       and _oid not in cur_all and _oid not in seen_k)
''',
     r'''            _pn = {n for n, _q in by[ccy] if isinstance(_q.get("pair"), dict)}     # 🔀 p194: بيعات «شبكة عملتين» يفسّرها دفتره
            C["usf"] = float(C.get("usf") or 0) + sum(float(x[2] or 0) for x in s.get("bot_fills") or []
                                                       if x[3] == ccy and x[1] == "sell" and x[0] not in old_all
                                                       and x[0] not in cur_all and x[0] not in seen_k
                                                       and (x[5] if len(x) > 5 else "") not in _pn)
'''),
    (r'''                                  "free": free, "short": short, "d": d, "drift": float(C.get("drift") or 0),
''',
     r'''                                  "free": free, "short": short, "d": d, "drift": float(C.get("drift") or 0), "ph": ph,
'''),
    # ⑥ the guard page: its line and the wait reason
    (r'''${+r.transit>0?' · نص منفّذ '+gN(r.transit):''})</span>''',
     r'''${+r.transit>0?' · نص منفّذ '+gN(r.transit):''}${+r.ph>0?' · 🔀 شبكة عملتين '+gN(r.ph):''})</span>'''),
    (r'''    const lar={pend:'لم تصل قائمة الأوامر',''',
     r'''    const lar={pair:'بوت «شبكة عملتين» في منتصف تبديل أو لم يبدأ بعد أو يُحذف',pend:'لم تصل قائمة الأوامر','''),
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
    print(f"✅ {len(R)} replacements · 🔀🧮 the guard counts the two-coin bot's second coin (no false «عملة خرجت من دفتر البوتات») · {p}")
