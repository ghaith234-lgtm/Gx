# 🔬 Holy «next move» combinations (v3.37.7 · the owner 10-12: «كلهم سويهم» — «نقيس الاجتماعات»)
#    The 🌋 notice (v3.37.6) fires when two DIFFERENT signs meet. Each sign was measured ALONE (high implied volatility ×1.29 the week
#    after · a VIX jump ×1.11 · US-event days ×1.09); the meeting itself never was. Is two-together really bigger than one alone?
#    Real public data, with the dashboard's own fetchers and definitions:
#    · DVOL (Deribit · BTC and ETH, daily since 2021) — «high» = at or above 80% of its own past (≥ 120 days · up to 800, as live)
#    · VIX (CBOE CSV) — «a jump» = +25% or more over 5 trading days (the last value known that day)
#    · US events — the Fed's rate decisions (its public calendar page) and the jobs report (the BLS rule: the third Friday after the
#      week that holds the 12th) — «hot» = one of them during the next day (as live: within 24 h). CPI has no public keyless history ⇒
#      left out (the live sign also counts CPI · so this is a lower bound of the event sign)
#    · Bitcoin's and Ethereum's daily closes (OKX public · UTC days)
#    For every day: how many DIFFERENT signs (0–3, the two volatilities = one sign, as live) ⇒ the move the next day and the next 7 days
#    vs the usual (mean |move| ÷ the mean over all days · ×) · the chance of a big day (|1-day move| ≥ 1.5 × the usual) · halves ·
#    the meetings as episodes (the first day of ≥ 2) · each pair · each sign alone (without the others)
#    Lines HOLYCOMBO + /tmp/holycombo.json. Public data only — no keys, no orders, no notifications.
#    python3 ci/move_combo.py Holy_Dashboard.pyw      (COMBO_DRY=1 ⇒ synthetic data, no network — for the local check)
import datetime as dt, importlib.machinery, importlib.util, json, math, os, random, re, shutil, sys, tempfile, time

DASH = os.path.abspath(sys.argv[1])
R = tempfile.mkdtemp(prefix="combo_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd", ld))
sys.argv = ["x"]
ld.exec_module(m)
m.tg_send = lambda *a, **k: True
m.app_feed_push = lambda *a, **k: True
m._okx_post = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no orders"))
m.PRO_KEEP = 10 ** 6                                     # the whole history (live keeps 800 days)
DRY = os.environ.get("COMBO_DRY") == "1"
T0 = time.time()
DAY = 86400
OUT = {"version": m.APP_VERSION}


def P(*a):
    print("HOLYCOMBO", *a, flush=True)


P("dashboard", m.APP_VERSION)


def closes(sym):
    """OKX public daily (UTC) closes ⇒ {day start: close}"""
    out, cur = {}, None
    for _ in range(40):
        r = m._okx_pub(f"/api/v5/market/history-candles?instId={sym}&bar=1Dutc&limit=100" + (f"&after={cur}" if cur else ""))
        d = (r or {}).get("data") or []
        if not d:
            break
        for x in d:
            if str(x[-1]) == "1":
                out[int(x[0]) // 1000 // DAY * DAY] = float(x[4])
        cur = d[-1][0]
        time.sleep(0.1)
    return out


def fomc():
    """the Fed's public calendar page ⇒ the decision days (the last day of each meeting)"""
    t = m._pro_text("https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm", timeout=30) or ""
    days = set()
    for blk in re.finditer(r"(\d{4}) FOMC Meetings(.*?)(?=\d{4} FOMC Meetings|$)", t, re.S):
        y = int(blk.group(1))
        for mm, dd in re.findall(r'fomc-meeting__month[^>]*>\s*<strong>([A-Za-z/]+)</strong>.*?fomc-meeting__date[^>]*>\s*([0-9]+(?:-[0-9]+)?)', blk.group(2), re.S):
            try:
                mon = mm.split("/")[-1][:3]
                last = int(dd.split("-")[-1])
                mo = dt.datetime.strptime(mon, "%b").month
                days.add(int(dt.datetime(y, mo, last, tzinfo=dt.timezone.utc).timestamp()))
            except Exception:
                continue
    return days


def nfp(y0, y1):
    """the jobs report by the BLS rule: the third Friday after the Saturday that ends the week holding the 12th (released the next month)"""
    out = set()
    for y in range(y0, y1 + 1):
        for mo in range(1, 13):
            d12 = dt.date(y, mo, 12)
            sat = d12 + dt.timedelta(days=(5 - d12.weekday()) % 7)
            rel = sat + dt.timedelta(days=20)
            out.add(int(dt.datetime(rel.year, rel.month, rel.day, tzinfo=dt.timezone.utc).timestamp()))
    return out


def synth():
    rnd = random.Random(3)
    d0 = (int(time.time()) // DAY - 1500) * DAY
    dv, vix, cl = {}, {}, {"BTC": {}, "ETH": {}}
    v, x, p = 60.0, 18.0, {"BTC": 30000.0, "ETH": 2000.0}
    for i in range(1500):
        t = d0 + i * DAY
        v = max(25.0, v + rnd.gauss(0, 2))
        x = max(10.0, x * math.exp(rnd.gauss(0, 0.05)))
        dv[t], vix[t] = v, x
        for c in p:
            p[c] *= math.exp(rnd.gauss(0, 0.012 * (v / 50.0) * (1.4 if x > 25 else 1.0)))
            cl[c][t] = p[c]
    return dv, vix, cl


if DRY:
    dvb, vix, CL = synth()
    DV = {"BTC": dvb, "ETH": dict(dvb)}
    EV = set(list(nfp(2021, 2026)))
else:
    db = {}
    m._pro_dv(db, time.time())
    m._pro_vix(db, time.time())
    DV = {c: {int(k): float(v) for k, v in ((db.get("dv") or {}).get(c) or {}).get("d", {}).items()} for c in ("BTC", "ETH")}
    vix = {int(k): float(v) for k, v in ((db.get("vix") or {}).get("d") or {}).items()}
    CL = {c: closes(f"{c}-USDT") for c in ("BTC", "ETH")}
    fo = fomc()
    EV = fo | nfp(2020, 2026)
    P(f"⓪ DVOL BTC {len(DV['BTC'])} · ETH {len(DV['ETH'])} days · VIX {len(vix)} days · closes BTC {len(CL['BTC'])} · ETH {len(CL['ETH'])} · "
      f"Fed decisions {len(fo)} ({sorted(time.strftime('%Y', time.gmtime(t)) for t in fo)[:1]}…) · jobs reports {len(EV) - len(fo)}")
    OUT["n"] = {"dv": {c: len(v) for c, v in DV.items()}, "vix": len(vix), "fomc": len(fo)}

# ── the signs per day (the past only)
DAYS = sorted(set(CL["BTC"]) & set(DV["BTC"]))
vk = sorted(vix)


def dv_high(c, t, hist):
    h = hist[c]
    if len(h) < 120:
        return False
    w = h[-800:]
    return sum(1 for v in w if v <= w[-1]) / len(w) >= 0.8


def vix_jump(t):
    import bisect
    j = bisect.bisect_right(vk, t) - 1
    if j < 5:
        return False
    return vix[vk[j]] / vix[vk[j - 5]] - 1 >= 0.25


SG = {}
hist = {"BTC": [], "ETH": []}
for t in DAYS:
    for c in ("BTC", "ETH"):
        if t in DV[c]:
            hist[c].append(DV[c][t])
    s = set()
    if any(t in DV[c] and dv_high(c, t, hist) for c in ("BTC", "ETH")):
        s.add("dv")
    if vix_jump(t):
        s.add("vix")
    if (t + DAY) in EV:                                   # an event during the next day (the day that starts at t + DAY)
        s.add("cal")
    SG[t] = s


def moves(c, h):
    out = {}
    cl = CL[c]
    for t in DAYS:
        a, b = cl.get(t), cl.get(t + h * DAY)                 # from the close the sign is read at
        if a and b:
            out[t] = abs(b / a - 1)
    return out


RES = {}
for c in ("BTC", "ETH"):
    M1, M7 = moves(c, 1), moves(c, 7)
    u1 = sum(M1.values()) / len(M1)
    u7 = sum(M7.values()) / len(M7)
    big = 1.5 * u1
    b_big = sum(1 for v in M1.values() if v >= big) / len(M1)
    tmid = DAYS[len(DAYS) // 2]

    def grp(sel, name):
        d1 = [M1[t] for t in DAYS if sel(SG[t]) and t in M1]
        d7 = [M7[t] for t in DAYS if sel(SG[t]) and t in M7]
        if len(d1) < 5:
            P(f"① {c} {name}: {len(d1)} days — too few")
            return
        hv, h1 = [], []
        for half in (0, 1):
            v = [M7[t] for t in DAYS if sel(SG[t]) and t in M7 and ((t < tmid) == (half == 0))]
            hv.append(round(sum(v) / len(v) / u7, 2) if len(v) >= 3 else None)
            v = [M1[t] for t in DAYS if sel(SG[t]) and t in M1 and ((t < tmid) == (half == 0))]
            h1.append((round(sum(v) / len(v) / u1, 2), round(sum(1 for x in v if x >= big) / len(v), 3), len(v)) if len(v) >= 3 else None)
        r = {"n": len(d1), "x1": round(sum(d1) / len(d1) / u1, 2), "x7": round(sum(d7) / len(d7) / u7, 2) if d7 else None,
             "big": round(sum(1 for v in d1 if v >= big) / len(d1), 3), "halves7": hv, "halves1": h1}
        RES[f"{c} {name}"] = r
        P(f"① {c} {name}: {r['n']} days · next day ×{r['x1']} · next 7 days ×{r['x7']} · a big day {r['big'] * 100:.1f}% vs {b_big * 100:.1f}% · "
          f"7-day halves {hv} · next-day halves (×, big day, days) {h1}")

    P(f"⓪ {c}: {len(DAYS)} days · the usual move 1 day {u1 * 100:.2f}% · 7 days {u7 * 100:.2f}% · a big day (≥ {big * 100:.1f}%) {b_big * 100:.1f}%")
    grp(lambda s: not s, "no sign")
    for k in ("dv", "vix", "cal"):
        grp(lambda s, k=k: s == {k}, f"{k} alone")
        grp(lambda s, k=k: k in s, f"{k} (any)")
    for a, b in (("dv", "vix"), ("dv", "cal"), ("vix", "cal")):
        grp(lambda s, a=a, b=b: a in s and b in s, f"{a}+{b}")
    grp(lambda s: len(s) == 1, "exactly 1 sign")
    grp(lambda s: len(s) >= 2, "2 or more (the notice)")
    grp(lambda s: len(s) >= 3, "all 3")
    # the notice as episodes: the first day of ≥ 2 (re-armed when it drops below 2)
    ep, on = [], False
    for t in DAYS:
        now_ = len(SG[t]) >= 2
        if now_ and not on:
            ep.append(t)
        on = now_
    eb = [M1[t] >= big for t in ep if t in M1]
    e1 = [M1[t] for t in ep if t in M1]
    e7 = [M7[t] for t in ep if t in M7]
    if e1:
        RES[f"{c} episodes"] = {"n": len(ep), "x1": round(sum(e1) / len(e1) / u1, 2), "x7": round(sum(e7) / len(e7) / u7, 2) if e7 else None,
                                "per_year": round(len(ep) / (len(DAYS) / 365.0), 1)}
        P(f"② {c} the notice as episodes (the first day of a meeting): {len(ep)} ({RES[f'{c} episodes']['per_year']}/year) · next day "
          f"×{RES[f'{c} episodes']['x1']} (a big day {100.0 * sum(eb) / max(1, len(eb)):.0f}% vs {b_big * 100:.0f}%) · next 7 days ×{RES[f'{c} episodes']['x7']} · "
          f"per year {dict(sorted(__import__('collections').Counter(time.strftime('%Y', time.gmtime(t)) for t in ep).items()))}")
    # the hindsight variant: «high» = the top fifth of the WHOLE history (seeing the future) — what a look-ahead measure would say
    allv = sorted(DV[c].values())
    q80 = allv[int(0.8 * len(allv))] if allv else None
    if q80 is not None:
        hs1 = [M1[t] for t in DAYS if DV[c].get(t, 0) >= q80 and t in M1]
        hs7 = [M7[t] for t in DAYS if DV[c].get(t, 0) >= q80 and t in M7]
        if hs1 and hs7:
            P(f"③ {c} DVOL in the top fifth of the WHOLE history (hindsight · {len(hs1)} days): next day ×{sum(hs1) / len(hs1) / u1:.2f} · "
              f"next 7 days ×{sum(hs7) / len(hs7) / u7:.2f}  ⇐ vs the live rule (the past only): see «dv (any)» above")
OUT["res"] = RES
json.dump(OUT, open("/tmp/holycombo.json", "w"), ensure_ascii=False, default=str)
P(f"done · {time.time() - T0:.0f}s · /tmp/holycombo.json")
