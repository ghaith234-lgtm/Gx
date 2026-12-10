# 🎯 the live scorecard of the alerts (v3.37.7). The owner (10-12): «كلهم سويهم» — after the advice «a live record for every alert on your
#   coins: what happened a day and three days after — the weak alert shows itself». Not the history: what actually reached you.
#   A closed folder (no network · no keys · no orders) with synthetic hourly candles, so every verdict is checked exactly:
#   ① the claim of each alert type from its own key: up/down (trend · Bitcoin's trend · a level broken · outside the range ·
#     accumulation/distribution · the direction groups) · against Bitcoin (stronger/weaker · the 💪 group) · a bigger move (🗓️ 🌋 · the
#     💥 groups) · a sharp drop (⚖️) · the descriptive ones are never judged (volume now · storm · season · mood · liquidations · …)
#   ② what is kept: what reached you or the window (not ⛔) · a market alert is judged on Bitcoin · one entry per alert
#   ③ the verdict at the close of the hourly candle a day and three days later · «the usual» = how often the same claim would have been
#     right on any day of the month before, for that coin · not before its time · a missing candle waits · older than 5 days leaves
#   ④ the sums per type [right · judged · the usual] · the view the 📜 tab reads · the delivery registers it · the tick grades it
#   python3 devtests/t_score.py [Holy_Dashboard.pyw] [-q]
import importlib.machinery, importlib.util, json, os, re, shutil, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1500]}"), flush=True)


def _no_net(*a, **k):
    raise OSError("devtests: no network")


import requests
requests.get = requests.post = requests.request = _no_net
requests.Session.request = lambda self, *a, **k: _no_net()

R = tempfile.mkdtemp(prefix="t_score_")
json.dump({"port": 1}, open(os.path.join(R, "dashboard_config.json"), "w"))
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_score", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_score", ld)); a0 = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = a0
ORD = []
m._okx_post = lambda *a, **k: ORD.append(a) or (_ for _ in ()).throw(RuntimeError("devtests: no orders"))
m._okx_pub = lambda *a, **k: None
m._http_json = lambda *a, **k: None
m.tg_send = lambda *a, **k: True
m.app_feed_push = lambda *a, **k: None
time.sleep = lambda *a, **k: None
HR, DAY = 3600, 86400
T0 = 1_790_000_000 // DAY * DAY                          # the first candle (a day boundary)
NH = 40 * 24                                             # 40 days of hourly candles
I0 = 35 * 24                                             # the alert's candle


def series(after=None, dip=None):
    """alternating days (100 · 102) — then «after» decides the path from the alert's candle on"""
    rows = []
    for i in range(NH):
        c = 100.0 * (1 + 0.02 * ((i // 24) % 2))
        if after and i > I0:
            c = after(i)
        lo = c * 0.999
        if dip and i == dip[0]:
            lo = c * dip[1]
        rows.append([str(T0 + i * HR), c, c * 1.001, lo, c, 1.0])
    return rows


C0 = 100.0 * (1 + 0.02 * ((I0 // 24) % 2))              # the close at the alert (day 35 ⇒ 102)
up = lambda i: C0 * (1 + 0.05 * min(1.0, (i - I0) / 24.0) + 0.03 * max(0.0, min(1.0, (i - I0 - 24) / 48.0)))
CDB = {"c1": {"SOL-USDT": {"d": series(up)}, "BTC-USDT": {"d": series()}, "ETH-USDT": {"d": series(lambda i: C0, dip=(I0 + 10, 0.94))},
              "ADA-USDT": {"d": series(lambda i: C0 * 0.97)}}}
TA = T0 + (I0 + 1) * HR + 60                             # a minute after the alert's candle closed

# ═══ ① the claim from the key
M = m._sc_mode
cases = {("trend", "trend|SOL-USDT|up"): ("dir", 1), ("trend", "trend|SOL-USDT|down"): ("dir", -1), ("mtrend", "mtrend|up"): ("dir", 1),
         ("lvl", "lvl|SOL-USDT|r|101"): ("dir", 1), ("lvl", "lvl|SOL-USDT|s|99"): ("dir", -1), ("out", "out|SOL-USDT|d"): ("dir", -1),
         ("ad", "ad|SOL-USDT|acc"): ("dir", 1), ("ad", "ad|SOL-USDT|dist"): ("dir", -1), ("rs", "rs|SOL-USDT|1"): ("rel", 1),
         ("rs", "rs|SOL-USDT|-1"): ("rel", -1), ("cal1d", ""): ("big", 1), ("move", ""): ("big", 1), ("crowd", ""): ("drop", -1),
         ("g_c_trend", "g|c_trend|4H|SOL-USDT|-1"): ("dir", -1), ("g_c_rs", "g|c_rs|1D|SOL-USDT|1"): ("rel", 1),
         ("g_c_big", "g|c_big|1H|SOL-USDT|1"): ("big", 1), ("g_m_vol", "g|m_vol|1D|BTC-USDT|-1"): ("big", -1)}
bad = {k: M({"ty": k[0], "key": k[1]}) for k, v in cases.items() if M({"ty": k[0], "key": k[1]}) != v}
ok(f"① each claim read from the alert's own key ({len(cases)} kinds: up/down · against Bitcoin · a bigger move · a sharp drop · the groups)", not bad, bad)
desc = [t for t in ("vol", "storm", "season", "fng", "bstorm", "wave", "surge", "liq") if M({"ty": t, "key": t + "|x"})[0]]
ok("① the descriptive alerts are never judged (volume now · storm · season · mood · Bitcoin's jolt · crash · surge · liquidations)", not desc, desc)
ok("① every alert type is either judged or descriptive (no unknown kind)", all(M({"ty": t, "key": ""})[0] in (None, "dir", "rel", "big", "drop")
   for t in m.AN_TY))

# ═══ ② what is kept
facts = [{"sym": "SOL-USDT", "ty": "trend", "key": "trend|SOL-USDT|up", "st": "sent", "t": "SOL: 📈 الاتجاه اليومي أصبح صاعداً"},
         {"sym": "SOL-USDT", "ty": "rs", "key": "rs|SOL-USDT|1", "st": "view", "t": "SOL: 💪 أصبحت أقوى من البيتكوين"},
         {"sym": "SOL-USDT", "ty": "g_c_big", "key": "g|c_big|1H|SOL-USDT|1", "st": "cool", "t": "SOL: 💥"},
         {"sym": "ETH-USDT", "ty": "crowd", "st": "sent", "t": "ETH: ⚖️ ازدحام المشترين"},
         {"sym": "ADA-USDT", "ty": "trend", "key": "trend|ADA-USDT|up", "st": "quiet", "t": "ADA: 📈"},
         {"sym": "السوق", "ty": "move", "st": "sent", "t": "السوق: 🌋"},
         {"sym": "السوق", "ty": "storm", "key": "storm|storm", "st": "sent", "t": "السوق: 🎢 هاج السوق"},
         {"sym": "SOL-USDT", "ty": "vol", "key": "vol|SOL-USDT", "st": "sent", "t": "SOL: 📊"}]
n = m._sc_add(facts, TA)
S = m._sc_load()
ok(f"② {n} alerts wait for their verdict (the descriptive two are not kept) · the market's 🌋 is judged on Bitcoin",
   n == 6 and [x["ty"] for x in S["pend"]] == ["trend", "rs", "g_c_big", "crowd", "trend", "move"]
   and S["pend"][-1]["sym"] == "BTC-USDT" and all(x["t"] == round(TA) for x in S["pend"]), S["pend"])

# ═══ ③ the verdicts
S1 = m._sc_grade(CDB, TA + 12 * HR)
ok("③ before a day has passed: no verdict", not S1["agg"] and len(S1["pend"]) == 6, S1["agg"])
S2 = m._sc_grade(CDB, TA + DAY + HR)
A = S2["agg"]
r = {x["ty"] + ":" + x["sym"]: x.get("r") for x in S2["pend"]}
ok(f"③ after a day: SOL +5% ⇒ «up» right · «stronger than Bitcoin» right (Bitcoin −2%) · «a bigger move» right (5% ≥ the usual ≈2%): {r}",
   r["trend:SOL-USDT"]["1"][0] == 1 and r["rs:SOL-USDT"]["1"][0] == 1 and r["g_c_big:SOL-USDT"]["1"][0] == 1
   and abs(r["trend:SOL-USDT"]["1"][2] - 5.0) < 0.01, r)
ok(f"③ «the usual» from the month before (alternating days ⇒ up half the time · big half the time): trend {r['trend:SOL-USDT']['1'][1]:.2f} · "
   f"big {r['g_c_big:SOL-USDT']['1'][1]:.2f}", abs(r["trend:SOL-USDT"]["1"][1] - 0.5) < 0.05 and abs(r["g_c_big:SOL-USDT"]["1"][1] - 0.5) < 0.05, r)
ok(f"③ ⚖️ ETH dipped −6% within the day (≤ −1.5 × the usual ≈ −3%) ⇒ right · its usual: no such dip in the month before ({r['crowd:ETH-USDT']['1'][1]})",
   r["crowd:ETH-USDT"]["1"][0] == 1 and r["crowd:ETH-USDT"]["1"][1] == 0.0, r)
ok(f"③ ADA −3% after «up» ⇒ wrong · 🌋 on Bitcoin (a normal −2% day) ⇒ not bigger ⇒ wrong", r["trend:ADA-USDT"]["1"][0] == 0
   and r["move:BTC-USDT"]["1"][0] == 0, r)
ok("③ three days not yet ⇒ they stay waiting", all("3" not in (x.get("r") or {}) for x in S2["pend"]) and len(S2["pend"]) == 6)
ok(f"③ the sums per type [right · judged · the usual]: {A.get('trend')}", A["trend"]["1"][:2] == [1, 2] and A["rs"]["1"][:2] == [1, 1]
   and A["crowd"]["1"][:2] == [1, 1] and A["move"]["1"][:2] == [0, 1] and abs(A["trend"]["1"][2] - 1.0) < 0.1, A)
S3 = m._sc_grade(CDB, TA + DAY + 2 * HR)
ok("③ grading again changes nothing (each verdict once)", S3["agg"] == A, S3["agg"])
S4 = m._sc_grade(CDB, TA + 3 * DAY + HR)
d3 = {x["ty"] + ":" + x["sym"]: x.get("r") for x in S4["done"]}
ok(f"③ after three days: SOL +8% ⇒ right · judged entries leave the queue for the done list ({len(S4['done'])} done · {len(S4['pend'])} waiting)",
   d3["trend:SOL-USDT"]["3"][0] == 1 and abs(d3["trend:SOL-USDT"]["3"][2] - 8.0) < 0.01 and len(S4["done"]) == 6 and not S4["pend"]
   and S4["agg"]["trend"]["3"][:2] == [1, 2], (d3, S4["agg"]))
m._sc_add([{"sym": "XRP-USDT", "ty": "trend", "key": "trend|XRP-USDT|up", "st": "sent", "t": "XRP"}], TA)
S5 = m._sc_grade(CDB, TA + 2 * DAY)
ok("③ a coin without candles waits", len(S5["pend"]) == 1)
S6 = m._sc_grade(CDB, TA + 6 * DAY)
ok("③ older than 5 days with nothing to judge ⇒ dropped (never counted)", not S6["pend"] and "XRP" not in json.dumps(S6["done"][:1]))

# ═══ ④ the view · the delivery · the tick
V = m.sc_view()
ok(f"④ the view for the 📜 tab: per type [right · judged · the usual %]: trend {V['agg'].get('trend')}",
   V["agg"]["trend"]["1"] == [1, 2, 50] and V["agg"]["trend"]["3"][:2] == [1, 2] and len(V["done"]) == 6 and V["pend"] == 0, V)
os.remove(m.SC_FILE)
st = {}
cfg = dict(m.sg_cfg(), on=True)
m._sg_tg = lambda text, c: True
F = [{"sym": "SOL-USDT", "ty": "trend", "key": "trend|SOL-USDT|up", "lv": "now", "urg": False, "ln": "📈", "t": "SOL: 📈", "b": ""},
     {"sym": "SOL-USDT", "ty": "vol", "key": "vol|SOL-USDT", "lv": "view", "urg": False, "ln": "📊", "t": "SOL: 📊", "b": ""}]
m._sg_deliver(F, st, cfg, TA, send=True)
ok("④ the delivery registers what is judged (the descriptive one isn't)", [x["ty"] for x in m._sc_load()["pend"]] == ["trend"], m._sc_load())
ok("④ /api/signals carries the scorecard", "score" in m.sg_view() and m.sg_view()["score"]["pend"] == 1)
src = open(DASH, encoding="utf-8").read()
ok("④ the 📜 tab draws it (🎯 card · per type · a day and three days · the usual) · the tick grades it right after the scan",
   "function anScore(V)" in src and "${anScore(V)}" in src and "صدق التنبيهات على عملاتك (حي)" in src
   and "_safe(_sc_grade, cdb or {}, now, default=None)" in src and 'f["key"] = key' in src)
ok("④ no order anywhere", not ORD)

shutil.rmtree(R, ignore_errors=True)
print(f"{'✅' if all(res) else '❌'} t_score: {sum(res)}/{len(res)} (the live scorecard of the alerts)")
sys.exit(0 if all(res) else 1)
