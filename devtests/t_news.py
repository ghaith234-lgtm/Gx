# 🗞️ v3.36.88 — «الأخبار المهمة» (the owner 30-11: «اخبار المهمه فقط … من مواقع موثوقة وحسب اللغة … يهمني الاخبار الحقيقية»). A closed
#   folder; the feeds are served from here, shaped like the real ones (RSS 2.0 · Atom · RSS 1.0 of the Federal Reserve) · no network:
#   ① read right: the three feed kinds · a link that is not http(s) dropped · the Arabic general sites keep only crypto/economy news
#   ② «important» = on our topics + two trusted sources for the same story, or an official body · one site alone is not · off-topic is not ·
#      Arabic stories confirmed by two Arabic sources · its kind (positive/negative usually) · its Arabic topic name
#   ③ notices: none at the first start (the stories already there) · a new important story ⇒ ONE notice (topic · kind · headline · sources ·
#      no Markdown breakers · no link) + 🔔 · not twice · one per topic per 6 hours · the daily cap · the quiet hours · switched off ⇒ none
#   ④ the window's data (topic · kind · sources · which sources answer · the settings) · the settings saved (a wrong cap refused) · the
#      strip shows the last day's stories · only the listed public feeds asked · the last 72 hours kept
#   python3 devtests/t_news.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time
from email.utils import formatdate

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


def rss(items):
    x = "".join(f"<item><title><![CDATA[{t}]]></title><link>{l}</link><pubDate>{formatdate(ts)}</pubDate></item>" for t, l, ts in items)
    return f'<?xml version="1.0"?><rss version="2.0"><channel><title>x</title>{x}</channel></rss>'.encode()


def atom(items):
    x = "".join(f'<entry><title>{t}</title><link href="{l}"/><updated>{time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(ts))}</updated></entry>' for t, l, ts in items)
    return f'<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom"><title>x</title>{x}</feed>'.encode()


def rdf(items):
    x = "".join(f'<item rdf:about="{l}"><title>{t}</title><link>{l}</link><dc:date>{time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(ts))}</dc:date></item>' for t, l, ts in items)
    return ('<?xml version="1.0"?><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns="http://purl.org/rss/1.0/" '
            f'xmlns:dc="http://purl.org/dc/elements/1.1/"><channel><title>Fed</title></channel>{x}</rdf:RDF>').encode()


R = tempfile.mkdtemp(prefix="t_news_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": []}, open(os.path.join(R, "monitor_config.json"), "w"))
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_news", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_news", ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    now = time.mktime(time.localtime()[:3] + (11, 0, 0, 0, 0, -1))   # 11:00 local today — the ticks below (≈ +1.5 h) never cross into another day
    F = {k: [] for k, *_ in m.NEWS_FEEDS}
    F["coindesk"] = [("Strategy buys 1,195 Bitcoin ahead of MSCI index removal", "https://www.coindesk.com/a1", now - 7200),
                     ("Solana developers ship a faster validator client", "https://www.coindesk.com/a2", now - 5000),
                     ("Exchange XYZ hacked, $40 million stolen in hot wallet exploit", "javascript:alert(1)", now - 3000)]
    F["decrypt"] = [("Strategy Buys $71.5M in Bitcoin as It Faces Removal From MSCI index", "https://decrypt.co/b1", now - 6000)]
    F["cointelegraph"] = [("Why memecoins are popular this week", "https://cointelegraph.com/c1", now - 4000)]
    F["fed"] = [("Federal Reserve issues FOMC statement", "https://www.federalreserve.gov/f1", now - 9000)]
    F["bbc_ar"] = [("الفيدرالي الأمريكي يبقي أسعار الفائدة دون تغيير", "https://www.bbc.com/arabic/x1", now - 8000),
                   ("منتخب مصر يفوز في مباراة ودية", "https://www.bbc.com/arabic/x2", now - 100)]
    F["skynews_ar"] = [("الفيدرالي يبقي أسعار الفائدة دون تغيير للمرة الثالثة", "https://www.skynewsarabia.com/y1", now - 7000)]
    F["aawsat"] = [("ارتفاع البيتكوين بعد بيانات التضخم", "https://aawsat.com/z1", now - 2000)]
    old = [("Old ETF approval story from last week", "https://www.theblock.co/o1", now - 5 * 86400)]
    F["theblock"] = old
    KIND = {"fed": rdf, "cointelegraph": atom}
    URL = {u: k for k, *_x, u in m.NEWS_FEEDS}
    ASK = []

    def fake(u, timeout=25):
        ASK.append(u)
        k = URL.get(u)
        return (KIND.get(k, rss))(F[k]) if k else None
    m._pro_bytes = fake
    SENT = []
    m.tg_send = lambda t, **k: SENT.append(t) or True
    m.sg_cfg = lambda: {"quiet": None}
    db = {}
    m.news_fetch(db, now)
    its = list(db["items"].values())
    ok("① read right: RSS 2.0 · Atom · the Federal Reserve's RSS 1.0 · the general Arabic sites keep only crypto/economy (not the football) · "
       "the week-old story dropped", any(x["s"] == "fed" for x in its) and any(x["s"] == "cointelegraph" for x in its)
       and not any("منتخب" in x["ti"] for x in its) and not any(x["s"] == "theblock" for x in its) and len(its) == 9, sorted(x["ti"][:30] for x in its))
    ok("① a link that is not http(s) is dropped (the story stays, without a link)", any(x["ti"].startswith("Exchange XYZ hacked") and x["ln"] == "" for x in its))
    S = m.news_build(db, now)
    T = {s["ti"][:20]: s for s in S}
    st = next((s for s in S if "Strategy" in s["ti"]), None)
    fd = next((s for s in S if s["src"] == ["الاحتياطي الفيدرالي"]), None)
    ar = next((s for s in S if s["l"] == "ar"), None)
    ok(f"② important: «Strategy buys…» told by two trusted sources ({st and ' · '.join(st['src'])}) · topic «{st and st['tp']}» · kind «{st and st['kind']}»",
       st and st["src"] == ["CoinDesk", "Decrypt"] and st["tp"] == "corp" and st["kind"] == "g", st)
    ok("② important: the Federal Reserve alone (an official body) · topic interest and inflation", fd and fd["off"] and fd["tp"] == "rates", fd)
    ok(f"② Arabic: «{ar and ar['ti']}» told by BBC عربي and سكاي نيوز عربية ⇒ important, in Arabic", ar and ar["src"] == ["BBC عربي", "سكاي نيوز عربية"]
       and ar["tp"] == "rates", ar)
    ok("② NOT important: one site alone (the hack · the Arabic Bitcoin line) · off our topics (memecoins · the validator client)",
       not any("hacked" in s["ti"] or "memecoins" in s["ti"] or "validator" in s["ti"] or "البيتكوين" in s["ti"] for s in S) and len(S) == 3, [s["ti"] for s in S])
    out1 = m.news_tick(now)
    ok("③ the first start sends nothing (the stories already there)", out1 == [] and not SENT, SENT)
    F["theblock"] = [("Exchange XYZ hacked: $40M drained from hot wallet", "https://www.theblock.co/h2", now + 100)]
    out2 = m.news_tick(now + m.NEWS_EVERY + 1)
    t = SENT[-1] if SENT else ""
    ok(f"③ a story becomes important (the hack, now told by two sources) ⇒ ONE notice: «{t[:140]}»",
       len(out2) == 1 and len(SENT) == 1 and t.startswith("🗞️ خبر مهم — 🚨 اختراق أو سرقة · ⚠️ من نوع الأخبار السلبية عادةً") and "CoinDesk · The Block" in t
       and "https://" not in t and "*" not in t and "التفاصيل في 🗞️ الأخبار" in t, SENT)
    ok("③ … and in 🔔 too", any("🗞️" in str(e.get("msg")) for e in m.DASH_EVENTS), m.DASH_EVENTS[-1:])
    m.news_tick(now + m.NEWS_EVERY + 60)
    ok("③ not twice", len(SENT) == 1, SENT)
    F["cointelegraph"].append(("Another exchange hack: hackers exploit bridge, millions stolen", "https://cointelegraph.com/c9", now + 2000))
    F["decrypt"].append(("Bridge exploit: hackers drain millions in another exchange hack", "https://decrypt.co/b9", now + 2100))
    m.news_tick(now + 2 * m.NEWS_EVERY + 2)
    ok("③ one notice per topic every 6 hours (a second hack story 40 minutes later waits — it stays in the window)", len(SENT) == 1
       and any("Bridge exploit" in s["ti"] or "Another exchange hack" in s["ti"] for s in m.news_view()["rows"]), SENT)
    m.save_app_cfg(dict(m.app_cfg(), news_cap=1))
    F["coindesk"].append(("SEC sues token issuer over unregistered securities, court filing shows", "https://www.coindesk.com/s1", now + 3000))
    F["btcmag"] = [("SEC sues token issuer in court over unregistered securities", "https://bitcoinmagazine.com/s2", now + 3100)]
    m.news_tick(now + 3 * m.NEWS_EVERY + 3)
    ok("③ the daily cap (1 today ⇒ the lawsuit story is not sent)", len(SENT) == 1, SENT)
    m.save_app_cfg(dict(m.app_cfg(), news_cap=5))
    _h = time.localtime(now + 4 * m.NEWS_EVERY + 4).tm_hour
    m.sg_cfg = lambda: {"quiet": [_h, (_h + 2) % 24]}                  # ساعات الهدوء تشمل الآن
    F["theblock"].append(("Spot ETF inflows jump as BlackRock fund leads", "https://www.theblock.co/e1", now + 4000))
    F["decrypt"].append(("BlackRock fund leads spot ETF inflows jump", "https://decrypt.co/e2", now + 4100))
    m.news_tick(now + 4 * m.NEWS_EVERY + 4)
    ok("③ the quiet hours of the market notices ⇒ nothing sent (the story is in the window)", len(SENT) == 1
       and any("ETF inflows" in s["ti"] or "spot ETF" in s["ti"] for s in m.news_view()["rows"]), SENT)
    m.sg_cfg = lambda: {"quiet": None}
    m.save_app_cfg(dict(m.app_cfg(), news_on=False))
    F["coindesk"].append(("Tether pauses USDC swaps as stablecoin depeg fears grow", "https://www.coindesk.com/t1", now + 5000))
    F["cointelegraph"].append(("Stablecoin depeg fears grow as Tether pauses swaps", "https://cointelegraph.com/t2", now + 5100))
    m.news_tick(now + 5 * m.NEWS_EVERY + 5)
    ok("③ notices switched off ⇒ none", len(SENT) == 1, SENT)
    V = m.news_view()
    r0 = V["rows"][0] if V["rows"] else {}
    ok(f"④ the window's data: topic · kind · sources («{r0.get('ico')} {r0.get('nm')} · {r0.get('kd')}») · {len(V['src'])} sources with whether they answer · "
       "the settings", V["ok"] and r0.get("nm") and r0.get("kd") and r0.get("src") and len(V["src"]) == len(m.NEWS_FEEDS)
       and all(x["ok"] for x in V["src"] if x["k"] in ("coindesk", "fed", "bbc_ar")) and V["cfg"] == {"on": False, "cap": 5, "lang": "ar", "early": True}, V["cfg"])
    a1, a2 = m.news_set({"cap": "abc"}), m.news_set({"on": True, "cap": 3})
    ok(f"④ the settings saved · a wrong cap refused («{a2['msg']}»)", not a1["ok"] and a2["ok"] and m._news_cfg() == {"on": True, "cap": 3, "lang": "ar", "early": True}, (a1, a2))
    m.mkt_view = lambda: {"rows": []}
    m._TAPE_IT.update(t=0.0, v=[])
    I = [x for x in m.tape_items(now + 5 * m.NEWS_EVERY + 6) if x["g"] == "n"]
    ok(f"④ the strip shows the last day's stories («{I[0]['t'][:60] if I else ''}…» · tap ⇒ 🗞️)", 1 <= len(I) <= 3 and all(x["go"] == "news" and x["ico"] == "🗞️" for x in I), I)
    ok("④ only the listed public feeds were asked (https · no key)", ASK and set(ASK) <= set(URL) and all(u.startswith("https://") for u in ASK), set(ASK) - set(URL))
    db2 = m._news_db()
    ok("④ the last 72 hours kept · the file has no personal data (titles, links, times, sources)",
       all(now + 6000 - float(x["t"]) <= m.NEWS_KEEP for x in db2["items"].values()) and set(db2) <= {"items", "src", "ts", "seen", "init", "sent", "cool"}, list(db2))
finally:
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_news: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
