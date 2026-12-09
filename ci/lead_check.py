# 🔬 Holy Bitcoin-lead check (v3.37.6 · the owner 09-12: «٣ اوكي» — an alert BEFORE the coins move: «البيتكوين يسبق العملات»)
#    When Bitcoin moves hard within minutes, do the other coins move AFTER it (time left to warn) or WITH it (nothing left to warn)?
#    Real OKX public candles, the dashboard's own fetch (_fc_okx_rows):
#    --part=5m  5-minute candles · 365 days · 30+ coins: Bitcoin moves ≥ X% within W minutes (seen at the candle's close, first crossing,
#               one alert per hour) ⇒ for each coin: what it had already moved by then (vs beta × Bitcoin's move) · its move over the next
#               5 · 15 · 30 · 60 · 240 min in Bitcoin's direction · «touch first» (0.3 / 0.5 / 1% further in Bitcoin's direction before the
#               same against, within 30 and 60 min) vs the same at random moments · halves · per coin · alerts per month
#    --part=1m  1-minute candles · 90 days · Bitcoin + 11 coins: lag correlation (coin minute t vs Bitcoin minute t−k, k = 0…5) · the
#               same events at 1-minute detection (3 · 5 · 10 min windows) ⇒ the next 1 · 3 · 5 · 15 · 30 minutes
#    Lines HOLYLEAD + /tmp/holylead_<part>.json. Public data only — no keys, no orders, no notifications.
#    python3 ci/lead_check.py Holy_Dashboard.pyw --part=5m      (LEAD_DRY=1 ⇒ synthetic prices, no network — for the local check)
import importlib.machinery, importlib.util, json, math, os, random, shutil, sys, tempfile, time
import numpy as np

DASH = os.path.abspath(sys.argv[1])
PART = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--part=")), "5m")
R = tempfile.mkdtemp(prefix="lead_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd", ld))
sys.argv = ["x"]
ld.exec_module(m)
m.tg_send = lambda *a, **k: True
m.app_feed_push = lambda *a, **k: True
m._okx_post = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no orders"))
DRY = os.environ.get("LEAD_DRY") == "1"
T0 = time.time()
DAY = 86400
OUT = {"version": m.APP_VERSION, "part": PART}


def P(*a):
    print("HOLYLEAD", *a, flush=True)


OWN = ["XRP-USDT", "SUI-USDT", "SOL-USDT", "ASTER-USDT", "XLM-USDT"]
if PART == "5m":
    STEP, BAR, DAYS = 300, "5m", 365
    COINS = list(dict.fromkeys(["BTC-USDT"] + list(m.MKT_COINS) + OWN + ["TON-USDT", "PEPE-USDT", "WIF-USDT", "TRUMP-USDT"]))
    WINS = (1, 3, 6)                       # bars: 5 · 15 · 30 min
    XS = (0.007, 0.01, 0.015, 0.02, 0.03)
    HS = (1, 3, 6, 12, 48)                 # 5 · 15 · 30 · 60 · 240 min
    TOUCH = ((0.003, 6), (0.005, 6), (0.01, 6), (0.005, 12), (0.01, 12))
    COOL = 12                              # one alert an hour
else:
    STEP, BAR, DAYS = 60, "1m", 90
    COINS = ["BTC-USDT", "ETH-USDT", "SOL-USDT", "XRP-USDT", "DOGE-USDT", "ADA-USDT", "LINK-USDT", "SUI-USDT", "XLM-USDT", "AVAX-USDT",
             "LTC-USDT", "ASTER-USDT"]
    WINS = (3, 5, 10)
    XS = (0.005, 0.008, 0.01, 0.015)
    HS = (1, 3, 5, 15, 30)
    TOUCH = ((0.002, 5), (0.003, 5), (0.003, 15), (0.005, 15))
    COOL = 60
P("dashboard", m.APP_VERSION, "· part", PART, "· coins", len(COINS), "· days", DAYS)


# ── the candles (public)
def candles(sym):
    """newest → oldest pages of OKX public candles ⇒ {ts: (h, l, c)} of closed candles, back DAYS"""
    stop = int(time.time()) - DAYS * DAY
    out, after, miss, n = {}, None, 0, 0
    while True:
        rows = m._fc_okx_rows(sym, BAR, after=after * 1000 if after else None, hist=True, limit=100)
        n += 1
        if not rows:
            miss += 1
            if miss >= 4 or (not out and miss >= 2):
                break
            time.sleep(1.5 * miss)
            continue
        miss = 0
        for ts, o, h, l, c, v, ok in rows:
            if ok:
                out[ts] = (h, l, c)
        old = min(r[0] for r in rows)
        if old <= stop or (after is not None and old >= after):
            break
        after = old
        time.sleep(0.09)
    return out, n


def synth():
    """LEAD_DRY: Bitcoin a random walk with jumps · each coin = beta × Bitcoin (part of it ONE bar late) + its own noise"""
    rnd = random.Random(7)
    n = int(DAYS * DAY / STEP) if PART == "1m" else 40000
    n = min(n, 40000)
    t_end = int(time.time()) // STEP * STEP - STEP
    ts = [t_end - (n - 1 - i) * STEP for i in range(n)]
    sd = 0.0012 if PART == "5m" else 0.0006
    b = []
    for i in range(n):
        r = rnd.gauss(0, sd)
        if rnd.random() < 0.002:
            r += rnd.choice((-1, 1)) * rnd.uniform(0.006, 0.02)
        b.append(r)
    data = {}
    for j, s in enumerate(COINS):
        if s == "ASTER-USDT":
            continue                                              # «the exchange doesn't know it» path
        beta, lag = (1.0, 0.0) if s == "BTC-USDT" else (0.8 + 0.05 * (j % 7), 0.25 if j % 2 else 0.0)
        p, d = 100.0 + j, {}
        for i in range(n):
            r = (b[i] if s == "BTC-USDT" else beta * ((1 - lag) * b[i] + lag * (b[i - 1] if i else 0)) + rnd.gauss(0, sd * 0.6))
            c = p * math.exp(r)
            d[ts[i]] = (max(p, c) * (1 + abs(rnd.gauss(0, sd / 3))), min(p, c) * (1 - abs(rnd.gauss(0, sd / 3))), c)
            p = c
        data[s] = d
    return data


RAW, REQ = {}, 0
if DRY:
    RAW = synth()
else:
    for s in COINS:
        t1 = time.time()
        d, n = candles(s)
        REQ += n
        if d:
            RAW[s] = d
            P(f"⓪ {s}: {len(d)} candles · {time.strftime('%Y-%m-%d', time.gmtime(min(d)))} ⇒ {time.strftime('%Y-%m-%d %H:%M', time.gmtime(max(d)))} "
              f"· {n} requests · {time.time() - t1:.0f}s")
        else:
            P(f"⓪ {s}: no candles (the exchange doesn't list it, or it didn't answer) · {n} requests")
OUT["fetch"] = {s: {"n": len(d), "first": min(d), "last": max(d)} for s, d in RAW.items()}
if "BTC-USDT" not in RAW:
    P("⛔ no Bitcoin candles — nothing to measure")
    json.dump(OUT, open(f"/tmp/holylead_{PART}.json", "w"))
    sys.exit(1)

# ── one grid: Bitcoin's timestamps
TS = np.array(sorted(RAW["BTC-USDT"]), dtype=np.int64)
N = len(TS)
IX = {int(t): i for i, t in enumerate(TS)}
SYMS = [s for s in COINS if s in RAW]
HI, LO, CL = {}, {}, {}
for s in SYMS:
    h, l, c = np.full(N, np.nan), np.full(N, np.nan), np.full(N, np.nan)
    for t, (a, b_, cc) in RAW[s].items():
        i = IX.get(int(t))
        if i is not None:
            h[i], l[i], c[i] = a, b_, cc
    HI[s], LO[s], CL[s] = h, l, c
ALTS = [s for s in SYMS if s != "BTC-USDT"]
B = CL["BTC-USDT"]
P(f"grid: {N} {BAR} candles · {TS[0]} ⇒ {TS[-1]} · coins {len(ALTS)} · requests {REQ} · {time.time() - T0:.0f}s")


def lr(c):
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.diff(np.log(c))
    return np.concatenate([[np.nan], r])


# beta of each coin to Bitcoin (one-candle log returns, both present)
RB = lr(B)
BETA = {}
for s in ALTS:
    rc = lr(CL[s])
    ok = np.isfinite(rc) & np.isfinite(RB)
    BETA[s] = float(np.cov(rc[ok], RB[ok])[0, 1] / np.var(RB[ok])) if ok.sum() > 500 else float("nan")
OUT["beta"] = {s: round(v, 3) for s, v in BETA.items()}
P("beta to Bitcoin (one candle): " + " · ".join(f"{s.split('-')[0]} {v:.2f}" for s, v in BETA.items()))


def regular(i, w):
    return i - w >= 0 and TS[i] - TS[i - w] == w * STEP


def touch(s, i, d, th, hz):
    """after the close of candle i: does the coin go th further in direction d before th against (within hz candles)? 1 · 0 · None"""
    c0 = CL[s][i]
    if not np.isfinite(c0):
        return None
    for k in range(1, hz + 1):
        j = i + k
        if j >= N or TS[j] - TS[i] != k * STEP:
            return None
        h, l = HI[s][j], LO[s][j]
        if not (np.isfinite(h) and np.isfinite(l)):
            return None
        fav = (h / c0 - 1) if d > 0 else (1 - l / c0)
        adv = (1 - l / c0) if d > 0 else (h / c0 - 1)
        if adv >= th:
            return 0                                                  # against first (or both in the same candle — counted against)
        if fav >= th:
            return 1
    return None


def fwd(s, i, d, h):
    j = i + h
    if j >= N or TS[j] - TS[i] != h * STEP:
        return None
    a, b_ = CL[s][i], CL[s][j]
    return float(d * (b_ / a - 1)) if (np.isfinite(a) and np.isfinite(b_)) else None


def mean(v):
    v = [x for x in v if x is not None]
    return (sum(v) / len(v)) if v else None


def se(v):
    v = [x for x in v if x is not None]
    if len(v) < 3:
        return None
    mu = sum(v) / len(v)
    return math.sqrt(sum((x - mu) ** 2 for x in v) / (len(v) - 1) / len(v))


# ── the usual: random moments, random direction (the same touch / forward measures)
rnd = random.Random(11)
BASE = {}
idx = [i for i in range(max(WINS) + 1, N - max(HS) - 1)]
samp = rnd.sample(idx, min(6000, len(idx)))
for th, hz in TOUCH:
    per = []
    for i in samp:
        d = rnd.choice((-1, 1))
        v = [touch(s, i, d, th, hz) for s in ALTS]
        v = [x for x in v if x is not None]
        if v:
            per.append(sum(v) / len(v))
    BASE[f"t{th}_{hz}"] = mean(per)
for h in HS:
    per = []
    for i in samp:
        v = [fwd(s, i, 1, h) for s in ALTS]
        v = [abs(x) for x in v if x is not None]
        if v:
            per.append(sum(v) / len(v))
    BASE[f"abs{h}"] = mean(per)
OUT["base"] = BASE
P("the usual (random moments): " + " · ".join(f"{k} {v * 100:.2f}%" for k, v in BASE.items() if v is not None))


def mins(h):
    return f"{h * STEP // 60}m"


RES = {}
HALF = TS[0] + (TS[-1] - TS[0]) // 2
months = (TS[-1] - TS[0]) / (30 * DAY)
for w in WINS:
    for X in XS:
        ev, last = [], -10 ** 9
        prev_hit = False
        for i in range(w, N - 1):
            if not regular(i, w) or not (np.isfinite(B[i]) and np.isfinite(B[i - w])):
                prev_hit = False
                continue
            r = B[i] / B[i - w] - 1
            hit = abs(r) >= X
            if hit and not prev_hit and i - last >= COOL:
                ev.append((i, 1 if r > 0 else -1, r))
                last = i
            prev_hit = hit
        key = f"W{w * STEP // 60}m X{X * 100:g}%"
        if not ev:
            RES[key] = {"n": 0}
            P(f"① {key}: no events")
            continue
        rows = []
        for i, d, r in ev:
            row = {"t": int(TS[i]), "d": d, "btc": r, "btc_f": {mins(h): fwd("BTC-USDT", i, d, h) for h in HS}}
            done, share = [], []
            for s in ALTS:
                a, b_ = CL[s][i], CL[s][i - w]
                if np.isfinite(a) and np.isfinite(b_):
                    al = d * (a / b_ - 1)
                    done.append(al)
                    if np.isfinite(BETA.get(s, np.nan)) and abs(BETA[s] * r) > 1e-9:
                        share.append(al / abs(BETA[s] * r))
            row["already"] = mean(done)
            row["share"] = mean(share)
            row["f"] = {mins(h): mean([fwd(s, i, d, h) for s in ALTS]) for h in HS}
            row["touch"] = {}
            for th, hz in TOUCH:
                v = [touch(s, i, d, th, hz) for s in ALTS]
                v = [x for x in v if x is not None]
                row["touch"][f"t{th}_{hz}"] = (sum(v) / len(v)) if v else None
            row["own"] = {s: {"already": (d * (CL[s][i] / CL[s][i - w] - 1)) if (np.isfinite(CL[s][i]) and np.isfinite(CL[s][i - w])) else None,
                              "f": {mins(h): fwd(s, i, d, h) for h in HS},
                              "t": touch(s, i, d, 0.005, HS[2] if PART == "5m" else 15)} for s in OWN if s in CL}
            rows.append(row)

        def summ(rs):
            o = {"n": len(rs), "per_month": round(len(rs) / max(months, 1e-9), 2),
                 "btc_move": mean([abs(x["btc"]) for x in rs]), "already": mean([x["already"] for x in rs]), "share": mean([x["share"] for x in rs]),
                 "btc_f": {k: mean([x["btc_f"][k] for x in rs]) for k in rs[0]["btc_f"]},
                 "f": {k: mean([x["f"][k] for x in rs]) for k in rs[0]["f"]}, "f_se": {k: se([x["f"][k] for x in rs]) for k in rs[0]["f"]},
                 "touch": {k: mean([x["touch"][k] for x in rs]) for k in rs[0]["touch"]},
                 "touch_se": {k: se([x["touch"][k] for x in rs]) for k in rs[0]["touch"]}}
            return o
        S = summ(rows)
        S["halves"] = [summ(h_) if h_ else {"n": 0} for h_ in ([x for x in rows if x["t"] < HALF], [x for x in rows if x["t"] >= HALF])]
        S["down"] = summ([x for x in rows if x["d"] < 0]) if any(x["d"] < 0 for x in rows) else {"n": 0}
        S["up"] = summ([x for x in rows if x["d"] > 0]) if any(x["d"] > 0 for x in rows) else {"n": 0}
        S["own"] = {}
        for s in OWN:
            if s not in CL:
                continue
            v = [x["own"][s] for x in rows]
            S["own"][s] = {"already": mean([y["already"] for y in v]), "f": {k: mean([y["f"][k] for y in v]) for k in v[0]["f"]},
                           "touch": mean([y["t"] for y in v]), "n": sum(1 for y in v if y["t"] is not None)}
        S["events"] = [(x["t"], x["d"], round(x["btc"], 5)) for x in rows][-40:]
        RES[key] = S
        tk = f"t{TOUCH[1][0]}_{TOUCH[1][1]}"
        z = ((S["touch"][tk] - BASE[tk]) / S["touch_se"][tk]) if (S["touch"].get(tk) is not None and S["touch_se"].get(tk)) else None
        fm = " · ".join(f"{k} {v * 100:+.2f}%" for k, v in S["f"].items() if v is not None)
        P(f"① {key}: {S['n']} alerts ({S['per_month']}/month) · Bitcoin {S['btc_move'] * 100:.2f}% · coins already {S['already'] * 100:+.2f}% "
          f"({(S['share'] or 0) * 100:.0f}% of beta×Bitcoin) · then {fm} · touch {TOUCH[1][0] * 100:g}%/{mins(TOUCH[1][1])} "
          f"{(S['touch'][tk] or 0) * 100:.1f}% vs usual {BASE[tk] * 100:.1f}%" + (f" (z {z:+.1f})" if z is not None else "")
          + f" · halves {[round((h_.get('touch') or {}).get(tk) * 100, 1) if (h_.get('touch') or {}).get(tk) is not None else None for h_ in S['halves']]}"
          + f" · Bitcoin then {' · '.join(f'{k} {v * 100:+.2f}%' for k, v in S['btc_f'].items() if v is not None)}")
        own = " · ".join(f"{s.split('-')[0]} already {o['already'] * 100:+.2f}% then {list(o['f'].values())[2] * 100 if list(o['f'].values())[2] is not None else 0:+.2f}%"
                         f" touch {o['touch'] * 100 if o['touch'] is not None else 0:.0f}%" for s, o in S["own"].items() if o["already"] is not None)
        if own:
            P(f"   your coins: {own}")
OUT["events"] = RES

# ── lag correlation (minute / five-minute returns): coin at t vs Bitcoin at t−k
LAG = {}
for s in ALTS:
    rc = lr(CL[s])
    row = []
    for k in range(0, 6):
        a = rc[k:]
        b_ = RB[:N - k]
        ok = np.isfinite(a) & np.isfinite(b_)
        row.append(round(float(np.corrcoef(a[ok], b_[ok])[0, 1]), 3) if ok.sum() > 500 else None)
    LAG[s] = row
OUT["lag"] = LAG
avg = [mean([LAG[s][k] for s in ALTS]) for k in range(6)]
P(f"② lag correlation ({BAR}: coin at t vs Bitcoin at t−k, k = 0…5) · average {['%.3f' % x if x is not None else None for x in avg]}")
for s in ALTS:
    P(f"   {s.split('-')[0]}: {LAG[s]}")
# big Bitcoin candles: the coins' next candles in Bitcoin's direction
big = {}
for th in ((0.003, 0.005, 0.01) if PART == "5m" else (0.002, 0.003, 0.005)):
    ii = [i for i in range(1, N - 6) if np.isfinite(RB[i]) and abs(RB[i]) >= math.log(1 + th) and TS[i] - TS[i - 1] == STEP]
    o = {"n": len(ii)}
    for k in (0, 1, 2, 3, 5):
        v = []
        for i in ii:
            d = 1 if RB[i] > 0 else -1
            vals = []
            for s in ALTS:
                rc = CL[s]
                j = i + k
                if j < N and np.isfinite(rc[j]) and np.isfinite(rc[j - 1]) and TS[j] - TS[j - 1] == STEP:
                    vals.append(d * (rc[j] / rc[j - 1] - 1))
            if vals:
                v.append(sum(vals) / len(vals))
        o[f"k{k}"] = mean(v)
    big[f"{th * 100:g}%"] = o
    P(f"③ Bitcoin candle ≥ {th * 100:g}% ({len(ii)}): the coins' candle k later in its direction · "
      + " · ".join(f"k{k} {o[f'k{k}'] * 100:+.3f}%" for k in (0, 1, 2, 3, 5) if o.get(f"k{k}") is not None))
OUT["big"] = big
OUT["took_s"] = round(time.time() - T0)
json.dump(OUT, open(f"/tmp/holylead_{PART}.json", "w"), ensure_ascii=False, default=float)
P(f"done · {time.time() - T0:.0f}s · /tmp/holylead_{PART}.json")
