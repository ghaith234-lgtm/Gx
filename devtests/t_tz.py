# 🕐 v3.36.85 — the program's time zone (the owner 29-11: «البوت يحسب الساعات بالتوقيت العالمي اريده يحسب على الاختيار ضيف كل الساعات
#   بس يكون ما يسوي مشاكل»). Real processes with the machine's clock at world time (TZ=UTC), a closed folder, no network:
#   ① the offsets → the TZ text every system reads (+3 ⇒ HTZ-3 · +5:30 · −9:30 · 0) · every zone of the list is valid · a wrong one refused
#   ② the dashboard: with no choice it keeps the machine's clock (as before) · with +03:00 chosen its first line already runs at +3 ·
#      the choice saved changes it at once · «machine» returns it
#   ③ THE PERIODIC BOT (its own engine code, untouched): «19:00 every day» under the program's +03:00 = 16:00 world time (before: 19:00)
#   ④ an engine already running (through its one-copy runner) follows the change within seconds — and back · Holy_TZ.txt is the only
#      link · a runner without the file does nothing
#   ⑤ fixed offset: no summer/winter jump (a whole year, every hour the same offset)
#   python3 devtests/t_tz.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import base64, importlib.machinery, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, time, zlib

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


R = tempfile.mkdtemp(prefix="t_tz_")
ENV = {k: v for k, v in os.environ.items() if k not in ("TMPDIR", "TZ")}
ENV["TZ"] = "UTC"                                        # الجهاز بالتوقيت العالمي (مثل خادم المالك)
PROBE = r'''
import importlib.machinery, importlib.util, json, os, sys, time
from datetime import datetime
R = sys.argv[1]
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd_tz", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_tz", ld))
sys.argv = ["x"]; ld.exec_module(m)
out = {"boot_off": time.localtime().tm_gmtoff / 3600, "label": m.tz_view()["label"], "file": open(m.TZ_FILE).read() if os.path.exists(m.TZ_FILE) else None}
for v in json.loads(os.environ.get("PROBE_SET", "[]")):
    r = m.tz_do({"min": v})
    out.setdefault("set", []).append([v, r["ok"], time.localtime().tm_gmtoff / 3600, open(m.TZ_FILE).read(), r.get("msg", "")])
out["zones"] = [z for z, _ in m.TZ_ZONES]
out["posix"] = {str(z): m.tz_posix(z) for z in (180, 330, -570, 0, -300, 840)}
out["bad"] = [m.tz_do({"min": v})["ok"] for v in (999, "abc", 185)]
print("OUT" + json.dumps(out, ensure_ascii=False))
'''
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    open(os.path.join(R, "_probe.py"), "w").write(PROBE)

    def probe(cfg, sets=()):
        json.dump(cfg, open(os.path.join(R, "monitor_config.json"), "w"))
        e = dict(ENV, PROBE_SET=json.dumps(list(sets)))
        r = subprocess.run([sys.executable, os.path.join(R, "_probe.py"), R], capture_output=True, text=True, timeout=180, env=e)
        line = next((ln for ln in r.stdout.splitlines() if ln.startswith("OUT")), None)
        if not line:
            raise SystemExit("probe failed: " + (r.stderr or r.stdout)[-1500:])
        return json.loads(line[3:])

    # ① ②
    a = probe({"wallets": []}, sets=[180, None, 330])
    ok("① the TZ text every system reads: +3 ⇒ HTZ-3 · +5:30 ⇒ HTZ-5:30 · −9:30 ⇒ HTZ+9:30 · 0 ⇒ HTZ+0 · −5 ⇒ HTZ+5 · +14 ⇒ HTZ-14",
       a["posix"] == {"180": "HTZ-3", "330": "HTZ-5:30", "-570": "HTZ+9:30", "0": "HTZ+0", "-300": "HTZ+5", "840": "HTZ-14"}, a["posix"])
    ok(f"① every zone of the world in the list ({len(a['zones'])}: −12:00 … +14:00 with the half and quarter hours) · a wrong one refused (999 · «abc» · +3:05)",
       len(a["zones"]) >= 38 and a["zones"][0] == -720 and a["zones"][-1] == 840 and 330 in a["zones"] and 345 in a["zones"] and a["bad"] == [False, False, False],
       (len(a["zones"]), a["bad"]))
    ok("② no choice: the dashboard keeps the machine's clock as before (world time here) · «توقيت الجهاز»", a["boot_off"] == 0 and a["label"] == "توقيت الجهاز" and a["file"] in (None, ""),
       (a["boot_off"], a["label"], a["file"]))
    s = {str(x[0]): x for x in a["set"]}
    ok("② the choice saved changes the dashboard at once (+3 · then the machine's · then +5:30) and writes Holy_TZ.txt for the engines",
       s["180"][1] and s["180"][2] == 3 and s["180"][3] == "HTZ-3" and s["None"][2] == 0 and s["None"][3] == "" and s["330"][2] == 5.5 and s["330"][3] == "HTZ-5:30"
       and "UTC+03:00" in s["180"][4], a["set"])
    b = probe({"wallets": [], "tz_min": 180})
    ok("② +03:00 chosen: the dashboard's first line already runs at +3 (before any time is read)", b["boot_off"] == 3 and b["label"] == "UTC+03:00" and b["file"] == "HTZ-3", b)

    # ③ البوت الدوري — كود محركه نفسه
    src = open(DASH, encoding="utf-8").read()
    mm = re.search(r'^(_REC_B64) = \(?', src, re.M)
    k = re.search(r'^REC_SRC = _zlib\.decompress\(_b64\.b64decode\(_REC_B64\)\)', src, re.M)
    ns = {}
    exec(src[mm.start():k.start()], ns)
    rec = zlib.decompress(base64.b64decode(ns["_REC_B64"])).decode()
    i0, i1 = rec.index("def _unit_secs"), rec.index("# ═══════════ 🧮 الحسابات")
    slot = ("import calendar, json, sys, time\nfrom datetime import datetime, timedelta\n" + rec[i0:i1] +
            "\ncfg = {'every': 1, 'unit': 'd', 'at': '19:00', 'start_now': False}\nt = datetime(2026, 11, 29, 12, 0).timestamp()\n"
            "s = first_slot(cfg, t); n = next_slot(cfg, s)\nprint(json.dumps([time.gmtime(s).tm_hour, time.gmtime(n).tm_hour, (n - s) / 3600]))\n")
    open(os.path.join(R, "_slot.py"), "w").write(slot)
    u0 = json.loads(subprocess.run([sys.executable, os.path.join(R, "_slot.py")], capture_output=True, text=True, env=ENV).stdout)
    u3 = json.loads(subprocess.run([sys.executable, os.path.join(R, "_slot.py")], capture_output=True, text=True, env=dict(ENV, TZ="HTZ-3")).stdout)
    ok(f"③ THE PERIODIC BOT (its engine's own code): «19:00 every day» = {u0[0]}:00 world time before · {u3[0]}:00 world time (19:00 at +3) with the program at +03:00 · the next one a day later",
       u0[:2] == [19, 19] and u3[:2] == [16, 16] and u3[2] == 24, (u0, u3))

    # ④ محرك يعمل يتبع التغيير
    one = src[src.index('_ONE_SRC = r"""') + len('_ONE_SRC = r"""'):]
    one = one[:one.index('"""')]
    bd = os.path.join(R, "bot1")
    os.makedirs(bd)
    open(os.path.join(bd, "holy_one.py"), "w").write(one)
    open(os.path.join(bd, "eng.py"), "w").write("import time\nfor _ in range(40):\n    print('OFF', time.localtime().tm_gmtoff / 3600, flush=True)\n    time.sleep(1)\n")
    tf = os.path.join(R, "Holy_TZ.txt")
    open(tf, "w").write("")
    p = subprocess.Popen([sys.executable, "-u", os.path.join(bd, "holy_one.py"), "eng.py"], cwd=bd, stdout=subprocess.PIPE, text=True,
                         env=dict(ENV, HOLY_TZ_FILE=tf, HOLY_TZ0="UTC"))
    seen = []
    t0 = time.time()
    phase = 0
    while time.time() - t0 < 38:
        ln = p.stdout.readline()
        if not ln:
            break
        if ln.startswith("OFF"):
            v = float(ln.split()[1])
            seen.append(v)
            if phase == 0 and len(seen) == 2:
                open(tf, "w").write("HTZ-3"); phase = 1; t1 = time.time()
            elif phase == 1 and v == 3:
                follow = time.time() - t1
                open(tf, "w").write(""); phase = 2; t2 = time.time()
            elif phase == 2 and v == 0:
                back = time.time() - t2
                phase = 3
                break
    p.kill()
    ok(f"④ an engine already running follows the change through its runner within seconds (world time ⇒ +3 in {follow if phase >= 2 else -1:.0f} s ⇒ back in "
       f"{back if phase >= 3 else -1:.0f} s) — the engine file itself unchanged",
       phase == 3 and follow <= 12 and back <= 12 and seen[0] == 0, seen)
    p2 = subprocess.Popen([sys.executable, "-u", os.path.join(bd, "holy_one.py"), "eng.py"], cwd=bd, stdout=subprocess.PIPE, text=True,
                          env=dict(ENV, HOLY_TZ_FILE=""))
    first = p2.stdout.readline(); p2.kill()
    ok("④ a runner without the file (an older dashboard) does nothing — the machine's clock", first.startswith("OFF 0"), first)

    # ⑤ فارق ثابت
    yr = subprocess.run([sys.executable, "-c", "import time\nprint(sorted({time.localtime(1767225600 + h * 3600).tm_gmtoff for h in range(0, 24 * 366, 7)}))"],
                        capture_output=True, text=True, env=dict(ENV, TZ="HTZ-3")).stdout.strip()
    ok(f"⑤ a fixed offset: a whole year, every hour the same (+3) — no summer/winter jump, no double or missing hour ({yr})", yr == "[10800]", yr)
finally:
    shutil.rmtree(R, ignore_errors=True)
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_tz: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
