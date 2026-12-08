# 🪜↕️ p195 (v3.37.5 · المالك 08-12: «تمديد المتدرج من الجهتين سويه مع التجارب واكتشف المشاكل») — the graded-grid engine
#   learns a one-time extension request from the dashboard (ext_req in its config, by id — like 🔀 v3.36.99):
#     · a lower floor  ⇒ the buy groups a bot born with that floor has under the old bottom (same P0·(1+G)^j · same parts · same amount)
#     · more groups up ⇒ the wallet sells a bot born with that many groups has above the old top («as if bought» at their base)
#   ⇒ an extended bot = a bot born with the new limits (minus nothing it already has). The id, the new slots and the saved
#   layout (step.floor / step.up) go to disk in ONE save · a bad request closes with one ⛔ line · a birth after the request
#   (new memory) is born with the extended config and marks the request done (never added twice).
#   python3 devtests/step/patches/p195_step_extend.py [devtests/step/eng/main_step.py]   (then embed_engine.py)
import os, sys

H = os.path.dirname(os.path.abspath(__file__))
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, "..", "eng", "main_step.py")
src = open(P, encoding="utf-8").read()


def rep(a, b, n=1):
    global src
    c = src.count(a)
    if c != n:
        sys.exit(f"❌ expected {n}× got {c}: {a[:90]!r}")
    src = src.replace(a, b)


if "def _extend(state):" in src:
    sys.exit("❌ already patched")

# ── the header: one line about the extension
rep("""  • تحت سعر البداية: شراءات ثابتة لحد الأرضية (min_price) تنتظر · فوق كل المباع: ينتظر (ما يلحق السعر)""",
    """  • تحت سعر البداية: شراءات ثابتة لحد الأرضية (min_price) تنتظر · فوق كل المباع: ينتظر (ما يلحق السعر)
  • ↕️ التمديد (v3.37.5): طلب من اللوحة بمعرّف (ext_req) ⇒ أرضية أدنى (مجموعات شراء جديدة تحت) و/أو مستويات أكثر فوق (بيع من
    عملات المحفظة) بنفس المعادلة — مرة واحدة · البوت الممدَّد = بوت وُلد بالحدود الجديدة""")

# ── the cap (= the dashboard's STEP_MAX_SLOTS)
rep("""MAX_NEW = 8                # أقصى أوامر جديدة لكل جهة بالدورة الواحدة
""", """MAX_NEW = 8                # أقصى أوامر جديدة لكل جهة بالدورة الواحدة
EXT_MAX = 3000             # ↕️ حد الخانات بعد التمديد (= حد اللوحة STEP_MAX_SLOTS)
""")

# ── a birth after the request: the extended config is the layout ⇒ the request is done with the same save as the layout
rep("""        stp["t"] = float(config.get("taker_rate") or 0.001)    # 🧾 عمولة taker لشرط «ما يشتغل إذا اكو خسارة» (الأسوأ)
        state["step"] = stp
""", """        stp["t"] = float(config.get("taker_rate") or 0.001)    # 🧾 عمولة taker لشرط «ما يشتغل إذا اكو خسارة» (الأسوأ)
        state["step"] = stp
        _rq = config.get("ext_req")                           # ↕️ ولادة بعد طلب تمديد: الإعداد ممدَّد أصلاً ⇒ الطلب منفَّذ (لا يُضاف مرتين)
        if isinstance(_rq, dict) and _rq.get("id"):
            state["ext_done"] = str(_rq["id"])
""")
rep("""        if save_json(STATE_FILE, state) is not True:
            state.pop("step", None)
            return False
    lay = step_layout(""", """        if save_json(STATE_FILE, state) is not True:
            state.pop("step", None)
            state.pop("ext_done", None)
            return False
    lay = step_layout(""")

# ── the extension itself (after _born)
rep('''# ================= 📤 الأوامر: قيد قبل الإرسال · معرّف ثابت · مرة وحدة =================
def _o_live(s):''', '''def _ext_own(state):
    """🪙 عملات البوت نفسه الحرة بالمحفظة (ليست داخل أمر حي): بيعات بالذاكرة أو بالطريق · شراء منفّذ جزئياً · كسور الخطوة"""
    S = _slots(state)
    q = float(state.get("fee_dust") or 0)
    for s in S.values():
        q += float(s.get("dq") or 0)
        if s.get("side") == "sell" and not _o_live(s):
            q += _rem(s)
        elif s.get("side") == "buy":
            q += max(0.0, float(s.get("acc") or 0) - float(s.get("accf") or 0))
    return q


def _extend(state):
    """↕️ v3.37.5 (المالك 08-12: «تمديد المتدرج من الجهتين»): طلب من اللوحة (ext_req بالإعداد · معرّف جديد) يُطبَّق مرة واحدة —
    floor أدنى ⇒ مجموعات شراء ثابت جديدة تحت آخر مستوى · up أكبر ⇒ بيعات جديدة فوق أعلى مستوى من عملات المحفظة «كأنها اشتُريت»
    بقاعدتها. الجديد = خانات بوت وُلد بالأرضية/المستويات الجديدة ليست في السلّم القديم (نفس step_layout بالحرف) ⇒ البوت الممدَّد = بوت
    وُلد بالحدود الجديدة · مستويات لم تُضَف بالولادة (أصغر من حد المنصة · عملات لم تكفِ) لا تُضاف الآن. المعرّف والخانات والإعداد
    المحفوظ (step.floor / step.up) بحفظة واحدة ⇒ انقطاع بعدها لا يعيده وقبلها يعيده من جديد · طلب غير صالح ⇒ سطر ⛔ واحد."""
    rq = config.get("ext_req")
    if not isinstance(rq, dict):
        return False
    rid = str(rq.get("id") or "")
    if not rid or rid == str(state.get("ext_done") or ""):
        return False
    stp, S = state.get("step"), _slots(state)
    if not isinstance(stp, dict) or not S:
        return False

    def bad(why):
        state["ext_done"] = rid
        _commit(state, [f"⛔ [تمديد] {why} — لم يتغيّر شيء"])
        return False
    try:
        f0, u0 = float(stp.get("floor") or 0), int(stp.get("up") or 0)
        nf = float(rq["floor"]) if rq.get("floor") not in (None, "") else f0
        nu = int(rq["up"]) if rq.get("up") not in (None, "") else u0
        P0 = float(stp["P0"])
    except Exception:
        return bad("طلب غير صالح")
    same_f = nf == f0 or (f0 > 0 and abs(nf - f0) <= f0 * 1e-12)          # الأرضية كما هي (0 = بلا أرضية: 400 مستوى تحت)
    deeper = not same_f and f0 > 0 and (nf == 0 or 0 < nf < f0)             # أدنى · أو 0 = حتى 400 مستوى تحت
    if not math.isfinite(nf) or nu < 0 or nu < u0 or not (same_f or deeper) or (same_f and nu == u0):
        return bad(f"طلب غير صالح (الأرضية {_n(nf)} · المستويات فوق {nu})")
    lot, mn = INSTRUMENT_SPEC.get("lotSz"), INSTRUMENT_SPEC.get("minSz")
    A = (stp["P0"], stp["G"], stp["d"], stp["N"], stp["Q"])
    js = {r["j"] for r in step_layout(*A, f0, u0, stp["f"], lot, mn, d1=stp.get("d1"))}
    add = [r for r in step_layout(*A, nf, nu, stp["f"], lot, mn, d1=stp.get("d1")) if r["j"] not in js]
    if not add:
        return bad("لا مستوى جديداً بهذه الحدود (الأرضية الجديدة أقرب من مسافة شراء واحدة، أو بلغ البوت 400 مستوى تحت)")
    fr = max(float(stp["f"]), float(stp.get("t") or 0))
    if any(not r.get("skip") and r["sp"] * (1.0 - fr) * (1.0 - fr) <= r["bp"] for r in add):
        return bad("بيعة جديدة لا تغطي العمولتين")
    skipped = [r for r in add if r.get("skip")]
    add = [r for r in add if not r.get("skip")]
    if not add:
        return bad("كل الخانات الجديدة أصغر من حد المنصة الأدنى")
    if len(S) + len(add) > EXT_MAX:
        return bad(f"الخانات بعد التمديد {len(S) + len(add)} أكثر من الحد ({EXT_MAX})")
    inv = sorted([r for r in add if r["side"] == "sell"], key=lambda r: (r["sp"], r["j"], r["k"]))
    short = 0
    if inv:                                                   # 🪙 عملات المحفظة بعد ما يحتاجه البوت نفسه (الأقرب أولاً — مثل الولادة)
        coins = balance_direct(SYMBOL.split("-")[0], zero_ok=True)
        if coins is None:
            return False                                      # المنصة ما ردّت ⇒ الطلب ينتظر الدورة الجاية
        have, keep = coins - _ext_own(state), []
        for r in inv:
            if r["sq"] <= have + 1e-12:
                keep.append(r)
                have -= r["sq"]
        short = len(inv) - len(keep)
        if short:
            drop = {(r["j"], r["k"]) for r in inv} - {(r["j"], r["k"]) for r in keep}
            add = [r for r in add if (r["j"], r["k"]) not in drop]
        if not add:
            return bad(f"عملات المحفظة الحرة لا تكفي أي بيعة جديدة فوق (المتاح بعد بيعات البوت {_n(max(0.0, coins - _ext_own(state)))})")
    fee = float(stp["f"])
    new = {}
    for r in add:
        new[_skey(r["j"], r["k"])] = {"j": r["j"], "k": r["k"], "bp": r["bp"], "sp": r["sp"], "q": r["q"],
                                     "side": r["side"], "sq": r["sq"], "cost": 0.0, "acc": 0.0, "accv": 0.0, "accf": 0.0,
                                     "spent": round(r["sq"] * r["bp"] / (1.0 - fee), 10) if r["side"] == "sell" else 0.0,
                                     "dq": 0.0, "dc": 0.0, "cyc": 0, "n": 0, "o": None, "ext": rid}
    nb = [s for s in new.values() if s["side"] == "buy"]
    ns = [s for s in new.values() if s["side"] == "sell"]
    coin = round(sum(s["sq"] for s in ns), 12)
    basis = round(sum(s["spent"] for s in ns), 10)
    usd = round(sum(s["q"] * s["bp"] for s in nb), 6)
    parts = []
    if nb:
        gb = len({s["j"] for s in nb})
        parts.append(f"{gb} مستوى تحت حتى {_n(min(s['bp'] for s in nb))} ({len(nb)} شراء ثابت · {_n(usd)}$ حين تمتلئ)")
    if ns:
        gs = len({s["j"] for s in ns})
        parts.append(f"{gs} مستوى فوق حتى {_n(max(s['sp'] for s in ns))} ({len(ns)} بيعة · {_n(coin)} {SYMBOL.split('-')[0]} من محفظتك)")
    lines = ["↕️ [تمديد] أُضيف " + " · ".join(parts) + f" · الأرضية الآن {_n(nf)} · المستويات فوق الآن {nu}"]
    if short:
        lines.append(f"⚠️ [تمديد] عملات المحفظة كفت {len(ns)} بيعة جديدة من {len(ns) + short} — الأبعد لم تُضف")
    if skipped:
        lines.append(f"⚠️ [تمديد] {len(skipped)} خانة جديدة كميتها أصغر من حد المنصة الأدنى — لم تُضف")
    keep0 = {k: state.get(k) for k in ("ext_done", "ext_coin", "ext_basis", "ext_hist")}
    H = list(state.get("ext_hist") or [])
    H.append({"id": rid, "ts": time.time(), "floor": [f0, nf], "up": [u0, nu], "nb": len(nb), "ns": len(ns), "usd": usd, "coin": coin,
              "skip": len(skipped), "short": short})
    try:                                                      # كلها بالذاكرة ثم حفظة واحدة · خطأ بالنص ⇒ ترجع كما كانت (لا نصف تمديد)
        S.update(new)
        stp["floor"], stp["up"] = nf, nu
        state["ext_done"] = rid
        state["ext_coin"] = round(float(state.get("ext_coin") or 0) + coin, 12)     # 🪙 عملة أضافها التمديد من محفظتك (للتدقيق)
        state["ext_basis"] = round(float(state.get("ext_basis") or 0) + basis, 10)  # … بكلفتها «كأنها اشتُريت» بقاعدتها
        state["ext_hist"] = H[-20:]
        return _commit(state, lines)
    except Exception:
        for k in new:
            S.pop(k, None)
        stp["floor"], stp["up"] = f0, u0
        for k, v in keep0.items():
            if v is None:
                state.pop(k, None)
            else:
                state[k] = v
        state.pop("fx_log", None)
        raise


# ================= 📤 الأوامر: قيد قبل الإرسال · معرّف ثابت · مرة وحدة =================
def _o_live(s):''')

# ── ⏸ found by t_ext ⑩: a buy the price crossed is sent at the MARKET price (cp × 1.002) — under a ⏸ floor that could be a buy
#    UNDER the floor (the floor only looked at the slot's own price). Now: under a floor, a buy goes out only at or over it.
rep("""        if side == "buy":
            rows.sort(key=lambda t: (-t[1]["bp"], -t[1]["j"], t[1]["k"]))
            ok = (lambda s: not (fl > 0 and s["bp"] < fl))""", """        if side == "buy":
            rows.sort(key=lambda t: (-t[1]["bp"], -t[1]["j"], t[1]["k"]))
            ok = (lambda s: not (fl > 0 and min(s["bp"], cp * (1 + CROSS) if cp > 0 else s["bp"]) < fl))   # ⏸ لا شراء تحت الأرضية (ولا بسعر السوق)""")
rep("""            rows.sort(key=lambda t: (t[1]["sp"], t[1]["j"], t[1]["k"]))
            ok = (lambda s: not (ce > 0 and s["sp"] > ce))""", """            rows.sort(key=lambda t: (t[1]["sp"], t[1]["j"], t[1]["k"]))
            ok = (lambda s: not (ce > 0 and max(s["sp"], cp * (1 - CROSS) if cp > 0 else s["sp"]) > ce))   # ⏸ لا بيع فوق السقف (ولا بسعر السوق)""")

# ── the loop: after the price and the buttons, before the orders · an error closes the request (no retry every loop)
rep("""    _ri_tick(state)                                       # 💠 النسبة حيّة
    try:
        r = trade_api.get_order_list(instId=SYMBOL)""", """    _ri_tick(state)                                       # 💠 النسبة حيّة
    try:
        _extend(state)                                    # ↕️ طلب تمديد من اللوحة (مرة واحدة)
    except Exception as e:
        _rq = config.get("ext_req") if isinstance(config.get("ext_req"), dict) else {}
        if _rq.get("id") and str(_rq["id"]) != str(state.get("ext_done") or ""):
            state["ext_done"] = str(_rq["id"])
            _commit(state, [f"⛔ [تمديد] تعذّر تطبيق الطلب ({type(e).__name__}) — لم يتغيّر شيء"])
    try:
        r = trade_api.get_order_list(instId=SYMBOL)""")

open(P, "w", encoding="utf-8").write(src)
print("✅ p195 applied:", P)
