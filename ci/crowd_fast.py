# 🔬 Holy crowding check — FASTER (v3.37.7 · the owner 10-12: «كلهم سويهم» — «ازدحام المشترين بالساعة بدل اليوم»)
#    The live ⚖️ notice (v3.37.6) reads the perpetual's premium over the index once a day (OKX's daily close, 16:00 UTC): a premium
#    ≥ 2 deviations above its past 90 days ⇒ a sharp drop within a day ≈42% vs 24% (13 coins · 3 years). Can an HOURLY reading warn EARLIER
#    without losing that edge?
#    Real OKX public data: the perpetual's and the index's HOURLY candles (2 years) for the same 13 coins ⇒ the premium (perp / index − 1):
#    · the variants: the raw hour · the 4-hour mean · the 8-hour mean (funding is paid every 8 hours) — each as a z-score vs its own
#      past 90 days (only what was known at that hour) · thresholds 2.0 · 2.5 · 3.0 (the buyers' side only — the sellers' side never mattered)
#    · episodes: one per coin, re-armed after 24 h without the signal
#    · the outcome: a sharp drop (≥ 1.5 × the coin's usual 24-h move, at any point) within 4 · 12 · 24 h vs every hour (the usual)
#    · against the DAILY notice on the same candles: how many hours earlier the hourly one comes (median) · the share of daily notices
#      an hourly one came before (within 24 h) · and the drop already done before the notice (did it come too late?)
#    · halves · per coin · distinct days
#    PASS (decided before the run): 24-h sharp drop ≥ 1.4 × the usual · z ≥ 3 · both halves ≥ 1.2 × the usual · ≥ 100 episodes ·
#    the median lead before the daily notice ≥ 4 hours. The best passing variant becomes the live hourly notice; none ⇒ the daily stays.
#    Lines HOLYFAST + /tmp/holyfast.json. Public data only — no keys, no orders, no notifications.
#    python3 ci/crowd_fast.py Holy_Dashboard.pyw      (FAST_DRY=1 ⇒ synthetic data, no network — for the local check)
import importlib.machinery, importlib.util, json, math, os, random, shutil, sys, tempfile, time
import numpy as np

DASH = os.path.abspath(sys.argv[1])
R = tempfile.mkdtemp(prefix="fast_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd", ld))
sys.argv = ["x"]
ld.exec_module(m)
m.tg_send = lambda *a, **k: True
m.app_feed_push = lambda *a, **k: True
m._okx_post = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no orders"))
DRY = os.environ.get("FAST_DRY") == "1"
T0 = time.time()
H, DAY, DAYS = 3600, 86400, 730
COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA", "BNB", "LINK", "AVAX", "LTC", "SUI", "XLM", "ASTER"]
HZ = (4, 12, 24)
K = 1.5
OUT = {"version": m.APP_VERSION, "coins": COINS}


def P(*a):
    print("HOLYFAST", *a, flush=True)


P("dashboard", m.APP_VERSION, "· coins", len(COINS), "· hourly candles", DAYS, "days")


def okx(path):
    r = m._okx_pub(path)
    if r is None:
        return None
    return (r.get("data") or []) if str(r.get("code")) == "0" else None


def page(path):
    """newest → oldest (after = the oldest candle so far) ⇒ {ts seconds: close} of closed candles, back DAYS"""
    stop = int(time.time()) - DAYS * DAY
    out, cur, miss = {}, None, 0
    while True:
        d = okx(path + (f"&after={cur}" if cur else ""))
        if d is None:
            miss += 1
            if miss >= 5:
                break
            time.sleep(2.0 * miss)
            continue
        if not d:
            break
        miss = 0
        tt = []
        for x in d:
            try:
                t = int(x[0]) // 1000
                if str(x[-1]) == "1":
                    out[t] = (float(x[2]), float(x[3]), float(x[4]))
                tt.append(t)
            except Exception:
                continue
        if not tt or min(tt) <= stop or (cur is not None and min(tt) * 1000 >= int(cur)):
            break
        cur = min(tt) * 1000
        time.sleep(0.09)
    return out


def synth():
    """hourly random walk · crowded spells (the premium climbs for ~10 h) are followed by a sharp drop 55% of the time"""
    rnd = random.Random(7)
    t_end = int(time.time()) // H * H
    n = DAYS * 24
    data = {}
    for c in COINS[:6]:
        p, prem, spell, px, ix = 100.0, 0.0, 0, {}, {}
        for i in range(n):
            t = t_end - (n - 1 - i) * H
            if spell == 0 and rnd.random() < 0.0015:
                spell = 10
            if spell:
                prem += 0.00008
                spell -= 1
                if spell == 0 and rnd.random() < 0.55:
                    p *= 0.9
            else:
                prem = prem * 0.95 + rnd.gauss(0, 0.00003)
            p *= math.exp(rnd.gauss(0, 0.006))
            px[t] = (p * 1.002, p * 0.998, p)
            ix[t] = (0, 0, p / (1 + prem))
        data[c] = {"px": px, "idx": ix}
    return data


def zs(x, win, mn):
    v = np.where(np.isfinite(x), x, 0.0)
    k = np.isfinite(x).astype(float)
    c1, c2, cn = np.concatenate([[0], np.cumsum(v)]), np.concatenate([[0], np.cumsum(v * v)]), np.concatenate([[0], np.cumsum(k)])
    i = np.arange(len(x))
    a = np.maximum(0, i - win)
    s1, s2, sn = c1[i] - c1[a], c2[i] - c2[a], cn[i] - cn[a]
    out = np.full(len(x), np.nan)
    with np.errstate(divide="ignore", invalid="ignore"):
        mu = s1 / sn
        sd = np.sqrt(np.maximum(s2 / sn - mu * mu, 0))
        z = (x - mu) / sd
    ok = (sn >= mn) & (sd > 0) & np.isfinite(x)
    out[ok] = z[ok]
    return out


def rmean(x, w):
    v = np.where(np.isfinite(x), x, 0.0)
    k = np.isfinite(x).astype(float)
    c1, cn = np.concatenate([[0], np.cumsum(v)]), np.concatenate([[0], np.cumsum(k)])
    i = np.arange(len(x)) + 1
    a = np.maximum(0, i - w)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = (c1[i] - c1[a]) / (cn[i] - cn[a])
    r[(cn[i] - cn[a]) < max(1, w // 2)] = np.nan
    return r


# ── the data
RAW = synth() if DRY else {}
if not DRY:
    for c in COINS:
        t1 = time.time()
        px = page(f"/api/v5/market/history-candles?instId={c}-USDT-SWAP&bar=1H&limit=100")
        if not px:
            P(f"⓪ {c}: no perpetual (or no answer) — skipped")
            continue
        ix = page(f"/api/v5/market/history-index-candles?instId={c}-USDT&bar=1H&limit=100")
        RAW[c] = {"px": px, "idx": ix}
        P(f"⓪ {c}: {len(px)} perpetual · {len(ix)} index hours from {time.strftime('%Y-%m-%d', time.gmtime(min(px)))} · {time.time() - t1:.0f}s")

# ── per coin: the hourly grid · the premium variants · the outcomes · the daily notice (16:00 UTC closes · as live)
F = {}
for c, d in RAW.items():
    ts = np.array(sorted(d["px"]), dtype=np.int64)
    n = len(ts)
    if n < 24 * 150:
        continue
    Hh = np.array([d["px"][t][0] for t in ts])
    Lo = np.array([d["px"][t][1] for t in ts])
    C = np.array([d["px"][t][2] for t in ts])
    I = np.array([d["idx"].get(int(t), (0, 0, np.nan))[2] for t in ts], dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        prem = C / I - 1
        r24 = np.concatenate([np.full(24, np.nan), C[24:] / C[:-24] - 1])
    s24 = rmean(np.abs(r24), 24 * 90)
    Z = {"1h": zs(prem, 24 * 90, 24 * 30), "4h": zs(rmean(prem, 4), 24 * 90, 24 * 30), "8h": zs(rmean(prem, 8), 24 * 90, 24 * 30)}
    lo = {}
    for h in HZ:                                     # the lowest low in the next h hours vs this close
        a = np.full(n, np.nan)
        for i in range(n - h):
            if ts[i + h] - ts[i] == h * H:
                a[i] = Lo[i + 1:i + h + 1].min() / C[i] - 1
        lo[h] = a
    pre = np.full(n, np.nan)                         # the drop already done in the 24 h before (from the highest high)
    for i in range(24, n):
        pre[i] = C[i] / Hh[i - 24:i + 1].max() - 1
    # the daily notice exactly as live: the premium at each 16:00 UTC close (the 1D candle closes at the hour that opens 16:00)
    dix = [i for i in range(n) if (int(ts[i]) + H) % DAY == 16 * H]     # the hourly candle that ENDS at 16:00 UTC
    dp = np.array([prem[i] for i in dix])
    dz = zs(dp, 90, 30)
    daily = [(int(ts[dix[j]]) + H, dix[j]) for j in range(len(dix)) if np.isfinite(dz[j]) and dz[j] >= 2.0]
    dep, last = [], -10 ** 9                         # daily episodes (re-armed after 3 days, as live)
    for t, i in daily:
        if t - last >= 3 * DAY:
            dep.append((t, i))
        last = t
    F[c] = {"ts": ts, "Z": Z, "lo": lo, "s24": s24, "pre": pre, "daily": dep}

COIN_MONTHS = sum((int(f["ts"][-1]) - int(f["ts"][0])) / (30 * DAY) for f in F.values())


def outcome(f, i, h):
    sc = f["s24"][i]
    a = f["lo"][h][i]
    if not (np.isfinite(sc) and sc > 0 and np.isfinite(a)):
        return None
    return bool(-a >= K * sc)


BASE = {}
for h in HZ:
    v = [outcome(f, i, h) for f in F.values() for i in range(24 * 30, len(f["ts"]), 6)]
    v = [x for x in v if x is not None]
    BASE[h] = (sum(v) / len(v)) if v else None
P("the usual (every 6th hour, every coin): " + " · ".join(f"{h}h {BASE[h] * 100:.1f}%" for h in HZ if BASE[h]))
OUT["base"] = BASE

# the daily notice on the same hourly candles (the reference)
dv = [(c, i) for c, f in F.items() for _t, i in f["daily"]]
dres = [outcome(F[c], i, 24) for c, i in dv]
dres = [x for x in dres if x is not None]
DREF = {"n": len(dres), "against": (sum(dres) / len(dres)) if dres else None}
P(f"⓪ the daily notice (as live · 16:00 UTC): {DREF['n']} episodes · 24h sharp drop "
  + (f"{DREF['against'] * 100:.1f}% vs {BASE[24] * 100:.1f}% (×{DREF['against'] / BASE[24]:.2f})" if DREF["against"] is not None and BASE[24] else "—"))
OUT["daily"] = DREF


def zp(p, p0, n):
    return (p - p0) / math.sqrt(p0 * (1 - p0) / n) if (n and p0 and 0 < p0 < 1) else None


RES = {}
for var in ("1h", "4h", "8h"):
    for th in (2.0, 2.5, 3.0):
        eps = []
        for c, f in F.items():
            on = np.nan_to_num(f["Z"][var] >= th).astype(bool)
            last = -10 ** 9
            for i in np.nonzero(on)[0]:
                t = int(f["ts"][i])
                if t - last >= DAY:
                    eps.append((c, int(i), t + H))     # the notice goes out when the hour closes
                last = t
        if len(eps) < 5:
            continue
        r = {"n": len(eps), "per_month": round(len(eps) / max(COIN_MONTHS, 1e-9) * len(F), 2), "days": len({e[2] // DAY for e in eps})}
        for h in HZ:
            v = [outcome(F[c], i, h) for c, i, _t in eps]
            v = [x for x in v if x is not None]
            a = sum(v) / len(v) if v else None
            r[f"{h}h"] = a
            r[f"x{h}"] = (a / BASE[h]) if (a is not None and BASE[h]) else None
            r[f"z{h}"] = zp(a, BASE[h], len(v)) if a is not None else None
        tmid = sorted(e[2] for e in eps)[len(eps) // 2]
        hv = []
        for half in (0, 1):
            v = [outcome(F[c], i, 24) for c, i, t in eps if (t < tmid) == (half == 0)]
            v = [x for x in v if x is not None]
            hv.append(round(sum(v) / len(v), 3) if v else None)
        r["halves"] = hv
        r["pre"] = float(np.nanmedian([F[c]["pre"][i] for c, i, _t in eps]))
        # against the daily notice: the lead of the hourly one (the first hourly episode within the 24 h before each daily notice)
        leads, before = [], 0
        for c, f in F.items():
            et = [t for cc, _i, t in eps if cc == c]
            for t_d, _i in f["daily"]:
                pr = [t for t in et if t_d - DAY <= t <= t_d]
                if pr:
                    before += 1
                    leads.append((t_d - min(pr)) / H)
        nd = sum(len(f["daily"]) for f in F.values())
        r["lead_med"] = float(np.median(leads)) if leads else None
        r["before_share"] = (before / nd) if nd else None
        pc = {}
        for c, i, _t in eps:
            o = outcome(F[c], i, 24)
            if o is not None:
                pc.setdefault(c, []).append(o)
        r["per_coin"] = {k: (len(v), round(sum(v) / len(v), 2)) for k, v in pc.items()}
        r["pass"] = bool(r["x24"] and r["x24"] >= 1.4 and (r["z24"] or 0) >= 3 and all(x is not None and BASE[24] and x >= 1.2 * BASE[24] for x in hv)
                         and r["n"] >= 100 and (r["lead_med"] or 0) >= 4)
        key = f"{var} ≥{th}"
        RES[key] = r
        P(f"① {key}: {r['n']} episodes ({r['per_month']}/month all coins · {r['days']} days) · 24h sharp drop {r['24h'] * 100:.1f}% vs {BASE[24] * 100:.1f}% "
          f"(×{r['x24']:.2f} · z {r['z24']:+.1f}) · 12h ×{(r['x12'] or 0):.2f} · 4h ×{(r['x4'] or 0):.2f} · halves {[None if x is None else round(100 * x, 1) for x in hv]} · "
          f"before the daily notice: {0 if r['before_share'] is None else round(100 * r['before_share'])}% of them, median {r['lead_med']} h earlier · "
          f"already down {r['pre'] * 100:.2f}% from the 24-h high · PASS {'yes' if r['pass'] else 'no'}")
OUT["res"] = RES
best = sorted([(k, v) for k, v in RES.items() if v["pass"]], key=lambda kv: (-kv[1]["x24"], -kv[1]["n"]))
P("② passing: " + (" · ".join(f"{k} ×{v['x24']:.2f} ({v['n']} · {v['lead_med']} h earlier)" for k, v in best) if best else "none — the daily notice stays"))
for k, v in best[:1]:
    P(f"② the best: {k} · per coin " + " · ".join(f"{c} {x[1] * 100:.0f}% ({x[0]})" for c, x in sorted(v["per_coin"].items())))
OUT["best"] = best[0][0] if best else None
json.dump(OUT, open("/tmp/holyfast.json", "w"), ensure_ascii=False, default=str)
P(f"done · {time.time() - T0:.0f}s · /tmp/holyfast.json")
