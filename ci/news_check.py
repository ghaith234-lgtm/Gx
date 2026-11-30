# 🗞️ the sources for «important news only» (the owner 30-11: «اخبار المهمه فقط … من مواقع موثوقة وحسب اللغة … اي شي حصري ومهم») — which of
#   them answer a program (no key · no account · a plain reader name, nothing personal), how fresh they are, in which language, and how
#   many stories a day would pass «two trusted sources, or one official» on our topics. Also the ETF flows (Farside), the prediction markets
#   (Polymarket · Kalshi), the exchanges' listing notices (OKX · Binance · Upbit) and XRP's public ledger (big transfers).
#   SEC filings are postponed by the owner — not probed. Nothing is sent anywhere; results: lines HOLYNEWS + /tmp/holynews.json
#   python3 ci/news_check.py
import json, re, sys, time, html
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
import requests

UA = {"User-Agent": "Mozilla/5.0 (compatible; HolyReader/1.0)", "Accept": "*/*"}
OUT = {"t": time.time(), "src": {}, "etf": {}, "pm": {}, "ex": {}, "xrpl": {}, "clusters": []}


def P(*a):
    print("HOLYNEWS", *a, flush=True)


def get(u, **k):
    t = time.time()
    try:
        r = requests.get(u, headers=UA, timeout=k.pop("timeout", 20), **k)
        return r, time.time() - t, None
    except Exception as ex:
        return None, time.time() - t, f"{type(ex).__name__}: {str(ex)[:120]}"


def when(s):
    if not s:
        return None
    s = s.strip()
    try:
        return parsedate_to_datetime(s).timestamp()
    except Exception:
        pass
    for f in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%M:%S.%f%z", "%Y-%m-%d %H:%M:%S"):
        try:
            from datetime import datetime, timezone
            d = datetime.strptime(s.replace("Z", "+0000") if "%z" in f else s, f.replace("Z", "") if "%z" not in f and s.endswith("Z") else f)
            if d.tzinfo is None:
                d = d.replace(tzinfo=timezone.utc)
            return d.timestamp()
        except Exception:
            continue
    return None


def feed_items(txt):
    """RSS or Atom ⇒ [(title, link, ts)]"""
    out = []
    try:
        root = ET.fromstring(txt.encode("utf-8") if isinstance(txt, str) else txt)
    except Exception:
        return None
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for it in root.iter("item"):
        ti = (it.findtext("title") or "").strip()
        out.append((html.unescape(ti), (it.findtext("link") or "").strip(), when(it.findtext("pubDate") or it.findtext("{http://purl.org/dc/elements/1.1/}date"))))
    for it in root.iter("{http://www.w3.org/2005/Atom}entry"):
        ti = (it.findtext("a:title", namespaces=ns) or "").strip()
        ln = it.find("a:link", ns)
        out.append((html.unescape(ti), ln.get("href") if ln is not None else "", when(it.findtext("a:updated", namespaces=ns) or it.findtext("a:published", namespaces=ns))))
    return out


AR = re.compile(r"[؀-ۿ]")
FEEDS = [   # (key · name · language · kind · url)
    ("coindesk", "CoinDesk", "en", "crypto", "https://www.coindesk.com/arc/outboundfeeds/rss/"),
    ("theblock", "The Block", "en", "crypto", "https://www.theblock.co/rss.xml"),
    ("decrypt", "Decrypt", "en", "crypto", "https://decrypt.co/feed"),
    ("cointelegraph", "Cointelegraph", "en", "crypto", "https://cointelegraph.com/rss"),
    ("btcmag", "Bitcoin Magazine", "en", "crypto", "https://bitcoinmagazine.com/.rss/full/"),
    ("fed", "Federal Reserve", "en", "official", "https://www.federalreserve.gov/feeds/press_all.xml"),
    ("cftc", "CFTC", "en", "official", "https://www.cftc.gov/RSS/RSSGP/rssgp.xml"),
    ("ecb", "ECB", "en", "official", "https://www.ecb.europa.eu/rss/press.html"),
    ("bbc_biz", "BBC Business", "en", "general", "https://feeds.bbci.co.uk/news/business/rss.xml"),
    ("ct_ar", "Cointelegraph عربي", "ar", "crypto", "https://ar.cointelegraph.com/rss"),
    ("bbc_ar", "BBC عربي", "ar", "general", "https://feeds.bbci.co.uk/arabic/rss.xml"),
    ("alarabiya_aswaq", "العربية أسواق", "ar", "business", "https://www.alarabiya.net/feed/rss2/ar/aswaq.xml"),
    ("alarabiya", "العربية", "ar", "general", "https://www.alarabiya.net/feed/rss2/ar.xml"),
    ("skynews_ar", "سكاي نيوز عربية", "ar", "general", "https://www.skynewsarabia.com/web/rss"),
    ("cnn_ar_biz", "CNN بالعربية اقتصاد", "ar", "business", "https://arabic.cnn.com/api/v1/rss/business/rss.xml"),
    ("euronews_ar", "يورونيوز عربي", "ar", "general", "https://arabic.euronews.com/rss"),
    ("asharq_biz", "الشرق للأعمال", "ar", "business", "https://asharqbusiness.com/rss"),
    ("independent_ar", "إندبندنت عربية", "ar", "general", "https://www.independentarabia.com/rss"),
    ("aawsat", "الشرق الأوسط", "ar", "general", "https://aawsat.com/feed"),
]
ALL = []
for key, nm, lang, kind, u in FEEDS:
    r, dt, err = get(u)
    it = feed_items(r.text) if r is not None and r.status_code == 200 else None
    now = time.time()
    ts = [x[2] for x in (it or []) if x[2]]
    ar = sum(1 for x in (it or []) if AR.search(x[0]))
    e = {"name": nm, "lang": lang, "kind": kind, "url": u, "code": r.status_code if r is not None else None, "err": err, "sec": round(dt, 1),
         "items": len(it or []), "newest_h": round((now - max(ts)) / 3600, 1) if ts else None, "per_day": round(len([t for t in ts if now - t < 86400]), 1),
         "ar_share": round(ar / len(it), 2) if it else None, "sample": [x[0][:110] for x in (it or [])[:3]]}
    OUT["src"][key] = e
    for x in it or []:
        ALL.append((key, lang, kind) + x)
    P(f"{'✅' if it else '❌'} {nm} [{lang}·{kind}] code {e['code']} {err or ''} · {e['items']} items · newest {e['newest_h']} h ago · {e['per_day']} in 24h"
      f" · Arabic {e['ar_share']} · {e['sec']}s")
    for s in e["sample"]:
        P("     ·", s)
    time.sleep(0.5)

# 🌐 GDELT (many outlets · language filter · a domain list) — at most one request every 5 seconds
for lab, q in (("ar crypto", '(bitcoin OR بيتكوين OR "العملات المشفرة" OR "العملات الرقمية") sourcelang:arabic'),
               ("en crypto trusted", '(bitcoin OR crypto OR "spot ETF") (domain:reuters.com OR domain:apnews.com OR domain:bloomberg.com OR domain:ft.com OR domain:cnbc.com) sourcelang:english')):
    u = "https://api.gdeltproject.org/api/v2/doc/doc?" + requests.compat.urlencode({"query": q, "mode": "artlist", "format": "json", "maxrecords": 50, "timespan": "24h", "sort": "datedesc"})
    r, dt, err = get(u, timeout=30)
    arts = []
    try:
        arts = (r.json() or {}).get("articles") or [] if r is not None and r.status_code == 200 else []
    except Exception as ex:
        err = f"json: {ex}"
    doms = {}
    for a in arts:
        doms[a.get("domain")] = doms.get(a.get("domain"), 0) + 1
    OUT["src"]["gdelt_" + lab.replace(" ", "_")] = {"code": r.status_code if r is not None else None, "err": err, "n": len(arts), "domains": doms,
                                                     "sample": [(a.get("domain"), (a.get("title") or "")[:110]) for a in arts[:5]]}
    P(f"{'✅' if arts else '❌'} GDELT {lab}: code {r.status_code if r is not None else None} {err or ''} · {len(arts)} articles in 24h · outlets {dict(list(sorted(doms.items(), key=lambda x: -x[1]))[:10])} · {dt:.1f}s")
    for a in arts[:4]:
        P("     ·", a.get("domain"), "—", (a.get("title") or "")[:110])
    time.sleep(6)

# 🧩 «two trusted sources» on our topics, last 48 hours (English crypto + official + BBC)
TOPICS = {
    "etf": r"\bETFs?\b|exchange-traded", "rates": r"\b(Fed|FOMC|rate (cut|hike)|interest rates?|Powell|inflation|CPI)\b",
    "law": r"\b(SEC|CFTC|lawsuit|court|regulat\w*|bill|ban|Congress|Senate|stablecoin law|MiCA)\b",
    "hack": r"\b(hack\w*|exploit\w*|stolen|breach|drained)\b", "listing": r"\b(list(s|ing|ed)?|delist\w*)\b",
    "stable": r"\b(Tether|USDT|USDC|Circle|stablecoins?|depeg\w*)\b", "corp": r"\b(IPO|treasury|buys? \$?\d|acquires?|MicroStrategy|Strategy)\b",
    "geo": r"\b(war|sanction\w*|tariff\w*|missile|invasion)\b"}
STOP = set("the a an of to in on for and or with by at as is are be from after over new says said will its it this that how why what".split())


def words(t):
    return {w for w in re.findall(r"[a-z0-9]+", t.lower()) if len(w) > 2 and w not in STOP}


now = time.time()
en = [x for x in ALL if x[1] == "en" and x[5] and now - x[5] < 48 * 3600]
topical = []
for src, lang, kind, ti, ln, ts in en:
    tp = [k for k, rx in TOPICS.items() if re.search(rx, ti, re.I)]
    if tp:
        topical.append((src, kind, ti, ts, tp, words(ti)))
cl = []
for x in sorted(topical, key=lambda x: x[3]):
    for c in cl:
        if any(len(x[5] & y[5]) >= 3 and len(x[5] & y[5]) / max(1, min(len(x[5]), len(y[5]))) >= 0.4 for y in c["items"]):
            c["items"].append(x)
            break
    else:
        cl.append({"items": [x]})
good = []
for c in cl:
    srcs = {y[0] for y in c["items"]}
    off = any(y[1] == "official" for y in c["items"])
    if len(srcs) >= 2 or off:
        good.append({"n": len(srcs), "official": off, "topics": sorted({t for y in c["items"] for t in y[4]}), "titles": [(y[0], y[2][:100]) for y in c["items"][:4]]})
OUT["clusters"] = good
P(f"🧩 last 48 h: {len(en)} English headlines · {len(topical)} on our topics · {len(cl)} stories · {len(good)} pass «two trusted sources or one official» "
  f"(≈ {len(good) / 2:.1f} a day)")
for g in sorted(good, key=lambda g: (-g["n"], not g["official"]))[:12]:
    P(f"     · {g['n']} sources{' · official' if g['official'] else ''} · {'/'.join(g['topics'])} — " + " | ".join(f"{s}: {t}" for s, t in g["titles"][:3]))

# 🏦 ETF flows — Farside (public tables)
for key, u in (("btc", "https://farside.co.uk/btc/"), ("eth", "https://farside.co.uk/eth/"), ("sol", "https://farside.co.uk/sol/"),
               ("xrp", "https://farside.co.uk/xrp/"), ("btc_all", "https://farside.co.uk/bitcoin-etf-flow-all-data/")):
    r, dt, err = get(u, timeout=30)
    rows, first = [], None
    if r is not None and r.status_code == 200:
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", r.text, re.S):
            cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
            if cells and re.match(r"\d{1,2} \w{3} \d{4}", cells[0]):
                rows.append((cells[0], cells[-1]))
        first = rows[0][0] if rows else None
    OUT["etf"][key] = {"code": r.status_code if r is not None else None, "err": err, "days": len(rows), "first": first, "last5": rows[-5:]}
    P(f"{'✅' if rows else '❌'} Farside {key}: code {r.status_code if r is not None else None} {err or ''} · {len(rows)} days from {first} · last 5 (date · total $m): {rows[-5:]}")
    time.sleep(1)
r, dt, err = get("https://coinshares.com/insights/research-data/fund-flows/", timeout=30)
P(f"{'✅' if r is not None and r.status_code == 200 else '❌'} CoinShares weekly fund flows page: code {r.status_code if r is not None else None} {err or ''}")

# 🎲 prediction markets
r, dt, err = get("https://gamma-api.polymarket.com/events?closed=false&limit=200&order=volume24hr&ascending=false", timeout=30)
ev = []
try:
    ev = r.json() if r is not None and r.status_code == 200 else []
except Exception as ex:
    err = str(ex)
kw = re.compile(r"bitcoin|btc|ethereum|eth\b|xrp|solana|crypto|fed|rate|etf|ipo|stablecoin|recession|inflation|tariff", re.I)
pick = [e for e in ev if kw.search(e.get("title") or "")]
OUT["pm"]["polymarket"] = {"code": r.status_code if r is not None else None, "err": err, "events": len(ev), "ours": len(pick),
                           "sample": [(e.get("title"), round(float(e.get("volume24hr") or 0))) for e in pick[:10]]}
P(f"{'✅' if ev else '❌'} Polymarket: code {r.status_code if r is not None else None} {err or ''} · {len(ev)} open events · {len(pick)} on our topics")
for e in pick[:10]:
    mk = (e.get("markets") or [{}])[0]
    P(f"     · {e.get('title')} — 24h volume ${float(e.get('volume24hr') or 0):,.0f} · first market prices {mk.get('outcomePrices')}")
r, dt, err = get("https://api.elections.kalshi.com/trade-api/v2/events?status=open&limit=200", timeout=30)
kev = []
try:
    kev = (r.json() or {}).get("events") or [] if r is not None and r.status_code == 200 else []
except Exception as ex:
    err = str(ex)
kp = [e for e in kev if kw.search((e.get("title") or "") + " " + (e.get("category") or ""))]
OUT["pm"]["kalshi"] = {"code": r.status_code if r is not None else None, "err": err, "events": len(kev), "ours": len(kp), "sample": [e.get("title") for e in kp[:8]]}
P(f"{'✅' if kev else '❌'} Kalshi: code {r.status_code if r is not None else None} {err or ''} · {len(kev)} open events (first page) · {len(kp)} on our topics: {[e.get('title') for e in kp[:6]]}")

# 📣 exchanges' listing notices
for key, u in (("okx", "https://www.okx.com/api/v5/support/announcements"),
               ("okx_types", "https://www.okx.com/api/v5/support/announcement-types"),
               ("binance_new", "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&catalogId=48&pageNo=1&pageSize=10"),
               ("binance_delist", "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&catalogId=161&pageNo=1&pageSize=10"),
               ("upbit", "https://api-manager.upbit.com/api/v1/announcements?os=web&page=1&per_page=10&category=trade")):
    r, dt, err = get(u, timeout=20)
    j, n, smp = None, 0, []
    try:
        j = r.json() if r is not None and r.status_code == 200 else None
    except Exception as ex:
        err = str(ex)
    if isinstance(j, dict):
        d = j.get("data")
        if key.startswith("okx") and isinstance(d, list):
            dd = d[0].get("details") if d and isinstance(d[0], dict) and "details" in d[0] else d
            n = len(dd or [])
            smp = [(x.get("title") or x.get("annTypeDesc") or "")[:100] for x in (dd or [])[:5]]
        elif key.startswith("binance") and isinstance(d, dict):
            arts = [a for c in d.get("catalogs") or [] for a in c.get("articles") or []]
            n = len(arts)
            smp = [(a.get("title") or "")[:100] for a in arts[:5]]
        elif key == "upbit" and isinstance(d, dict):
            arts = d.get("notices") or d.get("list") or []
            n = len(arts)
            smp = [(a.get("title") or "")[:100] for a in arts[:5]]
    OUT["ex"][key] = {"code": r.status_code if r is not None else None, "err": err, "n": n, "sample": smp}
    P(f"{'✅' if n else '❌'} {key}: code {r.status_code if r is not None else None} {err or ''} · {n} items")
    for s in smp:
        P("     ·", s)
    time.sleep(1)

# 🐋 XRP's public ledger — big payments in the last ~25 ledgers (~100 seconds)
for node in ("https://xrplcluster.com/", "https://s1.ripple.com:51234/", "https://s2.ripple.com:51234/"):
    try:
        t0 = time.time()
        q = lambda p: requests.post(node, json={"method": "ledger", "params": [p]}, headers=UA, timeout=20).json().get("result") or {}
        top = q({"ledger_index": "validated"})
        li = int((top.get("ledger") or {}).get("ledger_index") or top.get("ledger_index") or 0)
        big, ntx = [], 0
        for k in range(25):
            L = q({"ledger_index": li - k, "transactions": True, "expand": True}).get("ledger") or {}
            for tx in L.get("transactions") or []:
                ntx += 1
                a = tx.get("Amount") or (tx.get("tx_json") or {}).get("DeliverMax")
                if (tx.get("TransactionType") or (tx.get("tx_json") or {}).get("TransactionType")) == "Payment" and isinstance(a, str) and int(a) >= 1_000_000 * 1_000_000:
                    big.append(round(int(a) / 1e6))
        OUT["xrpl"][node] = {"ok": True, "ledger": li, "tx": ntx, "big": big, "sec": round(time.time() - t0, 1)}
        P(f"✅ XRPL {node}: ledger {li} · 25 ledgers read · {ntx} transactions · payments ≥ 1M XRP: {big[:10]} · {time.time() - t0:.1f}s")
        break
    except Exception as ex:
        OUT["xrpl"][node] = {"ok": False, "err": str(ex)[:150]}
        P(f"❌ XRPL {node}: {str(ex)[:150]}")
json.dump(OUT, open("/tmp/holynews.json", "w"), ensure_ascii=False, indent=1)
P("done")
