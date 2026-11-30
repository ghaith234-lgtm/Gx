# 🏦 v3.36.88 — the US spot ETFs' daily net flows (the owner 30-11: «هل هناك مؤشرات لصناديق etf»). A closed folder; the Farside pages are
#   served from here (a table shaped like the real one — ci/news_check.py read it from the program) · no network:
#   ① the table read right: «(569.7)» = −569.7 · «1,234.5» = 1234.5 · the total / average rows left out · days in UTC in any time zone
#   ② the newest day still 0.0 (not published yet) is left out · it comes in when published · the history adds up · every 3 hours only
#   ③ 🌐 the market: «صناديق البيتكوين الأمريكية (ETF)» — the last day (−389 مليون $ · خروج) and the last 5 days · not in the general mood ·
#      no accuracy claimed · a table that stopped 6 days ago is not shown · a guide entry for each fund
#   ④ the strip shows it as a sentence · a source that fails changes nothing
#   python3 devtests/t_etf.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


def page(rows):
    tr = "".join(f"<tr><td><span class=\"tabletext\">{d}</span></td><td>12.0</td><td>{v}</td></tr>" for d, v in rows)
    return (f"<html><body><table class=\"etf\"><tr><th>Date</th><th>IBIT</th><th>Total</th></tr>{tr}"
            "<tr><td>Total</td><td>1</td><td>55,000.1</td></tr><tr><td>Average</td><td>1</td><td>(12.5)</td></tr></table></body></html>").encode()


os.environ["TZ"] = "Asia/Baghdad"
time.tzset()
R = tempfile.mkdtemp(prefix="t_etf_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": []}, open(os.path.join(R, "monitor_config.json"), "w"))
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_etf", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_etf", ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    import calendar
    now = calendar.timegm((2026, 11, 30, 18, 0, 0))
    D = lambda d, mo=11: calendar.timegm((2026, mo, d, 0, 0, 0))
    PAGES = {"btc": [("21 Nov 2026", "120.5"), ("24 Nov 2026", "(231.4)"), ("25 Nov 2026", "(453.0)"), ("26 Nov 2026", "1,234.5"),
                     ("27 Nov 2026", "(389.0)"), ("30 Nov 2026", "0.0")],
             "eth": [("24 Nov 2026", "(64.1)"), ("25 Nov 2026", "(68.5)"), ("27 Nov 2026", "(69.4)")],
             "sol": [("20 Nov 2026", "0.7"), ("21 Nov 2026", "0.0"), ("23 Nov 2026", "(3.8)")]}
    ASK = []

    def fake(u, timeout=25):
        ASK.append(u)
        k = u.rstrip("/").rsplit("/", 1)[-1]
        return page(PAGES[k]) if k in PAGES else None
    m._pro_bytes = fake
    d = m._etf_parse(page(PAGES["btc"]))
    ok("① the table read right: «(453.0)» = −453 · «1,234.5» = 1234.5 · days at 00:00 UTC (the computer is at +3) · the total and average rows left out",
       d.get(str(D(25))) == -453.0 and d.get(str(D(26))) == 1234.5 and d.get(str(D(21))) == 120.5 and len(d) == 6 and all(int(k) % 86400 == 0 for k in d), d)
    db = {}
    ch = m._mkt_etf(db, now)
    e = db.get("etf") or {}
    ok("② the newest day still 0.0 (not published yet) is left out · the other funds read too · only Farside's public pages asked (no key)",
       ch and str(D(30)) not in e.get("btc", {}) and e["btc"][str(D(27))] == -389.0 and len(e["eth"]) == 3 and len(e["sol"]) == 3
       and e["sol"][str(D(21))] == 0.0 and all(u.startswith("https://farside.co.uk/") for u in ASK), e)
    n0 = len(ASK)
    ok("② every 3 hours only (no request an hour later)", not m._mkt_etf(db, now + 3600) and len(ASK) == n0)
    PAGES["btc"] = [("27 Nov 2026", "(389.0)"), ("30 Nov 2026", "(150.0)"), ("1 Dec 2026", "0.0")]
    m._mkt_etf(db, now + 3 * 3600 + 5)
    ok("② when published it comes in · the history adds up (the old days stay)", e["btc"].get(str(D(30))) == -150.0 and e["btc"].get(str(D(21))) == 120.5
       and str(D(1, 12)) not in e["btc"], sorted(e["btc"]))
    V = m._mkt_build({"etf": e}, now + 3 * 3600 + 10)
    rb = next((r for r in V["rows"] if r["k"] == "etf_btc"), None)
    ok(f"③ 🌐 the market: «{rb and rb['name']}: {rb and rb['txt']} {rb and rb['val']}» · «{rb and rb['sub']}»",
       rb and rb["name"] == "صناديق البيتكوين الأمريكية (ETF)" and rb["val"] == "−150 مليون $" and rb["txt"] == "خروج" and rb["s"] == -1
       and rb["sub"] == "آخر يوم منشور 30-11 · آخر 5 أيام: دخول 11 مليون $" and rb["acc"] is None and "لم تُقس" in rb["what"], rb)
    ok("③ not in the general mood (a fact, not a forecast) · Solana's table stopped 7 days before ⇒ not shown · Ethereum shown",
       V["n"] == 0 and not any(r["k"] == "etf_sol" for r in V["rows"]) and any(r["k"] == "etf_eth" for r in V["rows"]), [r["k"] for r in V["rows"]])
    ok("③ a guide entry for each fund (the guide's own check finds nothing missing)", not m.guide_audit() and all(("etf_" + a) in m._GUIDE for a in ("btc", "eth", "sol")),
       m.guide_audit())
    m.mkt_view = lambda: V
    m._sg_st = lambda: {}
    m._pro_db = lambda: {}
    I = m.tape_items(now)
    ti = [x["t"] + " " + str(x.get("v")) for x in I if x["k"] == "m:etf_btc"]
    ok(f"④ the strip: «{ti[0] if ti else ''}»", ti and ti[0] == "صناديق البيتكوين الأمريكية (ETF): خروج −150 مليون $", ti)
    db2 = {"etf": json.loads(json.dumps(e))}
    m._pro_bytes = lambda u, timeout=25: None
    m._mkt_etf(db2, now + 10 * 3600)
    ok("④ a source that fails changes nothing (the saved days stay)", db2["etf"]["btc"] == e["btc"])
finally:
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_etf: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
