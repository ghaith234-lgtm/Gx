# 🧪 v3.37.0 — an old engine in a bot's folder is said on its card, with a button, and in one notification. The owner (05-12), after a
#   «شبكة عملتين» extension request stayed «⏳ ينتظر» because the bot's folder still had the engine from before the feature:
#   «يقولي على الكرت وياتيني إشعار». A closed folder (no network · nothing launched · no orders), the dashboard's own functions:
#   ① _ext_wait: a request id in the config that the state has not marked done ⇒ waiting (its levels) · done ⇒ None · none ⇒ None
#   ② «🧬 تحديث محرك البوت» (action eng_up) on one bot: the old file ⇒ the new engine written · the old one kept as main_backup.py ·
#      a running bot stopped then started again · a stopped one stays stopped · up to date ⇒ «على آخر إصدار» and nothing written ·
#      the other bots untouched · a demo bot: written, no notification
#   ③ the extension on an old engine: refused with the way out, nothing written to the config · a waiting request on an old engine
#      ⇒ the refusal names the button · the window's info says eng_old
#   ④ the notification (eng_notice_tick): a waiting request on an old engine ⇒ one ↕️ notice for that request · other old bots ⇒ one
#      grouped 🧬 notice · the same tick again ⇒ nothing · a new request id ⇒ its own notice again · a new engine version ⇒ one more
#      grouped notice · a demo bot never · the first minutes after boot wait · up to date ⇒ nothing
#   ⑤ «🧬 تحديث المحركات» for all still works through the same writer
#   python3 devtests/t_eng_old.py [Holy_Dashboard.pyw] [-q]
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time, urllib.request

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1200]}"), flush=True)


def _no_net(*a, **k):
    raise OSError("devtests: no network")


import requests
requests.get = requests.post = requests.request = _no_net
requests.Session.request = lambda self, *a, **k: _no_net()
urllib.request.urlopen = _no_net
R = tempfile.mkdtemp(prefix="t_eo_")
json.dump({"port": 8099}, open(os.path.join(R, "dashboard_config.json"), "w"))
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_eo", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_eo", ld)); a0 = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = a0
m.ROOT = R
SENT = []
m.app_feed_push = lambda text, *a, **k: SENT.append(str(text))      # every notification passes here first (then Telegram)
ALIVE, CALLS = set(), []
m.is_alive = lambda d, sp: ((True, "x") if d in ALIVE else (False, ""))
m.stop_bot = lambda b, **k: (CALLS.append(("stop", b["symbol"])), ALIVE.discard(b["dir"]))
m.launch = lambda b: (CALLS.append(("launch", b["symbol"])), ALIVE.add(b["dir"]), (True, "test"))[-1]
m._okx_get = lambda *a, **k: None
m._okx_post = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("devtests: no orders"))
m._BOOT["quiet"] = 0
OLD = "# an engine from before the extension feature\nprint('old')\n"
G, R0 = 0.0125, 76.0


def mk(folder, sym, bt, demo=False, eng=OLD, extra=None, state=None):
    d = os.path.join(R, folder)
    os.makedirs(d, exist_ok=True)
    cfg = {"symbol": sym, "bot_type": bt, "auto_restart": True, "is_demo": demo, "grid_percentage": 0.006, "usd_value": 10,
           "api_key": "" if demo else "k-eo", "secret_key": "" if demo else "s-eo", "passphrase": "" if demo else "p-eo"}
    cfg.update(extra or {})
    json.dump(cfg, open(os.path.join(d, f"config_{sym}.json"), "w"))
    b = {"dir": d, "symbol": sym, "cfg": cfg, "cfg_path": os.path.join(d, f"config_{sym}.json")}
    sp, hp, _ = m.paths_of(b)
    json.dump(state or {"status": "running"}, open(sp, "w"))
    json.dump([], open(hp, "w"))
    if eng is not None:
        open(os.path.join(d, m.engine_for(cfg)[1]), "w", encoding="utf-8").write(eng)
    return b


def pair_state(done=None):
    sl = {str(j): {"j": j, "bp": R0 * (1 + G) ** j, "side": "buy" if j < 0 else "sell"} for j in range(-2, 2)}
    st = {"status": "running", "ratio": R0, "pair": {"g": G, "mv": 5.0, "dn": 2, "up": 2, "r0": R0}, "slots": sl}
    if done:
        st["ext_done"] = done
    return st


def bot(folder):
    return m.bot_dirs()[os.path.join(R, folder)]


def rel(folder):
    return folder


def eng_file(folder):
    b = bot(folder)
    return open(os.path.join(b["dir"], m.engine_for(b["cfg"])[1]), encoding="utf-8").read()


PAIR, PAIR2, GRID, DCA, DEMO, NEW = "pair_sol_xrp", "pair_sui_xrp", "grid_ada", "dca_dot", "demo_xlm", "grid_new"
mk(PAIR, "SOL-XRP", "grid_pair", extra={"ext_req": {"id": "111", "dn": 3, "up": 1, "ts": time.time() - 90}, "down_levels": 5, "up_levels": 3},
   state=pair_state())
mk(PAIR2, "SUI-XRP", "grid_pair", state=pair_state())
mk(GRID, "ADA-USDT", "grid")
mk(DCA, "DOT-USDT", "dca")
mk(DEMO, "XLM-USDT", "grid", demo=True)
mk(NEW, "LINK-USDT", "grid", eng=m.engine_for({"bot_type": "grid"})[0])

# ① _ext_wait
b = bot(PAIR)
w = m._ext_wait(b, m.load_json(m.paths_of(b)[0]))
ok(f"① a request in the config not done in the state ⇒ waiting {w}", w and w["id"] == "111" and w["dn"] == 3 and w["up"] == 1 and 80 < w["age"] < 200, w)
ok("… marked done ⇒ None · no request ⇒ None",
   m._ext_wait(b, {"ext_done": "111"}) is None and m._ext_wait(bot(PAIR2), {}) is None and m._ext_wait({"cfg": {"ext_req": {"id": ""}}}, {}) is None)
snap = m._pair_snapshot(b, m.load_json(m.paths_of(b)[0]))
ok("… the card data (pair.ext_wait) carries it", (snap or {}).get("ext_wait", {}).get("id") == "111", snap and snap.get("ext_wait"))
ok("… every old engine is seen (eng_old) · the one already new is not",
   all(m._eng_old(bot(f)) for f in (PAIR, PAIR2, GRID, DCA, DEMO)) and not m._eng_old(bot(NEW)))

# ④ the notification — before any button (the bots are old)
SENT.clear()
m._BOOT["quiet"] = time.time() + 600
r0 = m.eng_notice_tick()
ok("④ the first minutes after boot: the tick waits (nothing sent)", r0 is None and not SENT, (r0, SENT))
m._BOOT["quiet"] = 0
r1 = m.eng_notice_tick(force=True)
ext_n = [t for t in SENT if "طلب تمديد ينتظر" in t]
old_n = [t for t in SENT if "محرك قديم" in t]
ok(f"④ a waiting request on an old engine ⇒ one ↕️ notice for it ({r1})", len(ext_n) == 1 and "SOL/XRP" in ext_n[0] and "3 مستوى تحت" in ext_n[0]
   and "1 مستوى فوق" in ext_n[0] and "تحديث محرك البوت" in ext_n[0], SENT)
ok("… the other old bots ⇒ one grouped 🧬 notice (SUI-XRP · ADA · DOT) · the demo and the up-to-date one are not named · SOL-XRP not twice",
   len(old_n) == 1 and all(s in old_n[0] for s in ("SUI-XRP", "ADA-USDT", "DOT-USDT")) and "3 بوتات" in old_n[0]
   and "XLM" not in old_n[0] and "LINK" not in old_n[0] and "SOL-XRP" not in old_n[0] and len(SENT) == 2, SENT)
SENT.clear()
ok("… the same tick again ⇒ nothing", m.eng_notice_tick(force=True) == {"ext": [], "old": []} and not SENT, SENT)
ok("… not more often than once a minute without force", m.eng_notice_tick() is None)
c = json.load(open(bot(PAIR)["cfg_path"]))
c["ext_req"] = {"id": "222", "dn": 2, "up": 0, "ts": time.time()}
json.dump(c, open(bot(PAIR)["cfg_path"], "w"))
m.eng_notice_tick(force=True)
ok("… a new request id ⇒ its own notice again (only that)", len(SENT) == 1 and "طلب تمديد ينتظر" in SENT[0] and "2 مستوى تحت" in SENT[0]
   and "فوق" not in SENT[0].split("(")[1].split(")")[0], SENT)
SENT.clear()
_ev = m.ENGINE_VERSION
m.ENGINE_VERSION = "ffff0000"
m.eng_notice_tick(force=True)
ok("… a newer engine version ⇒ one more grouped notice for the bots of that engine (ADA · the new one too)",
   len(SENT) == 1 and "ADA-USDT" in SENT[0] and "LINK-USDT" in SENT[0] and "DOT" not in SENT[0] and "بوتان" in SENT[0], SENT)
m.ENGINE_VERSION = _ev
SENT.clear()

# ③ the extension on an old engine
b = bot(PAIR)
info = m._control_do(rel(PAIR), "ext_info", {})
ok("③ the window's info says eng_old (and pending)", info.get("ok") and info.get("eng_old") is True and info.get("pending") is True, info)
r = m._control_do(rel(PAIR), "extend", {"dn": 2, "up": 0})
ok("③ a waiting request on an old engine ⇒ the refusal names «🧬 تحديث محرك البوت»", not r["ok"] and "تحديث محرك البوت" in r["msg"], r)
c = json.load(open(bot(PAIR2)["cfg_path"]))
r = m._control_do(rel(PAIR2), "extend", {"dn": 2, "up": 0})
c2 = json.load(open(bot(PAIR2)["cfg_path"]))
ok("③ no request yet, old engine ⇒ refused before any request is written (no request left waiting)",
   not r["ok"] and r.get("eng_old") and "أولاً" in r["msg"] and c2 == c and "ext_req" not in c2, (r, c2))

# ② the button on one bot
ALIVE.add(bot(PAIR)["dir"])
CALLS.clear(); SENT.clear()
r = m._control_do(rel(PAIR), "eng_up", None)
b = bot(PAIR)
ok(f"② running SOL-XRP: «{r['msg']}»", r["ok"] and "تحدّث محرك SOL-XRP" in r["msg"] and "أُعيد تشغيله" in r["msg"] and "التمديد" in r["msg"], r)
ok("… the new engine written · the old one kept as main_backup.py",
   eng_file(PAIR) == m.GRIDX_SRC and open(os.path.join(b["dir"], "main_backup.py"), encoding="utf-8").read() == OLD and not m._eng_old(b))
ok("… stopped then started again (one each) · the other bots untouched", CALLS == [("stop", "SOL-XRP"), ("launch", "SOL-XRP")]
   and eng_file(PAIR2) == OLD and eng_file(GRID) == OLD, CALLS)
ok("… one notification «🧬 تحديث المحرك»", len(SENT) == 1 and "تحديث المحرك" in SENT[0] and "SOL-XRP" in SENT[0], SENT)
CALLS.clear(); SENT.clear()
r = m._control_do(rel(PAIR), "eng_up", None)
ok(f"② again ⇒ «{r['msg']}» · nothing written, nothing restarted", r["ok"] and "على آخر إصدار" in r["msg"] and not CALLS and not SENT
   and open(os.path.join(b["dir"], "main_backup.py"), encoding="utf-8").read() == OLD, (r, CALLS))
r = m._control_do(rel(GRID), "eng_up", None)
ok(f"② a stopped grid: «{r['msg']}» · not started", r["ok"] and "متوقف" in r["msg"] and not CALLS and eng_file(GRID) == m.ENGINE_SRC, (r, CALLS))
r = m._control_do(rel(DCA), "eng_up", None)
ok("② a DCA: its own engine file (dca.py) is written", r["ok"] and eng_file(DCA) == m.DCA_SRC, r)
SENT.clear()
r = m._control_do(rel(DEMO), "eng_up", None)
ok("② a demo bot: written, no notification", r["ok"] and eng_file(DEMO) == m.ENGINE_SRC and not SENT, (r, SENT))
r = m._control_do("../elsewhere", "eng_up", None)
ok("② a folder outside the bots ⇒ refused", not r["ok"], r)
st = m.load_json(m.paths_of(bot(PAIR))[0])
info = m._control_do(rel(PAIR), "ext_info", {})
ok("… after the update the window no longer says eng_old (the request is the engine's to apply)", info.get("eng_old") is False and info.get("pending") is True, info)
SENT.clear()
ok("④ after the updates: nothing more to say (the remaining old one was already said)", m.eng_notice_tick(force=True) == {"ext": [], "old": []} and not SENT, SENT)

# ⑤ the all-bots button still works through the same writer
SENT.clear(); CALLS.clear()
ALIVE.add(bot(PAIR2)["dir"])
r = m.upgrade_engines()
ok(f"⑤ «🧬 تحديث المحركات»: «{r['msg']}» — SUI-XRP written and restarted", r["ok"] and eng_file(PAIR2) == m.GRIDX_SRC
   and ("stop", "SUI-XRP") in CALLS and ("launch", "SUI-XRP") in CALLS and all(not m._eng_old(x) for x in m.bot_dirs().values()), (r, CALLS))
r = m.upgrade_engines()
ok("⑤ … again ⇒ «كل البوتات أصلاً على آخر محرك»", r["ok"] and "على آخر محرك" in r["msg"], r)

# ⑥ the source: the notifier calls the tick · the card helper is on every card that has no chip
src = open(DASH, encoding="utf-8").read()
seg = src.split("def notifier_loop():", 1)[1].split("\ndef ", 1)[0]
ok("⑥ the notifier loop calls eng_notice_tick", "eng_notice_tick" in seg)
for fn in ("updRecCard", "updVaCard", "updDcaCard", "updPairCard"):
    body = src.split(f"function {fn}(el,b){{", 1)[1][:400]
    ok(f"⑥ {fn} sets the engine line", "engWarnSet(R.eng,b)" in body)
ok("⑥ the four card builders carry the line (data-k=eng)", src.count('<div class="dnwarn" data-k="eng" style="display:none;margin:8px 0 0"></div>') == 4)
os.chdir(H)
shutil.rmtree(R, ignore_errors=True)
print(f"✅ t_eng_old: {sum(res)}/{len(res)}" if res and all(res) else f"❌ t_eng_old: {sum(res)}/{len(res)}")
sys.exit(0 if res and all(res) else 1)
