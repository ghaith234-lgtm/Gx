# 🏦🗺️ v3.36.85 — Earn as a bot (the owner 29-11: «الearn ادمجه مع الخريطه وارباحه تنحسب تداول عملات كل عملة بعملتها نهاية اليوم ينضاف
#   وينحسب كانه بوت»). A closed folder, fake keys, OKX answers stubbed, no network, no order:
#   ① each wallet's Earn profit is kept per coin (the growth of the accumulated earnings, read twice)
#   ② 🪙 coin trading: a finished day's Earn profit is added once, per wallet and per coin, in its own coin («XRP · 🏦 Earn · 👛 W1») ·
#      today's is not (it is added when the day ends) · never twice · an older day without the per-wallet split goes to the one Earn
#      wallet · with two wallets it goes to «🏦 Earn» alone · «a fresh start of the books» is respected
#   ③ 🗺️ the map: the wallet has a «🏦 Earn» node (today per coin · in dollars · what was added · what is in Earn now) · a wallet with
#      Earn and no bot still has its lane
#   python3 devtests/t_earn_map.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


ANS = {"/api/v5/account/balance": {"code": "0", "data": [{"totalEq": "700", "details": [{"ccy": "USDT", "availBal": "500", "cashBal": "500", "eq": "500", "eqUsd": "500"}]}]},
       "/api/v5/finance/savings/balance": {"code": "0", "data": [{"ccy": "XRP", "amt": "1000", "earnings": "12.5", "rate": "0.01"},
                                                                 {"ccy": "USDT", "amt": "300", "earnings": "1.5", "rate": "0.01"}]}}


def load(R, tag, wallets):
    json.dump({"wallets": wallets}, open(os.path.join(R, "monitor_config.json"), "w"))
    ld = importlib.machinery.SourceFileLoader(tag, os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader(tag, ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    m.tg_send = lambda *a, **k: True
    m._okx_pub = lambda p: None
    m._okx_get = lambda path, *a, **k: json.loads(json.dumps(ANS.get(path.split("?")[0], {"code": "0", "data": []})))
    m._okx_post = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no orders"))
    m._acc_price = lambda s: {"XRP-USDT": 2.0}.get(s, 0)
    m.WEARN_FORCE["v"] = True
    m.balances_once()
    return m


R = tempfile.mkdtemp(prefix="t_earn_map_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    os.chdir(R)
    W1 = {"name": "W1", "api": "FAKE-KEY", "sec": "S", "pass": "P"}
    m = load(R, "hd_em", [W1])
    day = m._earn_day
    now = time.time()
    td, yd, d2 = day(now), day(now - 86400), day(now - 2 * 86400)
    # ① الربح لكل محفظة ولكل عملة
    m._eb_tick("W1", {"flex": [{"ccy": "XRP", "earn": 10.0, "px": 2.0}]}, now=now - 86400)
    m._eb_tick("W1", {"flex": [{"ccy": "XRP", "earn": 10.6, "px": 2.0}]}, now=now - 86400 + 60)
    B = m._eb_load()
    ok("① each wallet's Earn profit is kept per coin (10 ⇒ 10.6 XRP = +0.6 XRP for W1 yesterday)",
       abs(B["days"][yd]["wc"]["W1"]["XRP"] - 0.6) < 1e-9 and abs(B["days"][yd]["w"]["W1"] - 1.2) < 1e-9, B["days"].get(yd))
    B["days"][d2] = {"usd": 0.2, "c": {"USDT": 0.2}}                               # يوم قبل هذه النسخة (بلا تقسيم المحافظ)
    B["days"][td] = {"usd": 0.42, "c": {"XRP": 0.21}, "w": {"W1": 0.42}, "wc": {"W1": {"XRP": 0.21}}}
    m._eb_save()
    # ② تداول العملات
    m.coin_trade_tick()
    T = json.load(open(m.COINTR_FILE))
    ok("② yesterday's Earn added to coin trading in its own coin: «earn|W1|XRP» +0.6 XRP · today's not yet (it is added when the day ends)",
       abs(T["daily"][yd]["earn|W1|XRP"]["q"] - 0.6) < 1e-9 and not any(k.startswith("earn|") for k in (T["daily"].get(td) or {})), T["daily"])
    ok("② an older day without the per-wallet split goes to the one Earn wallet (+0.2 USDT for W1)", abs(T["daily"][d2]["earn|W1|USDT"]["q"] - 0.2) < 1e-9, T["daily"].get(d2))
    m.coin_trade_tick(); m.coin_trade_tick()
    T2 = json.load(open(m.COINTR_FILE))
    ok("② never twice (three ticks: still +0.6 XRP · +0.2 USDT)", T2["daily"][yd] == T["daily"][yd] and T2["daily"][d2] == T["daily"][d2], (T2["daily"].get(yd), T2["daily"].get(d2)))
    P = m.coin_trade_period("0000-00-00", "9999-99-99")
    rows = {b["k"]: b for b in P["bots"]}
    ok("② the coin trading window lists it like a bot: «XRP · 🏦 Earn · 👛 W1» (alive · its days) · the totals per coin include it",
       rows["earn|W1|XRP"]["name"] == "XRP · 🏦 Earn · 👛 W1" and rows["earn|W1|XRP"]["live"] and rows["earn|W1|XRP"]["tl"] == "🏦 Earn"
       and abs(P["coins"]["XRP"] - 0.6) < 1e-9 and abs(P["coins"]["USDT"] - 0.2) < 1e-9, (rows.get("earn|W1|XRP"), P["coins"]))
    # يوم ينتهي ⇒ يُضاف
    m.datetime = type("DT", (), {"now": staticmethod(lambda: m.__dict__["_REAL_DT"].fromtimestamp(now + 86400)),
                                 "fromtimestamp": staticmethod(lambda t: m.__dict__["_REAL_DT"].fromtimestamp(t))})
    m.__dict__["_REAL_DT"] = __import__("datetime").datetime
    m.coin_trade_tick()
    m.datetime = m.__dict__["_REAL_DT"]
    T3 = json.load(open(m.COINTR_FILE))
    ok("② when today ends, today's Earn is added (+0.21 XRP)", abs(T3["daily"][td]["earn|W1|XRP"]["q"] - 0.21) < 1e-9, T3["daily"].get(td))
    # ③ الخريطة
    F = m.flow_view()
    w = next((x for x in F["wallets"] if (x.get("earn") or {}).get("w") == "W1"), None)
    E = (w or {}).get("earn") or {}
    ok("③ the map: W1 has a «🏦 Earn» node — today per coin (+0.21 XRP · $0.42) · added to coin trading (0.81 XRP · 0.2 USDT) · in Earn now ($2300)",
       w and E.get("today") == {"XRP": 0.21} and abs(E.get("today_usd", 0) - 0.42) < 1e-9 and abs(E["tot"].get("XRP", 0) - 0.81) < 1e-9
       and abs(E["tot"].get("USDT", 0) - 0.2) < 1e-9 and abs(E.get("usd", 0) - 2300) < 0.01 and E.get("id", "").startswith("e:"), E)
    ok("③ a wallet with Earn and no bot still has its lane on the map", w is not None and not w["bots"], w and len(w["bots"]))
    # «بداية جديدة» · محفظتان ويوم قديم
    R2 = tempfile.mkdtemp(prefix="t_earn_map2_")
    shutil.copy(DASH, os.path.join(R2, "Holy_Dashboard.pyw"))
    os.chdir(R2)
    m2 = load(R2, "hd_em2", [W1, {"name": "W2", "api": "FAKE-KEY2", "sec": "S", "pass": "P"}])
    B2 = m2._eb_load()
    B2["days"][d2] = {"usd": 0.2, "c": {"USDT": 0.2}}
    B2["days"][yd] = {"usd": 1.2, "c": {"XRP": 0.6}, "w": {"W1": 1.2}, "wc": {"W1": {"XRP": 0.6}}}
    m2._eb_save()
    m2._books_since = lambda: yd
    m2.coin_trade_tick()
    Tb = json.load(open(m2.COINTR_FILE))
    ok("② with two wallets an older day goes to «🏦 Earn» alone — and «a fresh start of the books» (from yesterday) skips it · yesterday added",
       "earn|W1|XRP" in (Tb["daily"].get(yd) or {}) and not (Tb["daily"].get(d2) or {}) and d2 in Tb.get("earn_days", []), Tb["daily"])
    m2._books_since = lambda: ""
    Tb["earn_days"] = [yd]
    json.dump(Tb, open(m2.COINTR_FILE, "w"))
    m2.coin_trade_tick()
    Tc = json.load(open(m2.COINTR_FILE))
    P2 = m2.coin_trade_period("0000-00-00", "9999-99-99")
    nm = {b["k"]: b["name"] for b in P2["bots"]}
    ok("② … and without the fresh start, the older day of two wallets is «USDT · 🏦 Earn» (no wallet named)", nm.get("earn||USDT") == "USDT · 🏦 Earn", nm)
finally:
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
    try:
        shutil.rmtree(R2, ignore_errors=True)
    except Exception:
        pass
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_earn_map: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
