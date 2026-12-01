# ⚡ v3.36.89 — the early signals (the owner 01-12: «وابدي بالاشارات المبكرة»). A closed folder; Polymarket, OKX and Binance are served
#   from here, shaped like the real answers (ci/news_check.py read them from a program) · no network:
#   ① 🎲 prediction markets: the events on our topics with the most trading — not the price-target bets · not the ones with little trading ·
#      not off-topic · each market's «yes» share · the change shows only after a day of recording
#   ② a jump of 15 points or more in a day ⇒ ONE notice per event per day (its two opposite choices move together) · the share now and
#      a day before · the day's trading · «not a forecast of the dashboard»
#   ③ 📣 listings and delistings: one that names your coin (your bots' · your strip's) ⇒ a notice · a delisting of your coin ⇒ urgent
#      (beyond the daily cap and the quiet hours) · a pair in another currency only ⇒ not urgent · the others ⇒ the window only
#   ④ the first start sends nothing · the news' daily cap is shared · quiet hours · switched off ⇒ none · the window's data (your coins
#      first) · the strip · only the listed public endpoints asked
#   python3 devtests/t_early.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


def mk(i, label, p):
    return {"id": i, "groupItemTitle": label, "question": label, "outcomes": "[\"Yes\", \"No\"]", "outcomePrices": json.dumps([str(p), str(round(1 - p, 4))]),
            "active": True, "closed": False}


R = tempfile.mkdtemp(prefix="t_early_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": []}, open(os.path.join(R, "monitor_config.json"), "w"))
    for sym in ("SUI-USDT", "XRP-USDT"):
        d = os.path.join(R, sym.split("-")[0].lower())
        os.makedirs(d)
        json.dump({"symbol": sym, "bot_type": "grid"}, open(os.path.join(d, f"config_{sym}.json"), "w"))
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_early", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_early", ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    m.save_app_cfg(dict(m.app_cfg(), ticker_coins=["SOL", "BTC"]))
    now = time.mktime(time.localtime()[:3] + (10, 0, 0, 0, 0, -1))
    PM = {"fed": [("1", "No change", 0.68), ("2", "25 bps decrease", 0.30)], "etf": [("3", "Will the SEC approve a spot XRP ETF by June?", 0.40)]}

    def pm():
        return [{"id": "e1", "title": "Fed Decision in December?", "slug": "fed-decision-in-december", "volume24hr": 6279709,
                 "markets": [mk(i, l, p) for i, l, p in PM["fed"]]},
                {"id": "e2", "title": "What price will Bitcoin hit in 2026?", "slug": "btc-price", "volume24hr": 2129582, "markets": [mk("9", "↑ 150,000", 0.2)]},
                {"id": "e3", "title": "Bitcoin above ___ on December 1?", "slug": "btc-above", "volume24hr": 266960, "markets": [mk("8", "90,000", 0.99)]},
                {"id": "e4", "title": "Spot XRP ETF approved by June 30?", "slug": "xrp-etf", "volume24hr": 210000, "markets": [mk(i, l, p) for i, l, p in PM["etf"]]},
                {"id": "e5", "title": "Fed rate cut in March?", "slug": "fed-march", "volume24hr": 9000, "markets": [mk("7", "Yes", 0.5)]},
                {"id": "e6", "title": "Super Bowl winner 2027", "slug": "sb", "volume24hr": 900000, "markets": [mk("6", "Team A", 0.3)]}]
    OKX = {"announcements-new-listings": [("OKX to list Blue Fin (BLUE) for spot trading", "https://www.okx.com/help/a1", now - 3600)],
           "announcements-delistings": [("OKX to delist DORA, ICX and ELF spot trading pairs", "https://www.okx.com/help/d0", now - 7200)]}
    BIN = {"48": [("Binance Will List Kite (KITE) with Seed Tag Applied", "abc111", now - 5000)], "161": []}
    ASK = []

    def okx_pub(path):
        ASK.append("okx:" + path)
        t = path.split("annType=")[1]
        return {"code": "0", "data": [{"details": [{"annType": t, "title": ti, "url": u, "pTime": str(int(ts * 1000))} for ti, u, ts in OKX[t]], "totalPage": "1"}]}

    def http_json(u, timeout=12, **k):
        ASK.append(u)
        if u == m.EARLY_PM_URL:
            return pm()
        if "binance.com" in u:
            c = u.split("catalogId=")[1].split("&")[0]
            return {"code": "000000", "data": {"catalogs": [{"catalogId": int(c), "articles": [{"id": 1, "code": cd, "title": ti, "releaseDate": int(ts * 1000)}
                                                                                                for ti, cd, ts in BIN[c]]}]}}
        return None
    m._okx_pub, m._http_json = okx_pub, http_json
    SENT = []
    m.tg_send = lambda t, **k: SENT.append(t) or True
    m.sg_cfg = lambda: {"quiet": None}
    m.time.sleep = lambda s: None
    ok(f"your coins = your bots' + your strip's: {sorted(m._early_mine())}", m._early_mine() == {"SUI", "XRP", "SOL", "BTC"})
    o0 = m.early_tick(now)
    V = m.early_view()
    ok("① 🎲 the events on our topics with the most trading: the Fed decision · the XRP ETF — not «what price will Bitcoin hit» / «above ___» · not the "
       "one with little trading · not the Super Bowl", [e["ti"] for e in V["pm"]] == ["Fed Decision in December?", "Spot XRP ETF approved by June 30?"]
       and V["pm"][0]["ln"] == "https://polymarket.com/event/fed-decision-in-december", [e["ti"] for e in V["pm"]])
    ok("① each market's «yes» share · the change shows only after a day of recording", V["pm"][0]["mk"][0]["p"] == 0.68 and V["pm"][0]["mk"][0]["d"] is None
       and not V["pm"][0]["jump"], V["pm"][0]["mk"])
    ok("④ the first start sends nothing (what is already there)", o0 == [] and not SENT, SENT)
    for k in range(1, 24):                                         # كل نصف ساعة… هنا كل ساعة لمدة يوم
        PM["fed"] = [("1", "No change", 0.68 - 0.011 * k), ("2", "25 bps decrease", 0.30 + 0.011 * k)]
        m.early_tick(now + k * 3600)
    t = SENT[-1] if SENT else ""
    ok(f"② a jump of 15 points or more in a day (here 24 at the first check a day later) ⇒ ONE notice for the event (not one per choice): «{t[:150]}»",
       len(SENT) == 1 and t.startswith("⚡ إشارة مبكرة — 🎲 أسواق التوقعات") and "«Fed Decision in December?» · «25 bps decrease»: 5" in t
       and "(كان 30% قبل يوم)" in t and "6.3 مليون $" in t and "ليست توقّعاً من اللوحة" in t, SENT)
    m.early_tick(now + 23 * 3600 + 1900)
    ok("② … not again the same day", len(SENT) == 1, SENT)
    OKX["announcements-delistings"].append(("OKX to delist SUI, ZEUS and ELF spot trading pairs", "https://www.okx.com/help/d1", now + 24 * 3600))
    OKX["announcements-delistings"].append(("OKX to delist XRP/EUR spot trading pair", "https://www.okx.com/help/d2", now + 24 * 3600 + 60))
    BIN["48"].append(("Binance Will List Solana Name Service (SOL) and Something Else", "abc222", now + 24 * 3600 + 120))
    m.save_app_cfg(dict(m.app_cfg(), news_cap=2))
    _h = time.localtime(now + 24 * 3600 + 1000).tm_hour
    m.sg_cfg = lambda: {"quiet": [_h, (_h + 2) % 24]}
    m.early_tick(now + 24 * 3600 + 1000)
    urg = [x for x in SENT if x.startswith("⛔")]
    ok(f"③ in the quiet hours: the delisting of your coin SUI ⇒ urgent, sent all the same: «{(urg or [''])[0][:120]}»",
       len(urg) == 1 and "شطب يذكر عملتك SUI" in urg[0] and "OKX: OKX to delist SUI" in urg[0] and "اللوحة لا تغيّر شيئاً وحدها" in urg[0] and len(SENT) == 2, SENT)
    m.sg_cfg = lambda: {"quiet": None}
    m.early_tick(now + 24 * 3600 + 3000)
    ok("③ the XRP/EUR pair only ⇒ a notice that is not urgent · the quiet hours held it, so it waits no more (seen) — the Binance SOL listing too",
       not any("XRP" in x and x.startswith("⛔") and "عاجل" in x for x in SENT), SENT[-2:])
    BIN["48"].append(("Binance Will List Ripple Test (XRP) Pairs", "abc333", now + 25 * 3600))
    OKX["announcements-new-listings"].append(("OKX to list SUI perpetual for margin", "https://www.okx.com/help/a2", now + 25 * 3600 + 30))
    OKX["announcements-new-listings"].append(("OKX to list BTC options weekly", "https://www.okx.com/help/a3", now + 25 * 3600 + 60))
    n0 = len(SENT)
    m.early_tick(now + 25 * 3600 + 1000)
    new = SENT[n0:]
    ok(f"③ a listing that names your coin ⇒ a notice («{(new or [''])[0][:70]}») · ④ the shared daily cap (2): {len(new)} sent of 3",
       len(new) == 1 and new[0].startswith("📣 إشارة مبكرة — إدراج يذكر عملتك"), SENT[n0:])
    ok("③ a listing of another coin (BLUE · KITE) ⇒ the window only", not any("BLUE" in x or "KITE" in x for x in SENT))
    m.save_app_cfg(dict(m.app_cfg(), news_cap=5, early_on=False))
    OKX["announcements-delistings"].append(("OKX to delist BTC margin pairs and SOL spot", "https://www.okx.com/help/d3", now + 26 * 3600))
    n1 = len(SENT)
    m.early_tick(now + 26 * 3600 + 1000)
    ok("④ switched off ⇒ none (not even a delisting)", len(SENT) == n1, SENT[n1:])
    V = m.early_view()
    ok(f"④ the window's data: your coins first ({' | '.join((x['ti'][:30] + ' ' + str(x['mine'])) for x in V['ann'][:3])}) · the urgent one marked · "
       "the switch off", V["ann"][0]["mine"] and all(x["mine"] for x in V["ann"][:4]) and any(x["urgent"] for x in V["ann"]) and V["cfg"]["early"] is False
       and V["mine"] == ["BTC", "SOL", "SUI", "XRP"], [(x["ti"][:30], x["mine"], x["urgent"]) for x in V["ann"][:6]])
    r_ = m.news_set({"early": True})
    ok(f"④ the switch saved («{r_['msg']}»)", r_["ok"] and m._news_cfg()["early"] is True)
    m.mkt_view = lambda: {"rows": []}
    m._sg_st = lambda: {}
    m._TAPE_IT.update(t=0.0, v=[])
    I = [x for x in m.tape_items(now + 26 * 3600 + 1200) if x["g"] == "x"]
    ok(f"④ the strip: {' | '.join(x['t'][:50] for x in I)}", I and all(x["go"] == "early" for x in I) and any("يذكر عملتك" in x["t"] for x in I)
       and any(x["t"].startswith("أسواق التوقعات:") for x in I), I)
    ok("④ only the listed public endpoints asked (Polymarket · OKX announcements · Binance announcements — no key)",
       ASK and all(u == m.EARLY_PM_URL or u.startswith("okx:/api/v5/support/announcements?annType=") or u.startswith("https://www.binance.com/bapi/composite/v1/public/cms/")
                   for u in ASK), sorted(set(ASK))[:6])
    db = m._early_db()
    ok("④ the file keeps public data only (markets · shares · announcements · what was seen)", set(db) <= {"pm", "pmh", "pm_ok", "pm_ts", "ann", "ann_ok", "ann_ts",
                                                                                                   "seen", "init"}, list(db))
finally:
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_early: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
