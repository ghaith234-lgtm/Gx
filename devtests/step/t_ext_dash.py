# 🪜↕️ v3.37.5 (المالك 08-12: «تمديد المتدرج من الجهتين سويه مع التجارب واكتشف المشاكل») — the graded-grid extension through the
#   DASHBOARD (the server side of the ⚙ details window: _bot_extend ⇒ _step_extend — the same call its button makes) and the REAL engine
#   (the dashboard's own embedded copy) against the mock OKX (books = wallet at every loop):
#     · before the birth ⇒ «wait until it starts»
#     · the window's data: levels now (5 under · 2 over) · every group that can be added (395 under · 498 over, the engine's own layout)
#       · the free coins = the wallet − the bot's own coins outside an order (= the engine's _ext_own: the 🪜 claim, v3.37.5)
#     · every refusal leaves the config as it was (numbers · nothing · too many · coins short «يكفي k» · the slot cap · demo · an engine
#       from before the feature · a bot being deleted · a request still waiting)
#     · 4 under + 2 over at 0.80 (the price under the old floor) ⇒ the request (an id · the floor half a step under the new bottom group ·
#       up 4) · one notice · one journal line · «⚡ 6 buys now» ⇒ the engine applies it once ⇒ the same slots and sales as a bot BORN
#       with those limits · the 2 crossed groups bought at the market price · the window then says 9 · 4
#   python3 devtests/step/t_ext_dash.py [Holy_Dashboard.pyw] [-q]
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, urllib.request

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import okxsim                                                  # noqa: E402
from okxsim import Clock, Ex, Bot, walk                         # noqa: E402

DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "..", "Holy_Dashboard.pyw")))
Q = "-q" in sys.argv
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1200]}"), flush=True)


def _no_net(*a, **k):
    raise OSError("devtests: no network")


import requests                                                # noqa: E402
requests.get = requests.post = requests.request = _no_net
requests.Session.request = lambda self, *a, **k: _no_net()
urllib.request.urlopen = _no_net
R = tempfile.mkdtemp(prefix="extdash_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
cwd0 = os.getcwd()
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_extd", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_extd", ld)); a0 = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = a0
os.chdir(cwd0)
src, script, _v = m.engine_for({"bot_type": "grid_step"})
okxsim.ENGINE = os.path.join(R, "main_step_dash.py")           # the engine the dashboard ships, not the working copy
open(okxsim.ENGINE, "w", encoding="utf-8").write(src)

SYM, CUR, TG, LOG = "XRP-USDT", {}, [], []
m.tg_send = lambda *a, **k: True
m._tg_b = lambda b, text, **k: TG.append(text)
m.log_event = lambda msg: LOG.append(msg)
m._dep_earn = lambda *a, **k: {}                               # no Earn wallet here
m.is_alive = lambda d, sp: (True, "test")
m._acc_spec = lambda sym, ex=None: {"lotSz": float(CUR["ex"].lot), "minSz": float(CUR["ex"].mn)}
m.bot_dirs = lambda: {CUR["b"]["dir"]: CUR["b"]} if CUR.get("b") else {}


def _get(path, *a, **k):                                       # the wallet (the mock exchange's own balance: what is not in an order)
    ex = CUR["ex"]
    if "account/balance" in path:
        return {"code": "0", "data": [{"details": [{"ccy": c, "availBal": str(ex.avail(c))} for c in (ex.base, ex.quote)]}]}
    return None


m._okx_get = _get
BASE = {"min_price": 0.85, "up_groups": 2}          # P0 1.0 · G 3% · d 1% · 3 parts · 15$ ⇒ 5 groups under (bottom 0.8626) · 2 over
DOWN = [1.0, 0.97, 0.94, 0.91, 0.88, 0.86, 0.82, 0.80]
TAIL = [0.80, 0.78, 0.84, 0.86, 0.9, 0.95, 1.0, 1.04, 1.08, 1.12, 1.16]


def dash_b(bb):
    cp_ = os.path.join(bb.dir, f"config_{SYM}.json")
    return {"dir": bb.dir, "symbol": SYM, "cfg_path": cp_, "cfg": json.load(open(cp_, encoding="utf-8"))}


def sp(bb):
    return os.path.join(bb.dir, f"grid_state_{SYM}.json")


def call(bb, apply, v=None):
    CUR["b"], CUR["ex"] = dash_b(bb), bb.ex
    m.PX[SYM] = float(bb.ex.price)
    return m._bot_extend(CUR["b"], sp(bb), apply, v or {})


def cfg_txt(bb):
    return open(os.path.join(bb.dir, f"config_{SYM}.json"), encoding="utf-8").read()


# ── ① before the birth
c1 = Clock(); e1 = Ex(c1, base=100, quote=1500)
b1 = Bot(e1, dict(BASE))
r = call(b1, False)
ok("① before the birth: the window says «wait until it starts»", not r["ok"] and "لم يضع مستوياته بعد" in r["msg"], r)
b1.run(walk(DOWN, 12))
L0 = b1.m.step_layout(1.0, 0.03, 0.01, 3, 15.0, 0, 400, 0.0008, 0.000001, 0.1)          # every group the bot could ever have

# ── ② the window's data at 0.80 (under the old bottom group 0.8626)
I = call(b1, False)
js_dn = sorted({r_["j"] for r_ in L0 if r_["j"] < -5}, reverse=True)
ok("② the window: 🪜 · levels 5 under · 2 over · 21 slots · 395 groups can be added under (the engine's 400) · 498 over (500) · the bot alive",
   I.get("ok") and I["kind"] == "grid_step" and I["m0"] == 5 and I["up0"] == 2 and I["n"] == 21 and len(I["dn"]) == 395
   and len(I["up"]) == 498 and [g["j"] for g in I["dn"]] == js_dn and I["alive"] and not I["pending"] and not I["eng_old"],
   {k: I.get(k) for k in ("ok", "msg", "m0", "up0", "n", "alive", "pending", "eng_old")})
g6 = [r_ for r_ in L0 if r_["j"] == -6]
g2 = [r_ for r_ in L0 if r_["j"] == 2]
ok("… the first group under = the engine's j −6 (base 0.8375 · 3 buys · their dollars · 3 crossed now at 0.80) · the first over = j 2 (its coins)",
   abs(I["dn"][0]["bp"] - g6[0]["bp"]) < 1e-12 and I["dn"][0]["n"] == 3 and abs(I["dn"][0]["usd"] - sum(x["q"] * x["bp"] for x in g6)) < 1e-6
   and I["dn"][0]["now"] == 3 and I["up"][0]["j"] == 2 and abs(I["up"][0]["coin"] - sum(x["sq"] for x in g2)) < 1e-9, (I["dn"][:1], I["up"][:1]))
own = b1.m._ext_own(b1.disk())
fb = float(e1.avail("XRP")) - own
ok(f"… the free XRP = the wallet {float(e1.avail('XRP')):.6f} − the bot's own coins outside an order {own:.6f} (the engine's _ext_own) = {I['free_b']:.6f}",
   own > 1 and I["free_b"] is not None and abs(I["free_b"] - max(0.0, fb)) < 1e-6, (I["free_b"], fb, own))
ok("… the free USDT = the wallet (the bot holds no dollars outside an order)", abs(I["free_q"] - float(e1.avail("USDT"))) < 1e-6, (I["free_q"], e1.avail("USDT")))

# ── ③ every refusal ⇒ the config untouched
t0 = cfg_txt(b1)
k_fit, acc = 0, 0.0
for g in I["up"]:
    acc += g["coin"]
    if acc > I["free_b"] * (1 + 1e-9) + 1e-12:
        break
    k_fit += 1
for v, frag, why in (({"dn": "abc"}, "تأكد من الأرقام", "not a number"), ({"dn": "-1"}, "تأكد من الأرقام", "negative"),
                     ({"up": "1.5"}, "تأكد من الأرقام", "a fraction"), ({}, "اكتب عدد المستويات", "nothing"),
                     ({"dn": "0", "up": "0"}, "اكتب عدد المستويات", "zeros"), ({"dn": "396"}, "أقصى ما يُضاف تحت 395", "396 under"),
                     ({"up": "499"}, "أقصى ما يُضاف فوق 498", "499 over"), ({"up": "60"}, f"يكفي {k_fit} مستوى", f"coins short (fits {k_fit})")):
    r = call(b1, True, v)
    ok(f"③ {why} ⇒ refused «{(r.get('msg') or '')[:90]}» · config untouched", not r["ok"] and frag in r["msg"] and cfg_txt(b1) == t0, r)
m.STEP_MAX_SLOTS, _mx = 30, m.STEP_MAX_SLOTS
r = call(b1, True, {"dn": "4"})
m.STEP_MAX_SLOTS = _mx
ok("③ over the slot cap (30 here: 21 + 12) ⇒ refused · config untouched", not r["ok"] and "أكثر من الحد (30)" in r["msg"] and cfg_txt(b1) == t0, r)
bd = dash_b(b1); bd["cfg"]["is_demo"] = True
m.PX[SYM] = float(e1.price)
r = m._bot_extend(bd, sp(b1), True, {"dn": "1"})
ok("③ a demo ⇒ refused (no real wallet) · config untouched", not r["ok"] and "للديمو" in r["msg"] and cfg_txt(b1) == t0, r)
open(os.path.join(b1.dir, script), "w").write("# an engine from before the extension\n")
Io, r = call(b1, False), call(b1, True, {"dn": "1"})
os.remove(os.path.join(b1.dir, script))
ok("③ an engine from before the feature ⇒ the window says so · apply refused «🧬 تحديث محرك البوت» · config untouched",
   Io.get("eng_old") and not r["ok"] and r.get("eng_old") and "تحديث محرك البوت" in r["msg"] and cfg_txt(b1) == t0, (Io.get("eng_old"), r))
s_txt = open(sp(b1), encoding="utf-8").read()
st_ = json.loads(s_txt); st_["self_destruct"] = True
json.dump(st_, open(sp(b1), "w"))
r = call(b1, True, {"dn": "1"})
open(sp(b1), "w", encoding="utf-8").write(s_txt)
ok("③ a bot being deleted ⇒ refused · config untouched", not r["ok"] and "قيد الحذف" in r["msg"] and cfg_txt(b1) == t0, r)
ok("③ no notice and no journal line from any refusal", not TG and not LOG, (TG, LOG))

# ── ④ 4 under + 2 over at 0.80 ⇒ the request ⇒ the engine applies it (inside the run: no restart) = a bot born with those limits
R4 = []
b1.run([("do", lambda bb: R4.append(call(bb, True, {"dn": "4", "up": "2"}))), ("do", lambda bb: R4.append(call(bb, True, {"dn": "1"}))),
        ("do", lambda bb: R4.append(call(bb, False))), ("wait", 30)] + walk(TAIL, 12))
r, r2, Ip = (R4 + [{}, {}, {}])[:3]
cf = json.loads(cfg_txt(b1))
rq = cf.get("ext_req") or {}
nf = 1.03 ** -9.5
ok(f"④ applied «{(r.get('msg') or '')[:160]}»", r.get("ok") and "4 مستوى تحت حتى 0.766" in r["msg"] and "12 شراء ثابت" in r["msg"]
   and "2 مستوى فوق" in r["msg"] and "6 بيعة" in r["msg"] and "⚡ 6 شراء عبرها السعر" in r["msg"], r)
ok(f"… the request: an id · floor {rq.get('floor')} (half a step under the new bottom group 0.7664) · up 4 · the config min 0.755 / up 4",
   rq.get("id") and abs(float(rq.get("floor") or 0) - nf) < 1e-9 and rq.get("up") == 4 and cf.get("min_price") == rq.get("floor") and cf.get("up_groups") == 4, cf)
ok("… one notice · one journal line", len(TG) == 1 and len(LOG) == 1 and "4 مستوى تحت" in LOG[0] and "2 مستوى فوق" in TG[0], (TG, LOG))
ok("… a second request before the engine applied the first ⇒ refused («لم يطبّقه البوت بعد») · the window says it waits",
   not r2.get("ok") and "لم يطبّقه البوت بعد" in (r2.get("msg") or "") and Ip.get("pending"), (r2, Ip.get("pending")))
st = b1.st
Lx = [x for x in b1.hist() if "↕️ [تمديد]" in x]
ok(f"… the engine applied it once (ext_done = the id · floor/up saved) · one ↕️ line «{(Lx or [''])[0][:120]}»",
   st.get("ext_done") == rq.get("id") and abs(float(st["step"]["floor"]) - nf) < 1e-9 and st["step"]["up"] == 4 and len(Lx) == 1
   and "4 مستوى تحت" in Lx[0] and "2 مستوى فوق" in Lx[0], (st.get("ext_done"), st["step"], Lx))
c2 = Clock(); e2 = Ex(c2, base=100, quote=1500)
b2 = Bot(e2, dict(BASE, min_price=float(rq.get("floor") or 0), up_groups=4))
b2.run(walk(DOWN, 12))
b2.run([("wait", 30)] + walk(TAIL, 12))
k1, k2 = sorted(b1.st["slots"]), sorted(b2.st["slots"])
ok(f"… the same slots as a bot BORN with the floor {nf:.6g} and 4 over ({len(k2)})", k1 == k2, sorted(set(k1) ^ set(k2))[:8])
ok("… the same sales slot by slot", {k: s.get("n") for k, s in b1.st["slots"].items()} == {k: s.get("n") for k, s in b2.st["slots"].items()})
bx = [x for x in b1.fill_lines if x.startswith("🟢") and ("المستوى -6 " in x or "المستوى -7 " in x)]
pxs = [float(x.split("السعر: ")[1].split(" ")[0]) for x in bx]
ok("… the 2 groups the price had crossed (6 buys) bought at once at the market price (≤ 0.80 × 1.002 — under their 0.8375 / 0.8131)",
   len(bx) >= 6 and all(p <= 0.80 * 1.002 + 1e-9 for p in pxs[:6]), (len(bx), pxs[:8]))
p1, p2 = float(b1.st["total_profit"]), float(b2.st["total_profit"])
ok(f"… profit {p1:.6f}$ ≥ the born bot's {p2:.6f}$ · books = wallet at every loop (both)", p1 >= p2 - 1e-9 and not b1.errors and not b2.errors
   and b1.audits > 20, (p1, p2, b1.errors[:3], b2.errors[:3]))
I2 = call(b1, False)
ok("… the window afterwards: 9 under · 4 over · nothing waiting · 391 more can be added under", I2.get("ok") and I2["m0"] == 9 and I2["up0"] == 4
   and not I2["pending"] and len(I2["dn"]) == 391, {k: I2.get(k) for k in ("m0", "up0", "pending")})
own = b1.m._ext_own(b1.disk())
ok(f"… the free XRP still = the wallet − the engine's own coins ({own:.6f})", abs(I2["free_b"] - max(0.0, float(b1.ex.avail("XRP")) - own)) < 1e-6,
   (I2["free_b"], float(b1.ex.avail("XRP")), own))

shutil.rmtree(R, ignore_errors=True)
for bb in (b1, b2):
    shutil.rmtree(bb.dir, ignore_errors=True)
n_ok = sum(res)
print(f"{'✅' if res and n_ok == len(res) else '❌'} t_ext_dash: {n_ok}/{len(res)}")
sys.exit(0 if res and n_ok == len(res) else 1)
