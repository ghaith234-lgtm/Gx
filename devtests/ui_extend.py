# ↕️ v3.36.99 — the extension window in the browser (the owner 05-12). Every card kind (devtests/seed_cards.py) in a closed folder
#   (fake keys · no network · nothing launched — only the dashboard writes the bot's config):
#   · XRP ♾️ (min 1.8): ⚙ details ⇒ «↕️ التمديد» ⇒ its window (rule 14: <h2> first) · the free dollars of the wallet · −10 levels ⇒
#     the preview counts the new levels and their dollars · a higher min ⇒ the apply button off · 1.7 ⇒ applied (config 1.7)
#   · ADA 🎚️ (0.6 ↔ 0.9): both bounds · the free ADA for the new sell levels · 0.55 ↔ 1.0 ⇒ applied (min follows the lower bound)
#   · SOL ➕: the button too · «بلا حد» in the preview · 🪜 SUI: no button (later) · the server refuses it too
#   · SOL-XRP 🔀: levels below and above · the free XRP/SOL after the bots' needs · too many ⇒ the most that fits, apply off · 2 below +
#     1 above ⇒ the request for the engine · reopened ⇒ «waits for the bot»
#   · the phone: the window fits · no page error
#   python3 devtests/ui_extend.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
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
                                                   {"ccy": "XRP", "availBal": "100"}, {"ccy": "SOL", "availBal": "1"}]}]}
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
    open(os.path.join(R, "_ui_launch.py"), "w").write(LAUNCH)
    d = subprocess.Popen([sys.executable, os.path.join(R, "_ui_launch.py"), R, str(P1)], stdout=subprocess.PIPE, text=True, env=env)
    assert "dashboard up" in d.stdout.readline()
    rr = subprocess.run(["node", os.path.join(H, "ui_extend.js"), f"http://127.0.0.1:{P1}/", rel["XRP-USDT"], rel["ADA-USDT"], rel["SOL-USDT"],
                         rel["SUI-USDT"], rel["SOL-XRP"]] + (["-q"] if Q else []), capture_output=True, text=True, timeout=900, cwd="/tmp", env=env)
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
    ok("SOL ➕ untouched (the preview only) · SUI 🪜 untouched", float(cs.get("min_price")) == 150.0 and float(cu.get("min_price")) == 3.0, (cs.get("min_price"), cu.get("min_price")))
finally:
    if d:
        d.kill()
    shutil.rmtree(R, ignore_errors=True)
print(f"✅ ui_extend: {sum(res)}/{len(res)}" if res and all(res) else f"❌ ui_extend: {sum(res)}/{len(res)}")
sys.exit(0 if res and all(res) else 1)
