# p190 — v3.36.94 (the owner 4-12: «الملف الضغط الي حملته … يعمل على فيرشن 91»): he started v3.36.93 and saw v3.36.91.
#   At start a busy port was judged by the ENGINE fingerprint only (engine_v) — the embedded engine is the same in many versions (91 = 93)
#   ⇒ «النسخة نفسها تعمل في الخلفية» ⇒ a window on the OLD dashboard and the new one gone. Reproduced by devtests/t_takeover.py ①.
#   Now this folder's heartbeat (Holy_Heartbeat.json: t · v — written every 30 s by the running dashboard) decides:
#   · the running one is from THIS folder and older (or has no version — before v3.36.87) ⇒ replaced (die ⇒ the new one takes the port
#     and starts the bots, as an engine update always did) · the same or a NEWER version ⇒ a window on it (never a downgrade)
#   · no fresh heartbeat here ⇒ a dashboard from ANOTHER folder (its bots and settings live there — e.g. the new file opened straight
#     from inside the zip) ⇒ never stopped (behind a password it used to be killed by force on Windows) · a Windows notice says which
#     version runs and what to do (not when headless) · then a window on it, as before
#   · a port that does not answer as a dashboard (hung) ⇒ replaced, as before
#   python3 devtests/step/patches/p190_takeover.py Holy_Dashboard.pyw
import os, sys

R = [
    # ① the helpers — right before _block_forever
    (r'''def _block_forever():
''',
     r'''HB_FRESH_S = 180.0      # 🏷️ p190: نبضة عمرها أقل من 3 دقائق ⇒ لوحة هذا المجلد هي العاملة (تُكتب كل 30 ثانية)


def _vtuple(v):
    """«3.36.91» ⇒ (3, 36, 91) · غير مقروء ⇒ () (يُعامل كأقدم)"""
    try:
        return tuple(int(x) for x in str(v or "").strip().lstrip("vV").split("."))
    except Exception:
        return ()


def _peer_get(url, path):
    """طلب محلي واحد للوحة الماسكة المنفذ ⇒ (رمز الرد, JSON) · لا رد ⇒ (0, {})"""
    try:
        with urllib.request.urlopen(url + path, timeout=3) as _r:
            return int(getattr(_r, "status", 200) or 200), (json.loads(_r.read().decode("utf-8") or "{}") or {})
    except Exception as _e:
        return int(getattr(_e, "code", 0) or 0), {}


def _port_peer(url):
    """🏷️ p190 (المالك 4-12: شغّل v3.36.93 فظهرت v3.36.91): من يمسك المنفذ؟ ⇒ ("take" | "same" | "other", رقم نسختها أو "")
    كان الحكم ببصمة المحرك وحدها (engine_v) — والمحرك المدمج نفسه بنسخ كثيرة ⇒ «النسخة نفسها» ⇒ نافذة على القديمة.
    · لا ترد كلوحة (عالقة) ⇒ take كما كان
    · نبضة هذا المجلد حديثة ⇒ العاملة منه: أقدم (أو بلا رقم — قبل v3.36.87) ⇒ take · نفسها أو أحدث ⇒ same (لا رجوع لنسخة أقدم)
    · بلا نبضة حديثة هنا ⇒ لوحة من مجلد آخر — فيه بوتاتها وإعداداتها ⇒ لا تُوقَف أبداً (other) · برقم هذه النسخة نفسه ⇒ same"""
    code, ov = _peer_get(url, "/api/overview")
    if code != 401 and not (isinstance(ov, dict) and ov.get("engine_v")):   # 🔐 401 = كلمة مرور ⇒ لا نعرف محركها — النبضة تقول
        return "take", ""
    hb = load_json(HEARTBEAT) or {}
    try:
        here = time.time() - float(hb.get("t") or 0) < HB_FRESH_S
    except Exception:
        here = False
    if here:
        hv = str(hb.get("v") or "")
        return ("take" if _vtuple(hv) < _vtuple(APP_VERSION) else "same"), hv
    _c2, info = _peer_get(url, "/api/app/info")
    rv = str((info or {}).get("server") or "") if isinstance(info, dict) else ""
    return ("same" if rv == APP_VERSION else "other"), rv


def _in_temp():
    """🗜️ p190: هذا الملف يعمل من مجلد المؤقتات (يحدث عند فتحه من داخل الملف المضغوط مباشرة)"""
    try:
        import tempfile as _tf
        t = os.path.normcase(os.path.realpath(_tf.gettempdir())).rstrip(os.sep)
        r = os.path.normcase(os.path.realpath(ROOT))
        return r == t or r.startswith(t + os.sep)
    except Exception:
        return False


def _peer_note(pv):
    """🏷️ p190: نص «لوحة من مجلد آخر» (فصحى — يراه الزبون) · العاملة بهذه النسخة أو أحدث ⇒ "" (لا داعي)"""
    if pv and _vtuple(pv) >= _vtuple(APP_VERSION):
        return ""
    me = os.path.basename(sys.executable if getattr(sys, "frozen", False) else __file__)
    L = [(f"تعمل الآن نسخة أقدم من اللوحة (v{pv}) من مجلد آخر" if pv else "تعمل الآن لوحة من مجلد آخر")
         + "، وفيه بوتاتك وإعداداتك؛ لذلك لن تُوقَف."]
    if _in_temp():
        L.append("هذا الملف يعمل من مجلد مؤقت (غالباً فُتح من داخل الملف المضغوط مباشرة).")
    L.append(f"للتحديث إلى v{APP_VERSION}: ضع ملف {me} الجديد مكان الملف القديم في مجلدها، ثم شغّله من هناك؛ فيستلم مكانها تلقائياً.")
    return "\n\n".join(L)


def _win_notice(text):
    """🪟 p190: رسالة ويندوز قبل النافذة (python.exe يعمل بلا شاشة سوداء ⇒ لا أحد يرى print) · غير ويندوز ⇒ لا شيء"""
    if os.name != "nt":
        return False
    try:
        import ctypes
        # MB_ICONINFORMATION · MB_SETFOREGROUND · MB_TOPMOST · MB_RIGHT · MB_RTLREADING
        ctypes.windll.user32.MessageBoxW(None, str(text), "The Holy Dashboard", 0x40 | 0x10000 | 0x40000 | 0x80000 | 0x100000)
        return True
    except Exception:
        return False


def _startup_peer(url, port, pin, headless):
    """🏷️ p190: المنفذ مشغول عند التشغيل ⇒ True إذا استلمت هذه النسخة مكان العاملة (وإلا نافذة عليها كما كان)"""
    kind, pv = _port_peer(url)
    if kind == "same":
        print(f"⚡ النسخة{(' v' + pv) if pv else ' نفسها'} تعمل في الخلفية — أفتح نافذة عليها")
        return False
    if kind == "take":
        print(f"♻️ نسخة أقدم{(' (v' + pv + ')') if pv else ''} ماسكة المنفذ — أطردها وأستلم مكانها (v{APP_VERSION})…")
        if _kill_port_squatter(port, pin):
            return True
        print("⚠️ تعذّر إيقافها — أوقفها من إدارة المهام أو أعد تشغيل الحاسوب")
        return False
    note = _peer_note(pv)
    if not note:
        print(f"⚡ لوحة v{pv} تعمل من مجلد آخر — أفتح نافذة عليها")
        return False
    print("📁 " + note.replace("\n\n", " "))
    if not headless:
        _win_notice(note + "\n\nستُفتح الآن اللوحة العاملة كما هي.")
    return False


def _block_forever():
'''),
    # ② main: the busy port goes through the choice above
    (r'''    if not owner:
        same = False
        try:
            with urllib.request.urlopen(url + "/api/overview", timeout=3) as _r:
                same = (json.loads(_r.read().decode("utf-8")).get("engine_v") == ENGINE_VERSION)
        except Exception:
            same = False
        if same:
            print("⚡ النسخة نفسها تعمل في الخلفية — أفتح نافذة عليها")
        else:
            print("♻️ نسخة قديمة ماسكة المنفذ — أطردها وأستلم…")
            if _kill_port_squatter(port, str(c.get("pin", c.get("dash_pin", "")) or "")):
                owner = True
            else:
                print("⚠️ تعذّر إيقافها — أوقفها من إدارة المهام أو أعد تشغيل الحاسوب")
''',
     r'''    if not owner:
        # 🏷️ p190: بنبضة هذا المجلد ورقم النسخة — لا ببصمة المحرك وحدها (نفسها بنسخ كثيرة ⇒ كانت تفتح نافذة على القديمة)
        owner = _startup_peer(url, port, str(c.get("pin", c.get("dash_pin", "")) or ""), headless)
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
    print(f"✅ {len(R)} replacements · 🏷️ a newer dashboard replaces an older one running from the same folder · another folder is never stopped · {p}")
