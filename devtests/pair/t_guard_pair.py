# 🔀🧮 v3.36.97 — the owner 04-12: «🔴 🧮 عملة خرجت من دفتر البوتات بلا تنفيذ — SOL · +0.12394393 SOL … البوتات: pair_sol_358b3e، sol»
#   right after his SOL-XRP «شبكة عملتين» bot bought SOL twice (0.061579359 + 0.062364573 = the notice's amount) — «صلحه».
#   The dashboard's REAL guard (gather · apply · qty audit) on the REAL pair engine (pairsim mock OKX · fake clock · fake keys · no network),
#   a guard round every 2 minutes + a round in the middle of every swap (the exchange already moved, the bot's file not yet):
#   ① the owner's case: 5 XRP · ratio up (2 sales) then down (2 buys) · a ♾️ grid «sol» on the same coin (a memory sell) — NO 🧮 alert ·
#     no «👤 تداول من خارج البوتات» · the pair's second coin counted as the bots' coin (= its book) · the free coin constant
#   ② the middle of a swap: the rounds wait («pair») — never compared, never an alert · a sale that waits for a better price (the main
#     coin jumped between the legs, the dollar held up to 10 min): compared (the legs are known) — equal
#   ③ six hours of a random ratio × «الربح يذهب إلى» main · other · half · usd — NO 🧮 alert, the free coin constant every round
#   ④ real problems still alert: SOL gone from the wallet without a trace ⇒ «🧮 العملة الحرة نقصت بلا دليل» · SOL from nowhere ⇒
#     «🧮 عملة خرجت من دفتر البوتات بلا تنفيذ» · more SOL gone than the free coin ⇒ «🪙 عملة البوتات أكثر من الموجودة» naming «شبكة عملتين»
#   ⑤ the update itself: a baseline from before p194 (the pair's coin then «free») ⇒ the first round takes a new baseline — no false «نقصت»
#     (the same old baseline without the «~» signature WOULD alert — the reason it is there)
#   ⑥ deleting the pair bot: «del» waits while it withdraws · then a new baseline (its coin is yours) — no alert
#   python3 devtests/pair/t_guard_pair.py [Holy_Dashboard.pyw] [-q]
import importlib.machinery, importlib.util, json, math, os, random, shutil, sys, tempfile, time as _rt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairsim as P
from pairsim import Clock, PBot, D, _fake_dt

Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")),
                            os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Holy_Dashboard.pyw")))
RES = []


def ok(name, cond, det=""):
    RES.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1500]}"), flush=True)


# ─────────────── the dashboard (its real guard) ───────────────
R = tempfile.mkdtemp(prefix="t_guardpair_")
json.dump({"port": 8097}, open(os.path.join(R, "dashboard_config.json"), "w"))
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
_cwd = os.getcwd()
os.chdir(R)
_ld = importlib.machinery.SourceFileLoader("hd_guardpair", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_guardpair", _ld))
_a0 = sys.argv
sys.argv = ["x"]
_ld.exec_module(m)
sys.argv = _a0
os.chdir(_cwd)
m.ROOT = R
m._okx_pub = lambda p: {"code": "0", "data": [{"tickSz": "0.01", "lotSz": "0.000001", "minSz": "0.01"}]} if "instruments" in p else None
m._okx_post = lambda *a, **k: (_ for _ in ()).throw(AssertionError("the guard placed/canceled an order"))
TG = []
m.tg_send = lambda t, *a, **k: TG.append(str(t)) or True


class DT:
    def __init__(self, c):
        self.c = c

    def time(self):
        return self.c.t

    def sleep(self, s):
        pass

    def __getattr__(self, n):
        return getattr(_rt, n)


KEY = P.DEFAULT_CFG["api_key"], P.DEFAULT_CFG["secret_key"], P.DEFAULT_CFG["passphrase"]
XRP_PX, R0 = "0.785", 80.9                   # the owner's market: 1 SOL ≈ 80.9 XRP
OWNER = {"main_value": 5.0, "grid_percentage": 0.0125, "down_levels": 6, "up_levels": 3, "profit_to": "main"}


def grid_sol(qty=0.2):
    """a ♾️ grid «sol» on the same coin: one memory sell (its coin free in the wallet — counted by the guard as «مشتراة»)"""
    d = os.path.join(tempfile.mkdtemp(prefix="gp_", dir=R), "sol")
    os.makedirs(d)
    cfg = {"api_key": KEY[0], "secret_key": KEY[1], "passphrase": KEY[2], "symbol": "SOL-USDT", "bot_type": "grid", "usd_value": 12.0,
           "grid_percentage": 0.01, "bot_id": "HBSOLGRID001", "is_demo": False}
    json.dump(cfg, open(os.path.join(d, "config_SOL-USDT.json"), "w"))
    json.dump({"limit_buys": {}, "limit_sells": {}, "virtual_sells": {"v1": {"locked_qty": qty, "target_price": 70.0, "cost_px": 60.0}},
               "current_price": 63.5}, open(os.path.join(d, "grid_state_SOL-USDT.json"), "w"))
    return {"dir": d, "symbol": "SOL-USDT", "cfg": cfg}


class Guard:
    """the dashboard's guard round on one wallet: the pair bot (+ a ♾️ grid on SOL) and the pairsim exchange"""

    def __init__(self, b, extra=(), every=120.0, mid=True):
        self.b, self.ex, self.c = b, b.ex, b.clock
        m.time, m.datetime = DT(self.c), _fake_dt(self.c)
        self.B = {"dir": b.dir, "symbol": b.sym, "cfg": dict(b.cfg)}
        self.bots = [self.B] + list(extra)
        m.bot_dirs = lambda: {os.path.basename(x["dir"]): x for x in self.bots}
        self.wid = m._gd_wid(KEY[0])
        json.dump({"wallets": [{"name": "main", "api": KEY[0], "sec": KEY[1], "pass": KEY[2]}]}, open(m.APP_CFG, "w"))
        self.g = m._gd_empty()
        self.fl, self.bills = [], []
        self.rounds = []                       # (t, tag, SOL row of the audit view)
        self.every, self.next = float(every), self.c.t
        f0 = self.ex._fill

        def fill(o, sz, px):
            fee0 = o["fee"]
            f0(o, sz, px)
            if sz > 0:
                self.fl.append((int(self.c.t * 1000), o["ordId"], o["cl"], o["inst"], o["side"], px, sz, o["fee"] - fee0, o["feeCcy"], len(self.fl) + 1))
        self.ex._fill = fill
        m._okx_get = self.get
        b.on_loop = self.loop
        if mid:
            self.ex.after_place = lambda o: self.scan("mid") if str(o.get("cl") or "").startswith(b.bot_id) else None

    def get(self, path, *k):
        import urllib.parse as up
        ex = self.ex
        u = up.urlparse(path)
        q = dict(up.parse_qsl(u.query))
        if u.path.endswith("/trade/fills"):
            beg = int(q.get("begin") or 0)
            rows = sorted((f for f in self.fl if f[0] > beg), key=lambda f: -f[9])
            if q.get("after"):
                rows = [f for f in rows if f[9] < int(q["after"])]
            return {"code": "0", "data": [{"ordId": f[1], "clOrdId": f[2], "instId": f[3], "side": f[4], "fillSz": str(f[6]), "fillPx": str(f[5]),
                                           "fee": str(-f[7]), "feeCcy": f[8], "tradeId": str(f[9]), "billId": str(f[9]), "ts": str(f[0])}
                                          for f in rows[:100]]}
        if u.path.endswith("/account/bills"):
            beg = int(q.get("begin") or 0)
            return {"code": "0", "data": [x for x in self.bills if int(x["ts"]) > beg]}
        if u.path.endswith("/account/balance"):
            det = [{"ccy": cc, "cashBal": str(ex.bal[cc]), "availBal": str(ex.avail(cc)), "frozenBal": "0"}
                   for cc in q.get("ccy", "").split(",") if ex.bal[cc] != 0]
            return {"code": "0", "data": [{"details": det}]}
        if u.path.endswith("/trade/orders-pending"):
            return {"code": "0", "data": []}                 # the pair engine leaves nothing on the book
        if u.path.endswith("/trade/order"):
            return {"code": "51603", "data": []}
        raise AssertionError("the guard asked OKX for " + path)

    def loop(self, bb):
        if self.c.t >= self.next:
            self.next = self.c.t + self.every
            self.scan("round")

    def scan(self, tag="round"):
        now = self.c.t
        m.PX["SOL-USDT"] = float(self.ex.ins["SOL-USDT"]["px"])
        W = {"wid": self.wid, "keys": KEY, "bots": self.bots, "acc": False, "label": "main"}
        snap = m._gd_gather(W, self.g, now)
        m._gd_apply(self.g, snap, now)
        m._gd_qty_audit(self.g, now, [snap])
        row = next((r for r in ((self.g.get("qa") or {}).get("view") or {}).get("coins") or [] if r.get("ccy") == "SOL"), None)
        st = self.b.st or {}
        self.rounds.append((round(now), tag, dict(row or {}), bool(st.get("op")), json.loads(json.dumps(st.get("op") or {}))))
        return snap

    def qa_events(self):
        return [(e.get("key"), e.get("title"), str(e.get("detail"))[:240]) for e in self.g.get("events") or []
                if str(e.get("key") or "").startswith("qa:")]

    def manual(self):
        return [e.get("title") for e in self.g.get("events") or [] if e.get("kind") == "manual_trade"]


def book_other(st):
    """the engine's own second-coin book (slots + kept profit) — what the guard should count"""
    S = st.get("slots") or {}
    return sum(float(s.get("q") or 0) + float(s.get("dq") or 0) for s in S.values()) + float(st.get("profit_other") or 0)


def held_path(ex, pts, hold=600):
    """steps: the ratio held at each value for `hold` seconds (the main coin's dollar price fixed)"""
    mk = P.ratio_path(ex, lambda t, pts=pts, hold=hold: pts[min(len(pts) - 1, int(t // hold))])
    return [(i * hold, mk(i * hold)) for i in range(len(pts))]


def market():
    return P.market(xrp=XRP_PX, sol=str(round(R0 * float(XRP_PX), 2)), bal_xrp="100", bal_sol="1.0", usdt="10")


def counts(b):
    return sum(1 for x in b.lines if x.startswith("🔴")), sum(1 for x in b.lines if x.startswith("🟢"))


# ─────────────── ① the owner's case ───────────────
ex = market()
b = PBot(ex, cfg=OWNER)
gs = grid_sol()
gd = Guard(b, extra=[gs])
b.run(held_path(ex, [R0, R0 * 1.016, R0 * 1.03, R0 * 1.011, R0 * 0.998, R0 * 0.998]), end=3900)
ns, nb = counts(b)
ev = gd.qa_events()
cmp_ = [r for r in gd.rounds if r[2].get("st") in ("ok", "base")]
free0 = [r[2].get("free") for r in cmp_]
last = cmp_[-1][2] if cmp_ else {}
st = b.state()
ok(f"① the owner's case (SOL-XRP 5 XRP · {ns} sales then {nb} buys · a ♾️ grid on SOL too) · {len(gd.rounds)} guard rounds — "
   "NO 🧮 alert (the owner's «عملة خرجت من دفتر البوتات» gone) · no Telegram 🧮 · the engine's books = the wallet",
   ns >= 2 and nb >= 2 and not ev and not any("🧮" in t for t in TG) and not b.errors and len(cmp_) >= 20,
   (ns, nb, ev[:3], [t for t in TG if "🧮" in t][:2], b.errors[:2], len(cmp_)))
ok("… the pair's fills are the bots' (no «👤 تداول من خارج البوتات») · the SOL row: the pair's second coin = its book "
   f"({last.get('ph')} = {book_other(st):.12g}) · 🪙 own = the grid's 0.2 + the pair's · the free coin the same every round",
   not gd.manual() and abs(float(last.get("ph") or 0) - book_other(st)) < 1e-9
   and abs(float(last.get("own") or 0) - (0.2 + book_other(st))) < 1e-9 and max(free0) - min(free0) < 1e-9,
   (gd.manual()[:2], last.get("ph"), book_other(st), last.get("own"), min(free0), max(free0)))
mid = [r for r in gd.rounds if r[1] == "mid"]
ok(f"② the middle of every swap ({len(mid)} rounds right after an order — the exchange moved, the bot's file not yet): the round waits "
   "(«pair») — never compared, never an alert",
   len(mid) >= 8 and all(r[2].get("st") == "wait" and "pair" in (r[2].get("lim") or []) for r in mid),
   [(r[0], r[2].get("st"), r[2].get("lim")) for r in mid if not (r[2].get("st") == "wait" and "pair" in (r[2].get("lim") or []))][:4])
b.cleanup()

# ── ② a sale waiting for a better price (the main coin jumps between the two legs — the dollar held up to 10 minutes) ──
ex = market()
b = PBot(ex, cfg=OWNER)
gd = Guard(b)
jumped = []


def jump(o):
    if str(o.get("cl") or "").startswith(b.bot_id):
        gd.scan("mid")
        if o["inst"] == "SOL-USDT" and o["side"] == "sell" and not jumped:
            jumped.append(o["ordId"])
            ex.set("XRP-USDT", D(XRP_PX) * D("1.03"))       # XRP +3% right after SOL was sold ⇒ buying XRP back would lose


ex.after_place = jump
b.run(held_path(ex, [R0, R0 * 1.016, R0 * 1.016], hold=900), end=2900)
held = [r for r in gd.rounds if r[1] == "round" and r[3] and (r[4].get("a") or {}).get("st") == "done" and not r[4].get("b")]
ev = gd.qa_events()
ok(f"② a sale waiting for a better price (XRP +3% between the legs): {len(held)} rounds while the dollar was held — compared "
   "(the legs are known) and equal · NO 🧮 alert · it completed afterwards",
   jumped and len(held) >= 2 and all(r[2].get("st") in ("ok", "base") and abs(float(r[2].get("d") or 0)) < 1e-9 for r in held)
   and not ev and counts(b)[0] >= 1 and not b.errors,
   (jumped, len(held), [(r[0], r[2].get("st"), r[2].get("d"), r[2].get("lim")) for r in held][:4], ev[:2], counts(b), b.errors[:2]))
b.cleanup()

# ─────────────── ③ six hours of a random ratio × «الربح يذهب إلى» ───────────────
bad3, tot = [], []
for pt in ("main", "other", "half", "usd"):
    rng = random.Random({"main": 3, "other": 5, "half": 7, "usd": 11}[pt])
    ex = market()
    b = PBot(ex, cfg=dict(OWNER, profit_to=pt, up_levels=4))
    gd = Guard(b, extra=[grid_sol(0.1)], every=300)
    r, pts = R0, []
    for i in range(6 * 12):                        # every 5 minutes for 6 hours
        r *= math.exp(rng.gauss(0, 0.006) + 0.004 * math.sin(i / 5.0))
        pts.append(round(r, 6))
    b.run(held_path(ex, pts, hold=300), end=6 * 3600 + 60)
    ns, nb = counts(b)
    cmp_ = [r_ for r_ in gd.rounds if r_[2].get("st") in ("ok", "base")]
    fr = [r_[2].get("free") for r_ in cmp_]
    ev = gd.qa_events()
    tot.append(f"{pt}: {ns}🔴/{nb}🟢 · {len(cmp_)} rounds")
    if ev or b.errors or gd.manual() or ns < 3 or nb < 3 or len(cmp_) < 40 or max(fr) - min(fr) > 1e-9:
        bad3.append((pt, ns, nb, ev[:2], b.errors[:1], gd.manual()[:1], len(cmp_), min(fr), max(fr)))
    b.cleanup()
ok("③ six hours of a random ratio × «الربح يذهب إلى» (main · other · half · usd) + a ♾️ grid on SOL — NO 🧮 alert, the free SOL "
   "constant every round, the engine's books = the wallet (" + " · ".join(tot) + ")", not bad3, bad3)

# ─────────────── ④ real problems still alert ───────────────


def problem(delta, name):
    """trade a while, then change the wallet's SOL without any trace (no fill · no bill) and keep watching"""
    ex = market()
    b = PBot(ex, cfg=OWNER)
    b.audit_on = False                              # the test itself breaks «books = wallet»
    gd = Guard(b, extra=[grid_sol()], mid=False)
    steps = held_path(ex, [R0, R0 * 1.016, R0 * 0.998, R0 * 0.998], hold=600)
    steps.append((1500, lambda bb: ex.bal.__setitem__("SOL", ex.bal["SOL"] + D(str(delta)))))
    b.run(steps, end=2400)
    ev = gd.qa_events()
    b.cleanup()
    return ev, gd


ev, gd = problem(-0.05, "gone")
ok("④ 0.05 SOL gone from the wallet without a trace (the pair bot trading on the same coin) ⇒ «🧮 العملة الحرة نقصت بلا دليل — SOL»",
   any(k.startswith("qa:free:") and "نقصت بلا دليل" in t for k, t, _ in ev) and not any("خرجت من دفتر البوتات" in t for _k, t, _ in ev), ev)
ev, gd = problem(+0.05, "appeared")
ok("… 0.05 SOL from nowhere ⇒ «🧮 عملة خرجت من دفتر البوتات بلا تنفيذ — SOL» (the real case of the notice the owner saw)",
   any(k.startswith("qa:free:") and "خرجت من دفتر البوتات" in t for k, t, _ in ev), ev)
ev, gd = problem(-0.9, "short")
sh = [x for x in ev if x[0].startswith("qa:own:")]
ok("… more SOL gone than the free coin ⇒ «🪙 عملة البوتات أكثر من الموجودة في المحفظة — SOL» — its text names «شبكة عملتين» "
   "(the pair's coin is the bots' coin now)", sh and "شبكة عملتين" in sh[0][2], ev)

# ─────────────── ⑤ the update itself ───────────────


def update_case(keep_sig):
    ex = market()
    b = PBot(ex, cfg=OWNER)
    gd = Guard(b, extra=[grid_sol()], mid=False)
    out = {}

    def old_baseline(bb):
        """the baseline a dashboard before p194 left behind: the pair's coin was «free» ⇒ S0 higher by the pair's book · no «~»"""
        C = ((gd.g.get("qa") or {}).get("c") or {}).get(f"{gd.wid}:SOL") or {}
        ph = float(next((r for r in ((gd.g.get("qa") or {}).get("view") or {}).get("coins") or [] if r.get("ccy") == "SOL"), {}).get("ph") or 0)
        C["S0"] = float(C["S0"]) + ph
        if not keep_sig:
            C["bsig"] = [x.rstrip("~") for x in C.get("bsig") or []]
        out["ph"] = ph
    steps = held_path(ex, [R0, R0], hold=600)
    steps.append((700, old_baseline))
    b.run(steps, end=1500)
    rows = [r for r in gd.rounds if r[0] > gd.c.t - 800]
    b.cleanup()
    return gd.qa_events(), rows, out


ev, rows, out = update_case(keep_sig=False)
ok(f"⑤ the update: a baseline from before p194 (the pair's {out.get('ph', 0):.6g} SOL then «free») ⇒ the first round takes a new "
   "baseline — NO false «نقصت بلا دليل»",
   out.get("ph", 0) > 0.1 and not ev and any(r[2].get("st") == "base" for r in rows), (out, ev, [(r[0], r[2].get("st")) for r in rows][:6]))
ev, rows, out = update_case(keep_sig=True)
ok("… the control: the same old baseline WITHOUT the «~» signature would alert «نقصت بلا دليل» (why the signature is there)",
   any(k.startswith("qa:free:") and "نقصت بلا دليل" in t for k, t, _ in ev), ev)

# ─────────────── ⑥ deleting the pair bot ───────────────
ex = market()
b = PBot(ex, cfg=OWNER)
gd = Guard(b, extra=[grid_sol()])


def delete(bb):
    """the dashboard's 🗑️: «self_destruct» written into the bot's state file (the engine takes it at its next save)"""
    p = os.path.join(bb.dir, f"grid_state_{bb.sym}.json")
    s = json.load(open(p))
    s["self_destruct"] = True
    json.dump(s, open(p, "w"))


steps = held_path(ex, [R0, R0 * 1.016, R0 * 0.998, R0 * 0.998], hold=600)
steps.append((1900, delete))
b.run(steps, end=2900)
n0 = len(gd.rounds)
for _i in range(5):                                # the engine withdrew and exited — the dashboard keeps watching the wallet
    gd.c.tick(120)
    gd.scan("after")
st = b.state()
ev = gd.qa_events()
tail = gd.rounds[n0:]
ok("⑥ deleting the pair bot: it withdraws (destruct_done) · then a new baseline (its coin is yours now: 🔀 0 in the row) — NO 🧮 alert",
   st.get("destruct_done") and not ev and tail and all(float(r[2].get("ph") or 0) == 0 for r in tail)
   and all(r[2].get("st") in ("ok", "base") for r in tail),
   (st.get("destruct_done"), ev[:2], [(r[0], r[2].get("st"), r[2].get("ph"), r[2].get("lim")) for r in tail][:5]))
b.cleanup()

# ─────────────── ⑦ the pair's book for the audit (each state) ───────────────
B7 = {"dir": R, "symbol": "SOL-XRP", "cfg": dict(P.DEFAULT_CFG, symbol="SOL-XRP")}
S7 = {"pair": {"other": "SOL", "main": "XRP"}, "slots": {"0": {"side": "sell", "q": 0.06, "dq": 0.0}}, "other_book": 0.07, "main_book": 25.0,
      "profit_other": 0.01}
cases = [("before its birth", {"other_book": 0.0}, {"q": 0.0, "wait": "born"}),
         ("idle", S7, {"q": 0.07, "wait": ""}),
         ("a buy: the first leg sent (not answered)", dict(S7, op={"kind": "buy", "a": {"st": "send"}, "b": None, "sold": 0.0, "got": 0.0}),
          {"q": 0.07, "wait": "op"}),
         ("a buy: the second leg on its way", dict(S7, op={"kind": "buy", "a": {"st": "done"}, "b": {"st": "live"}, "sold": 5.0, "got": 0.0}),
          {"q": 0.07, "wait": "op"}),
         ("a buy: the legs known, SOL received", dict(S7, op={"kind": "buy", "a": {"st": "done"}, "b": None, "sold": 5.0, "got": 0.0615}),
          {"q": 0.1315, "wait": ""}),
         ("a sale waiting for a better price (SOL sold, the dollar held)", dict(S7, op={"kind": "sell", "a": {"st": "done"}, "b": None,
                                                                                       "sold": 0.06, "got": 0.0, "usd": 3.8}),
          {"q": 0.01, "wait": ""}),
         ("being deleted", dict(S7, self_destruct=True), {"q": 0.0, "wait": "del"}),
         ("withdrew", dict(S7, self_destruct=True, destruct_done=True), {"q": 0.0, "wait": ""})]
bad7 = []
for nm, st7, want in cases:
    got = m._gd_qa_pair(B7, st7)
    if got.get("wait") != want["wait"] or abs(float(got.get("q") or 0) - want["q"]) > 1e-12:
        bad7.append((nm, got, want))
ok("⑦ the pair's book for the audit: before its birth ⇒ wait · idle ⇒ its book · a leg not answered / on its way ⇒ wait · the legs known "
   "⇒ book ± the swap (SOL received counted · SOL sold out) · being deleted ⇒ wait · withdrew ⇒ 0 (its coin is yours)", not bad7, bad7)

# ─────────────── ⑧ ↕️ v3.36.99 the extension (new levels from your free coins) ───────────────
ex = market()
b = PBot(ex, cfg=OWNER)
gd = Guard(b, extra=[grid_sol()])
B8 = dict(gd.B, cfg_path=os.path.join(b.dir, f"config_{b.sym}.json"))
m._tg_b = lambda bb, t, **k: True
moved = {"m": 0.0, "o": 0.0}
_a0 = b.audit


def _audit8(final=False):
    """the extension is the owner's move: his free coins become the bot's (the pairsim audit's «aside» = what is not the bot's)"""
    st_ = b.st or {}
    em, eo = float(st_.get("ext_main") or 0), float(st_.get("ext_other") or 0)
    if b.aside is not None and (em != moved["m"] or eo != moved["o"]):
        b.aside[b.main] -= D(repr(em)) - D(repr(moved["m"]))
        b.aside[b.other] -= D(repr(eo)) - D(repr(moved["o"]))
        moved.update(m=em, o=eo)
    return _a0(final)


b.audit = _audit8
R8 = []


def ext8(bb):
    B8["cfg"] = json.load(open(B8["cfg_path"], encoding="utf-8"))
    R8.append(m._bot_extend(B8, os.path.join(bb.dir, f"grid_state_{bb.sym}.json"), True, {"dn": "3", "up": "3"}))


steps = held_path(ex, [R0, R0, R0 * 1.03, R0 * 1.07, R0 * 1.01, R0 * 0.95, R0 * 0.90, R0 * 0.90], hold=600)
steps.append((900, ext8))
b.run(steps, end=4900)
st = b.state()
ev = gd.qa_events()
after = [r for r in gd.rounds if r[2].get("st") in ("ok", "base") and r[0] > gd.rounds[0][0] + 1000]
ns, nb = counts(b)
import re as _re
lv_s = {k[0] for k in b.sales if isinstance(k[0], int)}
lv_b = {int(x_.group(1)) for x_ in (_re.search(r"المستوى (-?\d+)", l_) for l_ in b.lines if l_.startswith("🟢")) if x_}
ok(f"⑧ ↕️ the extension (+3 below · +3 above from your free coins · «{str((R8 or [{}])[0].get('msg'))[:70]}») under the guard: the pair's "
   f"SOL book grew by {float(st.get('ext_other') or 0):.8f} — counted as your move (no 🧮 alert) · every round after it compared equal · "
   f"{ns} sales · {nb} buys — the new levels traded (sold 3 · 4 above · bought −7 · −8 below) · the books = the wallet",
   R8 and R8[0].get("ok") and float(st.get("ext_other") or 0) > 0.1 and (st.get("pair") or {}).get("dn") == 9 and not ev
   and not any("🧮" in t for t in TG) and len(after) >= 15 and all(abs(float(r[2].get("d") or 0)) < 1e-9 for r in after)
   and not b.errors and {3, 4} <= lv_s and {-7, -8} <= lv_b,
   (R8[:1], st.get("ext_other"), (st.get("pair") or {}).get("dn"), ev[:2], [(r[0], r[2].get("d"), r[2].get("st")) for r in after if abs(float(r[2].get("d") or 0)) >= 1e-9][:4],
    b.errors[:2], sorted(lv_s), sorted(lv_b), len(after)))
b.cleanup()

shutil.rmtree(R, ignore_errors=True)
n_ok = sum(RES)
print(("✅" if n_ok == len(RES) else "❌") + f" t_guard_pair: {n_ok}/{len(RES)}")
sys.exit(0 if n_ok == len(RES) else 1)
