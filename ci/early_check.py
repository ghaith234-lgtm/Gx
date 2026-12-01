# ⚡ the early signals on the REAL public source with the dashboard's own code (no key · nothing sent): Polymarket's events → the ones
#   it keeps (v3.36.90: the listing and delisting notices were removed by the owner). Results: lines HOLYEARLY
#   python3 ci/early_check.py Holy_Dashboard.pyw
import importlib.machinery, importlib.util, os, shutil, sys, tempfile, time
R = tempfile.mkdtemp(prefix="early_")
shutil.copy(os.path.abspath(sys.argv[1]), os.path.join(R, "Holy_Dashboard.pyw"))
os.chdir(R)
ld = importlib.machinery.SourceFileLoader("hd", os.path.join(R, "Holy_Dashboard.pyw"))
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd", ld))
sys.argv = ["x"]
ld.exec_module(m)
m.tg_send = lambda *a, **k: True
P = lambda *a: print("HOLYEARLY", *a, flush=True)
db, now = {}, time.time()
m.early_fetch_pm(db, now)
P(f"🎲 Polymarket answered: {db.get('pm_ok')} · events kept {len(db.get('pm') or [])}")
for e in db.get("pm") or []:
    P(f"   {e['ti'][:80]} · 24h ${e['v24']:,} · " + " · ".join(f"{x['l'][:30]} {x['p'] * 100:.1f}%" for x in e["mk"][:3]))
P("done")
