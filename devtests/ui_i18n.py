# 🌐 v3.38.0 — English (the default): every card kind (devtests/seed_cards.py: fake keys · no network · nothing launched) opened in
#   English · every window · the phone · what is still Arabic (the translator's misses) · left-to-right · no page error.
#   python3 devtests/ui_i18n.py [Holy_Dashboard.pyw] [-q] [--dump=misses.json] [--shots=DIR] [--max=N]     (run with `unset TMPDIR`)
import os, shutil, socket, subprocess, sys, tempfile

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
sys.path.insert(0, H)
import seed_cards                                             # noqa: E402


def port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


R = tempfile.mkdtemp(prefix="ui_i18n_")
P1 = port()
env = {k: v for k, v in os.environ.items() if k != "TMPDIR"}
env["HOLY_LANG"] = "en"
rc, d = 1, None
try:
    seed_cards.seed(R, DASH)
    d = subprocess.Popen([sys.executable, os.path.join(H, "step", "video", "vid_dash.py"), R, str(P1)], stdout=subprocess.PIPE, text=True, env=env)
    assert "dashboard up" in d.stdout.readline()
    # the English login page as the server builds it (the dashboard loaded as a module in an empty folder · nothing runs)
    LG = os.path.join(R, "login_en.html")
    subprocess.run([sys.executable, "-c", "import os,sys\nos.environ['HOLY_LANG']='en'\nm={'__name__':'hd_login','__file__':os.path.join(os.getcwd(),'x.pyw')}\n"
                    "exec(compile(open(sys.argv[1],encoding='utf-8').read(),sys.argv[1],'exec'),m)\nopen(sys.argv[2],'wb').write(m['_login_page']())",
                    DASH, LG], check=True, cwd=tempfile.mkdtemp(prefix="ui_i18n_lg_"), env=env, timeout=120)
    r = subprocess.run(["node", os.path.join(H, "ui_i18n.js"), f"http://127.0.0.1:{P1}/", f"--login={LG}"] + [a for a in sys.argv[1:] if a.startswith("-")],
                       capture_output=True, text=True, timeout=1500, cwd="/tmp", env=env)
    print(r.stdout.strip() or r.stderr.strip()[-1500:])
    rc = r.returncode
finally:
    if d:
        d.kill()
    shutil.rmtree(R, ignore_errors=True)
sys.exit(rc)
