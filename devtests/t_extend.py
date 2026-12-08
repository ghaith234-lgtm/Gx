# ↕️ the owner (05-12): «بوتات الشبكي … وصل للحد الادنى واريد امدده» · «سوي الانفنتي والبلس وخليه داخل التمديد داخل التفاصيل المدى
#   والعملتين من الجانبين اقدر اعدل عليهم». The extension from ⚙ details on the REAL grid engines (♾️ main.py · ➕ plus · 🎚️ range — the
#   dashboard's embedded copies) in the closed box (fake clock · paper exchange · no network · fake keys). The extension goes through the
#   dashboard's own function (_bot_extend — the same call the window's button makes); the engines are not touched.
#   Each story is compared with a reference bot that had the new limit from the start:
#     ♾️ ➕ min 76 · the price falls to 72 · extend to 70 at the bottom ⇒ the crossed levels are bought at once (one market order) and it
#          holds the same coins as the reference (min 70) · spent no more dollars · extend before the fall ⇒ the same · without the
#          extension it stops at 76
#     🎚️ lower 76 · the same fall ⇒ widen to 70 at the bottom ⇒ the same as the reference (lower 70) · the stored levels are released
#     🎚️ upper 84 · the price rises to 88 ⇒ widen to 92 there ⇒ the same as the reference (upper 92) — nothing sold above the new upper
#   and in every story: nothing bought twice · no refused order but «not enough dollars» · no two live orders on one price · the book =
#   the wallet. Plus the server rules (only down / only wider · messages · the window data) and the window in a browser is in ui_extend.
#   python3 devtests/t_extend.py [Holy_Dashboard.pyw] [-q] [--kind=grid|grid_plus|grid_range]
import importlib.machinery, importlib.util, json, math, os, shutil, sys, tempfile, urllib.request, collections

DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Holy_Dashboard.pyw")))
Q = "-q" in sys.argv
KINDS = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--kind=")] or ["grid", "grid_plus", "grid_range"]
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1500]}"), flush=True)


def _no_net(*a, **k):
    raise OSError("devtests: no network")


import requests
requests.get = requests.post = requests.request = _no_net
requests.Session.request = lambda self, *a, **k: _no_net()
urllib.request.urlopen = _no_net
R = tempfile.mkdtemp(prefix="extend_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_ext", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_ext", ld)); a0 = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = a0
m.tg_send = lambda *a, **k: True
TG, LOG = [], []
m._tg_b = lambda b, text, **k: TG.append(text)
m.log_event = lambda msg: LOG.append(msg)
m._okx_pub = lambda p: ({"code": "0", "data": [{"tickSz": "0.01", "lotSz": "0.000001", "minSz": "0.001"}]} if "instruments" in p else None)
SYM, DT, P0, G = "SOL-USDT", 60.0, 80.0, 0.006
SPEC = {"tickSz": 0.01, "lotSz": 0.0001, "minSz": 0.01}
T0 = m._BT_T0


class Clock(m._BtClock):
    """the trial clock + hooks at a point (state edits, or the extension through the dashboard)"""
    def __init__(self, ex, px, t0, dt, hooks, folder):
        self.hooks, self.folder = hooks, folder
        super().__init__(ex, px, t0, dt, self._pt)

    def _pt(self, j):
        f = self.hooks.get(j)
        if f:
            sp = os.path.join(self.folder, f"grid_state_{SYM}.json")
            st = json.load(open(sp, encoding="utf-8"))
            f(st, self.ex)
            m.save_json_atomic(sp, st)


def snap(folder, ex):
    st = json.load(open(os.path.join(folder, f"grid_state_{SYM}.json"), encoding="utf-8"))
    live = [o for o in ex.orders.values() if o["state"] == "live"]
    dup = [k for k, v in collections.Counter((o["side"], round(o["px"], 6)) for o in live).items() if v > 1]
    sells_need = sum(float((v or {}).get("locked_qty") or 0) for d in ("limit_sells", "virtual_sells", "accum_sells") for v in (st.get(d) or {}).values())
    return {"coins": ex.bal["SOL"] + ex.frz["SOL"], "usd": ex.bal["USDT"] + ex.frz["USDT"], "buys": len([f for f in ex.fills if f[1] == "buy"]),
            "sells": len([f for f in ex.fills if f[1] == "sell"]), "accum": len(st.get("accum_buys") or {}), "dup": dup,
            "buy_px": [f[2] for f in ex.fills if f[1] == "buy"], "sell_px": [f[2] for f in ex.fills if f[1] == "sell"],
            "rej": sorted({c for _, c in ex.rejects}), "need": sells_need, "profit": float(st.get("total_profit") or 0),
            "live_buy": sorted(o["px"] for o in live if o["side"] == "buy"), "live_sell": sorted(o["px"] for o in live if o["side"] == "sell")}


def base_cfg(kind, mn=76.0, lo=0.0, up=0.0):
    c = {"grid_percentage": G, "usd_value": 10.0, "min_price": mn, "forced_base_price": P0, "knife_guard": False, "bot_type": kind,
         "lower_price": lo, "upper_price": up, "buy_offset": 0.012}
    c.update({"api_key": "backtest", "secret_key": "backtest", "passphrase": "backtest", "symbol": SYM, "is_demo": False, "auto_restart": False})
    return c


EXT = []


def ext_hook(val):
    """the window's button: _control_do(…, 'extend', val) ⇒ _bot_extend on this bot (its config file · its state)"""
    def f(st, ex):
        folder = ex._folder
        cp_ = os.path.join(folder, f"config_{SYM}.json")
        b = {"dir": folder, "symbol": SYM, "cfg_path": cp_, "cfg": json.load(open(cp_, encoding="utf-8"))}
        m.PX[SYM] = ex.p
        EXT.append(m._bot_extend(b, os.path.join(folder, f"grid_state_{SYM}.json"), True, val))
    return f


def story(kind, px, cfg, hooks=None, q=400.0, b=3.0):
    folder = tempfile.mkdtemp(prefix="ex_", dir=R)
    ex = m._BtEx(SYM, px[0], q, b, SPEC["tickSz"], SPEC["lotSz"], SPEC["minSz"], 0.0008, 0.001, 0.0005)
    ex._folder = folder
    json.dump(cfg, open(os.path.join(folder, f"config_{SYM}.json"), "w"))
    src, script, _v = m.engine_for(cfg)
    c = Clock(ex, px, T0, DT, dict(hooks or {}), folder)
    why = m._bt_exec(src, script, folder, m._bt_fakes(ex, c))
    out = snap(folder, ex)
    out["why"], out["q0"], out["b0"] = why, q, b
    out["cfg"] = json.load(open(os.path.join(folder, f"config_{SYM}.json"), encoding="utf-8"))
    shutil.rmtree(folder, ignore_errors=True)
    return out


def clean(o):
    return not o["dup"] and set(o["rej"]) <= {"51008"} and o["why"] in ("end", "returned")


# the fall: flat at 80 · down 10% to 72 · held · back to 80
N0, ND, NB, NU = 60, 40, 120, 160
LOW = 72.0
PX = [P0] * N0 + [P0 - (P0 - LOW) * i / ND for i in range(1, ND + 1)] + [LOW] * NB + [LOW + (P0 - LOW) * i / NU for i in range(1, NU + 1)] + [P0] * 60
I_BOT = N0 + ND + NB - 1
PX_BOT = PX[:I_BOT + 1]
I_EXT = N0 + ND + 30                                           # at the bottom, after the bot stopped at its old limit
TOL = 10.0 / LOW * 0.6                                         # under one order's coins (the rounding of a grouped order)

for kind in KINDS:
    rng = kind == "grid_range"
    if not rng:
        old, new = {"mn": 76.0}, {"mn": 70.0}
        val = {"min": "70"}
        lab = "min"
    else:
        old, new = {"mn": 40.0, "lo": 76.0}, {"mn": 40.0, "lo": 70.0}
        val = {"lo": "70"}
        lab = "lower"
    ref = story(kind, PX_BOT, base_cfg(kind, **new))
    stay = story(kind, PX_BOT, base_cfg(kind, **old))
    n0 = len(EXT)
    at_bot = story(kind, PX_BOT, base_cfg(kind, **old), hooks={I_EXT: ext_hook(val)})
    r = EXT[n0] if len(EXT) > n0 else {}
    q0 = ref["q0"]
    ok(f"{kind} · {lab} 76 · the price falls to 72 · without the extension it stops at 76 ({stay['coins']:.4f} SOL · reference {lab} 70 holds "
       f"{ref['coins']:.4f})", stay["coins"] < ref["coins"] - 10.0 / 76 * 3 and clean(stay) and clean(ref), (stay, ref))
    ok(f"{kind} · … extend to 70 at the bottom (the window's button ⇒ «{str(r.get('msg'))[:150]}»): it holds the same coins as the reference "
       f"({at_bot['coins']:.4f} = {ref['coins']:.4f} SOL) · nothing twice · no refused order but «not enough dollars»",
       r.get("ok") and abs(at_bot["coins"] - ref["coins"]) <= TOL and clean(at_bot), (r, at_bot, ref))
    ok(f"{kind} · … the crossed levels bought at once — cheaper: spent {q0 - at_bot['usd']:.2f}$ ≤ reference {q0 - ref['usd']:.2f}$ · "
       f"the message tells the levels bought now · nothing left stored ({at_bot['accum']})",
       q0 - at_bot["usd"] <= q0 - ref["usd"] + 0.5 and "يشتري نحو" in str(r.get("msg")) and at_bot["accum"] == 0, (r, at_bot["usd"], ref["usd"]))
    n0 = len(EXT)
    before = story(kind, PX_BOT, base_cfg(kind, **old), hooks={N0 - 20: ext_hook(val)})
    r2 = EXT[n0] if len(EXT) > n0 else {}
    ok(f"{kind} · … extend to 70 before the fall (the price still at 80): the same as the reference ({before['coins']:.4f} = {ref['coins']:.4f} "
       f"SOL) · no «levels bought now» line", r2.get("ok") and abs(before["coins"] - ref["coins"]) <= TOL and clean(before)
       and "يشتري نحو" not in str(r2.get("msg")), (r2, before, ref))
    full_ref = story(kind, PX, base_cfg(kind, **new))
    full = story(kind, PX, base_cfg(kind, **old), hooks={I_EXT: ext_hook(val)})
    ok(f"{kind} · … and after the price comes back to 80: the book = the wallet · nothing twice · profit {full['profit']:.4f}$ (reference "
       f"{full_ref['profit']:.4f}$)", clean(full) and full["profit"] >= full_ref["profit"] * 0.8 - 0.01
       and (full["need"] <= full["coins"] + 1e-6 if not rng else full["need"] <= full_ref["need"] + 1e-6), (full, full_ref))

if "grid_range" in KINDS:
    # 🎚️ the upper bound: the price rises to 88 above the upper 84 · widen to 92 there ⇒ as the reference with 92 from the start
    NR, NH = 40, 120
    HI = 88.0
    PXU = [P0] * N0 + [P0 + (HI - P0) * i / NR for i in range(1, NR + 1)] + [HI] * NH + [HI + (93.0 - HI) * i / 60 for i in range(1, 61)] + [93.0] * 40
    I_UP = N0 + NR + 30
    refu = story("grid_range", PXU, base_cfg("grid_range", mn=40.0, lo=60.0, up=92.0))
    stayu = story("grid_range", PXU, base_cfg("grid_range", mn=40.0, lo=60.0, up=84.0))
    n0 = len(EXT)
    wid = story("grid_range", PXU, base_cfg("grid_range", mn=40.0, lo=60.0, up=84.0), hooks={I_UP: ext_hook({"up": "92"})})
    r = EXT[n0] if len(EXT) > n0 else {}
    above = lambda o, u: [p_ for p_ in o["sell_px"] if p_ > u * (1 + 1e-9)]
    ok(f"grid_range · upper 84 · the price rises to 88 then 93: without the extension nothing sold above 84 ({len(stayu['sell_px'])} sells) · "
       f"reference upper 92 sold {len(refu['sell_px'])}", not above(stayu, 84.0) and not above(refu, 92.0) and clean(stayu) and clean(refu),
       (above(stayu, 84.0)[:5], above(refu, 92.0)[:5]))
    ok(f"grid_range · … widen to 92 at 88 («{str(r.get('msg'))[:120]}»): it sells up to 92 like the reference — coins {wid['coins']:.4f} = "
       f"{refu['coins']:.4f} SOL · dollars {wid['usd']:.2f} vs {refu['usd']:.2f} · nothing sold above 92",
       r.get("ok") and abs(wid["coins"] - refu["coins"]) <= TOL * 1.5 and not above(wid, 92.0) and clean(wid), (r, wid, refu))

# ── the server rules (no engine) ──────────────────────────────────────────────────────────────────────────────────────────────
D = tempfile.mkdtemp(prefix="exr_", dir=R)


def bot(kind, **c):
    cp_ = os.path.join(D, f"config_{kind}.json")
    cfg = base_cfg(kind, **c)
    json.dump(cfg, open(cp_, "w"))
    return {"dir": D, "symbol": SYM, "cfg_path": cp_, "cfg": cfg}, os.path.join(D, "nostate.json")


def cfg_of(b):
    return json.load(open(b["cfg_path"], encoding="utf-8"))


m.PX[SYM] = 80.0
for kind in ("grid", "grid_plus"):
    b, sp = bot(kind, mn=76.0)
    r = m._bot_extend(b, sp, True, {"min": "77"})
    ok(f"{kind} · higher min refused (the extension is downward only) · config unchanged",
       not r["ok"] and "للأسفل فقط" in r["msg"] and cfg_of(b)["min_price"] == 76.0, r)
    r = m._bot_extend(b, sp, True, {"min": "76"})
    ok(f"{kind} · the same min refused", not r["ok"] and cfg_of(b)["min_price"] == 76.0, r)
    r = m._bot_extend(b, sp, True, {"min": "-5"})
    ok(f"{kind} · a negative price refused", not r["ok"] and "تأكد من الأرقام" in r["msg"], r)
    r = m._bot_extend(b, sp, True, {"min": "abc"})
    ok(f"{kind} · not a number refused", not r["ok"] and "تأكد من الأرقام" in r["msg"], r)
    r = m._bot_extend(b, sp, True, {})
    ok(f"{kind} · empty refused", not r["ok"] and "اكتب أدنى سعر" in r["msg"], r)
    TG.clear(); LOG.clear()
    r = m._bot_extend(b, sp, True, {"min": "0"})
    ok(f"{kind} · 0 = no floor accepted · one notice and one journal line · price above ⇒ no «bought now» line",
       r["ok"] and cfg_of(b)["min_price"] == 0 and len(TG) == 1 and len(LOG) == 1 and "يشتري نحو" not in r["msg"] and "بلا أدنى سعر" in r["msg"], (r, TG, LOG))
    r = m._bot_extend(b, sp, True, {"min": "60"})
    ok(f"{kind} · no floor now ⇒ the extension is by adding dollars (clear message)", not r["ok"] and "إضافة دولار" in r["msg"], r)
    b, sp = bot(kind, mn=76.0)
    m.PX[SYM] = 73.0
    r = m._bot_extend(b, sp, True, {"min": "70"})
    n_exp = int(math.floor(math.log(76 / 73) / math.log(1 + G) + 1e-9))
    ok(f"{kind} · price 73 under the old min 76 ⇒ the message says ≈{n_exp} levels bought now with one market order",
       r["ok"] and f"نحو {n_exp} درجة" in r["msg"] and cfg_of(b)["min_price"] == 70.0, r)
    m.PX[SYM] = 80.0

b, sp = bot("grid_range", mn=40.0, lo=76.0, up=88.0)
for val, why, frag in (({"lo": "77"}, "a higher lower bound", "يوسّع المدى فقط"), ({"up": "87"}, "a lower upper bound", "يوسّع المدى فقط"),
                       ({"lo": "76", "up": "88"}, "no change", "لا تغيير"), ({"lo": "-1"}, "a negative bound", "تأكد من الأرقام")):
    r = m._bot_extend(b, sp, True, val)
    c = cfg_of(b)
    ok(f"grid_range · {why} refused · config unchanged", not r["ok"] and frag in r["msg"] and c["lower_price"] == 76.0 and c["upper_price"] == 88.0, r)
r = m._bot_extend(b, sp, True, {"lo": "70", "up": "95"})
c = cfg_of(b)
ok("grid_range · both bounds wider at once accepted", r["ok"] and c["lower_price"] == 70.0 and c["upper_price"] == 95.0 and c["min_price"] == 40.0, r)
b, sp = bot("grid_range", mn=76.0, lo=76.0, up=88.0)
r = m._bot_extend(b, sp, True, {"lo": "70"})
ok("grid_range · min price equal to the old lower bound ⇒ follows the new lower bound (otherwise nothing extends)",
   r["ok"] and cfg_of(b)["lower_price"] == 70.0 and cfg_of(b)["min_price"] == 70.0, r)
b, sp = bot("grid_range", mn=40.0, lo=0.0, up=88.0)
r = m._bot_extend(b, sp, True, {"lo": "70"})
ok("grid_range · no lower bound ⇒ none is added by the extension", not r["ok"] and cfg_of(b)["lower_price"] == 0.0, r)
r = m._bot_extend(b, sp, True, {"up": "0"})
ok("grid_range · upper 0 = no upper bound accepted", r["ok"] and cfg_of(b)["upper_price"] == 0.0, r)

# the window data (info): the free dollars after the needs of the bots on the same wallet · demo / missing keys explained
m._pair_free = lambda keys, ccy, need: (123.45, 0.0)
b, sp = bot("grid", mn=76.0)
I = m._bot_extend(b, sp, False, {})
ok("info · ♾️: price · min · step · order value · free dollars (after the bots' needs) · nothing written",
   I["ok"] and I["kind"] == "grid" and I["min"] == 76.0 and I["g"] == G and I["usd"] == 10.0 and abs(I["free"] - 123.45) < 1e-9
   and I["quote"] == "USDT" and cfg_of(b)["min_price"] == 76.0, I)
b, sp = bot("grid_range", mn=40.0, lo=76.0, up=88.0)
I = m._bot_extend(b, sp, False, {})
ok("info · 🎚️: both bounds", I["ok"] and I["lo"] == 76.0 and I["up"] == 88.0, I)
b["cfg"]["is_demo"] = True
I = m._bot_extend(b, sp, False, {})
ok("info · demo bot: no wallet (explained, no call to the exchange)", I["ok"] and I["free"] is None and "ديمو" in I["free_why"], I)
b["cfg"]["is_demo"] = False
b["cfg"]["api_key"] = ""
I = m._bot_extend(b, sp, False, {})
ok("info · missing keys explained", I["ok"] and I["free"] is None and "مفاتيح" in I["free_why"], I)
for k in ("dca", "dca_plus"):
    b, sp = bot(k)
    r = m._bot_extend(b, sp, True, {"min": "1"})
    ok(f"{k} · not available for this kind (config unchanged)", not r["ok"] and "غير متاح" in r["msg"] and cfg_of(b) == b["cfg"], r)
b, sp = bot("grid_step")             # 🪜 v3.37.5: its own extension (devtests/step/t_ext_dash.py) — a bot with no levels yet waits
r = m._bot_extend(b, sp, True, {"dn": "2"})
ok("grid_step · no levels yet ⇒ «wait until it starts» (config unchanged)", not r["ok"] and "لم يضع مستوياته بعد" in r["msg"] and cfg_of(b) == b["cfg"], r)

shutil.rmtree(R, ignore_errors=True)
print(f"✅ t_extend: {sum(res)}/{len(res)}" if res and all(res) else f"❌ t_extend: {sum(res)}/{len(res)}")
sys.exit(0 if res and all(res) else 1)
