# ↕️ v3.36.99 — the extension window in the browser (the owner 05-12). Every card kind (devtests/seed_cards.py) in a closed folder
#   (fake keys · no network · nothing launched — only the dashboard writes the bot's config):
#   · XRP ♾️ (min 1.8): ⚙ details ⇒ «↕️ التمديد» ⇒ its window (rule 14: <h2> first) · the free dollars of the wallet · −10 levels ⇒
#     the preview counts the new levels and their dollars · a higher min ⇒ the apply button off · 1.7 ⇒ applied (config 1.7)
#   · ADA 🎚️ (0.6 ↔ 0.9): both bounds · the free ADA for the new sell levels · 0.55 ↔ 1.0 ⇒ applied (min follows the lower bound)
#   · SOL ➕: the button too · «بلا حد» in the preview · 🪜 SUI: no button (later) · the server refuses it too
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
        return {"code": "0", "data": [{"details": [{"ccy": "USDT", "availBal": "137.5"}, {"ccy": "ADA", "availBal": "50"}]}]}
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
    open(os.path.join(R, "_ui_launch.py"), "w").write(LAUNCH)
    d = subprocess.Popen([sys.executable, os.path.join(R, "_ui_launch.py"), R, str(P1)], stdout=subprocess.PIPE, text=True, env=env)
    assert "dashboard up" in d.stdout.readline()
    rr = subprocess.run(["node", os.path.join(H, "ui_extend.js"), f"http://127.0.0.1:{P1}/", rel["XRP-USDT"], rel["ADA-USDT"], rel["SOL-USDT"],
                         rel["SUI-USDT"]] + (["-q"] if Q else []), capture_output=True, text=True, timeout=900, cwd="/tmp", env=env)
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
    ok("SOL ➕ untouched (the preview only) · SUI 🪜 untouched", float(cs.get("min_price")) == 150.0 and float(cu.get("min_price")) == 3.0, (cs.get("min_price"), cu.get("min_price")))
finally:
    if d:
        d.kill()
    shutil.rmtree(R, ignore_errors=True)
print(f"✅ ui_extend: {sum(res)}/{len(res)}" if res and all(res) else f"❌ ui_extend: {sum(res)}/{len(res)}")
sys.exit(0 if res and all(res) else 1)
