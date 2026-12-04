# 🔀💵 شبكة عملتين — the dollar between the two legs (the owner 04-12: «عندما يبيع عملة ويشتري اخرى او العكس هل يحسب الدولار بالمضبوط
#   بدون ما يبقي شي منه زاىد او ناقص ، او عندما باع هل راح يكون مضمون الشراء او العكس انا اريد تفحص كل شيء حتى ما يضيع شي»).
#   The REAL engine on the fake exchange (pairsim). Besides pairsim's own audit at every loop (every coin of the wallet = the bot's
#   books to 1e-8), this reads the dollar from the EXCHANGE side — the bot's own orders, fill by fill:
#     ① every swap spends all the dollar it can: what is left is smaller than the smallest order OKX accepts (it waits in the bot's
#        books and goes back to coins with the next sale) · the dollar of the bot's orders = usd_booked at every loop · it never
#        goes below zero (the bot never spends a dollar that is not its own)
#     ② the profit shown is real: main_book − main_start + the cost still invested = total_profit (to 1e-8)
#     ③ chaos for hours (random walk · both coins move against the dollar · lost/ambiguous/late answers · refused second legs ·
#        another bot freezing the dollar · partial fills · jumps between the legs · power cuts) — main · other · half ·
#        three coin specs (SOL · BTC with tiny steps · XLM with a minimum of 10 coins)
#     ④ the second leg is not possible for 3 hours (another bot holds every free dollar) ⇒ the dollar stays booked, then the
#        swap completes with exactly that dollar — one buy, no double
#     ⑤ the internet goes down right after the first leg for an hour · the exchange refuses the second leg 40 times in a row
#     ⑥ the main coin jumps 3% between the two legs of a sale and does not come back ⇒ waits 10 minutes, then completes (the
#        dollar is exact; only the price was not)
#     ⑦ (v3.36.93 · the owner: «اضف الربح يذهب للدولار وجربه بكل التفاصيل اخاف يوجد ثغرات») profit to the dollar: a sale buys back
#        only its cost in XRP — the rest is the profit in USDT (free in the wallet, not the bot's): the cost comes back whole even
#        with partial fills · OKB fees · VIP fees · a dollar frozen for hours · a jump that stays (then no dollar profit, the XRP loss
#        written as it is) · the dollar of the bot's orders = its books + the dollar profit · the dollar profit = Σ of the 🔴 lines
#     ⑧ a sale whose dollar cannot buy the smallest XRP order while the leftover dollar of an earlier swap rides with it: that
#        leftover's cost stays with the bot (v3.36.92 dropped it — the next sale then showed it as profit)
#   python3 devtests/pair/t_usd.py [--only=N] [--salt=X] [-q]        (--salt: ③ on another market path · the same path every run without it)
import math, os, random, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairsim as P

D = P.D
ONLY = next((a[7:] for a in sys.argv[1:] if a.startswith("--only=")), None)
Q_ = "-q" in sys.argv
SALT = next((a[7:] for a in sys.argv[1:] if a.startswith("--salt=")), "")      # ③ another market path on purpose (the same path every run without it)
RES = []


def check(name, ok, info=""):
    RES.append(bool(ok))
    if not Q_ or not ok:
        print(("✅" if ok else "❌"), name, ("· " + info) if info else "", flush=True)


def T(n):
    return ONLY is None or ONLY == str(n)


SPECS = {"SOL": dict(px="150", tick="0.01", lot="0.000001", mn="0.01"),
         "BTC": dict(px="95000", tick="0.1", lot="0.00000001", mn="0.00001"),
         "XLM": dict(px="0.25", tick="0.00001", lot="0.0001", mn="10")}
MAIN_SPEC = dict(px="2.0", tick="0.0001", lot="0.000001", mn="1")


class UBot(P.PBot):
    """PBot + the exchange-side dollar audit + one record per closed swap"""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.swaps, self.usd_err, self.usd_min, self.book_max = [], [], D(0), D(0)
        self.h0 = None
        self.main0 = None
        self.booked_since, self.booked_long = None, 0.0

    def _load(self):
        m = super()._load()
        close0, me = m._close_op, self

        def _close_op(state, op):
            pr = state.get("pair") or {}
            tgt = m.INST_O if op["kind"] == "buy" else m.INST_M
            i = me.ex.ins[tgt]
            mn = max(i["mn"], i["lot"])
            px_up = me.ex.ask(tgt) * (1 + D(str(pr.get("capb") or pr.get("cap") or 0)))
            pu0 = D(str(state.get("profit_usd") or 0))
            rec = {"kind": op["kind"], "left": D(str(max(0.0, float(op.get("usd") or 0)))), "bound": mn * px_up * D("1.05") + D("1e-9"),
                   "sold": D(str(op.get("sold") or 0)), "got": D(str(op.get("got") or 0)), "t": me.clock.t, "pu": bool(op.get("pu"))}
            if op.get("pu") and op["kind"] == "sell":                # 💵 how much XRP of the cost was still missing at the close
                rec["short"] = D(str(m._pu_left(state, op)))
                rec["tol"] = D(str(m._pu_tol()))
            me.swaps.append(rec)
            try:
                r = close0(state, op)
            except P.Cut:
                # ⚡ the power went inside the close: it happened only if its one save reached the disk (the swap gone from the saved state) ·
                #    else the restart closes the same swap again ⇒ a new record (this one never happened)
                if (me.state().get("op") or None) is not None:
                    me.swaps.remove(rec)
                else:
                    rec["pu_got"] = D(str(state.get("profit_usd") or 0)) - pu0
                raise
            rec["pu_got"] = D(str(state.get("profit_usd") or 0)) - pu0
            return r
        m._close_op = _close_op
        return m

    def usd_of_orders(self):
        """the dollar the bot's own orders moved (sells: + value − a dollar fee · buys: − value) · and its lowest point fill by fill"""
        ex = self.ex
        run, low = D(0), D(0)
        mine = {oid for oid, o in ex.orders.items() if str(o["cl"]).startswith(self.bot_id)}
        for oid, cl, inst, side, px, sz in ex.fills:
            if oid not in mine:
                continue
            base, quote = inst.split("-")
            if quote != "USDT":
                continue
            val = px * sz
            if side == "sell":
                run += val - (val * ex.taker if ex.fee_mode != "okb" else 0)
            else:
                run -= val
            low = min(low, run)
        return run, low

    def audit(self, final=False):
        super().audit(final)
        st = self.st or {}
        if not st.get("slots"):
            return
        if self.h0 is None:
            self.h0 = sum(D(str(s.get("c") or 0)) + D(str(s.get("dc") or 0)) for s in st["slots"].values()) + D(str(st.get("dust_cost") or 0))
            self.main0 = D(str(st.get("main_start") or 0))
        run, low = self.usd_of_orders()
        self.usd_min = min(self.usd_min, low)
        op = st.get("op") or {}
        unread = any(op.get(n) and op[n].get("st") != "done" for n in ("a", "b")) if op else False
        held = D(str(st.get("usd_dust") or 0)) + (D(str(op.get("usd") or 0)) if op else D(0))
        pu = D(str(st.get("profit_usd") or 0))                     # 💵 profit to the dollar: free in the wallet (left the bot's books)
        if not unread and abs(run - held - pu) > D("1e-8"):
            self.usd_err.append(f"t={self.clock.t:.0f}: the bot's orders moved {run} USDT ≠ its books {held} + the dollar profit {pu}")
        self.book_max = max(self.book_max, held)
        self.dust_max = max(getattr(self, "dust_max", D(0)), D(str(st.get("usd_dust") or 0)))
        if op and float(op.get("usd") or 0) > 0:
            self.booked_since = self.booked_since or self.clock.t
            self.booked_long = max(self.booked_long, self.clock.t - self.booked_since)
        else:
            self.booked_since = None

    def profit_identity(self):
        st = self.state()
        h = sum(D(str(s.get("c") or 0)) + D(str(s.get("dc") or 0)) for s in st["slots"].values()) + D(str(st.get("dust_cost") or 0))
        lhs = D(str(st["main_book"])) - self.main0 + h - self.h0
        return lhs, D(str(st.get("total_profit") or 0))


def mk_market(other="SOL", seed=1, usdt="0", bal_main="2000", bal_other=None, **kw):
    clock = P.Clock()
    o = SPECS[other]
    bo = bal_other or {"SOL": "10", "BTC": "0.016", "XLM": "6000"}[other]
    return P.PEx(clock, insts={"XRP-USDT": dict(MAIN_SPEC), f"{other}-USDT": dict(o)}, bal={"XRP": bal_main, other: bo, "USDT": usdt}, seed=seed, **kw)


def common(bot, name, sales_min=1, pu_min=1):
    st = bot.state()
    check(f"{name} · the wallet = the books at every loop ({bot.audits} checks · max Δ {bot.max_dev})", not bot.errors, (bot.errors or [""])[0][:220])
    run, _ = bot.usd_of_orders()
    check(f"{name} · ① the dollar from the exchange side (the bot's own orders, fill by fill) = the bot's books at every loop · now "
          f"{float(run):.6f} USDT", not bot.usd_err, (bot.usd_err or [""])[0][:220])
    check(f"{name} · ① never below zero: the bot never spent a dollar that is not its own (lowest {float(bot.usd_min):.2e})", bot.usd_min >= D("-1e-9"))
    met = [s for s in bot.swaps if s.get("pu") and s["kind"] == "sell" and s["pu_got"] > 0]     # 💵 the leftover IS the dollar profit
    over = [s for s in bot.swaps if s not in met and s["left"] > s["bound"]]
    lmax = max((s["left"] for s in bot.swaps if s not in met), default=D(0))
    check(f"{name} · ① every swap spent all the dollar it could ({len(bot.swaps)} swaps · the most left after one {float(lmax):.4f} USDT — "
          f"less than the smallest order OKX accepts)", not over, str(over[:1])[:220])
    dm = getattr(bot, "dust_max", D(0))
    check(f"{name} · ① the leftover dollar waiting for the next sale stayed small (at most {float(dm):.4f} USDT — counted for the bot, "
          f"not lost)", dm < D("10"), f"{dm}")
    if any(s.get("pu") for s in bot.swaps):
        st_ = bot.state()
        short = [s for s in met if s["short"] > s["tol"]]
        mx = max((s["short"] for s in met), default=D(0))
        check(f"{name} · 💵 every sale with a dollar profit bought back its whole cost in XRP first ({len(met)} sales · the most missing "
              f"{float(mx):.2e} XRP — within one OKX step)", len(met) >= pu_min and not short, str(short[:1])[:200])
        check(f"{name} · 💵 the dollar left after each of those sales = the dollar profit written (Σ {float(sum((s['pu_got'] for s in met), D(0))):.6f} "
              f"= profit_usd {float(st_.get('profit_usd') or 0):.6f} USDT)",
              all(abs(s["pu_got"] - s["left"]) <= D("1e-9") for s in met)
              and abs(sum((s["pu_got"] for s in met), D(0)) - D(str(st_.get("profit_usd") or 0))) <= D("1e-8"))
        loss = [s for s in bot.swaps if s.get("pu") and s["kind"] == "sell" and s["got"] > 0 and s not in met]
        check(f"{name} · 💵 a sale that could not buy back its cost wrote no dollar profit — its small leftover stayed the bot's "
              f"({len(loss)} such sales)", all(s["left"] <= s["bound"] and s["short"] > s["tol"] for s in loss), str(loss[:1])[:200])
    lhs, tp = bot.profit_identity()
    check(f"{name} · ② the profit shown is real: XRP gained + still invested = total_profit ({float(tp):.6f} XRP)", abs(lhs - tp) <= D("1e-8"),
          f"{lhs} vs {tp}")
    ns = sum(1 for s in bot.swaps if s["kind"] == "sell" and s["got"] > 0)
    check(f"{name} · nothing in flight at the end · no line twice · {ns} sales", not st.get("op") and not bot.dup and ns >= sales_min,
          f"op={bool(st.get('op'))} dup={bot.dup[:1]}")
    return st


def walk(ex, other, n, seed, dt=10, vol=0.004, mvol=0.003, rev=0.02):
    """the ratio: a mean-reverting random walk · XRP's dollar price moves on its own (both coins move against the dollar)"""
    rnd = random.Random(seed)
    r0 = float(ex.ins[f"{other}-USDT"]["px"]) / float(ex.ins["XRP-USDT"]["px"])
    lr, lm = 0.0, 0.0
    steps = []
    for i in range(n):
        lr += -rev * lr + rnd.gauss(0, vol)
        lm += -0.002 * lm + rnd.gauss(0, mvol)
        mp = float(MAIN_SPEC["px"]) * math.exp(lm)
        op_ = r0 * math.exp(lr) * mp

        def f(b, mp=mp, op_=op_):
            ex.set("XRP-USDT", D(mp).quantize(D(MAIN_SPEC["tick"])))
            ex.set(f"{other}-USDT", max(D(SPECS[other]["tick"]), D(op_).quantize(D(SPECS[other]["tick"]))))
        steps.append((10 + i * dt, f))
    return steps


# ③ chaos for hours — three profit modes × three coin specs
if T(3):
    for other in ("SOL", "BTC", "XLM"):
        for pt in ("main", "other", "half", "usd"):
            seed = zlib.crc32(f"{other}|{pt}|{SALT}".encode()) % 10007          # not hash(): it changes every run
            ex = mk_market(other, seed=seed)
            ex.ins[f"{other}-USDT"]["depth"] = D(SPECS[other]["mn"]) * 40           # thin book ⇒ partial fills
            ex.ins["XRP-USDT"]["depth"] = D("60")
            rnd = random.Random(seed)
            mv = 20.0
            cfg = {"down_levels": 12, "up_levels": 8, "profit_to": pt, "main_value": mv, "grid_percentage": 0.015}
            bot = UBot(ex, sym=f"{other}-XRP", cfg=cfg)
            frz = {"until": 0.0}

            def fault(op, p, rnd=rnd):
                if op != "place" or rnd.random() > 0.15:
                    return None
                buy_leg = p.get("side") == "buy"
                return rnd.choice(["lost", "drop", ("ambig", True), ("ambig", False), ("late", 4)]
                                  + ([("code", "51008"), ("code", "51008"), ("code", "50001")] if buy_leg else []))
            ex.fault = fault

            def between(o, rnd=rnd, ex=ex, other=other, frz=frz):
                if o["side"] != "sell" or o["acc"] <= 0:
                    return
                x = rnd.random()
                if x < 0.08:                                                # a jump between the legs
                    tgt = "XRP-USDT" if o["inst"] != "XRP-USDT" else f"{other}-USDT"
                    ex.set(tgt, max(ex.ins[tgt]["tick"], (ex.ins[tgt]["px"] * D(str(1 + rnd.uniform(-0.03, 0.03)))).quantize(ex.ins[tgt]["tick"])))
                elif x < 0.14:                                              # another bot freezes every free dollar for a while
                    ex.foreign["USDT"] += ex.avail("USDT")
                    frz["until"] = ex.clock.t + rnd.uniform(30, 1800)
            ex.after_place = between

            def unfreeze(b, ex=ex, frz=frz):
                if frz["until"] and ex.clock.t >= frz["until"]:
                    ex.foreign.clear()
                    frz["until"] = 0.0
            bot.on_loop = unfreeze
            steps = walk(ex, other, 1500, seed)
            calm = 10 + 1500 * 10
            steps.append((calm, lambda b, ex=ex: (ex.foreign.clear(), setattr(ex, "fault", None), setattr(ex, "after_place", None))))
            cuts = set(rnd.sample(range(200, 60000), 25))
            bot.run(steps, end=calm + 900, cut_at=cuts)
            common(bot, f"③ {other} · profit to {pt} · {bot.restarts} power cuts", sales_min=5)
            if pt == "usd":
                st = bot.state()
                check(f"③ {other} · usd: the profit is dollars (profit_usd {float(st.get('profit_usd') or 0):.4f} USDT) — the XRP part only "
                      f"rounding ({float(st.get('total_profit') or 0):+.2e} XRP)", float(st.get("profit_usd") or 0) > 0 and not float(st.get("profit_other") or 0))
            elif pt != "main":
                st = bot.state()
                check(f"③ {other} · {pt}: the second coin kept as profit = what the wallet holds for it", float(st.get("profit_other") or 0) > 0,
                      f"profit_other {st.get('profit_other')}")
            bot.cleanup()

# ④ the second leg is not possible for 3 hours: another bot holds every free dollar
if T(4):
    ex = mk_market("SOL")
    bot = UBot(ex, sym="SOL-XRP", cfg={"down_levels": 3, "up_levels": 0})
    xrp = ex.ins["XRP-USDT"]["px"]
    hold = {"n": 0, "usd": None, "seen": []}

    def steal(o):
        if o["side"] == "sell" and o["inst"] == "XRP-USDT" and o["acc"] > 0 and hold["n"] == 0:
            hold["n"] = 1
            ex.foreign["USDT"] += ex.avail("USDT")
    ex.after_place = steal

    def watch(b):
        st = b.st or {}
        if st.get("op") and float((st["op"] or {}).get("usd") or 0) > 0:
            hold["seen"].append(float(st.get("usd_booked") or 0))
    bot.on_loop = watch
    steps = [(10, lambda b: ex.set("SOL-USDT", (D(75) / D("1.0205") * xrp).quantize(D("0.01")))),
             (10800, lambda b: ex.foreign.clear()),
             (11000, lambda b: ex.set("SOL-USDT", (D(75) * D("1.0005") * xrp).quantize(D("0.01"))))]      # back up: its sale
    bot.run(steps, end=11300)
    st = common(bot, "④ 3 hours without the dollar")
    buys = [s for s in bot.swaps if s["kind"] == "buy" and s["got"] > 0]
    seen = hold["seen"]
    check(f"④ the dollar stayed booked for the bot the whole time (the dashboard reserves it) — {seen[0] if seen else 0:.4f} USDT for "
          f"{bot.booked_long / 3600:.1f} hours, the same number every check", seen and max(seen) - min(seen) < 1e-9 and bot.booked_long >= 10700,
          f"{len(seen)} checks · {min(seen) if seen else None}..{max(seen) if seen else None}")
    check("④ then the swap completed — one buy, not two", len(buys) == 1 and sum(1 for l in bot.lines if l.startswith("🟢")) == 1,
          f"{len(buys)} buys")
    check("④ the refusals were written to the log (not silent)", any("[إكمال التبديل]" in l and "رُفض" in l for l in bot.lines))
    bot.cleanup()

# ⑤ the internet goes down right after the first leg for an hour · then OKX refuses the second leg 40 times in a row
if T(5):
    for mode in ("net", "refuse"):
        ex = mk_market("SOL")
        bot = UBot(ex, sym="SOL-XRP", cfg={"down_levels": 3, "up_levels": 0})
        xrp = ex.ins["XRP-USDT"]["px"]
        s5 = {"n": 0, "ref": 0}

        def after(o, s5=s5, ex=ex, mode=mode):
            if o["side"] == "sell" and o["inst"] == "XRP-USDT" and o["acc"] > 0 and s5["n"] == 0:
                s5["n"] = 1
                if mode == "net":
                    ex.down = True
        ex.after_place = after

        def fault(op, p, s5=s5, mode=mode):
            if mode == "refuse" and op == "place" and p.get("side") == "buy" and s5["ref"] < 40:
                s5["ref"] += 1
                return ("code", "51008")
            return None
        ex.fault = fault
        steps = [(10, lambda b, ex=ex: ex.set("SOL-USDT", (D(75) / D("1.0205") * xrp).quantize(D("0.01")))),
                 (3600, lambda b, ex=ex: setattr(ex, "down", False)),
                 (5000, lambda b, ex=ex: ex.set("SOL-USDT", (D(75) * D("1.0005") * xrp).quantize(D("0.01"))))]
        bot.run(steps, end=5400)
        common(bot, f"⑤ {'the internet down for an hour after the first leg' if mode == 'net' else 'the second leg refused 40 times'}")
        buys = [s for s in bot.swaps if s["kind"] == "buy" and s["got"] > 0]
        check(f"⑤ {mode}: completed with one buy", len(buys) == 1, f"{len(buys)}")
        bot.cleanup()

# ⑥ XRP jumps 3% between the two legs of a sale and stays there
if T(6):
    ex = mk_market("SOL")
    bot = UBot(ex, sym="SOL-XRP", cfg={"down_levels": 0, "up_levels": 2})
    s6 = {"n": 0}

    def jump(o):
        if o["side"] == "sell" and o["inst"] == "SOL-USDT" and o["acc"] > 0 and s6["n"] == 0:
            s6["n"] = 1
            ex.set("XRP-USDT", ex.ins["XRP-USDT"]["px"] * D("1.03"))
    ex.after_place = jump
    xrp = ex.ins["XRP-USDT"]["px"]
    t0 = ex.clock.t
    bot.run([(10, lambda b: ex.set("SOL-USDT", (D(75) * D("1.0215") * xrp).quantize(D("0.01"))))], end=1200)
    common(bot, "⑥ a 3% jump between the legs that stays")
    sl = [l for l in bot.lines if l.startswith("🔴")]
    waited = [s for s in bot.swaps if s["kind"] == "sell"]
    check("⑥ waited for a price that does not lose (up to 10 minutes) — then completed, the loss written as it is",
          any("قفز بين الرجلين" in l for l in bot.lines) and waited and waited[0]["t"] - t0 >= 600 and sl and "الربح: -" in sl[0],
          f"closed after {(waited[0]['t'] - t0) if waited else 0:.0f} s · " + (sl or [""])[0][:200])
    bot.cleanup()

# ⑦ profit to the dollar: the cases that could leave the XRP short or count a dollar twice
if T(7):
    def lv(ex, k):
        xrp = ex.ins["XRP-USDT"]["px"]
        return lambda b: ex.set("SOL-USDT", (D(75) * D("1.02") ** k * (D("1.0005") if k > 0 else D("0.9995")) * xrp).quantize(D("0.01")))

    # a) OKB fees (the bought coin arrives whole) · b) a VIP fee (0.08%) lower than the setting (0.1%) — leg B's fee is read from leg A's
    for tag, kw in (("OKB fees", dict(fee_mode="okb")), ("a VIP fee 0.08%", dict(taker="0.0008")), ("a higher fee 0.15%", dict(taker="0.0015"))):
        ex = mk_market("SOL", seed=71, **kw)
        if kw.get("fee_mode") == "okb":
            ex.bal["OKB"] = D(10)
        bot = UBot(ex, sym="SOL-XRP", cfg={"down_levels": 8, "up_levels": 6, "profit_to": "usd", "grid_percentage": 0.015})
        bot.run(walk(ex, "SOL", 700, 71), end=10 + 700 * 10 + 300)
        st = common(bot, f"⑦ usd · {tag}", sales_min=3)
        bot.cleanup()

    # c) partial fills: 7 XRP and 0.05 SOL per order at the best price — the cost comes back in several XRP buys
    ex = mk_market("SOL", seed=72)
    ex.ins["XRP-USDT"]["depth"] = D(7)
    ex.ins["SOL-USDT"]["depth"] = D("0.05")
    bot = UBot(ex, sym="SOL-XRP", cfg={"down_levels": 8, "up_levels": 6, "profit_to": "usd", "grid_percentage": 0.015})
    bot.run(walk(ex, "SOL", 700, 72), end=10 + 700 * 10 + 300)
    common(bot, "⑦ usd · partial fills on both legs", sales_min=3)
    bot.cleanup()

    # d) another bot holds every free dollar for 3 hours right after the SOL of a sale is sold
    ex = mk_market("SOL", seed=73)
    bot = UBot(ex, sym="SOL-XRP", cfg={"down_levels": 0, "up_levels": 2, "profit_to": "usd"})
    h7 = {"n": 0, "seen": []}

    def steal7(o):
        if o["side"] == "sell" and o["inst"] == "SOL-USDT" and o["acc"] > 0 and h7["n"] == 0:
            h7["n"] = 1
            ex.foreign["USDT"] += ex.avail("USDT")
    ex.after_place = steal7

    def watch7(b):
        st = b.st or {}
        if st.get("op"):
            h7["seen"].append((float(st.get("usd_booked") or 0), float(st.get("profit_usd") or 0)))
    bot.on_loop = watch7
    bot.run([(10, lv(ex, 1)), (10800, lambda b: ex.foreign.clear())], end=11200)
    st = common(bot, "⑦ usd · the dollar frozen 3 hours between the legs of a sale")
    seen = h7["seen"]
    check("⑦ d: while it waited, ALL the dollar of the sale stayed booked for the bot (the profit too — it is not profit until the XRP is back) "
          f"· {seen[0][0] if seen else 0:.4f} USDT for {bot.booked_long / 3600:.1f} hours · no dollar profit written meanwhile",
          seen and max(x[0] for x in seen) - min(x[0] for x in seen) < 1e-9 and all(x[1] == 0 for x in seen) and bot.booked_long >= 10700)
    check("⑦ d: then the XRP came back and the rest became the dollar profit", float(st.get("profit_usd") or 0) > 0 and float(st.get("usd_booked") or 0) < 0.5,
          f"profit_usd {st.get('profit_usd')} · usd_booked {st.get('usd_booked')}")
    bot.cleanup()

    # e) XRP jumps 3% between the legs of a sale and stays: no dollar profit — the XRP loss written as it is
    ex = mk_market("SOL", seed=74)
    bot = UBot(ex, sym="SOL-XRP", cfg={"down_levels": 0, "up_levels": 2, "profit_to": "usd"})
    s7 = {"n": 0}

    def jump7(o):
        if o["side"] == "sell" and o["inst"] == "SOL-USDT" and o["acc"] > 0 and s7["n"] == 0:
            s7["n"] = 1
            ex.set("XRP-USDT", ex.ins["XRP-USDT"]["px"] * D("1.03"))
    ex.after_place = jump7
    xrp = ex.ins["XRP-USDT"]["px"]
    bot.run([(10, lambda b: ex.set("SOL-USDT", (D(75) * D("1.0215") * xrp).quantize(D("0.01"))))], end=1200)
    st = common(bot, "⑦ usd · a 3% jump between the legs that stays", pu_min=0)
    sl = [l for l in bot.lines if l.startswith("🔴")]
    check("⑦ e: no dollar profit · the XRP loss written («الربح: -… XRP») · the small leftover dollar stays the bot's",
          float(st.get("profit_usd") or 0) == 0 and sl and "الربح: -" in sl[0] and "USDT" not in sl[0].split("الربح: ")[1].split(" -> ")[0]
          and float(st.get("usd_booked") or 0) < 3, (sl or [""])[0][:200])
    bot.cleanup()

    # f) 40 power cuts at random moments of a moving market (the same end at EVERY moment of a fixed path: t_cut.py --pt=usd)
    ex = mk_market("SOL", seed=75)
    ex.ins["XRP-USDT"]["depth"] = D(9)
    bot = UBot(ex, sym="SOL-XRP", cfg={"down_levels": 6, "up_levels": 4, "profit_to": "usd"})
    bot.run(walk(ex, "SOL", 400, 75), end=10 + 400 * 10 + 300, cut_at=set(random.Random(7).sample(range(100, 30000), 40)))
    common(bot, f"⑦ usd · {bot.restarts} power cuts in a moving market")
    bot.cleanup()

# ⑧ a sale whose dollar cannot buy the smallest XRP order, while an earlier swap's leftover dollar (with its XRP cost) rides with it
if T(8):
    for pt in ("main", "usd"):
        ex = mk_market("SOL", seed=81)
        bot = UBot(ex, sym="SOL-XRP", cfg={"down_levels": 2, "up_levels": 1, "profit_to": pt})
        ex.ins["XRP-USDT"]["depth"] = D("0.5")                      # the first buy's XRP sale fills 0.5 XRP only ($1 < the smallest SOL order)
        s8 = {"a": 0, "b": 0}

        def after8(o, s8=s8, ex=ex):
            if o["inst"] == "XRP-USDT" and o["side"] == "sell" and o["acc"] > 0 and not s8["a"]:
                s8["a"] = 1
                ex.ins["XRP-USDT"]["depth"] = None
            if o["inst"] == "SOL-USDT" and o["side"] == "sell" and o["acc"] > 0 and s8["a"] and not s8["b"]:
                s8["b"] = 1
                ex.ins["SOL-USDT"]["depth"] = None
        ex.after_place = after8
        xrp = ex.ins["XRP-USDT"]["px"]
        steps = [(10, lambda b, ex=ex: ex.set("SOL-USDT", (D(75) / D("1.0205") * xrp).quantize(D("0.01")))),
                 (300, lambda b, ex=ex: ex.ins["SOL-USDT"].__setitem__("depth", D("0.001"))),   # the next SOL sale fills 0.001 SOL only
                 (310, lambda b, ex=ex: ex.set("SOL-USDT", (D(75) * D("1.0215") * xrp).quantize(D("0.01")))),
                 (900, lambda b, ex=ex: ex.set("SOL-USDT", (D(75) * D("1.0405") * xrp).quantize(D("0.01"))))]
        bot.run(steps, end=1400)
        common(bot, f"⑧ profit to {pt} · a sale too small for XRP while the leftover dollar rides with it", pu_min=0)
        check(f"⑧ {pt}: the case happened (a buy left 0.5 XRP as a dollar · then a SOL sale too small to buy XRP)",
              any(l.startswith("🧩") and "XRP" in l.split("بيع ")[1][:30] for l in bot.lines if "بيع " in l)
              and any(l.startswith("🧩") and "SOL" in l.split("بيع ")[1][:30] for l in bot.lines if "بيع " in l), " | ".join(l[:90] for l in bot.lines if l.startswith("🧩")))
        bot.cleanup()

n = sum(RES)
print(f"{'✅' if n == len(RES) else '❌'} t_usd: {n}/{len(RES)}")
sys.exit(0 if n == len(RES) else 1)
