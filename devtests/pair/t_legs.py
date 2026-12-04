# 🔀 شبكة عملتين — v3.36.98 (the owner 05-12, his SOL-XRP log in the XRP crash of 04-12 22:45–22:49 UTC): python3 devtests/pair/t_legs.py [--only=N]
#   ① ⚡ the second leg in the same moment: OKX answers an IOC order in milliseconds but its order query can lag a little — the engine
#      used to wait for its next loop (2 s) before reading the first leg and again after every second-leg try ⇒ in a crash the two legs
#      were seconds apart (his level -2: 79.83 for a level of 78.00). Now: a short burst of queries (8 × 0.2 s) then the normal path.
#   ② ⏳ a buy whose second leg would land more than 1% above its level waits for a closer ratio (up to 10 minutes, then completes) —
#      like the sale's wait that already existed.
#   ③ 🇸🇦 OKX's refusals in Arabic (his «The lowest price limit for the sell leg is 0.7045»): the price limit with its number, the
#      known reasons, an unknown code by its number — no English in the log.
#   ④ 🧾 the real ratio on every sale line (profit to the dollar showed «the main coin back ÷ quantity» = the cost ratio).
#   ⑤ his crash replayed second by second (real OKX trades of XRP-USDT and SOL-USDT, ci/xrp_limit_probe.py): old engine vs new.
#   Every run is the REAL engine on the fake exchange (pairsim) with the wallet audited against the books at every loop.
import math, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairsim as P

D = P.D
ONLY = next((a[7:] for a in sys.argv[1:] if a.startswith("--only=")), None)
QUIET = "-q" in sys.argv
RES = []
NEW = P.ENGINE
OLD = os.environ.get("PAIR_OLD")          # the previous engine (for the before/after rows) — optional


def check(name, ok, info=""):
    RES.append((name, bool(ok), info))
    print(("✅" if ok else "❌"), name, ("· " + info) if info else "", flush=True)


def T(n):
    return ONLY is None or ONLY == str(n)


def basic_ok(bot, name):
    check(f"{name} · the wallet = the books at every loop", not bot.errors and bot.audits > 0,
          (bot.errors or [""])[0][:200] + f" · {bot.audits} checks · max Δ {bot.max_dev}")


def wave(ex, r0=75.0, amp=0.05, n=400, dt=10, per=12.0, t0=10, noise=0.0, seed=1):
    rnd = random.Random(seed)
    steps = []
    for i in range(n):
        r = r0 * (1 + amp * math.sin(i / per)) * (1 + rnd.gauss(0, noise) if noise else 1)
        steps.append((t0 + i * dt, (lambda rr: (lambda b: ex.set("SOL-USDT", (D(rr) * ex.ins["XRP-USDT"]["px"]).quantize(D("0.01")))))(r)))
    return steps


def swaps(ex):
    """the exchange's orders as swaps: a first leg (a sell) and the buys after it until the next sell"""
    out = []
    for o in sorted(ex.orders.values(), key=lambda o: int(o["ordId"])):
        if o["side"] == "sell":
            out.append({"a": o, "b": []})
        elif out:
            out[-1]["b"].append(o)
    return out


def gaps(ex):
    """seconds between the first leg and the second leg's first order of every swap that bought something"""
    return [s["b"][0]["t"] - s["a"]["t"] for s in swaps(ex) if s["b"] and s["a"]["acc"] > 0]


def with_engine(path):
    P.ENGINE = path


LATIN = re.compile(r"[A-Za-z]{2,}")
OK_WORDS = {"SOL", "XRP", "USDT", "OKB"}


def english(lines):
    return [l for l in lines if any(w not in OK_WORDS for w in LATIN.findall(l))]


# ① the second leg in the same moment
if T(1):
    for mode, delay in (("live", 0.3), ("none", 0.3), ("live", 0.9)):
        for eng, lab in ((NEW, "new"), (OLD, "old")):
            if not eng:
                continue
            with_engine(eng)
            ex = P.market()
            ex.vis_delay, ex.vis_mode = delay, mode
            bot = P.PBot(ex)
            bot.run(wave(ex, n=300, noise=0.003, seed=5), end=3100)
            g = gaps(ex)
            mx = max(g) if g else None
            tag = f"① query lag {delay}s ({'live' if mode == 'live' else 'not found yet'}) · {lab} engine"
            if lab == "new":
                basic_ok(bot, tag)
                check(f"{tag} · swaps happened (buys and sales)", len(g) >= 10 and len(bot.sales) >= 5, f"{len(g)} swaps · {len(bot.sales)} sales")
                check(f"{tag} · every second leg within 1.6 s of its first leg", g and mx <= 1.6, f"max {mx:.2f}s · mean {sum(g) / len(g):.2f}s")
                check(f"{tag} · no leg given up as unknown", not any("لا تعرف الأمر" in l for l in bot.lines), "")
            else:
                print(f"   ↳ {tag}: max gap {mx:.2f}s · mean {sum(g) / len(g):.2f}s ({len(g)} swaps)" if g else f"   ↳ {tag}: no swaps")
            bot.cleanup()
    with_engine(NEW)
    ex = P.market()
    ex.vis_delay = 5.0                                         # a slow OKX: the burst gives up ⇒ the normal path (the next loops)
    bot = P.PBot(ex)
    bot.run(wave(ex, n=200, noise=0.003, seed=6), end=2100)
    g = gaps(ex)
    basic_ok(bot, "① slow order query (5 s) ⇒ the normal path")
    check("① slow query: swaps complete · no leg given up · no duplicate leg", len(g) >= 5 and not any("لا تعرف الأمر" in l for l in bot.lines)
          and all(len(s["b"]) <= 3 for s in swaps(ex)), f"{len(g)} swaps · max gap {max(g) if g else 0:.1f}s")
    bot.cleanup()

# ② a buy whose second leg jumped more than 1% above its level waits
if T(2):
    def jump_case(jump, back_at, end, cut=False):
        ex = P.market()
        bot = P.PBot(ex, cfg={"down_levels": 3, "up_levels": 0})
        xrp = ex.ins["XRP-USDT"]["px"]
        st = {"jumped": False, "t_jump": None, "cut": False}

        def after(o):
            if o["side"] == "sell" and o["inst"] == "XRP-USDT" and not st["jumped"] and o["acc"] > 0:
                st["jumped"], st["t_jump"] = True, ex.clock.t
                ex.set("SOL-USDT", (ex.ins["SOL-USDT"]["px"] * D(1 + jump)).quantize(D("0.01")))
        ex.after_place = after

        def loop(b):
            if cut and not st["cut"] and (b.st or {}).get("op") and (b.st["op"] or {}).get("waitlog"):
                st["cut"] = True
                raise P.Cut("a power cut while the dollar waits")
        bot.on_loop = loop
        r_dn = D(75) / D("1.0205")                               # just under level -1 (75 / 1.02)
        steps = [(10, lambda b: ex.set("SOL-USDT", (r_dn * xrp).quantize(D("0.01"))))]
        if back_at is not None:
            steps.append((back_at, lambda b: ex.set("SOL-USDT", (r_dn * xrp).quantize(D("0.01")))))
        bot.run(steps, end=end)
        return ex, bot, st

    bp1 = 75 / 1.02
    ex, bot, st = jump_case(0.03, 120, 300)
    buys = [s for s in swaps(ex) if s["a"]["inst"] == "XRP-USDT"]
    basic_ok(bot, "② SOL +3% between the legs, back after 2 minutes")
    waitl = [l for l in bot.lines if l.startswith("⏳") and "النسبة قفزت" in l]
    check("② one ⏳ line (the dollar waits for a closer ratio)", len(waitl) == 1, waitl[0][:160] if waitl else "none")
    sol_buys = [o for s in buys for o in s["b"]]
    check("② no SOL bought while the ratio stayed 3% up", all(o["t"] >= st["t_jump"] + 100 for o in sol_buys) and sol_buys,
          f"first SOL buy {min(o['t'] for o in sol_buys) - st['t_jump']:.0f}s after the jump" if sol_buys else "no SOL buy")
    g = [l for l in bot.lines if l.startswith("🟢")]
    r_eff = float(re.search(r"النسبة ([\d.]+)", g[0]).group(1)) if g else 0
    check("② the buy completed close to its level (≤ level + 1%)", g and r_eff <= bp1 * 1.01, f"{r_eff:.4f} vs level {bp1:.4f}")
    check("② nothing left in flight", not (bot.state().get("op")), "")
    bot.cleanup()

    ex, bot, st = jump_case(0.03, None, 900)
    basic_ok(bot, "② SOL +3% and it never comes back")
    g = [l for l in bot.lines if l.startswith("🟢")]
    sol_buys = [o for s in swaps(ex) for o in s["b"] if o["inst"] == "SOL-USDT" and o["acc"] > 0]
    check("② after 10 minutes it completes anyway (the dollar does not stay stuck)", g and sol_buys and 590 <= sol_buys[0]["t"] - st["t_jump"] <= 640,
          f"bought {sol_buys[0]['t'] - st['t_jump']:.0f}s after the jump" if sol_buys else "never bought")
    bot.cleanup()

    ex, bot, st = jump_case(0.005, None, 200)
    basic_ok(bot, "② a small jump (+0.5%)")
    check("② +0.5%: no wait (inside the 1%)", not any(l.startswith("⏳") for l in bot.lines) and any(l.startswith("🟢") for l in bot.lines), "")
    bot.cleanup()

    ex, bot, st = jump_case(0.03, 120, 400, cut=True)
    basic_ok(bot, "② a power cut while the dollar waits")
    check("② after the cut: it still waits, then completes once · one ⏳ line", st["cut"] and len([l for l in bot.lines if l.startswith("🟢")]) == 1
          and len([l for l in bot.lines if l.startswith("⏳")]) == 1 and bot.restarts == 1, f"restarts {bot.restarts}")
    bot.cleanup()

# ③ OKX's refusals in Arabic
if T(3):
    def rej_case(code, msg, leg, end=200):
        ex = P.market()
        bot = P.PBot(ex, cfg={"down_levels": 3, "up_levels": 0})
        xrp = ex.ins["XRP-USDT"]["px"]
        n = {"k": 0}

        def fault(op, p):
            if op == "place" and n["k"] == 0 and ((leg == "a" and p.get("side") == "sell") or (leg == "b" and p.get("side") == "buy")):
                n["k"] += 1
                return ("rej", code, msg)
            return None
        ex.fault = fault
        bot.run([(10, lambda b: ex.set("SOL-USDT", (D(75) / D("1.0205") * xrp).quantize(D("0.01"))))], end=end)
        return ex, bot

    for code, msg, leg, want in (("51138", "The lowest price limit for the sell leg is 0.7045.", "a", "لا تقبل المنصة البيع الآن بأقل من 0.7045"),
                                 ("51006", "Order price is not within the price limit (max buy price: 2.1 min sell price: 1.9)", "a", "البيع الآن بأقل من 1.9"),
                                 ("51008", "Order failed. Insufficient XRP balance in account", "a", "الرصيد المتاح لا يكفي"),
                                 ("59999", "Something unexpected happened", "a", "رفضت المنصة الأمر (الرمز 59999)"),
                                 ("51137", "The highest price limit for buy orders is 152.31", "b", "لا تقبل المنصة الشراء الآن بأكثر من 152.31")):
        ex, bot = rej_case(code, msg, leg)
        w = [l for l in bot.lines if l.startswith("⚠️")]
        basic_ok(bot, f"③ {code} on leg {leg}")
        check(f"③ {code}: the line says it in Arabic", w and want in w[0], (w or ["no ⚠️ line"])[0][:170])
        check(f"③ {code}: no English in the log", not english(bot.lines), (english(bot.lines) or [""])[0][:120])
        check(f"③ {code}: the swap completed later (one 🟢)", len([l for l in bot.lines if l.startswith("🟢")]) == 1, "")
        if leg == "a":
            check(f"③ {code}: «nothing executed · retried after N seconds»", "لم يُنفَّذ شيء" in w[0] and ("60 ثانية" if code == "51008" else "30 ثانية") in w[0], "")
        check(f"③ {code}: OKX's own words kept for diagnosis (state, not the log)", (bot.state().get("last_rej") or {}).get("msg") == msg, "")
        bot.cleanup()

# ④ the real ratio on every sale line
if T(4):
    for pt in ("usd", "main", "half"):
        ex = P.market()
        bot = P.PBot(ex, cfg={"profit_to": pt})
        bot.run(wave(ex, n=300, noise=0.003, seed=7), end=3100)
        sales_lines = [l for l in bot.lines if l.startswith("🔴")]
        sw = [s for s in swaps(ex) if s["a"]["inst"] == "SOL-USDT" and s["a"]["acc"] > 0 and any(o["acc"] > 0 for o in s["b"])]
        bad, cost_like = [], 0
        for line, s in zip(sales_lines, sw):
            a = s["a"]
            us = a["accv"] - (a["fee"] if a["feeCcy"] == "USDT" else 0)
            bq = sum(o["acc"] - (o["fee"] if o["feeCcy"] == "XRP" else 0) for o in s["b"])
            bv = sum(o["accv"] for o in s["b"])
            real = us * bq / bv / a["acc"]
            shown = D(re.search(r"النسبة ([\d.]+)", line).group(1))
            got = D(re.search(r"-> ([\d.]+) XRP", line).group(1))
            sold = D(re.search(r"الكمية: ([\d.]+) SOL", line).group(1))
            if abs(shown - real) / real > D("1e-8"):
                bad.append(f"{shown} vs {real:.10f}")
            if pt == "usd" and abs(shown - got / sold) / shown < D("0.0005"):
                cost_like += 1
        basic_ok(bot, f"④ profit to {pt}")
        check(f"④ profit to {pt}: every 🔴 line shows the real ratio (from the exchange's own fills)", sales_lines and len(sw) == len(sales_lines) and not bad,
              f"{len(sales_lines)} sales · {bad[:2]}")
        if pt == "usd":
            check("④ profit to the dollar: the ratio is no longer «the main coin back ÷ quantity» (the cost)", cost_like == 0, f"{cost_like} lines still at the cost ratio")
        bot.cleanup()

# ⑤ his crash, second by second (real OKX trades 04-12 22:47–22:54 UTC — his log 01:47–01:54)
CRASH = """
    47:32/0.7117/55.92 47:33/0.7127/55.75 47:34/0.7116/55.64 47:35/0.7133/55.82 47:36/0.7184/56.05 47:37/0.7201/56.42 47:38/0.7198/56.6 47:39/0.7142/55.98
    47:40/0.716/55.8 47:41/0.72/55.93 47:42/0.7188/55.51 47:43/0.7141/55.07 47:44/0.7142/55.56 47:45/0.717/55.8 47:46/0.718/56.02 47:47/0.7195/56.22
    47:48/0.7233/56.71 47:49/0.7244/56.66 47:50/0.7253/56.7 47:51/0.7244/56.55 47:52/0.7262/56.85 47:53/0.7269/56.87 47:54/0.727/56.75 49:10/0.7058/54.2
    49:11/0.7057/54.55 49:12/0.7077/54.18 49:13/0.7051/53.97 49:14/0.703/53.98 49:15/0.6998/53.67 49:16/0.7005/53.87 49:17/0.7035/54.2 49:18/0.7008/54.02
    49:19/0.703/54.12 49:20/0.7047/54.56 49:21/0.7069/54.93 49:22/0.7065/54.71 49:23/0.7072/54.91 49:24/0.7079/55.29 49:25/0.7109/55.63 49:26/0.7138/55.82
    49:27/0.7159/55.52 49:28/0.7129/55.16 49:29/0.7146/55.31 49:30/0.7126/55.15 49:31/0.7096/55.1 49:32/0.7095/55.12 49:33/0.7093/54.63 49:34/0.7091/54.39
    49:35/0.709/54.3 49:36/0.7031/54.05 49:37/0.7008/53.74 49:38/0.6983/53.73 49:39/0.7002/53.73 52:20/0.7282/56.1 52:21/0.7283/56.14 52:22/0.7294/56.19
    52:23/0.7288/56.26 52:24/0.729/56.22 52:25/0.7294/56.15 52:26/0.7295/56.16 52:27/0.7296/56.17 52:28/0.7304/56.23 52:29/0.7301/56.23 52:30/0.7302/56.23
    52:31/0.7296/56.16 52:32/0.7306/56.14 52:33/0.7313/56.18 52:34/0.7313/56.09 52:35/0.7309/56.09 52:36/0.7308/56.05 52:37/0.7309/56.08 52:38/0.7307/56.05
    52:39/0.7306/56.0 52:40/0.7306/55.89 52:41/0.7282/55.85 52:42/0.7278/55.8 52:43/0.7272/55.8 52:44/0.7285/55.79 52:45/0.7255/55.62 52:46/0.7288/55.61
    52:47/0.727/55.45 52:48/0.7258/55.23 52:49/0.7255/55.08 52:50/0.7266/55.1 52:51/0.729/55.54 52:52/0.729/55.73 52:53/0.729/55.6 52:54/0.7295/55.6
    52:55/0.7295/55.64 52:56/0.7307/55.73 52:57/0.73/55.75 53:40/0.7339/56.3 53:41/0.7347/56.3 53:42/0.7339/56.31 53:43/0.734/56.32 53:44/0.7342/56.42
    53:45/0.7338/56.49 53:46/0.7334/56.49 53:47/0.734/56.52 53:48/0.7335/56.53 53:49/0.733/56.41 53:50/0.7326/56.42 53:51/0.7336/56.43 53:52/0.732/56.39
    53:53/0.7322/56.36 53:54/0.7318/56.35 53:55/0.7325/56.39 53:56/0.7314/56.33 53:57/0.7308/56.3 53:58/0.7299/56.33 53:59/0.7297/56.26 54:00/0.7298/56.31
    54:01/0.7315/56.34 54:02/0.7325/56.45 54:03/0.7331/56.51 54:04/0.7309/56.41 54:05/0.7298/56.36 54:06/0.7296/56.36 54:07/0.73/56.38 54:08/0.7318/56.49
    54:09/0.7322/56.55 54:10/0.7317/56.57 54:11/0.7321/56.6 54:12/0.731/56.47 54:13/0.7294/56.46
"""
if T(5):
    rows = [x.split("/") for x in CRASH.split()]

    def replay(eng):
        with_engine(eng)
        ex = P.market(xrp=rows[0][1], sol=rows[0][2], bal_xrp="200", bal_sol="2")
        ex.vis_delay = 0.3                                     # OKX's order query lags 0.3 s behind the fill
        bot = P.PBot(ex, cfg={"main_value": 5.0, "grid_percentage": 0.0125, "down_levels": 6, "up_levels": 0, "forced_base_ratio": 79.9651,
                              "profit_to": "usd"})
        steps = [(5 + i, (lambda x, s: (lambda b: (ex.set("XRP-USDT", D(x)), ex.set("SOL-USDT", D(s)))))(x, s)) for i, (_, x, s) in enumerate(rows)]
        bot.run(steps, end=5 + len(rows) + 700)
        st = bot.state()
        out = []
        for l in bot.lines:
            if l.startswith("🟢"):
                j = int(re.search(r"المستوى (-?\d+)", l).group(1))
                bp = 79.9651 * 1.0125 ** j
                r = float(re.search(r"النسبة ([\d.]+)", l).group(1))
                out.append((j, bp, r, (r / bp - 1) * 100))
        return ex, bot, out, st

    ex, bot, new, st = replay(NEW)
    basic_ok(bot, "⑤ his crash replayed · new engine")
    for j, bp, r, sl in new:
        print(f"   ↳ new · level {j}: its ratio {bp:.4f} · bought at {r:.4f} ({sl:+.2f}%)")
    check("⑤ new engine: every buy within 1% of its level (fees and spread ≈ 0.25%)", new and all(sl <= 1.0 for *_, sl in new),
          f"{len(new)} buys · worst {max(sl for *_, sl in new):+.2f}%" if new else "no buy")
    check("⑤ new engine: nothing in flight at the end · no dollar stuck", not st.get("op"), f"usd_dust {st.get('usd_dust')}")
    bot.cleanup()
    if OLD:
        ex, bot, old, st = replay(OLD)
        for j, bp, r, sl in old:
            print(f"   ↳ old · level {j}: its ratio {bp:.4f} · bought at {r:.4f} ({sl:+.2f}%)")
        if old and new:
            print(f"   ↳ worst buy vs its level: old {max(sl for *_, sl in old):+.2f}% · new {max(sl for *_, sl in new):+.2f}%")
        bot.cleanup()

ok = sum(1 for _, k, _ in RES if k)
print(f"{'✅' if ok == len(RES) else '❌'} t_legs: {ok}/{len(RES)}")
sys.exit(0 if ok == len(RES) else 1)
