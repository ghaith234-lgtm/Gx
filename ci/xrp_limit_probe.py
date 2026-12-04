# 🔎 XRP price-limit probe (the owner 05-12: «⚠️ [رفض أمر] بيع 5 XRP (المستوى -3): The lowest price limit for the sell leg is 0.7045»)
#   Run 1 (done): the owner's clock is UTC+3 · XRP fell 0.7605 → 0.6954 between 22:45 and 22:49 UTC · OKX's sell limit ≈ 0.6% under the bid.
#   Run 2 (this): second by second, the real trades of XRP-USDT and SOL-USDT around each SOL-XRP log line of that crash
#   (the owner's log: 01:47:51 buy -2 at 79.826 [its level 78.003] · 01:48:53 the refusal · 01:49:37 buy -3 at 76.993 [77.040] ·
#   01:52:54 buy -4 at 76.745 [76.089] · 01:54:11 sell -4) ⇒ what the SOL/XRP ratio did between the two legs of each swap.
#   Public data only — no keys, no orders.  python3 ci/xrp_limit_probe.py
import json, time, datetime as dt
import requests

H = {"User-Agent": "Mozilla/5.0 (compatible; price-probe/1.0)"}
B = "https://www.okx.com"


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
    return int(dt.datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc).timestamp() * 1000)


def hms(ms):
    return dt.datetime.fromtimestamp(int(ms) / 1000, dt.timezone.utc).strftime("%H:%M:%S")


def trades(inst, t0, t1):
    """every trade in [t0, t1) — newest first pages (type=2 ⇒ by time)"""
    out, after = [], t1
    for _ in range(80):
        d = get(f"/api/v5/market/history-trades?instId={inst}&type=2&after={after}&limit=100")
        if not d:
            break
        for r in d:
            out.append((int(r["ts"]), float(r["px"]), float(r["sz"]), r["side"]))
        after = min(int(r["ts"]) for r in d)
        if after <= t0:
            break
        time.sleep(0.25)
    return sorted({x for x in out if t0 <= x[0] < t1})


def secs(tr):
    """per second: (low, high, last)"""
    o = {}
    for t, p, _, _ in tr:
        k = t // 1000
        lo, hi, _l = o.get(k, (p, p, p))
        o[k] = (min(lo, p), max(hi, p), p)
    return o


res = {}
for lab, a, b in (("buy -2 (log 01:47:51 · ratio 79.826 · level 78.003)", "2026-12-04 22:47:10", "2026-12-04 22:47:55"),
                  ("refusal (log 01:48:53 · sell limit 0.7045)", "2026-12-04 22:48:35", "2026-12-04 22:48:57"),
                  ("buy -3 (log 01:49:37 · ratio 76.993 · level 77.040)", "2026-12-04 22:49:10", "2026-12-04 22:49:40"),
                  ("buy -4 (log 01:52:54 · ratio 76.745 · level 76.089)", "2026-12-04 22:52:20", "2026-12-04 22:52:58"),
                  ("sell -4 (log 01:54:11 · its sell 77.040)", "2026-12-04 22:53:40", "2026-12-04 22:54:14")):
    t0, t1 = ts(a), ts(b)
    X, S = secs(trades("XRP-USDT", t0, t1)), secs(trades("SOL-USDT", t0, t1))
    print(f"\n=== {lab} ===   UTC · XRP low/high/last · SOL low/high/last · ratio SOL÷XRP (last)  · best for a buy (SOL low ÷ XRP high) · worst (SOL high ÷ XRP low)")
    rows = []
    lx = ls = None
    for k in range(t0 // 1000, t1 // 1000):
        x, s = X.get(k), S.get(k)
        lx = x[2] if x else lx
        ls = s[2] if s else ls
        if not (x or s):
            continue
        r = (ls / lx) if (lx and ls) else None
        best = (s[0] / x[1]) if (x and s) else None
        worst = (s[1] / x[0]) if (x and s) else None
        print(f"{hms(k * 1000)}  XRP {x if x else '—'}  SOL {s if s else '—'}  ratio {r and round(r, 3)}  best {best and round(best, 3)}  worst {worst and round(worst, 3)}")
        rows.append({"t": hms(k * 1000), "xrp": x, "sol": s, "ratio": r})
    res[lab] = rows
json.dump(res, open("/tmp/holyxlim.json", "w"), ensure_ascii=False, indent=1)
print("\nREADY")
