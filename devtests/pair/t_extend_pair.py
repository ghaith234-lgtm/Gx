# 🔀↕️ v3.36.99 — the owner 05-12: «سوي الانفنتي والبلس وخليه داخل التمديد داخل التفاصيل المدى والعملتين من الجانبين اقدر اعدل عليهم».
#   «شبكة عملتين» gets new levels on its own ladder: under the lowest level (buys with the main coin) and above the highest (sales of the
#   second coin from the wallet «as if bought» at their ratio — exactly like its birth). The dashboard checks the free coins of the wallet
#   (after the needs of every bot on it), then writes a request with an id (ext_req in the config); the engine applies it ONCE (ext_done
#   saved with the new levels in one save). Every run is the REAL engine on the fake exchange (pairsim) with the wallet audited against
#   the books at every loop, and the request goes through the dashboard's own function (_pair_extend — the window's button):
#   ① down: the ratio fell under the lowest level · +3 below ⇒ the new levels are bought at once (at the ratio now — cheaper) · the same
#      coins as a bot born with 6 below · the way back up sells them all with profit
#   ② up: the ratio rose above the highest level · +3 above ⇒ sold at once · the same as a bot born with 6 above
#   ③ a power cut at every moment around the request ⇒ applied exactly once (one log line · the levels · the books = the wallet)
#   ④ a bad request (written by hand) ⇒ «⛔» once · nothing changes
#   ⑤ the dashboard's rules: not enough free coin (with the most that fits) · one request at a time · whole numbers · 2000 levels · demo ·
#      not born · the window data (the ladder ends · the free coins after the bots' needs)
#   ⑥ a new memory (state + backups gone) before or after the engine applied a request ⇒ born with the raised levels · never added twice
#   python3 devtests/pair/t_extend_pair.py [Holy_Dashboard.pyw] [-q]
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairsim as P

D = P.D
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")),
                            os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Holy_Dashboard.pyw")))
RES = []


def ok(name, cond, det=""):
    RES.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1500]}"), flush=True)


# ── the dashboard (its real _pair_extend) ──
R = tempfile.mkdtemp(prefix="t_extpair_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
_cwd = os.getcwd()
os.chdir(R)
_ld = importlib.machinery.SourceFileLoader("hd_extpair", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_extpair", _ld))
_a0 = sys.argv
sys.argv = ["x"]
_ld.exec_module(m)
sys.argv = _a0
os.chdir(_cwd)
m.ROOT = R
m.tg_send = lambda *a, **k: True
TG, JL = [], []
m._tg_b = lambda b, t, **k: TG.append(t)
m.log_event = lambda t: JL.append(t)
m._okx_post = lambda *a, **k: (_ for _ in ()).throw(AssertionError("the dashboard sent an order"))
SYM = "SOL-XRP"


class World:
    """one pair bot on the fake exchange + the dashboard looking at it (its folder · its config · the wallet's balance)"""
    def __init__(self, cfg, **mk):
        self.ex = P.market(**mk)
        self.b = P.PBot(self.ex, cfg=cfg)
        self.cp = os.path.join(self.b.dir, f"config_{SYM}.json")
        self.sp = os.path.join(self.b.dir, f"grid_state_{SYM}.json")
        self.B = {"dir": self.b.dir, "symbol": SYM, "cfg_path": self.cp, "cfg": dict(self.b.cfg)}
        self.ext = {"m": 0.0, "o": 0.0}
        self.replies = []
        a0 = self.b.audit

        def audit(final=False):                       # before every audit (the loop's first step) — the extension is the owner's move
            self.loop(self.b)
            return a0(final)
        self.b.audit = audit

    def loop(self, bb):
        """the coins the extension moved from your free coins to the bot (the audit's «aside» = what is not the bot's)"""
        st = bb.st or {}
        em, eo = float(st.get("ext_main") or 0), float(st.get("ext_other") or 0)
        if em != self.ext["m"] or eo != self.ext["o"]:
            bb.aside[bb.main] -= D(repr(em)) - D(repr(self.ext["m"]))
            bb.aside[bb.other] -= D(repr(eo)) - D(repr(self.ext["o"]))
            self.ext.update(m=em, o=eo)

    def dash(self):
        """the dashboard sees this wallet: the balance from the fake exchange · this bot only"""
        ex = self.ex

        def get(path, *a, **k):
            if "account/balance" in path:
                return {"code": "0", "data": [{"details": [{"ccy": c, "availBal": str(ex.avail(c))} for c in ("XRP", "SOL", "USDT")]}]}
            return None
        m._okx_get = get
        self.B["cfg"] = json.load(open(self.cp, encoding="utf-8"))
        m.bot_dirs = lambda: {self.b.dir: self.B}
        return self.B

    def extend(self, val, apply=True):
        r = m._bot_extend(self.dash(), self.sp, apply, val)
        self.replies.append(r)
        return r

    def step_extend(self, val):
        return lambda bb: self.extend(val)

    def log(self):
        return [str(e.get("msg") or "") for e in (self.b.log() or []) if isinstance(e, dict)]


def ratio_steps(ex, pts):
    mk = P.ratio_path(ex, lambda t, pts=pts: pts[min(len(pts) - 1, int(t // 300))])
    return [(i * 300, mk(i * 300)) for i in range(len(pts))]


def buys_sells(lines):
    return sum(1 for x in lines if x.startswith("🟢")), sum(1 for x in lines if x.startswith("🔴"))


def other_held(st):
    return sum(float(s.get("q") or 0) + float(s.get("dq") or 0) for s in (st.get("slots") or {}).values())


CFG = {"down_levels": 3, "up_levels": 3, "forced_base_ratio": 75.0}

# ─────────────── ① down ───────────────
LOWR = 66.0                                           # under level -6 (75 / 1.02⁶ = 66.597)
path = [75.0, LOWR, LOWR, LOWR, LOWR]
w = World(CFG)
w.b.run(ratio_steps(w.ex, path) + [(700, w.step_extend({"dn": "3"}))], end=1500)
st = w.b.state()
ref = World(dict(CFG, down_levels=6))
ref.b.run(ratio_steps(ref.ex, path), end=1500)
rs = ref.b.state()
nb, ns = buys_sells(w.b.lines)
xl = [x for x in w.log() if "[تمديد]" in x]
r = w.replies[0] if w.replies else {}
ok(f"① down · the ratio at {LOWR} under the lowest level · +3 below through the window («{str(r.get('msg'))[:110]}») ⇒ the engine adds "
   f"them once («{xl[0][:150] if xl else '—'}»)", r.get("ok") and len(xl) == 1 and (st.get("pair") or {}).get("dn") == 6
   and len(st.get("slots") or {}) == 9 and json.load(open(w.cp))["down_levels"] == 6, (r, xl, st.get("pair")))
ok(f"… the new levels bought at once at the ratio now ({nb} buys = the reference born with 6 below: {buys_sells(ref.b.lines)[0]}) · the same "
   f"SOL ({other_held(st):.8f} = {other_held(rs):.8f}) · main book {st.get('main_book')} = {rs.get('main_book')}",
   nb == 6 and buys_sells(ref.b.lines)[0] == 6 and abs(other_held(st) - other_held(rs)) <= other_held(rs) * 1e-6
   and abs(float(st.get("main_book") or 0) - float(rs.get("main_book") or 0)) < 1e-6, (nb, other_held(st), other_held(rs)))
ok(f"… the wallet = the books at every loop ({w.b.audits} checks) · the extension's coins counted as the bot's (ext_main "
   f"{st.get('ext_main')} XRP · main_start {st.get('main_start')})", not w.b.errors and w.b.audits > 10 and float(st.get("ext_main") or 0) == 60.0
   and abs(float(st.get("main_start") or 0) - 120.0) < 1e-9, w.b.errors[:2])
w.b.cleanup(); ref.b.cleanup()
w = World(CFG)
back = path + [76.0, 76.6, 77.0]
w.b.run(ratio_steps(w.ex, back) + [(700, w.step_extend({"dn": "3"}))], end=2700)
st = w.b.state()
nb, ns = buys_sells(w.b.lines)
ok(f"… and back up to 77: every bought level sold with profit ({nb} buys · {ns} sales · profit {float(st.get('total_profit') or 0):.6f} XRP) · "
   f"the wallet = the books", nb == 6 and ns >= 6 and float(st.get("total_profit") or 0) > 0 and not w.b.errors and not w.b.dup,
   (nb, ns, w.b.errors[:2]))
w.b.cleanup()

# ─────────────── ② up ───────────────
HIR = 84.6                                            # above the sale of level 5 (75 × 1.02⁶ = 84.46)
path = [75.0, HIR, HIR, HIR, HIR]
w = World(CFG)
w.b.run(ratio_steps(w.ex, path) + [(700, w.step_extend({"up": "3"}))], end=1500)
st = w.b.state()
ref = World(dict(CFG, up_levels=6))
ref.b.run(ratio_steps(ref.ex, path), end=1500)
rs = ref.b.state()
nb, ns = buys_sells(w.b.lines)
xl = [x for x in w.log() if "[تمديد]" in x]
r = w.replies[0] if w.replies else {}
ok(f"② up · the ratio at {HIR} above the highest level · +3 above («{str(r.get('msg'))[:110]}») ⇒ sold at once ({ns} sales = the reference "
   f"born with 6 above: {buys_sells(ref.b.lines)[1]}) · the same XRP ({float(st.get('main_book') or 0):.6f} = {float(rs.get('main_book') or 0):.6f})",
   r.get("ok") and len(xl) == 1 and ns == 6 and buys_sells(ref.b.lines)[1] == 6
   and abs(float(st.get("main_book") or 0) - float(rs.get("main_book") or 0)) < 1e-6 and (st.get("pair") or {}).get("up") == 6, (r, xl, ns))
ok(f"… the SOL came from your free SOL (ext_other {float(st.get('ext_other') or 0):.8f} = the three levels' 20 XRP at their ratio) · the "
   "wallet = the books", abs(float(st.get("ext_other") or 0) - sum(20 / (75 * 1.02 ** j) for j in (3, 4, 5))) < 1e-9 and not w.b.errors,
   (st.get("ext_other"), w.b.errors[:2]))
w.b.cleanup(); ref.b.cleanup()

# ─────────────── ③ a power cut at every moment around the request ───────────────
path = [75.0, 70.0, 70.0, 70.0]
base = World(CFG)
mark = {}


def req(bb, w_=base, mk=mark):
    mk["m"] = bb.moments
    w_.extend({"dn": "2", "up": "2"})


base.b.run(ratio_steps(base.ex, path) + [(500, req)], end=1100)
bst = base.b.state()
m0 = mark.get("m", 0)
bad = []
for k in range(1, 61):
    w = World(CFG)

    def req2(bb, w_=w):
        if not any(x.get("ok") for x in w_.replies):
            w_.extend({"dn": "2", "up": "2"})
    w.b.run(ratio_steps(w.ex, path) + [(500, req2)], end=1100, cut_at=[m0 + k])
    s2 = w.b.state()
    xl = [x for x in w.log() if "[تمديد]" in x]
    if (len(xl) != 1 or len(s2.get("slots") or {}) != 10 or w.b.errors or w.b.dup or abs(float(s2.get("ext_other") or 0) - float(bst.get("ext_other") or 0)) > 1e-12
            or abs(float(s2.get("main_book") or 0) - float(bst.get("main_book") or 0)) > 1e-6):
        bad.append((k, len(xl), len(s2.get("slots") or {}), w.b.errors[:1], s2.get("main_book"), bst.get("main_book")))
    w.b.cleanup()
ok(f"③ a power cut at each of the 60 moments after the request (save · log · order · ticker…): applied exactly once every time — one "
   f"«↕️ [تمديد]» line · 10 levels · the same books as without a cut · the wallet = the books", not bad and len(base.log()) > 0, bad[:3])
base.b.cleanup()

# ─────────────── ④ a bad request written by hand ───────────────
w = World(CFG)


def badreq(bb, w_=w):
    c = json.load(open(w_.cp))
    c["ext_req"] = {"id": "x1", "dn": -2, "up": 0}
    json.dump(c, open(w_.cp, "w"))


w.b.run(ratio_steps(w.ex, [75.0, 75.0, 75.0]) + [(300, badreq)], end=900)
st = w.b.state()
xl = [x for x in w.log() if "[تمديد]" in x]
ok(f"④ a bad request (−2 below, written by hand) ⇒ «{xl[0][:80] if xl else '—'}» once · nothing changed (6 levels · main book 60)",
   len(xl) == 1 and xl[0].startswith("⛔") and len(st.get("slots") or {}) == 6 and abs(float(st.get("main_book") or 0) - 60) < 1e-9
   and st.get("ext_done") == "x1" and not w.b.errors, (xl, st.get("ext_done")))
w.b.cleanup()

# ─────────────── ⑤ the dashboard's rules ───────────────
w = World(CFG, bal_xrp="100", bal_sol="1.0")                  # 100 XRP: 60 for the bot ⇒ 40 free (2 levels) · SOL: ≈0.785 ⇒ ≈0.215 free
w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
I = w.extend({}, apply=False)
lv = lambda j: 75 * 1.02 ** j
ok(f"⑤ the window data: the ladder ends (lowest buy {I.get('r_lo'):.6f} = 75/1.02³ · highest sale {I.get('r_hi'):.6f} = 75×1.02³) · "
   f"levels 3 · 3 · the free XRP {I.get('free_m')} (100 − the bot's 60) · the free SOL {I.get('free_o'):.8f}",
   I.get("ok") and abs(I["r_lo"] - lv(-3)) < 1e-9 and abs(I["r_hi"] - lv(3)) < 1e-9 and I["dn"] == 3 and I["up"] == 3
   and abs(I["free_m"] - 40.0) < 1e-9 and abs(I["free_o"] - (1.0 - sum(20 / lv(j) for j in range(3)))) < 1e-9 and not I["pending"], I)
cases = [({"dn": "3"}, "XRP الحر", "too many below (3 × 20 > 40)"), ({"up": "1"}, "SOL الحر", "too many above"),
         ({"dn": "1.5"}, "عدد صحيح", "a fraction"), ({"dn": "-1"}, "عدد صحيح", "negative"), ({"dn": "x"}, "عدد صحيح", "not a number"),
         ({}, "اكتب عدد المستويات", "nothing"), ({"dn": "1995"}, "2000", "over 2000 levels")]
c0 = json.load(open(w.cp))
for val, frag, why in cases:
    r = w.extend(val)
    ok(f"⑤ refused — {why}: «{str(r.get('msg'))[:110]}» · config unchanged", not r.get("ok") and frag in str(r.get("msg"))
       and json.load(open(w.cp)) == c0, r)
r = w.extend({"dn": "2"})
r2 = w.extend({"dn": "1"})
I2 = w.extend({}, apply=False)
ok(f"⑤ 2 below fit exactly (40 XRP) · a second request while the first waits for the engine is refused («{str(r2.get('msg'))[:80]}») · "
   "the window says it waits", r.get("ok") and not r2.get("ok") and "لم يطبّقه البوت بعد" in str(r2.get("msg")) and I2.get("pending"), (r, r2, I2))
w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
I3 = w.extend({}, apply=False)
ok("… the engine applied it ⇒ not waiting any more · the free XRP now 0 (the bot's book took it)", not I3.get("pending") and abs(I3["free_m"]) < 1e-9
   and I3["dn"] == 5, I3)
w.b.cleanup()
w = World(dict(CFG, is_demo=True))
w.b.run(ratio_steps(w.ex, [75.0]), end=60)
r = w.extend({"dn": "1"})
ok(f"⑤ demo: no real wallet ⇒ refused with the reason («{str(r.get('msg'))[:90]}»)", not r.get("ok") and "ديمو" in str(r.get("msg")), r)
w.b.cleanup()
w = World(CFG)
r = w.extend({"dn": "1"})
ok("⑤ not born yet (no levels) ⇒ refused", not r.get("ok") and "لم يضع مستوياته" in str(r.get("msg")), r)
w.b.cleanup()
# ─────────────── ⑥ a new memory (the state file and its backups gone) after a request ───────────────
for applied in (False, True):
    w = World(CFG)
    w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
    r = w.extend({"dn": "2", "up": "1"})
    if applied:
        w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
    rid = str((json.load(open(w.cp)).get("ext_req") or {}).get("id"))
    os.remove(w.sp)                                   # a new birth: the memory goes with its backups, the config stays
    shutil.rmtree(os.path.join(w.b.dir, f"backups_{SYM}"), ignore_errors=True)
    w.b.aside = None                                  # the new birth takes the wallet's coins again (the owner's move)
    w.b.st = None
    w.ext.update(m=0.0, o=0.0)
    w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
    st = w.b.state()
    pr = st.get("pair") or {}
    xl = [x for x in w.log() if "[تمديد]" in x]
    ok(f"⑥ a new memory {'after' if applied else 'before'} the engine applied the request ⇒ born with the raised levels "
       f"({pr.get('dn')} below · {pr.get('up')} above · {len(st.get('slots') or {})} levels · main book {st.get('main_book')}) · the request "
       f"not added a second time ({len(xl)} «↕️ [تمديد]» line{'' if applied else 's'})",
       r.get("ok") and str(st.get("ext_done")) == rid and pr.get("dn") == 5 and pr.get("up") == 4 and len(st.get("slots") or {}) == 9
       and abs(float(st.get("main_book") or 0) - 100) < 1e-9 and float(st.get("ext_main") or 0) == 0 and len(xl) == (1 if applied else 0)
       and not w.b.errors, (r, rid, st.get("ext_done"), pr, xl, w.b.errors[:2]))
    w.b.cleanup()

ok(f"the notices: one Telegram line and one journal line per applied request (Telegram {len(TG)} · journal {len(JL)})",
   len(TG) == len(JL) and len(TG) >= 5 and all("↕️" in t for t in TG), (TG[:3], JL[:3]))

shutil.rmtree(R, ignore_errors=True)
print(f"✅ t_extend_pair: {sum(RES)}/{len(RES)}" if RES and all(RES) else f"❌ t_extend_pair: {sum(RES)}/{len(RES)}")
sys.exit(0 if RES and all(RES) else 1)
