# 🅿️🤖 v3.36.82 — the owner 28-11: «ابدي وجربه مع التداول البوتات وشوف شنو مشاكل اتصير». The REAL engines trade in the trial sandbox
#   (a closed folder · fake keys · no network) while the dashboard's auto-park runs beside them on the same wallet, exactly as live:
#   the same balance reads (every 12 sandbox minutes here), the same park round, the transfers and Earn purchase/redemption done on
#   the sandbox wallet. Each case runs twice on the same price path — without parking, then with it — and compares:
#   ① the bot trades the same (same buys and sells, same profit in its own book) ② no order refused for balance that the run without
#      parking did not have ③ the wallet ends with the same coins (trading + Earn + funding = the run without parking)
#   ④ parking really happened (money sat in Earn) and the moves stay few ⑤ nothing is ever left in funding at the end
#   Bots: ♾️ ➕ 🎚️ 🪜 📈 DCA buy · 📉 DCA sell · 🔁 recurring buy · 💹 value path — paths: a 45% crash and back · a 45% pump and back ·
#   a fast oscillation · random gaps
#   ⑥ v3.37.1 — the owner 05-12: «عندما نفذ الدولار وابتعد سحب من العملة وخلاها بالتداول» ⇒ «dry» (♾️ ➕ 🎚️ 🪜): the same crash with
#      dollars for only part of it (they run out) and your own coins beside the bot ⇒ not one coin pulled back from Earn while the
#      price falls and the dollars are out (its sells sell what it bought) — it pulled 4 times before
#   python3 devtests/t_park_engines.py [Holy_Dashboard.pyw] [-q]        (each case in its own process · run with `unset TMPDIR`)
import importlib.machinery, importlib.util, json, math, os, random, shutil, subprocess, sys, tempfile, time, types, urllib.request
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__))
DASH = os.path.abspath(os.environ.get("PK_DASH") or os.path.join(H, "..", "Holy_Dashboard.pyw"))
SYM, P0, DT = "SOL-USDT", 80.0, 60.0
SPEC = {"tickSz": 0.01, "lotSz": 0.0001, "minSz": 0.01}
BODY = {"grid": {"g_type": "grid", "grid_pct": "0.6", "usd_value": "10", "min_price": "30", "forced_base": "0"},
        "grid_plus": {"g_type": "grid_plus", "grid_pct": "0.6", "usd_value": "10", "min_price": "30", "forced_base": "0", "buy_offset": "1.2"},
        "grid_range": {"g_type": "grid_range", "grid_pct": "0.6", "usd_value": "10", "min_price": "30", "forced_base": "0", "lower_price": "50", "upper_price": "110"},
        "grid_step": {"usd_value": "30", "step_parts": "3", "step_sell_pct": "0.8", "grid_pct": "1.5", "min_price": "30", "up_groups": "2"},
        "dca_buy": {"base_order_qty": "0.1", "avg_order_qty": "0.1", "first_deviation": "0.6", "step_multiplier": "1.2", "size_multiplier": "1.2", "max_safety_orders": "5", "take_profit_pct": "0.6", "dca_type": "dca_buy"},
        "dca": {"base_order_qty": "0.1", "avg_order_qty": "0.1", "first_deviation": "0.6", "step_multiplier": "1.2", "size_multiplier": "1.2", "max_safety_orders": "5", "take_profit_pct": "0.6", "dca_type": "dca"},
        "rec_buy": {"rec_type": "rec_buy", "mode": "lots", "amount": "10", "every": "1", "unit": "h", "tp_pct": "0.6", "cap": "300", "lo": "30", "hi": "150"},
        "rec_va": {"start_usd": "20", "va_mode": "fixed", "every": "1", "unit": "h", "band_pct": "2", "max_order": "20", "cap": "300"}}
EXTRA = 4.0                                  # المحفظة = اقتراح الاختبار × 4 ⇒ فلوس واقفة تُركن


def path(sc):
    rnd = random.Random(11)
    if sc == "osc":
        return [P0] * 60 + [P0 * (1 + 0.03 * math.sin(2 * math.pi * i / 150)) for i in range(5000)] + [P0] * 120
    if sc == "crash":
        return [P0] * 60 + [P0 * (1 - 0.45 * i / 2400) for i in range(2400)] + [P0 * (0.55 + 0.45 * i / 2400) for i in range(2401)] + [P0] * 240
    if sc == "pump":
        return [P0] * 60 + [P0 * (1 + 0.45 * i / 2400) for i in range(2400)] + [P0 * (1.45 - 0.45 * i / 2400) for i in range(2401)] + [P0] * 240
    if sc == "gaps":
        p, out = P0, [P0] * 60
        for i in range(4800):
            p *= math.exp(rnd.gauss(0, 0.0015))
            if i % 240 == 120:
                p *= 1 + rnd.choice((-1, 1)) * 0.06
            p = min(max(p, P0 * 0.6), P0 * 1.4)
            out.append(p)
        return out + [p + (P0 - p) * i / 600 for i in range(1, 601)] + [P0] * 240


if os.environ.get("PK_CHILD"):
    kind, sc = sys.argv[1], sys.argv[2]

    def _no_net(*a, **k):
        raise OSError("no network")
    try:
        import requests
        requests.get = requests.post = requests.request = _no_net
        requests.Session.request = lambda self, *a, **k: _no_net()
    except Exception:
        pass
    urllib.request.urlopen = _no_net
    R = tempfile.mkdtemp(prefix="pke_")
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": [{"name": "W1", "api": "backtest", "sec": "backtest", "pass": "backtest"}],
               "park": {"on": False, "keep": 20, "low": 10, "high": 30, "floor": 100}}, open(os.path.join(R, "monitor_config.json"), "w"))
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_pke", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_pke", ld))
    a0 = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = a0
    m.tg_send = lambda *a, **k: True
    keep = {k: m.__dict__.get(k) for k in ("ROOT", "wallet_keys", "launch", "tg_send", "journal", "log_event", "_acc_spec", "_acc_price", "_okx_get", "bot_dirs")}
    cfg, err = m._bt_dry_cfg(kind, dict(BODY[kind], symbol=SYM), SYM, SPEC, P0)
    m.__dict__.update(keep)
    if not cfg:
        print(json.dumps({"kind": kind, "sc": sc, "err": "cfg: " + str(err)})); sys.exit(0)
    q0, b0 = m._bt_wallet_def(kind, cfg, dict(BODY[kind], symbol=SYM), P0, SPEC)
    if sc == "dry":                          # 💵 دولار لجزء من الهبوط فقط (ينفد) + عملاتك بجانب البوت (10 عملات ≈ 800$)
        q0, b0 = round(q0 * 0.6, 2), round(b0 * EXTRA + 10.0, 8)
    else:
        q0, b0 = round(q0 * EXTRA, 2), round(b0 * EXTRA + (8.0 if kind == "dca" else 0.0), 8)
    px = path("crash" if sc == "dry" else sc)

    # ── عالم الركن: نفس كود اللوحة على محفظة الصندوق
    CAP = {}
    _E0 = m._BtEx

    class _Cap(_E0):
        def __init__(s, *a, **k):
            super().__init__(*a, **k)
            CAP["ex"] = s
    m._BtEx = _Cap
    _mk = m._bt_tmp.mkdtemp
    m._bt_tmp.mkdtemp = lambda *a, **k: CAP.__setitem__("dir", _mk(*a, **k)) or CAP["dir"]
    EARN, FUND, XF = {}, {}, {}
    W = {"moves": 0, "max_earn": 0.0, "posts": [], "earn_t": 0.0, "hooks": 0}
    SIM = {"on": False, "t": 0.0}
    _rt = time

    class _T(types.ModuleType):
        def __getattr__(s, k):
            return getattr(_rt, k)
    TP = _T("time")
    TP.time = lambda: SIM["t"] if SIM["on"] else _rt.time()
    m.time = TP

    def bot_dirs_bt():
        d = CAP.get("dir")
        if not d:
            return {}
        try:
            c = json.load(open(os.path.join(d, f"config_{SYM}.json"), encoding="utf-8"))
        except Exception:
            return {}
        return {d: {"dir": d, "cfg_path": os.path.join(d, f"config_{SYM}.json"), "cfg": c, "symbol": SYM}}

    def fget(path_, *k):
        ex = CAP.get("ex")
        base, _, qs = path_.partition("?")
        if base == "/api/v5/account/balance" and ex:
            det = []
            for c in (ex.base, ex.quote):
                tot, fr = ex.bal[c], ex.frz[c]
                det.append({"ccy": c, "availBal": repr(max(0.0, tot - fr)), "cashBal": repr(tot), "eq": repr(tot), "frozenBal": repr(fr),
                            "eqUsd": repr(tot * (ex.p if c == ex.base else 1.0))})
            return {"code": "0", "data": [{"totalEq": repr(sum(float(d["eqUsd"]) for d in det)), "details": det}]}
        if base == "/api/v5/finance/savings/balance":
            return {"code": "0", "data": [{"ccy": c, "amt": repr(v), "earnings": "0", "rate": "0.01"} for c, v in EARN.items() if v > 1e-12]}
        if base == "/api/v5/asset/balances":
            return {"code": "0", "data": [{"ccy": c, "bal": repr(v), "availBal": repr(v)} for c, v in FUND.items() if v > 1e-12]}
        if base == "/api/v5/asset/transfer-state":
            cid = qs.split("clientId=")[1].split("&")[0]
            return {"code": "0", "data": [{"state": XF[cid]}] if cid in XF else []}
        if base == "/api/v5/account/config":
            return {"code": "0", "data": [{"uid": "U1"}]}
        return {"code": "0", "data": []}

    def fpost(path_, p, *k):
        ex = CAP["ex"]
        W["posts"].append(path_)
        c, a = p["ccy"], float(p["amt"])
        if path_ == "/api/v5/asset/transfer":
            if p["from"] == "18":
                if ex.bal[c] - ex.frz[c] + 1e-12 < a:
                    return {"code": "58350", "msg": "Insufficient balance", "data": []}
                ex.bal[c] -= a
                FUND[c] = FUND.get(c, 0.0) + a
            else:
                if FUND.get(c, 0.0) + 1e-12 < a:
                    return {"code": "58350", "msg": "Insufficient balance", "data": []}
                FUND[c] -= a
                ex.bal[c] += a
            XF[p["clientId"]] = "success"
            return {"code": "0", "data": [{"transId": "1"}]}
        if p["side"] == "purchase":
            if FUND.get(c, 0.0) + 1e-12 < a:
                return {"code": "51008", "msg": "Insufficient balance", "data": []}
            FUND[c] -= a
            EARN[c] = EARN.get(c, 0.0) + a
        else:
            if EARN.get(c, 0.0) + 1e-12 < a:
                return {"code": "51008", "msg": "Insufficient balance", "data": []}
            EARN[c] -= a
            FUND[c] = FUND.get(c, 0.0) + a
        return {"code": "0", "data": [{}]}

    def hook(i, n):
        ex = CAP.get("ex")
        if not ex:
            return
        W["hooks"] += 1
        SIM.update(on=True, t=m._BT_T0 + i * DT)
        try:
            m.PX[SYM] = ex.p
            m.WEARN_FORCE["v"] = True
            m.balances_once()
            m.park_tick(SIM["t"])
            e = sum(v * (ex.p if c == ex.base else 1.0) for c, v in EARN.items())
            W["max_earn"] = max(W["max_earn"], e)
            if e > 1:
                W["earn_t"] += 1
        finally:
            SIM["on"] = False

    def run(park):
        CAP.clear(); EARN.clear(); FUND.clear(); XF.clear()
        W.update(moves=0, max_earn=0.0, posts=[], earn_t=0.0, hooks=0)
        m._PK["d"] = None
        try:
            os.remove(m.PARK_FILE)
        except Exception:
            pass
        m.WEARN.clear(); m.WDET.clear(); m.WDET_T.clear(); m.PARK_URGENT.clear()
        c = m.app_cfg()
        c["park"]["on"] = bool(park)
        m.save_app_cfg(c)
        if park:
            m.bot_dirs = bot_dirs_bt
            m._okx_get, m._okx_post = fget, fpost
            m._okx_pub = lambda p: ({"code": "0", "data": [{"ccy": "x", "lendingRate": "0.04", "rate": "0.1"}]} if "lending-rate-history" in p
                                    else {"code": "0", "data": [dict(SPEC)]} if "instruments" in p else None)
            m._acc_price = lambda s: (CAP["ex"].p if CAP.get("ex") and s.split("-")[0] == CAP["ex"].base else 1.0)
        r = m._bt_run(kind, cfg, SYM, px, DT, q0, b0, SPEC, samples=1000, prog=hook if park else None)
        ex = r["ex"]
        m.bot_dirs = keep["bot_dirs"]; m._okx_get = keep["_okx_get"]
        log = list((m._pk_load().get("log") or [])) if park else []
        from collections import Counter
        hist = ""
        return {"fills": [(f[1], round(f[2], 6), round(f[3], 8)) for f in ex.fills], "rej": dict(Counter(sc_ for _, sc_ in ex.rejects)),
                "realized": round(r["realized"], 6), "why": r["why"], "end": [r["i_end"], r["n"]],
                "bal": {c: round(ex.bal[c] + EARN.get(c, 0.0) + FUND.get(c, 0.0), 8) for c in (ex.base, ex.quote)},
                "fund": {c: round(v, 10) for c, v in FUND.items() if abs(v) > 1e-10}, "earn_end": {c: round(v, 8) for c, v in EARN.items() if v > 1e-10},
                "moves": len(log), "kinds": dict(Counter(x["kind"] for x in log)), "ok_moves": sum(1 for x in log if x["ok"]),
                "fail_moves": [x["msg"] for x in log if not x["ok"]][:4], "max_earn": round(W["max_earn"], 2), "earn_share": round(W["earn_t"] / max(1, W["hooks"]), 3),
                "posts": len(W["posts"]), "pend": len(m._pk_load().get("ops") or []) if park else 0, "p_end": ex.p,
                "rej_t": [(round((t_ - m._BT_T0) / DT), sc_) for t_, sc_ in ex.rejects][:12],
                "fall_pulls": [(round((float(x["t"]) - m._BT_T0) / DT), x["amt"]) for x in log if x["kind"] == "pull" and x["ccy"] == ex.base
                               and 60 <= (float(x["t"]) - m._BT_T0) / DT <= 2460],
                "mv": [(round((float(x["t"]) - m._BT_T0) / DT), x["kind"], x["ccy"], x["amt"]) for x in reversed(log)][:40] if os.environ.get("PK_DEBUG") else [],
                "fills_x": [(round((f[0] - m._BT_T0) / DT), f[1], round(f[2], 4), round(f[3], 6)) for f in ex.fills] if os.environ.get("PK_DEBUG") else []}

    a = run(False)
    b = run(True)
    days = len(px) * DT / 86400
    near = len(a["fills"]) == len(b["fills"]) and all(x[0] == y[0] and x[1] == y[1] and abs(x[2] - y[2]) <= 2 * SPEC["lotSz"] + 1e-12
                                                    for x, y in zip(a["fills"], b["fills"]))
    print(json.dumps({"kind": kind, "sc": sc, "q0": q0, "b0": b0, "days": round(days, 2), "p_end": float(px[-1]), "a": {k: v for k, v in a.items() if k != "fills"},
                      "b": {k: v for k, v in b.items() if k != "fills"}, "same_fills": a["fills"] == b["fills"], "near_fills": near,
                      "n_qdiff": sum(1 for x, y in zip(a["fills"], b["fills"]) if x != y), "nf": [len(a["fills"]), len(b["fills"])],
                      "first_diff": next((j for j, (x, y) in enumerate(zip(a["fills"], b["fills"])) if x != y), None)}, ensure_ascii=False))
    shutil.rmtree(R, ignore_errors=True)
    sys.exit(0)

Q = "-q" in sys.argv
DASH_ARG = next((a for a in sys.argv[1:] if not a.startswith("-")), None)
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1400]}"), flush=True)


JOBS = [(k, s) for k in BODY for s in ("crash", "pump", "osc", "gaps")] + [(k, "dry") for k in ("grid", "grid_plus", "grid_range", "grid_step")]


def one(j):
    k, s = j
    env = {x: v for x, v in os.environ.items() if x != "TMPDIR"}
    env["PK_CHILD"] = "1"
    if DASH_ARG:
        env["PK_DASH"] = os.path.abspath(DASH_ARG)
    try:
        p = subprocess.run([sys.executable, os.path.abspath(__file__), k, s], capture_output=True, text=True, timeout=1800, cwd=tempfile.gettempdir(), env=env)
        return json.loads(p.stdout.strip().splitlines()[-1])
    except Exception as x:
        return {"kind": k, "sc": s, "err": repr(x)[:300] + " " + (p.stderr[-1500:] if 'p' in dir() else "")}


with ThreadPoolExecutor(max_workers=int(os.environ.get("PK_J", "4"))) as tp:
    OUT = list(tp.map(one, JOBS))
if os.environ.get("PK_DUMP"):
    json.dump(OUT, open(os.environ["PK_DUMP"], "w"), ensure_ascii=False, indent=1)
for r in OUT:
    tag = f"{r.get('kind')} · {r.get('sc')}"
    if r.get("err"):
        ok(f"{tag}: ran", False, r["err"]); continue
    a, b = r["a"], r["b"]
    ok(f"① {tag}: the bot trades the same with parking ({r['nf'][1]} trades: same side, same price"
       + (f" · {r['n_qdiff']} differ by one coin step (its dust)" if not r["same_fills"] else "") + ") and books the same profit",
       r["near_fills"] and abs(a["realized"] - b["realized"]) < 0.01, (r["nf"], r["first_diff"], a["realized"], b["realized"]))
    ok(f"② {tag}: no order refused for balance because of parking", b["rej"].get("51008", 0) <= a["rej"].get("51008", 0), (a["rej"], b["rej"]))
    dv = (b["bal"]["USDT"] - a["bal"]["USDT"]) + (b["bal"]["SOL"] - a["bal"]["SOL"]) * float(r.get("p_end") or 0)
    ok(f"③ {tag}: same coins at the end (trading + Earn + funding — a coin step of rounding dust may sit in the coin instead of the dollar: "
       f"the same value at the last price)",
       abs(dv) < 0.01 and abs(a["bal"]["USDT"] - b["bal"]["USDT"]) < 0.05 and abs(a["bal"]["SOL"] - b["bal"]["SOL"]) < 0.001, (a["bal"], b["bal"], round(dv, 6)))
    ok(f"④ {tag}: money really sat in Earn (max ${b['max_earn']} · {round(b['earn_share'] * 100)}% of the time) · {b['moves']} moves in {r['days']} days "
       f"(each = 2 requests · these paths are violent: a 45% crash or rise in 40 hours, 6% jumps every 4 hours)",
       b["max_earn"] > 1 and b["moves"] <= max(8, 6 * r["days"] + 4) and not b["fail_moves"], (b["moves"], b["kinds"], b["fail_moves"]))
    ok(f"⑤ {tag}: nothing left in funding · no move left half-done", not b["fund"] and not b["pend"], (b["fund"], b["pend"]))
    if r.get("sc") == "dry":
        ok(f"⑥ {tag}: dollars ran out in the fall ({a['rej'].get('51008', 0)} buys refused for dollars in both runs) ⇒ not one coin pulled from Earn "
           f"while the price falls (its sells sell what it bought)", not b["fall_pulls"] and a["rej"].get("51008", 0) > 0, b["fall_pulls"])
n_ok = sum(res)
print(f"{'✅' if n_ok == len(res) else '❌'} t_park_engines: {n_ok}/{len(res)}")
sys.exit(0 if n_ok == len(res) else 1)
