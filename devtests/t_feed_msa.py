# 🔔🗣️ v3.36.85 — the notices (the owner 29-11, with a screenshot: after deleting the XLM hybrid bot, old «⚡ البوت الدوري انطلق» notices
#   of SUI and XRP from 21–22 November came out as new, above the new ones, in the dialect — «افحصها وصلحها واذا اكو مشاكل مشابهة صلحها»).
#   A closed folder, no network, no keys:
#   ① the same scene: XLM's new lines fill the list · deleting XLM brings older SUI/XRP lines into the 60 ⇒ they keep their old numbers
#      (none above what the page was told) · a really new line after that is above it
#   ② the similar case: a line hidden while the dollar-shortage notice is open, shown when it closes ⇒ not new · a new run of the dashboard
#      starts again from 0 (its first read) with a new run mark
#   ③ the engine's words in MSA where the customer sees them (🔔 · 📜 the log · the card's last line): the screenshot's lines word by
#      word · EVERY Arabic text the engines write to their logs, through the translation, has none of the dialect words left
#   ④ only the display: the log file keeps the engine's own words · the profit reader still reads them
#   python3 devtests/t_feed_msa.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import ast, importlib.machinery, importlib.util, json, os, re, shutil, sys, tempfile, time, zlib, base64

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
sys.path.insert(0, os.path.join(H, "tools"))
import msa_scan                                               # noqa: E402
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


def load(R, tag):
    ld = importlib.machinery.SourceFileLoader(tag, os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader(tag, ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    m.tg_send = lambda *a, **k: True
    if hasattr(m, "_BOOT"):
        m._BOOT["quiet"] = 0          # 🖥️ v3.36.87: بعد دقائق التشغيل الأولى (فيها أسطر البوتات نقطة البداية — t_boot_notice)
    return m


def bot(R, name, sym, typ, lines):
    d = os.path.join(R, name)
    os.makedirs(d, exist_ok=True)
    json.dump({"symbol": sym, "bot_type": typ, "api_key": "", "secret_key": "", "passphrase": ""}, open(os.path.join(d, f"config_{sym}.json"), "w"))
    json.dump(lines, open(os.path.join(d, f"trade_history_{sym.split('-')[0]}.json"), "w"), ensure_ascii=False)
    return d


R = tempfile.mkdtemp(prefix="t_feed_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": []}, open(os.path.join(R, "monitor_config.json"), "w"))
    os.chdir(R)
    m = load(R, "hd_feed")
    old = lambda day, h, mi: f"2026-11-{day} {h:02d}:{mi:02d}:00"
    SUI = [{"time": old(22 - i // 12, 23 - (i % 12), 10), "msg": "⚡ البوت الدوري انطلق — 🟢 شرائي · 🧩 كل أمر على حدا"} for i in range(25)]
    XRP = [{"time": old(22 - i // 12, 23 - (i % 12), 5), "msg": "⏸️ الأمر الدوري متوقف — الموعد الجاي 2026-11-22 19:00"} for i in range(25)]
    XLM = [{"time": f"2026-11-29 08:{59 - i:02d}:00", "msg": f"🟢 [شراء] السعر: 0.2{i:02d} | الكمية: 10"} for i in range(40)]
    bot(R, "rec_sui", "SUI-USDT", "rec_buy", SUI)
    bot(R, "rec_xrp", "XRP-USDT", "rec_buy", XRP)
    dx = bot(R, "va_xlm", "XLM-USDT", "rec_va", XLM)

    # ① المشهد نفسه
    f0 = m.feed_all()
    told = max(max(e["n"], e.get("m", 0)) for e in f0)
    ok(f"① the first read is the starting point: every line number 0 · one run mark ({len(f0)} lines · XLM's newest 25 (the most a bot gives) and 35 of the old ones)",
       len(f0) == 60 and all(e["n"] == 0 for e in f0) and len({e["b"] for e in f0}) == 1 and sum(1 for e in f0 if e["base"] == "XLM") == 25,
       (len(f0), sum(1 for e in f0 if e["base"] == "XLM")))
    hp = os.path.join(dx, "trade_history_XLM.json")
    L = json.load(open(hp)); L.insert(0, {"time": "2026-11-29 09:00:00", "msg": "💹 رجع المسار — الشبكة (فترة #16) خلصت: 7 بيعة رابحة · ربح $0.1153"})
    json.dump(L, open(hp, "w"), ensure_ascii=False)
    f1 = m.feed_all()
    new1 = [e for e in f1 if e["n"] > told]
    ok("① a really new line (XLM's period end) is above what the page was told — the only one", len(new1) == 1 and new1[0]["base"] == "XLM", new1)
    told = max(max(e["n"], e.get("m", 0)) for e in f1)
    shutil.rmtree(dx)                                    # 🗑️ حذف البوت الهجين
    f2 = m.feed_all()
    came = [e for e in f2 if (e["time"] + e["msg"]) not in {x["time"] + x["msg"] for x in f1}]
    new2 = [e for e in f2 if e["n"] > told]
    ok(f"① deleting XLM: {len(came)} older SUI/XRP lines enter the list (the screenshot) — none of them is new (old numbers) · the list still newest first",
       len(came) == 15 and not new2 and all(e["base"] in ("SUI", "XRP") for e in came) and [e["time"] for e in f2] == sorted([e["time"] for e in f2], reverse=True),
       (len(came), new2[:3]))
    d_sui = os.path.join(R, "rec_sui")
    L = json.load(open(os.path.join(d_sui, "trade_history_SUI.json")))
    L.insert(0, {"time": "2026-11-29 09:05:00", "msg": "🟢 [شراء دوري] 12 SUI"})
    json.dump(L, open(os.path.join(d_sui, "trade_history_SUI.json"), "w"), ensure_ascii=False)
    f3 = m.feed_all()
    new3 = [e for e in f3 if e["n"] > told]
    ok("① … and a new SUI buy after the deletion is new again", len(new3) == 1 and "شراء دوري" in new3[0]["msg"], new3)
    told = max(max(e["n"], e.get("m", 0)) for e in f3)

    # ② السطر المخفي ثم الظاهر · تشغيل جديد
    m._CW_LOWQ = {"USDT"}
    cw = m._CW_FEED[0]
    L.insert(0, {"time": "2026-11-29 09:10:00", "msg": f"⏭️ تخطّى الشراء — {cw}"})
    json.dump(L, open(os.path.join(d_sui, "trade_history_SUI.json"), "w"), ensure_ascii=False)
    f4 = m.feed_all()
    hid = not any(cw in e["msg"] for e in f4)
    told4 = max(max(e["n"], e.get("m", 0)) for e in f4)
    m._CW_LOWQ = set()
    f5 = m.feed_all()
    shown = [e for e in f5 if "تخطّى الشراء" in e["msg"]]
    ok("② a line hidden while the dollar-shortage notice is open, shown when it closes: not new (the page was told its number while it was hidden)",
       hid and told4 > told and shown and shown[0]["n"] <= told4, (hid, told, told4, shown))
    m2 = load(R, "hd_feed2")
    g0 = m2.feed_all()
    ok("② a new run of the dashboard: a new run mark · its first read is the starting point again (0)",
       g0 and g0[0]["b"] != f5[0]["b"] and all(e["n"] == 0 for e in g0), (g0[0]["b"], f5[0]["b"]))

    # ③ الفصحى
    shot = {"⚡ البوت الدوري انطلق — 🟢 شرائي · 🧩 كل أمر على حدا": "⚡ البوت الدوري انطلق — 🟢 شرائي · 🧩 كل أمر على حدة",
            "⏸️ الأمر الدوري متوقف — الموعد الجاي 2026-11-22 19:00": "⏸️ الأمر الدوري متوقف — الموعد القادم 2026-11-22 19:00",
            "💹 رجع المسار — الشبكة (فترة #16) خلصت: 7 بيعة رابحة · ربح $0.1153": "💹 عاد المسار — الشبكة (فترة #16) انتهت: 7 بيعات رابحة · ربح $0.1153",
            "⏰ فات موعد 2026-11-22 19:00 (البوت كان مطفي) — أمر وحد هسه بداله": "⏰ فات موعد 2026-11-22 19:00 (البوت كان مطفأ) — أمر واحد الآن بدلاً منه",
            "⏭️ تخطّى الشراء الدوري — الرصيد ما يكفي (12) · يكمّل بالموعد الجاي": "⏭️ تخطّى الشراء الدوري — الرصيد لا يكفي (12) · يُكمل في الموعد القادم"}
    got = {a: m.eng_msa(a) for a in shot}
    ok("③ the screenshot's lines in MSA («على حدة» · «الموعد القادم» · «عاد المسار … انتهت: 7 بيعات») and others like them", got == shot,
       [(a, got[a]) for a in shot if got[a] != shot[a]])
    ok("③ a word is changed only whole (not inside another word) · numbers, emojis and prices untouched",
       m.eng_msa("مرجع رجوعي · 🟢 0.2159 · شيء") == "مرجع رجوعي · 🟢 0.2159 · شيء" and m.eng_msa("رجع.") == "عاد." and m.eng_msa(None) is None, m.eng_msa("مرجع رجوعي · 🟢 0.2159 · شيء"))
    fe = [e for e in m.feed_all() if e.get("dir")]
    ok("③ 🔔 shows the engine lines in MSA", fe and all("على حدا" not in e["msg"] and "الجاي" not in e["msg"] for e in fe) and any("على حدة" in e["msg"] for e in fe),
       [e["msg"] for e in fe][:3])
    hv = m.history_view("rec_xrp")
    ok("③ 📜 the bot's log shows them in MSA", hv and all("الموعد القادم" in e["msg"] for e in hv), [e["msg"] for e in hv][:2])
    src = open(os.path.join(R, "Holy_Dashboard.pyw"), encoding="utf-8").read()
    ok("③ the card's last line is the MSA one", '"last_event": eng_msa(last_event)' in src, "")
    # كل نص عربي تكتبه المحركات بسجلاتها
    texts = []
    for mm in re.finditer(r'^(_[A-Z0-9]+_B64) = \(?', src, re.M):
        nm = mm.group(1)
        k = re.search(r'^([A-Z0-9_]+_SRC) = _zlib\.decompress\(_b64\.b64decode\(' + nm + r'\)\)', src, re.M)
        if not k:
            continue
        ns = {}
        exec(src[mm.start():k.start()], ns)
        es = zlib.decompress(base64.b64decode(ns[nm])).decode()
        for node in ast.walk(ast.parse(es)):
            if isinstance(node, ast.Call):
                fn = node.func.id if isinstance(node.func, ast.Name) else (node.func.attr if isinstance(node.func, ast.Attribute) else "")
                if fn in ("log_history", "_log", "log", "_skip"):
                    for c in ast.walk(node):
                        if isinstance(c, ast.Constant) and isinstance(c.value, str) and re.search(r"[ء-ي]", c.value):
                            texts.append(c.value)
    WORDS = [a for a, _ in m._ENG_MSA if " " not in a]
    rx = re.compile(r"(?<![ء-ي\w])(" + "|".join(map(re.escape, WORDS)) + r")(?![ء-ي\w])")
    before = sorted({x.group(1) for t in texts for x in rx.finditer(t)})
    left = sorted({x.group(1) for t in texts for x in rx.finditer(m.eng_msa(t))})
    drx = sorted({x.group(1) for t in texts for x in msa_scan.DRX.finditer(m.eng_msa(t))} - {"بعد", "كلها", "كله", "انقطع"})
    ok(f"③ every Arabic text the 12 engines write to their logs ({len(texts)}): {len(before)} dialect words before · none after the translation"
       f" (the style scanner finds nothing else either)", len(texts) > 300 and len(before) >= 25 and not left and not drx, (left, drx))

    # ④ العرض فقط
    raw = json.load(open(os.path.join(R, "rec_xrp", "trade_history_XRP.json")))
    ok("④ only the display: the log file keeps the engine's own words", all("الموعد الجاي" in e["msg"] for e in raw), raw[:1])
    d_g = bot(R, "grid_sol", "SOL-USDT", "grid", [{"time": "2026-11-29 09:00:00", "msg": "🔴 [بيع] السعر: 180 | الكمية: 1 | الربح: +1.5$ — رجع للمخزون"}])
    se = m.series_of("grid_sol")
    ok("④ the profit reader still reads the raw line (its profit +1.5)", se["line"] and se["line"][-1]["v"] == 1.5, se)
finally:
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_feed_msa: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
