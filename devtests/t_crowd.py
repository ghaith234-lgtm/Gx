# ⚖️ the crowded-buyers notice (v3.37.6). The owner (09-12): «٤ اوكي» — added only because it passed the real-data measurement
#   (ci/crowd_check.py · daily OKX candles · 13 coins · 3 years: a sharp drop within a day ≈42% vs 24% on ordinary days).
#   A closed folder (no network · no keys · no orders): the public OKX answers are STUBBED, so every rule is checked exactly:
#   ① the fetcher: the perpetual's and the index's DAILY candles (OKX's day starts 16:00 UTC) ⇒ [premium · the perpetual's close] per day ·
#     closed candles only · 200 days the first time then one page · nothing until the next daily close · a coin without a perpetual is
#     marked (retried after a day) · a failed answer retries after a quarter of an hour · it is part of the pro round
#   ② the notice: the last closed day's premium ≥ 2 standard deviations above the 90 days before it (the past only) ⇒ one notice ·
#     the same spell = one notice (again only after 3 days without crowding) · sellers' crowding, a lower reading, an old day,
#     a short history, another coin, ⛔ ⇒ nothing · 👁 the window only · plain formal Arabic with the measured numbers (no Latin letters)
#   ③ delivery: the coin's 6-hour pause doesn't hold it back · the tick sends it once · ⚙️ its own type in the coin group (📲)
#   ④ the guide: its own complete entry with the measured numbers · guide_audit() stays clean
#   python3 devtests/t_crowd.py [Holy_Dashboard.pyw] [-q]
import importlib.machinery, importlib.util, inspect, json, os, re, shutil, sys, tempfile, time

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

R = tempfile.mkdtemp(prefix="t_crowd_")
json.dump({"port": 1}, open(os.path.join(R, "dashboard_config.json"), "w"))
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_crowd", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_crowd", ld)); a0 = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = a0
ORD = []
m._okx_post = lambda *a, **k: ORD.append(a) or (_ for _ in ()).throw(RuntimeError("devtests: no orders"))
m.tg_send = lambda *a, **k: True
m.app_feed_push = lambda *a, **k: None
time.sleep = lambda *a, **k: None
DAY = 86400
D0 = int(time.time()) // DAY * DAY                     # today 00:00 UTC
NOW = float(D0 + 17 * 3600)                            # 17:00 UTC — an hour after OKX's daily close
OPEN = D0 + 16 * 3600                                  # the candle that opened today 16:00 (still open)
LAST = OPEN - DAY                                      # the last closed candle (yesterday 16:00 ⇒ today 16:00)
WANT = LAST // DAY * DAY                               # its day key
CALLS = []
CUR = {"open": OPEN}                                   # the candle still open at the stub's «now»


def prem_of(t):
    return 0.0001 if (t // DAY) % 2 else 0.0003


def okx(path):
    CALLS.append(path)
    q = dict(x.split("=", 1) for x in path.split("?", 1)[1].split("&"))
    if q["instId"].startswith("NOPE"):
        return {"code": "51001", "msg": "Instrument ID doesn't exist", "data": []}
    aft = int(q["after"]) // 1000 if "after" in q else CUR["open"] + DAY
    ts = [aft - k * DAY for k in range(1, 101)]
    rows = []
    for t in ts:
        c = 100.0 + (2.0 if (t // DAY) % 2 else 0.0)
        cf = "0" if t >= CUR["open"] else "1"
        if "index" in path:
            rows.append([str(t * 1000), "1", "1", "1", str(c / (1 + prem_of(t))), cf])
        else:
            rows.append([str(t * 1000), "1", "1", "1", str(c), "1", "1", "1", cf])
    return {"code": "0", "data": rows}


m._okx_pub = okx
db = {}
ch = m._pro_prem(db, NOW, ["SOL", "NOPE"])
d = db["prem"]["SOL"]["d"]
v = d.get(str(WANT))
n_px = sum(1 for c in CALLS if "history-candles" in c and "SOL" in c)
n_ix = sum(1 for c in CALLS if "index-candles" in c and "SOL" in c)
ok(f"① the daily candles (1D · OKX's day from 16:00 UTC): {len(d)} closed days the first time ({n_px}+{n_ix} pages) · the open candle stays out · "
   f"[premium · close] = {v}", ch and len(d) == 199 and n_px == 2 and n_ix == 2 and str(OPEN // DAY * DAY) not in d and v is not None
   and abs(v[0] - prem_of(LAST)) < 1e-9 and v[1] in (100.0, 102.0) and all("bar=1D" in c for c in CALLS), (len(d), CALLS[:4], v))
ok("① a coin without a perpetual is marked (no notice for it) and retried only after a day",
   db["prem"]["NOPE"].get("na") is True and not db["prem"]["NOPE"].get("d"), db["prem"]["NOPE"])
CALLS.clear()
m._pro_prem(db, NOW + 6 * 3600, ["SOL", "NOPE"])
ok("① nothing until the next daily close (6 hours later: no request at all)", not CALLS, CALLS)
CUR["open"] = OPEN + DAY
m._pro_prem(db, NOW + DAY, ["SOL"])
CUR["open"] = OPEN
ok(f"① after the next close: one page each ({len(CALLS)} requests) · the history kept ({len(db['prem']['SOL']['d'])} days)",
   len(CALLS) == 2 and len(db["prem"]["SOL"]["d"]) == 200 and str(WANT + DAY) in db["prem"]["SOL"]["d"], CALLS)
CALLS.clear()
m._pro_prem(db, NOW + DAY - 3600, ["NOPE"])
n1 = len(CALLS)
m._pro_prem(db, NOW + DAY + 1, ["NOPE"])
ok(f"① the coin without a perpetual: retried after a day ({n1} then {len(CALLS) - n1})", n1 == 0 and len(CALLS) - n1 == 1, CALLS)
db2 = {}
m._okx_pub = lambda p: CALLS.append(p) or None
CALLS.clear()
m._pro_prem(db2, NOW, ["SOL"])
m._pro_prem(db2, NOW + 600, ["SOL"])
n1 = len(CALLS)
m._pro_prem(db2, NOW + 960, ["SOL"])
ok(f"① a failed answer: nothing kept, retried after a quarter of an hour (not after 10 minutes) · {n1} then {len(CALLS)}",
   not (db2["prem"]["SOL"].get("d")) and n1 == 1 and len(CALLS) == 2 and db2["prem"]["SOL"]["f"] == 2, (CALLS, db2))
ok("① part of the pro round (after funding) · public candles only, never an order", "_pro_prem" in inspect.getsource(m.pro_tick) and not ORD)
m._okx_pub = okx


# ── ② the notice
def series(last_key, last_prem, n=120, drop_last=None):
    """n days ending at last_key: 0.0001/0.0003 alternating (mean 0.0002 · sd 0.0001) · closes 100/102 · the last day = last_prem"""
    dd = {}
    for k in range(n):
        t = last_key - (n - 1 - k) * DAY
        dd[str(t)] = [prem_of(t), 100.0 + (2.0 if (t // DAY) % 2 else 0.0)]
    dd[str(last_key)] = [last_prem, dd[str(last_key)][1]]
    return {"prem": {"SOL": {"d": dd}}}


st = {}
F1 = m._crowd_facts(series(WANT, 0.0008), st, NOW, {}, ["SOL-USDT", "XRP-USDT"])
f1 = (F1 or [{}])[0]
r = m._crowd_z(list(series(WANT, 0.0008)["prem"]["SOL"]["d"].values()))
ok(f"② 6 deviations above its 90 days (z {r[0]:.2f}) ⇒ one notice for SOL: «{f1.get('ln', '')[:160]}…»",
   len(F1) == 1 and f1["sym"] == "SOL-USDT" and f1["ty"] == "crowd" and f1["lv"] == "now" and not f1["urg"] and abs(r[0] - 6.0) < 0.05
   and "⚖️ ازدحام المشترين" in f1["ln"] and "+0.080%" in f1["ln"] and "+0.020%" in f1["ln"], F1)
ok("② the measured numbers in plain words: 42% vs 24% within a day · the sharp drop's size (1.5 × the usual day ≈ 3.0%) · not certain · no Latin letters",
   "42%" in f1.get("ln", "") and "24%" in f1["ln"] and "3.0% أو أكثر" in f1["ln"] and "لا يقين" in f1["ln"] and not re.search(r"[A-Za-z]", f1["ln"])
   and f1["t"].startswith("SOL: ⚖️") and f1["b"] and "\n" not in f1["t"], f1)
ok("② the same day again ⇒ nothing", not m._crowd_facts(series(WANT, 0.0008), st, NOW + 3600, {}, ["SOL-USDT"]))
W1, W2, W4 = WANT + DAY, WANT + 2 * DAY, WANT + 5 * DAY
Fa = m._crowd_facts(series(W1, 0.0008), st, NOW + DAY, {}, ["SOL-USDT"])
Fb = m._crowd_facts(series(W2, 0.0002), st, NOW + 2 * DAY, {}, ["SOL-USDT"])
Fc = m._crowd_facts(series(W2 + DAY, 0.0008), st, NOW + 3 * DAY, {}, ["SOL-USDT"])
Fd = m._crowd_facts(series(W4 + DAY, 0.0008), st, NOW + 6 * DAY, {}, ["SOL-USDT"])
ok(f"② one spell = one notice: crowded the next day too ⇒ nothing · a calm day then crowded again 2 days after the last ⇒ still the same spell · "
   f"3 days without crowding ⇒ a new notice ({len(Fa)} · {len(Fb)} · {len(Fc)} · {len(Fd)})", not Fa and not Fb and not Fc and len(Fd) == 1, (Fa, Fc, Fd, st))
r19 = 0.0002 + 1.9 * 0.0001
N = {
    "a reading just under 2 deviations": m._crowd_facts(series(WANT, r19), {}, NOW, {}, ["SOL-USDT"]),
    "the sellers crowded (−6 deviations)": m._crowd_facts(series(WANT, -0.0004), {}, NOW, {}, ["SOL-USDT"]),
    "an old day (the last close missing)": m._crowd_facts(series(WANT - DAY, 0.0008), {}, NOW, {}, ["SOL-USDT"]),
    "a short history (30 days)": m._crowd_facts(series(WANT, 0.0008, n=30), {}, NOW, {}, ["SOL-USDT"]),
    "another coin": m._crowd_facts(series(WANT, 0.0008), {}, NOW, {}, ["XRP-USDT"]),
    "⛔": m._crowd_facts(series(WANT, 0.0008), {}, NOW, {"crowd": "off"}, ["SOL-USDT"]),
    "empty data": m._crowd_facts({}, {}, NOW, {}, ["SOL-USDT"]),
}
ok("② nothing for: " + " · ".join(N), not any(N.values()), {k: x for k, x in N.items() if x})
FV = m._crowd_facts(series(WANT, 0.0008), {}, NOW, {"crowd": "view"}, ["SOL-USDT"])
ok("② 👁 the window only", len(FV) == 1 and FV[0]["lv"] == "view", FV)
ok(f"② 31 days are enough (z {m._crowd_z(list(series(WANT, 0.0008, n=31)['prem']['SOL']['d'].values()))[0]:.2f})",
   len(m._crowd_facts(series(WANT, 0.0008, n=31), {}, NOW, {}, ["SOL-USDT"])) == 1)

# ── ③ delivery
cfg = {"on": True, "cap": 12, "quiet": None, "coins": ["SOL-USDT"]}
SENT = []
m._sg_tg = lambda text, cfg_: SENT.append(text) or True
st3 = {"cool": {"SOL-USDT": NOW - 3600, "XRP-USDT": NOW - 3600}}
vol = {"sym": "XRP-USDT", "ty": "vol", "lv": "now", "urg": False, "ln": "📊 حجم", "t": "XRP: 📊 حجم", "b": ""}
out = m._sg_deliver([dict(f1), vol], st3, cfg, NOW, send=True)
ok("③ the coin's 6-hour pause doesn't hold it back (another type still waits) · one card",
   [f["ty"] for f in out] == ["crowd"] and vol["st"] == "cool" and len(SENT) == 1 and "⚖️" in SENT[0] and "SOL" in SENT[0], (out, SENT, vol))
ok("③ ⚙️ its own type in the coin group (📲 by default) · a plain name", m.AN_TY.get("crowd", ("",))[2:] == ("coin", "now")
   and not re.search(r"[A-Za-z]", m.AN_TY["crowd"][1]), m.AN_TY.get("crowd"))
m.save_json_atomic(m.PRO_FILE, series(WANT, 0.0008))
m._sg_universe = lambda: []
m._sg_cidx = lambda cdb=None: {"c": {}, "c4": {}, "c1": {}}
m.sg_coins = lambda cfg=None: ["SOL-USDT"]
os.environ["HOLY_SIG_THREAD"] = "1"
os.makedirs(m.SG_DIR, exist_ok=True)
json.dump({"c": {}, "c4": {}, "c1": {}}, open(m.SG_CFILE, "w"))
SENT.clear()
m.sg_tick(now=NOW, send=True)
n1 = len(SENT)
m.sg_tick(now=NOW + 600, send=True)
lg = [x for x in (m._sg_st().get("log") or []) if x.get("ty") == "crowd"]
ok(f"③ the tick sends it once («{(SENT or [''])[0][:60]}…») and logs it ({len(lg)}) · no order",
   n1 == 1 and len(SENT) == 1 and "⚖️" in SENT[0] and len(lg) == 1 and lg[0]["st"] == "sent" and not ORD, (SENT, lg))

# ── ④ the guide
G = m._GUIDE.get("crowd") or {}
ok("④ the guide: its own complete entry in 🏦 (leading) with the measured numbers · guide_audit() clean",
   G.get("sec") == "pro" and G.get("lead") == "s" and all((G.get(k) or "").strip() for k in ("name", "idea", "calc", "read", "meas", "limit"))
   and "42%" in G["meas"] and "24%" in G["meas"] and "304" in G["meas"] and not m.guide_audit(), (G, m.guide_audit()))

shutil.rmtree(R, ignore_errors=True)
print(f"{'✅' if all(res) else '❌'} t_crowd: {sum(res)}/{len(res)} (the crowded-buyers notice)")
sys.exit(0 if all(res) else 1)
