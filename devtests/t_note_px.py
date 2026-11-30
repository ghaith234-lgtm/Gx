# 💲📝 v3.36.86 — «ذكّرني عند سعر» on notes (the owner 30-11: «ضيف للملاحظات تذكير عند السعر كذلك»). A closed folder, the public price
#   stubbed (no network), no key:
#   ① «حين يصل إليه» takes the direction from the price at saving: a target above ⇒ up to it · below ⇒ down to it · no price now ⇒
#      decided at the first check (no notice that round)
#   ② it fires when the price reaches it — a notice with the note's title and the coin's price only (🔔 even when muted · Telegram) ·
#      the journal keeps neither title nor text · not before · 🔁 v3.36.87: then every hour (with the price now) — not sooner — until
#      «🔕 أوقف تذكير السعر» on the note · a new price re-arms it
#   ③ «إذا صعد إليه أو أعلى» / «إذا نزل إليه أو أقل» as chosen · a new price on the note re-arms it · the same price kept on another
#      edit does not re-arm a fired one · «✕» removes it
#   ④ wrong input refused (no coin · a bad coin · no price · zero) · «XRP» ⇒ XRP-USDT · the time reminder still works beside it
#   python3 devtests/t_note_px.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


R = tempfile.mkdtemp(prefix="t_note_px_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": []}, open(os.path.join(R, "monitor_config.json"), "w"))
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_npx", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_npx", ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    PRICE = {"XRP-USDT": 2.0, "SOL-USDT": 150.0}
    ASKED = []
    m._okx_pub = lambda p: ASKED.append(p) or ({"code": "0", "data": [{"last": str(PRICE[p.split("instId=")[1]])}]}
                                               if "ticker" in p and PRICE.get(p.split("instId=")[1]) else None)
    SENT, JR = [], []
    m.tg_send = lambda t, **k: SENT.append(t) or True
    _j = m.journal
    m.journal = lambda *a, **k: JR.append(a) or _j(*a, **k)

    def save(**kw):
        return m.notes_do(dict({"act": "save", "title": "بيع XRP", "text": "نص سري لا يخرج"}, **kw))

    def note(i):
        return next(n for n in m.notes_load() if n["id"] == i)

    # ① الاتجاه من السعر الآن
    a = save(px_sym="XRP", px_p="2.5")
    b = save(title="شراء XRP", px_sym="xrp-usdt", px_p="1.5")
    ok("① «حين يصل إليه»: 2.5 above the price now (2) ⇒ up to it (≥) · 1.5 below ⇒ down to it (≤) · «XRP» ⇒ XRP-USDT · the save says so",
       a["ok"] and note(a["id"])["px"] == {"sym": "XRP-USDT", "p": 2.5, "op": ">=", "dir": "auto"} and note(b["id"])["px"]["op"] == "<="
       and "💲" in a["msg"] and "XRP-USDT" in a["msg"], (a, note(a["id"]).get("px")))
    PRICE.pop("SOL-USDT")
    c = save(title="SOL", px_sym="SOL", px_p="160")
    ok("① no price now ⇒ the direction is decided at the first check", c["ok"] and note(c["id"])["px"]["op"] == "", note(c["id"]).get("px"))
    # ② لا قبل · مرة واحدة · العنوان والسعر فقط
    PRICE["XRP-USDT"] = 2.4
    n0 = m.notes_px_tick()
    ok("② not before: price 2.4 ⇒ nothing", n0 == 0 and not SENT, SENT)
    PRICE["XRP-USDT"] = 2.55
    ev0 = len(m.DASH_EVENTS)
    n1 = m.notes_px_tick()
    t = SENT[-1] if SENT else ""
    ok("② price 2.55 ⇒ ONE notice: the note's title + the coin's price (≥ 2.5) — not its text · in 🔔 too",
       n1 == 1 and len(SENT) == 1 and "بيع XRP" in t and "XRP-USDT" in t and "2.55" in t and "≥ 2.5" in t and "نص سري" not in t
       and len(m.DASH_EVENTS) == ev0 + 1 and "💲" in m.DASH_EVENTS[0]["msg"], t)
    ok("② the journal keeps neither title nor text", JR and not any("بيع XRP" in str(x) or "نص سري" in str(x) for x in JR), JR[-2:])
    m.notes_px_tick(); m.notes_px_tick()
    ok("② the first notice says it repeats every hour until stopped from 📝", "يتكرر كل ساعة" in t and "📝" in t, t)
    ok("② no repeat within the hour (two more checks · still above)", len(SENT) == 1 and note(a["id"]).get("px_done"), SENT)
    _now = time.time
    try:
        m.time.time = lambda: _now() + 3601
        PRICE["XRP-USDT"] = 2.7
        m.notes_px_tick()
        rp = SENT[-1] if len(SENT) == 2 else ""
        ok("② 🔁 after an hour it reminds again — the title · the target · the price now · how to stop it · not its text",
           len(SENT) == 2 and "بيع XRP" in rp and "≥ 2.5" in rp and "2.7" in rp and "🔕" in rp and "نص سري" not in rp, SENT[-1:])
        m.notes_px_tick()
        ok("② … and not again in the same hour", len(SENT) == 2, SENT[-1:])
        st = m.notes_do({"act": "px_off", "id": a["id"]})
        m.time.time = lambda: _now() + 3 * 3601
        m.notes_px_tick()
        ok("② «🔕 أوقف تذكير السعر» stops it — no more notices hours later", st["ok"] and "🔕" in st["msg"] and note(a["id"]).get("px_off")
           and len(SENT) == 2, (st, SENT[-1:]))
        ok("② «🔕» on a note without a price reminder says so", not m.notes_do({"act": "px_off", "id": save(title="بلا")["id"]})["ok"])
    finally:
        m.time.time = _now
    PRICE["XRP-USDT"] = 2.55
    PRICE["XRP-USDT"] = 1.45
    m.notes_px_tick()
    ok("② the down one fires when the price falls to it (1.45 ≤ 1.5)", len(SENT) == 3 and "شراء XRP" in SENT[-1] and "≤ 1.5" in SENT[-1], SENT[-1:])
    PRICE["SOL-USDT"] = 150.0
    m.notes_px_tick()
    ok("① … the first check with a price decides it (160 above 150 ⇒ up) — no notice that round", note(c["id"])["px"]["op"] == ">=" and len(SENT) == 3, note(c["id"]).get("px"))
    # ③ اختيار الاتجاه · إعادة التسليح
    d = save(title="فوق", px_sym="XRP", px_p="1.0", px_dir="up")
    m.notes_px_tick()
    ok("③ «إذا صعد إليه أو أعلى» as chosen (1.0 while the price is 1.45 ⇒ fires at once)", note(d["id"])["px"]["op"] == ">=" and "فوق" in SENT[-1], SENT[-1:])
    r1 = save(id=a["id"], title="بيع XRP", px_sym="XRP", px_p="2.5")
    ok("③ editing the note with the same price keeps it as it was (reached · stopped)", r1["ok"] and note(a["id"]).get("px_done") and note(a["id"]).get("px_off"), note(a["id"]))
    r2 = save(id=a["id"], title="بيع XRP", px_sym="XRP", px_p="3", px_dir="up")
    ok("③ a new price on the note re-arms it (not reached · not stopped)", r2["ok"] and not note(a["id"]).get("px_done") and not note(a["id"]).get("px_off")
       and not note(a["id"]).get("px_last") and note(a["id"])["px"]["p"] == 3.0, note(a["id"]))
    r3 = save(id=a["id"], title="بيع XRP", px_sym="", px_p="")
    ok("③ «✕ بلا تذكير سعر» removes it", r3["ok"] and "px" not in note(a["id"]), note(a["id"]))
    # ④ مدخلات خاطئة · مع تذكير الوقت
    bad = [save(px_sym="XRP", px_p=""), save(px_sym="", px_p="2"), save(px_sym="X$P", px_p="2"), save(px_sym="XRP", px_p="0"), save(px_sym="XRP", px_p="abc")]
    ok("④ wrong input refused (no price · no coin · a bad coin · zero · not a number) — each says why",
       all(not x["ok"] and x["msg"].startswith("💲") for x in bad), [x["msg"] for x in bad])
    both = save(title="كلاهما", px_sym="XRP", px_p="9", rem=(time.time() + 3600) * 1000)
    ok("④ the time reminder still works beside it", both["ok"] and note(both["id"]).get("rem") and note(both["id"])["px"]["p"] == 9.0, note(both["id"]))
    ok("④ the price comes from the public ticker only (no key) — the note's text never leaves", ASKED and all("/market/ticker?instId=" in p for p in ASKED)
       and not any("نص" in p for p in ASKED), ASKED[:3])
finally:
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_note_px: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
