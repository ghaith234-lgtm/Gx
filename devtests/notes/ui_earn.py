# 🏦🅿️💰⏰ v3.36.82 in a real browser (ui_earn.js): the 🏦 Earn button beside 💰 محفظتي · the one Earn card (today · yesterday · month ·
#   every coin of every wallet · the green crumbs and 🧹 · the notices settings) · the auto-park section (on/off · the band · the floor ·
#   a wrong band refused · each coin with the bots' need) · 💰 محفظتي: the whole wallet in one figure with its parts · ⚙️ has the Earn row ·
#   «⏰ ذكّرني» in the note editor · a phone width · no page error. A closed folder: no network, fake keys, OKX answers stubbed, no order.
#   🏦 v3.36.84 `--tiles` (ui_earn_tiles.js): three wallets — two on OKX (their tiles show their keys' first digits) and one on a test
#   exchange that cannot read Earn · a tile per wallet ⇒ its own page (its coins · its day profit · its park rows · 🧹 for it alone) · back
#   python3 devtests/notes/ui_earn.py [Holy_Dashboard.pyw] [-q] [--shots DIR] [--tiles]        (run with `unset TMPDIR`)
import os; os.environ.setdefault("HOLY_LANG", "ar")    # 🌐 v3.38.0: these checks read the Arabic page (English: devtests/ui_i18n.py)
import json, os, shutil, socket, subprocess, sys, tempfile, time
H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
SHOTS = sys.argv[sys.argv.index("--shots") + 1] if "--shots" in sys.argv else ""
DASH = os.path.abspath(next((a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("-") and sys.argv[i - 1] != "--shots"),
                            os.path.join(H, "..", "..", "Holy_Dashboard.pyw")))
LAUNCH = r'''
import os, sys, json, time, urllib.request, importlib.machinery, importlib.util
import requests
R, PORT = os.path.abspath(sys.argv[1]), int(sys.argv[2])
def _no_net(*a, **k):
    raise OSError("devtests: no network")
requests.get = requests.post = requests.request = _no_net
requests.Session.request = lambda self, *a, **k: _no_net()
urllib.request.urlopen = _no_net
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_earn_ui", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_earn_ui", ld))
sys.argv = ["x"]
ld.exec_module(m)
TILES = os.environ.get("EARN_TILES") == "1"
if TILES:                                          # 🏦 v3.36.84: منصة تجريبية لا تقرأ Earn (للخانة «غير متاحة»)
    class _TX(m.ExchangeAdapter):
        id, name, short, site = "testex", "تست إكس", "TX", "example.invalid"
        features = {"trade": True, "passphrase": False}
    m.ex_register(_TX())
RATES = {"XRP": "0.031", "USDT": "0.045"}
m._okx_pub = lambda p: ({"code": "0", "data": [{"ccy": "x", "lendingRate": RATES[p.split("ccy=")[1].split("&")[0]], "rate": "0.2"}]}
                        if "lending-rate-history" in p and p.split("ccy=")[1].split("&")[0] in RATES else
                        {"code": "0", "data": [{"minSz": "1", "lotSz": "0.000001", "tickSz": "0.0001"}]} if "instruments" in p else None)
m._okx_post = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("devtests: no orders"))
m.tg_send = lambda *a, **k: True
PXS = {"XRP-USDT": 2.0, "SOL-USDT": 150.0, "DOT-USDT": 4.0}
m._acc_price = lambda s: PXS.get(s, 0)
ANS = {"/api/v5/account/balance": {"code": "0", "data": [{"totalEq": "700", "details": [
           {"ccy": "USDT", "availBal": "500", "cashBal": "500", "eq": "500", "eqUsd": "500"},
           {"ccy": "XRP", "availBal": "100", "cashBal": "100", "eq": "100", "eqUsd": "200"}]}]},
       "/api/v5/finance/savings/balance": {"code": "0", "data": [{"ccy": "XRP", "amt": "1000", "earnings": "12.5", "rate": "0.01"},
                                                                 {"ccy": "USDT", "amt": "300", "earnings": "1.5", "rate": "0.01"}]},
       "/api/v5/finance/staking-defi/orders-active": {"code": "0", "data": [{"ccy": "SOL", "apy": "0.068", "investData": [{"ccy": "SOL", "amt": "3"}],
                                                                             "earningData": [{"ccy": "SOL", "earnings": "0.01"}]}]},
       "/api/v5/asset/balances": {"code": "0", "data": [{"ccy": "DOT", "bal": "30"}]}}
m._okx_get = lambda path, *a, **k: json.loads(json.dumps(ANS.get(path.split("?")[0], {"code": "0", "data": []})))
m.balances_once()
m.WEARN_FORCE["v"] = True
m.balances_once()
B = m._eb_load()
d = m._earn_day()
B["days"] = {d: {"usd": 0.42, "c": {"XRP": 0.21}}, m._earn_day(time.time() - 86400): {"usd": 1.25, "c": {"XRP": 0.6, "USDT": 0.05}}}
B["days"][d]["wc"] = {"W1": {"XRP": 0.21}}                  # 🏦 v3.36.85: لكل محفظة ولكل عملة (⇐ الخريطة · تداول العملات)
B["days"][m._earn_day(time.time() - 86400)]["wc"] = {"W1": {"XRP": 0.6, "USDT": 0.05}}
if TILES:
    B["days"][d]["w"] = {"W1": 0.3, "W2": 0.12}
    B["days"][m._earn_day(time.time() - 86400)]["w"] = {"W1": 1.0, "W2": 0.25}
m._eb_save()
print("dashboard up", flush=True)
m.ThreadingHTTPServer(("127.0.0.1", PORT), m.Handler).serve_forever()
'''


def port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


R = tempfile.mkdtemp(prefix="ui_earn_")
env = {k: v for k, v in os.environ.items() if k != "TMPDIR"}
d, rc = None, 1
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    TL = "--tiles" in sys.argv
    W = [{"name": "W1", "api": "FAKE-KEY", "sec": "FAKE-SECRET", "pass": "FAKE-PASS"}]
    if TL:
        env["EARN_TILES"] = "1"
        W += [{"name": "W2", "api": "FAKE2-KEY", "sec": "FAKE-SECRET2", "pass": "FAKE-PASS2"},
              {"name": "W3", "api": "TX-KEY", "sec": "TX-SECRET", "pass": "", "exchange": "testex"}]
    json.dump({"wallets": W}, open(os.path.join(R, "monitor_config.json"), "w"))
    # 🏦 v3.36.85: بوتان على W1 يتقاسمان الدولار (شبكة XRP + دوري شرائي) ⇒ حصة كل بوت في صفوف الركن
    K = {"api_key": "FAKE-KEY", "secret_key": "FAKE-SECRET", "passphrase": "FAKE-PASS"}
    for nm, c, st, sn in (("bot_grid", dict(K, symbol="XRP-USDT", bot_type="grid", usd_value=10, grid_percentage=0.01), {"current_price": 2.0}, "grid_state_XRP-USDT.json"),
                          ("bot_rec", dict(K, symbol="SOL-USDT", bot_type="rec_buy", amount=20, every=1, unit="d"), {"current_price": 150.0}, "rec_state_SOL-USDT.json")):
        os.makedirs(os.path.join(R, nm), exist_ok=True)
        json.dump(c, open(os.path.join(R, nm, f"config_{c['symbol']}.json"), "w"))
        json.dump(st, open(os.path.join(R, nm, sn), "w"))
    open(os.path.join(R, "_l.py"), "w").write(LAUNCH)
    P1 = port()
    d = subprocess.Popen([sys.executable, os.path.join(R, "_l.py"), R, str(P1)], stdout=subprocess.PIPE, text=True, env=env)
    t0 = time.time()
    while time.time() - t0 < 60:
        try:
            socket.create_connection(("127.0.0.1", P1), timeout=1).close()
            break
        except OSError:
            time.sleep(0.3)
    r = subprocess.run(["node", os.path.join(H, "ui_earn_tiles.js" if TL else "ui_earn.js"), f"http://127.0.0.1:{P1}/", R, SHOTS or "-"] + (["-q"] if Q else []),
                       capture_output=True, text=True, timeout=600, env=env)
    print(r.stdout.strip())
    if r.returncode and r.stderr.strip():
        print(r.stderr.strip()[-1500:])
    rc = r.returncode
finally:
    if d:
        d.terminate()
    shutil.rmtree(R, ignore_errors=True)
sys.exit(rc)
