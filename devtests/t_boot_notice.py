# 🖥️ v3.36.87 — the dashboard's start notices (the owner 30-11: «عند رفع التحديث وترسيت السيرفر تاتيني اشعارات ، اريد ياتي اشعار البوتات
#   المشتفلة باشعار واحد ورقم تحديث الداشبورد بأشعار واخر التداولات زيله»). A closed folder, no network, no key, no real engine:
#   ① ONE notice with the dashboard's version at every start: first start · updated from v… · restarted on the same version · how long it
#      was off when ≥ 3 minutes · the heartbeat keeps the version for the next start
#   ② the guard's start-up pass sends ONE notice with the bots running («تعمل N من M» · their icons and coins · how many it relaunched ·
#      the stopped ones) — not one notice per bot · demo bots never in it · no bots ⇒ no notice
#   ③ the trades the bots record while catching up after the start are not sent (Telegram · the phone) — they are marked seen, so they
#      never come later either · the next new trade after the quiet minutes is sent · only the notices loop is quiet (a reminder from
#      another thread still goes) · the quiet lasts two minutes after the guard's pass (at most ten from the start)
#   ④ 🔔: bot lines first seen in the quiet minutes are the starting point (not new) · the dashboard's own notices stay new · after the
#      quiet minutes a new bot line is new
#   python3 devtests/t_boot_notice.py [Holy_Dashboard.pyw] [-q]        (run with `unset TMPDIR`)
import importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, threading, time

H = os.path.dirname(os.path.abspath(__file__))
Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:900]}"), flush=True)


class Stop(BaseException):
    pass


R = tempfile.mkdtemp(prefix="t_boot_notice_")
try:
    shutil.copy(DASH, os.path.join(R, "Holy_Dashboard.pyw"))
    json.dump({"wallets": []}, open(os.path.join(R, "monitor_config.json"), "w"))
    os.chdir(R)
    ld = importlib.machinery.SourceFileLoader("hd_boot", os.path.join(R, "Holy_Dashboard.pyw"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("hd_boot", ld))
    _a = sys.argv; sys.argv = ["x"]; ld.exec_module(m); sys.argv = _a
    V = m.APP_VERSION
    real_tg = m.tg_send
    SENT = []
    m.tg_send = lambda t, **k: SENT.append(t) or True

    # ① إشعار الإصدار
    def boot(hb):
        if hb is None:
            if os.path.exists(m.HEARTBEAT):
                os.remove(m.HEARTBEAT)
        else:
            json.dump(hb, open(m.HEARTBEAT, "w"))
        SENT.clear()
        m._boot_notice_inner()
        return list(SENT)

    now = time.time()
    s1 = boot(None)
    ok("① first start ⇒ ONE notice: «🖥️ اللوحة تعمل — الإصدار v…» · «أول تشغيل على هذا الجهاز»",
       len(s1) == 1 and f"الإصدار `v{V}`" in s1[0] and "أول تشغيل" in s1[0], s1)
    hb = json.load(open(m.HEARTBEAT))
    ok("① the heartbeat keeps the version for the next start", hb.get("v") == V and hb.get("t") > now - 5, hb)
    s2 = boot({"t": time.time() - 30, "v": "3.30.0"})
    ok("① after an update (restart within a minute) ⇒ ONE notice: the version · «🆕 تحدّثت من v3.30.0» · no «متوقفة»",
       len(s2) == 1 and f"`v{V}`" in s2[0] and "🆕 تحدّثت من `v3.30.0`" in s2[0] and "متوقفة" not in s2[0], s2)
    s3 = boot({"t": time.time() - 30, "v": V})
    ok("① a restart on the same version ⇒ ONE notice: the version · «إعادة تشغيل بالإصدار نفسه»",
       len(s3) == 1 and f"`v{V}`" in s3[0] and "بالإصدار نفسه" in s3[0] and "🆕" not in s3[0], s3)
    s4 = boot({"t": time.time() - 7200, "v": "3.36.80"})
    ok("① off for two hours then updated ⇒ ONE notice: the version · «🆕 تحدّثت من» · «⏸️ كانت متوقفة 2.0 ساعة»",
       len(s4) == 1 and "🆕 تحدّثت من `v3.36.80`" in s4[0] and "⏸️ كانت متوقفة `2.0 ساعة`" in s4[0], s4)
    s5 = boot({"t": time.time() - 30})
    ok("① a heartbeat from an older dashboard (no version) ⇒ ONE notice with the version", len(s5) == 1 and f"`v{V}`" in s5[0] and "🆕" not in s5[0], s5)

    # ② البوتات بإشعار واحد
    def mk(name, sym, bt, **cfg):
        d = os.path.join(R, name)
        os.makedirs(d, exist_ok=True)
        json.dump(dict({"symbol": sym, "bot_type": bt}, **cfg), open(os.path.join(d, f"config_{sym}.json"), "w"))
        return d
    dA = mk("bA", "XRP-USDT", "grid", auto_restart=True)          # متوقف + إعادة إطلاق تلقائية ⇒ يُطلق
    dB = mk("bB", "SOL-USDT", "grid_step", auto_restart=True)     # يعمل
    dC = mk("bC", "SUI-USDT", "dca")                              # متوقف بلا إعادة إطلاق
    dD = mk("bD", "ADA-USDT", "grid", auto_restart=True, is_demo=True)   # ديمو
    ALIVE = {dB}
    LAUNCH = []
    m.is_alive = lambda d, sp: (d in ALIVE, "")
    m.launch = lambda b: (LAUNCH.append(b["symbol"]), ALIVE.add(b["dir"]))[0] or (True, "")
    m.WATCHDOG["on"] = True
    SENT.clear()
    m._BOOT["quiet"] = time.time() + 600
    run, off, re_ = m._wd_boot_pass(pause=0)
    t = SENT[0] if SENT else ""
    ok("② the guard's start-up pass ⇒ ONE notice for all the bots (not one per bot)", len(SENT) == 1 and "🤖 *البوتات بعد التشغيل*" in t, SENT)
    ok("② it says «تعمل 2 من 3» with their icons and coins · «🔄 أعاد الحارس إطلاق 1» · «⏸️ متوقفة: 📉 SUI-USDT»",
       "تعمل `2` من `3`" in t and "♾️ XRP-USDT" in t and "🪜 SOL-USDT" in t and "أعاد الحارس إطلاق `1`" in t
       and "⏸️ متوقفة: 📉 SUI-USDT" in t, t)
    ok("② the auto-restart bots were relaunched (the demo one too) — the demo bot is never in the notice",
       sorted(LAUNCH) == ["ADA-USDT", "XRP-USDT"] and "ADA" not in t, (LAUNCH, t))
    ok("② the trade notices stay quiet for two minutes after the pass", abs(m._BOOT["quiet"] - (time.time() + m.BOOT_QUIET_S)) < 3 and m.boot_quiet(), m._BOOT)
    src = open(DASH, encoding="utf-8").read()
    ok("② the old per-bot «أعاد إطلاق … عند الإقلاع» notice is gone", "عند الإقلاع\")" not in src and "_safe(_wd_boot_pass" in src)
    ok("② the stop notice is in formal Arabic and says what comes at the return", "🔌 *اللوحة تتوقف*" in src and "راح أنبّهك" not in src
       and "حين تعود تصلك رسالة برقم إصدارها ثم رسالة بالبوتات العاملة" in src)
    for d in (dA, dB, dC, dD):
        shutil.rmtree(d)
    SENT.clear()
    m._wd_boot_pass(pause=0)
    ok("② no bots ⇒ no notice", not SENT, SENT)

    # ③ آخر التداولات بعد الإقلاع لا تُرسل
    m.tg_send = real_tg
    FEED = []
    m.app_feed_push = lambda text, **k: FEED.append(text)
    m.dash_cfg = lambda: {}                                         # بلا توكن ⇒ لا شبكة (الهاتف وحده يستلم)
    m.TG_MUTED["v"] = False
    dE = mk("bE", "XRP-USDT", "dca")
    spE = m.paths_of({"symbol": "XRP-USDT", "dir": dE, "cfg": {"bot_type": "dca"}})[0]

    def cycle(ts, prof):
        json.dump({"last_cycle": {"ts": ts, "profit": prof, "sold": 10, "bought": 10 + prof}, "total_coin_profit": prof, "cycles_done": 1},
                  open(spE, "w"))

    def one_round():
        _sl = m.time.sleep
        box = {}

        def run_():
            m.time.sleep = lambda s: (_ for _ in ()).throw(Stop())
            try:
                m.notifier_loop()
            except Stop:
                box["q"] = getattr(m._TG_QUIET, "on", None)
        th = threading.Thread(target=run_)
        th.start(); th.join(30)
        m.time.sleep = _sl
        return box.get("q")

    cycle(time.time() - 40, 0.5)                                    # دورة سجّلها البوت وهو يلحق بعد الإقلاع
    m._BOOT["quiet"] = time.time() + 100
    q1 = one_round()
    ck = "c|" + os.path.relpath(dE, m.ROOT)
    ok("③ a trade recorded while the bot catches up after the start ⇒ not sent (Telegram · the phone) — marked seen",
       q1 is True and not any("دورة DCA" in x for x in FEED) and float(m._dca_tg_get(ck) or 0) > 0, (q1, FEED[-1:], m._dca_tg_get(ck)))
    ok("③ only the notices loop is quiet — a notice from another thread (a reminder) still goes",
       real_tg("⏰ تذكير") is False and FEED and FEED[-1] == "⏰ تذكير", FEED[-1:])
    m._BOOT["quiet"] = time.time() - 1
    q2 = one_round()
    ok("③ … it never comes later either (after the quiet minutes, nothing new ⇒ nothing sent)", q2 is False and not any("دورة DCA" in x for x in FEED), FEED[-2:])
    cycle(time.time(), 0.7)
    one_round()
    ok("③ the next new trade after the quiet minutes is sent (once)", sum("دورة DCA" in x for x in FEED) == 1 and "+0.7" in [x for x in FEED if "دورة DCA" in x][0], FEED[-1:])
    one_round()
    ok("③ … not twice", sum("دورة DCA" in x for x in FEED) == 1, FEED[-2:])

    # ④ 🔔 بعد الإقلاع
    m._FEED_REG.update({"seq": 0, "keys": {}, "init": True})
    m._BOOT["quiet"] = time.time() + 100
    a1, a2 = {}, {}
    m._feed_number([(a1, "bE|2026-11-30 10:00:00|✅ بيع"), (a2, "dash|XRP-USDT|2026-11-30 10:00:01|💲 تذكير بالسعر")])
    ok("④ 🔔 in the quiet minutes: a bot line first seen = the starting point (not new) · the dashboard's own notice stays new",
       a1["n"] == 0 and a2["n"] == 1, (a1, a2))
    m._BOOT["quiet"] = time.time() - 1
    a3 = {}
    m._feed_number([(a3, "bE|2026-11-30 10:05:00|✅ بيع آخر")])
    ok("④ after the quiet minutes a new bot line is new", a3["n"] == 2, a3)
finally:
    os.chdir("/")
    shutil.rmtree(R, ignore_errors=True)
n = sum(res)
print(f"{'✅' if n == len(res) else '❌'} t_boot_notice: {n}/{len(res)}")
sys.exit(0 if n == len(res) else 1)
