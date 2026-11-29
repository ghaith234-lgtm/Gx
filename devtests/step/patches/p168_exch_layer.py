# p168 — v3.36.83 🔌 the exchange layer (the owner 29-11: «نقدر انسوي طبقة المحركات تبقى نفسها لكن هذه الطبقة انضيق فوقها منصات جديدة» ·
#   «فقط جهز الطبقة الي راح تربط كل المنصات … اضبط البرنامج كليا حتى على شكل وجبات») — batch 1 of 5:
#   · the program (dashboard AND engines) speaks OKX's API language (paths · fields · answers) — each exchange gets a translator
#     (`ExchangeAdapter`) that turns such a request into its own API and answers in OKX's shape · OKX's translator = the code as it was
#   · every signed request (`_okx_get` · `_okx_post` · `_okx_get_on`) now goes to the exchange of ITS API KEY (wallets and bot configs
#     say which; nothing said ⇒ OKX) · public market data stays OKX's (`_okx_pub`) · `key_test` asks the key's exchange
#   · a wallet carries «exchange» (default okx · refused if unknown) and hands it to every bot deployed on it (`wallet_keys`)
#   · the engines never change: a bot on an exchange other than OKX starts through that exchange's runner (like the 🧪 demo runner:
#     the same engine file with translated okx modules) · an exchange without a runner refuses to start a bot, with the reason
#   · `/api/exchanges` lists them (name · icon · what each supports) · no behaviour change on OKX
#   python3 devtests/step/patches/p168_exch_layer.py Holy_Dashboard.pyw
import os, sys

LAYER = r'''


# ───────────── 🔌 v3.36.83: طبقة المنصات — البرنامج يتكلم «لغة OKX»، ولكل منصة مترجم ─────────────
#   اللوحة والمحركات تطلب بمسارات OKX وحقولها وتقرأ ردودها بشكلها · كل منصة = مترجم (`ExchangeAdapter`) يحوّل الطلب لـ API منصته
#   ويرجّع الرد بشكل OKX · مترجم OKX = الكود نفسه كما كان · المحركات لا تتغير: بوت على منصة غير OKX ينطلق عبر «مشغّل» منصته
#   (مثل مشغّل الديمو: نفس ملف المحرك ووحدات okx مترجمة) · الطلب الموقّع يذهب لمنصة مفتاحه · بيانات السوق العامة من OKX.
EX_DEFAULT = "okx"


class ExchangeAdapter:
    """🔌 مترجم منصة: يستقبل طلباً بلغة OKX ويرجّع رداً بشكل OKX · `features` تقول ما تدعمه المنصة (اللوحة تسأل قبل أن تستعمل)"""
    id = ""
    name = ""
    short = ""
    logo = ""                  # أيقونة المنصة الرسمية تُجلب من موقعها وقت العرض (لا تُخزَّن في البرنامج) · بلا أيقونة ⇒ اسمها المختصر
    site = ""
    features = {}

    def pub(self, path):
        return None

    def get(self, path, key, sec, pas):
        return {"code": "ex-unsupported", "msg": f"{self.name}: لا تدعم هذه العملية بعد", "data": []}

    def post(self, path, payload, key, sec, pas):
        return {"code": "ex-unsupported", "msg": f"{self.name}: لا تدعم هذه العملية بعد", "data": []}

    def get_on(self, host, path, key, sec, pas):
        return self.get(path, key, sec, pas)

    def signed_hosts(self):
        return []

    def key_test(self, k, s, p, need_trade=False):
        return {"ok": False, "hosts": {}, "uid": "", "perm": "", "ip": "", "label": "", "usdt": None, "code": "ex-unsupported",
                "msg": f"فحص مفاتيح {self.name} غير متاح بعد", "warn": []}

    def engine_runner(self, b):
        """None = المحرك يكلّم المنصة مباشرة (OKX) · وإلا {"file": اسم المشغّل, "src": مصدره} — المحرك يعمل خلفه بلا تغيير"""
        return None

    def can(self, feat):
        return bool((self.features or {}).get(feat))

    def info(self):
        return {"id": self.id, "name": self.name, "short": self.short or self.name, "logo": self.logo, "site": self.site,
                "features": dict(self.features or {})}


class _ExOKX(ExchangeAdapter):
    """🔌 OKX — اللغة الأصلية: كل طلب يمر كما كان (لا ترجمة)"""
    id = "okx"
    name = "OKX"
    short = "OKX"
    logo = "https://www.okx.com/favicon.ico"
    site = "okx.com"
    features = {"trade": True, "passphrase": True, "earn_read": True, "earn_move": True, "bills": True, "fills": True,
                "amend": True, "ws": True, "uid": True}

    def pub(self, path):
        return _okx_pub(path)

    def get(self, path, key, sec, pas):
        return _okx_get_raw(path, key, sec, pas)

    def post(self, path, payload, key, sec, pas):
        return _okx_post_raw(path, payload, key, sec, pas)

    def get_on(self, host, path, key, sec, pas):
        return _okx_get_on_raw(host, path, key, sec, pas)

    def signed_hosts(self):
        return list(_OKX_SIGNED_HOSTS)

    def key_test(self, k, s, p, need_trade=False):
        return _okx_key_test(k, s, p, need_trade=need_trade)


EXCHANGES = {}


def ex_register(a):
    """🔌 منصة جديدة = مترجم واحد يُسجَّل هنا (المحركات واللوحة لا تتغير)"""
    EXCHANGES[str(a.id).lower()] = a
    _EX_KEYS["t"] = 0.0
    return a


_EX_KEYS = {"t": 0.0, "m": {}}


def ex_get(eid):
    return EXCHANGES.get(str(eid or "").strip().lower()) or EXCHANGES[EX_DEFAULT]


def ex_valid(eid):
    return str(eid or "").strip().lower() in EXCHANGES


def ex_list():
    return [a.info() for a in EXCHANGES.values()]


def _ex_keymap_reset():
    _EX_KEYS["t"] = 0.0


def _ex_keymap():
    """مفتاح API ⇒ منصته: المحافظ («exchange») ثم إعدادات البوتات — يُعاد بناؤه كل 30 ثانية (وبعد أي تعديل محفظة)"""
    now = time.time()
    if now - _EX_KEYS["t"] < 30.0:
        return _EX_KEYS["m"]
    m = {}
    try:
        for w in app_cfg().get("wallets") or []:
            a = str(w.get("api") or "").strip()
            if a:
                m[a] = str(w.get("exchange") or EX_DEFAULT).strip().lower()
    except Exception:
        pass
    try:
        for b in bot_dirs().values():
            c = b.get("cfg") or {}
            a = str(c.get("api_key") or "").strip()
            if a and c.get("exchange"):
                m.setdefault(a, str(c.get("exchange")).strip().lower())
    except Exception:
        pass
    _EX_KEYS.update(t=now, m=m)
    return m


def ex_id_of_key(key):
    k = str(key or "").strip()
    return (_ex_keymap().get(k) if k else None) or EX_DEFAULT


def ex_for_key(key):
    return ex_get(ex_id_of_key(key))


def ex_id_of_wallet(w):
    return str((w or {}).get("exchange") or EX_DEFAULT).strip().lower()


def ex_id_of_bot(b):
    c = (b or {}).get("cfg") if isinstance((b or {}).get("cfg"), dict) else (b or {})
    return str(c.get("exchange") or "").strip().lower() or ex_id_of_key(c.get("api_key"))


def _okx_get(path, key, sec, pas):
    """🔌 v3.36.83: طلب موقّع بلغة OKX ⇒ منصة هذا المفتاح (OKX: كما كان تماماً)"""
    return ex_for_key(key).get(path, key, sec, pas)


def _okx_post(path, payload, key, sec, pas):
    """🔌 v3.36.83: أمر موقّع بلغة OKX ⇒ منصة هذا المفتاح (OKX: كما كان — مضيف واحد · لا إعادة على ضياع الرد)"""
    return ex_for_key(key).post(path, payload, key, sec, pas)


def _okx_get_on(host, path, key, sec, pas):
    return ex_for_key(key).get_on(host, path, key, sec, pas)


def key_test(k, s, p, need_trade=False, ex=None):
    """🔌 v3.36.83: فحص المفتاح على منصته (المحفظة تقول أي منصة) — قراءة فقط"""
    return ex_get(ex or ex_id_of_key(k)).key_test(k, s, p, need_trade=need_trade)


ex_register(_ExOKX())
'''

R = [
    # ١ · الأصل يصير «مترجم OKX» (نفس الكود بالضبط تحت اسم ثانٍ)
    ('''def _okx_post(path, payload, key, sec, pas):
    """إرسال أمر موقّع — requests أولاً.''',
     '''def _okx_post_raw(path, payload, key, sec, pas):
    """إرسال أمر موقّع — requests أولاً.'''),
    ('''def _okx_get(path, key, sec, pas):
    """استعلام موقّع — requests أولاً (مثل بوتاتك) وعبر عدة مضيفات"""''',
     '''def _okx_get_raw(path, key, sec, pas):
    """استعلام موقّع — requests أولاً (مثل بوتاتك) وعبر عدة مضيفات"""'''),
    ('''def _okx_get_on(host, path, key, sec, pas):
    """🔑 v3.22.7: استعلام موقّع على مضيف محدّد (لفحص المفتاح مضيف مضيف)"""''',
     '''def _okx_get_on_raw(host, path, key, sec, pas):
    """🔑 v3.22.7: استعلام موقّع على مضيف محدّد (لفحص المفتاح مضيف مضيف)"""'''),
    ('''def key_test(k, s, p, need_trade=False):
    """🔑 v3.22.7: فحص مفتاح OKX على المضيفين العالميين — قراءة بس، ولا أمر:''',
     LAYER.lstrip("\n") + '''

def _okx_key_test(k, s, p, need_trade=False):
    """🔑 v3.22.7: فحص مفتاح OKX على المضيفين العالميين — قراءة بس، ولا أمر:'''),
    # ٢ · المحفظة تحمل منصتها · البوت يرثها
    ('''def wallet_keys(name):
    for w in app_cfg().get("wallets", []):
        if w.get("name") == name:
            return {"api_key": w.get("api", ""), "secret_key": w.get("sec", ""), "passphrase": w.get("pass", "")}
    return None''',
     '''def wallet_keys(name):
    for w in app_cfg().get("wallets", []):
        if w.get("name") == name:
            return {"api_key": w.get("api", ""), "secret_key": w.get("sec", ""), "passphrase": w.get("pass", ""),
                    "exchange": ex_id_of_wallet(w)}          # 🔌 v3.36.83: البوت يرث منصة محفظته
    return None'''),
    ('''    if data.get("op") == "add":
        n, a, s, p = (str(data.get(k, "")).strip() for k in ("name", "api", "sec", "pass"))
        if not (n and a and s and p):
            return {"ok": False, "msg": "اكتب الاسم والمفاتيح الثلاثة كاملة"}
        if any(w.get("name") == n for w in ws):
            return {"ok": False, "msg": "اسم المحفظة موجود — اختر اسماً آخر"}
        t = key_test(a, s, p)                     # 🔑 v3.22.7: OKX يرفض المفتاح صراحةً ⇒ ما ينحفظ (مع السبب والحل)
        if not t["ok"] and t["code"] in _OKX_AUTH_HINT:
            return {"ok": False, "msg": "لم تُضَف — رفضت OKX المفاتيح: " + t["msg"]}
        ws.append({"name": n, "api": a, "sec": s, "pass": p})
        save_json_atomic(APP_CFG, c)
        _m = f"➕ أُضيفت محفظة {n}"
        if t["ok"]:
            _m += " — ✅ قبلت OKX المفتاح"''',
     '''    if data.get("op") == "add":
        n, a, s, p = (str(data.get(k, "")).strip() for k in ("name", "api", "sec", "pass"))
        ex = str(data.get("exchange") or EX_DEFAULT).strip().lower()       # 🔌 v3.36.83: منصة المحفظة
        if not ex_valid(ex):
            return {"ok": False, "msg": "منصة غير معروفة"}
        _ad = ex_get(ex)
        if not (n and a and s and (p or not _ad.can("passphrase"))):
            return {"ok": False, "msg": "اكتب الاسم والمفاتيح الثلاثة كاملة" if _ad.can("passphrase") else "اكتب الاسم والمفتاحين كاملين"}
        if any(w.get("name") == n for w in ws):
            return {"ok": False, "msg": "اسم المحفظة موجود — اختر اسماً آخر"}
        t = key_test(a, s, p, ex=ex)              # 🔑 v3.22.7: المنصة ترفض المفتاح صراحةً ⇒ ما ينحفظ (مع السبب والحل)
        if not t["ok"] and t["code"] in _OKX_AUTH_HINT:
            return {"ok": False, "msg": f"لم تُضَف — رفضت {_ad.name} المفاتيح: " + t["msg"]}
        ws.append({"name": n, "api": a, "sec": s, "pass": p, "exchange": ex})
        save_json_atomic(APP_CFG, c)
        _ex_keymap_reset()
        _m = f"➕ أُضيفت محفظة {n} ({_ad.name})"
        if t["ok"]:
            _m += f" — ✅ قبلت {_ad.name} المفتاح"'''),
    ('''        c["wallets"] = [w for w in ws if w.get("name") != n]
        save_json_atomic(APP_CFG, c)
        return {"ok": True, "msg": f"❌ حُذفت محفظة {n}"}''',
     '''        c["wallets"] = [w for w in ws if w.get("name") != n]
        save_json_atomic(APP_CFG, c)
        _ex_keymap_reset()
        return {"ok": True, "msg": f"❌ حُذفت محفظة {n}"}'''),
    ('''        w = next((w for w in ws if w.get("name") == n), None)
        if w is None:
            return {"ok": False, "msg": "المحفظة غير موجودة"}
        t = key_test(a, s_, p_)
        if not t["ok"] and t["code"] in _OKX_AUTH_HINT:
            return {"ok": False, "msg": "لم تُحفظ — رفضت OKX المفاتيح الجديدة: " + t["msg"]}''',
     '''        w = next((w for w in ws if w.get("name") == n), None)
        if w is None:
            return {"ok": False, "msg": "المحفظة غير موجودة"}
        _ad = ex_get(ex_id_of_wallet(w))
        t = key_test(a, s_, p_, ex=_ad.id)
        if not t["ok"] and t["code"] in _OKX_AUTH_HINT:
            return {"ok": False, "msg": f"لم تُحفظ — رفضت {_ad.name} المفاتيح الجديدة: " + t["msg"]}'''),
    ('''        save_json_atomic(APP_CFG, c)
        if _old_w != _new_w:
            try:
                with _PF_LOCK:''',
     '''        save_json_atomic(APP_CFG, c)
        _ex_keymap_reset()
        if _old_w != _new_w:
            try:
                with _PF_LOCK:'''),
    ('''        _m = f"🔑 تحدّثت مفاتيح محفظة {n} (في مكانها)" + (f" · {_moved} مُراكِم انتقل معها" if _moved else "")
        if t["ok"]:
            _m += " — ✅ قبلتها OKX"''',
     '''        _m = f"🔑 تحدّثت مفاتيح محفظة {n} (في مكانها)" + (f" · {_moved} مُراكِم انتقل معها" if _moved else "")
        if t["ok"]:
            _m += f" — ✅ قبلتها {_ad.name}"'''),
    # ٣ · الإعدادات التي تقرؤها الصفحة: منصة كل محفظة + قائمة المنصات
    ('''                         "fx": WFX.get(w.get("name", "")), "earn": WEARN.get(w.get("name", "")), "acc": _cnt.get(_gd_wid(str(w.get("api") or "").strip()), 0) if w.get("api") else 0}''',
     '''                         "fx": WFX.get(w.get("name", "")), "earn": WEARN.get(w.get("name", "")), "acc": _cnt.get(_gd_wid(str(w.get("api") or "").strip()), 0) if w.get("api") else 0,
                         "ex": ex_id_of_wallet(w)}'''),
    # ٤ · المشغّل: بوت على منصة غير OKX ينطلق عبر مشغّل منصته (المحرك نفسه بلا تغيير)
    ('''    try:
        _one_write(b["dir"])                              # 🔒 v3.36.62: نسخة وحدة لكل مجلد (قفل نظام التشغيل)
    except Exception as _oe:
        log_f.close()
        return False, f"تعذّر كتابة مشغّل البوت: {type(_oe).__name__}"
    p = subprocess.Popen([PYTHON_EXE, "-u", os.path.join(os.path.abspath(b["dir"]), ONE_RUNNER)]
                         + ([DEMO_RUNNER, script, eng_script] if _demo else [script]), cwd=b["dir"], creationflags=flags,
                         stdout=log_f, stderr=log_f, env=env)''',
     '''    _exr = None
    if not _demo:                                         # 🔌 v3.36.83: منصة البوت — OKX يكلّمه المحرك مباشرة · غيرها عبر مشغّل منصته
        _ad = ex_get(ex_id_of_bot(b))
        if _ad.id != EX_DEFAULT:
            try:
                _exr = _ad.engine_runner(b)
            except Exception:
                _exr = None
            if not (_exr and _exr.get("file") and _exr.get("src")):
                log_f.close()
                return False, f"منصة {_ad.name} لا تشغّل البوتات بعد — لم ينطلق شيء"
            try:
                with open(os.path.join(b["dir"], _exr["file"]), "w", encoding="utf-8") as _xf:
                    _xf.write(_exr["src"])
            except Exception as _xe:
                log_f.close()
                return False, f"تعذّر كتابة مشغّل المنصة: {type(_xe).__name__}"
    try:
        _one_write(b["dir"])                              # 🔒 v3.36.62: نسخة وحدة لكل مجلد (قفل نظام التشغيل)
    except Exception as _oe:
        log_f.close()
        return False, f"تعذّر كتابة مشغّل البوت: {type(_oe).__name__}"
    p = subprocess.Popen([PYTHON_EXE, "-u", os.path.join(os.path.abspath(b["dir"]), ONE_RUNNER)]
                         + ([DEMO_RUNNER, script, eng_script] if _demo else ([_exr["file"], script, eng_script] if _exr else [script])),
                         cwd=b["dir"], creationflags=flags, stdout=log_f, stderr=log_f, env=env)'''),
    # ٥ · قائمة المنصات للصفحة
    ('''        if u.path == "/api/earn":                         # 🏦 v3.36.82: كرت Earn (قراءة فقط)''',
     '''        if u.path == "/api/exchanges":                    # 🔌 v3.36.83: المنصات المتاحة (الاسم · الأيقونة · ما تدعمه)
            return self._json({"ok": True, "exchanges": ex_list(), "default": EX_DEFAULT})
        if u.path == "/api/earn":                         # 🏦 v3.36.82: كرت Earn (قراءة فقط)'''),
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
        MINE = ("'_okx_get'", "'_okx_post'", "'_okx_get_on'", "'key_test'", "'_okx_get_raw'", "'_okx_post_raw'", "'_okx_get_on_raw'", "'_okx_key_test'", "'ex_")
        bad = [ln for ln in _o.getvalue().splitlines() if "undefined name" in ln or ("redefinition of unused" in ln and any(x in ln for x in MINE))]
        if bad:
            print("❌ pyflakes:", bad[:6]); sys.exit(1)
    except ImportError:
        pass
    open(p + ".tmp", "w", encoding="utf-8").write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R)} replacements · 🔌 the exchange layer (OKX = the first translator · requests go to each key's exchange) · {p}")
