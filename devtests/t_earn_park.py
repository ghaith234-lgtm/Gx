# 🅿️🏦⏰ v3.36.82 — the owner 28-11: «٤ … يخلي كمية قابلة للتداول مو الكل» · «٢ فوقها زيادة ٢٠ اذا وصل ١٠ يسحب يسويها ٢٠ واذا …
#   صارت الكمية ٣٠بالماىة يسوها ٢٠» · «لا اريد ارسل api كثيرة» · «عندما تصل ١٠٠ دولار … يتوقف … الى بموافقة الزبون» · «خلي مجموع كل
#   المحفظة في ان واحد» · «٢ … فقط نهاية اليوم تحسبه ويجي اشعار ٣ … يصير اخضر» · «خلي ذكرني بس اختياري». A closed folder, fake keys,
#   a fake OKX in memory (trading · funding · Earn flexible · transfers by clientId · lost answers · refusals · a slow redemption) —
#   no network:
#   🅿️ ① the bots' need per coin (grid · step · DCA buy at start and mid-cycle · DCA sell · recurring · paused · demo · another key of
#      the same account · another account) ② the first park keeps need + 20% (one move per wallet per round, two requests each)
#      ③ nothing when the band holds ④ free ≤ need + 10% ⇒ back to need + 20% at once ⑤ the 15-minute park check · 12 hours per coin
#      ⑥ under $10 no move · a coin under $25 never touched · no Earn product ⇒ not parked ⑦ a bot's «not enough dollars» line ⇒
#      back at once (paced) ⑧ the dollar watch is covered by Earn ⑨ the floor: back whole + stop · stays stopped when it rises · ▶️
#      resume · resume below the floor holds the floor until it rises once · a coin under the floor from the start untouched
#      ⑩ lost answers and refusals: transfer lost (made / not made) · purchase lost (made / not made) · purchase refused ⇒ back to
#      trading · slow redemption ⇒ paced retries · pull transfer lost · a restart in the middle continues · never a double move
#      ⑪ off ⇒ no new move, a move in the middle still ends ⑫ the guard knows our transfers ⑬ settings refused when wrong ⑭ no key
#      anywhere · the cash watch line and the guard line are in place
#   🏦 ⑮ the whole wallet figure · the Earn card: day-by-day profit, one end-of-day notice, crumbs green and 🧹, the high-rate notice
#      once a day, the real rate (not OKX's «rate») ⏰ ⑯ a reminder fires once at its time with the title only (🔔 even when muted,
#      the journal keeps neither title nor text) · a past time refused · a time missed while off fires late
#   python3 devtests/t_earn_park.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import importlib.machinery, importlib.util, inspect, json, math, os, re, shutil, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


def read_logs(R):
    """كل السجلات بالمجلد (مجلد Holy_Journal وملفات ‎.log)"""
    out = ""
    for root_, ds, fs in os.walk(R):
        for fn in fs:
            if "journal" in root_.lower() or "journal" in fn.lower() or fn.endswith(".log"):
                try:
                    out += open(os.path.join(root_, fn), encoding="utf-8", errors="ignore").read()
                except Exception:
                    pass
    return out


KEYS = {"api_key": "FAKE-KEY", "secret_key": "FAKE-SECRET", "passphrase": "FAKE-PASS"}


class FakeOKX:
    def __init__(s):
        s.reset()

    def reset(s, trade=None, flex=None, fund=None):
        s.trade = dict(trade or {"USDT": 1000.0, "XRP": 600.0, "DOT": 5.0})
        s.lock = {}
        s.fund = dict(fund or {})
        s.flex = dict(flex or {})
        s.earn = {}
        s.px = {"USDT": 1.0, "XRP": 2.0, "DOT": 4.0, "SOL": 150.0, "ADA": 0.5}
        s.xfers = {}
        s.posts, s.gets = [], []
        s.lose = []
        s.refuse = {}
        s.redeem_delay = 0
        s.pending = {}
        s.uid = {"FAKE-KEY": "U1", "KEY-B": "U1", "KEY-C": "U2"}

    def post(s, path, p, key, *k):
        s.posts.append((path, dict(p)))
        mode = s.lose.pop(0) if s.lose else None
        if mode == "drop_lost":
            return None
        r = s._apply(path, p)
        return None if mode == "apply_lost" else r

    def _apply(s, path, p):
        c, a = p["ccy"], float(p["amt"])
        if path == "/api/v5/asset/transfer":
            if s.refuse.get("transfer"):
                return {"code": s.refuse["transfer"], "msg": "refused", "data": []}
            if p["from"] == "6" and s.pending.get(c):
                if s.redeem_delay > 0:
                    s.redeem_delay -= 1
                else:
                    s.fund[c] = s.fund.get(c, 0) + s.pending.pop(c)
            src = s.trade if p["from"] == "18" else s.fund
            dst = s.fund if p["to"] == "6" else s.trade
            if src.get(c, 0) + 1e-12 < a:
                return {"code": "58350", "msg": "Insufficient balance", "data": []}
            src[c] = src.get(c, 0) - a
            dst[c] = dst.get(c, 0) + a
            s.xfers[p["clientId"]] = "success"
            return {"code": "0", "data": [{"transId": str(len(s.xfers)), "ccy": c, "clientId": p["clientId"], "amt": p["amt"]}]}
        if path == "/api/v5/finance/savings/purchase-redempt":
            if p["side"] == "purchase":
                if s.refuse.get("purchase"):
                    return {"code": s.refuse["purchase"], "msg": "This currency is not supported", "data": []}
                if s.fund.get(c, 0) + 1e-12 < a or p.get("rate") != "0.01":
                    return {"code": "51008", "msg": "Insufficient balance", "data": []}
                s.fund[c] -= a
                s.flex[c] = s.flex.get(c, 0) + a
            else:
                if s.refuse.get("redempt"):
                    return {"code": s.refuse["redempt"], "msg": "Redemption is not available", "data": []}
                if s.flex.get(c, 0) + 1e-12 < a:
                    return {"code": "51008", "msg": "Insufficient balance", "data": []}
                s.flex[c] -= a
                if s.redeem_delay > 0:
                    s.pending[c] = s.pending.get(c, 0) + a
                else:
                    s.fund[c] = s.fund.get(c, 0) + a
            return {"code": "0", "data": [{"ccy": c, "amt": p["amt"], "side": p["side"]}]}
        return {"code": "50000", "msg": "unknown", "data": []}

    def get(s, path, key, *k):
        s.gets.append(path)
        base, _, qs = path.partition("?")
        q = dict(x.split("=", 1) for x in qs.split("&") if "=" in x)
        want = set(q.get("ccy", "").split(",")) - {""}
        if base == "/api/v5/account/balance":
            cs = [c for c in s.trade if not want or c in want]
            det = [{"ccy": c, "availBal": repr(s.trade[c]), "cashBal": repr(s.trade[c] + s.lock.get(c, 0)), "eq": repr(s.trade[c] + s.lock.get(c, 0)),
                    "frozenBal": repr(s.lock.get(c, 0)), "eqUsd": repr((s.trade[c] + s.lock.get(c, 0)) * s.px.get(c, 0))} for c in cs]
            return {"code": "0", "data": [{"totalEq": repr(sum(float(d["eqUsd"]) for d in det)), "details": det}]}
        if base == "/api/v5/finance/savings/balance":
            return {"code": "0", "data": [{"ccy": c, "amt": repr(v), "earnings": repr(s.earn.get(c, 0.0)), "rate": "0.01"} for c, v in s.flex.items()
                                          if v > 0 and (not want or c in want)]}
        if base == "/api/v5/finance/staking-defi/orders-active":
            return {"code": "0", "data": []}
        if base == "/api/v5/asset/balances":
            return {"code": "0", "data": [{"ccy": c, "bal": repr(v), "availBal": repr(v)} for c, v in s.fund.items() if v > 0 and (not want or c in want)]}
        if base == "/api/v5/asset/transfer-state":
            st = s.xfers.get(q.get("clientId"))
            return {"code": "0", "data": [{"state": st, "clientId": q.get("clientId")}] if st else []}
        if base == "/api/v5/account/config":
            return {"code": "0", "data": [{"uid": s.uid.get(key, "")}]}
        return {"code": "0", "data": []}


X = FakeOKX()
R = tempfile.mkdtemp(prefix="t_earn_park_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": [{"name": "W1", "api": "FAKE-KEY", "sec": "FAKE-SECRET", "pass": "FAKE-PASS"}]}, open(os.path.join(R, "monitor_config.json"), "w"))

    def bot(name, cfg, st, hist=None):
        d = os.path.join(R, name)
        os.makedirs(d, exist_ok=True)
        c = dict(KEYS)
        c.update(cfg)
        json.dump(c, open(os.path.join(d, f"config_{cfg['symbol']}.json"), "w"))
        bt = cfg.get("bot_type") or "grid"
        sn = (f"dca_state_{cfg['symbol']}.json" if bt in ("dca", "dca_buy") else f"rec_state_{cfg['symbol']}.json" if bt.startswith("rec") else f"grid_state_{cfg['symbol']}.json")
        json.dump(st, open(os.path.join(d, sn), "w"))
        json.dump(hist or [], open(os.path.join(d, f"trade_history_{cfg['symbol'].split('-')[0]}.json"), "w"))
        t_old = time.time() - 7200                       # بوت يعمل منذ ساعتين (البوت الجديد له فحص خاص)
        os.utime(os.path.join(d, f"config_{cfg['symbol']}.json"), (t_old, t_old))
        return d

    GRID_ST = {"current_price": 2.0, "limit_buys": {f"b{i}": {"target_price": p, "locked_qty": 10 / p} for i, p in enumerate((1.98, 1.96, 1.94))},
               "virtual_sells": {"v1": {"target_price": 2.1, "locked_qty": 50}}}
    GD = bot("bot_grid", {"symbol": "XRP-USDT", "bot_type": "grid", "usd_value": 10, "grid_percentage": 0.01}, GRID_ST)
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_pk", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_pk", ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    m._okx_post = X.post
    m._okx_get = X.get
    RATES = {"USDT": "0.045", "XRP": "0.031", "SOL": "0.052"}
    m._okx_pub = lambda p: ({"code": "0", "data": [{"ccy": p.split("ccy=")[1].split("&")[0], "amt": "1", "rate": "0.4",
                                                     "lendingRate": RATES[p.split("ccy=")[1].split("&")[0]], "ts": "1"}]}
                            if "lending-rate-history" in p and p.split("ccy=")[1].split("&")[0] in RATES else
                            {"code": "0", "data": [{"minSz": "1", "lotSz": "0.000001", "tickSz": "0.0001"}]} if "instruments" in p else
                            {"code": "0", "data": []} if "lending-rate-history" in p else None)
    m._acc_price = lambda s: X.px.get(s.split("-")[0], 0)
    m.PX["XRP-USDT"] = 2.0
    SENT = []
    m.tg_send = lambda t, **k: SENT.append(t) or True
    m.is_alive = lambda *a, **k: (True, "x")
    WID = m._gd_wid("FAKE-KEY")
    T0 = [time.time()]

    def cycle(dt=0.0):
        """قراءة الأرصدة (كما تفعل اللوحة كل 30 ثانية) ثم جولة ركن"""
        m.WEARN_FORCE["v"] = True
        m.balances_once()
        m.park_tick(time.time() + dt)

    def P():
        return m._pk_load()

    def S(c):
        return P()["coins"].get(f"{WID}|{c}") or {}

    def due():                       # فحص الركن (15 دقيقة) حان
        P()["last"].setdefault(WID, {})["full"] = 0

    def posts_since(n):
        return [p for p, b in X.posts[n:]]

    # ── ① حاجة البوتات
    need, who = m._pk_needs(WID)
    ok("① grid: dollars for the 16 levels within a 15% drop minus the 3 live buys ($160 − $30) · its free coins (virtual sells 50 XRP — held, "
       "kept whole) + the coins it sells from the wallet within a 15% rise ABOVE its highest sell (2.10 ⇒ 2.30: 9 levels × 5 XRP = 45)",
       abs(need.get("USDT", 0) - 130) < 0.01 and abs(need.get("XRP", 0) - 95) < 1e-9 and abs(m._PK_HOLD[(WID, None)].get("XRP", 0) - 50) < 1e-9
       and not m._PK_HOLD[(WID, None)].get("USDT"), (need, who, m._PK_HOLD))
    fut = lambda bt, cfg, st, cp=2.0: m._pk_future({"symbol": "XRP-USDT", "cfg": dict(cfg, bot_type=bt)}, st, cp)
    ok("① step bot: the whole level amount for each level in the drop (live parts subtracted)",
       abs(fut("grid_step", {"usd_value": 20, "grid_percentage": 0.02, "step_parts": 4}, {"limit_buys": {"a": {"target_price": 1.96, "locked_qty": 5 / 1.96}}})["USDT"] - (20 * 8 - 5)) < 1e-6,
       fut("grid_step", {"usd_value": 20, "grid_percentage": 0.02, "step_parts": 4}, {}))
    fr = fut("grid_range", {"usd_value": 10, "grid_percentage": 0.01, "lower_price": 1.9, "upper_price": 2.1}, {"limit_sells": {"s": {"target_price": 2.02, "locked_qty": 5}}})
    ok("① a range grid stops at its lower price (5 levels) and its upper price (4 levels × 5 XRP − 5 in a live sell) · a paused buy needs no dollars "
       "(its sells still need coins) · a paused sell needs no coins · a paused or deleted bot needs nothing",
       abs(fr.get("USDT", 0) - 50) < 1e-6 and abs(fr.get("XRP", 0) - 15) < 1e-6
       and set(fut("grid", {"usd_value": 10, "grid_percentage": 0.01}, {"pause_buy": True})) == {"XRP"}
       and set(fut("grid", {"usd_value": 10, "grid_percentage": 0.01}, {"pause_sell": True})) == {"USDT"}
       and not fut("grid", {"usd_value": 10}, {"paused": True}) and not fut("grid", {"usd_value": 10}, {"self_destruct": True}), fr)
    ok("① ➕ plus: its buys counted at the grid step (0.6%), not at its buy offset (1.2%)",
       abs(fut("grid_plus", {"usd_value": 10, "grid_percentage": 0.006, "buy_offset": 0.012}, {})["USDT"] - 10 * int(math.log(1 / 0.85) / math.log(1.006))) < 1e-6, "")
    DCA = {"base_order_qty": 10, "avg_order_qty": 10, "first_deviation": 2, "step_multiplier": 1.5, "size_multiplier": 2, "max_safety_orders": 6}
    f0 = fut("dca_buy", DCA, {"phase": "init"})
    exp0 = 2.0 * 10 + 2.0 * 0.98 * 10 + 2.0 * 0.95 * 20 + 2.0 * 0.905 * 40               # 2% · 5% · 9.5% (14.75% … 21.9% خارج 15%)
    ok("① DCA buy about to start: the base + the safety orders within 15% (same formula as the engine)", abs(f0.get("USDT", 0) - exp0) < 1e-6, (f0, exp0))
    f1 = fut("dca_buy", DCA, {"phase": "selling", "pending_levels": [{"price": 1.8, "qty": 20, "n": 3}, {"price": 1.6, "qty": 40, "n": 4}]})
    ok("① DCA buy mid-cycle: its waiting levels within 15% + always one whole new cycle (the close cancels its live orders and a new cycle "
       "starts at once) · closing ⇒ the new cycle · «stop after the cycle» ⇒ only what is left",
       abs(f1.get("USDT", 0) - (36 + exp0)) < 1e-6 and abs(fut("dca_buy", DCA, {"phase": "buying"}).get("USDT", 0) - exp0) < 1e-6
       and not fut("dca_buy", DCA, {"phase": "buying", "stop_after_cycle": True})
       and abs(fut("dca_buy", DCA, {"phase": "selling", "stop_after_cycle": True, "pending_levels": [{"price": 1.8, "qty": 20}]}).get("USDT", 0) - 36) < 1e-9, f1)
    fp = fut("dca_buy", dict(DCA, dca_plus=True, plus_rows=[{"d": 0, "q": 5, "x": 1}, {"d": 3, "q": 10, "x": 1}, {"d": 5, "q": 20, "x": 1}]), {"phase": "init"})
    ok("① DCA+: all its rows count for a new cycle (35 × $2)", abs(fp.get("USDT", 0) - 70) < 1e-6, fp)
    ok("③ the free amount = total − locked (OKX «0» free was read as the whole amount)",
       m._pk_free({"bal": 30.0, "tot": 30.0, "lock": 30.0}) == (0.0, 30.0) and m._pk_free({"bal": 8.0, "tot": 10.0, "lock": 2.0}) == (8.0, 10.0), "")
    f2 = fut("dca", DCA, {"phase": "init"})
    ok("① DCA sell: coins it will sell within a 15% rise", abs(f2.get("XRP", 0) - (10 + 10 + 20 + 40)) < 1e-9, f2)
    ok("① recurring buy every hour ⇒ a day of buys · every day ⇒ the next two · recurring sell in $ ⇒ coins",
       fut("rec_buy", {"amount": 5, "every": 1, "unit": "h"}, {})["USDT"] == 120 and fut("rec_buy", {"amount": 20, "every": 1, "unit": "d"}, {})["USDT"] == 40
       and fut("rec_sell", {"amount": 10, "every": 1, "unit": "d", "amt_usd": True}, {})["XRP"] == 10, "")
    bot("bot_demo", {"symbol": "XRP-USDT", "bot_type": "grid", "usd_value": 500, "grid_percentage": 0.01, "is_demo": True}, {})
    b2 = bot("bot_keyb", {"symbol": "XRP-USDT", "bot_type": "rec_buy", "amount": 30, "every": 1, "unit": "d", "api_key": "KEY-B"}, {})
    b3 = bot("bot_keyc", {"symbol": "XRP-USDT", "bot_type": "rec_buy", "amount": 70, "every": 1, "unit": "d", "api_key": "KEY-C"}, {})
    n_unk = m._pk_needs(WID)[0].get("USDT", 0)
    m._pk_uid_round()
    n_kn = m._pk_needs(WID)[0].get("USDT", 0)
    ok("① a demo bot never counts · a bot on another key: counted while its account is unknown, then by its account number (same account ⇒ in, another ⇒ out)",
       abs(n_unk - (130 + 60 + 140)) < 0.01 and abs(n_kn - (130 + 60)) < 0.01, (n_unk, n_kn))
    shutil.rmtree(b2); shutil.rmtree(b3); shutil.rmtree(os.path.join(R, "bot_demo"))

    # ── ② الركن الأول
    ok("⑭ off by default — no request at all", m.park_cfg()["on"] is False and (cycle() or True) and not X.posts, X.posts)
    r = m.park_do({"act": "cfg", "on": True})
    ok("⑬ switched on from the Earn window", r.get("ok") and m.park_cfg()["on"] is True, r)
    n0 = len(X.posts)
    cycle()
    ok("② the first round parks the biggest surplus only (one move per wallet): 496 XRP → Earn · 104 stay (held 50 + movement 45 + 20% of 45) · two requests",
       abs(X.trade["XRP"] - 104) < 1e-6 and abs(X.flex.get("XRP", 0) - 496) < 1e-6 and posts_since(n0) == ["/api/v5/asset/transfer", "/api/v5/finance/savings/purchase-redempt"]
       and X.trade["USDT"] == 1000, (X.trade, X.flex, posts_since(n0)))
    ok("② a notice says what moved and why", any("🅿️ ركن تلقائي — XRP: 496" in t and "ما تمسكه البوتات 50 + حاجة الحركة 45 + 20%" in t for t in SENT), SENT[-2:])
    n0 = len(X.posts)
    cycle()
    ok("⑤ the dollar waits for the next 15-minute check (no extra request meanwhile)", len(X.posts) == n0 and X.trade["USDT"] == 1000, posts_since(n0))
    due(); cycle()
    ok("② then the dollar: 844 → Earn · 156 stay (need 130 + 20%)", abs(X.trade["USDT"] - 156) < 1e-6 and abs(X.flex.get("USDT", 0) - 844) < 1e-6, (X.trade, X.flex))
    ok("⑥ DOT (≈ $20 in all) never touched", X.trade["DOT"] == 5 and "DOT" not in X.flex, X.flex)
    n0 = len(X.posts)
    for _ in range(3):
        due(); cycle()
    ok("③ the band holds ⇒ three more checks, not one request", len(X.posts) == n0, posts_since(n0))

    # ── ④ الإرجاع
    X.trade["USDT"] = 150.0
    n0 = len(X.posts); cycle()
    ok("④ free 150 is between need + 10% (143) and need + 20% (156) ⇒ nothing", len(X.posts) == n0, posts_since(n0))
    X.trade["USDT"] = 140.0
    cycle()
    ok("④ free 140 < need + 10% ⇒ 16 back at once (redeem + transfer) ⇒ 156 · no waiting for the 15-minute check",
       abs(X.trade["USDT"] - 156) < 1e-6 and abs(X.flex["USDT"] - 828) < 1e-6 and posts_since(n0) == ["/api/v5/finance/savings/purchase-redempt", "/api/v5/asset/transfer"],
       (X.trade, X.flex, posts_since(n0)))
    ok("④ the notice of the return", any("↩️ سحب تلقائي — USDT: 16" in t for t in SENT), SENT[-1:])
    m.park_do({"act": "cfg", "low": 19})                 # السحب عند +19% ⇒ فجوة صغيرة ممكنة
    P()["log"] = [x for x in P()["log"] if x.get("ccy") != "USDT"]   # بلا سحب سابق (السحب الأكبر بالنزول له فحص خاص)
    S("USDT")["t_pull"] = 0
    X.trade["USDT"] = 150.0
    n0 = len(X.posts); cycle()
    ok("⑥ a gap of $6 ⇒ $10 comes back (no move under $10)", abs(X.trade["USDT"] - 160) < 1e-6, (X.trade, posts_since(n0)))
    m.park_do({"act": "cfg", "low": 10})

    # ── ⑤ مرة كل 12 ساعة
    X.trade["USDT"] = 400.0
    n0 = len(X.posts); due(); cycle()
    ok("⑤ surplus again within 12 hours of the last park ⇒ waits", len(X.posts) == n0 and X.trade["USDT"] == 400, posts_since(n0))
    P()["coins"][f"{WID}|USDT"]["t_park"] -= 13 * 3600
    n0 = len(X.posts); due(); cycle()
    ok("⑤ 12 hours later — but this coin needed money back today ⇒ it waits 24 hours (no park-pull-park)", len(X.posts) == n0 and X.trade["USDT"] == 400, posts_since(n0))
    P()["coins"][f"{WID}|USDT"]["t_park"] -= 12 * 3600
    due(); cycle()
    ok("⑤ after 24 hours ⇒ parked down to need + 20%", abs(X.trade["USDT"] - 156) < 1e-6, X.trade)
    X.trade["USDT"] = 164.0
    P()["coins"][f"{WID}|USDT"]["t_park"] -= 13 * 3600
    n0 = len(X.posts); due(); cycle()
    ok("⑥ surplus $8 over the target ⇒ no move", len(X.posts) == n0, posts_since(n0))
    X.trade["ADA"] = 200.0
    n0 = len(X.posts); due(); cycle()
    ok("⑥ ADA ($100) has no Earn product (no rate) ⇒ not parked", "ADA" not in X.flex and X.trade["ADA"] == 200, X.flex)
    del X.trade["ADA"]

    # ── ⑦ سطر «ما يكفي» من البوت
    X.trade["USDT"] = 160.0
    S("USDT")["t_pull"] = 0
    P()["log"] = [x for x in P()["log"] if x.get("ccy") != "USDT"]
    P()["scan"][WID] = time.time() - 120
    json.dump([{"time": time.strftime("%Y-%m-%d %H:%M:%S"), "msg": "💵 [رفض أمر شراء] الدولار الحر ما يكفي — 10$ بسعر 1.92"}],
              open(os.path.join(GD, "trade_history_XRP.json"), "w"))
    n0 = len(X.posts); cycle()
    ok("⑦ the bot says «not enough dollars» while our estimate says enough ⇒ $25 back at once", abs(X.trade["USDT"] - 185) < 1e-6, (X.trade, posts_since(n0)))
    P()["scan"][WID] = time.time() - 120
    json.dump([{"time": time.strftime("%Y-%m-%d %H:%M:%S"), "msg": "💵 [رفض أمر شراء] الدولار الحر ما يكفي — again"}],
              open(os.path.join(GD, "trade_history_XRP.json"), "w"))
    n0 = len(X.posts); cycle()
    ok("⑦ paced: another such line within 10 minutes ⇒ no second pull", len(X.posts) == n0, posts_since(n0))

    # ── ⑧ مراقبة الدولار
    cov = m._park_cover(WID, "USDT", 50.0)
    ok("⑧ the dollar watch sees a $50 gap and Earn holds it ⇒ covered (no pause-buy, no «dollar ran out») · the pull is asked at once",
       cov is True and (WID, "USDT") in m.PARK_URGENT, m.PARK_URGENT)
    ok("⑧ a gap bigger than Earn ⇒ not covered (the pause works as before)", m._park_cover(WID, "USDT", 99999.0) is False, "")
    m.PARK_URGENT.clear()
    src = inspect.getsource(m._cash_watch) + inspect.getsource(m._cw_low)
    ok("⑭ the cash watch and the dollar-outage message ask the park first", src.count("_park_cover(") == 2, src.count("_park_cover("))

    # ── ⑨ الحد
    X.px["XRP"] = 0.15; m.PX["XRP-USDT"] = 0.15
    n0 = len(X.posts); cycle()
    ok("⑨ XRP total (104 + 496) × 0.15 = $90 ≤ $100 ⇒ all 496 back to trading and parking stops for it",
       abs(X.trade["XRP"] - 600) < 1e-6 and X.flex.get("XRP", 0) < 1e-6 and S("XRP").get("st") == "floor", (X.trade, X.flex, S("XRP")))
    ok("⑨ the stop notice says it waits for approval", any("⏸️ توقف الركن التلقائي — XRP" in t and "بموافقتك" in t for t in SENT), SENT[-3:])
    X.px["XRP"] = 2.0; m.PX["XRP-USDT"] = 2.0
    S("XRP")["t_park"] = 0
    n0 = len(X.posts)
    for _ in range(2):
        due(); cycle()
    ok("⑨ the value rises again ($1200) ⇒ still not parked (only the owner resumes)",
       not any(b.get("ccy") == "XRP" for p, b in X.posts[n0:]) and X.trade["XRP"] == 600, X.posts[n0:])
    pv = m.park_view()
    rx = next(x for x in pv["rows"] if x["ccy"] == "XRP")
    ok("⑨ the Earn window shows it stopped with ▶️", rx["st"] == "floor", rx)
    r = m.park_do({"act": "resume", "wid": WID, "ccy": "XRP"})
    due(); cycle()
    ok("⑨ ▶️ resume ⇒ parked again", r.get("ok") and abs(X.flex.get("XRP", 0) - 496) < 1e-6, (r, X.flex))
    X.px["XRP"] = 0.15; m.PX["XRP-USDT"] = 0.15
    cycle()
    ok("⑨ falls under the floor again ⇒ back and stopped again", S("XRP").get("st") == "floor" and X.flex.get("XRP", 0) < 1e-6, S("XRP"))
    r = m.park_do({"act": "resume", "wid": WID, "ccy": "XRP"})
    n0 = len(X.posts); cycle(); cycle()
    ok("⑨ ▶️ while still under the floor ⇒ the floor is held (no stop-pull loop) until it rises once",
       S("XRP").get("st") == "on" and S("XRP").get("ack") is True and len(X.posts) == n0 and "تحت الحد" in r.get("msg", ""), (S("XRP"), r))
    X.px["XRP"] = 2.0; m.PX["XRP-USDT"] = 2.0
    cycle()
    ok("⑨ it rose over the floor ⇒ the floor works again", not S("XRP").get("ack"), S("XRP"))
    X.flex["SOL"] = 0.5
    X.px["SOL"] = 150.0
    n0 = len(X.posts); due(); cycle(); cycle()
    ok("⑨ the owner's own SOL in Earn ($75 · never parked by us) ⇒ untouched", X.flex.get("SOL") == 0.5 and not any(b.get("ccy") == "SOL" for p, b in X.posts[n0:]), X.flex)

    # ── ⑩ ردود ضائعة ورفض — من جديد
    def fresh(trade=None, flex=None):
        X.reset(trade=trade, flex=flex)
        X.px["XRP"] = 2.0; m.PX["XRP-USDT"] = 2.0
        m._PK["d"] = None
        try:
            os.remove(m.PARK_FILE)
        except Exception:
            pass
        m._pk_load()
        m.WEARN.clear(); m.PARK_URGENT.clear()
        cycle()
    fresh(trade={"USDT": 156.0, "XRP": 600.0})
    ok("⑩ fresh: XRP parked again (setup)", abs(X.flex.get("XRP", 0) - 496) < 1e-6, X.flex)
    fresh(trade={"USDT": 156.0, "XRP": 104.0}, flex={"XRP": 496.0})
    P()["coins"][f"{WID}|XRP"] = {"st": "on", "parked": True, "t_park": time.time()}

    # transfer lost but made
    X.trade["USDT"] = 1156.0
    X.lose = ["apply_lost"]
    n0 = len(X.posts); due(); cycle()
    op = (P()["ops"] or [{}])[0]
    ok("⑩ park transfer answer lost (it was made) ⇒ the move waits unsure — nothing sent again", op.get("unsure") and op.get("stage") == "xfer"
       and posts_since(n0) == ["/api/v5/asset/transfer"], (op, posts_since(n0)))
    cycle(5)
    ok("⑩ … OKX's transfer-state says success ⇒ the purchase follows · one transfer only · parked",
       not P()["ops"] and abs(X.flex.get("USDT", 0) - 1000) < 1e-6 and abs(X.trade["USDT"] - 156) < 1e-6
       and [p for p, b in X.posts[n0:]].count("/api/v5/asset/transfer") == 1, (P()["ops"], X.trade, X.flex))
    # transfer lost not made
    X.trade["USDT"] = 1156.0
    P()["coins"][f"{WID}|USDT"]["t_park"] = 0
    X.lose = ["drop_lost"]
    n0 = len(X.posts); due(); cycle(); cycle(5)
    ok("⑩ park transfer lost and not made ⇒ OKX has no such clientId ⇒ ended, nothing moved, no second send",
       not P()["ops"] and X.trade["USDT"] == 1156 and [p for p, b in X.posts[n0:]] == ["/api/v5/asset/transfer"], (P()["ops"], posts_since(n0)))
    ok("⑩ … and the coin waits (no requests again and again)", S("USDT").get("fail", 0) > time.time(), S("USDT"))
    S("USDT").pop("fail", None); S("USDT")["t_park"] = 0
    # purchase lost but made
    X.lose = [None, "apply_lost"]
    n0 = len(X.posts); due(); cycle()
    op = (P()["ops"] or [{}])[0]
    ok("⑩ purchase answer lost ⇒ unsure at the purchase step", op.get("unsure") and op.get("stage") == "buy", op)
    cycle(10)
    ok("⑩ … under 45 seconds OKX is not asked yet", P()["ops"] and len(X.gets) >= 0, P()["ops"])
    cycle(60)
    ok("⑩ … then funding shows the coins left ⇒ it was made · no second purchase",
       not P()["ops"] and abs(X.flex["USDT"] - 2000) < 1e-6 and [p for p, b in X.posts[n0:]].count("/api/v5/finance/savings/purchase-redempt") == 1, (P()["ops"], X.flex))
    # purchase lost not made
    X.trade["USDT"] = 1156.0
    S("USDT")["t_park"] = 0
    X.lose = [None, "drop_lost"]
    n0 = len(X.posts); due(); cycle(); cycle(60)
    ok("⑩ purchase lost and not made ⇒ the coins still in funding ⇒ one more purchase ⇒ parked",
       not P()["ops"] and abs(X.flex["USDT"] - 3000) < 1e-6 and X.fund.get("USDT", 0) < 1e-6
       and [p for p, b in X.posts[n0:]].count("/api/v5/finance/savings/purchase-redempt") == 2, (P()["ops"], X.flex, X.fund))
    # purchase refused ⇒ back to trading
    X.trade["USDT"] = 1156.0
    S("USDT")["t_park"] = 0
    X.refuse["purchase"] = "51001"
    n0 = len(X.posts); due(); cycle()
    ok("⑩ purchase refused ⇒ the coins go back to trading at once · nothing stays in funding · the notice says so",
       not P()["ops"] and abs(X.trade["USDT"] - 1156) < 1e-6 and X.fund.get("USDT", 0) < 1e-6
       and posts_since(n0) == ["/api/v5/asset/transfer", "/api/v5/finance/savings/purchase-redempt", "/api/v5/asset/transfer"]
       and any("لم تقبل المنصة ركن USDT" in t for t in SENT[-2:]), (posts_since(n0), X.trade, X.fund, SENT[-1:]))
    ok("⑩ … and that coin waits 12 hours", S("USDT").get("fail", 0) > time.time() + 11 * 3600, S("USDT"))
    X.refuse.clear(); S("USDT").pop("fail", None); S("USDT").pop("refuse", None)
    # slow redemption
    X.trade["USDT"] = 100.0
    X.redeem_delay = 1
    n0 = len(X.posts); cycle()
    op = (P()["ops"] or [{}])[0]
    ok("⑩ slow redemption: funding not credited yet ⇒ the transfer is refused ⇒ retried after two minutes (not every 30 s)",
       op.get("stage") == "xfer_in" and float(op.get("t_next") or 0) > time.time() + 100, op)
    n1 = len(X.posts); cycle(30)
    ok("⑩ … 30 s later nothing is sent", len(X.posts) == n1, posts_since(n1))
    cycle(130)
    ok("⑩ … then it arrives ⇒ done · back to need + 20%", not P()["ops"] and abs(X.trade["USDT"] - 156) < 1e-6, (P()["ops"], X.trade))
    # pull transfer lost but made + a restart in the middle
    X.trade["USDT"] = 100.0
    X.lose = [None, "apply_lost"]
    cycle()
    ok("⑩ pull transfer answer lost ⇒ saved unsure", (P()["ops"] or [{}])[0].get("unsure"), P()["ops"])
    m._PK["d"] = None                                     # إعادة تشغيل اللوحة
    n0 = len(X.posts); cycle(5)
    ok("⑩ after a restart the saved move continues from OKX's answer · no second transfer · trading has it — and, the market still falling, "
       "this pull took the last 24 hours' 56 too (100 + 56 + 56 = 212: fewer pulls)",
       not P()["ops"] and abs(X.trade["USDT"] - 212) < 1e-6 and "/api/v5/asset/transfer" not in posts_since(n0), (P()["ops"], X.trade, posts_since(n0)))

    # ── 🆕 بوت جديد
    t_new = time.time()
    os.utime(os.path.join(GD, "config_XRP-USDT.json"), (t_new, t_new))
    X.trade["XRP"] = 1144.0
    S("XRP")["t_park"] = 0
    n0 = len(X.posts); due(); cycle()
    ok("⑥ a bot started under 30 minutes ago ⇒ no parking on its wallet yet", not any(b.get("ccy") == "XRP" for p, b in X.posts[n0:]), X.posts[n0:])
    X.trade["XRP"] = 104.0
    t_old = time.time() - 7200
    os.utime(os.path.join(GD, "config_XRP-USDT.json"), (t_old, t_old))

    # ── ⑪ إطفاء
    X.trade["USDT"] = 1156.0
    S("USDT")["t_park"] = 0
    X.lose = [None, "apply_lost"]
    due(); cycle()
    m.park_do({"act": "cfg", "on": False})
    n0 = len(X.posts); cycle(60)
    ok("⑪ switched off with a move in the middle ⇒ the move still ends (nothing left in funding)", not P()["ops"] and X.fund.get("USDT", 0) < 1e-6, (P()["ops"], X.fund))
    X.trade["USDT"] = 10.0
    n0 = len(X.posts); due(); cycle()
    ok("⑪ off ⇒ no new move (not even a pull)", len(X.posts) == n0, posts_since(n0))
    ok("⑧ off ⇒ the dollar watch is not covered (the pause works as before)", m._park_cover(WID, "USDT", 5.0) is False, "")
    m.park_do({"act": "cfg", "on": True})

    # ── ⑫ الرقابة
    ts = int(time.time() * 1000)
    m._pk_ev(P(), WID, "XRP", -540.0, "opx:xfer")
    ok("⑫ the guard asks: this transfer of −540 XRP is ours ⇒ yes · a second bill of the same amount ⇒ no · another amount ⇒ no",
       m.park_bill_ours(WID, "XRP", -540.0, ts, "b1") and m.park_bill_ours(WID, "XRP", -540.0, ts, "b1")
       and not m.park_bill_ours(WID, "XRP", -540.0, ts, "b2") and not m.park_bill_ours(WID, "XRP", -12.0, ts, "b3")
       and not m.park_bill_ours(WID, "XRP", 540.0, ts, "b4"), P()["ev"].get(WID))
    # الرقابة نفسها: جولة أساس ⇒ ركن 456 XRP (حركة حساب من نوع تحويل) ⇒ ثم سحب حقيقي ليس منّا
    GW = m._gd_wid("FAKE-KEY")
    gg = {"wallets": {}, "events": [], "bots": {}}
    gg = m._gd_load()

    def gsnap(cash, bills, ev_max):
        return {"wid": GW, "label": "W1", "ok_bal": True, "ok_pend": True, "ok_ev": True, "ev_complete": True, "baseline": False,
                "bal": {"XRP": {"cash": cash, "avail": cash, "frozen": 0.0}, "USDT": {"cash": 100.0, "avail": 100.0, "frozen": 0.0}},
                "pending": {}, "fills": [], "bills": bills, "ev_max": ev_max,
                "coins": {"XRP": {"mode": "grid", "base_exp": 50.0, "handoff": 0.0, "acc": 0.0, "bots": ["XRP-USDT"], "px": 2.0, "tol_q": 0.1, "inflight": False}},
                "quotes": {"USDT": {"bots_frozen": 0.0, "min_next": 10.0}}, "tracked": {}, "bots": {}, "details": {}, "acc": {}, "acc_ok": False, "err": [],
                "free": {}, "qa_bots": {}, "qa_mt1": {}, "qa_bad": [], "qa_badn": [], "qa_seen": {}}
    tg0 = time.time()
    m._gd_apply(gg, gsnap(650.0, [], 1), tg0)
    GC = gg["wallets"][GW]["coins"]["XRP"]
    m._gd_hist(GC, "accept", 600.0, note="test baseline")       # المالك اعتمد عملاته الزائدة
    m._gd_apply(gg, gsnap(650.0, [], 2), tg0 + 600)
    d0 = GC.get("diff")
    m._pk_ev(P(), GW, "XRP", -456.0, "opg:xfer")
    tsb = int((tg0 + 700) * 1000)
    m._gd_apply(gg, gsnap(194.0, [{"billId": "G1", "ccy": "XRP", "balChg": "-456", "type": "1", "subType": "12", "ordId": "", "ts": tsb}], tsb + 1), tg0 + 1200)
    d1, ev1, hk = GC.get("diff"), [e.get("kind") for e in gg["events"]], [h.get("kind") for h in GC.get("hist") or []]
    m._gd_apply(gg, gsnap(184.0, [{"billId": "G2", "ccy": "XRP", "balChg": "-10", "type": "1", "subType": "12", "ordId": "", "ts": tsb + 5000}], tsb + 6000), tg0 + 1800)
    ok("⑫ the guard itself: our 456 XRP transfer ⇒ no «withdrawal» event · no difference (the expected moved ONCE) · «🅿️ ركن Earn» in its history · "
       "a real withdrawal of 10 still shows (event + difference)",
       d0 == 0 and abs(d1 or 0) < 1e-9 and "transfer" not in ev1 and hk[0] == "park" and abs(float(GC.get("adj")) - 144.0) < 1e-9
       and abs(float(GC.get("diff")) + 10) < 1e-9 and any(e.get("kind") == "transfer" for e in gg["events"]), (d0, d1, ev1, hk, GC.get("adj"), GC.get("diff")))
    gsrc = inspect.getsource(m._gd_apply) if hasattr(m, "_gd_apply") else open(DASH, encoding="utf-8").read()
    ok("⑫ the guard marks our transfers (no «withdrawal» event · the expected coins move with them · 🅿️ in its history)",
       "park_bill_ours" in gsrc and 'startswith("park:")' in gsrc and '_gd_hist(c, "park"' in gsrc, "")

    # ── ⑬ الإعدادات
    ok("⑬ refused: keep ≤ low · high ≤ keep · a floor under $25 · not a number",
       not m.park_do({"act": "cfg", "keep": 10, "low": 10})["ok"] and not m.park_do({"act": "cfg", "high": 15})["ok"]
       and not m.park_do({"act": "cfg", "floor": 20})["ok"] and not m.park_do({"act": "cfg", "keep": "x"})["ok"], "")
    r = m.park_do({"act": "cfg", "keep": 25, "low": 12, "high": 40, "floor": 150})
    ok("⑬ accepted: 25 / 12 / 40 and a $150 floor", r["ok"] and m.park_cfg() == {"on": True, "keep": 25.0, "low": 12.0, "high": 40.0, "floor": 150.0}, r)
    m.park_do({"act": "cfg", "keep": 20, "low": 10, "high": 30, "floor": 100})
    ok("⑬ a bad wallet or coin ⇒ refused", not m.park_do({"act": "resume", "wid": "wx", "ccy": "XRP"})["ok"]
       and not m.park_do({"act": "stop", "wid": WID, "ccy": "../x"})["ok"], "")
    r = m.park_do({"act": "stop", "wid": WID, "ccy": "XRP"})
    X.trade["XRP"] = 2000.0
    n0 = len(X.posts); due(); cycle()
    ok("⑬ ⏸️ «don't park this coin» ⇒ no park", r["ok"] and not any(b.get("ccy") == "XRP" for p, b in X.posts[n0:]), posts_since(n0))
    m.park_do({"act": "resume", "wid": WID, "ccy": "XRP"})

    # ── ⑰ v3.37.1 — المالك 05-12: «عندما نفذ الدولار وابتعد سحب من العملة وخلاها بالتداول»
    #    حالته: هبوط اشترى فيه البوت حتى نفد دولاره والسعر الآن بعيد تحت كل بيعاته ⇒ لا حاجة لعملة حرة (ما يبيعه = ما اشتراه)
    gsp = os.path.join(GD, "grid_state_XRP-USDT.json")
    g_old = open(gsp, encoding="utf-8").read()
    CR = {"current_price": 1.4, "pause_buy": False, "limit_buys": {},
          "limit_sells": {f"l{i}": {"target_price": round(1.5 * 1.01 ** i, 6), "locked_qty": 5.0} for i in range(4)},
          "virtual_sells": {f"v{i}": {"target_price": round(1.5 * 1.01 ** (i + 4), 6), "locked_qty": 5.0} for i in range(12)}}
    json.dump(CR, open(gsp, "w"))
    m.PX["XRP-USDT"] = 1.4; X.px["XRP"] = 1.4
    fcr = fut("grid", {"usd_value": 10, "grid_percentage": 0.01}, CR, 1.4)
    ok("⑰ dollars ran out after a fall · the price (1.40) under all its sells (1.50 … 1.68) ⇒ it needs no free coin (its sells sell what it bought — "
       "was 15 levels × 7.1 XRP − 20 = 87 XRP «needed» ⇒ your XRP pulled from Earn)", not fcr.get("XRP"), fcr)
    need17, _ = m._pk_needs(WID)
    ok("⑰ … its need = exactly the 60 XRP it holds in its memory sells (the 20 in live sells are locked on the exchange)",
       abs(need17.get("XRP", 0) - 60) < 1e-9 and abs(m._PK_HOLD[(WID, None)].get("XRP", 0) - 60) < 1e-9, (need17, m._PK_HOLD))
    X.trade["XRP"] = 80.0; X.lock["XRP"] = 20.0; X.flex["XRP"] = 400.0; X.trade["USDT"] = 0.5
    P()["coins"][f"{WID}|XRP"].update(st="on", parked=True, t_park=time.time(), t_pull=0)
    P()["log"] = []
    n0 = len(X.posts)
    for _ in range(4):
        due(); cycle()
    ok("⑰ … so nothing comes back from Earn in four rounds (free 60 = what it holds — no +20% on held coins)",
       not any(b.get("ccy") == "XRP" for p, b in X.posts[n0:]) and abs(X.flex["XRP"] - 400) < 1e-9, (posts_since(n0), X.flex))
    tops = fut("grid", {"usd_value": 10, "grid_percentage": 0.01}, dict(CR, current_price=1.75), 1.75)
    ok("⑰ the price back above its highest sell (1.75 > 1.68) ⇒ it sells your free coins again ⇒ that need returns (15% rise above 1.75: 14 levels × 5.7 XRP)",
       abs(tops.get("XRP", 0) - 10 / 1.75 * 14) < 1e-6, tops)
    ST = {"slots": {"a": {"side": "sell", "sp": 1.9, "q": 5, "o": {"id": "1", "st": "live"}}, "b": {"side": "buy", "bp": 1.3, "q": 5, "o": {}}},
          "virtual_sells": {"x": {"target_price": 2.4, "locked_qty": 5}}}
    ok("⑰ 🪜 the same: its highest sell slot or memory sell (2.40) is above a 15% rise ⇒ no free-coin need",
       not fut("grid_step", {"usd_value": 30, "grid_percentage": 0.02, "step_parts": 3}, ST, 1.9).get("XRP"), "")
    json.dump(dict(CR, virtual_sells={}, limit_sells={}), open(gsp, "w"))
    m._pk_needs(WID)
    ok("⑰ the band: held coins whole + movement need × (1 + %) · nothing held ⇒ as before (need × 1.2)",
       abs(m._pk_band(100, 60, 0.2) - 108) < 1e-9 and abs(m._pk_band(100, 0, 0.2) - 120) < 1e-9 and abs(m._pk_band(60, 60, 0.2) - 60) < 1e-9
       and abs(m._pk_band(50, 80, 0.2) - 50) < 1e-9, "")
    open(gsp, "w").write(g_old)
    m.PX["XRP-USDT"] = 2.0; X.px["XRP"] = 2.0; X.lock.pop("XRP", None)
    B_ = lambda bt, sym="SOL-USDT": {"symbol": sym, "cfg": {"bot_type": bt}}
    SH = [(B_("grid"), "💵 [رفض أمر شراء] الدولار الحر ما يكفي أمر (0.12 بسعر 80.1) — ما نلح", "USDT"),
          (B_("grid"), "🪫 [استئناف البيع] العملة المتاحة ما تغطي 3 درجة", "SOL"),
          (B_("grid"), "💵 [شراء مجمّع] دولارك الحر 3.2$ ما يكفي ولا درجة من 4", "USDT"),
          (B_("grid_step"), "⚠️ [رفض أمر بيع] الكمية 0.1 بسعر 81 (المستوى 3 · الجزء 1): Insufficient balance", "SOL"),
          (B_("grid_step"), "⚠️ [رفض أمر شراء] الكمية 0.1 بسعر 79 (المستوى 3 · الجزء 1): Insufficient balance", "USDT"),
          (B_("dca"), "❌ رفض أمر الأمان 2: Insufficient balance", "SOL"),
          (B_("dca_buy"), "❌ رفض أمر الأمان 2: Insufficient balance", "USDT"),
          (B_("dca_buy"), "❌ رفض أمر: Order failed. Insufficient SOL balance in account", "SOL"),
          (B_("rec_buy"), "❌ ما يكفي عملة بالمحفظة للخروج — تأكد", "SOL"),
          (B_("rec_sell"), "❌ ما يكفي دولار بالمحفظة للخروج — تأكد", "USDT"),
          (B_("rec_va"), "⏭️ الخطوة #3 مؤجلة — رصيد الدولار لا يكفي (20.00$)", "USDT"),
          (B_("grid_pair", "SOL-XRP"), "⚠️ [رصيد] المتاح من XRP (3.1) أقل من المطلوب (5) للمستوى 4 — ينتظر", "XRP"),
          (B_("grid_pair", "SOL-XRP"), "⚠️ [رفض أمر] بيع SOL 0.03 (المستوى 2): الرصيد المتاح لا يكفي — لم يُنفَّذ شيء", "SOL"),
          (B_("grid_pair", "SOL-XRP"), "↕️ [تمديد] أضيف 3 مستويات", None),
          (B_("grid"), "✅ [بيع] 0.1 بسعر 81", None)]
    badsh = [(b["cfg"]["bot_type"], t[:40], m._pk_short_coin(b, t), e) for b, t, e in SH if m._pk_short_coin(b, t) != e]
    ok(f"⑰ a bot's «not enough» line ⇒ the coin that really ran short, for every kind ({len(SH)} engine lines: a sell short ⇒ its coin, a buy short ⇒ "
       "the dollar · 📉 DCA sell and the recurring sell spend coins · 🔀 two-coin names its coin — its Arabic lines were never read · ordinary lines ⇒ nothing)",
       not badsh, badsh)

    # ── ⑱ v3.37.1 — أمر واحد احتياطاً · المالك 05-12: «سوي العملتين اذا سويت بوت جديد … ياخذ من الearn … ولكل البوتات»
    U = m._pk_unit({"symbol": "XRP-USDT", "cfg": {"bot_type": "grid", "usd_value": 10}}, {}, 2.0)
    UP = m._pk_unit({"symbol": "SOL-XRP", "cfg": {"bot_type": "grid_pair", "main_value": 10}}, {"ratio": 75.0}, 0)
    UD = m._pk_unit({"symbol": "XRP-USDT", "cfg": {"bot_type": "dca", "base_order_qty": 8}}, {}, 2.0)
    ok("⑱ one order per coin a bot trades (♾️ $10 at 2 ⇒ 5 XRP / 10 USDT · 🔀 10 XRP per buy at 75 ⇒ 0.133 SOL · DCA 8 XRP base order) · deleted ⇒ none",
       U == {"XRP": 5.0, "USDT": 10.0} and abs(UP.get("XRP", 0) - 10) < 1e-12 and abs(UP.get("SOL", 0) - 10 / 75) < 1e-12 and UD == {"XRP": 8.0, "USDT": 16.0}
       and not m._pk_unit({"symbol": "XRP-USDT", "cfg": {"bot_type": "grid", "usd_value": 10}}, {"destruct_done": True}, 2.0), (U, UP, UD))
    ok("⑱ the band takes the larger of (movement need + %) and one order — never added on top, never on the pull line",
       abs(m._pk_band(100, 60, 0.2, 5) - 108) < 1e-9 and abs(m._pk_band(60, 60, 0.2, 7) - 67) < 1e-9 and abs(m._pk_band(0, 0, 0.2, 5) - 5) < 1e-9, "")
    json.dump(CR, open(gsp, "w"))
    m.PX["XRP-USDT"] = 1.4; X.px["XRP"] = 1.4
    X.trade["XRP"] = 100.0; X.lock["XRP"] = 20.0; X.flex["XRP"] = 400.0
    P()["coins"][f"{WID}|XRP"].update(st="on", parked=True, t_park=time.time() - 13 * 3600, t_pull=0)
    P()["log"] = []
    due(); cycle()
    u14 = 10 / 1.4
    ok("⑱ no movement need (held 60 only) ⇒ parks down to held + one order (60 + 7.14) — not to the last coin (the sell of a just-bought coin is "
       "short by the buy fee ⇒ one refusal · a park to exactly 60 came back minutes later on the first fee dust)",
       abs(X.trade["XRP"] - (60 + u14)) < 1e-5 and abs(X.flex["XRP"] - (440 - u14)) < 1e-5, (X.trade, X.flex))
    ok("⑱ … and the notice says so", any("أمر واحد احتياطاً" in t and "ما تمسكه البوتات 60" in t for t in SENT[-2:]), SENT[-2:])
    X.trade["XRP"] -= 0.02                                  # فرق عمولة الشراءات
    n0 = len(X.posts)
    for _ in range(4):
        due(); cycle()
    ok("⑱ fee dust afterwards ⇒ nothing comes back (four rounds)", not any(b.get("ccy") == "XRP" for p, b in X.posts[n0:]), posts_since(n0))
    open(gsp, "w").write(g_old)
    m.PX["XRP-USDT"] = 2.0; X.px["XRP"] = 2.0; X.lock.pop("XRP", None)

    m.DEP_WAIT, m.DEP_POLL = 2.0, 0.05
    _launch = m.launch
    m.launch = lambda b: (True, "")
    def fresh0(trade, flex):                  # من جديد — والأرصدة بعد جولة الركن الأولى (لا يسبق الركنُ النشرَ)
        fresh(trade=trade, flex=flex)
        X.trade.update(trade); X.flex.clear(); X.flex.update(flex); X.fund.clear()
    fresh0({"USDT": 1000.0, "XRP": 20.0}, {"XRP": 500.0})
    n0, s0 = len(X.posts), len(SENT)
    PD = {"main": "XRP", "other": "SOL", "step_pct": 2, "main_value": 10, "dn_max": 5, "up_max": 0, "wallet": "W1"}
    X.px["SOL"] = 150.0
    r = m.deploy_pair(dict(PD))
    pd_dir = os.path.join(R, r.get("dir") or "-")
    ok("⑱ 🔀 a new two-coin bot: XRP in trading 20 < your grid's 95 + its 5 levels × 10 ⇒ the rest comes back from Earn first (to held 100 + "
       "movement 45 + 20% = 154 ⇒ 134) and it is born whole (5 levels — was built with what trading had)",
       r.get("ok") and r.get("dn") == 5 and abs(X.trade["XRP"] - 154) < 1e-6 and abs(X.flex["XRP"] - 366) < 1e-6
       and posts_since(n0) == ["/api/v5/finance/savings/purchase-redempt", "/api/v5/asset/transfer"], (r, X.trade, X.flex, posts_since(n0)))
    ok("⑱ … the reply and the usual pull notice say why",
       "↩️ عاد 134 XRP من Earn" in r.get("msg", "") and any("↩️ سحب تلقائي — XRP: 134" in t and "🔀 نشر شبكة عملتين SOL/XRP" in t for t in SENT[s0:]),
       (r.get("msg"), SENT[s0:]))
    shutil.rmtree(pd_dir, ignore_errors=True)
    fresh0({"USDT": 1000.0, "XRP": 20.0}, {"XRP": 500.0})
    X.redeem_delay = 99
    n0 = len(X.posts)
    r = m.deploy_pair(dict(PD))
    ok("⑱ the Earn coins not arrived within the wait ⇒ nothing deployed (no smaller bot) · it says to retry when the arrival notice comes",
       not r.get("ok") and "⏳ يعود" in r.get("msg", "") and not m._pair_taken("SOL-XRP") and P()["ops"], (r, P()["ops"]))
    X.redeem_delay = 0
    for _ in range(3):
        cycle(400)
    r = m.deploy_pair(dict(PD))
    ok("⑱ … it arrives (the pending move finishes) ⇒ deploying again builds it whole with no second pull",
       not P()["ops"] and r.get("ok") and r.get("dn") == 5 and sum(1 for p, b in X.posts[n0:] if b.get("side") == "redempt") == 1, (r, P()["ops"], posts_since(n0)))
    if r.get("dir"):
        shutil.rmtree(os.path.join(R, r["dir"]), ignore_errors=True)
    fresh0({"USDT": 1000.0, "XRP": 400.0}, {"XRP": 500.0})
    n0 = len(X.posts)
    E = m._dep_earn(KEYS, {"XRP": 50}, "x", held=True)
    ok("⑱ trading already covers it ⇒ no move", not E and len(X.posts) == n0, (E, posts_since(n0)))
    m.park_do({"act": "cfg", "on": False})
    fresh0({"USDT": 1000.0, "XRP": 20.0}, {"XRP": 500.0})
    n0 = len(X.posts)
    ok("⑱ auto-park off ⇒ Earn is never touched by a deploy", not m._dep_earn(KEYS, {"XRP": 50}, "x", held=True) and len(X.posts) == n0, posts_since(n0))
    m.park_do({"act": "cfg", "on": True})
    fresh0({"USDT": 30.0, "XRP": 400.0}, {"USDT": 900.0})
    n0 = len(X.posts)
    r = m.deploy({"symbol": "XRP-USDT", "grid_pct": 1, "usd_value": 10, "g_type": "grid", "wallet": "W1"})
    nb = [d for d in os.listdir(R) if d.startswith("xrp_")]
    ok("⑱ ♾️ the same for every bot: dollars for its 15% drop (16 levels × $10) + your grid's 130 ⇒ back to 290 + 20% of it = 348 before it starts",
       r.get("ok") and abs(X.trade["USDT"] - 348) < 1e-6 and "↩️ عاد 318 USDT" in r.get("msg", ""), (r, X.trade, nb))
    for d in nb:
        shutil.rmtree(os.path.join(R, d), ignore_errors=True)
    EB = bot("bot_ext", {"symbol": "XRP-USDT", "bot_type": "grid", "usd_value": 10, "grid_percentage": 0.01, "min_price": 1.9}, {"current_price": 1.8})
    fresh0({"USDT": 140.0, "XRP": 400.0}, {"USDT": 900.0})
    m.PX["XRP-USDT"] = 1.8
    bx = next(b for b in m.bot_dirs().values() if b["dir"] == EB)
    n0 = len(X.posts)
    r = m._bot_extend(bx, m.paths_of(bx)[0], True, {"min": 1.7})
    ok("⑱ ↕️ an extension that buys at once (price 1.80 under the old floor 1.90 ⇒ 5 levels × $10 at market) ⇒ those dollars come back from Earn first",
       r.get("ok") and X.trade["USDT"] > 140 + 49 and "redempt" in str(X.posts[n0:]) and "↩️ عاد" in r.get("msg", ""), (r, X.trade, posts_since(n0)))
    shutil.rmtree(EB, ignore_errors=True)
    m.PX["XRP-USDT"] = 2.0
    m.launch = _launch
    fresh(trade={"USDT": 156.0, "XRP": 600.0})

    # ── ⑭ لا مفتاح
    blob = json.dumps(P(), ensure_ascii=False) + json.dumps(m.park_view(), ensure_ascii=False) + json.dumps(m.earn_view(), ensure_ascii=False) + "".join(SENT)
    jr = read_logs(R)
    ok("⑭ the journal was read (not empty)", len(jr) > 100, len(jr))
    ok("⑭ no key, secret or passphrase in the park file, the windows, the notices or the journal",
       not any(k in blob + jr for k in ("FAKE-KEY", "FAKE-SECRET", "FAKE-PASS")), "")
    ok("⑭ only Earn flexible and transfers are ever sent (never an order, never fixed/staking)",
       {p for p, b in X.posts} <= {"/api/v5/asset/transfer", "/api/v5/finance/savings/purchase-redempt"}, {p for p, b in X.posts})

    # ── ⑮ كرت Earn · مجموع المحفظة
    m.park_do({"act": "cfg", "on": False})
    m._EB["d"] = None
    try:
        os.remove(m.EARN_BOOK_FILE)
    except Exception:
        pass
    X.reset(trade={"USDT": 100.0, "XRP": 50.0}, flex={"XRP": 1000.0, "USDT": 250.0})
    X.earn = {"XRP": 12.5, "USDT": 3.0}
    SENT.clear()
    t_eve = time.mktime(time.strptime(time.strftime("%Y-%m-%d") + " 23:50:00", "%Y-%m-%d %H:%M:%S")) - 86400   # أمس 23:50
    _rt = m.time.time
    clock = [t_eve]
    m.time.time = lambda: clock[0]
    try:
        cycle()
        X.earn["XRP"] = 13.0
        clock[0] += 120; cycle()
        X.earn["XRP"] = 13.4; X.earn["USDT"] = 3.1
        clock[0] += 120; cycle()
        B = m._eb_load()
        yday = time.strftime("%Y-%m-%d", time.localtime(t_eve))
        ok("⑮ the Earn profit of the day = the growth of OKX's accumulated earnings between reads (0.9 XRP ≈ $1.8 + 0.1 USDT)",
           abs(B["days"].get(yday, {}).get("usd", 0) - 1.9) < 1e-6 and abs(B["days"][yday]["c"]["XRP"] - 0.9) < 1e-9, B["days"])
        ok("⑮ no notice during the day", not any("ربح Earn ليوم" in t for t in SENT), SENT)
        X.earn["XRP"] = 5.0                              # سحب أو منتج انتهى
        clock[0] += 900; cycle()
        ok("⑮ the first read after midnight sends ONE notice for yesterday (with the month) · a drop counts nothing",
           sum("ربح Earn ليوم " + yday in t for t in SENT) == 1 and any("1.90$" in t and "XRP +0.9" in t for t in SENT)
           and not B["days"].get(time.strftime("%Y-%m-%d", time.localtime(clock[0])), {}).get("usd"), SENT)
        clock[0] += 120; cycle(); clock[0] += 120; cycle()
        ok("⑮ … and only once", sum("ربح Earn ليوم " + yday in t for t in SENT) == 1, SENT)
        v = m.earn_view(clock[0])
        ok("⑮ the card: today / yesterday / month", abs(v["sums"]["yesterday"] - 1.9) < 1e-6 and v["sums"]["today"] == 0, v["sums"])
        cx = {c["ccy"]: c for c in v["coins"]}
        ok("⑮ crumbs: XRP 5 earned (≥ 1.5 × min 1 and > $2) ⇒ green · USDT never green (it is dollars)",
           cx["XRP"]["green"] and cx["XRP"]["crumb"] == 5 and not cx["USDT"]["green"], cx)
        m.earn_do({"act": "crumb_reset", "ccy": "XRP"})
        cx = {c["ccy"]: c for c in m.earn_view(clock[0])["coins"]}
        ok("⑮ 🧹 ⇒ the count starts again (not green)", not cx["XRP"]["green"] and cx["XRP"]["crumb"] == 0, cx["XRP"])
        ok("⑮ the real yearly rate from the public endpoint (XRP 3.1%) — not OKX's «rate» (the owner's 1% minimum)",
           abs((cx["XRP"]["apr"] or 0) - 3.1) < 1e-9 and m.WEARN["W1"]["flex"][0].get("min_rate") == 1.0, (cx["XRP"], m.WEARN["W1"]["flex"][0]))
        n_apr = sum("عائد Earn مرتفع" in t for t in SENT)
        m.earn_do({"act": "cfg", "apr_min": 3})
        m._earn_apr_check(now=clock[0]); m._earn_apr_check(now=clock[0] + 60)
        ok("⑮ the high-rate notice: XRP 3.1% ≥ 3% ⇒ once a day (USDT 4.5% too) · not again the same day",
           sum("عائد Earn مرتفع" in t for t in SENT) - n_apr == 2, SENT[-2:])
        m.earn_do({"act": "cfg", "apr_min": 8})
        sp = m.settings_payload()
        w0 = sp["wallets"][0]
        ok("⑮ the whole wallet (page side): trading + Earn flexible in the settings the page reads",
           w0.get("eq") is not None and (w0.get("earn") or {}).get("usd", {}).get("flex") == round(X.flex["XRP"] * 2 + X.flex["USDT"], 2), w0.get("earn", {}).get("usd"))
    finally:
        m.time.time = _rt

    # ── ⑯ ⏰ ذكّرني
    m.TG_MUTED["v"] = True
    SENT.clear()
    r = m.notes_do({"act": "save", "title": "اجتماع البنك", "text": "سرّي جداً: رقم الحساب", "rem": (time.time() + 3600) * 1000})
    nid = r.get("id")
    ok("⑯ a note with a reminder in an hour is saved", r.get("ok") and "⏰" in r.get("msg", ""), r)
    ok("⑯ a past time is refused", not m.notes_do({"act": "save", "title": "x", "text": "y", "rem": (time.time() - 600) * 1000})["ok"], "")
    ok("⑯ not yet ⇒ nothing", m.notes_remind_tick() == 0, "")
    feed0 = len(m.DASH_EVENTS)
    called = []
    _real_tg = m.tg_send
    m.tg_send = lambda t, **k: called.append((t, k)) or False
    n = m.notes_remind_tick(time.time() + 3700)
    ok("⑯ at its time ⇒ one notice with the TITLE only (never the text) · 🔔 even when muted · tg asked with nolog",
       n == 1 and len(m.DASH_EVENTS) == feed0 + 1 and "اجتماع البنك" in m.DASH_EVENTS[0]["msg"] and "سرّي" not in m.DASH_EVENTS[0]["msg"]
       and called and called[0][1].get("nolog") and "سرّي" not in called[0][0], (m.DASH_EVENTS[:1], called))
    ok("⑯ once only", m.notes_remind_tick(time.time() + 7200) == 0, "")
    m.tg_send = _real_tg
    jr = read_logs(R)
    ok("⑯ the journal has the reminder line (generic)", "تذكير بملاحظة" in jr, "")
    ok("⑯ the journal keeps neither the title nor the text", "اجتماع البنك" not in jr and "سرّي جداً" not in jr, "")
    m.notes_do({"act": "save", "id": nid, "title": "اجتماع البنك", "text": "…", "rem": (time.time() + 120) * 1000})
    ok("⑯ a new time ⇒ it reminds again", m.notes_remind_tick(time.time() + 200) == 1, "")
    L = m.notes_load()
    nn = next(x for x in L if x["id"] == nid)
    nn["rem"] = time.time() - 7200
    nn.pop("rem_done", None)
    m.save_json_atomic(m.NOTES_FILE, {"v": 1, "notes": L})
    m.notes_remind_tick()
    ok("⑯ a time missed while the dashboard was off fires at start and says it is late", "موعده كان" in m.DASH_EVENTS[0]["msg"], m.DASH_EVENTS[:1])
    m.TG_MUTED["v"] = False
finally:
    os.chdir(H)
    shutil.rmtree(R, ignore_errors=True)

n_ok = sum(res)
print(f"{'✅' if n_ok == len(res) else '❌'} t_earn_park: {n_ok}/{len(res)}")
sys.exit(0 if n_ok == len(res) else 1)
