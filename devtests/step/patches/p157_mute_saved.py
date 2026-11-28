# p157 — v3.36.81 🔕 the Telegram mute is saved (the owner 28-11: «شوف زر الاشعارات اذا شغلته واطفيته يشمل الكل»): it covered every
#   message (all bots · the dashboard · the phone app · signals · prices · market) but lived in memory only ⇒ a restart of the
#   dashboard turned the notifications back on by itself. Now it is kept in monitor_config.json («tg_muted») and read at start ·
#   the settings line says what it covers and that it stays
#   python3 devtests/step/patches/p157_mute_saved.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''def save_app_cfg(c):
    save_json_atomic(APP_CFG, c)
    return c
''',
     '''def save_app_cfg(c):
    save_json_atomic(APP_CFG, c)
    return c


try:
    TG_MUTED["v"] = bool(app_cfg().get("tg_muted"))    # 🔕 v3.36.81: الكتم يبقى بعد إعادة تشغيل اللوحة
except Exception:
    pass
'''),
    ('''            if act == "mute":
                TG_MUTED["v"] = not TG_MUTED["v"]''',
     '''            if act == "mute":
                TG_MUTED["v"] = not TG_MUTED["v"]
                try:
                    _mc = app_cfg()
                    _mc["tg_muted"] = bool(TG_MUTED["v"])      # 🔕 v3.36.81: ينحفظ ⇒ إعادة التشغيل ما ترجّع الإشعارات وحدها
                    save_app_cfg(_mc)
                except Exception:
                    pass'''),
    ('''      T('✈️','تنبيهات تيليغرام',"g('mute');setTimeout(openSettings,700)",'sMute',!d.muted,'تعمل — تصل إلى تيليغرام','مكتومة — لا تصل')''',
     '''      T('✈️','تنبيهات تيليغرام',"g('mute');setTimeout(openSettings,700)",'sMute',!d.muted,'تعمل — تصل إلى تيليغرام وإلى التطبيق من كل البوتات واللوحة',
        'مكتومة — لا يصل شيء من أي بوت أو تنبيه (عدا رسالة الاختبار وصورة البطاقة حين تطلبها)، وتبقى مكتومة بعد إعادة التشغيل')'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    compile(s, p, "exec")
    try:
        from pyflakes.api import check as _pf
        from pyflakes.reporter import Reporter as _Rp
        import io as _io
        _o = _io.StringIO()
        _pf(s, p, _Rp(_o, _o))
        und = [ln for ln in _o.getvalue().splitlines() if "undefined name" in ln]
        if und:
            print("❌ undefined:", und[:5]); sys.exit(1)
    except ImportError:
        pass
    open(p + ".tmp", "w", encoding="utf-8").write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R)} replacements · 🔕 the mute is saved and read at start · {p}")
