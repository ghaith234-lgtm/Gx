# ↕️ v3.36.99 — the extension window in the browser (the owner 05-12). Every card kind (devtests/seed_cards.py) in a closed folder
#   (fake keys · no network · nothing launched — only the dashboard writes the bot's config):
#   · XRP ♾️ (min 1.8): ⚙ details ⇒ «↕️ التمديد» ⇒ its window (rule 14: <h2> first) · the free dollars of the wallet · −10 levels ⇒
#     the preview counts the new levels and their dollars · a higher min ⇒ the apply button off · 1.7 ⇒ applied (config 1.7)
#   · ADA 🎚️ (0.6 ↔ 0.9): both bounds · the free ADA for the new sell levels · 0.55 ↔ 1.0 ⇒ applied (min follows the lower bound)
#   · SOL ➕: the button too · «بلا حد» in the preview
#   · 🪜 SUI (v3.37.5: born · 30 groups under · 0 over · 2 sells outside an order): the button · its window (levels · the free SUI after
#     its own coins) · +5 under ⇒ the preview · +20 over ⇒ «يكفي k» · apply off · k over ⇒ applied (the request for the engine) · reopened ⇒
#     «waits for the bot» · the phone: the window fits
#   · SOL-XRP 🔀: levels below and above · the free XRP/SOL after the bots' needs · too many ⇒ the most that fits, apply off · 2 below +
#     1 above ⇒ the request for the engine · reopened ⇒ «waits for the bot»
#   · 🧬 v3.37.0 (the owner 05-12: «يقولي على الكرت وياتيني إشعار»): SUI-XRP 🔀 with an engine from before the extension and a request
#     waiting ⇒ a red line on its card with «🧬 تحديث محرك البوت» · its extension window says why (no inputs) and has the button · the
#     button ⇒ a confirm (<h2>) ⇒ the new engine written (the old kept) ⇒ the line says «stopped: applies it when started» · XRP ♾️ with
#     an old engine ⇒ its «🧬 محرك قديم — حدّثه» chip opens the same confirm
#   · the phone: the window fits · no page error
#   python3 devtests/ui_extend.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import os; os.environ.setdefault("HOLY_LANG", "ar")    # 🌐 v3.38.0: these checks read the Arabic page (English: devtests/ui_i18n.py)
import json, os, re, shutil, socket, subprocess, sys, tempfile

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
sys.path.insert(0, H)
if len(sys.argv) < 2:
    sys.argv.append(DASH)
import seed_cards                                             # noqa: E402

res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1200]}"), flush=True)


def port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


LAUNCH = open(os.path.join(H, "ui_dca_plus.py"), encoding="utf-8").read().split("LAUNCH = r'''", 1)[1].split("'''", 1)[0]
BAL = '''
def _get(path, *a, **k):                                         # the wallet's balance (fake · no network): 137.5 USDT · 50 ADA free
    if "account/balance" in path:
        return {"code": "0", "data": [{"details": [{"ccy": "USDT", "availBal": "137.5"}, {"ccy": "ADA", "availBal": "50"},
                                                   {"ccy": "XRP", "availBal": "100"}, {"ccy": "SOL", "availBal": "1"},
                                                   {"ccy": "SUI", "availBal": "20"}]}]}
    return None
m._okx_get = _get
print("dashboard up", flush=True)'''
assert LAUNCH.count('print("dashboard up", flush=True)') == 1
LAUNCH = LAUNCH.replace('print("dashboard up", flush=True)', BAL.strip("\n"))
R = tempfile.mkdtemp(prefix="ui_ext_")
P1 = port()
env = {k: v for k, v in os.environ.items() if k != "TMPDIR"}
d = None
try:
    made = seed_cards.seed(R, DASH)
    rel = {s: os.path.relpath(made[s], R) for s in ("XRP-USDT", "ADA-USDT", "SOL-USDT", "SUI-USDT")}
    # 🪜 SUI born (the engine's layout: P0 3.6 · G 0.6% · d 0.2% · first 0.3% · 3 parts · 25$ · floor 3 ⇒ 30 groups under · 0 over) · the
    #   top group's first 2 parts bought ⇒ 2 sells outside an order (their coins are the bot's own — not free for the extension)
    scp = os.path.join(made["SUI-USDT"], "config_SUI-USDT.json")
    sc = json.load(open(scp, encoding="utf-8"))
    fee = float(sc.get("fee_rate") or 0)
    ssp = os.path.join(made["SUI-USDT"], "grid_state_SUI-USDT.json")
    sst = json.load(open(ssp, encoding="utf-8"))
    sig = lambda x: float("%.12g" % x)
    fl6 = lambda x: int(x * 1e6 + 1e-6) / 1e6
    slots, own = {}, 0.0
    for j in range(-30, 0):
        bp = sig(3.6 * 1.006 ** j)
        for k in (1, 2, 3):
            q = fl6(25 / 3 / bp)
            sell = j == -1 and k < 3
            sq = fl6(q * (1 - fee)) if sell else 0.0
            own += sq
            slots[f"{j}:{k}"] = {"j": j, "k": k, "bp": bp, "sp": sig(bp * (1.003 + (k - 1) * 0.002)), "q": q, "sq": sq, "side": "sell" if sell else "buy",
                                 "cost": round(q * bp, 8) if sell else 0.0, "acc": 0.0, "accv": 0.0, "accf": 0.0, "spent": 0.0, "dq": 0.0, "dc": 0.0,
                                 "cyc": 0, "n": 0, "o": None}
    sst.update(step={"P0": 3.6, "G": 0.006, "d": 0.002, "d1": 0.003, "N": 3, "Q": 25.0, "floor": 3.0, "up": 0, "f": fee, "t": 0.001}, slots=slots)
    json.dump(sst, open(ssp, "w", encoding="utf-8"))
    # 🔀 a «شبكة عملتين» SOL-XRP bot (its config + the state its engine writes): 3 below · 2 above · 20 XRP each · ratio 74
    pd = os.path.join(R, "pair_sol_ext")
    os.makedirs(pd)
    pcfg = {"api_key": "devtests-k", "secret_key": "devtests-s", "passphrase": "devtests-p", "symbol": "SOL-XRP", "bot_type": "grid_pair",
            "bridge": "USDT", "main_value": 20.0, "grid_percentage": 0.02, "down_levels": 3, "up_levels": 2, "profit_to": "main",
            "forced_base_ratio": 75.0, "fee_rate": 0.001, "is_demo": False, "wallet": "main"}
    json.dump(pcfg, open(os.path.join(pd, "config_SOL-XRP.json"), "w"))
    slots = {str(j): {"j": j, "bp": 75 * 1.02 ** j, "sp": 75 * 1.02 ** (j + 1), "side": "buy" if j < 0 else "sell",
                      "q": 0.0 if j < 0 else 20 / (75 * 1.02 ** j), "c": 0.0 if j < 0 else 20.0, "dq": 0.0} for j in range(-3, 2)}
    ob = sum(x["q"] for x in slots.values())
    json.dump({"pair": {"other": "SOL", "main": "XRP", "bridge": "USDT", "r0": 75.0, "g": 0.02, "mv": 20.0, "dn": 3, "up": 2, "fee": 0.001,
                        "cap": 0.002, "capb": 0.0005, "pt": "main", "born": 1.0}, "slots": slots, "total_profit": 0.0, "main_book": 60.0,
               "main_start": 60.0, "other_start": ob, "other_book": ob, "usd_dust": 0.0, "usd_booked": 0.0, "ratio": 74.0, "px_main": 2.0,
               "px_other": 148.0, "current_price": 148.0, "n_buy": 3, "n_sell": 2, "op": None},
              open(os.path.join(pd, "grid_state_SOL-XRP.json"), "w"))
    rel["SOL-XRP"] = os.path.relpath(pd, R)
    # 🧬 SUI-XRP: the same kind, its folder still has an engine from before the extension feature, and a request waits for it
    od = os.path.join(R, "pair_sui_old")
    os.makedirs(od)
    OLD = "# an engine from before the extension feature\n"
    json.dump({**pcfg, "symbol": "SUI-XRP", "down_levels": 5, "up_levels": 3, "ext_req": {"id": "77", "dn": 2, "up": 1, "ts": 1.0},
               "api_key": "devtests-k2", "secret_key": "devtests-s2", "passphrase": "devtests-p2"},     # another wallet (its needs are not SOL-XRP's)
              open(os.path.join(od, "config_SUI-XRP.json"), "w"))
    st_o = json.load(open(os.path.join(pd, "grid_state_SOL-XRP.json")))
    st_o["pair"]["other"] = "SUI"
    json.dump(st_o, open(os.path.join(od, "grid_state_SUI-XRP.json"), "w"))
    open(os.path.join(od, "main.py"), "w").write(OLD)
    open(os.path.join(made["XRP-USDT"], "main.py"), "w").write(OLD)     # XRP ♾️: an old engine too (the classic card's chip)
    rel["SUI-XRP"] = os.path.relpath(od, R)
    open(os.path.join(R, "_ui_launch.py"), "w").write(LAUNCH)
    d = subprocess.Popen([sys.executable, os.path.join(R, "_ui_launch.py"), R, str(P1)], stdout=subprocess.PIPE, text=True, env=env)
    assert "dashboard up" in d.stdout.readline()
    rr = subprocess.run(["node", os.path.join(H, "ui_extend.js"), f"http://127.0.0.1:{P1}/", rel["XRP-USDT"], rel["ADA-USDT"], rel["SOL-USDT"],
                         rel["SUI-USDT"], rel["SOL-XRP"], rel["SUI-XRP"], f"{own:.10f}"] + (["-q"] if Q else []), capture_output=True, text=True, timeout=900, cwd="/tmp", env=env)
    out = (rr.stdout or "").strip()
    for ln in out.splitlines():
        if ln.startswith(("✅", "❌")) and not ln.startswith(("✅ ui_extend.js", "❌ ui_extend.js")):
            if not Q or ln.startswith("❌"):
                print(ln, flush=True)
    _m = re.search(r"ui_extend\.js: (\d+)/(\d+)", out)
    if _m:
        res += [True] * int(_m.group(1)) + [False] * (int(_m.group(2)) - int(_m.group(1)))
    else:
        print(out[-1500:], rr.stderr[-1500:])
        res.append(False)

    def cfg(sym):
        return json.load(open(os.path.join(made[sym], f"config_{sym}.json"), encoding="utf-8"))
    cx, ca, cs, cu = cfg("XRP-USDT"), cfg("ADA-USDT"), cfg("SOL-USDT"), cfg("SUI-USDT")
    ok(f"XRP ♾️: the config's min = 1.7 (was 1.8) — nothing else changed", cx.get("min_price") == 1.7, cx.get("min_price"))
    ok(f"ADA 🎚️: the bounds 0.55 ↔ 1.0 (were 0.6 ↔ 0.9) · the min follows the lower bound ({ca.get('min_price')})",
       ca.get("lower_price") == 0.55 and ca.get("upper_price") == 1.0 and ca.get("min_price") == 0.55, ca)
    cp_ = json.load(open(os.path.join(pd, "config_SOL-XRP.json"), encoding="utf-8"))
    rq = cp_.get("ext_req") or {}
    ok(f"SOL-XRP 🔀: the request for the engine (2 below · 1 above · an id) · levels in the config 5 · 3 ({rq})",
       rq.get("dn") == 2 and rq.get("up") == 1 and rq.get("id") and cp_.get("down_levels") == 5 and cp_.get("up_levels") == 3, cp_)
    eo = open(os.path.join(od, "main.py"), encoding="utf-8").read()
    ok("🧬 SUI-XRP: the button wrote the new engine (the old one kept as main_backup.py) · its request untouched · XRP's chip was only opened",
       eo != OLD and "def " in eo and open(os.path.join(od, "main_backup.py"), encoding="utf-8").read() == OLD
       and json.load(open(os.path.join(od, "config_SUI-XRP.json")))["ext_req"]["id"] == "77"
       and open(os.path.join(made["XRP-USDT"], "main.py"), encoding="utf-8").read() == OLD)
    ok("SOL ➕ untouched (the preview only)", float(cs.get("min_price")) == 150.0, cs.get("min_price"))
    urq = cu.get("ext_req") or {}
    nf = 3.6 * 1.006 ** -35.5                                   # half a step under the 5th new group (j −35)
    ok(f"SUI 🪜: the request for the engine (an id · floor {urq.get('floor')} = half a step under the 5th new group · up 2) · the config min / up follow",
       urq.get("id") and abs(float(urq.get("floor") or 0) - nf) < 1e-9 and urq.get("up") == 2 and cu.get("min_price") == urq.get("floor")
       and cu.get("up_groups") == 2, cu)
finally:
    if d:
        d.kill()
    shutil.rmtree(R, ignore_errors=True)
print(f"✅ ui_extend: {sum(res)}/{len(res)}" if res and all(res) else f"❌ ui_extend: {sum(res)}/{len(res)}")
sys.exit(0 if res and all(res) else 1)
