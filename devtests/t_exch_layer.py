# 🔌 v3.36.83 — the exchange layer (the owner 29-11: «فقط جهز الطبقة الي راح تربط كل المنصات والearn خليه يعتمد على api المربوط
#   بالمحفظة … وياخذ رمز المنصه الحقيقي مال okx يخليه على الكروت اضبط البرنامج كليا حتى على شكل وجبات»). A closed folder, fake keys,
#   no network · a SECOND, made-up exchange («تست إكس») is registered by this test only, to prove the program really routes by exchange:
#   ① OKX is the first translator and the default · the list the page reads · an unknown exchange refused
#   ② every signed request goes to the exchange of its key (a wallet on the test exchange ⇒ its translator · OKX keys ⇒ OKX as before)
#   ③ a wallet carries its exchange and every bot deployed on it inherits it · the key check asks the wallet's exchange · the messages
#      name the exchange · a passphrase-less exchange needs two keys
#   ④ the engines never change: a bot on an exchange without a runner does not start (reason given) · with a runner it starts through it
#      (the same engine file behind it) · an OKX bot starts as before
#   ⑤ Earn follows the wallet's exchange: an exchange that cannot read it says so (no request) and stays out of the auto-park · one that
#      can: one row per exchange × coin · the rate and the crumbs' minimum from that exchange · 🧹 per exchange · the high-rate notice
#      names the exchange · a wallet's need counts only the bots on its exchange
#   ⑥ what assumed OKX: the keys complete per exchange · refusals named after the exchange · the accumulator's own minimum and step ·
#      the guard asks only for what the exchange gives
#   python3 devtests/t_exch_layer.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


R = tempfile.mkdtemp(prefix="t_exch_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": [{"name": "W-OKX", "api": "OKX-KEY", "sec": "S1", "pass": "P1"}]}, open(os.path.join(R, "monitor_config.json"), "w"))
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_ex", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_ex", ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    m.tg_send = lambda *a, **k: True
    m._okx_pub = lambda *a, **k: None
    OKXC = []
    m._okx_get_raw = lambda path, *k: OKXC.append(("get", path, k[0])) or {"code": "0", "data": [{"totalEq": "1", "details": []}]}
    m._okx_post_raw = lambda path, body, *k: OKXC.append(("post", path, k[0])) or {"code": "0", "data": [{}]}
    m._okx_key_test = lambda k, s, p, need_trade=False: {"ok": True, "code": "", "msg": "", "hosts": {}, "warn": []}
    TXC = []

    class TestEx(m.ExchangeAdapter):
        id, name, short, site = "testex", "تست إكس", "TX", "example.invalid"
        features = {"trade": True, "passphrase": False}
        runner = None

        def get(self, path, key, sec, pas):
            TXC.append(("get", path, key))
            return {"code": "0", "data": [{"totalEq": "2", "details": []}]}

        def post(self, path, payload, key, sec, pas):
            TXC.append(("post", path, key))
            return {"code": "0", "data": [{}]}

        def key_test(self, k, s, p, need_trade=False):
            TXC.append(("key_test", k))
            return {"ok": k != "BAD", "code": "50113" if k == "BAD" else "", "msg": "مفتاح مرفوض" if k == "BAD" else "", "warn": []}

        def engine_runner(self, b):
            return TestEx.runner

    TX = m.ex_register(TestEx())

    # ① القائمة والافتراضي
    L = {e["id"]: e for e in m.ex_list()}
    ok("① OKX is the first translator and the default · its icon comes from its own site · it supports trading and Earn",
       m.EX_DEFAULT == "okx" and L["okx"]["name"] == "OKX" and L["okx"]["logo"].startswith("https://www.okx.com/") and L["okx"]["features"].get("earn_move")
       and m.ex_get("nope").id == "okx" and not m.ex_valid("nope"), L.get("okx"))
    ok("① the second exchange registered by one line shows in the list the page reads", "testex" in L and L["testex"]["short"] == "TX", list(L))

    # ③ محفظة على المنصة الثانية
    r = m.wallet_op({"op": "add", "name": "W-TX", "api": "TX-KEY", "sec": "S2", "pass": "", "exchange": "testex"})
    ok("③ a wallet on the test exchange: two keys are enough (no passphrase there) · its key checked by ITS exchange · the message names it",
       r.get("ok") and ("key_test", "TX-KEY") in TXC and "تست إكس" in r.get("msg", ""), r)
    r2 = m.wallet_op({"op": "add", "name": "W-BAD", "api": "BAD", "sec": "S", "pass": "", "exchange": "testex"})
    ok("③ a key the exchange refuses is not saved — the message names that exchange", not r2.get("ok") and "تست إكس" in r2.get("msg", ""), r2)
    r3 = m.wallet_op({"op": "add", "name": "W-X", "api": "K", "sec": "S", "pass": "P", "exchange": "mars"})
    ok("③ an unknown exchange is refused", not r3.get("ok") and "منصة" in r3.get("msg", ""), r3)
    r4 = m.wallet_op({"op": "add", "name": "W-O2", "api": "OKX2", "sec": "S", "pass": "", "exchange": "okx"})
    ok("③ OKX still needs the passphrase", not r4.get("ok"), r4)
    ws = {w["name"]: w for w in m.app_cfg()["wallets"]}
    ok("③ saved with its exchange · the old wallet (no field) is OKX", ws["W-TX"].get("exchange") == "testex" and m.ex_id_of_wallet(ws["W-OKX"]) == "okx", ws)
    ok("③ a bot deployed on a wallet inherits its exchange (`wallet_keys`)", m.wallet_keys("W-TX").get("exchange") == "testex"
       and m.wallet_keys("W-OKX").get("exchange") == "okx", m.wallet_keys("W-TX"))
    sp = m.settings_payload()
    ok("③ the page's settings show each wallet's exchange", {w["name"]: w.get("ex") for w in sp["wallets"]} == {"W-OKX": "okx", "W-TX": "testex"}, sp["wallets"])

    # ② التوجيه بالمفتاح
    OKXC.clear(); TXC.clear()
    m._okx_get("/api/v5/account/balance", "TX-KEY", "S2", "")
    m._okx_get("/api/v5/account/balance", "OKX-KEY", "S1", "P1")
    m._okx_post("/api/v5/trade/order", {"x": 1}, "TX-KEY", "S2", "")
    m._okx_get("/api/v5/account/balance", "NEVER-SEEN", "s", "p")
    ok("② each signed request goes to the exchange of its key (test exchange ⇐ its key · OKX ⇐ OKX keys and unknown keys)",
       TXC == [("get", "/api/v5/account/balance", "TX-KEY"), ("post", "/api/v5/trade/order", "TX-KEY")]
       and OKXC == [("get", "/api/v5/account/balance", "OKX-KEY"), ("get", "/api/v5/account/balance", "NEVER-SEEN")], (TXC, OKXC))
    OKXC.clear(); TXC.clear()
    m.balances_once()
    ok("② the wallets' balance round asks each wallet's own exchange", any(c[2] == "TX-KEY" for c in TXC) and any(c[2] == "OKX-KEY" for c in OKXC), (TXC, OKXC))
    unsup = m.ExchangeAdapter().get("/api/v5/account/balance", "k", "s", "p")
    ok("② an exchange that cannot do something answers so (OKX-shaped refusal, never a crash)", unsup.get("code") == "ex-unsupported", unsup)

    # ④ التشغيل
    def mkbot(name, ex, keys):
        d = os.path.join(R, name)
        os.makedirs(d, exist_ok=True)
        cfg = {"symbol": "XRP-USDT", "bot_type": "rec_buy", "amount": 10, "every": 1, "unit": "d", "api_key": keys, "secret_key": "s", "passphrase": "",
               "exchange": ex}
        json.dump(cfg, open(os.path.join(d, "config_XRP-USDT.json"), "w"))
        open(os.path.join(d, "rec.py"), "w").write("import time\nprint('ENGINE-RAN', flush=True)\ntime.sleep(6)\n")
        return {"dir": d, "cfg_path": os.path.join(d, "config_XRP-USDT.json"), "cfg": cfg, "symbol": "XRP-USDT"}
    m.engine_for = lambda c: ("import time\nprint('ENGINE-RAN', flush=True)\ntime.sleep(6)\n", "rec.py", "1")
    b1 = mkbot("bot_tx", "testex", "TX-KEY")
    okk, msg = m._launch_do(b1)
    ok("④ a bot on an exchange without a runner does not start — the reason names the exchange", not okk and "تست إكس" in msg, msg)
    TestEx.runner = {"file": "holy_ex.py", "src": "import sys, runpy\nprint('RUNNER', sys.argv[1:], flush=True)\nsys.argv = sys.argv[1:]\nrunpy.run_path(sys.argv[0], run_name='__main__')\n"}
    okk, msg = m._launch_do(b1)
    time.sleep(1.0)
    log = open(os.path.join(b1["dir"], "log_main.txt"), encoding="utf-8", errors="ignore").read()
    ok("④ with a runner it starts THROUGH it (the runner file written · the same engine file behind it)", okk and os.path.exists(os.path.join(b1["dir"], "holy_ex.py"))
       and "RUNNER ['rec.py', 'rec.py']" in log and "ENGINE-RAN" in log, (okk, msg, log[-300:]))
    b2 = mkbot("bot_okx", "okx", "OKX-KEY")
    okk2, msg2 = m._launch_do(b2)
    time.sleep(1.0)
    log2 = open(os.path.join(b2["dir"], "log_main.txt"), encoding="utf-8", errors="ignore").read()
    ok("④ an OKX bot starts as before (no runner in between)", okk2 and "ENGINE-RAN" in log2 and "RUNNER" not in log2
       and not os.path.exists(os.path.join(b2["dir"], "holy_ex.py")), (okk2, msg2, log2[-200:]))
    for b in (b1, b2):
        try:
            m.PROCS[b["dir"]].kill()
        except Exception:
            pass
    shutil.rmtree(b1["dir"], ignore_errors=True); shutil.rmtree(b2["dir"], ignore_errors=True)

    # ⑤ Earn يتبع منصة المحفظة
    m.WEARN.clear(); TXC.clear()
    E0 = m._wallet_earn(next(w for w in m.app_cfg()["wallets"] if w["name"] == "W-TX"), force=True)
    ok("⑤ a wallet whose exchange cannot read Earn: says so · not one request sent", E0.get("unsupported") and E0.get("ex") == "testex" and not TXC, (E0, TXC))
    v0 = m.earn_view()
    ok("⑤ the Earn card lists it as «not available on تست إكس yet»", any(u["w"] == "W-TX" and u["ex_name"] == "تست إكس" for u in v0.get("unsup") or []), v0.get("unsup"))
    ok("⑤ the auto-park leaves it out (its exchange cannot move Earn) and says so",
       all(w["ex"] == "okx" for w in m._pk_wallets().values()) and any(u["w"] == "W-TX" for u in (m.park_view().get("unsup") or [])), m._pk_wallets())
    # المنصة الثانية تقرأ Earn الآن
    TestEx.features = {"trade": True, "passphrase": False, "earn_read": True, "earn_move": True}
    TX_EARN = {"/api/v5/finance/savings/balance": {"code": "0", "data": [{"ccy": "XRP", "amt": "300", "earnings": "9", "rate": "0.01"}]},
               "/api/v5/finance/staking-defi/orders-active": {"code": "0", "data": []},
               "/api/v5/asset/balances": {"code": "0", "data": []},
               "/api/v5/account/balance": {"code": "0", "data": [{"totalEq": "100", "details": [{"ccy": "XRP", "availBal": "50", "cashBal": "50", "eq": "50", "eqUsd": "100"}]}]}}
    TestEx.get = lambda self, path, key, sec, pas: TXC.append(("get", path, key)) or TX_EARN.get(path.split("?")[0], {"code": "0", "data": []})
    PUBS = []
    TestEx.pub = lambda self, path: PUBS.append(("tx", path)) or ({"code": "0", "data": [{"lendingRate": "0.07"}]} if "lending-rate" in path else
                                                                    {"code": "0", "data": [{"minSz": "2", "lotSz": "0.01"}]} if "instruments" in path else None)
    OKX_EARN = {"/api/v5/finance/savings/balance": {"code": "0", "data": [{"ccy": "XRP", "amt": "1000", "earnings": "12", "rate": "0.01"}]},
                "/api/v5/account/balance": {"code": "0", "data": [{"totalEq": "100", "details": [{"ccy": "XRP", "availBal": "50", "cashBal": "50", "eq": "50", "eqUsd": "100"}]}]}}
    m._okx_get_raw = lambda path, *k: OKXC.append(("get", path, k[0])) or OKX_EARN.get(path.split("?")[0], {"code": "0", "data": []})
    m._okx_pub = lambda path: PUBS.append(("okx", path)) or ({"code": "0", "data": [{"lendingRate": "0.03"}]} if "lending-rate" in path else
                                                              {"code": "0", "data": [{"minSz": "1", "lotSz": "0.000001"}]} if "instruments" in path else None)
    m._acc_price = lambda s: 2.0 if s.startswith("XRP") else 0
    m.WEARN.clear(); m._EB["d"] = None; m._EX_SPEC.clear()
    m.WEARN_FORCE["v"] = True
    m.balances_once()
    m.WEARN_FORCE["v"] = True
    m.balances_once()
    v = m.earn_view()
    rows = {(c["ex"], c["ccy"]): c for c in v["coins"]}
    ok("⑤ the same coin on two exchanges = two rows, each with its exchange (OKX 1000 · تست إكس 300)",
       rows.get(("okx", "XRP"), {}).get("flex") == 1000 and rows.get(("testex", "XRP"), {}).get("flex") == 300 and v.get("exs") == ["okx", "testex"], list(rows))
    ok("⑤ each row's real rate comes from its own exchange (OKX 3% · تست إكس 7%) — each exchange asked for its own coins",
       rows[("okx", "XRP")]["apr"] == 3.0 and rows[("testex", "XRP")]["apr"] == 7.0 and any(p[0] == "tx" and "lending-rate" in p[1] for p in PUBS), (rows[("okx", "XRP")]["apr"], rows[("testex", "XRP")]["apr"]))
    ok("⑤ the crumbs' minimum comes from that exchange (تست إكس minSz 2)", rows[("testex", "XRP")]["min_sz"] == 2 and rows[("okx", "XRP")]["min_sz"] == 1,
       (rows[("testex", "XRP")]["min_sz"], rows[("okx", "XRP")]["min_sz"]))
    r = m.earn_do({"act": "crumb_reset", "ccy": "XRP", "ex": "testex"})
    v2 = {(c["ex"], c["ccy"]): c for c in m.earn_view()["coins"]}
    ok("⑤ 🧹 on the تست إكس row resets that exchange only", r["ok"] and v2[("testex", "XRP")]["crumb"] == 0 and v2[("okx", "XRP")]["crumb"] == 12, (v2[("testex", "XRP")]["crumb"], v2[("okx", "XRP")]["crumb"]))
    SENT = []
    m._earn_notify = lambda sym, t: SENT.append(t)
    m.earn_do({"act": "cfg", "apr_min": 5})
    m._earn_apr_check()
    ok("⑤ the high-rate notice names the exchange when there are several (تست إكس 7% ≥ 5% · OKX 3% not)",
       len(SENT) == 1 and "على تست إكس" in SENT[0] and "7.00%" in SENT[0], SENT)
    # الركن: حاجة المحفظة من بوتات منصتها فقط
    def gridbot(name, key, ex):
        d = os.path.join(R, name)
        os.makedirs(d, exist_ok=True)
        cfg = {"symbol": "XRP-USDT", "bot_type": "grid", "usd_value": 10, "grid_percentage": 0.01, "api_key": key, "secret_key": "s",
               "passphrase": "p", "exchange": ex}
        json.dump(cfg, open(os.path.join(d, "config_XRP-USDT.json"), "w"))
        json.dump({"current_price": 2.0}, open(os.path.join(d, "grid_state_XRP-USDT.json"), "w"))
    gridbot("g_okx", "OKX-KEY", "okx")
    gridbot("g_tx", "TX-KEY", "testex")
    m.PX["XRP-USDT"] = 2.0
    PW = m._pk_wallets()
    wo = next(k for k, w in PW.items() if w["ex"] == "okx")
    wt = next(k for k, w in PW.items() if w["ex"] == "testex")
    no, wo_who = m._pk_needs(wo, "okx")
    nt, wt_who = m._pk_needs(wt, "testex")
    ok("⑤ 🅿️ both wallets park now · each wallet's need counts only the bot on ITS exchange (the other never holds money back there)",
       wo_who.get("USDT") == ["g_okx"] and wt_who.get("USDT") == ["g_tx"] and abs(no["USDT"] - nt["USDT"]) < 1e-9, (wo_who, wt_who))
    pv = m.park_view()
    ok("⑤ 🅿️ the auto-park rows carry their exchange", {x["ex"] for x in pv["rows"]} == {"okx", "testex"} and not pv["unsup"], {x["ex"] for x in pv["rows"]})

    # ⑦ 🏦 v3.36.84 — Earn خانات (المالك: «earn خليه خانات وندخل عليها حسب المنصه او رقم api اذا نفس المنصه»)
    T = {t["w"]: t for t in m.earn_view()["wallets"]}
    ok("⑦ Earn tiles: one per wallet with its exchange · no key digits (each wallet on its own exchange) · what is in Earn there (OKX $2000 · تست إكس $600)",
       set(T) == {"W-OKX", "W-TX"} and T["W-OKX"]["ex"] == "okx" and T["W-TX"]["ex"] == "testex" and not T["W-OKX"]["key"] and not T["W-TX"]["key"]
       and abs(T["W-OKX"]["usd"] - 2000) < 0.01 and abs(T["W-TX"]["usd"] - 600) < 0.01 and T["W-OKX"]["read"] and T["W-TX"]["read"] and T["W-OKX"]["n"] == 1, T)
    c = m.app_cfg()
    c["wallets"].append({"name": "W-OKX2", "api": "OKX2-KEY", "sec": "S3", "pass": "P3"})
    m.save_app_cfg(c); m._ex_keymap_reset()
    m.WEARN_FORCE["v"] = True
    m.balances_once()
    T2 = {t["w"]: t for t in m.earn_view()["wallets"]}
    ok("⑦ two wallets on one exchange: each OKX tile shows its key's first digits (as the settings show them) · the other exchange's tile none",
       list(T2) == ["W-OKX", "W-TX", "W-OKX2"] and T2["W-OKX"]["key"] == "OKX-KE…" and T2["W-OKX2"]["key"] == "OKX2-K…" and not T2["W-TX"]["key"],
       {k: t["key"] for k, t in T2.items()})
    V1 = m.earn_view(None, "W-OKX2")
    ok("⑦ a wallet's page: only its own coins (not the other OKX wallet's, not تست إكس's) · its exchange and key · its own park rows · no tiles",
       V1["ok"] and [(x["ex"], x["ccy"], x["flex"]) for x in V1["coins"]] == [("okx", "XRP", 1000)] and V1["n_wallets"] == 1
       and V1["wallet"] == {"w": "W-OKX2", "ex": "okx", "ex_name": "OKX", "key": "OKX2-K…", "move": True}
       and (V1["park"] or {}).get("rows") and all(x["w"] == "W-OKX2" for x in V1["park"]["rows"]) and V1["wallets"] == [], (V1["coins"], V1["wallet"]))
    ok("⑦ an unknown wallet's page ⇒ refused", m.earn_view(None, "nope").get("ok") is False, "")
    for nm, a0, a1 in (("W-OKX", 1.0, 1.5), ("W-OKX2", 2.0, 2.25)):
        m._eb_tick(nm, {"flex": [{"ccy": "XRP", "earn": a0, "px": 2.0}]})
        m._eb_tick(nm, {"flex": [{"ccy": "XRP", "earn": a1, "px": 2.0}]})
    T3 = {t["w"]: t for t in m.earn_view()["wallets"]}
    S1, S2, SA = m.earn_view(None, "W-OKX")["sums"], m.earn_view(None, "W-OKX2")["sums"], m.earn_view()["sums"]
    ok("⑦ each wallet's profit today is its own (W-OKX +$1 · W-OKX2 +$0.5) — on its tile and its page · all wallets = $1.5",
       abs(T3["W-OKX"]["today"] - 1.0) < 1e-9 and abs(T3["W-OKX2"]["today"] - 0.5) < 1e-9 and abs(S1["today"] - 1.0) < 1e-9 and abs(S2["today"] - 0.5) < 1e-9
       and abs(SA["today"] - 1.5) < 1e-9, ({k: t["today"] for k, t in T3.items()}, S1["today"], S2["today"], SA["today"]))
    r = m.earn_do({"act": "crumb_reset", "ccy": "XRP", "ex": "okx", "w": "W-OKX2"})
    c2 = m.earn_view(None, "W-OKX2")["coins"][0]["crumb"]
    c1 = m.earn_view(None, "W-OKX")["coins"][0]["crumb"]
    ok("⑦ 🧹 from a wallet's page resets that wallet only (the other OKX wallet keeps its 12)", r["ok"] and c2 == 0 and c1 == 12, (r, c1, c2))
    c = m.app_cfg(); c["wallets"] = [w for w in c["wallets"] if w.get("name") != "W-OKX2"]; m.save_app_cfg(c); m._ex_keymap_reset()

    # ⑥ ما كان يفترض OKX
    ok("⑥ the keys are complete per exchange: two keys on the test exchange · three on OKX",
       m.ex_keys_ok("TX-KEY", "S2", "") and not m.ex_keys_ok("OKX-KEY", "S1", "") and m.ex_keys_ok("OKX-KEY", "S1", "P1"), "")
    TestEx.get = lambda self, path, key, sec, pas: {"code": "50113", "msg": "Invalid sign", "data": []}
    rr = m._okx_get("/api/v5/account/balance", "TX-KEY", "S2", "")
    ok("⑥ a refusal from the test exchange is named after it (not «OKX»)", m.okx_errmsg(rr).startswith("🔑") and "تست إكس 50113" in m.okx_errmsg(rr)
       and m.okx_errmsg({"code": "50113", "msg": "x"}).find("OKX 50113") >= 0, (m.okx_errmsg(rr), m.okx_errmsg({"code": "50113", "msg": "x"})))
    ok("⑥ the 🪙 accumulator sizes with its own exchange's minimum and step (تست إكس: min 2 · step 0.01 · OKX: min 1)",
       m._acc_spec("XRP-USDT", "testex") == {"lotSz": 0.01, "minSz": 2.0} and m._acc_fmt_qty("XRP-USDT", 3.456, "testex") == 3.45
       and m._acc_spec("XRP-USDT")["minSz"] == 1.0, (m._acc_spec("XRP-USDT", "testex"), m._acc_fmt_qty("XRP-USDT", 3.456, "testex")))
    GW = {"wid": m._gd_wid("TX-KEY"), "keys": ("TX-KEY", "S2", ""), "bots": [], "acc": False}
    asked = []
    m._gd_pages = lambda *a, **k: asked.append(a[0]) or ([], True)
    TestEx.get = lambda self, path, key, sec, pas: {"code": "0", "data": [{"details": []}]}
    sn = m._gd_gather(GW, {"wallets": {GW["wid"]: {"cursor": 5}}}, time.time())
    ok("⑥ 🛡️ the guard asks the test exchange for no fills or account moves (it gives none; its open orders still read) — it says «balances only»",
       not any("trade/fills" in x or "account/bills" in x for x in asked) and any("تست إكس" in e and "الأرصدة فقط" in e for e in sn.get("err") or []), (asked, sn.get("err")))
    GO = {"wid": m._gd_wid("OKX-KEY"), "keys": ("OKX-KEY", "S1", "P1"), "bots": [], "acc": False}
    m._gd_gather(GO, {"wallets": {GO["wid"]: {"cursor": 5}}}, time.time())
    ok("⑥ 🛡️ on OKX the guard still reads the fills and the account moves", any("trade/fills" in x for x in asked) and any("account/bills" in x for x in asked), asked)
finally:
    os.chdir(H)
    shutil.rmtree(R, ignore_errors=True)

n_ok = sum(res)
print(f"{'✅' if n_ok == len(res) else '❌'} t_exch_layer: {n_ok}/{len(res)}")
sys.exit(0 if n_ok == len(res) else 1)
