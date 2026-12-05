# 🔀💎 «شبكة عملتين» — the owner 05-12: «اثناء التشغيل نقدر انغير ربح العملة يعني الربح يتغير في البيع» · «خلي الكرت مباشر موجود فيه
#   الثلاث، العملتين والدولار والربح اليومي الي بالاخضر كذلك حسب الربح». The card writes a request with an id (pt_req in the config ·
#   profit_to = the new choice for a new birth); the engine applies it ONCE (pt_done saved with the new choice in one save) and from the
#   NEXT sale only. Every run is the REAL engine on the fake exchange (pairsim) with the wallet audited against the books at every loop,
#   and the request goes through the dashboard's own function (_pair_pt — the card's buttons):
#   ① main → other → half → usd → main while it trades: each window's sales go where that window says (and only there) · one «💎 [الربح]»
#      line per change · the profit before a change stays in its coin · the wallet = the books at every loop
#   ② a sale in flight when the choice changes (its second leg waits for the dollar) ⇒ it ends with the choice it started with; the next
#      sale takes the new one
#   ③ a power cut at every moment around the request ⇒ applied exactly once (one line · the choice · the books = the wallet)
#   ④ a bad request (written by hand) ⇒ «⛔» once · nothing changes · the same choice again ⇒ no line
#   ⑤ a new memory (state + backups gone) after a request ⇒ born with the new choice · no second line
#   ⑥ the dashboard's rules: the four choices only · an old engine ⇒ refused with the button's name · the bot being deleted · the same
#      choice ⇒ nothing written · a waiting request is replaced by a newer one · a stopped bot ⇒ written, said it applies when it starts ·
#      demo works the same · not born yet ⇒ written (the birth takes it) · the card data (pt_wait while the engine has not applied it)
#   ⑦ the map's day parts after a change: the destination first, the coin made before kept (the card's rule · ui_pair_card ⑬)
#   python3 devtests/pair/t_pt_pair.py [Holy_Dashboard.pyw] [-q]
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


# ── the dashboard (its real _pair_pt) ──
R = tempfile.mkdtemp(prefix="t_ptpair_")
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
_cwd = os.getcwd()
os.chdir(R)
_ld = importlib.machinery.SourceFileLoader("hd_ptpair", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_ptpair", _ld))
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
m._eng_old = lambda b: bool(b.get("_old"))
m.is_alive = lambda d, sp=None: (bool(ALIVE.get(d, True)), 0)
ALIVE = {}
SYM = "SOL-XRP"
PTS = ("main", "other", "half", "usd")


class World:
    """one pair bot on the fake exchange + the dashboard looking at it (its folder · its config)"""
    def __init__(self, cfg, **mk):
        self.ex = P.market(**mk)
        self.b = P.PBot(self.ex, cfg=cfg)
        self.cp = os.path.join(self.b.dir, f"config_{SYM}.json")
        self.sp = os.path.join(self.b.dir, f"grid_state_{SYM}.json")
        self.B = {"dir": self.b.dir, "symbol": SYM, "cfg_path": self.cp, "cfg": dict(self.b.cfg)}
        self.replies = []

    def dash(self):
        self.B["cfg"] = json.load(open(self.cp, encoding="utf-8"))
        return self.B

    def pt(self, v):
        r = m._pair_pt(self.dash(), self.sp, v)
        self.replies.append(r)
        return r

    def step_pt(self, v, rec=None):
        def f(bb):
            if rec is not None:
                st = bb.st or {}
                rec.append((v, float(st.get("total_profit") or 0), float(st.get("profit_other") or 0), float(st.get("profit_usd") or 0)))
            self.pt(v)
        return f

    def log(self):
        return [str(e.get("msg") or "") for e in (self.b.log() or []) if isinstance(e, dict)]


def ratio_steps(ex, pts, dt=300):
    mk = P.ratio_path(ex, lambda t, pts=pts: pts[min(len(pts) - 1, int(t // dt))])
    return [(i * dt, mk(i * dt)) for i in range(len(pts))]


def sales(lines):
    return [x for x in lines if x.startswith("🔴")]


CFG = {"down_levels": 3, "up_levels": 3, "forced_base_ratio": 75.0}
ZIG = [71.5, 75.5, 78.5, 75.0]                       # one window: buys under 75 · sells back up · sells the wallet levels · back to 75

# ─────────────── ① main → other → half → usd → main while it trades ───────────────
w = World(CFG)
order = ["main", "other", "half", "usd", "main"]
rec = []
path = [75.0] + ZIG * len(order)
steps = ratio_steps(w.ex, path)
for i, v in enumerate(order[1:], start=1):
    steps.append((300 + i * 1200 - 100, w.step_pt(v, rec)))   # 100 s before the window starts (the ratio rests at 75)
cuts = []


def mark(bb):
    st = bb.st or {}
    rec.append(("end", float(st.get("total_profit") or 0), float(st.get("profit_other") or 0), float(st.get("profit_usd") or 0)))


steps.append((300 + len(order) * 1200 - 50, mark))
w.b.run(steps, end=300 + len(order) * 1200)
st = w.b.state()
pl = [x for x in w.log() if "[الربح]" in x]
rec = [("main", 0.0, 0.0, 0.0)] + rec                  # the first window: from the birth
win = []
for k in range(len(order)):
    a, b_ = rec[k], rec[k + 1]
    win.append((order[k], b_[1] - a[1], b_[2] - a[2], b_[3] - a[3]))
ns = len(sales(w.b.lines))
ok(f"① four changes through the card ({' → '.join(order)}) ⇒ four «💎 [الربح]» lines, each once · pt_done = the last request · the mode now "
   f"{(st.get('pair') or {}).get('pt')} · {ns} sales in {len(order)} windows",
   len(pl) == 4 and all(r.get("ok") for r in w.replies) and (st.get("pair") or {}).get("pt") == "main"
   and str(st.get("pt_done")) == str((json.load(open(w.cp)).get("pt_req") or {}).get("id")) and ns >= 4 * len(order), (pl, w.replies, ns))
tiny = 1e-3                                           # the main coin's lot rounding when it keeps the rest (never more than a step)
# «other» and «half» sell enough of the second coin for the cost at the WORST price the cap allows (the engine's cushion since v3.36.79) ⇒
# a better fill leaves a little main coin too — most of the profit still goes to the second coin («other») or about half («half»)
sh = lambda d: d[2] * 75 / (d[2] * 75 + d[1]) if d[2] * 75 + d[1] > 0 else 0.0
want = {"main": lambda d: d[1] > 0.01 and d[2] == 0 and d[3] == 0,
        "other": lambda d: d[2] > 0 and d[3] == 0 and sh(d) > 0.7,
        "half": lambda d: d[1] > 0.01 and d[2] > 0 and d[3] == 0 and 0.35 < sh(d) < 0.65,
        "usd": lambda d: d[3] > 0 and d[2] == 0 and abs(d[1]) < tiny}
for k, d in enumerate(win):
    ok(f"① window {k + 1} «{d[0]}»: the profit went only where it says — Δ main {d[1]:+.6f} XRP · Δ other {d[2]:+.8f} SOL · Δ dollar {d[3]:+.6f} USDT",
       want[d[0]](d), d)
ok(f"① the second coin's share of each window's profit at the ratio: main {sh(win[0]):.0%} · other {sh(win[1]):.0%} · half {sh(win[2]):.0%} · "
   f"usd {sh(win[3]):.0%} · main {sh(win[4]):.0%}", sh(win[0]) == 0 and sh(win[1]) > 0.7 and 0.35 < sh(win[2]) < 0.65 and sh(win[4]) == 0, win)
ok(f"① the profit before each change stayed in its coin: the totals = the windows' sums (XRP {float(st.get('total_profit') or 0):.6f} · SOL "
   f"{float(st.get('profit_other') or 0):.8f} · USDT {float(st.get('profit_usd') or 0):.6f}) · the wallet = the books at every loop "
   f"({w.b.audits} checks) · no sale written twice",
   abs(sum(d[1] for d in win) - float(st.get("total_profit") or 0)) < 1e-9 and abs(sum(d[2] for d in win) - float(st.get("profit_other") or 0)) < 1e-12
   and abs(sum(d[3] for d in win) - float(st.get("profit_usd") or 0)) < 1e-9 and not w.b.errors and not w.b.dup and w.b.audits > 50, w.b.errors[:2])
l1 = next((x for x in pl if "صار يذهب إلى SOL" in x), "")
ok(f"① the line says what changed and that the old profit stays («{l1[:150] or '—'}»)",
   "من البيعة القادمة" in l1 and "SOL (العملة الثانية)" in l1 and "(كان XRP (العملة الرئيسية))" in l1 and "يبقى بعملته" in l1, pl)
h = st.get("pt_hist") or []
ok(f"① the engine keeps the history of the changes (pt_hist: {[(x.get('from'), x.get('to')) for x in h]})",
   [(x.get("from"), x.get("to")) for x in h] == list(zip(order, order[1:])), h)
w.b.cleanup()

# ─────────────── ② a sale in flight when the choice changes ───────────────
for frm, to in (("main", "usd"), ("other", "main"), ("usd", "half")):
    w = World(dict(CFG, profit_to=frm, up_levels=1, down_levels=0))
    ex = w.ex
    hold = {"n": 0, "pt": None}

    def steal(o, ex=ex, hold=hold):
        if o["side"] == "sell" and o["inst"] == "SOL-USDT" and o["acc"] > 0 and hold["n"] == 0:      # the first leg of the sale filled
            hold["n"] = 1
            ex.foreign["USDT"] += ex.avail("USDT")                                                    # another bot freezes the dollar
    ex.after_place = steal

    def change(bb, w_=w, to=to, hold=hold):
        hold["pt"] = bool((bb.st or {}).get("op"))
        w_.pt(to)
    xrp = ex.ins["XRP-USDT"]["px"]
    steps = [(10, lambda b: ex.set("SOL-USDT", (D("76.6") * xrp).quantize(D("0.01")))),       # above the sale of level 0 (76.5)
             (400, change), (1500, lambda b: ex.foreign.clear()),
             (1800, lambda b: ex.set("SOL-USDT", (D("74.9") * xrp).quantize(D("0.01")))),       # down: buys level 0 again
             (2100, lambda b: ex.set("SOL-USDT", (D("76.7") * xrp).quantize(D("0.01"))))]       # up: its second sale
    w.b.run(steps, end=2400)
    st = w.b.state()
    sl = sales(w.b.lines)
    p1 = P.sale_parts(sl[0]) if sl else {}
    p2 = P.sale_parts(sl[1]) if len(sl) > 1 else {}
    dest = {"main": "XRP", "other": "SOL", "usd": "USDT", "half": "SOL"}
    ok(f"② {frm} → {to} while the sale's second leg waited for the dollar (in flight at the change: {hold['pt']}) ⇒ that sale ended as «{frm}» "
       f"({dict(p1)}) · the next sale as «{to}» ({dict(p2)}) · the wallet = the books",
       hold["pt"] and len(sl) == 2 and p1.get(dest[frm], 0) > 0 and p2.get(dest[to], 0) > 0 and (to != "usd" or p2.get("USDT", 0) > 0)
       and (frm != "main" or p1.get("USDT", 0) == 0) and (to != "half" or p2.get("XRP", 0) > 0) and not w.b.errors and not w.b.dup,
       (hold, sl, w.b.errors[:2]))
    w.b.cleanup()

# ─────────────── ③ a power cut at every moment around the request ───────────────
path = [75.0, 75.0, 78.5, 75.0]
base = World(CFG)
mk_ = {}


def req(bb, w_=base, mk=mk_):
    mk["m"] = bb.moments
    w_.pt("usd")


base.b.run(ratio_steps(base.ex, path) + [(500, req)], end=1300)
bst = base.b.state()
m0 = mk_.get("m", 0)
bad = []
for k in range(1, 41):
    w = World(CFG)

    def req2(bb, w_=w):
        if not any(x.get("ok") for x in w_.replies):
            w_.pt("usd")
    w.b.run(ratio_steps(w.ex, path) + [(500, req2)], end=1300, cut_at=[m0 + k])
    s2 = w.b.state()
    pl = [x for x in w.log() if "[الربح]" in x]
    if (len(pl) != 1 or (s2.get("pair") or {}).get("pt") != "usd" or w.b.errors or w.b.dup
            or abs(float(s2.get("profit_usd") or 0) - float(bst.get("profit_usd") or 0)) > 1e-6):
        bad.append((k, len(pl), (s2.get("pair") or {}).get("pt"), w.b.errors[:1], s2.get("profit_usd"), bst.get("profit_usd")))
    w.b.cleanup()
ok(f"③ a power cut at each of the 40 moments after the request: applied exactly once every time — one «💎 [الربح]» line · «usd» · the "
   f"same dollar profit as without a cut ({float(bst.get('profit_usd') or 0):.6f}) · the wallet = the books",
   not bad and float(bst.get("profit_usd") or 0) > 0, bad[:3])
base.b.cleanup()

# ─────────────── ④ a bad request · the same choice ───────────────
w = World(CFG)


def badreq(bb, w_=w):
    c = json.load(open(w_.cp))
    c["pt_req"] = {"id": "x1", "pt": "btc"}
    json.dump(c, open(w_.cp, "w"))


def same(bb, w_=w):
    c = json.load(open(w_.cp))
    c["pt_req"] = {"id": "x2", "pt": "main"}
    json.dump(c, open(w_.cp, "w"))


w.b.run(ratio_steps(w.ex, [75.0, 75.0, 75.0, 75.0]) + [(300, badreq), (700, same)], end=1100)
st = w.b.state()
pl = [x for x in w.log() if "[الربح]" in x]
ok(f"④ a bad request («btc», written by hand) ⇒ «{pl[0][:90] if pl else '—'}» once · the mode stays main · the same choice again (main) "
   f"⇒ no line · pt_done follows both", len(pl) == 1 and pl[0].startswith("⛔") and (st.get("pair") or {}).get("pt") == "main"
   and st.get("pt_done") == "x2" and not w.b.errors, (pl, st.get("pt_done")))
w.b.cleanup()

# ─────────────── ⑤ a new memory after a request ───────────────
for applied in (False, True):
    w = World(CFG)
    w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
    if not applied:
        ALIVE[w.b.dir] = False                       # the bot stopped ⇒ the engine does not read it before the new memory
    r = w.pt("half")
    ALIVE.pop(w.b.dir, None)
    if applied:
        w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
    rid = str((json.load(open(w.cp)).get("pt_req") or {}).get("id"))
    os.remove(w.sp)
    shutil.rmtree(os.path.join(w.b.dir, f"backups_{SYM}"), ignore_errors=True)
    w.b.aside = None
    w.b.st = None
    w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
    st = w.b.state()
    pl = [x for x in w.log() if "[الربح]" in x]
    ok(f"⑤ a new memory {'after' if applied else 'before'} the engine applied the request ⇒ born with «half» · not applied a second time "
       f"({len(pl)} «💎 [الربح]» line{'' if applied else 's'})",
       r.get("ok") and (st.get("pair") or {}).get("pt") == "half" and str(st.get("pt_done")) == rid and len(pl) == (1 if applied else 0)
       and json.load(open(w.cp)).get("profit_to") == "half" and not w.b.errors, (r, st.get("pair"), pl))
    w.b.cleanup()

# ─────────────── ⑥ the dashboard's rules ───────────────
w = World(CFG)
w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
c0 = json.load(open(w.cp))
for val, frag, why in (("btc", "اختر", "not one of the four"), ("", "اختر", "nothing"), ("main", "الآن", "the same choice")):
    r = w.pt(val)
    ok(f"⑥ {why}: «{str(r.get('msg'))[:100]}» · nothing written", not r.get("ok") and frag in str(r.get("msg")) and json.load(open(w.cp)) == c0, r)
w.B["_old"] = True
r = w.pt("usd")
ok(f"⑥ an old engine ⇒ refused with the button's name («{str(r.get('msg'))[:110]}») · nothing written",
   not r.get("ok") and "🧬 تحديث محرك البوت" in str(r.get("msg")) and r.get("eng_old") and json.load(open(w.cp)) == c0, r)
w.B.pop("_old", None)
r = w.pt("other")
r2 = w.pt("usd")
c = json.load(open(w.cp))
snap = m._pair_snapshot(w.dash(), json.load(open(w.sp)))
ok(f"⑥ a request waiting for the engine is replaced by a newer one («{str(r2.get('msg'))[:110]}») · the card says it waits "
   f"(pt_wait {snap.get('pt_wait')}) · profit_to = usd for a new birth",
   r.get("ok") and r2.get("ok") and (c.get("pt_req") or {}).get("pt") == "usd" and c.get("profit_to") == "usd"
   and (snap.get("pt_wait") or {}).get("pt") == "usd" and "من البيعة القادمة" in str(r2.get("msg")), (r, r2, snap.get("pt_wait")))
w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
snap = m._pair_snapshot(w.dash(), json.load(open(w.sp)))
pl = [x for x in w.log() if "[الربح]" in x]
ok(f"⑥ the engine applied only the newest (one line: «{pl[0][:80] if pl else '—'}») ⇒ the card no longer waits · pt usd",
   len(pl) == 1 and "الدولار" in pl[0] and snap.get("pt_wait") is None and snap.get("pt") == "usd", (pl, snap.get("pt_wait")))
ALIVE[w.b.dir] = False
r = w.pt("half")
ALIVE.pop(w.b.dir, None)
ok(f"⑥ a stopped bot ⇒ written and said so («{str(r.get('msg'))[:120]}»)", r.get("ok") and "حين تشغّله" in str(r.get("msg")), r)
st0 = json.load(open(w.sp))
st0["self_destruct"] = True
json.dump(st0, open(w.sp, "w"))
r = w.pt("main")
ok(f"⑥ the bot being deleted ⇒ refused («{str(r.get('msg'))[:80]}»)", not r.get("ok") and "الحذف" in str(r.get("msg")), r)
w.b.cleanup()
w = World(dict(CFG, is_demo=True))
w.b.run(ratio_steps(w.ex, [75.0]), end=60)
r = w.pt("other")
ok(f"⑥ demo: the same («{str(r.get('msg'))[:80]}»)", r.get("ok") and (json.load(open(w.cp)).get("pt_req") or {}).get("pt") == "other", r)
w.b.cleanup()
w = World(CFG)
r = w.pt("usd")
w.b.run(ratio_steps(w.ex, [75.0, 75.0]), end=200)
st = w.b.state()
pl = [x for x in w.log() if "[الربح]" in x]
ok(f"⑥ not born yet ⇒ written · the birth takes it (born «{(st.get('pair') or {}).get('pt')}» · no «💎» line)",
   r.get("ok") and (st.get("pair") or {}).get("pt") == "usd" and not pl, (r, st.get("pair"), pl))
w.b.cleanup()
w = World(CFG)
w.B["symbol"] = "XRP-USDT"
w.B["cfg"] = dict(w.b.cfg, bot_type="grid")
r = m._pair_pt(dict(w.B, cfg=dict(w.b.cfg, bot_type="grid")), w.sp, "usd")
ok(f"⑥ not a two-coin bot ⇒ refused («{str(r.get('msg'))[:60]}»)", not r.get("ok"), r)
w.b.cleanup()
ok(f"⑥ no Telegram for a profit change (the log line is the record · journal {len(JL)})", not any("💎" in t for t in TG), TG[:3])

# ─────────────── ⑦ the map's day parts after a change (the same rule as the card: the destination first, the coin made before kept) ───────────────
DP = m._pair_day_parts
for args, want, why in [((0.4, 0.05, "XRP", "SOL", "other"), [(0.05, "SOL"), (0.4, "XRP")], "«other» after «main»: SOL first, the XRP of the morning after it"),
                        ((0.4, 0.0, "XRP", "SOL", "other"), [(0.0, "SOL"), (0.4, "XRP")], "«other» with no SOL sale yet: SOL shown (0) then XRP"),
                        ((0.0, 0.0, "XRP", "SOL", "half"), [(0.0, "XRP"), (0.0, "SOL")], "«half»: both coins, even at 0"),
                        ((0.4, 0.0, "XRP", "SOL", "main"), [(0.4, "XRP")], "«main»: XRP only"),
                        ((0.4, 0.05, "XRP", "SOL", "main"), [(0.4, "XRP"), (0.05, "SOL")], "«main» after «other»: XRP then the SOL kept"),
                        ((0.0, 0.0, "XRP", "SOL", "usd"), [], "«usd» with no coin profit: nothing (the dollar has its own line)"),
                        ((0.4, 0.05, "XRP", "SOL", "usd"), [(0.4, "XRP"), (0.05, "SOL")], "«usd» after the coins: both coins kept beside the dollar")]:
    got = DP(*args)
    ok(f"⑦ map day parts — {why}: {got}", got == want, (got, want))

shutil.rmtree(R, ignore_errors=True)
print(f"✅ t_pt_pair: {sum(RES)}/{len(RES)}" if RES and all(RES) else f"❌ t_pt_pair: {sum(RES)}/{len(RES)}")
sys.exit(0 if RES and all(RES) else 1)
