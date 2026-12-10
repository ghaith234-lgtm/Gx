# 🔔 v3.36.85 — the notices window in a real browser (ui_feed.js): the owner's screenshot (deleting the XLM hybrid bot brought old SUI/XRP
#   notices back as new, on top) · the page is fed a scripted list: first load · a new line · a bot deleted (older lines enter the list
#   with their old numbers) · a new line · a hidden line shown later · a new run of the dashboard. Every card kind in a closed folder
#   (devtests/seed_cards.py) only so the page is real
#   python3 devtests/ui_feed.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import os; os.environ.setdefault("HOLY_LANG", "ar")    # 🌐 v3.38.0: these checks read the Arabic page (English: devtests/ui_i18n.py)
import os, shutil, socket, subprocess, sys, tempfile

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
sys.argv = [sys.argv[0], DASH] + [a for a in sys.argv[1:] if a.startswith("-")]
sys.path.insert(0, H)
import seed_cards                                             # noqa: E402


def port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


R = tempfile.mkdtemp(prefix="ui_feed_")
P1 = port()
env = {k: v for k, v in os.environ.items() if k != "TMPDIR"}
rc, d = 1, None
try:
    seed_cards.seed(R, DASH)
    d = subprocess.Popen([sys.executable, os.path.join(H, "step", "video", "vid_dash.py"), R, str(P1)], stdout=subprocess.PIPE, text=True, env=env)
    assert "dashboard up" in d.stdout.readline()
    r = subprocess.run(["node", os.path.join(H, "ui_feed.js"), f"http://127.0.0.1:{P1}/"] + (["-q"] if Q else []),
                       capture_output=True, text=True, timeout=600, cwd="/tmp", env=env)
    print(r.stdout.strip() or r.stderr.strip()[-1500:])
    rc = r.returncode
finally:
    if d:
        d.kill()
    shutil.rmtree(R, ignore_errors=True)
sys.exit(rc)
