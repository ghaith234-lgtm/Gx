# 📝🏦🔕 v3.36.81 — the owner 28-11: «المحفظة ما تقرأ الي واضعهم بالearn خليها تقراهم واتفرق بينهم» · «شوف زر الاشعارات اذا شغلته
#   واطفيته يشمل الكل» · «اريد اسوي زر ملاحظات … يخزن ارفع فيه صور وكتابات للتذكير اقدر اعدل على الكتابة». A closed folder, fake keys,
#   OKX answers stubbed (no network):
#   🏦 ① Earn flexible · Earn fixed/staking · Funding read apart (amounts · $ · earnings · yearly rate) ② every two minutes, 🔄 forces it
#      ③ a refused part says why, the others still show ④ in the settings the page reads ⑤ no bot's free coins, no profit total uses it
#   🔕 ⑥ the mute is saved and read back after a restart (it lived in memory only)
#   📝 ⑦ a note with a title, a text and pictures is saved · edited (a picture kept, one removed, one added — the removed file goes) ·
#      pinned to the top · deleted with its pictures ⑧ refused: an empty note · not a picture · too many pictures · a name of another
#      note's picture · a bad id · a path outside the folder ⑨ over HTTP: the list · a picture served with its type · the note text
#      never in the journal · without a session (a password set) neither the list nor a picture answers
#   python3 devtests/t_notes_earn.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import os; os.environ.setdefault("HOLY_LANG", "ar")    # 🌐 v3.38.0: these checks read the Arabic page (English: devtests/ui_i18n.py)
import base64, http.client, importlib.machinery, importlib.util, inspect, json, os, re, shutil, socket, struct, subprocess, sys, tempfile, time, zlib

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


def png1():
    raw = b"\x00\xff\x00\x00"
    def ch(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b"")


PNG = "data:image/png;base64," + base64.b64encode(png1()).decode()
JPG = "data:image/jpeg;base64," + base64.b64encode(b"\xff\xd8\xff\xe0" + b"\x00" * 64 + b"\xff\xd9").decode()
TXT = "data:image/png;base64," + base64.b64encode(b"not a picture at all").decode()

R = tempfile.mkdtemp(prefix="t_notes_earn_")
env = {k: v for k, v in os.environ.items() if k != "TMPDIR"}
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": [{"name": "W1", "api": "FAKE-KEY", "sec": "FAKE-SECRET", "pass": "FAKE-PASS"}], "tg_muted": True},
              open(os.path.join(R, "monitor_config.json"), "w"))
    cwd = os.getcwd()
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_ne", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_ne", ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    m._okx_pub = lambda *a, **k: None
    m._okx_post = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no orders"))
    ok("⑥ the mute saved in the config is read at start (it was always «on» after a restart)", m.TG_MUTED["v"] is True, m.TG_MUTED)

    # ── 🏦 Earn
    CALLS = []
    PX = {"XRP-USDT": 2.0, "SOL-USDT": 150.0, "DOT-USDT": 4.0}
    m._acc_price = lambda s: PX.get(s, 0)
    ANS = {"/api/v5/finance/savings/balance": {"code": "0", "data": [
               {"ccy": "XRP", "amt": "1000", "earnings": "12.5", "rate": "0.031", "loanAmt": "1000", "pendingAmt": "0", "redemptAmt": "0"},
               {"ccy": "USDT", "amt": "250", "earnings": "3.2", "rate": "0.05"}, {"ccy": "ADA", "amt": "0", "earnings": "0", "rate": "0.01"}]},
           "/api/v5/finance/staking-defi/orders-active": {"code": "0", "data": [
               {"ccy": "SOL", "ordId": "1", "state": "1", "apy": "0.068", "investData": [{"ccy": "SOL", "amt": "2"}],
                "earningData": [{"ccy": "SOL", "earningType": "0", "earnings": "0.01"}]},
               {"ccy": "SOL", "ordId": "2", "state": "1", "apy": "0.072", "investData": [{"ccy": "SOL", "amt": "1"}], "earningData": []}]},
           "/api/v5/asset/balances": {"code": "0", "data": [{"ccy": "DOT", "bal": "30", "availBal": "30", "frozenBal": "0"}, {"ccy": "XRP", "bal": "0"}]}}

    def fake_get(path, *keys):
        CALLS.append(path)
        return json.loads(json.dumps(ANS.get(path, {"code": "0", "data": []})))
    m._okx_get = fake_get
    w = m.app_cfg()["wallets"][0]
    E = m._wallet_earn(w, force=True)
    fx = {x["ccy"]: x for x in E["flex"]}
    fi = {x["ccy"]: x for x in E["fixed"]}
    fu = {x["ccy"]: x for x in E["fund"]}
    ok("① Earn flexible: XRP 1000 ($2000 · earned 12.5 XRP ≈ $25 · the owner's minimum rate 3.1% kept apart — the real yield comes from the public rate, none here) · USDT 250 ($250) · an empty coin left out",
       fx.get("XRP", {}).get("amt") == 1000 and fx["XRP"]["usd"] == 2000 and fx["XRP"]["earn"] == 12.5 and fx["XRP"]["earn_usd"] == 25
       and fx["XRP"]["min_rate"] == 3.1 and fx["XRP"]["apr"] == 0 and fx.get("USDT", {}).get("usd") == 250 and "ADA" not in fx, E["flex"])
    ok("① Earn fixed/staking: two SOL orders summed (3 SOL = $450 · earned 0.01 SOL · best rate 7.2%)",
       fi.get("SOL", {}).get("amt") == 3 and fi["SOL"]["usd"] == 450 and fi["SOL"]["earn"] == 0.01 and fi["SOL"]["apr"] == 7.2 and fi["SOL"]["n"] == 2, E["fixed"])
    ok("① the Funding account apart: DOT 30 ($120) · an empty coin left out", fu.get("DOT", {}).get("usd") == 120 and "XRP" not in fu, E["fund"])
    ok("① the totals of each part and the Earn earnings in $ (25 + 3.2 + 1.5)", E["usd"] == {"flex": 2250, "fixed": 450, "fund": 120} and abs(E["earn_usd"] - 29.7) < 1e-9,
       (E["usd"], E["earn_usd"]))
    ok("① read only: the three GET paths, no order", set(CALLS) == set(ANS), CALLS)
    n0 = len(CALLS)
    E2 = m._wallet_earn(w)
    ok("② within two minutes it is not asked again (the same reading)", len(CALLS) == n0 and E2 is E, len(CALLS) - n0)
    m.WEARN_FORCE["v"] = True
    m._wallet_earn(w)
    m.WEARN_FORCE["v"] = False
    ok("② 🔄 forces a new reading", len(CALLS) == n0 + 3, len(CALLS) - n0)
    ANS["/api/v5/finance/staking-defi/orders-active"] = {"code": "50120", "msg": "API key doesn't have permission", "data": []}
    E3 = m._wallet_earn(w, force=True)
    ok("③ a refused part says why · the others still show", E3["err"].get("fixed") and not E3["fixed"] and E3["flex"] and E3["fund"] and "flex" not in E3["err"], E3["err"])
    sp = m.settings_payload()
    we = (sp.get("wallets") or [{}])[0].get("earn") or {}
    ok("④ the page's settings carry it under the wallet (no key inside)", we.get("flex") and "FAKE-SECRET" not in json.dumps(sp), list(we))
    users = [n for n, f in inspect.getmembers(m, inspect.isfunction) if "WEARN" in (inspect.getsource(f) if f.__module__ == m.__name__ else "")]
    EARN_USERS = {"_wallet_earn", "balances_once", "settings_payload",                     # القراءة · التحديث · الإعدادات
                  "_earn_held", "earn_view", "earn_do", "_earn_coins",                      # 🏦 v3.36.82: كرت Earn (عرض · الفتات) · v3.36.84: صفوفه لمحفظة أو أكثر
                  "_park_cover", "_pk_flex", "_pk_fund", "_pk_wallet", "park_view", "park_do",   # 🅿️ الركن: يقرأ ما في Earn ليقرر نقله فقط
                  "_pk_done",                                                               # (يطلب قراءة جديدة بعد حركة)
                  "_flow_earn_wallets", "_flow_earn_node"}                                  # 🗺️ v3.36.85: عقدة Earn بالخريطة (عرض فقط) — ربح Earn
                  # يدخل «تداول العملات» بطلب المالك («ارباحه تنحسب تداول عملات … كانه بوت») من دفتر Earn نفسه، لا من أرصدة البوتات
    ok("⑤ only the reading, the refresh, the settings, the Earn card and the auto-park touch it — no bot's free coins, no profit total",
       set(users) <= EARN_USERS, sorted(set(users) - EARN_USERS))

    # ── 📝 the notes
    r1 = m.notes_do({"act": "save", "title": "تذكير", "text": "سطر أول\nسطر ثان", "new_imgs": [PNG, JPG]})
    L = m.notes_view()["notes"]
    n1 = L[0] if L else {}
    imgs = n1.get("imgs") or []
    ok("⑦ saved: title · text with its lines · two pictures in the notes folder (names the server made · types by their bytes)",
       r1.get("ok") and n1.get("title") == "تذكير" and n1.get("text") == "سطر أول\nسطر ثان" and len(imgs) == 2 and imgs[0].endswith(".png")
       and imgs[1].endswith(".jpg") and all(os.path.isfile(os.path.join(R, "notes_img", x)) for x in imgs), (r1, n1))
    r2 = m.notes_do({"act": "save", "id": n1["id"], "title": "تذكير", "text": "نص معدّل", "imgs": [imgs[0]], "new_imgs": [PNG]})
    n2 = m.notes_view()["notes"][0]
    ok("⑦ edited: the text changes · one picture kept · one removed (its file gone) · one added",
       r2.get("ok") and n2["text"] == "نص معدّل" and n2["imgs"][0] == imgs[0] and len(n2["imgs"]) == 2 and not os.path.exists(os.path.join(R, "notes_img", imgs[1])), n2)
    m.notes_do({"act": "save", "title": "أخرى", "text": "ثانية"})
    first = m.notes_view()["notes"][0]
    rp = m.notes_do({"act": "pin", "id": n1["id"]})
    top = m.notes_view()["notes"][0]
    ok("⑦ the newest is on top · a pinned one goes above it", first["title"] == "أخرى" and rp.get("ok") and top["id"] == n1["id"] and top["pin"] is True, (first, top))
    other = next(n for n in m.notes_view()["notes"] if n["title"] == "أخرى")
    bad = [m.notes_do({"act": "save"}),
           m.notes_do({"act": "save", "text": "x", "new_imgs": [TXT]}),
           m.notes_do({"act": "save", "text": "x", "new_imgs": [PNG] * 21}),
           m.notes_do({"act": "save", "id": "../../etc", "text": "x"}),
           m.notes_do({"act": "save", "id": "n000000000000", "text": "x"})]
    ok("⑧ refused: empty · not a picture · 21 pictures · a bad id · an unknown note", not any(b.get("ok") for b in bad), [b.get("msg") for b in bad])
    r3 = m.notes_do({"act": "save", "id": other["id"], "text": "ثانية", "imgs": [n2["imgs"][0]]})
    ok("⑧ a picture name from another note is not taken over", r3.get("ok") and not next(n for n in m.notes_view()["notes"] if n["id"] == other["id"]).get("imgs"), r3)
    ok("⑧ no path outside the notes folder is served", all(m.note_img_path(x) == (None, None) for x in ("../Holy_Dashboard.pyw", "a.jpg", n2["imgs"][0] + "/..", "")),
       [m.note_img_path(x) for x in ("../Holy_Dashboard.pyw", "a.jpg")])
    keep = list(n2["imgs"])
    rd = m.notes_do({"act": "del", "id": n1["id"]})
    ok("⑦ deleted with its pictures", rd.get("ok") and all(not os.path.exists(os.path.join(R, "notes_img", x)) for x in keep)
       and all(n["id"] != n1["id"] for n in m.notes_view()["notes"]), rd)
    os.chdir(cwd)

    # ── HTTP: the dashboard itself
    R2 = tempfile.mkdtemp(prefix="t_notes_http_")
    sys.path.insert(0, H)
    _a = sys.argv; sys.argv = [_a[0], tempfile.gettempdir()]
    import seed_cards                                             # noqa: E402
    sys.argv = _a
    seed_cards.seed(R2, DASH)

    def start():
        s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close()
        d = subprocess.Popen([sys.executable, os.path.join(H, "step", "video", "vid_dash.py"), R2, str(p)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, env=env)
        assert "dashboard up" in d.stdout.readline()
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1", p), timeout=0.3).close(); break
            except OSError:
                time.sleep(0.1)
        return d, p

    def req(P, meth, p, body=None, hdr=None):
        c = http.client.HTTPConnection("127.0.0.1", P, timeout=30)
        h = dict(hdr or {}); b = None
        if body is not None:
            b = json.dumps(body).encode(); h["Content-Type"] = "application/json"
        c.request(meth, p, body=b, headers=h); r = c.getresponse(); t = r.read(); ct = r.getheader("Content-Type"); ck = r.getheader("Set-Cookie"); c.close()
        return r.status, t, ct, ck
    d, P = start()
    try:
        SECRET = "سر-الملاحظة-٤٢"
        s1, t1, _, _ = req(P, "POST", "/api/notes", {"act": "save", "title": "ملاحظتي", "text": SECRET, "new_imgs": [PNG]})
        s2, t2, _, _ = req(P, "GET", "/api/notes")
        NL = json.loads(t2).get("notes") or []
        im = (NL[0].get("imgs") or [""])[0] if NL else ""
        s3, t3, ct3, _ = req(P, "GET", "/note_img/" + im)
        ok("⑨ over HTTP: saved · listed · its picture served as an image (the same bytes)", s1 == 200 and json.loads(t1).get("ok") and NL and NL[0]["text"] == SECRET
           and s3 == 200 and ct3 == "image/png" and t3 == png1(), (s1, t1[:200], s3, ct3))
        s4, _, _, _ = req(P, "GET", "/note_img/../Holy_Dashboard.pyw")
        ok("⑨ a path outside the folder is not served", s4 == 404, s4)
        s5, t5, _, _ = req(P, "POST", "/api/control", {"action": "mute"})
        mc = json.load(open(os.path.join(R2, "monitor_config.json")))
        time.sleep(1.2)
        jdir = os.path.join(R2, "Holy_Journal")
        disk = "".join(open(os.path.join(jdir, f), encoding="utf-8", errors="ignore").read() for f in os.listdir(jdir)) if os.path.isdir(jdir) else ""
        ok("⑨ the note text and its picture never reach the journal (the mute does)", SECRET not in disk and "base64" not in disk and "mute" in disk, len(disk))
        ok("⑥ the mute is written to the config when pressed", s5 == 200 and mc.get("tg_muted") is True, (t5[:120], mc.get("tg_muted")))
    finally:
        d.kill()
    d, P = start()
    try:
        _, to, _, _ = req(P, "GET", "/api/overview")
        ok("⑥ … and after a restart it is still muted", json.loads(to).get("muted") is True, to[:200])
        req(P, "POST", "/api/control", {"action": "mute"})
        ok("⑥ pressed again: on, and saved so", json.load(open(os.path.join(R2, "monitor_config.json"))).get("tg_muted") is False)
        PW = "Pw-For-Notes-9"
        req(P, "POST", "/api/set_pw", {"new": PW, "mins": 30})
        a1 = req(P, "GET", "/api/notes")[0]
        a2 = req(P, "GET", "/note_img/" + im)[0]
        a3 = req(P, "POST", "/api/notes", {"act": "save", "text": "x"})[0]
        ok("⑨ with a password and no session: no list · no picture · no saving (401)", (a1, a2, a3) == (401, 401, 401), (a1, a2, a3))
    finally:
        d.kill()
        shutil.rmtree(R2, ignore_errors=True)
finally:
    shutil.rmtree(R, ignore_errors=True)
print(f"✅ t_notes_earn: {sum(res)}/{len(res)}" if all(res) else f"❌ t_notes_earn: {sum(res)}/{len(res)}")
sys.exit(0 if all(res) else 1)
