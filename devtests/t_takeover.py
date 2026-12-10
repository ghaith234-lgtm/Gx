# 🏷️ v3.36.94 — a NEW dashboard started while an OLDER one is running (p190). The owner (4-12): «الملف الضغط الي حملته … يعمل على
#   فيرشن 91» — he ran v3.36.93 and saw v3.36.91. Cause: at start, a busy port was compared by the ENGINE fingerprint only (engine_v);
#   the embedded engine is the same in many versions (91 = 93) ⇒ «النسخة نفسها» ⇒ a window on the old dashboard, the new one gone.
#   Reproduced here on v3.36.93 (①). Real processes (two dashboards, each from its own file), a closed folder, no network (only 127.0.0.1):
#   ① the same folder: v3.36.91 runs · the file is replaced by the new one and started ⇒ the old one leaves (die), the new one holds the
#     port and answers with its version · the heartbeat says the new version
#   ② another folder (an empty one — as when it is opened straight from inside the zip): v3.36.91 keeps running, untouched — its bots and
#     settings live in its own folder · the new one leaves and says why (the running version · «مجلد آخر» · what to do)
#   ③ the same version started twice from one folder ⇒ the running one stays (same process), the second leaves
#   ④ a NEWER one runs from the folder ⇒ never replaced by an older file (no downgrade)
#   ⑤ the choice itself (in this process, fake answerers): a password (401) · a hung port (accepts, never answers) · same folder older ⇒
#     replace · another folder ⇒ never stopped, a Windows notice (not when headless) in formal Arabic · same version elsewhere ⇒ no notice
#   python3 devtests/t_takeover.py [Holy_Dashboard.pyw] [--old=<an older Holy_Dashboard.pyw>] [-q]        (run with `unset TMPDIR`)
import os; os.environ.setdefault("HOLY_LANG", "ar")    # 🌐 v3.38.0: these checks read the Arabic page (English: devtests/ui_i18n.py)
import importlib.machinery, importlib.util, json, os, re, shutil, signal, socket, subprocess, sys, tempfile, threading, time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
OLDF = next((a[6:] for a in sys.argv[1:] if a.startswith("--old=")), "")
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1500]}"), flush=True)


GUARD = r'''
import socket
_LOCAL = ("127.0.0.1", "localhost", "::1", "0.0.0.0")
_c, _cx, _gai = socket.socket.connect, socket.socket.connect_ex, socket.getaddrinfo
def _g(self, addr):
    if getattr(socket, "AF_UNIX", None) is not None and self.family == socket.AF_UNIX:
        return
    if (addr[0] if isinstance(addr, tuple) else str(addr)) not in _LOCAL:
        raise OSError("devtests: no network")
def _conn(self, addr):
    _g(self, addr)
    return _c(self, addr)
def _connx(self, addr):
    _g(self, addr)
    return _cx(self, addr)
def _gai2(host, *a, **k):
    if host is not None and str(host) not in _LOCAL:
        raise socket.gaierror("devtests: no network")
    return _gai(host, *a, **k)
socket.socket.connect, socket.socket.connect_ex, socket.getaddrinfo = _conn, _connx, _gai2
try:
    import requests
    def _no(*a, **k):
        raise OSError("devtests: no network")
    requests.get = requests.post = requests.request = _no
    requests.Session.request = lambda self, *a, **k: _no()
except Exception:
    pass
'''
LAUNCH = GUARD + r'''
import os, sys, importlib.machinery, importlib.util
F = os.path.abspath(sys.argv[1])
os.chdir(os.path.dirname(F))
ld = importlib.machinery.SourceFileLoader("hd_take", F)
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_take", ld))
sys.argv = [F, "--headless"]
ld.exec_module(m)
m.tg_send = lambda *a, **k: True
print("LOADED", m.APP_VERSION, flush=True)
m.main()
print("MAIN-RETURNED", flush=True)
'''

T = tempfile.mkdtemp(prefix="t_take_")
L = os.path.join(T, "_launch")
os.makedirs(L)
open(os.path.join(L, "run.py"), "w", encoding="utf-8").write(LAUNCH)
SRC = open(DASH, encoding="utf-8").read()
NEW_V = re.search(r'^APP_VERSION = "([^"]+)"', SRC, re.M).group(1)
OLD_V, NEWER_V = "3.36.91", "9.9.9"


def with_version(v):
    return re.sub(r'^APP_VERSION = "[^"]+"', f'APP_VERSION = "{v}"', SRC, count=1, flags=re.M)


OLD_SRC = open(OLDF, encoding="utf-8").read() if OLDF else with_version(OLD_V)
if OLDF:
    OLD_V = re.search(r'^APP_VERSION = "([^"]+)"', OLD_SRC, re.M).group(1)
ENV = {k: v for k, v in os.environ.items() if k not in ("TMPDIR", "DISPLAY")}
PROCS = []


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def folder(name, port):
    d = os.path.join(T, name)
    os.makedirs(d, exist_ok=True)
    json.dump({"port": port}, open(os.path.join(d, "dashboard_config.json"), "w"))
    return d


def put(d, src):
    open(os.path.join(d, "Holy_Dashboard.pyw"), "w", encoding="utf-8").write(src)


def start(d, tag):
    log = os.path.join(L, tag + ".log")
    p = subprocess.Popen([sys.executable, "-u", os.path.join(L, "run.py"), os.path.join(d, "Holy_Dashboard.pyw")], stdout=open(log, "w"),
                         stderr=subprocess.STDOUT, env=ENV, start_new_session=True, cwd=d)
    p.log = log
    PROCS.append(p)
    return p


def out(p):
    try:
        return open(p.log, encoding="utf-8").read()
    except Exception:
        return ""


def wait(cond, sec=60):
    t = time.time()
    while time.time() - t < sec:
        try:
            if cond():
                return True
        except Exception:
            pass
        time.sleep(0.25)
    return False


def server_v(port):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/app/info", timeout=5) as r:
            return str(json.loads(r.read().decode("utf-8")).get("server") or "")
    except Exception as e:
        return f"? {type(e).__name__}"


def hb(d):
    try:
        return json.load(open(os.path.join(d, "Holy_Heartbeat.json"), encoding="utf-8"))
    except Exception:
        return {}


def up(p, d, port, v, sec=90):
    """the dashboard p (version v) holds the port and has written its heartbeat"""
    return wait(lambda: p.poll() is None and server_v(port) == v and hb(d).get("v") == v, sec)


def kill(p):
    try:
        os.killpg(p.pid, signal.SIGKILL)
    except Exception:
        pass
    try:
        p.wait(10)
    except Exception:
        pass


def ran(d):
    try:
        return [int(x) for x in open(os.path.join(d, "ran.txt")).read().split()]
    except Exception:
        return []


def bot_procs(d=None):
    """every process whose working folder is d (or anywhere under this test's folder) — the bots too (they may have their own session)"""
    out_, real = [], os.path.realpath(d or T)
    for pid in os.listdir("/proc"):
        if not pid.isdigit() or int(pid) == os.getpid():
            continue
        try:
            cwd = os.path.realpath(f"/proc/{pid}/cwd")
            if (cwd == real) if d else (cwd == real or cwd.startswith(real + os.sep)):
                if d is None or b"holy_" in open(f"/proc/{pid}/cmdline", "rb").read():
                    out_.append(int(pid))
        except Exception:
            pass
    return out_


def kill_all():
    for p in PROCS:
        if p.poll() is None:
            kill(p)
    for pid in bot_procs():
        try:
            os.kill(pid, signal.SIGKILL)
        except Exception:
            pass


try:
    # ① the same folder: an older version runs · its file is replaced by the new one and started
    P1 = free_port()
    A = folder("A_same", P1)
    put(A, OLD_SRC)
    BOT = os.path.join(A, "real_xrp")                             # a bot of this folder (a stand-in engine file — its own main.py runs)
    os.makedirs(BOT)
    json.dump({"symbol": "XRP-USDT", "bot_type": "grid", "api_key": "FAKE-KEY", "secret_key": "FAKE-SECRET", "passphrase": "FAKE-PASS",
               "auto_restart": True}, open(os.path.join(BOT, "config_XRP-USDT.json"), "w"))
    open(os.path.join(BOT, "main.py"), "w").write("import os, time\nopen('ran.txt', 'a').write(f'{os.getpid()}\\n')\nwhile True: time.sleep(1)\n")
    old = start(A, "1_old")
    u0 = up(old, A, P1, OLD_V)
    ok(f"① v{OLD_V} runs from its folder (port {P1}) · its heartbeat says v{OLD_V}", u0, (server_v(P1), hb(A), out(old)[-600:]))
    ok("① … and it started the folder's bot (one engine process)", wait(lambda: len(ran(BOT)) == 1 and len(bot_procs(BOT)) == 1, 60),
       (ran(BOT), bot_procs(BOT)))
    put(A, SRC)                                                   # the owner puts the new file in its place and starts it
    new = start(A, "1_new")
    took = wait(lambda: old.poll() is not None and server_v(P1) == NEW_V and new.poll() is None, 60)
    time.sleep(1.0)
    o1 = out(new)
    ok(f"① the new file (v{NEW_V}) started in the same folder ⇒ the old one leaves · the new one holds the port and answers v{NEW_V} "
       f"(answers: v{server_v(P1)} · old process {'gone' if old.poll() is not None else 'STILL RUNNING'})",
       took and "MAIN-RETURNED" not in o1, (server_v(P1), old.poll(), new.poll(), o1[-900:]))
    ok(f"① … the heartbeat now says v{NEW_V} · the new one said why («♻️ … v{OLD_V}»)",
       hb(A).get("v") == NEW_V and "♻️" in o1 and OLD_V in o1, (hb(A), o1[-600:]))
    back = wait(lambda: len(ran(BOT)) == 2 and len(bot_procs(BOT)) == 1 and bot_procs(BOT)[0] == ran(BOT)[-1], 60)
    ok(f"① … the bot runs again under v{NEW_V} by itself: started a second time ({len(ran(BOT))} starts) · still ONE engine process · "
       f"«auto_restart» kept", back and json.load(open(os.path.join(BOT, "config_XRP-USDT.json"))).get("auto_restart") is True,
       (ran(BOT), bot_procs(BOT), out(new)[-400:]))
    kill_all()

    # ② another folder (empty — as when opened straight from inside the zip): the running one is never stopped
    P2 = free_port()
    A2, B2 = folder("A_other", P2), folder("B_zip", P2)
    put(A2, OLD_SRC)
    put(B2, SRC)
    old2 = start(A2, "2_old")
    ok(f"② v{OLD_V} runs from its own folder", up(old2, A2, P2, OLD_V), out(old2)[-600:])
    hb0 = hb(A2)
    new2 = start(B2, "2_new")
    left = wait(lambda: new2.poll() is not None, 60)
    o2 = out(new2)
    ok(f"② the new file from ANOTHER folder leaves by itself · v{OLD_V} keeps running untouched (same process · answers v{server_v(P2)} · "
       f"its folder's heartbeat still v{hb(A2).get('v')})",
       left and old2.poll() is None and server_v(P2) == OLD_V and hb(A2).get("v") == OLD_V and hb(A2).get("pid") == hb0.get("pid"),
       (left, old2.poll(), server_v(P2), hb(A2), o2[-900:]))
    ok(f"② … and it says why: the running version (v{OLD_V}) · «مجلد آخر» · put the new file in that folder",
       OLD_V in o2 and "مجلد آخر" in o2 and "مكان الملف القديم" in o2 and "♻️" not in o2, o2[-900:])
    ok("② … the empty folder got no heartbeat (it never ran as the dashboard there)", not hb(B2), hb(B2))
    kill_all()

    # ③ the same version twice from one folder
    P3 = free_port()
    A3 = folder("A_twice", P3)
    put(A3, SRC)
    s1 = start(A3, "3_first")
    ok(f"③ v{NEW_V} runs", up(s1, A3, P3, NEW_V), out(s1)[-600:])
    pid1 = hb(A3).get("pid")
    s2 = start(A3, "3_second")
    left3 = wait(lambda: s2.poll() is not None, 60)
    ok(f"③ started again from the same folder ⇒ the running one stays (pid {pid1}) · the second leaves («⚡»)",
       left3 and s1.poll() is None and server_v(P3) == NEW_V and wait(lambda: hb(A3).get("pid") == pid1, 5) and "⚡" in out(s2)
       and "♻️" not in out(s2), (left3, s1.poll(), hb(A3), out(s2)[-600:]))
    kill_all()

    # ④ a NEWER version runs from the folder · an older file is started there ⇒ no downgrade
    P4 = free_port()
    A4 = folder("A_newer", P4)
    put(A4, with_version(NEWER_V))
    n4 = start(A4, "4_newer")
    ok(f"④ v{NEWER_V} runs", up(n4, A4, P4, NEWER_V), out(n4)[-600:])
    put(A4, SRC)
    s4 = start(A4, "4_older_file")
    left4 = wait(lambda: s4.poll() is not None, 60)
    ok(f"④ v{NEW_V} started over a running v{NEWER_V} (same folder) ⇒ never replaces it (answers v{server_v(P4)})",
       left4 and n4.poll() is None and server_v(P4) == NEWER_V and "♻️" not in out(s4), (left4, n4.poll(), server_v(P4), out(s4)[-600:]))
    kill_all()
finally:
    kill_all()

# ⑤ the choice itself — in this process, with fake answerers on 127.0.0.1
exec(GUARD)
R = os.path.join(T, "U")
os.makedirs(R)
shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_take_u", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_take_u", ld))
a0, sys.argv = sys.argv, ["x"]
ld.exec_module(m)
sys.argv = a0
m.tg_send = lambda *a, **k: True
if Q:
    m.print = lambda *a, **k: None                                  # its own console lines (♻️ ⚡ 📁) stay out of -q
if not hasattr(m, "_port_peer"):
    ok("⑤ the dashboard has the start-up choice (_port_peer · _startup_peer)", False, "missing — the dashboard before p190")
else:
    ANS = {}

    class Fake(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            code, obj = ANS.get(self.path.split("?")[0], (404, {}))
            b = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

    fs = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
    threading.Thread(target=fs.serve_forever, daemon=True).start()
    URL = f"http://127.0.0.1:{fs.server_address[1]}"
    HBF = os.path.join(R, "Holy_Heartbeat.json")

    def beat(v=None, age=5.0):
        if v is None:
            if os.path.exists(HBF):
                os.remove(HBF)
            return
        d = {"t": time.time() - age, "pid": 4242}
        if v:
            d["v"] = v
        json.dump(d, open(HBF, "w"))

    OPEN = {"/api/overview": (200, {"engine_v": m.ENGINE_VERSION}), "/api/app/info": (200, {"server": OLD_V})}
    LOCK = {"/api/overview": (401, {"ok": False, "auth": False}), "/api/app/info": (401, {"ok": False, "auth": False})}
    rows = [("no password · this folder's heartbeat v" + OLD_V, OPEN, OLD_V, 5, "take"),
            ("no password · this folder's heartbeat without a version (before v3.36.87)", OPEN, "", 5, "take"),
            ("no password · this folder's heartbeat = this version", OPEN, NEW_V, 5, "same"),
            ("no password · this folder's heartbeat is NEWER", OPEN, NEWER_V, 5, "same"),
            ("no password · no heartbeat here (another folder)", OPEN, None, 0, "other"),
            ("no password · an old heartbeat here (10 min — not the running one)", OPEN, OLD_V, 600, "other"),
            ("🔐 password (401) · this folder's heartbeat v" + OLD_V, LOCK, OLD_V, 5, "take"),
            ("🔐 password (401) · this folder's heartbeat = this version", LOCK, NEW_V, 5, "same"),
            ("🔐 password (401) · no heartbeat here (another folder — was replaced by force before)", LOCK, None, 0, "other")]
    for name, ans, v, age, want in rows:
        ANS.clear()
        ANS.update(ans)
        beat(v, age)
        got = m._port_peer(URL)
        ok(f"⑤ {name} ⇒ «{want}» (got {got})", got[0] == want, got)
    # a hung port: accepts, never answers ⇒ replaced as before
    hs = socket.socket()
    hs.bind(("127.0.0.1", 0))
    hs.listen(5)
    beat(None)
    t0 = time.time()
    got = m._port_peer(f"http://127.0.0.1:{hs.getsockname()[1]}")
    ok(f"⑤ a hung port (accepts, never answers) ⇒ «take» as before ({got} · {time.time() - t0:.1f} s)", got[0] == "take" and time.time() - t0 < 15, got)
    hs.close()
    # _startup_peer: what it does with each choice
    KILL, NOTE = [], []
    m._kill_port_squatter = lambda port, pin="": KILL.append(port) or True
    m._win_notice = lambda text: NOTE.append(text) or True
    ANS.clear()
    ANS.update(OPEN)
    beat(None)
    own = m._startup_peer(URL, 1, "", False)
    ok(f"⑤ another folder (v{OLD_V}) with a window ⇒ not stopped · one Windows notice", own is False and not KILL and len(NOTE) == 1, (own, KILL, NOTE))
    txt = NOTE[0] if NOTE else ""
    ok("⑤ … the notice: the running version · «مجلد آخر» · bots and settings stay · what to do · formal Arabic (no dialect)",
       OLD_V in txt and "مجلد آخر" in txt and "لن تُوقَف" in txt and "مكان الملف القديم" in txt and NEW_V in txt
       and not re.search(r"هسه|اكو|شلون|ماكو|راح |هواي|ديروا|سوّي|خلي ", txt), txt)
    NOTE.clear()
    own = m._startup_peer(URL, 1, "", True)
    ok("⑤ … the same while headless ⇒ no Windows notice (a server has no screen) · still not stopped", own is False and not KILL and not NOTE, (own, KILL, NOTE))
    ANS["/api/app/info"] = (200, {"server": NEW_V})
    own = m._startup_peer(URL, 1, "", False)
    ok(f"⑤ another folder running THIS version ⇒ just opens it (no notice · not stopped)", own is False and not KILL and not NOTE, (own, KILL, NOTE))
    ANS.update(LOCK)
    own = m._startup_peer(URL, 1, "", False)
    ok("⑤ another folder behind a password (version unknown) ⇒ not stopped · the notice without a version", own is False and not KILL and len(NOTE) == 1
       and "مجلد آخر" in NOTE[-1], (own, KILL, NOTE))
    NOTE.clear()
    ANS.update(OPEN)
    beat(OLD_V)
    own = m._startup_peer(URL, 7, "", False)
    ok(f"⑤ this folder's v{OLD_V} ⇒ replaced (the squatter call · this copy becomes the owner) · no notice", own is True and KILL == [7] and not NOTE,
       (own, KILL, NOTE))
    KILL.clear()
    m._kill_port_squatter = lambda port, pin="": KILL.append(port) and False
    own = m._startup_peer(URL, 7, "", False)
    ok("⑤ … if it cannot be stopped ⇒ not the owner (a window on it, as before)", own is False and KILL == [7], (own, KILL))
    beat(NEW_V)
    KILL.clear()
    own = m._startup_peer(URL, 7, "", False)
    ok("⑤ this folder's own version ⇒ a window on it (no stop · no notice)", own is False and not KILL and not NOTE, (own, KILL, NOTE))
    fs.shutdown()

os.chdir(H)
shutil.rmtree(T, ignore_errors=True)
print(f"✅ t_takeover: {sum(res)}/{len(res)}" if res and all(res) else f"❌ t_takeover: {sum(res)}/{len(res)}")
sys.exit(0 if res and all(res) else 1)
