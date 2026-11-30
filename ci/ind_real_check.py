# 🧭 the indicators audit on REAL OKX prices (the owner 30-11: «اخاف فيه خلل»): the dashboard's own code, end to end, new vs the previous
#   version on the same candles:
#   ① the history of the 28 coins (the dashboard's own fetcher) → ② the scan + the 🧩 group record built by its own worker (it must finish
#   inside the 25 minutes sg_tick waits) — the new version and v3.36.87 on the same candles · the time · the champions per group ·
#   ③ on real candles: no signal changes when later candles are removed · the same signals wherever the history begins
#   Public market data only — no keys, no orders, nothing sent. Results: lines HOLYIND
#   python3 ci/ind_real_check.py Holy_Dashboard.pyw OLD_Holy_Dashboard.pyw
import importlib.machinery, importlib.util, json, os, resource, shutil, sys, tempfile, time

NEW, OLD = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
T0 = time.time()


def P(*a):
    print("HOLYIND", *a, flush=True)


def load(path, R, tag):
    shutil.copy(path, os.path.join(R, "Holy_Dashboard.pyw"))
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader(tag, os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader(tag, ld))
    sys.argv = ["x"]
    ld.exec_module(m)
    m.tg_send = lambda *a, **k: True
    m.app_feed_push = lambda *a, **k: True
    m._okx_post = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no orders"))
    json.dump({"ticker_coins": ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA", "LINK", "SUI"], "sg_thr": 65, "sg_min": 15}, open(m.APP_CFG, "w"))
    return m


def build(m, label):
    t = time.time()
    m.sg_tick()
    dt = time.time() - t
    G = m.gp_load()
    st = m._sg_st()
    ch = {}
    if G:
        for fr, F in (G.get("f") or {}).items():
            for sec, S in F.items():
                for g, X in ((S or {}).get("g") or {}).items():
                    ch[f"{fr}|{sec}|{g}"] = (len(X.get("ch") or []), X.get("rec"), [c for c in (X.get("ch") or [])][:3])
    P(f"{label}: scan + 🧩 group record in {dt:.0f}s (sg_tick waits ≤ 1500 s) · record built: {bool(G)} (GP_VER {m.GP_VER}) · error: {m._SG.get('err') or '—'}"
      f" · groups {len(ch)} · with champions {sum(1 for v in ch.values() if v[0])}")
    for k in sorted(ch):
        n, rec, top = ch[k]
        if n:
            P(f"   {label} {k}: {n} champions · record {rec} · e.g. " + " · ".join(str(x) for x in top))
    return dt, ch, st


# ① + ② the new version (fetches the history)
R1 = tempfile.mkdtemp(prefix="ind_new_")
m1 = load(NEW, R1, "hd_new")
P("dashboard", m1.APP_VERSION, "· universe", len(m1._sg_universe()))
db, now = {}, time.time()
for fn in ("_pro_vix", "_pro_dxy", "_pro_us10", "_pro_epu", "_pro_gpr", "_pro_tone"):
    try:
        getattr(m1, fn)(db, now)
    except Exception as ex:
        P(fn, "error", ex)
m1.save_json_atomic(m1.PRO_FILE, db)
fdb = {}
m1._fc_fng(fdb)
m1.save_json_atomic(m1.FC_FILE, fdb)
dt1, ch1, st1 = build(m1, "NEW")
ru = resource.getrusage(resource.RUSAGE_CHILDREN)
P(f"   worker peak memory {ru.ru_maxrss / 1024:.0f} MB · CPU {ru.ru_utime + ru.ru_stime:.0f}s · candles file {os.path.getsize(m1.SG_CFILE) / 1e6:.1f} MB")
# ② the previous version on the same candles (no new history download)
R2 = tempfile.mkdtemp(prefix="ind_old_")
os.makedirs(os.path.join(R2, "_signals"), exist_ok=True)
for f in ("_signals/candles.json", "Holy_Pro.json", "Holy_Forecast.json"):
    if os.path.exists(os.path.join(R1, f)):
        shutil.copy(os.path.join(R1, f), os.path.join(R2, f))
m2 = load(OLD, R2, "hd_old")
dt2, ch2, st2 = build(m2, "OLD")
# ②b the new version again on the same candles (no download this time) — the build alone, like the old one
os.chdir(R1)
try:
    os.remove(m1.GP_FILE)
except Exception:
    pass
m1._GP.update(v=None, mt=None)
st = m1._sg_st()
for k in [k for k in st if k.startswith("t_") or k == "gp_try"]:
    st.pop(k, None)
m1._sg_save(st)
dt1b, ch1b, _ = build(m1, "NEW-again")
P(f"⏱ the first run of the new version = history download + scan + record: {dt1:.0f}s · the record alone on the same candles: new {dt1b:.0f}s · "
  f"old {dt2:.0f}s · inside sg_tick's 1500 s wait for its worker: {dt1b < 1500}")
diff = sorted(k for k in set(ch1b) | set(ch2) if (ch1b.get(k) or (0,))[0] != (ch2.get(k) or (0,))[0])
P(f"groups whose champions changed with the fixes: {len(diff)} — " + " · ".join(f"{k} {(ch2.get(k) or (0,))[0]}→{(ch1b.get(k) or (0,))[0]}" for k in diff[:20]))
# ③ real candles: look-ahead and start-shift with the NEW code
os.chdir(R1)
cdb = m1.load_json(m1.SG_CFILE) or {}
ctx0 = lambda sym: m1._sg_ctx(sym, ((cdb.get("c") or {}).get(sym) or {}).get("d") or [], {}, {}, None, {})
LA, SH, NE = {}, {}, 0
for sym in ("BTC-USDT", "XRP-USDT", "SOL-USDT", "DOGE-USDT"):
    for fr, (sec, _bar, _ib) in m1.SG_BAR.items():
        rows = ((cdb.get(sec) or {}).get(sym) or {}).get("d") or []
        if len(rows) < 800:
            continue
        rows = rows[-1600:]
        dx, daily = m1.SG_SEC[fr], fr == "1D"
        D, E = m1._sg_events(rows, daily, ctx0(sym), t0=210, dx=dx)
        NE += sum(len(v) for v in E.values())
        n = len(rows)
        for k in (n - 1, n - 13, n - 400):
            Ek = m1._sg_events(rows[:k], daily, ctx0(sym), t0=210, dx=dx)[1]
            for key in set(E) | set(Ek):
                if [i for i in E.get(key, []) if i <= k - 1] != [i for i in Ek.get(key, []) if i <= k - 1]:
                    LA.setdefault(f"{sym}|{fr}", set()).add(key[0])
        Ds, Es = m1._sg_events(rows[3:], daily, ctx0(sym), t0=210, dx=dx)
        lim = D["T"][700]
        for key in set(E) | set(Es):
            a = {D["T"][i] for i in E.get(key, []) if D["T"][i] >= lim}
            b = {Ds["T"][i] for i in Es.get(key, []) if Ds["T"][i] >= lim}
            if a != b:
                SH.setdefault(f"{sym}|{fr}", set()).add(key[0])
P(f"③ real candles ({NE} events): a signal that changes when later candles are removed: {({k: sorted(v) for k, v in LA.items()}) or 'none'}")
P(f"③ real candles: signals that depend on where the history begins: {({k: sorted(v) for k, v in SH.items()}) or 'none'} "
  "(«أقرب 8 حالات» early in a short history is expected)")
P(f"done in {time.time() - T0:.0f}s")
