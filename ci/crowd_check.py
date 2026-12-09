# 🔬 Holy crowding check (v3.37.6 · the owner 09-12: «٤ اوكي» — warn BEFORE a liquidation cascade: the market crowded on one side)
#    Crowded long = buyers in futures pay a high premium (funding) + open positions grow fast + most accounts are long ⇒ a drop can
#    liquidate them in a chain (and the mirror for crowded short). Does it come BEFORE a sharp move against the crowd more than usual?
#    Real OKX public data, hourly, as deep as OKX gives (capped at 730 days), for 13 coins:
#    · the perpetual's candles + the index candles ⇒ the premium (perp / index − 1, 8-hour mean) — a long-history stand-in for funding
#      (checked against the real funding of the last ~96 days)
#    · open interest (coins) · all-accounts long/short (contract) · top traders' long/short positions · aggressive (taker) buy/sell
#    · each feature as a z-score vs its own past 90 days (only what was known at that hour)
#    · signals alone and combined (≥ 1.5 and ≥ 2.0) ⇒ episodes (one per coin per 24 h) ⇒ the next 4 · 12 · 24 h: a sharp move against the
#      crowd (≥ 1.5 × the coin's usual 24-h move, at any point) vs every hour · vs «the price just ran» without crowding · halves · per coin
#    · market-wide crowding (≥ 40% of the coins at once) ⇒ Bitcoin and the average coin
#    · the public liquidation orders: how far back OKX keeps them (for a live «cascade now» line — not measurable on history)
#    Lines HOLYCROWD + /tmp/holycrowd.json. Public data only — no keys, no orders, no notifications.
#    python3 ci/crowd_check.py Holy_Dashboard.pyw      (CROWD_DRY=1 ⇒ synthetic data, no network — for the local check)
import importlib.machinery, importlib.util, json, math, os, random, shutil, sys, tempfile, time
import numpy as np

DASH = os.path.abspath(sys.argv[1])
BAR = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--bar=")), "1H")
R = tempfile.mkdtemp(prefix="crowd_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd", ld))
sys.argv = ["x"]
ld.exec_module(m)
m.tg_send = lambda *a, **k: True
m.app_feed_push = lambda *a, **k: True
m._okx_post = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no orders"))
DRY = os.environ.get("CROWD_DRY") == "1"
T0 = time.time()
DAY = 86400
if BAR == "1D":                                   # daily: OKX keeps the contract data far longer by day (open interest from 2023-12)
    H, D, HZ, COOL, DAYS = DAY, 1, (1, 2, 3), 3, 1100
else:                                             # hourly: as deep as OKX gives (the contract data by hour: ~60 days)
    H, D, HZ, COOL, DAYS = 3600, 24, (4, 12, 24), 24, 730
HM = HZ[-1]


def hl(h):
    return f"{h}{'h' if BAR == '1H' else 'd'}"


COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA", "BNB", "LINK", "AVAX", "LTC", "SUI", "XLM", "ASTER"]
OUT = {"version": m.APP_VERSION, "coins": COINS}


def P(*a):
    print("HOLYCROWD", *a, flush=True)


P("dashboard", m.APP_VERSION, "· coins", len(COINS), "· up to", DAYS, "days · bar", BAR)


def okx(path):
    r = m._okx_pub(path)
    if r is None:
        return None, "none"
    c = str(r.get("code"))
    return (r.get("data") or []) if c == "0" else None, c


def page(path, key, pause, tkey=0, div=1000):
    """newest → oldest pages (key = end/after = the oldest timestamp so far) ⇒ {ts seconds: row}, back DAYS"""
    stop = int(time.time()) - DAYS * DAY
    out, cur, miss, n = {}, None, 0, 0
    while True:
        d, c = okx(path + (f"&{key}={cur}" if cur else ""))
        n += 1
        if d is None:
            miss += 1
            if miss >= 5 or (not out and miss >= 3):
                break
            time.sleep(2.0 * miss)
            continue
        if not d:
            break
        miss = 0
        tt = []
        for x in d:
            try:
                t = int(float(x[tkey] if isinstance(x, list) else x.get(tkey))) // div
            except Exception:
                continue
            out[t] = x
            tt.append(t)
        if not tt:
            break
        old = min(tt) * div
        if old // div <= stop or (cur is not None and old >= int(cur)):
            break
        cur = old
        time.sleep(pause)
    return out, n


def span(d):
    return (len(d), time.strftime("%Y-%m-%d", time.gmtime(min(d))), time.strftime("%Y-%m-%d", time.gmtime(max(d)))) if d else (0, None, None)


def synth():
    """CROWD_DRY: hourly random prices; crowded-long spells (premium · OI · long/short up) are followed by a sharp drop 60% of the time"""
    rnd = random.Random(5)
    n = 24 * 400 if BAR == "1H" else 900
    t_end = int(time.time()) // H * H - H
    ts = [t_end - (n - 1 - i) * H for i in range(n)]
    data = {}
    for j, c in enumerate(COINS):
        if c == "ASTER":
            continue
        p, oi, ls, prem = 100.0 + j, 1e6, 1.0, 0.0
        rows = {k: {} for k in ("px", "idx", "oi", "ls", "top", "tk", "fund")}
        crowd, cd = 0, 0
        for i, t in enumerate(ts):
            r = rnd.gauss(0, 0.008)
            if crowd == 0 and rnd.random() < 0.004:
                crowd = 36
            if crowd:
                crowd -= 1
                prem, oi, ls = prem + 0.00006, oi * 1.006, ls + 0.03
                if crowd == 0 and rnd.random() < 0.6:
                    cd = 6
            else:
                prem, oi, ls = prem * 0.9 + rnd.gauss(0, 0.00003), oi * (1 + rnd.gauss(0, 0.003)), 1.0 + (ls - 1.0) * 0.95 + rnd.gauss(0, 0.02)
            if cd:
                cd -= 1
                r -= 0.012
                oi *= 0.97
            c_ = p * math.exp(r)
            hi, lo = max(p, c_) * (1 + abs(rnd.gauss(0, 0.002))), min(p, c_) * (1 - abs(rnd.gauss(0, 0.002)))
            ix = c_ / (1 + prem)
            rows["px"][t] = [t * 1000, p, hi, lo, c_, 1, 1, 1, "1"]
            rows["idx"][t] = [t * 1000, ix, ix, ix, ix, "1"]
            rows["oi"][t] = [t * 1000, oi, oi, oi * c_]
            rows["ls"][t] = [t * 1000, ls]
            rows["top"][t] = [t * 1000, ls * 0.9]
            rows["tk"][t] = [t * 1000, 1000 * (2 - ls / 2), 1000 * ls / 2]
            if i % 8 == 0 and i > n - 96 * 3:
                rows["fund"][t] = {"fundingTime": t * 1000, "fundingRate": prem * 0.8, "realizedRate": prem * 0.8}
            p = c_
        data[c] = rows
    return data


# ── the data (public)
RAW, DEPTH = {}, {}
if DRY:
    RAW = synth()
    DEPTH = {c: {k: span(v) for k, v in d.items()} for c, d in RAW.items()}
else:
    for c in COINS:
        t1 = time.time()
        sw = f"{c}-USDT-SWAP"
        d = {}
        d["px"], n1 = page(f"/api/v5/market/history-candles?instId={sw}&bar={BAR}&limit=100", "after", 0.09)
        if not d["px"]:
            P(f"⓪ {c}: no perpetual on OKX (or it didn't answer) — skipped")
            DEPTH[c] = {"px": (0, None, None)}
            continue
        d["idx"], n2 = page(f"/api/v5/market/history-index-candles?instId={c}-USDT&bar={BAR}&limit=100", "after", 0.09)
        d["oi"], n3 = page(f"/api/v5/rubik/stat/contracts/open-interest-history?instId={sw}&period={BAR}&limit=100", "end", 0.42)
        d["ls"], n4 = page(f"/api/v5/rubik/stat/contracts/long-short-account-ratio-contract?instId={sw}&period={BAR}&limit=100", "end", 0.42)
        d["top"], n5 = page(f"/api/v5/rubik/stat/contracts/long-short-position-ratio-contract-top-trader?instId={sw}&period={BAR}&limit=100", "end", 0.42)
        d["tk"], n6 = page(f"/api/v5/rubik/stat/taker-volume-contract?instId={sw}&period={BAR}&unit=2&limit=100", "end", 0.42)
        d["fund"], n7 = page(f"/api/v5/public/funding-rate-history?instId={sw}&limit=100", "after", 0.15, tkey="fundingTime")
        RAW[c] = d
        DEPTH[c] = {k: span(v) for k, v in d.items()}
        P(f"⓪ {c}: " + " · ".join(f"{k} {v[0]} from {v[1]}" for k, v in DEPTH[c].items())
          + f" · {n1 + n2 + n3 + n4 + n5 + n6 + n7} requests · {time.time() - t1:.0f}s")
OUT["depth"] = DEPTH

# ── the public liquidation orders: how far back (a live line only)
LIQ = {}
if not DRY:
    for fam in ("BTC-USDT", "ETH-USDT", "XRP-USDT"):
        allr, cur, n = [], None, 0
        for _ in range(30):
            d, code = okx(f"/api/v5/public/liquidation-orders?instType=SWAP&instFamily={fam}&state=filled&limit=100" + (f"&after={cur}" if cur else ""))
            n += 1
            if not d:
                break
            det = [x for g in d for x in (g.get("details") or [])]
            if not det:
                break
            allr += det
            old = min(int(x.get("ts") or 0) for x in det)
            if cur is not None and old >= int(cur):
                break
            cur = old
            time.sleep(0.25)
        ts = [int(x.get("ts") or 0) // 1000 for x in allr if x.get("ts")]
        LIQ[fam] = {"n": len(allr), "pages": n, "first": min(ts) if ts else None, "last": max(ts) if ts else None,
                    "sample": allr[:1]}
        P(f"⑤ liquidations {fam}: {len(allr)} orders in {n} pages · "
          + (f"{time.strftime('%Y-%m-%d %H:%M', time.gmtime(min(ts)))} ⇒ {time.strftime('%Y-%m-%d %H:%M', time.gmtime(max(ts)))}" if ts else "none")
          + f" · sample {json.dumps(allr[:1])[:200]}")
OUT["liq"] = LIQ


# ── features per coin (hourly grid = the perpetual's candles)
def zs(x, win=None, mn=None):
    """z-score of x[i] vs x[i−win … i−1] (only the past) — NaN-aware rolling sums"""
    win, mn = win or D * 90, mn or D * 30
    v = np.where(np.isfinite(x), x, 0.0)
    k = np.isfinite(x).astype(float)
    c1, c2, cn = np.concatenate([[0], np.cumsum(v)]), np.concatenate([[0], np.cumsum(v * v)]), np.concatenate([[0], np.cumsum(k)])
    n = len(x)
    out = np.full(n, np.nan)
    i = np.arange(n)
    a = np.maximum(0, i - win)
    s1, s2, sn = c1[i] - c1[a], c2[i] - c2[a], cn[i] - cn[a]
    with np.errstate(divide="ignore", invalid="ignore"):
        mu = s1 / sn
        sd = np.sqrt(np.maximum(s2 / sn - mu * mu, 0))
        z = (x - mu) / sd
    ok = (sn >= mn) & (sd > 0) & np.isfinite(x)
    out[ok] = z[ok]
    return out


def rmean(x, win):
    v = np.where(np.isfinite(x), x, 0.0)
    k = np.isfinite(x).astype(float)
    c1, cn = np.concatenate([[0], np.cumsum(v)]), np.concatenate([[0], np.cumsum(k)])
    i = np.arange(len(x)) + 1
    a = np.maximum(0, i - win)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = (c1[i] - c1[a]) / (cn[i] - cn[a])
    r[(cn[i] - cn[a]) < max(1, win // 2)] = np.nan
    return r


F = {}
for c, d in RAW.items():
    ts = np.array(sorted(d["px"]), dtype=np.int64)
    n = len(ts)
    if n < D * 120:
        P(f"{c}: only {n} bars — skipped")
        continue
    ix = {int(t): i for i, t in enumerate(ts)}

    def col(name, j, fn=float):
        a = np.full(n, np.nan)
        for t, row in d.get(name, {}).items():
            i = ix.get(int(t))
            if i is not None:
                try:
                    a[i] = fn(row[j])
                except Exception:
                    pass
        return a
    C, Hh, L = col("px", 4), col("px", 2), col("px", 3)
    I = col("idx", 4)
    OI = col("oi", 2)                                              # open interest in coins (so the price alone doesn't move it)
    LS, TOP = col("ls", 1), col("top", 1)
    TS_, TB = col("tk", 1), col("tk", 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        prem = C / I - 1
        prem8 = rmean(prem, 8) if D == 24 else prem
        oi24 = np.concatenate([np.full(D, np.nan), OI[D:] / OI[:-D] - 1])
        tb24, ts24 = rmean(TB, D) * D, rmean(TS_, D) * D
        tk24 = tb24 / (tb24 + ts24)
        ret24 = np.concatenate([np.full(D, np.nan), C[D:] / C[:-D] - 1])
    # the usual one-day move (past 90 days)
    s24 = rmean(np.abs(ret24), D * 90)
    # outcomes
    fw = {}
    for h in HZ:
        lo = np.full(n, np.nan)
        hi = np.full(n, np.nan)
        end = np.full(n, np.nan)
        for i in range(n - h):
            if ts[i + h] - ts[i] != h * H:
                continue
            seg_l, seg_h = L[i + 1:i + h + 1], Hh[i + 1:i + h + 1]
            if np.isfinite(seg_l).all() and np.isfinite(seg_h).all() and np.isfinite(C[i]):
                lo[i] = seg_l.min() / C[i] - 1
                hi[i] = seg_h.max() / C[i] - 1
                end[i] = C[i + h] / C[i] - 1
        fw[h] = (lo, hi, end)
    # the real funding vs the premium stand-in (overlap)
    fr = []
    for t, row in d.get("fund", {}).items():
        i = ix.get(int(t))
        if i is not None and np.isfinite(prem8[i - 1] if i else np.nan):
            try:
                fr.append((float(row.get("realizedRate") or row.get("fundingRate")), float(prem8[i - 1])))
            except Exception:
                pass
    corr = float(np.corrcoef(np.array(fr).T)[0, 1]) if len(fr) > 30 else None
    F[c] = {"ts": ts, "z": {"prem": zs(prem8), "oi": zs(oi24), "ls": zs(LS), "top": zs(TOP), "tk": zs(tk24), "ret": zs(ret24)},
            "s24": s24, "fw": fw, "fund_corr": corr, "fund_n": len(fr)}
    P(f"① {c}: {n} bars · premium↔real funding corr {corr if corr is None else round(corr, 2)} ({len(fr)}) · "
      + " · ".join(f"{k} {int(np.isfinite(v).sum())}" for k, v in F[c]["z"].items()))
OUT["fund_corr"] = {c: (f["fund_corr"], f["fund_n"]) for c, f in F.items()}
COIN_MONTHS = sum((int(f["ts"][-1]) - int(f["ts"][0])) / (30 * DAY) for f in F.values())

# ── signals ⇒ episodes ⇒ outcomes
SIG = {
    "premium": lambda z, s, th: s * z["prem"] >= th,
    "OI up": lambda z, s, th: z["oi"] >= th,
    "accounts": lambda z, s, th: s * z["ls"] >= th,
    "top traders": lambda z, s, th: s * z["top"] >= th,
    "takers": lambda z, s, th: s * z["tk"] >= th,
    "premium+OI": lambda z, s, th: (s * z["prem"] >= th) & (z["oi"] >= th),
    "premium+accounts": lambda z, s, th: (s * z["prem"] >= th) & (s * z["ls"] >= th),
    "OI+accounts": lambda z, s, th: (z["oi"] >= th) & (s * z["ls"] >= th),
    "premium+OI+accounts": lambda z, s, th: (s * z["prem"] >= th) & (z["oi"] >= th) & (s * z["ls"] >= th),
    "premium+OI+takers": lambda z, s, th: (s * z["prem"] >= th) & (z["oi"] >= th) & (s * z["tk"] >= th),
    "2 of 4": lambda z, s, th: (np.nan_to_num(s * z["prem"] >= th).astype(int) + np.nan_to_num(z["oi"] >= th).astype(int)
                                + np.nan_to_num(s * z["ls"] >= th).astype(int) + np.nan_to_num(s * z["tk"] >= th).astype(int)) >= 2,
    "3 of 4": lambda z, s, th: (np.nan_to_num(s * z["prem"] >= th).astype(int) + np.nan_to_num(z["oi"] >= th).astype(int)
                                + np.nan_to_num(s * z["ls"] >= th).astype(int) + np.nan_to_num(s * z["tk"] >= th).astype(int)) >= 3,
    "premium+OI+price ran": lambda z, s, th: (s * z["prem"] >= th) & (z["oi"] >= th) & (s * z["ret"] >= th),
    "(control) price ran only": lambda z, s, th: (s * z["ret"] >= th) & ~(s * z["prem"] >= 1.0) & ~(z["oi"] >= 1.0),
}
K = 1.5                                                          # «sharp» = 1.5 × the coin's usual 24-h move


def outcome(f, i, s, h):
    """s = +1 crowded long (fear a drop) · −1 crowded short (fear a jump) ⇒ (sharp against?, sharp either way?, signed end move against)"""
    lo, hi, end = f["fw"][h]
    sc = f["s24"][i]
    if not (np.isfinite(lo[i]) and np.isfinite(sc) and sc > 0):
        return None
    adv = -lo[i] if s > 0 else hi[i]
    fav = hi[i] if s > 0 else -lo[i]
    return (adv >= K * sc, (adv >= K * sc) or (fav >= K * sc), -s * end[i])


def stats(hits):
    n = len(hits)
    if not n:
        return {"n": 0}
    a = sum(1 for x in hits if x[0]) / n
    e = sum(1 for x in hits if x[1]) / n
    m_ = sum(x[2] for x in hits) / n
    return {"n": n, "against": a, "either": e, "end": m_}


# the usual: every hour (and one hour a day ⇒ the episode-like base)
BASE = {}
for h in HZ:
    for s in (1, -1):
        v = []
        for c, f in F.items():
            for i in range(D * 30, len(f["ts"]), D):
                o = outcome(f, i, s, h)
                if o:
                    v.append(o)
        BASE[(h, s)] = stats(v)
OUT["base"] = {f"{hl(h)} {'long' if s > 0 else 'short'}": v for (h, s), v in BASE.items()}
P("the usual (one bar a day, every coin): " + " · ".join(f"{hl(h)} {'long' if s > 0 else 'short'}: against {v['against'] * 100:.1f}% either {v['either'] * 100:.1f}%"
                                                        for (h, s), v in BASE.items() if v.get("n")))


def z_of(p, p0, n):
    return (p - p0) / math.sqrt(p0 * (1 - p0) / n) if (n and 0 < p0 < 1) else None


RES = {}
for th in (1.5, 2.0):
    for nm, fn in SIG.items():
        for s in (1, -1):
            eps = []                                              # (coin, i, t)
            for c, f in F.items():
                with np.errstate(invalid="ignore"):
                    on = np.nan_to_num(fn(f["z"], s, th)).astype(bool)
                last = -10 ** 9
                for i in np.nonzero(on)[0]:
                    if i - last >= COOL:
                        eps.append((c, int(i), int(f["ts"][i])))
                    last = i                                      # a spell ⇒ one episode (re-arms after a quiet day — 3 days by day)
            key = f"{nm} ≥{th} {'long' if s > 0 else 'short'}"
            if not eps:
                RES[key] = {"n": 0}
                continue
            o = {}
            for h in HZ:
                hits = [(e, outcome(F[e[0]], e[1], s, h)) for e in eps]
                hits = [(e, x) for e, x in hits if x]
                st = stats([x for _, x in hits])
                b = BASE[(h, s)]
                st["base_against"], st["base_either"] = b.get("against"), b.get("either")
                st["x"] = (st["against"] / b["against"]) if (st.get("n") and b.get("against")) else None
                st["z"] = z_of(st.get("against", 0), b.get("against", 0), st.get("n", 0))
                if h == HM and hits:
                    st["days"] = len({e[2] // DAY for e, _ in hits})          # different days (the coins move together)
                    tmid = sorted(e[2] for e, _ in hits)[len(hits) // 2]
                    st["halves"] = [stats([x for e, x in hits if e[2] < tmid]).get("against"), stats([x for e, x in hits if e[2] >= tmid]).get("against")]
                    pc = {}
                    for e, x in hits:
                        pc.setdefault(e[0], []).append(x)
                    st["per_coin"] = {k: (len(v), round(sum(1 for y in v if y[0]) / len(v), 3)) for k, v in pc.items()}
                    st["per_month"] = round(len(hits) / max(COIN_MONTHS, 1e-9) * len(F), 2)     # all the coins together, a month
                o[hl(h)] = st
            RES[key] = o
            s24 = o.get(hl(HM), {})
            if s24.get("n", 0) >= 5:
                P(f"② {key}: {s24['n']} episodes on {s24.get('days')} days · {hl(HM)} against {s24['against'] * 100:.1f}% vs {s24['base_against'] * 100:.1f}% "
                  f"(×{s24['x']:.2f} · z {s24['z']:+.1f}) · either {s24['either'] * 100:.1f}% vs {s24['base_either'] * 100:.1f}% · "
                  f"end {s24['end'] * 100:+.2f}% · {hl(HZ[0])} ×{(o[hl(HZ[0])].get('x') or 0):.2f} · {hl(HZ[1])} ×{(o[hl(HZ[1])].get('x') or 0):.2f} · "
                  f"halves {[round(x * 100, 1) if x is not None else None for x in s24.get('halves', [])]}")
OUT["signals"] = RES

# ── market-wide: ≥ 40% of the coins crowded at once (premium + OI ≥ 1.5) ⇒ Bitcoin and the average coin, next 24 h
MW = {}
if "BTC" in F:
    allt = sorted(set(int(t) for f in F.values() for t in f["ts"]))
    for s in (1, -1):
        cnt = {}
        for c, f in F.items():
            with np.errstate(invalid="ignore"):
                on = np.nan_to_num((s * f["z"]["prem"] >= 1.5) & (f["z"]["oi"] >= 1.5)).astype(bool)
            for i in np.nonzero(on)[0]:
                cnt.setdefault(int(f["ts"][i]), set()).add(c)
        bt = {int(t): i for i, t in enumerate(F["BTC"]["ts"])}
        hits, last = [], -10 ** 12
        for t in sorted(cnt):
            if len(cnt[t]) >= 0.4 * len(F) and t - last >= DAY and t in bt:
                o = outcome(F["BTC"], bt[t], s, HM)
                if o:
                    hits.append(o)
                last = t
        st = stats(hits)
        b = BASE[(HM, s)]
        st["x"] = (st["against"] / b["against"]) if (st.get("n") and b.get("against")) else None
        MW["long" if s > 0 else "short"] = st
        if st.get("n"):
            P(f"③ market-wide crowded {'long' if s > 0 else 'short'} (≥ 40% of coins): {st['n']} days · Bitcoin {hl(HM)} against {st['against'] * 100:.1f}% "
              f"vs usual {b['against'] * 100:.1f}% (×{st['x']:.2f}) · end {st['end'] * 100:+.2f}%")
OUT["market"] = MW
# ── the best (≥ 30 episodes, both halves above the usual)
best = []
for k, o in RES.items():
    s24 = (o or {}).get(hl(HM)) or {}
    if s24.get("n", 0) >= 30 and s24.get("x"):
        hv = s24.get("halves") or [None, None]
        ok = all(x is not None and x > s24["base_against"] for x in hv)
        best.append((s24["x"], k, s24["n"], s24.get("z"), ok, s24.get("days")))
best.sort(reverse=True)
for x, k, n, z, ok, dd in best[:12]:
    P(f"④ {k}: ×{x:.2f} · {n} episodes on {dd} days · z {z:+.1f} · both halves above the usual: {'yes' if ok else 'no'}")
OUT["best"] = best[:20]
OUT["took_s"] = round(time.time() - T0)
json.dump(OUT, open(f"/tmp/holycrowd_{BAR}.json", "w"), ensure_ascii=False, default=lambda o: o.tolist() if hasattr(o, "tolist") else float(o))
P(f"done · {time.time() - T0:.0f}s · /tmp/holycrowd_{BAR}.json")
