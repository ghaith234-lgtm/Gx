# 📰 v3.36.88 — «شريط السوق والأحداث» (the owner 30-11: «خلي فيه ٣ و ٥ واشعارات التوقعات … اي شيله خلي شي توضيحي مثل الاشعارات»).
#   A closed folder, no network:
#   ① what happened in the last 24 hours = the market notices themselves (the same sentences), newest first, once each, at most 10 ·
#      older than 24 h ⇒ not there · nothing ⇒ «لا أحداث خاصة في السوق خلال آخر 24 ساعة»
#   ② the next high-impact US news within 24 hours («⏰ بعد 3 س 20 د: …» in Arabic · an English-only name ⇒ a general Arabic name) ·
#      not one 2 days away · not a low-impact one
#   ③ the market as a whole: the money coming in · Bitcoin's share · USDT's share · the Coinbase premium · the market's size — «name: what
#      it means» + its number + its direction · a row still recording is left out
#   ④ no per-coin readings in the strip · the page's data carries the items · cached 30 s
#   python3 devtests/t_tape.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


R = tempfile.mkdtemp(prefix="t_tape_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": []}, open(os.path.join(R, "monitor_config.json"), "w"))
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_tape", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_tape", ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    now = time.time()
    m.mkt_view = lambda: {"rows": [
        {"k": "st", "ico": "💵", "name": "السيولة الداخلة (العملات المستقرة)", "s": 1, "val": "$251.3B", "txt": "سيولة داخلة", "sub": "أسبوع +$1.20B"},
        {"k": "cb", "ico": "🇺🇸", "name": "علاوة كوينبيس (طلب أمريكا)", "s": -1, "val": "-0.081%", "txt": "بيع أمريكي", "sub": "معدل 24 ساعة"},
        {"k": "btcd", "ico": "₿", "name": "سيطرة البيتكوين", "s": 0, "val": "58.2%", "txt": "تزيد — البديلة أضعف", "sub": "أسبوع +0.62"},
        {"k": "usdtd", "ico": "💲", "name": "سيطرة USDT", "s": 0, "val": "5.10%", "txt": "⏳ يسجّل", "sub": ""},
        {"k": "mc", "ico": "🌐", "name": "حجم السوق كله", "s": -1, "val": "$2.31T", "txt": "ينزل", "sub": "24 ساعة -2.4%"}]}
    log = [{"ts": round(now - 600), "sym": "XRP-USDT", "ty": "brk", "t": "XRP: 📈 خرج فوق مداه المتوقع للساعات الأربع (2.41)", "b": "المدى كان 2.20 – 2.38", "st": "sent"},
           {"ts": round(now - 3 * 3600), "sym": "السوق", "ty": "fng", "t": "السوق: 😨 مزاج السوق: خوف شديد (18 من 100)", "b": "", "st": "view"},
           {"ts": round(now - 4 * 3600), "sym": "XRP-USDT", "ty": "brk", "t": "XRP: 📈 خرج فوق مداه المتوقع للساعات الأربع (2.41)", "b": "", "st": "cool"},
           {"ts": round(now - 30 * 3600), "sym": "SOL-USDT", "ty": "vol", "t": "SOL: 📊 حجم غير معتاد", "b": "", "st": "sent"}]
    m.save_json_atomic(m.SG_FILE, {"log": log})
    cal = [{"t": now + 3 * 3600 + 20 * 60 + 30, "ti": "CPI m/m", "im": "h"}, {"t": now + 2 * 3600, "ti": "Crude Oil Inventories", "im": "m"},
           {"t": now + 2 * 86400, "ti": "Non-Farm Employment Change", "im": "h"}]
    m.save_json_atomic(m.PRO_FILE, {"cal": {"ev": cal}})
    I = m.tape_items(now)
    ev = [x for x in I if x["g"] == "e"]
    ok("① what happened: the market notices themselves, newest first, once each — the one older than 24 h is not there",
       [x["t"] for x in ev] == ["XRP: 📈 خرج فوق مداه المتوقع للساعات الأربع (2.41)", "السوق: 😨 مزاج السوق: خوف شديد (18 من 100)"]
       and ev[0]["ts"] == log[0]["ts"] and ev[0]["sub"] == "المدى كان 2.20 – 2.38" and ev[0]["go"] == "log" and ev[1]["ico"] == "🌐", ev)
    c = [x for x in I if x["g"] == "c"]
    ok(f"② the next high-impact US news within 24 hours: «{c[0]['t'] if c else ''}» — not the low-impact one, not the one in 2 days",
       len(c) == 1 and c[0]["t"].startswith("بعد 3 س 20 د: ") and "التضخم الأمريكي — " in c[0]["t"] and "CPI" not in c[0]["t"] and "عادةً أكبر" in c[0]["t"], c)
    mk = [x for x in I if x["g"] == "m"]
    ok("③ the market as a whole: «name: what it means» + its number + its direction · the row still recording is left out",
       [x["k"] for x in mk] == ["m:st", "m:cb", "m:btcd", "m:mc"] and mk[0]["t"] == "السيولة الداخلة (العملات المستقرة): سيولة داخلة"
       and mk[0]["v"] == "$251.3B" and mk[1]["s"] == -1 and all(x["go"] == "mkt" for x in mk), mk)
    ok("④ the order: what happened · the next news · the market", [x["g"] for x in I] == ["e", "e", "c", "m", "m", "m", "m"], [x["g"] for x in I])
    m.save_json_atomic(m.SG_FILE, {"log": log[3:]})
    m.save_json_atomic(m.PRO_FILE, {"cal": {"ev": [{"t": now + 600, "ti": "Some Speech", "im": "h"}]}})
    I2 = m.tape_items(now + 5)
    ok("④ cached 30 seconds (the same items 5 s later)", I2 is I or I2 == I)
    I3 = m.tape_items(now + 31)
    ok("① nothing in 24 h ⇒ «✅ لا أحداث خاصة في السوق خلال آخر 24 ساعة» · ② an English-only name ⇒ «خبر اقتصادي أمريكي عالي التأثير»",
       I3[0]["t"] == "لا أحداث خاصة في السوق خلال آخر 24 ساعة" and any(x["g"] == "c" and "خبر اقتصادي أمريكي عالي التأثير" in x["t"] for x in I3), I3[:2])
    log12 = [{"ts": round(now - k * 60), "sym": "BTC-USDT", "ty": "x", "t": f"BTC: حدث رقم {k}", "b": "", "st": "sent"} for k in range(14)]
    m.save_json_atomic(m.SG_FILE, {"log": log12})
    I4 = m.tape_items(now + 70)
    ok("① at most 10 events", sum(1 for x in I4 if x["g"] == "e") == 10)
    v = m.indic_view()
    ok("④ the page's data carries the items (indic.items) — the strip no longer draws per-coin readings",
       isinstance(v.get("items"), list) and v["items"] and "const CS=I.cs||{}" not in open(DASH, encoding="utf-8").read()
       and "its.map(x=>`<span class=\"ik ik-" in open(DASH, encoding="utf-8").read(), list(v))
finally:
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_tape: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
