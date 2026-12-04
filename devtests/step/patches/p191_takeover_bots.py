# p191 — v3.36.94 (found by devtests/t_takeover.py ①, right after p190): when a new dashboard replaces an older one, the bots stayed
#   STOPPED. The old one's «die» stops every bot with stop_bot(disable_auto=True): auto_restart → False and «status: stopped» written into
#   each bot's state ⇒ that state file is fresh for ALIVE_WINDOW (12 s) ⇒ is_alive() says «external» ⇒ the new one's start_all_bots,
#   about 2 s later, skipped every bot · and the watchdog never restarts them (auto_restart is off). Only ▶️ «تشغيل الكل» brought them back.
#   (The same on Windows — it is the state file's age, not the process table. A normal close-and-reopen takes longer than 12 s.)
#   Now: the copy that has just replaced an older one waits until those state files are older than ALIVE_WINDOW, then starts the bots.
#   python3 devtests/step/patches/p191_takeover_bots.py Holy_Dashboard.pyw
import os, sys

R = [
    (r'''    if not owner:
        # 🏷️ p190: بنبضة هذا المجلد ورقم النسخة — لا ببصمة المحرك وحدها (نفسها بنسخ كثيرة ⇒ كانت تفتح نافذة على القديمة)
        owner = _startup_peer(url, port, str(c.get("pin", c.get("dash_pin", "")) or ""), headless)
''',
     r'''    took = False                                          # 🏷️ p191: هذه النسخة استلمت مكان نسخة أقدم أوقفتها للتو
    if not owner:
        # 🏷️ p190: بنبضة هذا المجلد ورقم النسخة — لا ببصمة المحرك وحدها (نفسها بنسخ كثيرة ⇒ كانت تفتح نافذة على القديمة)
        owner = took = _startup_peer(url, port, str(c.get("pin", c.get("dash_pin", "")) or ""), headless)
'''),
    (r'''            if orphans:
                print(f"🧹 نظّفت {orphans} بوت يتيم من جلسة سابقة")
                time.sleep(1.0)
            n = start_all_bots()
''',
     r'''            if orphans:
                print(f"🧹 نظّفت {orphans} بوت يتيم من جلسة سابقة")
                time.sleep(1.0)
            if took:
                # 🏷️ p191: القديمة كتبت «stopped» بحالة كل بوت وهي تتوقف ⇒ الحالة «حديثة» ALIVE_WINDOW ثانية ⇒ is_alive يقول «تعمل»
                #   ⇒ كانت تُتخطى هنا وتبقى واقفة (وتشغيلها التلقائي أُطفئ بالإيقاف) — ننتظر حتى تبرد ثم نشغّلها
                print("⏳ أنتظر لحظات حتى تتوقف بوتات النسخة القديمة تماماً ثم أشغّلها…")
                time.sleep(ALIVE_WINDOW + 1.0)
            n = start_all_bots()
'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    compile(s, p, "exec")
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        f.write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R)} replacements · 🏷️ after replacing an older dashboard the bots start again (once their state is no longer fresh) · {p}")
