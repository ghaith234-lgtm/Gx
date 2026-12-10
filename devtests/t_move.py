# 🌋 «the next move» as a notice (v3.37.6). The owner (10-12): «ضيفه» — after the explanation: the 🌋 line (🗞️) becomes a notice when
#   two DIFFERENT signs meet (high implied volatility · a hot US-event day · a VIX jump · sudden media attention); Bitcoin's and Ethereum's
#   implied volatility are ONE sign (they rise together). No direction.
#   v3.37.7: the number is now the MEETING's own measurement (ci/move_combo.py · Bitcoin 2021–2026, a past-only rule: 52 days · the next day
#   ×1.56 · a big day 38% vs 21%); the per-sign multiples left the notice (different horizons; the volatility alone was weaker than the old
#   ×1.29, which was hindsight). A meeting completed only by the media sign (not measured) says so with no number.
#   A closed folder (no network · no keys · no orders):
#   ① the rule: one kind (even BTC + ETH volatility) ⇒ nothing · two kinds ⇒ one notice with the measured numbers in plain formal Arabic
#     (no Latin letters) · the same spell ⇒ nothing · re-arms when the signs part · not again within 20 hours · three kinds ⇒ «3 علامات» ·
#     the media sign says it isn't measured · a meeting completed by the media sign ⇒ no «×» · an old snapshot (> 1 hour) ⇒ nothing and no state change ·
#     ⛔ ⇒ nothing · 👁 the window only
#   ② the real rows: the dashboard's own 🏦/🗞️ builders give the rows this reads (the volatility row's flag · the event row's name)
#   ③ delivery: the tick sends it once as a market card · ⚙️ its own type in the market group (📲) · the guide says how it notifies
#   python3 devtests/t_move.py [Holy_Dashboard.pyw] [-q]
import importlib.machinery, importlib.util, json, os, re, shutil, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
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

R = tempfile.mkdtemp(prefix="t_move_")
json.dump({"port": 1}, open(os.path.join(R, "dashboard_config.json"), "w"))
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_move", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_move", ld)); a0 = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = a0
ORD = []
m._okx_post = lambda *a, **k: ORD.append(a) or (_ for _ in ()).throw(RuntimeError("devtests: no orders"))
m._okx_pub = lambda *a, **k: None
m._http_json = lambda *a, **k: None
m.tg_send = lambda *a, **k: True
m.app_feed_push = lambda *a, **k: None
time.sleep = lambda *a, **k: None
DAY = 86400
NOW = float(int(time.time()) // DAY * DAY + 10 * 3600)
REL = {"dvh:BTC": {"x": 1.29, "n": 90}, "dvh:ETH": {"x": 1.22, "n": 80}, "evx": {"x": 1.09, "n": 40}, "vixj": {"x": 1.11, "n": 30}}


def view(ts=NOW, dv=(), cal=False, vix=False, tone=False):
    pro = [{"k": "dv", "c": c, "val": "60.0", "flag": c in dv} for c in ("BTC", "ETH")]
    mac = [{"k": "cal", "flag": cal, "val": "بعد 5 س 20 د", "ti": "CPI y/y"}, {"k": "vix", "flag": vix}, {"k": "tone", "flag": tone},
           {"k": "dxy", "flag": True}]
    return {"ts": ts, "pro": {"rows": pro}, "mac": {"rows": mac}}


st = {}
A0 = m._move_facts(view(dv=("BTC", "ETH")), REL, st, NOW, {})
A1 = m._move_facts(view(dv=("BTC",), cal=True), REL, st, NOW + 300, {})
a1 = (A1 or [{}])[0].get("ln", "")
ok("① Bitcoin's and Ethereum's volatility together are ONE sign ⇒ nothing · an unrelated flag (the dollar) doesn't count", not A0, A0)
ok(f"① volatility + a hot event day ⇒ one market notice: «{a1[:200]}…»",
   len(A1) == 1 and A1[0]["sym"] == "السوق" and A1[0]["ty"] == "move" and A1[0]["lv"] == "now" and not A1[0]["urg"]
   and a1.startswith("🌋 حركة أكبر من المعتاد محتملة") and "الاتجاه غير معروف" in a1, A1)
ok("① the meeting's own measured number (×1.56 the next day · a big day 38% vs 21% · the week after calmer) · no per-sign multiples · "
   "the expected daily move ±3.1% · the event's Arabic name · «علامتان» · not a guarantee · no Latin letters",
   "×1.56" in a1 and "38%" in a1 and "21%" in a1 and "أهدأ" in a1 and "×1.29" not in a1 and "×1.09" not in a1 and "±3.1%" in a1
   and "التضخم" in a1 and "علامتان" in a1 and "لا ضمان" in a1 and "×1.22" not in a1 and "±3.1% للبيتكوين" in a1 and not re.search(r"[A-Za-z]", a1) and A1[0]["t"] == "السوق: " + a1.split("\n")[0], a1)
T = lambda h: NOW + h * 3600
B = [m._move_facts(view(T(0.25), dv=("BTC",), cal=True), REL, st, T(0.25), {}),
     m._move_facts(view(T(1), dv=("BTC",)), REL, st, T(1), {}),
     m._move_facts(view(T(2), dv=("BTC",), vix=True), REL, st, T(2), {}),
     m._move_facts(view(T(21), dv=("BTC",)), REL, st, T(21), {})]
B4 = m._move_facts(view(T(22), dv=("BTC",), vix=True, tone=True), REL, st, T(22), {})
b4 = (B4 or [{}])[0].get("ln", "")
ok(f"① the same spell ⇒ nothing · the signs part then meet again within 20 hours ⇒ nothing · after 20 hours (a new meeting) ⇒ a notice "
   f"({[len(x) for x in B]} · {len(B4)})", not any(B) and len(B4) == 1, (B, B4, st))
ok("① three kinds ⇒ «3 علامات» · two of them measured ⇒ the meeting's ×1.56 · the media sign says it isn't measured",
   "3 علامات" in b4 and "×1.56" in b4 and "×1.11" not in b4 and "لم يُقس" in b4 and "خوف الأسهم" in b4 and not re.search(r"[A-Za-z]", b4), b4)
st2 = {}
C1 = m._move_facts(view(dv=("ETH",), tone=True), {}, st2, NOW, {})
c1 = (C1 or [{}])[0].get("ln", "")
ok("① a meeting completed only by the media sign (not measured) ⇒ no «×» (nothing invented), said plainly · Ethereum alone named",
   len(C1) == 1 and "×" not in c1 and "%" not in c1.split("\n")[-1] and "إحداهما الانتباه الإعلامي" in c1 and "الإيثيريوم" in c1, c1)
st3 = {"move_on": False}
D = {"an old snapshot (2 hours)": m._move_facts(view(ts=NOW - 7200, dv=("BTC",), cal=True), REL, st3, NOW, {}),
     "⛔": m._move_facts(view(dv=("BTC",), cal=True), REL, {}, NOW, {"move": "off"}),
     "no snapshot": m._move_facts(None, REL, {}, NOW, {})}
ok("① nothing for: " + " · ".join(D) + " · the old snapshot leaves the state as it was", not any(D.values()) and st3 == {"move_on": False}, (D, st3))
V = m._move_facts(view(dv=("BTC",), cal=True), REL, {}, NOW, {"move": "view"})
ok("① 👁 the window only", len(V) == 1 and V[0]["lv"] == "view", V)

# ── ② the dashboard's own rows
db = {"dv": {"BTC": {"d": {str(int(NOW) // DAY * DAY - k * DAY): (40.0 if k else 80.0) for k in range(130)}}},
      "cal": {"ev": [{"t": int(NOW + 5 * 3600), "ti": "CPI y/y", "im": "h"}, {"t": int(NOW - 3 * DAY), "ti": "Non-Farm Employment Change", "im": "h"}]}}
rows = m._pro_rows(db, {})
dvr = next((r for r in (rows.get("rows") or []) if r.get("k") == "dv" and r.get("c") == "BTC"), {})
cr = m._cal_row(db, NOW, {}) or {}
ok(f"② the real rows: the 🏦 volatility row (k dv · c BTC · flag {dvr.get('flag')} · val {dvr.get('val')}) and the 🗞️ event row (flag {cr.get('flag')} · ti {cr.get('ti')})",
   dvr.get("flag") is True and dvr.get("val") == "80.0" and cr.get("flag") is True and cr.get("ti") == "CPI y/y", (dvr, cr))
E = m._move_facts({"ts": NOW, "pro": rows, "mac": {"rows": [cr]}}, {}, {}, NOW, {})
ok("② from the real rows ⇒ one notice (±4.2% from the volatility 80)", len(E) == 1 and "±4.2%" in E[0]["ln"] and "التضخم" in E[0]["ln"], E)

# ── ③ delivery
ok("③ ⚙️ its own type in the market group (📲 by default) · a plain name", m.AN_TY.get("move", ("",))[2:] == ("mkt", "now")
   and not re.search(r"[A-Za-z]", m.AN_TY["move"][1]), m.AN_TY.get("move"))
m.pro_view = lambda: view(ts=NOW, dv=("BTC",), cal=True)
m.PRO["rel"] = REL
m._sg_universe = lambda: []
m._sg_cidx = lambda cdb=None: {"c": {}, "c4": {}, "c1": {}}
m.sg_coins = lambda cfg=None: []
os.environ["HOLY_SIG_THREAD"] = "1"
os.makedirs(m.SG_DIR, exist_ok=True)
json.dump({"c": {}, "c4": {}, "c1": {}}, open(m.SG_CFILE, "w"))
SENT = []
m._sg_tg = lambda text, cfg: SENT.append(text) or True
m.sg_tick(now=NOW, send=True)
n1 = len(SENT)
m.sg_tick(now=NOW + 600, send=True)
lg = [x for x in (m._sg_st().get("log") or []) if x.get("ty") == "move"]
ok(f"③ the tick sends it once as a market card («{(SENT or [''])[0][:50]}…») and logs it ({len(lg)}) · no order",
   n1 == 1 and len(SENT) == 1 and SENT[0].startswith("🌋") and len(lg) == 1 and lg[0]["st"] == "sent" and not ORD, (SENT, lg))
G = m._GUIDE.get("move") or {}
ok("③ the guide: how it notifies (two different signs · one for the two volatilities · not within 20 hours) · the meeting's measured numbers "
   "(×1.56 · 38% vs 21% · halves · the week calmer) · the media meeting not measured · the volatility's hindsight number corrected",
   "إشعار 🌋" in G.get("read", "") and "علامة واحدة" in G["read"] and "20 ساعة" in G["read"] and "لم يُقس بعد" in G.get("limit", "")
   and "×1.56" in G.get("meas", "") and "×1.43" in G["meas"] and "×0.81" in G["meas"] and "1.29" not in str(m._GUIDE)
   and "بأثر رجعي" in m._GUIDE["dv"]["meas"] and "×1.15" in m._GUIDE["dv"]["meas"] and not m.guide_audit(), G)
MV = m._pro_move({"rows": [{"k": "dv", "c": "BTC", "flag": True}]}, {"rows": [{"k": "vix", "flag": True, "name": "VIX"}]}, {})
MV1 = m._pro_move({"rows": [{"k": "dv", "c": "BTC", "flag": True}]}, {"rows": []}, {})
ok("③ the 🌋 row: two signs ⇒ the meeting's measured ×1.56 in its line · one sign ⇒ not", "×1.56" in MV["sub"] and "×1.56" not in MV1["sub"],
   (MV["sub"], MV1["sub"]))

shutil.rmtree(R, ignore_errors=True)
print(f"{'✅' if all(res) else '❌'} t_move: {sum(res)}/{len(res)} (the next-move notice)")
sys.exit(0 if all(res) else 1)
