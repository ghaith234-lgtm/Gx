# 🪜↕️ v3.37.5 (المالك 08-12: «تمديد المتدرج من الجهتين سويه مع التجارب واكتشف المشاكل») — the graded-grid extension on the REAL
#   engine against the mock OKX (books = wallet at every loop). Every story is compared with a bot BORN with the new limits:
#     ① down after the price fell under the old floor · ② down before (= born with it, fill for fill) · ③ up after the price rose over
#     the old top · ④ up before · ⑤ both sides in one request · ⑥ a power cut at every moment around the request · ⑦ bad requests ⇒
#     one ⛔ line · ⑧ a new memory after the request · an older backup · ⑨ coins short for the new sells · ⑩ ⏸ buys paused ·
#     ⑪ a big extension: the window (8 per side) catches up · ⑫ with reinvest 60% · ⑬ two requests one after the other ·
#     ⑭ a bot without a floor extended up · ⑮ floor ⇒ 0 (the deepest 400 groups)
#   python3 devtests/step/t_ext.py [-q] [--only=a,b] [--every=K]
import json, math, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from okxsim import Clock, Ex, Bot, walk, D, DEFAULT_CFG

Q = "-q" in sys.argv
RI_ON = bool(DEFAULT_CFG.get("reinvest"))          # STEP_CFG 💠: the extra profit of a market-price sale is partly reinvested ⇒ MORE coins
ONLY = next((a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--only=")), None)
EVERY = int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--every=")), "1"))
res = []
BASE = {"min_price": 0.85, "up_groups": 2}          # P0 1.0 · G 3% · d 1% · 3 parts · 15$ (okxsim DEFAULT_CFG) ⇒ 5 groups under · 2 over


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:700]}"), flush=True)


def want(n):
    return ONLY is None or n in ONLY


def ext(b, rid, floor=None, up=None):
    """what the dashboard's ↕️ does: the request with its id + the extended limits in the config, one write"""
    def f(bb):
        p = os.path.join(bb.dir, f"config_{bb.ex.sym}.json")
        c = json.load(open(p))
        rq = {"id": str(rid), "ts": 1}
        if floor is not None:
            rq["floor"] = floor
            c["min_price"] = floor
        if up is not None:
            rq["up"] = up
            c["up_groups"] = up
        c["ext_req"] = rq
        json.dump(c, open(p + ".t", "w"))
        os.replace(p + ".t", p)
        bb.cfg = c
    return ("do", f)


def press(b, **kv):
    def f(bb):
        p = os.path.join(bb.dir, f"grid_state_{bb.ex.sym}.json")
        d = json.load(open(p))
        d.update(kv)
        json.dump(d, open(p + ".dash", "w"))
        os.replace(p + ".dash", p)
    return ("do", f)


def keys(b):
    return sorted(b.st["slots"])


def lines(b, mark):
    return [m for m in b.hist() if m.startswith(mark)]


def fills(ex, bot_id):
    out = []
    for oid, cl, side, px, sz, mk in ex.fills:
        if str(cl).startswith(bot_id):
            out.append((side, float(px), float(sz)))
    return out


def discipline(b):
    import re
    bad, S = [], b.st["slots"]
    L = re.compile(r"^(🟢|🔴) \[(?:شراء|بيع) فوري\] السعر: ([0-9.e+-]+) \| الكمية: ([0-9.e+-]+)(?: \| الربح: ([+-][0-9.e+-]+)\$)?.* المستوى (-?\d+) · الجزء (\d+)/")
    for m in b.fill_lines:
        x = L.match(m)
        if not x:
            continue
        s = S.get(f"{x.group(5)}:{x.group(6)}")
        px = float(x.group(2))
        if not s:
            bad.append(("unknown slot", m[:80]))
        elif x.group(1) == "🟢" and px > s["bp"] * (1 + 1e-9):
            bad.append(("bought above its price", m[:90], s["bp"]))
        elif x.group(1) == "🔴" and px < s["sp"] * (1 - 1e-9):
            bad.append(("sold under its price", m[:90], s["sp"]))
        elif x.group(1) == "🔴" and x.group(4) is not None and float(x.group(4)) <= 0:
            bad.append(("sell without profit", m[:90]))
    return bad


def pair(cfg_ref, steps_ext, steps_ref, base=100, quote=1500, ri=None, cuts=(), off=0.0):
    """the extended bot and a bot born with the new limits on the same prices"""
    extra = dict(ri or {})
    c1 = Clock(); e1 = Ex(c1, base=base, quote=quote)
    b1 = Bot(e1, dict(BASE, **extra)).run(steps_ext, cuts=cuts, off=off)
    c2 = Clock(); e2 = Ex(c2, base=base, quote=quote)
    b2 = Bot(e2, dict(BASE, **cfg_ref, **extra)).run(steps_ref)
    return b1, b2


def same_end(name, b1, b2, more=True):
    """same slots · both books = wallet · discipline · the extended bot made at least the born one's profit (bought cheaper / sold dearer)"""
    k1, k2 = keys(b1), keys(b2)
    ok(f"{name}: the same slots as a bot born with the new limits ({len(k2)})", k1 == k2, (len(k1), len(k2), sorted(set(k1) ^ set(k2))[:8]))
    ok(f"{name}: books = wallet at every loop (coins · dollars · orders · no self-cross · log) — both bots",
       not b1.errors and not b2.errors and b1.audits > 20, (b1.errors[:3], b2.errors[:3]))
    ok(f"{name}: every buy at or under its fixed price · every sell at or over its price and with profit", not discipline(b1), discipline(b1)[:4])
    p1, p2 = float(b1.st["total_profit"]), float(b2.st["total_profit"])
    if more:
        ok(f"{name}: profit {p1:.6f}$ ≥ the born bot's {p2:.6f}$ (the extension bought/sold what the price had crossed at the market price)",
           p1 >= p2 - 1e-9, (p1, p2))
    n1 = sum(int(s.get("n") or 0) for s in b1.st["slots"].values())
    n2 = sum(int(s.get("n") or 0) for s in b2.st["slots"].values())
    ok(f"{name}: the same sales slot by slot ({n1})", {k: s.get("n") for k, s in b1.st["slots"].items()} == {k: s.get("n") for k, s in b2.st["slots"].items()},
       (n1, n2))


DOWN = [1.0, 0.97, 0.94, 0.91, 0.88, 0.86]        # every old buy group (down to 0.8626) fills
UPW = [0.84, 0.86, 0.9, 0.95, 1.0, 1.04, 1.08, 1.12, 1.16]

# ── ① down after the price fell under the old floor 0.85 (bottom group 0.8626): the floor goes to 0.75 at 0.80
if want("a"):
    se = walk(DOWN + [0.82, 0.80], 12) + [ext(None, "A1", floor=0.75), ("wait", 30)] + walk([0.80, 0.785, 0.78] + UPW, 12)
    sr = walk(DOWN + [0.82, 0.80], 12) + [("wait", 30)] + walk([0.80, 0.785, 0.78] + UPW, 12)
    b1, b2 = pair({"min_price": 0.75}, se, sr)
    st = b1.st
    new = [s for s in st["slots"].values() if s.get("ext") == "A1"]
    ok("① down: 4 new groups under the old bottom (0.8375 · 0.8131 · 0.7894 · 0.7664) · 3 parts each · floor saved 0.75 · request done",
       len(new) == 12 and sorted({round(s["bp"], 4) for s in new}) == [0.7664, 0.7894, 0.8131, 0.8375] and st["step"]["floor"] == 0.75
       and st.get("ext_done") == "A1" and all(s["side"] in ("buy", "sell") for s in new), (len(new), sorted({round(s["bp"], 4) for s in new})))
    L = lines(b1, "↕️ [تمديد]")
    ok("① down: one ↕️ line · «4 مستوى تحت حتى 0.7664 (12 شراء ثابت …)» · the floor now", len(L) == 1 and "4 مستوى تحت حتى 0.7664" in L[0]
       and "12 شراء ثابت" in L[0] and "الأرضية الآن 0.75" in L[0], L)
    bx = [x for x in b1.fill_lines if x.startswith("🟢") and ("المستوى -6 " in x or "المستوى -7 " in x)]
    pxs = [float(x.split("السعر: ")[1].split(" ")[0]) for x in bx]
    ok("① down: the 2 groups the price had crossed (−6 · −7 = 6 buys) bought at once at the market price (≤ 0.80 × 1.002, under their 0.8375/0.8131)",
       len(bx) >= 6 and all(p <= 0.80 * 1.002 + 1e-9 for p in pxs[:6]), (len(bx), pxs[:8]))
    same_end("① down", b1, b2)
    ok("① down: both bots end with the same coins (everything sold back up at 1.16)", abs(b1.ex.bal["XRP"] - b2.ex.bal["XRP"]) < D("1e-6"),
       (b1.ex.bal["XRP"], b2.ex.bal["XRP"]))

# ── ② down before the fall = a bot born with the floor 0.75, fill for fill
if want("b"):
    path = walk(DOWN + [0.82, 0.80, 0.78, 0.76] + UPW, 12)
    b1, b2 = pair({"min_price": 0.75}, [("wait", 12), ext(None, "B1", floor=0.75), ("wait", 12)] + path, [("wait", 24)] + path)
    ok("② down before the fall: fill for fill the same as a bot born with the floor 0.75 (side · price · size)",
       fills(b1.ex, b1.bot_id) == fills(b2.ex, b2.bot_id) and len(fills(b1.ex, b1.bot_id)) >= 60,
       (len(fills(b1.ex, b1.bot_id)), len(fills(b2.ex, b2.bot_id))))
    same_end("② down before", b1, b2, more=False)
    ok("② down before: the same profit to the cent-millionth", abs(float(b1.st["total_profit"]) - float(b2.st["total_profit"])) < 1e-9,
       (b1.st["total_profit"], b2.st["total_profit"]))

# ── ③ up after the price rose over the old top (1.0609): 2 ⇒ 4 groups over at 1.09
UPP = [1.0, 1.02, 1.04, 1.06, 1.07, 1.09]
if want("c"):
    tail = walk([1.13, 1.16, 1.1, 1.05, 1.0, 0.98, 1.0, 1.05, 1.12, 1.16, 1.0], 12)
    se = walk(UPP, 12) + [ext(None, "C1", up=4), ("wait", 30)] + tail
    sr = walk(UPP, 12) + [("wait", 30)] + tail
    b1, b2 = pair({"up_groups": 4}, se, sr)
    st = b1.st
    new = [s for s in st["slots"].values() if s.get("ext") == "C1"]
    ok("③ up: 2 new groups over the old top (bases 1.0609 · 1.0927) · 6 sells from the wallet · up saved 4 · request done",
       len(new) == 6 and sorted({round(s["bp"], 4) for s in new}) == [1.0609, 1.0927] and st["step"]["up"] == 4 and st.get("ext_done") == "C1",
       (len(new), sorted({round(s["bp"], 4) for s in new})))
    L = lines(b1, "↕️ [تمديد]")
    ok("③ up: one ↕️ line · «2 مستوى فوق … (6 بيعة · … XRP من محفظتك)»", len(L) == 1 and "2 مستوى فوق" in L[0] and "6 بيعة" in L[0] and "من محفظتك" in L[0], L)
    sx = [x for x in b1.fill_lines if x.startswith("🔴") and "المستوى 2 · الجزء 1/" in x][:1] + \
         [x for x in b1.fill_lines if x.startswith("🔴") and "المستوى 2 · الجزء 2/" in x][:1]
    pxs = [float(x.split("السعر: ")[1].split(" ")[0]) for x in sx]
    ok("③ up: the 2 sells the price had crossed (1.0715 · 1.0821) sold at once at the market price (≥ 1.09 × 0.998)",
       len(sx) == 2 and all(p >= 1.09 * 0.998 - 1e-9 for p in pxs), (sx, pxs))
    lay = b1.m.step_layout(1.0, 0.03, 0.01, 3, 15.0, 0.85, 4, 0.0008, 0.000001, 0.1)
    want_c = sum(r["sq"] for r in lay if r["j"] in (2, 3))
    ok(f"③ up: the extension took {want_c:.6f} XRP from the wallet into the books (ext_coin = Σ of the 6 new sells, like a birth)",
       abs(float(st.get("ext_coin") or 0) - want_c) < 1e-9 and abs(float(st["ext_hist"][-1]["coin"]) - want_c) < 1e-9, (st.get("ext_coin"), want_c))
    same_end("③ up", b1, b2)
    if RI_ON:      # 💠 the 2 sells sold dearer at the market ⇒ more profit ⇒ its reinvested share buys back more coins
        ok("③ up 💠: the extended bot ends with at least the born bot's coins (its extra market-price profit reinvested)",
           b1.ex.bal["XRP"] >= b2.ex.bal["XRP"] - D("1e-6"), (b1.ex.bal["XRP"], b2.ex.bal["XRP"]))
    else:
        ok("③ up: both bots end with the same coins (all bought back at 1.0)", abs(b1.ex.bal["XRP"] - b2.ex.bal["XRP"]) < D("1e-6"),
           (b1.ex.bal["XRP"], b2.ex.bal["XRP"]))

# ── ④ up before the rise = born with 4 groups over
if want("d"):
    path = walk(UPP + [1.13, 1.16, 1.0, 0.95, 1.05, 1.15, 1.0], 12)
    b1, b2 = pair({"up_groups": 4}, [("wait", 12), ext(None, "D1", up=4), ("wait", 12)] + path, [("wait", 24)] + path)
    ok("④ up before the rise: fill for fill the same as a bot born with 4 groups over",
       fills(b1.ex, b1.bot_id) == fills(b2.ex, b2.bot_id) and len(fills(b1.ex, b1.bot_id)) > 30,
       (len(fills(b1.ex, b1.bot_id)), len(fills(b2.ex, b2.bot_id))))
    same_end("④ up before", b1, b2, more=False)

# ── ⑤ both sides in one request
if want("e"):
    path = walk(DOWN + [0.8, 0.76] + UPW + [1.0], 12)
    b1, b2 = pair({"min_price": 0.75, "up_groups": 4}, [("wait", 12), ext(None, "E1", floor=0.75, up=4), ("wait", 12)] + path,
                  [("wait", 24)] + path)
    L = lines(b1, "↕️ [تمديد]")
    ok("⑤ both sides: one request ⇒ one line «4 مستوى تحت … · 2 مستوى فوق …»", len(L) == 1 and "4 مستوى تحت" in L[0] and "2 مستوى فوق" in L[0], L)
    ok("⑤ both sides: fill for fill the same as a bot born with both", fills(b1.ex, b1.bot_id) == fills(b2.ex, b2.bot_id),
       (len(fills(b1.ex, b1.bot_id)), len(fills(b2.ex, b2.bot_id))))
    same_end("⑤ both sides", b1, b2, more=False)

# ── ⑥ a power cut at every moment around the request (before/after every save, order, cancel, log line) ⇒ applied once
if want("f"):
    pre = walk([1.0, 0.95, 0.9, 0.86, 0.82], 12)
    post = walk([0.8, 0.78, 0.9, 1.0, 1.1, 1.16], 12)
    probe = Bot(Ex(Clock(), base=100, quote=1500), dict(BASE))
    mk = {}
    probe.run(pre + [("do", lambda bb: mk.__setitem__("m0", bb.moments)), ext(None, "F1", floor=0.75, up=4)] + post)
    m0 = mk["m0"]
    span = range(m0, m0 + 80, EVERY)
    ref_keys, ref_p = keys(probe), float(probe.st["total_profit"])
    bad = []
    for n in span:
        b = Bot(Ex(Clock(), base=100, quote=1500), dict(BASE))
        b.run(pre + [ext(None, "F1", floor=0.75, up=4)] + post, cuts=[n], off=7.0)
        L = lines(b, "↕️ [تمديد]")
        why = []
        if keys(b) != ref_keys:
            why.append(("slots", len(keys(b)), len(ref_keys)))
        if len(L) != 1:
            why.append(("lines", len(L)))
        if b.st.get("ext_done") != "F1" or b.st["step"]["floor"] != 0.75 or b.st["step"]["up"] != 4:
            why.append(("done", b.st.get("ext_done"), b.st["step"]))
        if b.errors or discipline(b):
            why.append(("audit", b.errors[:2], discipline(b)[:2]))
        if abs(float(b.st.get("ext_coin") or 0) - float(probe.st.get("ext_coin") or 0)) > 1e-12:
            why.append(("ext_coin", b.st.get("ext_coin"), probe.st.get("ext_coin")))
        if b.cuts != 1:
            why.append(("no cut", b.cuts))
        if why:
            bad.append((n, why))
    ok(f"⑥ a power cut at each of {len(span)} moments around the request (off 7 s) ⇒ the extension once: the same slots · one ↕️ line · "
       f"the same wallet coins taken · books = wallet", not bad, bad[:3])

# ── ⑦ bad requests ⇒ one ⛔ line each (not every loop) and nothing changes
if want("g"):
    c = Clock(); ex = Ex(c, base=100, quote=1500)
    b = Bot(ex, dict(BASE))
    snap = {}
    b.run([("wait", 12), ("do", lambda bb: snap.__setitem__("k", keys(bb))),
           ext(None, "G1", floor=0.9), ("wait", 20),                       # a higher floor
           ext(None, "G2", floor=0.84), ("wait", 20),                      # lower, but not one whole group lower (0.8626 ⇒ next 0.8375)
           ext(None, "G3", up=1), ("wait", 20),                            # fewer groups over
           ext(None, "G4", floor=1.2), ("wait", 20),                       # over the start price
           ext(None, "G5", floor=0.85, up=2), ("wait", 20)])               # nothing new
    X = lines(b, "⛔ [تمديد]")
    ok("⑦ bad requests: 5 requests ⇒ exactly 5 ⛔ lines (once each, loops later add none) · «لم يتغيّر شيء»",
       len(X) == 5 and all("لم يتغيّر شيء" in x for x in X), X)
    ok("⑦ bad requests: «لا مستوى جديداً» for a floor less than one buy step lower", any("لا مستوى جديداً" in x for x in X), X)
    ok("⑦ bad requests: the slots are exactly as before · floor 0.85 · up 2 · the last id done", keys(b) == snap["k"]
       and b.st["step"]["floor"] == 0.85 and b.st["step"]["up"] == 2 and b.st.get("ext_done") == "G5", (b.st["step"], b.st.get("ext_done")))
    ok("⑦ bad requests: books = wallet", not b.errors, b.errors[:3])

# ── ⑧ a new memory after the request (the config is already extended) · an older backup without the request
if want("h"):
    c = Clock(); ex = Ex(c, base=100, quote=1500)
    b = Bot(ex, dict(BASE, min_price=0.75, up_groups=4, ext_req={"id": "H1", "floor": 0.75, "up": 4}))
    b.run(walk([1.0, 0.98], 12))
    c2 = Clock(); ex2 = Ex(c2, base=100, quote=1500)
    r = Bot(ex2, dict(BASE, min_price=0.75, up_groups=4)).run(walk([1.0, 0.98], 12))
    ok("⑧ new memory after the request: born with the extended limits · request marked done at birth · no ↕️ line · nothing added twice",
       keys(b) == keys(r) and b.st.get("ext_done") == "H1" and not lines(b, "↕️") and not lines(b, "⛔"), (len(keys(b)), len(keys(r)), b.st.get("ext_done")))
    # an older state (before the request) put back — e.g. a backup restore ⇒ the request applies once on it
    c3 = Clock(); ex3 = Ex(c3, base=100, quote=1500)
    b3 = Bot(ex3, dict(BASE)).run(walk([1.0, 0.97], 12))
    sp = os.path.join(b3.dir, "grid_state_XRP-USDT.json")
    old = open(sp).read()
    b3.run([ext(None, "H2", floor=0.75, up=4), ("wait", 20)])
    k_after = keys(b3)
    open(sp, "w").write(old)
    b3.run([("wait", 20)] + walk([0.9, 0.8, 1.0, 1.12], 12))
    ok("⑧ an older state without the request put back ⇒ the request applies to it once (same slots as born with the new limits)",
       keys(b3) == k_after == keys(r) and b3.st.get("ext_done") == "H2" and not b3.errors, (len(keys(b3)), len(k_after), len(keys(r)), b3.errors[:2]))

# ── ⑨ coins short for the new sells: the nearest ones that fit · a ⚠️ line · no sell ever rejected for coins
if want("i"):
    probe = Bot(Ex(Clock(), base=100, quote=1500), dict(BASE)).run([("wait", 12)])
    W0 = float(probe.W0)
    for extra, want_n in ((7.5, 1), (2.0, 0)):
        c = Clock(); ex = Ex(c, base=round(W0 + extra, 6), quote=1500)
        b = Bot(ex, dict(BASE)).run([("wait", 12), ext(None, "I1", up=4), ("wait", 20)] + walk([1.04, 1.08, 1.12, 1.16, 1.0], 12))
        new = [s for s in b.st["slots"].values() if s.get("ext") == "I1"]
        rej = [m for m in b.hist() if "رفض أمر بيع" in m]
        if want_n:
            ok(f"⑨ coins short ({extra} free): the nearest new sell that fits ({want_n}) · ⚠️ «كفت {want_n} بيعة جديدة من 6» · books = wallet · no sell rejected",
               len(new) == want_n and any("كفت 1 بيعة جديدة من 6" in m for m in b.hist()) and not b.errors and not rej
               and new[0]["k"] == 1 and new[0]["j"] == 2, (len(new), [m for m in b.hist() if "[تمديد]" in m], b.errors[:2], rej[:2]))
        else:
            X = lines(b, "⛔ [تمديد]")
            ok(f"⑨ coins short ({extra} free): no new sell fits ⇒ ⛔ «لا تكفي» · nothing added · books = wallet",
               not new and len(X) == 1 and "لا تكفي" in X[0] and not b.errors and b.st["step"]["up"] == 2, (X, b.errors[:2]))

# ── ⑩ ⏸ paused (found by this test: a crossed buy went out at the market price under the ⏸ floor): under a floor no buy goes out under it,
#     under a ceiling no sell over it — not even at the market price · ▶️ ⇒ they trade
if want("j"):
    c = Clock(); ex = Ex(c, base=100, quote=1500)
    b = Bot(ex, dict(BASE))
    seen = {"ids": set()}

    def watch(bb):
        fl = float((bb.st or {}).get("buy_floor") or 0)
        if fl > 0:
            for o in bb.ex.orders.values():
                if o["cl"].startswith(bb.bot_id) and o["side"] == "buy" and o["px"] < D(str(fl)) and o["t"] > seen.get("t0", 1e18):
                    seen["ids"].add(o["ordId"])
    b.on_loop = watch
    b.run(walk(DOWN + [0.82, 0.80], 12) + [press(None, pause_buy=True), ("wait", 12), ("do", lambda bb: seen.__setitem__("t0", bb.clock.t)),
                                           ("px", 0.78, 12), ext(None, "J1", floor=0.75), ("wait", 40)])
    got = [x for x in b.fill_lines if x.startswith("🟢") and ("المستوى -6 " in x or "المستوى -7 " in x or "المستوى -8 " in x)]
    ok("⑩ ⏸ buys paused at 0.80, the price at 0.78: the extension is added (12 buys) but no buy goes out under the floor — not even the "
       "3 groups the price crossed (0.8375 · 0.8131 · 0.7894)", not seen["ids"] and not got and b.st.get("ext_done") == "J1"
       and len([s for s in b.st["slots"].values() if s.get("ext") == "J1"]) == 12, (len(seen["ids"]), len(got)))
    b.run([("px", 0.81, 24)])
    got = [x for x in b.fill_lines if x.startswith("🟢") and ("المستوى -6 " in x or "المستوى -7 " in x)]
    ok("⑩ still paused, the price back over the floor (0.81): the crossed buys over the floor buy at the market price (≥ 0.80) — as the ⏸ "
       "floor says («الشراءات تحتها تنتظر»): −6 · −7 (0.8375 · 0.8131 ⇒ 6 buys)", len(got) == 6 and all(float(x.split("السعر: ")[1].split(" ")[0]) >= 0.80 for x in got) and not seen["ids"],
       (len(got), got[:2]))
    b.run([press(None, buy_floor=0), ("px", 0.78, 30)])
    got = [x for x in b.fill_lines if x.startswith("🟢") and ("المستوى -6 " in x or "المستوى -7 " in x or "المستوى -8 " in x)]
    ok("⑩ ▶️ buys back on ⇒ the 9 buys the price crossed bought · books = wallet", len(got) == 9 and not b.errors, (len(got), b.errors[:2]))
    # ⏸ sells: paused at 1.07 (ceiling), the price 1.12, up 2 ⇒ 4: the new sells the price crossed wait (no sell over the ceiling)
    c = Clock(); ex = Ex(c, base=100, quote=1500)
    b = Bot(ex, dict(BASE))
    b.run(walk([1.0, 1.04, 1.07], 12) + [press(None, pause_sell=True), ("wait", 12), ("px", 1.12, 12), ext(None, "J2", up=4), ("wait", 40)])
    sold = [x for x in b.fill_lines if x.startswith("🔴") and ("المستوى 2 " in x or "المستوى 3 " in x)]
    ok("⑩ ⏸ sells paused at 1.07, the price at 1.12: the 6 new sells are added but none goes out over the ceiling",
       not sold and len([s for s in b.st["slots"].values() if s.get("ext") == "J2"]) == 6 and not b.errors, (len(sold), b.errors[:2]))
    b.run([press(None, sell_ceiling=0), ("wait", 30)])
    sold = [x for x in b.fill_lines if x.startswith("🔴") and ("المستوى 2 " in x or "المستوى 3 " in x)]
    ok("⑩ ▶️ sells back on ⇒ the 5 sells the price crossed (1.0715 … 1.1146) sold at the market price · books = wallet",
       len(sold) == 5 and all(float(x.split("السعر: ")[1].split(" ")[0]) >= 1.12 * 0.998 - 1e-9 for x in sold) and not b.errors, (len(sold), b.errors[:2]))

# ── ⑪ a big extension under the price: never more than 8 buys on OKX · all the crossed buys catch up
if want("k"):
    c = Clock(); ex = Ex(c, base=100, quote=3000)
    b = Bot(ex, dict(BASE))
    mx = [0]
    b.on_loop = lambda bb: mx.__setitem__(0, max(mx[0], sum(1 for o in bb.ex.pending() if o["cl"].startswith(bb.bot_id) and o["side"] == "buy")))
    b.run(walk(DOWN + [0.8, 0.75, 0.7], 12) + [ext(None, "K1", floor=0.55), ("wait", 60)])
    new = [s for s in b.st["slots"].values() if s.get("ext") == "K1"]
    crossed = [s for s in new if s["bp"] > 0.7 * 1.002]
    ok(f"⑪ big extension at 0.70 (floor 0.85 ⇒ 0.55 · {len(new)} new buys): never more than 8 buys on OKX ({mx[0]})", mx[0] <= 8, mx)
    ok(f"⑪ big extension: all {len(crossed)} buys the price had crossed bought within a minute, each under its fixed price",
       crossed and all(s["side"] == "sell" for s in crossed) and not discipline(b) and not b.errors, (len(crossed), sum(s["side"] == "sell" for s in crossed), b.errors[:2]))
    b.run(walk([0.75, 0.85, 1.0, 1.16], 12))
    ok("⑪ big extension: back up to 1.16 ⇒ everything sold with profit · books = wallet",
       all(s["side"] == "buy" for s in b.st["slots"].values() if s["j"] < 0) and not discipline(b) and not b.errors, b.errors[:2])

# ── ⑫ with reinvest 60%: the same story ① audited with the reinvest books
if want("l"):
    RI = {"reinvest": True, "reinvest_pct": 60}
    se = walk(DOWN + [0.82, 0.80], 12) + [ext(None, "L1", floor=0.75, up=4), ("wait", 30)] + walk([0.80, 0.78] + UPW + [1.0, 1.1, 1.0], 12)
    sr = walk(DOWN + [0.82, 0.80], 12) + [("wait", 30)] + walk([0.80, 0.78] + UPW + [1.0, 1.1, 1.0], 12)
    b1, b2 = pair({"min_price": 0.75, "up_groups": 4}, se, sr, ri=RI)
    ok("⑫ reinvest 60%: books = wallet (with the reinvest pots) at every loop · discipline · the same slots",
       not b1.errors and not discipline(b1) and keys(b1) == keys(b2) and b1.st.get("reinvest"), (b1.errors[:3], discipline(b1)[:2]))
    ok("⑫ reinvest 60%: the new slots grow like the old ones (their pots exist after their sales)",
       any(k in ((b1.st.get("reinvest") or {}).get("levels") or {}) for k, s in b1.st["slots"].items() if s.get("ext") == "L1"),
       list(((b1.st.get("reinvest") or {}).get("levels") or {}))[:10])

# ── ⑬ two requests one after the other (down, then up, then down again)
if want("m"):
    path = walk(DOWN + [0.8, 0.75, 0.72] + UPW + [1.0], 12)
    b1, b2 = pair({"min_price": 0.7, "up_groups": 4},
                  [("wait", 12), ext(None, "M1", floor=0.8), ("wait", 12), ext(None, "M2", up=4), ("wait", 12), ext(None, "M3", floor=0.7), ("wait", 12)] + path,
                  [("wait", 48)] + path)
    L = lines(b1, "↕️ [تمديد]")
    ok("⑬ three requests one after the other ⇒ three ↕️ lines · fill for fill the same as a bot born with the last limits",
       len(L) == 3 and fills(b1.ex, b1.bot_id) == fills(b2.ex, b2.bot_id) and len(b1.st.get("ext_hist") or []) == 3, (len(L), len(fills(b1.ex, b1.bot_id)), len(fills(b2.ex, b2.bot_id))))
    same_end("⑬ three requests", b1, b2, more=False)

# ── ⑭ a bot born WITHOUT a floor (0 = 400 groups under) ⇒ an up-only request is applied (it was refused as «طلب غير صالح»)
if want("n"):
    NF = {"min_price": 0}
    tail = walk([1.13, 1.16, 1.1, 1.0, 0.97, 1.0], 12)
    b1, b2 = pair({"up_groups": 4}, walk(UPP, 12) + [ext(None, "N1", up=4), ("wait", 30)] + tail, walk(UPP, 12) + [("wait", 30)] + tail, ri=NF)
    L = lines(b1, "↕️ [تمديد]")
    ok("⑭ no floor: up 2 ⇒ 4 applied (one ↕️ line, no ⛔) · the floor stays 0 (400 groups under) · 1200 buys + 12 sells",
       len(L) == 1 and not lines(b1, "⛔ [تمديد]") and b1.st["step"]["floor"] == 0 and b1.st["step"]["up"] == 4
       and sum(1 for s in b1.st["slots"].values() if s["j"] < 0) == 1200, (L, lines(b1, "⛔ [تمديد]"), b1.st["step"].get("floor"), len(b1.st["slots"])))
    same_end("⑭ no floor", b1, b2)

# ── ⑮ floor 0.85 ⇒ 0 (= down to the deepest 400 groups) before the fall = a bot born without a floor, fill for fill
if want("o"):
    path = walk(DOWN + [0.82, 0.78, 0.74] + UPW, 12)
    b1, b2 = pair({"min_price": 0}, [("wait", 12), ext(None, "O1", floor=0), ("wait", 12)] + path, [("wait", 24)] + path)
    L = lines(b1, "↕️ [تمديد]")
    ok("⑮ floor ⇒ 0: one ↕️ line «395 مستوى تحت» · the floor saved 0 · fill for fill the same as a bot born without a floor",
       len(L) == 1 and "395 مستوى تحت" in L[0] and b1.st["step"]["floor"] == 0 and fills(b1.ex, b1.bot_id) == fills(b2.ex, b2.bot_id),
       (L, b1.st["step"].get("floor"), len(fills(b1.ex, b1.bot_id)), len(fills(b2.ex, b2.bot_id))))
    same_end("⑮ floor ⇒ 0", b1, b2, more=False)

n_ok = sum(res)
print(f"{'✅' if n_ok == len(res) else '❌'} t_ext: {n_ok}/{len(res)}")
sys.exit(0 if n_ok == len(res) else 1)
