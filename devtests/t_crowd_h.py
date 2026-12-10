# ⚖️ the crowded-buyers notice BY THE HOUR (v3.37.7). The owner (10-12): «كلهم سويهم» — «ازدحام المشترين بالساعة بدل اليوم», added only
#   because it passed the rule set BEFORE the measurement (ci/crowd_fast.py · OKX hourly candles · 13 coins · 2 years: the last hour's
#   premium ≥ 3 deviations above the 90 days of hours before it ⇒ a sharp drop within a day 39.6% vs 24.0% · halves 43.6% / 35.8% ·
#   when it came before the daily notice, ≈ 4.5 hours before).
#   A closed folder (no network · no keys · no orders): the public OKX answers are STUBBED:
#   ① the fetcher: the perpetual's and the index's HOURLY candles ⇒ [premium · close] per closed hour in its own compact file · 90 days
#     the first time (23 pages) then one page · nothing until the next hour closes (90 s grace) · a coin without a perpetual waits a week ·
#     a failed answer retries (4 minutes · 15 after 3 failures) · the newest 2,400 hours kept · part of the pro round for the alert coins
#   ② the notice: z ≥ 3 vs the past 90 days of hours (≥ 30 days) ⇒ one notice · the same hour twice ⇒ once · the same spell ⇒ once
#     (again after 24 hours without crowding) · below 3 · too short · an old hour · ⛔ ⇒ nothing · 👁 the window only · plain formal Arabic
#     with the measured numbers
#   ③ the daily notice stays, but is silent when the hourly one came within the 24 hours before the daily close
#   ④ the tick sends it once · the guide states the hourly numbers · guide_audit() stays clean
#   python3 devtests/t_crowd_h.py [Holy_Dashboard.pyw] [-q]
import importlib.machinery, importlib.util, json, math, os, re, shutil, sys, tempfile, time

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

R = tempfile.mkdtemp(prefix="t_crowdh_")
json.dump({"port": 1}, open(os.path.join(R, "dashboard_config.json"), "w"))
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_crowdh", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_crowdh", ld)); a0 = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = a0
ORD = []
m._okx_post = lambda *a, **k: ORD.append(a) or (_ for _ in ()).throw(RuntimeError("devtests: no orders"))
m.tg_send = lambda *a, **k: True
m.app_feed_push = lambda *a, **k: None
m._http_json = lambda *a, **k: None
time.sleep = lambda *a, **k: None
HR, DAY = 3600, 86400
NOW = float(int(time.time()) // HR * HR + 300)          # 5 minutes after an hour closed
CALLS, DOWN = [], set()


def prem_of(t):
    return 0.0001 if (t // HR) % 2 else 0.0003           # mean 0.0002 · sd 0.0001


def okx(path):
    CALLS.append(path)
    if any(x in path for x in DOWN):
        return None
    q = dict(x.split("=", 1) for x in path.split("?", 1)[1].split("&"))
    if q["instId"].startswith("NOPE"):
        return {"code": "51001", "msg": "Instrument ID doesn't exist", "data": []}
    op = int(NOW) // HR * HR                              # the hour still open
    aft = int(q["after"]) // 1000 if "after" in q else op + HR
    rows = []
    for k in range(1, 101):
        t = aft - k * HR
        if t < op - 120 * DAY:
            break
        c = 100.0 + (2.0 if (t // DAY) % 2 else 0.0)
        cf = "0" if t >= op else "1"
        if "index" in path:
            rows.append([str(t * 1000), "1", "1", "1", str(c / (1 + prem_of(t))), cf])
        else:
            rows.append([str(t * 1000), "1", "1", "1", str(c), "1", "1", "1", cf])
    return {"code": "0", "data": rows}


m._okx_pub = okx

# ═══ ① the fetcher
m._pro_premh({}, NOW, ["SOL", "NOPE"])
D = json.load(open(m.PREMH_FILE, encoding="utf-8"))
d = D["c"]["SOL"]["d"]
last = int(NOW) // HR * HR - HR
ok(f"① the first time: 23 pages of each (≈ 90 days · {len(d)} closed hours) · [premium · close] · the open hour left out · compact file",
   sum("SOL-USDT-SWAP" in c for c in CALLS) == 23 and sum("index" in c and "SOL" in c for c in CALLS) == 23 and str(last) in d
   and str(last + HR) not in d and abs(d[str(last)][0] - prem_of(last)) < 1e-7 and 2200 <= len(d) <= 2300
   and "\n" not in open(m.PREMH_FILE, encoding="utf-8").read(300), (len(d), d.get(str(last))))
ok("① a coin without a perpetual waits a week (one request)", D["c"]["NOPE"].get("na") and sum("NOPE" in c for c in CALLS) == 1, D["c"]["NOPE"])
CALLS.clear()
m._pro_premh({}, NOW + 600, ["SOL", "NOPE"])
ok("① nothing new until the next hour closes ⇒ no request", not CALLS, CALLS)
NOW += HR
CALLS.clear()
m._pro_premh({}, NOW - 300 + 60, ["SOL"])
ok("① a minute after the close: still the 90-second grace ⇒ nothing", not CALLS, CALLS)
m._pro_premh({}, NOW, ["SOL"])
d = json.load(open(m.PREMH_FILE, encoding="utf-8"))["c"]["SOL"]["d"]
ok(f"① the next hour: one page each ({len(CALLS)} requests) · the new hour stored", len(CALLS) == 2 and str(last + HR) in d, CALLS)
DOWN.add("ADA")
m._pro_premh({}, NOW, ["ADA"])
e = json.load(open(m.PREMH_FILE, encoding="utf-8"))["c"]["ADA"]
CALLS.clear()
m._pro_premh({}, NOW + 120, ["ADA"])
n1 = len(CALLS)
m._pro_premh({}, NOW + 250, ["ADA"])
ok(f"① a failed answer counts a failure and retries after 4 minutes ({e.get('f')} · {n1} · {len(CALLS)})", e.get("f") == 1 and n1 == 0 and len(CALLS) == 1)
DOWN.clear()
ok("① the newest 2,400 hours kept", m.CROWDH_KEEP == 2400)
src = open(DASH, encoding="utf-8").read()
ok("① part of the pro round for the alert coins", "(_pro_premh, ([s_.split(\"-\")[0].upper() for s_ in (_safe(sg_coins, default=[]) or [])],))" in src)


# ═══ ② the notice
def put(series_last_prem, k_last, hours=24 * 100, coin="SOL"):
    dd = {}
    for k in range(hours):
        t = k_last - (hours - 1 - k) * HR
        dd[str(t)] = [prem_of(t), 100.0 + (2.0 if (t // DAY) % 2 else 0.0)]
    for t, p in series_last_prem.items():
        dd[str(t)] = [p, dd.get(str(t), [0, 100.0])[1]]
    json.dump({"c": {coin: {"d": dd}}}, open(m.PREMH_FILE, "w"))


K = int(NOW) // HR * HR - HR
put({K: 0.0008}, K)
st = {}
F1 = m._crowdh_facts(st, NOW, {}, ["SOL-USDT", "XRP-USDT"])
f1 = (F1 or [{}])[0]
ln = f1.get("ln", "")
ok(f"② the last hour 6 deviations above ⇒ one notice: «{ln[:150]}…»", len(F1) == 1 and f1["sym"] == "SOL-USDT" and f1["ty"] == "crowd"
   and f1["lv"] == "now" and ln.startswith("⚖️ ازدحام المشترين في العقود الآن") and "+0.080%" in ln and "+0.020%" in ln, F1)
ok("② the measured numbers in plain formal Arabic (40% vs 24% · 319 cases · two years · about four and a half hours) · the drop size · "
   "no Latin letters", "40%" in ln and "24%" in ln and "319" in ln and "سنتين" in ln and "أربع ساعات ونصف" in ln and "لا يقين" in ln
   and re.search(r"\(\d+\.\d% أو أكثر\)", ln) and not re.search(r"[A-Za-z]", ln), ln)
ok("② the same hour again ⇒ nothing", not m._crowdh_facts(st, NOW + 600, {}, ["SOL-USDT"]))
put({K: 0.0008, K + HR: 0.0009}, K + HR)
ok("② the next hour still crowded ⇒ the same spell, nothing", not m._crowdh_facts(st, NOW + HR, {}, ["SOL-USDT"]))
put({K: 0.0008, K + HR: 0.0009, K + 30 * HR: 0.0009}, K + 30 * HR)
Fa = m._crowdh_facts(st, NOW + 30 * HR, {}, ["SOL-USDT"])
ok("② crowded again after more than 24 hours without it ⇒ a new notice", len(Fa) == 1, (Fa, st))
put({K + 31 * HR: 0.0004}, K + 31 * HR)
ok("② 2 deviations (below 3) ⇒ nothing", not m._crowdh_facts({}, NOW + 31 * HR, {}, ["SOL-USDT"]))
put({K: 0.0008}, K, hours=24 * 20)
ok("② fewer than 30 days of hours ⇒ nothing", not m._crowdh_facts({}, NOW, {}, ["SOL-USDT"]))
put({K: 0.0008}, K)
ok("② an hour older than two hours ⇒ nothing", not m._crowdh_facts({}, NOW + 3 * HR, {}, ["SOL-USDT"]))
ok("② ⛔ ⇒ nothing · 👁 the window only", not m._crowdh_facts({}, NOW, {"crowd": "off"}, ["SOL-USDT"])
   and m._crowdh_facts({}, NOW, {"crowd": "view"}, ["SOL-USDT"])[0]["lv"] == "view")

# ═══ ③ the daily notice stays, silent after a recent hourly one
DD = int(NOW) // DAY * DAY
TD = float(DD + 17 * HR)                                # an hour after OKX's daily close
WANT = int(m._pro_dk(m._pro_prem_last(TD)))


def daily(last_prem, n=120):
    dd = {}
    for k in range(n):
        t = WANT - (n - 1 - k) * DAY
        dd[str(t)] = [0.0001 if (t // DAY) % 2 else 0.0003, 100.0]
    dd[str(WANT)] = [last_prem, 100.0]
    return {"prem": {"SOL": {"d": dd}}}


s1 = {}
D1 = m._crowd_facts(daily(0.0008), s1, TD, {}, ["SOL-USDT"])
s2 = {"crowdh": {"SOL": {"sent": int(TD) // HR * HR - 10 * HR}}}
D2 = m._crowd_facts(daily(0.0008), s2, TD, {}, ["SOL-USDT"])
s3 = {"crowdh": {"SOL": {"sent": int(TD) // HR * HR - 30 * HR}}}
D3 = m._crowd_facts(daily(0.0008), s3, TD, {}, ["SOL-USDT"])
ok(f"③ the daily notice alone ⇒ sent ({len(D1)}) · an hourly one 10 hours before the close ⇒ silent ({len(D2)}, its spell still counted) · "
   f"30 hours before ⇒ sent ({len(D3)})", len(D1) == 1 and not D2 and s2.get("crowd_last", {}).get("SOL") == WANT and len(D3) == 1, (D1, D2, D3, s2))

# ═══ ④ the tick · the guide
put({K: 0.0008}, K)
m.pro_view = lambda: {"ts": NOW, "pro": {"rows": []}, "mac": {"rows": []}}
m._sg_universe = lambda: []
m._sg_cidx = lambda cdb=None: {"c": {}, "c4": {}, "c1": {}}
m.sg_coins = lambda cfg=None: ["SOL-USDT"]
os.environ["HOLY_SIG_THREAD"] = "1"
os.makedirs(m.SG_DIR, exist_ok=True)
json.dump({"c": {}, "c4": {}, "c1": {}}, open(m.SG_CFILE, "w"))
SENT = []
m._sg_tg = lambda text, cfg: SENT.append(text) or True
m.sg_tick(now=NOW, send=True)
m.sg_tick(now=NOW + 600, send=True)
lg = [x for x in (m._sg_st().get("log") or []) if x.get("ty") == "crowd"]
ok(f"④ the tick sends it once («{(SENT or [''])[0][:60]}…») and logs it · no order", len(SENT) == 1 and "ازدحام المشترين في العقود الآن" in SENT[0]
   and len(lg) == 1 and lg[0]["st"] == "sent" and not ORD, (SENT, lg))
G = m._GUIDE["crowd"]
ok("④ the guide: the hourly reading and its numbers (3 deviations · 24 hours · 39.6% vs 24.0% · halves · four and a half hours · the daily on the "
   "same data) · its limit (often after a 2% fall) · guide_audit() clean",
   "كل ساعة" in G["calc"] and "ثلاثة انحرافات" in G["calc"] and "24 ساعة" in G["calc"] and "39.6%" in G["meas"] and "43.6%" in G["meas"]
   and "أربع ساعات ونصف" in G["meas"] and "33.9%" in G["meas"] and "2%" in G["limit"] and not m.guide_audit(), G)

shutil.rmtree(R, ignore_errors=True)
print(f"{'✅' if all(res) else '❌'} t_crowd_h: {sum(res)}/{len(res)} (the crowded-buyers notice by the hour)")
sys.exit(0 if all(res) else 1)
