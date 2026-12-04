# 🔀💵 شبكة عملتين — «الربح يذهب إلى: الدولار» on the dashboard side (p188 · v3.36.93): python3 devtests/pair/t_dash_usd.py [Holy_Dashboard.pyw] [-q]
#   A throw-away root (fake keys · no network · nothing launched): a pair bot whose profit goes to the dollar (SOL-XRP), a pair bot whose
#   profit stays in XRP (XLM-XRP) and a ♾️ bot. The engine's own state (swaps with «usd» · profit_usd · daily_usd) is written by hand:
#   · 📒 the dollar ledger books every dollar sale ONCE on its own day (a second pass books nothing) · a new sale is added · sales older
#     than the bot's history are booked today from the engine's total · the XRP bot is still never booked · the ♾️ bot still is
#   · 🧹 «بداية جديدة للحسابات» does not book the old days again
#   · 🪙 the coin ledger counts only the sales with a coin difference (the rounding / a sale below its cost) — not the dollar ones
#   · 💳 the card's data: the dollar profit · today · per day · the wallet counted in XRP includes the dollar profit
#   · 🧾 «سجل اليوم»: every dollar sale a line in the dollar section · the line sum = the bot's number · the self-check and the link audit: no ❌
#   · 🏷️ a deleted bot's name in the reports · 🗄️ the archive keeps its dollar profit · 📈 the all-time totals · 📄 the export report
#   · 📲 the notice of a sale in USDT · a sale below its cost is not called «ربح» · the total in USDT
#   · 🚀 the deploy accepts «usd» (the real and the demo) · its notice · anything else ⇒ «main»
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time, urllib.request
from datetime import datetime

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "..", "Holy_Dashboard.pyw")))
RES = []


def ok(name, cond, det=""):
    RES.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1200]}"), flush=True)


def _no_net(*a, **k):
    raise OSError("devtests: no network")


import requests
requests.get = requests.post = requests.request = _no_net
requests.Session.request = lambda self, *a, **k: _no_net()
urllib.request.urlopen = _no_net
R = tempfile.mkdtemp(prefix="t_pairusd_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
json.dump({"port": 8097}, open(os.path.join(R, "dashboard_config.json"), "w"))
json.dump({"wallets": [{"name": "main", "api": "devtests-a", "sec": "devtests-s", "pass": "devtests-p"}]}, open(os.path.join(R, "monitor_config.json"), "w"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_pairusd", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_pairusd", ld))
a0 = sys.argv
sys.argv = ["x"]
ld.exec_module(m)
sys.argv = a0
m.tg_send = lambda *a, **k: True
m.launch = lambda b, *a, **k: (True, "test")
m._okx_get = lambda *a, **k: None
m._okx_pub = lambda p: None
KEYS = {"api_key": "devtests-a", "secret_key": "devtests-s", "passphrase": "devtests-p"}
day_of = lambda t: datetime.fromtimestamp(t).strftime("%Y-%m-%d")
now = time.time()
today = day_of(now)

# ── the folders: SOL-XRP (profit to the dollar) · XLM-XRP (profit in XRP) · ♾️ XRP-USDT
def mk_pair(name, sym, pt, swaps, extra):
    d = os.path.join(R, name)
    os.makedirs(d)
    o, mn = sym.split("-")
    json.dump(dict(KEYS, symbol=sym, bot_type="grid_pair", bridge="USDT", main_value=20.0, grid_percentage=0.02, down_levels=3, up_levels=2,
                   profit_to=pt, forced_base_ratio=75.0, fee_rate=0.001, is_demo=False), open(os.path.join(d, f"config_{sym}.json"), "w"))
    st = {"pair": {"other": o, "main": mn, "bridge": "USDT", "r0": 75.0, "g": 0.02, "mv": 20.0, "dn": 3, "up": 2, "fee": 0.001, "cap": 0.002, "capb": 0.0005,
                   "pt": pt, "born": now - 2 * 86400}, "slots": {}, "main_book": 60.0, "main_start": 60.0, "other_start": 0.5, "other_book": 0.5,
          "usd_dust": 0.01, "usd_booked": 0.01, "swaps": swaps, "ratio": 75.4, "px_main": 2.0, "px_other": 150.8, "current_price": 150.8, "op": None}
    sells = [s for s in swaps if s["kind"] == "sell"]
    st["total_profit"] = round(sum(s["profit"] for s in sells), 12)
    st["daily"] = {}
    for s in sells:
        st["daily"][day_of(s["t"])] = round(st["daily"].get(day_of(s["t"]), 0.0) + s["profit"], 12)
    st.update(extra)
    json.dump(st, open(os.path.join(d, f"grid_state_{sym}.json"), "w"))
    return d, st


def usd_book(st):
    """profit_usd · daily_usd from the swaps (what the engine writes)"""
    du = {}
    for s in st["swaps"]:
        if s["kind"] == "sell" and s.get("usd"):
            du[day_of(s["t"])] = round(du.get(day_of(s["t"]), 0.0) + s["usd"], 10)
    st["daily_usd"] = du
    st["profit_usd"] = round(sum(du.values()), 10)


SW = [{"t": now - 86400 - 90, "kind": "buy", "j": -1, "sold": 20.0, "got": 0.27, "profit": 0.0},
      {"t": now - 86400 - 30, "kind": "sell", "j": -1, "sold": 0.27, "got": 20.0, "profit": 0.0, "usd": 0.62},
      {"t": now - 3000, "kind": "sell", "j": 0, "sold": 0.266, "got": 19.999991, "profit": -9e-06, "usd": 0.58},
      {"t": now - 600, "kind": "sell", "j": -2, "sold": 0.28, "got": 20.0, "profit": 0.0, "usd": 0.6},
      {"t": now - 300, "kind": "sell", "j": 1, "sold": 0.26, "got": 19.99, "profit": -0.01}]      # a sale below its cost: no dollar profit
pd_u, st_u = mk_pair("pair_sol_usd1", "SOL-XRP", "usd", SW, {})
usd_book(st_u)
sp_u = os.path.join(pd_u, "grid_state_SOL-XRP.json")
json.dump(st_u, open(sp_u, "w"))
pd_m, st_m = mk_pair("pair_xlm_main1", "XLM-XRP", "main", [{"t": now - 1200, "kind": "sell", "j": 0, "sold": 50.0, "got": 20.3, "profit": 0.3}], {})
gd = os.path.join(R, "grid_xrp_test1")
os.makedirs(gd)
json.dump(dict(KEYS, symbol="XRP-USDT", bot_type="grid", grid_percentage=0.01, usd_value=10, min_price=1, is_demo=False),
          open(os.path.join(gd, "config_XRP-USDT.json"), "w"))
json.dump({"total_profit": 1.5}, open(os.path.join(gd, "grid_state_XRP-USDT.json"), "w"))
B = m.bot_dirs()
bu = next(b for b in B.values() if b["symbol"] == "SOL-XRP")
bm = next(b for b in B.values() if b["symbol"] == "XLM-XRP")
bg = next(b for b in B.values() if b["symbol"] == "XRP-USDT")
ku, km, kg = (os.path.relpath(b["dir"], m.ROOT) for b in (bu, bm, bg))
want_days = dict(st_u["daily_usd"])


def led_now():
    return m.load_json(m.LEDGER) or {}


# ── 📒 the dollar ledger
m.ledger_tick()
L1 = led_now()
E = L1.get(ku) or {}
ok("📒 the dollar-profit pair bot is in the dollar ledger (a DCA-like line: every sale by its id · its type «grid_pair» · its wallet)",
   E.get("dca") is True and E.get("type") == "grid_pair" and E.get("w") == m._gd_wid("devtests-a") and len(E.get("dca_seen") or []) == 3, E)
ok("📒 … every dollar sale on its own day (to the last decimal) — the sale below its cost books no dollar",
   all(abs(float((E.get("daily") or {}).get(d) or 0) - v) < 1e-9 for d, v in want_days.items()) and set(E.get("daily") or {}) == set(want_days),
   (E.get("daily"), want_days))
tc = {}
for s in SW:
    if s["kind"] == "sell" and s.get("usd"):
        tc[day_of(s["t"])] = tc.get(day_of(s["t"]), 0) + 1
ok("📒 … the number of sales per day = the dollar sales", (E.get("trades_daily") or {}) == tc, (E.get("trades_daily"), tc))
ok("📒 the XRP-profit pair bot: still never in the dollar ledger · the ♾️ bot still is", km not in L1 and kg in L1, list(L1))
m.ledger_tick()
L2 = led_now()
ok("📒 a second pass books nothing (once per sale)", json.dumps(L2.get(ku), sort_keys=True) == json.dumps(L1.get(ku), sort_keys=True), L2.get(ku))
# a new sale
st_u["swaps"].append({"t": time.time() - 5, "kind": "sell", "j": 2, "sold": 0.25, "got": 20.0, "profit": 0.0, "usd": 0.55})
usd_book(st_u)
json.dump(st_u, open(sp_u, "w"))
m.ledger_tick()
m.ledger_tick()
E3 = led_now().get(ku) or {}
ok("📒 a new sale: +0.55 today, once · one more sale today",
   abs(float(E3["daily"].get(today) or 0) - float(L1[ku]["daily"].get(today) or 0) - 0.55) < 1e-9
   and E3["trades_daily"].get(today) == (L1[ku]["trades_daily"].get(today) or 0) + 1 and abs(float(E3.get("pair_usd") or 0) - st_u["profit_usd"]) < 1e-9, E3)
# sales older than the bot's own history (the dashboard was off while more than 300 swaps went by)
st_u["profit_usd"] = round(st_u["profit_usd"] + 0.4, 10)
json.dump(st_u, open(sp_u, "w"))
m.ledger_tick()
m.ledger_tick()
E4 = led_now().get(ku) or {}
ok("📒 sales older than the bot's history (the engine's total is 0.40 above what the swaps show): booked today, once — no sale counted for them",
   abs(float(E4["daily"].get(today) or 0) - float(E3["daily"].get(today) or 0) - 0.4) < 1e-9 and E4["trades_daily"] == E3["trades_daily"]
   and abs(float(E4.get("pair_usd") or 0) - st_u["profit_usd"]) < 1e-9 and abs(float((E4.get("pair_gap") or {}).get(today) or 0) - 0.4) < 1e-9, E4)
tot_led = sum(float(v or 0) for v in (E4.get("daily") or {}).values())
ok("📒 the ledger's total = the engine's dollar profit (nothing lost, nothing twice)", abs(tot_led - st_u["profit_usd"]) < 1e-6, (tot_led, st_u["profit_usd"]))

# ── 🪙 the coin ledger: only the sales with a coin difference
ev_c = m._pair_coin_events(st_u)
ok("🪙 the coin events of the dollar bot: the two sales with an XRP difference (−0.000009 rounding · −0.01 below its cost) — not the three dollar ones",
   len(ev_c) == 2 and abs(sum(q for _, q, _, _ in ev_c) - (-0.010009)) < 1e-12, ev_c)
m.coin_ledger_tick()
cl = m.load_json(m.COIN_LEDGER) or {}
ok("🪙 the coin ledger in XRP: −0.010009 (dollar bot) + 0.3 (XRP bot)", abs(float((cl.get("total_pair") or {}).get("XRP") or 0) - (0.3 - 0.010009)) < 1e-9,
   cl.get("total_pair"))

# ── 💳 the card's data
P = (m.bot_snapshot(bu).get("pair") or {})
age = (time.time() - st_u["pair"]["born"]) / 86400
w_now = 60.0 + 0.5 * 75.4 + 0.01 / 2.0 + st_u["profit_usd"] / 2.0
ok("💳 the card: profit to «usd» · the dollar profit · today's · per day",
   P.get("pt") == "usd" and abs(P.get("usd_profit", 0) - st_u["profit_usd"]) < 1e-9 and abs(P.get("today_usd", 0) - st_u["daily_usd"].get(today, 0)) < 1e-9
   and abs((P.get("per_day_usd") or 0) - st_u["profit_usd"] / age) < 1e-6, {k: P.get(k) for k in ("pt", "usd_profit", "today_usd", "per_day_usd")})
ok("💳 the wallet counted in XRP includes the dollar profit (it left the books as free USDT)", abs(P.get("wallet_main", 0) - w_now) < 1e-6,
   (P.get("wallet_main"), w_now))
Pm = (m.bot_snapshot(bm).get("pair") or {})
ok("💳 the XRP bot's card: no dollar profit", Pm.get("pt") == "main" and Pm.get("usd_profit") == 0 and Pm.get("today_usd") == 0, Pm)
cla = m._gd_free_claims(bu, st_u)
ok("💳 what the bot holds: the dollar booked only (its dollar profit is free for the other bots)", abs(cla.get("USDT", 0) - 0.01) < 1e-12, cla)

# ── 🧾 the day's log · the self-check · the link audit
ev = m.bot_day_events(bu, today)
want_n = round(st_u["daily_usd"].get(today, 0) + 0.4, 10)
ok("🧾 the day's events: every dollar sale of today + the line of the older sales · in USDT · their sum = the ledger's today",
   len(ev) == tc.get(today, 0) + 1 + 1 and all(e["ccy"] == "USDT" for e in ev) and abs(sum(e["n"] for e in ev) - want_n) < 1e-9
   and abs(sum(e["n"] for e in ev) - float(E4["daily"].get(today) or 0)) < 1e-6, ev)
tl = m.trade_log(today) or {}
rows = [r for r in (tl.get("rows") or []) if r.get("bot") == ku]
ok("🧾 «سجل اليوم»: the dollar bot's lines in the DOLLAR section (not the coin one)", len(rows) == len(ev)
   and not [r for r in (tl.get("coin_rows") or []) if r.get("bot") == ku], (rows, tl.get("coin_rows")))
tp_ = m.trade_period(today, today) or {}
bb = (tp_.get("by_bot") or {}).get(ku) or {}
ok("🔄 the trading profit of today counts it (= the ledger's today)", abs(float(bb.get("rel") or bb.get("n") or 0) - float(E4["daily"].get(today) or 0)) < 1e-6
   or abs(float((tp_.get("tot") or {}).get("rel") or 0) - float(E4["daily"].get(today) or 0) - float((L1.get(kg) or {}).get("daily", {}).get(today) or 0)) < 1e-6,
   (bb, tp_.get("tot")))
la = m.link_audit(force=True) or {}
chk = [c for c in (la.get("checks") or []) if c.get("lv") == "err"]
mine = [c for c in (la.get("checks") or []) if "SOL" in json.dumps(c, ensure_ascii=False)]
ok("🔗 the link audit: no ❌ with a dollar-profit pair bot in the books", not chk, chk[:6])
ok("🔗 … and it checks the dollar bot (📒 the ledger ⇄ its sales of today)", any("الدفتر" in str(c.get("sec")) and "بيعات اليوم بالدولار" in str(c.get("d")) for c in mine),
   mine[:6])

# ── 🏷️ the names · 🗄️ the archive · 📈 the all-time · 📄 the export
led = led_now()
led["pair_gone_x"] = {"symbol": "ADA-XRP", "dca": True, "type": "grid_pair", "daily": {today: 0.1}, "monthly": {}, "trades_daily": {today: 1}, "hourly": {}, "dca_seen": []}
m.save_json_atomic(m.LEDGER, led)
ok("🏷️ a deleted dollar pair bot (only in the ledger) is named «شبكة عملتين» in the reports (not «DCA شرائي»)",
   m._bot_label("pair_gone_x")[0] == m._PV_TYPE_ALL["grid_pair"] and m._key_type("pair_gone_x", {}, led, {}) == "grid_pair", m._bot_label("pair_gone_x"))
led.pop("pair_gone_x")
m.save_json_atomic(m.LEDGER, led)
av = m.alltime_view() or {}
_g = round(1.5 * m.net_factor(bg), 4)
ok("📈 the all-time cards include its dollar profit (the ♾️ bot's 1.5 × its fee factor + the dollar bot's)", abs(float(av.get("cards") or 0) - (_g + st_u["profit_usd"])) < 1e-6,
   (av, _g, st_u["profit_usd"]))
md = m.export_md(30) or ""
ok("📄 the export report: the dollar bot's profit in USDT (its XRP difference beside it)", f"{st_u['profit_usd']:.4f} USDT · -0.010009 XRP" in md,
   [ln for ln in md.splitlines() if "SOL-XRP" in ln][:3])
m._gone_archive(bu)
G = m.load_json(m.GONE) or {}
ge = next((e for e in (G.get("bots") or {}).values() if e.get("key") == ku), {})
ok("🗄️ the archive of a deleted dollar bot keeps its dollar profit and its XRP difference",
   abs(float(ge.get("rel") or 0) - st_u["profit_usd"]) < 1e-9 and abs(float((ge.get("coin") or {}).get("XRP") or 0) - (-0.010009)) < 1e-12, ge)

# ── 🧹 «بداية جديدة للحسابات»: the old days are not booked again
m.books_fresh_start()
m.ledger_tick()
E5 = led_now().get(ku) or {}
ok("🧹 a fresh start: the days before today are gone and stay gone · today stays", set(E5.get("daily") or {}) <= {today}
   and abs(float((E5.get("daily") or {}).get(today) or 0) - float(E4["daily"].get(today) or 0)) < 1e-9, E5.get("daily"))

# ── 📲 the notices
msgs = []
m.tg_send = lambda t, *a, **k: msgs.append(str(t)) or True


class _Brk(BaseException):
    pass


_sl0 = m.time.sleep


def _once():
    m.time.sleep = lambda *a, **k: (_ for _ in ()).throw(_Brk())
    try:
        m.notifier_loop()
    except _Brk:
        pass
    finally:
        m.time.sleep = _sl0


st_u["last_trade"] = {"side": "sell", "ratio": 76.9, "qty": 0.25, "main": 20.0, "profit": 0.0, "kept": 0.0, "usd": 0.55, "ts": now - 5, "n": 7}
json.dump(st_u, open(sp_u, "w"))
_once()
n0 = len([x for x in msgs if "SOL/XRP" in x])
st_u["swaps"].append({"t": time.time(), "kind": "sell", "j": 3, "sold": 0.25, "got": 19.999998, "profit": -2e-06, "usd": 0.5111})
st_u["profit_usd"] = round(st_u["profit_usd"] + 0.5111, 10)
st_u["total_profit"] = round(st_u["total_profit"] - 2e-06, 12)
st_u["last_trade"] = {"side": "sell", "ratio": 77.1, "qty": 0.25, "main": 19.999998, "profit": -2e-06, "kept": 0.0, "usd": 0.5111, "ts": time.time(), "n": 8}
json.dump(st_u, open(sp_u, "w"))
_once()
a1 = [x for x in msgs if "SOL/XRP" in x]
st_u["swaps"].append({"t": time.time(), "kind": "sell", "j": 4, "sold": 0.25, "got": 19.98, "profit": -0.02})
st_u["total_profit"] = round(st_u["total_profit"] - 0.02, 12)
st_u["last_trade"] = {"side": "sell", "ratio": 74.0, "qty": 0.25, "main": 19.98, "profit": -0.02, "kept": 0.0, "usd": 0.0, "ts": time.time(), "n": 9}
json.dump(st_u, open(sp_u, "w"))
_once()
a2 = [x for x in msgs if "SOL/XRP" in x]
ok("📲 nothing at the first look (old sales are not re-sent)", n0 == 0, msgs)
put = st_u["profit_usd"]
ok("📲 a dollar sale: «ربح محقّق» · `+0.5111` USDT (free in your wallet) · its XRP rounding beside it · the total in USDT · never «≈ $» on an XRP number",
   len(a1) == 1 and "ربح محقّق" in a1[0] and "`+0.5111` USDT" in a1[0] and "`-2e-06` XRP" in a1[0] and f"`{put:.4f}` USDT" in a1[0] and "≈" not in a1[0], a1)
ok("📲 a sale below its cost: not called «ربح» · its XRP difference · the total still in USDT",
   len(a2) == 2 and "ربح محقّق" not in a2[1] and "بفرق سالب" in a2[1] and "`-0.02` XRP" in a2[1] and f"`{put:.4f}` USDT" in a2[1], a2[1:])

# ── 🚀 the deploy
a_, e_ = m._pair_args({"main": "XRP", "other": "DOT", "step_pct": 2, "main_value": 20, "main_amount": 100, "profit_to": "usd"})
a2_, _ = m._pair_args({"main": "XRP", "other": "DOT", "step_pct": 2, "main_value": 20, "main_amount": 100, "profit_to": "dollar"})
ok("🚀 the deploy accepts «usd» · anything else ⇒ «main»", not e_ and a_["pt"] == "usd" and a2_["pt"] == "main", (a_, e_, a2_))
PXS = {"XRP-USDT": 2.0, "DOT-USDT": 4.0}
SPECS = {"XRP-USDT": {"lotSz": 0.000001, "minSz": 1.0}, "DOT-USDT": {"lotSz": 0.0001, "minSz": 0.1}}
m._acc_price = lambda s_: PXS.get(s_, 0)
m._acc_spec = lambda s_: SPECS.get(s_, {"lotSz": 1e-8, "minSz": 0.0})
BAL = {"XRP": 1000.0, "DOT": 50.0}
m._okx_get = lambda path, *a, **k: {"code": "0", "data": [{"details": [{"ccy": c, "availBal": str(BAL.get(c, 0))} for c in BAL if ("ccy=" + c) in path]}]}
m.wallet_keys = lambda name: {"api_key": "KW", "secret_key": "SW", "passphrase": "PW"} if name == "W" else None
base_ = {"wallet": "W", "main": "XRP", "other": "DOT", "step_pct": 2, "main_value": 20, "main_amount": 100, "other_amount": 5.0, "profit_to": "usd"}
PP = m.pair_plan(dict(base_))
ok("🧮 the calculator keeps the choice (the preview shows the dollar cycle profit)", PP.get("ok") and (PP.get("a") or {}).get("pt") == "usd"
   and abs(PP["cycle_usd"] - PP["cycle_main"] * 2) < 1e-12, (PP.get("a"), PP.get("msg")))
k0 = len(msgs)
r = m.deploy_pair(dict(base_))
nb = next((b for b in m.bot_dirs().values() if b["symbol"] == "DOT-XRP" and not b["cfg"].get("is_demo")), None)
dm = [x for x in msgs[k0:] if "تم نشر شبكة عملتين" in x]
ok("🚀 deployed with «profit_to: usd» in its config", r.get("ok") and nb and nb["cfg"].get("profit_to") == "usd", (r, (nb or {}).get("cfg")))
ok("🚀 its notice: the cycle profit in USDT — «الربح يذهب إلى الدولار»", len(dm) == 1 and f"`{PP['cycle_usd']:.4f}` USDT" in dm[0] and "الربح يذهب إلى الدولار" in dm[0], dm)
rd = m.deploy_pair(dict(base_, demo=True))
dmo = next((b for b in m.bot_dirs().values() if b["symbol"] == "DOT-XRP" and b["cfg"].get("is_demo")), None)
ok("🧪 the demo accepts it too (no keys)", rd.get("ok") and dmo and dmo["cfg"].get("profit_to") == "usd" and not dmo["cfg"].get("api_key"), (rd, (dmo or {}).get("cfg")))
src = open(DASH, encoding="utf-8").read()
ok("📖 the form offers «الدولار (USDT)» · the re-deploy prefill keeps it · the tutorial explains it",
   '<option value="usd">الدولار (USDT)</option>' in src and "['main','other','half','usd'].includes(pre.profit_to)" in src
   and "أو بالدولار (USDT): يشتري البوت عند كل بيعة ما دفعه من الرئيسية فقط" in src, "")

print(f"✅ t_dash_usd: {sum(RES)}/{len(RES)}" if all(RES) else f"❌ t_dash_usd: {sum(RES)}/{len(RES)}")
shutil.rmtree(R, ignore_errors=True)
sys.exit(0 if all(RES) else 1)
