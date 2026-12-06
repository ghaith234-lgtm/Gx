# 🔀🪙 شبكة عملتين — the second coin's profit in the coin books + the map by «الربح يذهب إلى» (p193 · v3.36.96):
#   python3 devtests/pair/t_pair_books.py [Holy_Dashboard.pyw] [-q]
#   A throw-away root (fake keys · no network · nothing launched). The engine's own state is written by hand (swaps · daily · daily_other ·
#   profit_other · last_trade) for: XLM-XRP «نصفان» (three days of sales) · SOL-XRP «الثانية» · LINK-XRP «الرئيسية» · ADA-XRP «الدولار».
#   · 🪙 the coin ledger: the second coin on its own day (the past days too) · once — a second pass books nothing · a new share is added
#     (only the increase) · never negative · the main coin as before · its total = the sum of its days · per bot «pair_o»
#   · 🪙 «ربح تداول العملات»: a row of its own «XLM · 🔀 شبكة عملتين» (live · its days · its sales count) beside the XRP row · the coins
#   · 🧹 «بداية جديدة للحسابات»: the past days go, nothing booked again · a bot whose engine has days before the start: only from the start
#   · 🔗 the link audit (🪙 العملات): the second coin checked against the engine's day number — no ❌ · a share not booked ⇒ ❌ · a sale
#     younger than 3 minutes waits (no ❌) · 🧮 books_audit: no ❌
#   · 🗺️ the map: no dollar line / «💵 اليوم» for a coin-profit pair bot · its node carries «الربح يذهب إلى» and both days · the dollar
#     one keeps its line · 📄 the report's map: «اليوم +… XRP · +… XLM»
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time, urllib.request
from datetime import datetime, timedelta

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
R = tempfile.mkdtemp(prefix="t_pairbooks_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
json.dump({"port": 8098}, open(os.path.join(R, "dashboard_config.json"), "w"))
json.dump({"wallets": [{"name": "main", "api": "devtests-a", "sec": "devtests-s", "pass": "devtests-p"}]}, open(os.path.join(R, "monitor_config.json"), "w"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_pairbooks", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_pairbooks", ld))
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
d1 = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
d2 = (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d")
t_of = lambda d, h: datetime.strptime(d, "%Y-%m-%d").timestamp() + h * 3600
near = lambda a, b, e=1e-9: abs(float(a or 0) - float(b or 0)) <= e


def mk_pair(name, sym, pt, sells, other, extra=None):
    """sells = [(t, j, profit_main)] · other = {day: kept} (the engine's daily_other)"""
    d = os.path.join(R, name)
    os.makedirs(d)
    o, mn = sym.split("-")
    json.dump(dict(KEYS, symbol=sym, bot_type="grid_pair", bridge="USDT", main_value=20.0, grid_percentage=0.02, down_levels=3, up_levels=2,
                   profit_to=pt, forced_base_ratio=75.0, fee_rate=0.001, is_demo=False), open(os.path.join(d, f"config_{sym}.json"), "w"))
    sw = [{"t": round(t, 1), "kind": "sell", "j": j, "sold": 10.0, "got": 4.0, "profit": p} for t, j, p in sells]
    st = {"pair": {"other": o, "main": mn, "bridge": "USDT", "r0": 0.4, "g": 0.02, "mv": 20.0, "dn": 3, "up": 2, "fee": 0.001, "cap": 0.002,
                   "capb": 0.0005, "pt": pt, "born": now - 4 * 86400}, "slots": {}, "main_book": 60.0, "main_start": 60.0, "other_start": 100.0,
          "other_book": 100.0, "usd_dust": 0.0, "usd_booked": 0.0, "swaps": sw, "ratio": 0.4, "px_main": 2.0, "px_other": 0.8,
          "current_price": 0.4, "op": None}
    st["daily"] = {}
    for t, j, p in sells:
        st["daily"][day_of(t)] = round(st["daily"].get(day_of(t), 0.0) + p, 12)
    st["total_profit"] = round(sum(p for _t, _j, p in sells), 12)
    st["daily_other"] = dict(other)
    st["profit_other"] = round(sum(other.values()), 12)
    if sells:
        st["last_trade"] = {"side": "sell", "profit": sells[-1][2], "kept": other.get(day_of(sells[-1][0]), 0.0), "ts": sells[-1][0], "n": len(sells)}
    st.update(extra or {})
    json.dump(st, open(os.path.join(d, f"grid_state_{sym}.json"), "w"))
    return d, st


def save_st(d, sym, st):
    json.dump(st, open(os.path.join(d, f"grid_state_{sym}.json"), "w"))


t_now_old = now - 900                                    # today's sale: 15 minutes old (not «fresh»)
if day_of(t_now_old) != today:
    t_now_old = now - 1
pdh, sth = mk_pair("pair_xlm_half1", "XLM-XRP", "half",
                   [(t_of(d2, 10), 0, 0.30), (t_of(d1, 11), 1, 0.20), (t_now_old, -1, 0.15)], {d2: 0.4, d1: 0.3, today: 0.2})
pdo, sto = mk_pair("pair_sol_other1", "SOL-XRP", "other", [(t_now_old - 30, 0, 0.0)], {today: 0.01})
pdm, stm = mk_pair("pair_link_main1", "LINK-XRP", "main", [(t_now_old - 60, 0, 0.5)], {})
pdu, stu = mk_pair("pair_ada_usd1", "ADA-XRP", "usd", [(t_now_old - 90, 0, 0.0)], {},
                   {"profit_usd": 0.62, "daily_usd": {today: 0.62}})
stu["swaps"][0]["usd"] = 0.62
save_st(pdu, "ADA-XRP", stu)
B = m.bot_dirs()
K = {b["symbol"]: os.path.relpath(b["dir"], m.ROOT) for b in B.values()}
kh, ko, km, ku = K["XLM-XRP"], K["SOL-XRP"], K["LINK-XRP"], K["ADA-XRP"]
cl_ = lambda: m.load_json(m.COIN_LEDGER) or {}
ct_ = lambda: m.load_json(m.COINTR_FILE) or {}
pairv = lambda c, d, b: float((((c.get("daily") or {}).get(d) or {}).get(b) or {}).get("pair") or 0)

# ── 🪙 the coin ledger
m.ledger_tick()                                          # (the dollar ledger: the «الدولار» bot's sale — for the link audit below)
m.coin_ledger_tick()
C1 = cl_()
ok("🪙 the coin ledger: XLM («نصفان») on each of its own days — the past days too (0.4 · 0.3 · 0.2)",
   near(pairv(C1, d2, "XLM"), 0.4) and near(pairv(C1, d1, "XLM"), 0.3) and near(pairv(C1, today, "XLM"), 0.2), C1.get("daily"))
ok("🪙 … SOL («الثانية») today 0.01 · LINK («الرئيسية») has no second coin · ADA («الدولار») has none",
   near(pairv(C1, today, "SOL"), 0.01) and not any((r.get("LINK") or {}).get("pair") for r in (C1.get("daily") or {}).values())
   and not any((r.get("ADA") or {}).get("pair") for r in (C1.get("daily") or {}).values()), C1.get("daily"))
ok("🪙 … the main coin (XRP) as before: every sale's profit on its day (0.30 · 0.20 · 0.15 + 0.5) — a zero-profit sale books nothing",
   near(pairv(C1, d2, "XRP"), 0.30) and near(pairv(C1, d1, "XRP"), 0.20) and near(pairv(C1, today, "XRP"), 0.65), C1.get("daily"))
ok("🪙 … the totals: XLM 0.9 · SOL 0.01 · XRP 1.15 — per bot «pair_o» (XLM-XRP 0.9) beside «pair» (0.65)",
   near((C1.get("total_pair") or {}).get("XLM"), 0.9) and near((C1.get("total_pair") or {}).get("SOL"), 0.01)
   and near((C1.get("total_pair") or {}).get("XRP"), 1.15) and near((C1.get("bots") or {}).get(kh, {}).get("pair_o"), 0.9)
   and near((C1.get("bots") or {}).get(kh, {}).get("pair"), 0.65), (C1.get("total_pair"), C1.get("bots")))
jr = [json.loads(x) for x in open(m.JOURNAL_FILE, encoding="utf-8") if "ربح بالعملة الثانية" in x] if os.path.exists(getattr(m, "JOURNAL_FILE", "")) else None
if jr is not None:
    ok("🪙 … one journal line per booked share (XLM ×3 · SOL ×1)", len(jr) == 4, len(jr))
m.coin_ledger_tick()
m.coin_ledger_tick()
C2 = cl_()
ok("🪙 a second and third pass book nothing (the same days, the same totals)", C2.get("daily") == C1.get("daily") and C2.get("total_pair") == C1.get("total_pair"),
   (C2.get("daily"), C2.get("total_pair")))
sth["daily_other"][today] = 0.25
sth["profit_other"] = 0.95
save_st(pdh, "XLM-XRP", sth)
m.coin_ledger_tick()
C3 = cl_()
ok("🪙 a new share today (0.2 → 0.25): only the increase is added (today 0.25 · total 0.95) — the past days untouched",
   near(pairv(C3, today, "XLM"), 0.25) and near((C3.get("total_pair") or {}).get("XLM"), 0.95) and near(pairv(C3, d2, "XLM"), 0.4)
   and near(pairv(C3, d1, "XLM"), 0.3), (C3.get("daily"), C3.get("total_pair")))
ok("🪙 … the booked map follows the engine's days exactly", (C3.get("pair_o") or {}).get(kh) == {d2: 0.4, d1: 0.3, today: 0.25}, C3.get("pair_o"))
tot = {}
for row in (C3.get("daily") or {}).values():
    for b0, e in row.items():
        tot[b0] = tot.get(b0, 0.0) + float((e or {}).get("pair") or 0)
ok("🪙 … the total = the sum of the days for every coin", all(near(tot.get(k2), (C3.get("total_pair") or {}).get(k2)) for k2 in set(tot) | set(C3.get("total_pair") or {})),
   (tot, C3.get("total_pair")))
neg = [(d, b0) for d, row in (C3.get("daily") or {}).items() for b0, e in row.items() if float((e or {}).get("pair") or 0) < -1e-12]
ok("🪙 … never a negative share", not neg, neg)
cp = m.coins_period(today, today)
ok("🪙 «الربح المحرر بالعملات» of today: XLM 0.25 · SOL 0.01 · XRP 0.65 (by «شبكة عملتين»)",
   near((cp.get("XLM") or {}).get("pair"), 0.25) and near((cp.get("SOL") or {}).get("pair"), 0.01) and near((cp.get("XRP") or {}).get("pair"), 0.65), cp)
av = m.alltime_view() or {}
ok("📈 the all-time coins include XLM 0.95 and SOL 0.01", near((av.get("coins") or {}).get("XLM"), 0.95) and near((av.get("coins") or {}).get("SOL"), 0.01),
   av.get("coins"))

# ── 🪙 «ربح تداول العملات»
T1 = ct_()
kho = kh + "|o"
ok("🪙 «ربح تداول العملات»: a row of its own for XLM («البوت|o») on each day — 0.4 · 0.3 · 0.25 — in XLM",
   all(near(((T1.get("daily") or {}).get(d) or {}).get(kho, {}).get("q"), v) and ((T1.get("daily") or {}).get(d) or {}).get(kho, {}).get("b") == "XLM"
       for d, v in ((d2, 0.4), (d1, 0.3), (today, 0.25))), T1.get("daily"))
ok("🪙 … its meta names its bot (pk) and its coin", (T1.get("bots") or {}).get(kho) == {"sym": "XLM-XRP", "type": "grid_pair", "b": "XLM", "pk": kh},
   (T1.get("bots") or {}).get(kho))
ok("🪙 … its sales count: one sale on each day", all(int((((T1.get("daily") or {}).get(d) or {}).get(kho) or {}).get("c") or 0) == 1 for d in (d2, d1, today)),
   T1.get("daily"))
ok("🪙 … the XRP row (the main coin) as before: 0.30 · 0.20 · 0.15",
   all(near(((T1.get("daily") or {}).get(d) or {}).get(kh, {}).get("q"), v) for d, v in ((d2, 0.30), (d1, 0.20), (today, 0.15))), T1.get("daily"))
P = m.coin_trade_period("0000-00-00", "9999-99-99")
row = next((x for x in P["bots"] if x["k"] == kho), None)
ok("🪙 … the period: «XLM · 🔀 شبكة عملتين» — live (not «محذوف») · total 0.95 · 3 active days",
   row is not None and row["name"].startswith("XLM · ") and "شبكة عملتين" in row["name"] and "محذوف" not in row["name"] and row["live"]
   and near(row["t"], 0.95) and row["act"] == 3, row)
ok("🪙 … the coins: XLM 0.95 · SOL 0.01 · XRP 1.15", near(P["coins"].get("XLM"), 0.95) and near(P["coins"].get("SOL"), 0.01) and near(P["coins"].get("XRP"), 1.15),
   P["coins"])
# 📊 v3.37.4 (the owner 06-12: «التقرير اريد اضيف بيها لربح العملات»): the generated report (the same text goes to Telegram) carries
#    «🪙 ربح تداول العملات» of its period (weekly = the 7 full days before today ⇒ XLM 0.4 + 0.3) and of all time (XLM 0.95)
import re as _re
def md_ok(t):
    t = _re.sub(r"`[^`]*`", "", _re.sub(r"\\[_*`\[]", "", t))
    return t.count("`") == 0 and t.count("*") % 2 == 0 and t.count("_") % 2 == 0
RW = m.build_report("weekly")
sec = RW.split("🪙 *ربح تداول العملات*", 1)[1].split("━━━━━━━━━━━━━━━", 1)[0] if "🪙 *ربح تداول العملات*" in RW else ""
ok("📊 the weekly report: «🪙 ربح تداول العملات» · XLM +0.7 (two days) from «شبكة عملتين» · XRP from its bots",
   bool(_re.search(r"▫️ \*XLM\*: `\+0\.7` · شبكة عملتين", sec)) and "▫️ *XRP*:" in sec and "لا يدخل في أرقام الدولار" in sec, sec or RW[-900:])
ok("📊 … all time at its end: «🪙 إجمالي ربح تداول العملات» XLM +0.95", bool(_re.search(r"🪙 إجمالي ربح تداول العملات: .*`\+0\.95` XLM", RW)), RW[-500:])
ok("📊 … valid Telegram Markdown (bot folders escaped · stars and code balanced)", md_ok(RW), RW[-1200:])
m.coin_ledger_tick()
ok("🪙 … another pass books nothing", ct_().get("daily") == T1.get("daily"), ct_().get("daily"))
nolink = [x for x in P["bots"] if x["k"] in (km + "|o", ku + "|o")]
ok("🪙 … no second-coin row for «الرئيسية» / «الدولار» bots with no second-coin profit", not nolink, nolink)

# ── 🔗 the link audit · 🧮 books_audit
la = m.link_audit(force=True) or {}
err = [c for c in (la.get("checks") or []) if c.get("lv") == "err"]
s6 = [c for c in (la.get("checks") or []) if c.get("sec") == "🪙 العملات"]
ok("🔗 the link audit: no ❌", not err, err[:6])
ok("🔗 … 🪙 العملات checks XLM and SOL of «شبكة عملتين» (= the engine's day)", any(c["t"].startswith("XLM · شبكة عملتين") and c["ok"] for c in s6)
   and any(c["t"].startswith("SOL · شبكة عملتين") and c["ok"] for c in s6), s6)
sth["daily_other"][today] = 0.3                          # the engine kept more — the dashboard did not book it yet (15 minutes old)
sth["last_trade"]["ts"] = now - 900
save_st(pdh, "XLM-XRP", sth)
la2 = m.link_audit(force=True) or {}
bad = [c for c in (la2.get("checks") or []) if c.get("lv") == "err" and c.get("t", "").startswith("XLM")]
ok("🔗 … a share not booked (older than 3 minutes) ⇒ ❌ «صفقة لم تُقيَّد»", bad and "لم تُقيَّد" in bad[0]["d"], la2.get("checks"))
sth["last_trade"]["ts"] = now - 20
save_st(pdh, "XLM-XRP", sth)
la3 = m.link_audit(force=True) or {}
bad3 = [c for c in (la3.get("checks") or []) if c.get("lv") == "err"]
ok("🔗 … the same share from a sale 20 seconds old waits for the ledger (no ❌)", not bad3, bad3[:4])
m.coin_ledger_tick()
la4 = m.link_audit(force=True) or {}
ok("🔗 … booked ⇒ no ❌ again", not [c for c in (la4.get("checks") or []) if c.get("lv") == "err"],
   [c for c in (la4.get("checks") or []) if c.get("lv") == "err"][:4])
BA = m.books_audit() or {}
bae = [c for c in (BA.get("checks") or []) if not c.get("ok") and c.get("level") not in ("info", "warn")]
ok("🧮 books_audit: no ❌ (the coin ledger total = the sum of the days)", not bae, bae[:4])

# ── 🗺️ the map
fv = m.flow_view()
nodes = {x["key"]: x for w in fv.get("wallets") or [] for x in w.get("bots") or []}
nh, no, nm_, nu = nodes.get(kh) or {}, nodes.get(ko) or {}, nodes.get(km) or {}, nodes.get(ku) or {}
ok("🗺️ the map: a coin-profit pair bot has no dollar flow and no coin handoff («نصفان» · «الثانية» · «الرئيسية»)",
   nh and not nh.get("usd") and not nh.get("coin") and not no.get("usd") and not nm_.get("usd"), (nh, no, nm_))
ok("🗺️ … no dollar line from them to «📥 الربح المحرر»", not [ln for ln in fv.get("lines") or [] if ln["from"] in ("b:" + kh, "b:" + ko, "b:" + km)],
   [ln for ln in fv.get("lines") or [] if ln["from"].startswith("b:")])
ok("🗺️ … its node: the main coin as its coin · «الربح يذهب إلى» · today's XRP and XLM · the totals",
   nh.get("base") == "XRP" and (nh.get("pair") or {}).get("pt") == "half" and (nh.get("pair") or {}).get("mn") == "XRP" and (nh.get("pair") or {}).get("o") == "XLM"
   and near(nh["pair"].get("m"), 0.15) and near(nh["pair"].get("x"), 0.3) and near(nh["pair"].get("tm"), 0.65) and near(nh["pair"].get("tx"), 0.95), nh)
ok("🗺️ … «الدولار» keeps its dollar flow and its line", nu.get("usd") and (nu.get("pair") or {}).get("pt") == "usd"
   and any(ln["from"] == "b:" + ku and ln["k"] == "usd" for ln in fv.get("lines") or []), (nu, [ln for ln in fv.get("lines") or [] if ln["from"] == "b:" + ku]))
ok("🗺️ … the day parts by the choice (the Python twin of pairDay)",
   m._pair_day_parts(0.15, 0.3, "XRP", "XLM", "half") == [(0.15, "XRP"), (0.3, "XLM")] and m._pair_day_parts(0.0, 0.01, "XRP", "SOL", "other") == [(0.01, "SOL")]
   and m._pair_day_parts(0.5, 0.0, "XRP", "LINK", "main") == [(0.5, "XRP")] and m._pair_day_parts(0.5, 0.2, "XRP", "LINK", "main") == [(0.5, "XRP"), (0.2, "LINK")]
   and m._pair_day_parts(0.0, 0.0, "XRP", "SOL", "other") == [(0.0, "SOL")])
svg = m._rep_map_svg(fv) or ""
ok("📄 the report's map: «اليوم +0.15 XRP · +0.3 XLM» for «نصفان» — not a dollar day", "+0.15 XRP" in svg and "+0.3 XLM" in svg, svg[:3000])

# ── 🧹 «بداية جديدة للحسابات»
before = cl_()
m.books_fresh_start()
C5 = cl_()
ok("🧹 «بداية جديدة للحسابات»: the past days go · today stays (XLM 0.3 · XRP 0.65) · the totals = today",
   set(C5.get("daily") or {}) == {today} and near(pairv(C5, today, "XLM"), 0.3) and near((C5.get("total_pair") or {}).get("XLM"), 0.3)
   and near((C5.get("total_pair") or {}).get("XRP"), 0.65), (C5.get("daily"), C5.get("total_pair")))
m.coin_ledger_tick()
C6 = cl_()
ok("🧹 … the next passes book nothing again (no past day comes back)", C6.get("daily") == C5.get("daily") and C6.get("total_pair") == C5.get("total_pair"),
   (C6.get("daily"), C6.get("total_pair")))
T6 = ct_()
ok("🧹 … «ربح تداول العملات» too: only today, its XLM row 0.3", set(T6.get("daily") or {}) == {today} and near(((T6.get("daily") or {}).get(today) or {}).get(kho, {}).get("q"), 0.3),
   T6.get("daily"))
pdn, stn = mk_pair("pair_dot_half2", "DOT-XRP", "half", [(t_of(d1, 9), 0, 0.1), (t_now_old - 120, 1, 0.05)], {d1: 0.7, today: 0.6})
kn = os.path.relpath(pdn, m.ROOT)
m.coin_ledger_tick()
C7, T7 = cl_(), ct_()
ok("🧹 … a bot whose engine has days before the start: only today is booked (DOT 0.6 · not yesterday's 0.7)",
   near(pairv(C7, today, "DOT"), 0.6) and not pairv(C7, d1, "DOT") and near((C7.get("total_pair") or {}).get("DOT"), 0.6)
   and near(((T7.get("daily") or {}).get(today) or {}).get(kn + "|o", {}).get("q"), 0.6) and d1 not in (T7.get("daily") or {}), (C7.get("daily"), T7.get("daily")))
m.coin_ledger_tick()
ok("🧹 … and yesterday never comes later either", cl_().get("daily") == C7.get("daily") and ct_().get("daily") == T7.get("daily"))

# ── 🗑️ a deleted bot: its second-coin row stays, named «(محذوف)»
shutil.rmtree(pdo)
P2 = m.coin_trade_period("0000-00-00", "9999-99-99")
ro = next((x for x in P2["bots"] if x["k"] == ko + "|o"), None)
ok("🗑️ a deleted bot: its SOL row stays («(محذوف)» · not live)", ro is not None and "محذوف" in ro["name"] and not ro["live"], ro)

n_ok = sum(RES)
print(f"{'✅' if n_ok == len(RES) else '❌'} t_pair_books: {n_ok}/{len(RES)}", flush=True)
shutil.rmtree(R, ignore_errors=True)
sys.exit(0 if n_ok == len(RES) else 1)
