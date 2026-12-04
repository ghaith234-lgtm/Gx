# 🔎 XRP price-limit probe (the owner 05-12: «⚠️ [رفض أمر] بيع 5 XRP (المستوى -3): The lowest price limit for the sell leg is 0.7045»)
#   What did the market do at that minute? XRP-USDT minute candles (trades) + the index minute candles (the reference OKX uses)
#   around 2026-12-04 22:48 UTC (the owner's clock UTC+3) and 2026-12-05 01:48 UTC (if his clock were UTC) · then OKX's live
#   price limit vs the live bid and index (how wide the band is). Public data only — no keys, no orders.
#   python3 ci/xrp_limit_probe.py
import json, time, datetime as dt
import requests

H = {"User-Agent": "Mozilla/5.0 (compatible; price-probe/1.0)"}
B = "https://www.okx.com"
LIM, CAP = 0.7045, 0.002


def get(path):
    for i in range(5):
        try:
            r = requests.get(B + path, headers=H, timeout=20)
            j = r.json()
            if str(j.get("code")) == "0":
                return j.get("data") or []
            print("  ⚠️", path, j.get("code"), j.get("msg"))
        except Exception as e:
            print("  ⚠️", path, type(e).__name__)
        time.sleep(1.5 * (i + 1))
    return []


def ts(s):
    return int(dt.datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc).timestamp() * 1000)


def utc(ms):
    return dt.datetime.fromtimestamp(int(ms) / 1000, dt.timezone.utc).strftime("%Y-%m-%d %H:%M")


def candles(kind, t0, t1):
    out, after = {}, t1
    for _ in range(12):
        d = get(f"/api/v5/market/{kind}?instId=XRP-USDT&bar=1m&after={after}&limit=100")
        if not d:
            break
        for r in d:
            out[int(r[0])] = [float(x) for x in r[1:5]]
        after = min(int(r[0]) for r in d)
        if after <= t0:
            break
        time.sleep(0.3)
    return {k: v for k, v in out.items() if t0 <= k < t1}


t0, t1 = ts("2026-12-04 21:30"), ts("2026-12-05 02:10")
tr = candles("history-candles", t0, t1)
ix = candles("history-index-candles", t0, t1)
print(f"trade minutes {len(tr)} · index minutes {len(ix)}")
res = {"windows": {}, "hits": [], "live": []}
for lab, a, b in (("UTC+3 → 22:48 UTC", "2026-12-04 22:38", "2026-12-04 22:58"), ("UTC → 01:48 UTC", "2026-12-05 01:38", "2026-12-05 01:58")):
    print(f"\n=== {lab} ===  (o h l c · index o h l c · trade low ÷ index close)")
    rows = []
    for k in range(ts(a), ts(b), 60000):
        t, i = tr.get(k), ix.get(k)
        line = f"{utc(k)}  trade {t if t else '—'}  index {i if i else '—'}"
        if t and i and i[3] > 0:
            line += f"  low/idx {t[2] / i[3]:.5f}"
        print(line)
        rows.append({"t": utc(k), "trade": t, "index": i})
    res["windows"][lab] = rows
print(f"\n=== minutes where our sell price (bid × {1 - CAP}) could be under {LIM} ⇒ trade low ≤ {LIM / (1 - CAP):.5f} ===")
for k in sorted(tr):
    t = tr[k]
    if t[2] <= LIM / (1 - CAP):
        i = ix.get(k)
        print(f"{utc(k)}  trade {t}  index {i}")
        res["hits"].append({"t": utc(k), "trade": t, "index": i})
lo = min(tr.items(), key=lambda kv: kv[1][2]) if tr else None
if lo:
    print(f"\nlowest trade in the whole window: {utc(lo[0])} low {lo[1][2]} (index that minute {ix.get(lo[0])})")
print("\n=== live: OKX price limit vs bid / index (6 samples) ===")
for _ in range(6):
    pl, tk, ii = get("/api/v5/public/price-limit?instId=XRP-USDT"), get("/api/v5/market/ticker?instId=XRP-USDT"), get("/api/v5/market/index-tickers?instId=XRP-USDT")
    if pl and tk and ii:
        sl, bl = float(pl[0].get("sellLmt") or 0), float(pl[0].get("buyLmt") or 0)
        bid, ask, last, idx = float(tk[0]["bidPx"]), float(tk[0]["askPx"]), float(tk[0]["last"]), float(ii[0]["idxPx"])
        row = {"t": utc(tk[0]["ts"]), "sellLmt": sl, "buyLmt": bl, "bid": bid, "ask": ask, "last": last, "idx": idx,
               "sell_vs_idx": round(sl / idx, 5), "sell_vs_bid": round(sl / bid, 5), "buy_vs_idx": round(bl / idx, 5), "our_px_vs_lim": round(bid * (1 - CAP) / sl, 5)}
        print(row)
        res["live"].append(row)
    time.sleep(5)
json.dump(res, open("/tmp/holyxlim.json", "w"), ensure_ascii=False, indent=1)
print("\nREADY")
