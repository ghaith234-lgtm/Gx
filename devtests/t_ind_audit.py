# 🧭 v3.36.88 — the audit of the indicators system (the owner 30-11: «اقصد تقوية المؤشرات اقصد النظام اخاف فيه خلل»). Synthetic candles
#   (a random walk with calm and stormy spells) — properties of the code, not of a market · no network · no key:
#   ① no signal looks at a later candle: every signal of every system (3 frames) is the same when the later candles are removed
#   ② the same candle gives the same signals wherever the stored history begins (it slides by one candle every new candle): all systems —
#      the pivot ones included (their «previous day» follows the clock) — except «أقرب 8 حالات» early in a short history (it uses all the
#      history there is) · a crossing made by computer rounding is not a signal
#   ③ the 🔮/📊 readings at a candle: the same without the later candles · the same wherever the history begins («أقرب 8 حالات» included)
#   ④ the same readings and ranges in every time zone (the computer's and the program's own)
#   ⑤ the pivot = the classic pivot of the previous UTC day, by hand
#   ⑥ one bad number (NaN · ∞) does not stop the page: the answer stays valid JSON
#   ⑦ an economy source that stopped is not «now» (the record's rule: its publication delay + 4 days)
#   python3 devtests/t_ind_audit.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import hashlib, importlib.machinery, importlib.util, io, json, math, os, random, shutil, subprocess, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-") and a.endswith(".pyw")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


def load(R, tag):
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    ld = importlib.machinery.SourceFileLoader(tag, os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader(tag, ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    return m


def synth(n, dx, seed, t0=1600000000 + 8 * 3600):
    rnd = random.Random(seed); p = 1.0; s = 0.01 * math.sqrt(dx / 3600); rows = []; t0 = (t0 // dx) * dx; vol = s
    for i in range(n):
        vol = max(s * 0.3, min(s * 4, vol * math.exp(rnd.gauss(0, 0.15)) * (s / vol) ** 0.05))
        r = rnd.gauss(0.0002, vol); o = p; c = p * math.exp(r)
        h = max(o, c) * math.exp(abs(rnd.gauss(0, vol * 0.6))); l = min(o, c) * math.exp(-abs(rnd.gauss(0, vol * 0.6)))
        rows.append([t0 + i * dx, o, h, l, c, 1000 * math.exp(rnd.gauss(0, 0.5)) * (1 + 20 * abs(r))]); p = c
    return rows


if "--tz-child" in sys.argv:                       # ④ the child: one time zone
    R = tempfile.mkdtemp(prefix="t_ind_tz_")
    os.chdir(R)
    tzm = sys.argv[sys.argv.index("--tz-child") + 1]
    if tzm != "-":
        json.dump({"tz_min": int(tzm)}, open("monitor_config.json", "w"))
    m = load(R, "hd_tz")
    now = 1600000000 + 400 * 86400
    d1, h4, h1 = synth(400, 86400, 1), synth(1400, 14400, 2), synth(1400, 3600, 3)
    cdb = {"c": {"XRP-USDT": {"d": d1}, "BTC-USDT": {"d": synth(400, 86400, 4)}}, "c4": {"XRP-USDT": {"d": h4}, "BTC-USDT": {"d": synth(1400, 14400, 5)}},
           "c1": {"XRP-USDT": {"d": h1}, "BTC-USDT": {"d": synth(1400, 3600, 6)}}}
    ctx = m._sg_ctx("XRP-USDT", d1, {}, {}, None, {})
    out = {fr: sorted((k[0], k[1], v) for k, v in m._sg_events(rows, daily, ctx, t0=210, dx=dx)[1].items())
           for fr, rows, dx, daily in (("1D", d1, 86400, True), ("4H", h4, 14400, False))}
    _t = m.time.time
    m.time.time = lambda: now
    try:
        P = m.an_scan(cdb, {}, {}, ["XRP-USDT", "BTC-USDT"])
        A = {"v": 1, "since": now, "rec": {}, "pend": [], "now": None, "sent": {}}
        m._an_issue(A, P, ["4H", "1D"], now)
    finally:
        m.time.time = _t
    out["an"], out["pend"] = json.loads(json.dumps(P, default=str)), A["pend"]
    print("HASH", hashlib.sha256(json.dumps(out, sort_keys=True, default=str).encode()).hexdigest(), time.localtime(now).tm_hour)
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
    sys.exit(0)

R = tempfile.mkdtemp(prefix="t_ind_audit_")
try:
    json.dump({"wallets": []}, open(os.path.join(R, "monitor_config.json"), "w"))
    os.chdir(R)
    m = load(R, "hd_audit")
    ctx = m._sg_ctx("XRP-USDT", [], {}, {}, None, {})
    LA, SH, NS = {}, {}, {}
    for fr, dx, n, daily, seed in (("1H", 3600, 1300, False, 1), ("4H", 14400, 1300, False, 2), ("1D", 86400, 1100, True, 3)):
        rows = synth(n, dx, seed)
        D, E = m._sg_events(rows, daily, ctx, t0=210, dx=dx)
        NS[fr] = (len({k[0] for k in E}), sum(len(v) for v in E.values()))
        for k in (n - 1, n - 9, n - 300):                                      # ① بلا الشموع اللاحقة
            Ek = m._sg_events(rows[:k], daily, ctx, t0=210, dx=dx)[1]
            for key in set(E) | set(Ek):
                if [i for i in E.get(key, []) if i <= k - 1] != [i for i in Ek.get(key, []) if i <= k - 1]:
                    LA.setdefault(fr, set()).add(key[0])
        T = D["T"]
        for mm in (1, 2, 3):                                                  # ② بداية التاريخ تنزلق
            Ds, Es = m._sg_events(rows[mm:], daily, ctx, t0=210, dx=dx)
            lim = T[520]
            for key in set(E) | set(Es):
                a = {T[i] for i in E.get(key, []) if T[i] >= lim}
                b = {Ds["T"][i] for i in Es.get(key, []) if Ds["T"][i] >= lim}
                if a != b:
                    SH.setdefault(fr, set()).add(key[0])
    ok(f"① no signal looks at a later candle — every system on 3 frames ({' · '.join(f'{fr}: {a} signals {b} events' for fr, (a, b) in NS.items())}) "
       "is the same with the later candles removed", not LA and all(a >= 40 for a, b in NS.values()), LA)
    allowed = {"F-lc", "F-vote"}
    ok("② the same candle = the same signals wherever the stored history begins: the pivot signals (17 · 29 · 31) and the Stoch RSI one (24) "
       "included · only «أقرب 8 حالات» (and the vote it is in) early in a short history", all(s <= allowed for s in SH.values()) and "1H" not in SH, SH)
    # ② التقاطع من التقريب ليس إشارة
    L = m._sg_lib()
    ok("② a tie — or a difference of computer rounding — is not a crossing · a real crossing from a tie is",
       not L.xup([0.0, 1e-15], [0.0, -1e-15], 1) and not L.xup([0.044022198519, 0.044022198519 + 1e-16], [9.7, 0.044022198519], 1)
       and L.xup([0.0, 5.45], [0.0, 1.82], 1) and L.xup([1.0, 2.0], 1.5, 1) and not L.xup([1.0, 1.4], 1.5, 1))
    ok("② the moving average sums its own window: equal windows give equal values (no drift from a running sum)",
       L.sma([0.1, 0.7, 0.2] * 40 + [0.0] * 6, 3)[-1] == 0.0 and L.sma([3.3] * 50 + [100.0] * 5, 3)[-1] == 100.0)
    # ③ 🔮/📊
    d1, r4 = synth(900, 86400, 7, 1580000000), synth(2700, 14400, 8, 1580000000)
    X = {"H": 6, "hn": "—", "fng": None}
    P = m._fc_pack([list(r) for r in r4], [list(r) for r in d1], 14400, 86400)
    bad = set()
    for t in (2699, 2650, 2300):
        dk = [r for r in d1 if r[0] + 86400 <= r4[t][0] + 14400]
        Pk = m._fc_pack([list(r) for r in r4[:t + 1]], [list(r) for r in dk], 14400, 86400)
        a, _ = m._fc_read(P, t, "d", X); b, _ = m._fc_read(Pk, t, "d", X)
        bad |= {k for k in set(a) | set(b) if (a.get(k) is None) != (b.get(k) is None) or (a.get(k) and abs(a[k][0] - b[k][0]) > 1e-9)}
    P1 = m._fc_pack([list(r) for r in r4[1:]], [list(r) for r in d1], 14400, 86400)
    P3 = m._fc_pack([list(r) for r in r4[3:]], [list(r) for r in d1], 14400, 86400)
    shf, nlc = set(), 0
    for t in range(2100, 2700, 23):
        a, _ = m._fc_read(P, t, "d", X)
        nlc += "lc" in a
        for Pm, mm in ((P1, 1), (P3, 3)):
            b, _ = m._fc_read(Pm, t - mm, "d", X)
            shf |= {k for k in set(a) | set(b) if (a.get(k) is None) != (b.get(k) is None) or (a.get(k) and abs(a[k][0] - b[k][0]) > 1e-6)}
    ok(f"③ 🔮/📊 readings: the same without the later candles · the same wherever the history begins («أقرب 8 حالات» read {nlc} times)",
       not bad and not shf and nlc >= 20, (bad, shf))
    # ⑤ المحور = محور اليوم السابق (UTC) باليد — التاريخ يبدأ 08:00
    rows = synth(400, 14400, 11)
    D = m._sg_D(rows, False)
    S = L.build(D)
    i = 300
    day = (D["T"][i] // 86400) - 1
    prv = [r for r in rows if r[0] // 86400 == day]
    hh, ll, cc = max(r[2] for r in prv), min(r[3] for r in prv), prv[-1][4]
    pv = (hh + ll + cc) / 3
    ok(f"⑤ the pivot of a 4-hour candle = the classic pivot of the previous UTC day by hand (history begins at "
       f"{time.strftime('%H:%M', time.gmtime(rows[0][0]))} UTC)", len(prv) == 6 and abs(S["P"][i] - pv) < 1e-12 and abs(S["R1"][i] - (2 * pv - ll)) < 1e-12
       and abs(S["S1"][i] - (2 * pv - hh)) < 1e-12, (S["P"][i], pv))
    # ⑥ NaN
    class FakeH:
        headers = {}
        def __init__(self): self.out = io.BytesIO(); self.wfile = self.out
        def _gz_ok(self): return False
        def send_response(self, c): pass
        def send_header(self, a, b): pass
        def end_headers(self): pass
    fh = FakeH()
    m.Handler._json(fh, {"ok": True, "a": float("nan"), "b": [float("inf"), 1.5, {"c": -float("inf")}]})
    try:
        J = json.loads(fh.out.getvalue().decode(), parse_constant=lambda c: (_ for _ in ()).throw(ValueError(c)))
    except Exception as ex:
        J = ex
    ok("⑥ a bad number (NaN · ∞) from a source does not stop the page: the answer stays valid JSON (the bad numbers are empty)",
       J == {"ok": True, "a": None, "b": [None, 1.5, {"c": None}]}, J)
    # ⑦ مصدر اقتصادي توقف
    now = time.time()
    day0 = int(now // 86400) * 86400

    def series(last_age, n=60, v=18.0):
        return {"d": {str(day0 - (last_age + k) * 86400): v + (k % 3) for k in range(n)}}
    fresh = m._mac_rows({"vix": series(2), "tone": series(3, 60, 0.2)}, {}, now)
    stale = m._mac_rows({"vix": series(10), "tone": series(9, 60, 0.2)}, {}, now)
    ok(f"⑦ an economy source that stopped is not «now»: VIX 2 days old ⇒ shown · 10 days old ⇒ not shown and not in the mood (the record's rule: "
       f"delay {m.SG_MLAG['vix']} + 4 days)", any(r["k"] == "vix" for r in fresh["rows"]) and not any(r["k"] in ("vix", "tone") for r in stale["rows"])
       and stale["n"] == 0, ([r["k"] for r in fresh["rows"]], [r["k"] for r in stale["rows"]]))
    ok("⑦ … the group record and the forecasts' record are rebuilt once with the fixed signals (GP_VER 2 · FC_VER 6)", m.GP_VER == 2 and m.FC_VER == 6)
finally:
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
# ④ المناطق الزمنية — عمليات منفصلة
HS = []
for tz, tzm in (("UTC", "-"), ("Asia/Baghdad", "-"), ("America/New_York", "-"), ("UTC", "330")):
    env = dict(os.environ, TZ=tz)
    env.pop("TMPDIR", None)
    r = subprocess.run([sys.executable, os.path.abspath(__file__), DASH, "--tz-child", tzm], capture_output=True, text=True, env=env, timeout=900)
    ln = [x for x in r.stdout.splitlines() if x.startswith("HASH")]
    HS.append(tuple(ln[0].split()[1:]) if ln else ("?", r.stderr[-300:]))
ok(f"④ the same readings, ranges and range ends in every time zone (UTC · Baghdad · New York · the program set to +5:30 — local hours "
   f"{', '.join(h[1] for h in HS)})", len({h[0] for h in HS}) == 1 and "?" not in {h[0] for h in HS} and len({h[1] for h in HS}) == 4, HS)
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_ind_audit: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
