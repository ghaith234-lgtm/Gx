# 📼 the recorder · ⚡ liquidations now · 🦋 the options skew (v3.37.7). The owner (10-12): «كلهم سويهم» — after the advice on making the
#   predictions stronger and faster: ① record our own hourly contract data and liquidations from now (OKX wipes them), ⑥ a live
#   «large liquidations now» line, ④ the options skew from Deribit (no free history ⇒ recorded and shown unmeasured).
#   A closed folder (no network · no keys · no orders): the public OKX and Deribit answers are STUBBED, so every rule is checked exactly:
#   ① contracts: hourly open interest · long/short accounts · top traders · taker buy/sell · funding ⇒ monthly files in Holy_Record ·
#     the first time pages back (≤ 15 pages) · then one page every 12 hours · a request budget per round (the rest next minute) ·
#     a coin without a perpetual (a plain refusal) waits a week · a failed answer retries after half an hour · the newest value wins
#   ② liquidations: filled liquidation orders ⇒ dollars (size × contract value × price) summed per hour [long · short · count] ·
#     nothing counted twice across rounds · coverage honest: continuous only when the round reaches the previous one (≤ 2 hours);
#     the page cap or a long gap leaves a gap; an uncovered hour is not a zero in «the usual hour»
#   ③ the summary and the rows: «the usual hour» only after 72 covered hours · «⚡ large now» at ×5 the usual and ×2 its 95th percentile
#     and $250k · the 📼 row (what is kept, since when, the folder) · the old summary (> 3 hours) shows no liquidation line
#   ④ the ⚡ notice: once per hour · 👁 the window only by default (not measured) · ⛔ · below the bar · too little history ⇒ nothing ·
#     plain formal Arabic · the tick logs it (not sent) · no order
#   ⑤ the skew: 25-delta put minus call implied volatility (Black–Scholes delta from each option's own volatility) for the expiry nearest
#     30 days within 14–60 · month names parsed without the locale · recorded daily in the pro data · its row says it isn't measured ·
#     after 30 days its place among its own days
#   ⑥ the 🏦 window carries the rows · the guide has complete entries · ⚙️ the ⚡ type · the recorder keeps 13 months · rec_tick's coins
#   python3 devtests/t_rec.py [Holy_Dashboard.pyw] [-q]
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

R = tempfile.mkdtemp(prefix="t_rec_")
json.dump({"port": 1}, open(os.path.join(R, "dashboard_config.json"), "w"))
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_rec", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_rec", ld)); a0 = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = a0
ORD = []
m._okx_post = lambda *a, **k: ORD.append(a) or (_ for _ in ()).throw(RuntimeError("devtests: no orders"))
m.tg_send = lambda *a, **k: True
m.app_feed_push = lambda *a, **k: None
time.sleep = lambda *a, **k: None
HR, DAY = 3600, 86400
NOW = float(int(time.time()) // HR * HR + 1500)          # 25 minutes into the hour

# ── the stubbed public OKX
CALLS = []
NA = {"DOGE"}                                            # a coin without a perpetual (a plain refusal)
DOWN = set()                                             # paths that fail (no answer)
LIQ = {}                                                 # ccy ⇒ [orders newest first]


def rubik_rows(path, ccy):
    q = dict(x.split("=", 1) for x in path.split("?", 1)[1].split("&"))
    end = int(q.get("end") or (int(NOW) // HR * HR + HR) * 1000)
    top = int(NOW) // HR * HR
    rows = []
    for k in range(1440):
        t = (top - k * HR) * 1000
        if t >= end:
            continue
        base = {"BTC": 1000.0, "ETH": 500.0}.get(ccy, 100.0) + (top * 1000 - t) / 3.6e6 * 0.01
        rows.append([str(t), "1.0", f"{base:.4f}", "77"])
        if len(rows) == 100:
            break
    return rows


def fund_rows(path):
    q = dict(x.split("=", 1) for x in path.split("?", 1)[1].split("&"))
    aft = int(q.get("after") or 10 ** 15)
    top = int(NOW) // (8 * HR) * 8 * HR
    out = []
    for k in range(270):
        t = (top - k * 8 * HR) * 1000
        if t < aft:
            out.append({"fundingTime": str(t), "realizedRate": "0.0001", "fundingRate": "0.0001"})
        if len(out) == 100:
            break
    return out


def okx(path):
    CALLS.append(path)
    if any(d in path for d in DOWN):
        return None
    mm = re.search(r"instId=([A-Z]+)-USDT-SWAP|instFamily=([A-Z]+)-USDT", path)
    ccy = (mm.group(1) or mm.group(2)) if mm else ""
    if ccy in NA:
        return {"code": "51001", "msg": "Instrument ID does not exist", "data": []}
    if "/public/instruments" in path:
        return {"code": "0", "data": [{"ctVal": {"BTC": "0.01", "ETH": "0.1"}.get(ccy, "1")}]}
    if "/rubik/" in path:
        return {"code": "0", "data": rubik_rows(path, ccy)}
    if "funding-rate-history" in path:
        return {"code": "0", "data": fund_rows(path)}
    if "liquidation-orders" in path:
        q = dict(x.split("=", 1) for x in path.split("?", 1)[1].split("&"))
        aft = int(q.get("after") or 10 ** 15)
        det = [o for o in LIQ.get(ccy, []) if int(o["ts"]) < aft][:100]
        return {"code": "0", "data": [{"details": det, "instFamily": f"{ccy}-USDT"}] if det else []}
    return None


m._okx_pub = okx
m._http_json = lambda *a, **k: None


def order(t, side="long", sz="1", px="50000"):
    return {"bkLoss": "0", "bkPx": px, "ccy": "", "posSide": side, "side": "sell" if side == "long" else "buy", "sz": sz,
            "ts": str(int(t * 1000)), "time": str(int(t * 1000))}


def rec_file(t):
    return json.load(open(os.path.join(m.RCD_DIR, f"record_{time.strftime('%Y-%m', time.gmtime(int(t)))}.json"), encoding="utf-8"))


# ═══ ① contracts
st = m._rcd_state()
m.RCD_BUDGET = 10 ** 6
n1 = m._rcd_contracts(st, NOW, ["BTC", "DOGE"])
cnt1 = len(CALLS)
f = rec_file(NOW)
oi = (f["c"].get("BTC") or {}).get("oi") or {}
tk = (f["c"].get("BTC") or {}).get("tk") or {}
fd = (f["c"].get("BTC") or {}).get("fund") or {}
top = int(NOW) // HR * HR
ok(f"① the first time: hourly data paged back (≤ 15 pages each · {cnt1} requests) · open interest = column 2 · taker = [sell, buy] · funding "
   f"every 8 hours · {n1} new values", n1 > 1000 and cnt1 <= 5 * 15 + 1 + 5 and oi.get(str(top)) == 1000.0 and tk.get(str(top)) == [1.0, 1000.0]
   and fd and all(int(k) % (8 * HR) == 0 for k in fd), (n1, cnt1, list(oi.items())[:2], list(tk.items())[:1]))
ok("① a coin without a perpetual (a plain refusal) waits a week · none of its files", st["due"].get("oi:DOGE", 0) >= NOW + 7 * DAY - 1
   and "DOGE" not in f["c"], {k: v for k, v in st["due"].items() if "DOGE" in k})
mons = sorted(os.listdir(m.RCD_DIR))
ok(f"① monthly files ({mons}) · 60 days hourly + 90 days of funding ⇒ two to four months · compact (no indentation)",
   2 <= len([x for x in mons if x.startswith("record_")]) <= 4 and "\n" not in open(os.path.join(m.RCD_DIR, mons[-1]), encoding="utf-8").read(200), mons)
CALLS.clear()
n2 = m._rcd_contracts(st, NOW + 600, ["BTC"])
ok("① not due again before 12 hours ⇒ no request", n2 == 0 and not CALLS, CALLS)
CALLS.clear()
NOW2 = NOW + 12 * HR
n3 = m._rcd_contracts(st, NOW2, ["BTC"])
ok(f"① after 12 hours: ONE page per source ({len(CALLS)} requests) · only the new hours are new ({n3})",
   len(CALLS) == 5 and 0 <= n3 <= 5 * 13, (CALLS, n3))
st2 = m._rcd_state()
st2["due"], st2["last"] = {}, {}
m.RCD_BUDGET = 7
CALLS.clear()
m._rcd_contracts(st2, NOW, ["ETH", "SOL"])
ok(f"① the request budget per round ({len(CALLS)} ≤ 7 + one page) · the rest stays due for the next round",
   len(CALLS) <= 7 + 15 and any(k.endswith(":SOL") for k in ["oi:SOL"] if not st2["due"].get(k)), (len(CALLS), st2["due"]))
m.RCD_BUDGET = 10 ** 6
st3 = {"due": {}, "last": {}, "liq": {}, "cov": {}, "ctv": {}}
DOWN.add("rubik")
m._rcd_contracts(st3, NOW, ["ADA"])
DOWN.clear()
ok("① a failed answer retries after half an hour", abs(st3["due"].get("oi:ADA", 0) - (NOW + 1800)) < 1, st3["due"])

# ═══ ② liquidations
h0 = int(NOW) // HR * HR                                 # the current hour (25 minutes in)
LIQ["BTC"] = sorted([order(h0 - 2 * HR + 60 + 20 * k, "long") for k in range(150)]
                    + [order(h0 - HR + 60 + 30 * k, "short", "2") for k in range(100)]
                    + [order(h0 + 60 + 10 * k, "long") for k in range(50)], key=lambda o: -int(o["ts"]))
sl = {"due": {}, "last": {}, "liq": {}, "cov": {}, "ctv": {}}
CALLS.clear()
nl = m._rcd_liq(sl, NOW, ["BTC"])
fl = rec_file(NOW)["c"]["BTC"]["liq"]
ok(f"② the first round: 300 orders in 3 pages ⇒ per hour [long $ · short $ · count] (1 × 0.01 × 50,000 = $500 each): {fl}",
   fl.get(str(h0 - 2 * HR)) == [75000.0, 0.0, 150] and fl.get(str(h0 - HR)) == [0.0, 100000.0, 100] and fl.get(str(h0)) == [25000.0, 0.0, 50]
   and nl == 3 and sum("liquidation-orders" in c for c in CALLS) == 4, (fl, CALLS))
cov = sl["cov"].get("BTC")
ok(f"② coverage the first time: from the oldest order fetched (not before) to now: {cov}",
   cov == [[h0 - 2 * HR + 60, int(NOW)]], cov)
LIQ["BTC"] = sorted(LIQ["BTC"] + [order(h0 + 1600 + 5 * k, "short") for k in range(20)], key=lambda o: -int(o["ts"]))
T2 = NOW + 1200
m._rcd_liq(sl, T2, ["BTC"])
fl = rec_file(NOW)["c"]["BTC"]["liq"]
ok(f"② 20 minutes later: only the 20 new orders are added (nothing twice): {fl.get(str(h0))} · coverage continuous: {sl['cov']['BTC']}",
   fl.get(str(h0)) == [25000.0, 10000.0, 70] and sl["cov"]["BTC"] == [[h0 - 2 * HR + 60, int(T2)]], (fl, sl["cov"]))
import copy
LIQ["BTC"] = sorted(LIQ["BTC"] + [order(T2 + 4 * HR + k, "long") for k in range(10)], key=lambda o: -int(o["ts"]))
T3 = T2 + 5 * HR
sl2 = copy.deepcopy(sl)
m._rcd_liq(sl, T3, ["BTC"])
ok(f"② 5 hours off but the exchange still has our last order ⇒ we reached it: coverage stays continuous: {sl['cov']['BTC']}",
   sl["cov"]["BTC"] == [[h0 - 2 * HR + 60, int(T3)]], sl["cov"])
LIQ["BTC"] = [order(T2 + 4 * HR + k, "long") for k in range(9, -1, -1)]          # the exchange kept only the newest
m._rcd_liq(sl2, T3, ["BTC"])
ok(f"② 5 hours off and the exchange dropped the older orders ⇒ a gap — coverage starts again at the oldest order seen: {sl2['cov']['BTC']}",
   len(sl2["cov"]["BTC"]) == 2 and sl2["cov"]["BTC"][1] == [int(T2 + 4 * HR), int(T3)], sl2["cov"])
sl3 = copy.deepcopy(sl2)
LIQ["BTC"] = [order(T3 + 600 + k, "short") for k in range(4, -1, -1)]
m._rcd_liq(sl3, T3 + 1200, ["BTC"])
ok(f"② a quiet coin 20 minutes later (the exchange has nothing older, the last round is close) ⇒ continuous: {sl3['cov']['BTC'][-1]}",
   sl3["cov"]["BTC"][-1] == [int(T2 + 4 * HR), int(T3 + 1200)], sl3["cov"])
LIQ["ETH"] = [order(NOW - 5 - k, "long", "1", "2000") for k in range(2000)]
se = {"due": {}, "last": {}, "liq": {}, "cov": {}, "ctv": {}}
CALLS.clear()
m._rcd_liq(se, NOW, ["ETH"])
e1 = rec_file(NOW)["c"]["ETH"]["liq"]
ok(f"② the page cap (15 pages · 1,500 of 2,000 orders) ⇒ coverage only from the oldest fetched: {se['cov']['ETH']} · ETH contract 0.1 ⇒ $200 each",
   sum("liquidation-orders" in c for c in CALLS) == 15 and se["cov"]["ETH"][0][0] == int(NOW - 5 - 1499)
   and sum(v[2] for v in e1.values()) == 1500 and abs(sum(v[0] for v in e1.values()) - 1500 * 200) < 1, (se["cov"], CALLS[-1:]))
ok("② a coin without a perpetual: no contract value ⇒ retried in an hour", (lambda s_: (m._rcd_liq(s_, NOW, ["DOGE"]), s_["liq"]["DOGE"]["due"])[1])(
    {"due": {}, "last": {}, "liq": {}, "cov": {}, "ctv": {}}) == NOW + 3600)

# ═══ ③ the summary and the rows
sb = {"due": {}, "last": {"oi:BTC": 1}, "liq": {}, "cov": {"BTC": [[int(NOW - 100 * HR), int(NOW)]]}, "ctv": {}, "first": int(NOW - 60 * DAY)}
hk = int(NOW) // HR * HR - HR
pts = [("BTC", "liq", hk - k * HR, [40000.0, 60000.0, 10]) for k in range(1, 99)] + [("BTC", "liq", hk, [900000.0, 100000.0, 400])]
shutil.rmtree(m.RCD_DIR, ignore_errors=True)
m._rcd_put(pts)
sm = m._rcd_sum(sb, NOW)
x = sm["liq"]["BTC"]
ok(f"③ the summary: the last complete hour · 24 hours · the usual hour from covered hours (7 days ⇒ {x['nb']}): {x}",
   x["h"] == hk and x["cov"] and x["L"] == 900000 and x["S"] == 100000 and x["nb"] == 98 and x["mu"] == 100000 and x["c24"] == 24
   and x["d24"] == 23 * 100000 + 1000000, x)
rows = m._rcd_rows(sm, NOW)
lr = next((r for r in rows if r["k"] == "liq"), {})
rr = next((r for r in rows if r["k"] == "rcd"), {})
ok(f"③ the ⚡ row: «{lr.get('val')} · {lr.get('txt')}» flagged (×10 ≥ ×5 · ≥ $250k) · mostly long · says it isn't measured · s = 0",
   lr.get("flag") and "كبيرة الآن" in lr.get("txt", "") and "×10.0" in lr["txt"] and lr["s"] == 0 and "مراكز طويلة" in lr["sub"]
   and "لم يُقس" in lr["sub"] and lr["val"] == "$1.0 مليون", lr)
ok(f"③ the 📼 row: «{rr.get('sub', '')[:90]}…» (what is kept · since when · the folder)", rr.get("val", "").endswith("م.ب")
   and "Holy_Record" in rr.get("sub", "") and "منذ" in rr["sub"] and rr.get("txt") == "يسجّل", rr)
sb2 = dict(sb, cov={"BTC": [[int(NOW - 30 * HR), int(NOW)]]})
x2 = m._rcd_sum(sb2, NOW)["liq"]["BTC"]
r2 = next((r for r in m._rcd_rows(m._rcd_sum(sb2, NOW), NOW) if r["k"] == "liq"), {})
ok(f"③ fewer than 72 covered hours ⇒ no usual yet, not flagged: «{r2.get('txt')}» (uncovered hours are not zeros: {x2['nb']} hours)",
   x2["nb"] == 28 and not r2.get("flag") and "⏳" in r2.get("txt", ""), (x2, r2))
ok("③ an old summary (> 3 hours) ⇒ no liquidation line", not [r for r in m._rcd_rows(sm, NOW + 4 * HR) if r["k"] == "liq"])
sq = m._rcd_sum(sb, NOW)
sq["liq"]["BTC"].update(L=150000, S=100000)
rq = next((r for r in m._rcd_rows(sq, NOW) if r["k"] == "liq"), {})
ok(f"③ ×2.5 (above usual but under the bar) ⇒ not flagged: «{rq.get('txt')}»", not rq.get("flag") and "أعلى من المعتاد" in rq.get("txt", ""), rq)

# ═══ ④ the ⚡ notice
ok("④ ⚙️ its own type in the market group · 👁 the window only by default (not measured) · a plain name",
   m.AN_TY.get("liq", ("",))[2:] == ("mkt", "view") and not re.search(r"[A-Za-z]", m.AN_TY["liq"][1]), m.AN_TY.get("liq"))
s4 = {}
F1 = m._liq_facts(sm, s4, NOW, {})
F2 = m._liq_facts(sm, s4, NOW + 600, {})
f1 = (F1 or [{}])[0].get("ln", "")
ok(f"④ once per hour ⇒ «{f1[:120]}…» · the same hour again ⇒ nothing",
   len(F1) == 1 and not F2 and F1[0]["sym"] == "السوق" and F1[0]["lv"] == "view" and f1.startswith("⚡ تصفيات كبيرة في عقود البيتكوين")
   and "×10.0" in f1 and "لم يُقس" in f1 and "المشترين" in f1 and not re.search(r"[A-Za-z]", f1), F1)
ok("④ nothing for: ⛔ · under the bar · fewer than 72 hours · an old summary",
   not m._liq_facts(sm, {}, NOW, {"liq": "off"}) and not m._liq_facts(sq, {}, NOW, {}) and not m._liq_facts(m._rcd_sum(sb2, NOW), {}, NOW, {})
   and not m._liq_facts(sm, {}, NOW + 4 * HR, {}))
F3 = m._liq_facts(sm, {}, NOW, {"liq": "now"})
ok("④ 📲 when the owner chooses it", len(F3) == 1 and F3[0]["lv"] == "now", F3)
m.RCD["sum"] = sm
m.pro_view = lambda: {"ts": NOW, "pro": {"rows": []}, "mac": {"rows": []}}
m._sg_universe = lambda: []
m._sg_cidx = lambda cdb=None: {"c": {}, "c4": {}, "c1": {}}
m.sg_coins = lambda cfg=None: []
os.environ["HOLY_SIG_THREAD"] = "1"
os.makedirs(m.SG_DIR, exist_ok=True)
json.dump({"c": {}, "c4": {}, "c1": {}}, open(m.SG_CFILE, "w"))
SENT = []
m._sg_tg = lambda text, cfg: SENT.append(text) or True
m.sg_tick(now=NOW, send=True)
lg = [x for x in (m._sg_st().get("log") or []) if x.get("ty") == "liq"]
ok(f"④ the tick logs it in the window ({len(lg)}) and sends nothing (👁) · no order", len(lg) == 1 and lg[0]["st"] == "view" and not SENT and not ORD,
   (lg, SENT))

# ═══ ⑤ the skew
def opt(name, iv, F=50000.0):
    return {"instrument_name": name, "mark_iv": iv, "underlying_price": F}


def chain(exp_s, F=50000.0, ivp=60.0, ivc=50.0):
    out = []
    for K in range(30000, 80001, 1000):
        out.append(opt(f"BTC-{exp_s}-{K}-P", ivp, F))
        out.append(opt(f"BTC-{exp_s}-{K}-C", ivc, F))
    return out


def dstr(t):
    g = time.gmtime(t)
    return f"{g.tm_mday}{'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()[g.tm_mon - 1]}{g.tm_year % 100:02d}"


e7, e28, e90 = NOW + 7 * DAY, NOW + 28 * DAY, NOW + 90 * DAY
items = chain(dstr(e7), ivp=90, ivc=40) + chain(dstr(e28)) + chain(dstr(e90), ivp=80, ivc=30) + [opt("BTC-PERPETUAL", 50), opt("BTC-XX-1-P", 50)]
k_ = m._skw_calc(items, NOW)
ok(f"⑤ the expiry nearest 30 days within 14–60 (not 7 · not 90) · put 25Δ 60 − call 25Δ 50 = +10: {k_}",
   k_ and k_["skew"] == 10.0 and k_["p"] == 60.0 and k_["c"] == 50.0 and abs(k_["days"] - 28) <= 1, k_)
sm_ = []
for K in range(30000, 80001, 1000):                      # a real smile: puts dearer the further down
    sm_.append(opt(f"BTC-{dstr(e28)}-{K}-P", 50 + max(0, (50000 - K) / 1000.0)))
    sm_.append(opt(f"BTC-{dstr(e28)}-{K}-C", 50 + max(0, (K - 50000) / 2000.0)))
k2 = m._skw_calc(sm_, NOW)
ok(f"⑤ a real smile (puts rise faster below than calls above) ⇒ a positive skew interpolated between strikes: {k2}",
   k2 and 0.5 < k2["skew"] < 5 and k2["p"] > k2["c"] and 50 < k2["c"] < k2["p"] < 60, k2)
import locale
try:
    locale.setlocale(locale.LC_TIME, "ar_IQ.UTF-8")
except Exception:
    pass
ok("⑤ month names read without the computer's language (an Arabic system still parses «DEC»)", m._skw_calc(items, NOW) == k_)
ok("⑤ nothing usable ⇒ None (no number invented)", m._skw_calc([opt(f"BTC-{dstr(e7)}-50000-P", 50)], NOW) is None and m._skw_calc(None, NOW) is None)
db = {}
m._http_json = lambda url, timeout=0: {"result": items} if "get_book_summary_by_currency" in url and "currency=BTC" in url else None
ch = m._pro_skw(db, NOW)
e_ = (db.get("skw") or {}).get("BTC") or {}
ok(f"⑤ recorded daily in the pro data [skew · put · call · days]: {e_.get('d')} · Ethereum unanswered ⇒ retried in half an hour",
   ch and e_.get("d", {}).get(m._pro_dk(NOW)) == [10.0, 60.0, 50.0, k_["days"]]
   and abs(db["skw"]["ETH"]["ts"] - (NOW - m.PRO_EVERY["skw"] + 1800)) < 1, db)
rw = m._skw_rows(db)
ok(f"⑤ its row: «{rw[0]['val'] if rw else ''} · {rw[0]['txt'] if rw else ''}» · no signal · says it isn't measured and how long it is recorded",
   len(rw) == 1 and rw[0]["s"] == 0 and rw[0]["acc"] is None and rw[0]["val"] == "+10.0" and "لم يُقس" in rw[0]["sub"]
   and "يُسجَّل منذ 1 يوماً" in rw[0]["sub"], rw)
db2 = {"skw": {"BTC": {"d": {str(int(NOW) // DAY * DAY - k * DAY): [float(k % 10), 55.0, 50.0, 28] for k in range(40)}}}}
db2["skw"]["BTC"]["d"][str(int(NOW) // DAY * DAY)] = [20.0, 70.0, 50.0, 28]
rw2 = m._skw_rows(db2)
ok(f"⑤ after 30 recorded days: its place among its own days («{rw2[0]['txt']}»)", "الحماية من الهبوط أغلى من المعتاد" == rw2[0]["txt"]
   and "الأعلى في 40 يوماً" in rw2[0]["sub"], rw2)

# ═══ ⑥ the window · the guide · keeping · the round
m.RCD["sum"] = sm
P = m._pro_rows(db, {})
ks = [r["k"] for r in P["rows"]]
ok(f"⑥ the 🏦 block carries 🦋 ⚡ 📼 ({[k for k in ks if k in ('skw', 'liq', 'rcd')]}) without moving the mood (s = 0)",
   "skw" in ks and "liq" in ks and "rcd" in ks and P["n"] == 0, ks)
G = m._GUIDE
ok("⑥ the guide: complete entries for ⚡ 🦋 📼 (not measured — said plainly) · guide_audit() clean",
   all(k in G and "لم يُقس" in G[k]["meas"] or k == "rcd" for k in ("liq", "skw", "rcd")) and "Holy_Record" in G["rcd"]["calc"]
   and not m.guide_audit(), m.guide_audit())
os.makedirs(m.RCD_DIR, exist_ok=True)
for k in range(20):
    open(os.path.join(m.RCD_DIR, f"record_{time.strftime('%Y-%m', time.gmtime(int(NOW - k * 30.4 * DAY)))}.json"), "w").write("{}")
m._rcd_prune(NOW)
left = sorted(x for x in os.listdir(m.RCD_DIR) if x.startswith("record_"))
ok(f"⑥ the recorder keeps 13 months ({len(left)}: {left[0]} … {left[-1]})", len(left) == 13, left)
shutil.rmtree(m.RCD_DIR, ignore_errors=True)
m.RCD["sum"] = None
m.ticker_cfg = lambda: {"coins": ["SOL-USDT", "USDC-USDT", "XRP-USDT"]}
m._sg_universe = lambda: ["BTC-USDT", "ADA-USDT"] + [f"C{i}-USDT" for i in range(40)]
m.RCD_BUDGET = 40
LIQ.clear()
CALLS.clear()
sm9 = m.rcd_tick(NOW)
liq_c = sorted({re.search(r"instFamily=([A-Z0-9]+)-", c).group(1) for c in CALLS if "liquidation-orders" in c})
con_c = {re.search(r"instId=([A-Z0-9]+)-", c).group(1) for c in CALLS if "/rubik/" in c or "funding" in c}
ok(f"⑥ the round: liquidations for BTC · ETH · your coins ({liq_c}) · contracts within the budget ({len(con_c)} coins this round) · "
   "the stablecoin skipped · the state and the summary saved", liq_c == ["BTC", "ETH", "SOL", "XRP"] and "USDC" not in con_c
   and os.path.isfile(m.RCD_STATE) and m.rcd_sum() == sm9 and json.load(open(m.RCD_STATE, encoding="utf-8")).get("sum") == sm9, (liq_c, con_c))
m.RCD["sum"] = None
ok("⑥ after a restart the summary comes from the file (no fetching)", m.rcd_sum() == sm9)
ok("⑥ no order anywhere · no network beyond the stubs", not ORD)

shutil.rmtree(R, ignore_errors=True)
print(f"{'✅' if all(res) else '❌'} t_rec: {sum(res)}/{len(res)} (the recorder · liquidations · the options skew)")
sys.exit(0 if all(res) else 1)
