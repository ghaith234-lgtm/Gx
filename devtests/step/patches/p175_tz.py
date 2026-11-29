# p175 — v3.36.85 🕐 the program's time zone (the owner 29-11: «البوت يحسب الساعات بالتوقيت العالمي اريده يحسب على الاختيار ضيف كل
#   الساعات بس يكون ما يسوي مشاكل»):
#   · WHY: the program follows the machine's clock — a server set to world time ⇒ «19:00» of the periodic bot is 19:00 world time, and the
#     log, the notices and the start of «today» are all in world time
#   · ⚙️ «🕐 توقيت البرنامج»: every zone of the world (−12:00 … +14:00 with the half and quarter hours), each with cities · «توقيت الجهاز»
#     (as before) stays the default · a FIXED offset — no summer/winter jump by itself (no double hour, no missing hour)
#   · ONE clock for everything: the dashboard (from the first line of its run · at once on a Linux server) and every engine it starts
#     (they inherit it) · an engine already running follows within seconds: its one-copy runner (written by the dashboard, not the engine)
#     reads Holy_TZ.txt — the engines themselves are not touched · what follows it: the periodic bot's and the value path's hour, the
#     log and notice times, the start of «today» in profits and reports, the end of the Earn day
#   · stored moments do not move (the next order of a periodic bot keeps its exact moment; the ones after it use the new zone)
#   python3 devtests/step/patches/p175_tz.py Holy_Dashboard.pyw
import os, sys

BOOT = '''
# 🕐 v3.36.85: توقيت البرنامج — فارق ثابت عن التوقيت العالمي (بلا تغيير صيفي/شتوي) · يُطبَّق من أول سطر بالتشغيل قبل أي قراءة للوقت ·
#    كل محرك تشغّله اللوحة يرثه · المحرك الذي يعمل يتبع Holy_TZ.txt عبر مشغّله (المحركات نفسها لا تُلمس)
TZ_FILE = os.path.join(ROOT, "Holy_TZ.txt")
_TZ0 = os.environ.get("TZ")                               # توقيت الجهاز كما بدأ التشغيل


def tz_posix(mins):
    """فارق بالدقائق شرق التوقيت العالمي ⇒ نص TZ (لينكس وويندوز): +180 ⇒ «HTZ-3» · +330 ⇒ «HTZ-5:30» · −570 ⇒ «HTZ+9:30»"""
    m = int(mins)
    s = "-" if m > 0 else "+"
    h, mi = divmod(abs(m), 60)
    return f"HTZ{s}{h}" + (f":{mi:02d}" if mi else "")


def _tz_set(posix):
    if posix:
        os.environ["TZ"] = posix
    elif _TZ0 is None:
        os.environ.pop("TZ", None)
    else:
        os.environ["TZ"] = _TZ0
    try:
        time.tzset()
    except AttributeError:
        pass                                              # ويندوز: يُطبَّق من أول التشغيل فقط


def _tz_boot():
    os.environ["HOLY_TZ_FILE"] = TZ_FILE                  # مشغّل المحرك يقرأ منه
    os.environ["HOLY_TZ0"] = _TZ0 or ""
    try:
        m = json.load(open(APP_CFG, encoding="utf-8")).get("tz_min")
    except Exception:
        m = None
    try:
        p = tz_posix(m) if m is not None and -720 <= int(m) <= 840 else ""
    except Exception:
        p = ""
    _tz_set(p)
    try:
        if (open(TZ_FILE, encoding="utf-8").read().strip() if os.path.exists(TZ_FILE) else "") != p:
            with open(TZ_FILE + ".tmp", "w", encoding="utf-8") as f:
                f.write(p)
            os.replace(TZ_FILE + ".tmp", TZ_FILE)
    except Exception:
        pass


_tz_boot()
'''

TZ_FN = '''

# 🕐 v3.36.85: كل مناطق العالم (فارق ثابت) — يختار المالك من ⚙️
TZ_ZONES = ((-720, "جزيرة بيكر"), (-660, "ساموا الأمريكية"), (-600, "هاواي"), (-570, "جزر ماركيساس"), (-540, "ألاسكا"),
            (-480, "لوس أنجلوس"), (-420, "دنفر"), (-360, "مكسيكو سيتي · شيكاغو"), (-300, "نيويورك · بوغوتا · ليما"),
            (-240, "كاراكاس · سانتو دومينغو"), (-210, "نيوفاوندلاند"), (-180, "ساو باولو · بوينس آيرس"), (-120, "جورجيا الجنوبية"),
            (-60, "جزر الأزور · الرأس الأخضر"), (0, "التوقيت العالمي · لندن · لشبونة · داكار"), (60, "باريس · برلين · الجزائر · تونس · لاغوس"),
            (120, "طرابلس · الخرطوم · جوهانسبرغ · أثينا"), (180, "بغداد · الرياض · الكويت · الدوحة · عمّان · دمشق · إسطنبول · موسكو"),
            (210, "طهران"), (240, "دبي · مسقط · باكو"), (270, "كابل"), (300, "كراتشي · طشقند"), (330, "نيودلهي · كولومبو"), (345, "كاتماندو"),
            (360, "دكا · ألماتي"), (390, "يانغون"), (420, "بانكوك · جاكرتا · هانوي"), (480, "سنغافورة · كوالالمبور · بكين · مانيلا"),
            (525, "يوكلا"), (540, "طوكيو · سيول"), (570, "داروين"), (600, "بريزبن · غوام"), (630, "جزيرة لورد هاو"), (660, "نوميا · جزر سليمان"),
            (720, "فيجي · كامتشاتكا"), (765, "جزر تشاتام"), (780, "تونغا · ساموا"), (840, "كيريباتي (جزر لاين)"))
_TZ_MINS = {m for m, _ in TZ_ZONES}


def tz_label(mins):
    if mins is None:
        return "توقيت الجهاز"
    m = int(mins)
    h, mi = divmod(abs(m), 60)
    return f"UTC{'+' if m >= 0 else '−'}{h:02d}:{mi:02d}"


_TZ_OLD = {"t": 0.0, "v": []}


def _tz_old_runners():
    """البوتات التي تعمل الآن بمشغّل أقدم من v3.36.85 (لا يتبع تغيير التوقيت وهو يعمل) — تتبعه بعد إعادة تشغيلها مرة واحدة"""
    now = time.time()
    if now - _TZ_OLD["t"] < 60:
        return _TZ_OLD["v"]
    out = []
    for b in bot_dirs().values():
        try:
            if _one_held(b["dir"]) and open(os.path.join(b["dir"], ONE_RUNNER), encoding="utf-8").read() != _ONE_SRC:
                out.append(b["symbol"])
        except Exception:
            continue
    _TZ_OLD.update(t=now, v=out)
    return out


def tz_view():
    m = app_cfg().get("tz_min")
    try:
        m = int(m) if m is not None else None
    except Exception:
        m = None
    return {"min": m, "label": tz_label(m), "now": datetime.now().strftime("%Y-%m-%d %H:%M"), "live": hasattr(time, "tzset"),
            "old": _safe(_tz_old_runners, default=[]) or []}


def tz_do(data):
    """🕐 حفظ توقيت البرنامج — «min» فارق بالدقائق من القائمة · null = توقيت الجهاز"""
    v = data.get("min")
    if v in (None, "", "machine"):
        m = None
    else:
        try:
            m = int(v)
        except Exception:
            return {"ok": False, "msg": "توقيت غير معروف"}
        if m not in _TZ_MINS:
            return {"ok": False, "msg": "توقيت غير معروف"}
    c = app_cfg()
    if m is None:
        c.pop("tz_min", None)
    else:
        c["tz_min"] = m
    save_app_cfg(c)
    p = tz_posix(m) if m is not None else ""
    try:
        with open(TZ_FILE + ".tmp", "w", encoding="utf-8") as f:
            f.write(p)
        os.replace(TZ_FILE + ".tmp", TZ_FILE)
    except Exception:
        return {"ok": False, "msg": "تعذّر حفظ التوقيت"}
    _tz_set(p)
    _TZ_OLD["t"] = 0.0
    v = tz_view()
    live = v["live"]
    return {"ok": True, "tz": v, "msg": f"🕐 توقيت البرنامج: {tz_label(m)} — الساعة فيه الآن {v['now'][11:]}"
            + ("" if live else " · يُطبَّق كاملاً بعد إعادة تشغيل البرنامج والبوتات")}
'''

RUNNER_OLD = '''    sys.argv = sys.argv[1:]
    sys.path.insert(0, os.getcwd())
    runpy.run_path(sys.argv[0], run_name="__main__")
"""'''
RUNNER_NEW = '''    _tz_follow()
    sys.argv = sys.argv[1:]
    sys.path.insert(0, os.getcwd())
    runpy.run_path(sys.argv[0], run_name="__main__")
"""'''
RUNNER_FN_OLD = '''if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    f = open(".holy_run.lock", "a+")'''
RUNNER_FN_NEW = '''def _tz_follow():
    # the program's time zone (Holy_TZ.txt, written by the dashboard): followed while the engine runs — one small file read every
    # 10 seconds · Linux/macOS only (Windows takes it at the next start) · the engine itself is not touched
    tf = os.environ.get("HOLY_TZ_FILE") or ""
    if not tf or not hasattr(time, "tzset"):
        return
    t0 = os.environ.get("HOLY_TZ0") or ""

    def run():
        while True:
            try:
                v = (open(tf, encoding="utf-8").read().strip() if os.path.exists(tf) else "") or t0
                if v != (os.environ.get("TZ") or ""):
                    if v:
                        os.environ["TZ"] = v
                    else:
                        os.environ.pop("TZ", None)
                    time.tzset()
            except Exception:
                pass
            time.sleep(10)
    import threading
    threading.Thread(target=run, name="holy-tz", daemon=True).start()

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    f = open(".holy_run.lock", "a+")'''

R = [
    ('''DASH_CFG = os.path.join(ROOT, "dashboard_config.json")   # اختياري: pin/port''',
     '''DASH_CFG = os.path.join(ROOT, "dashboard_config.json")   # اختياري: pin/port''' + BOOT.rstrip("\n")),
    ('''def _one_write(d):''', TZ_FN.lstrip("\n") + '''

def _one_write(d):'''),
    (RUNNER_OLD, RUNNER_NEW),
    (RUNNER_FN_OLD, RUNNER_FN_NEW),
    ('''"boot": boot_enabled(), "srv_os": os.name,''', '''"boot": boot_enabled(), "srv_os": os.name, "tz": _safe(tz_view, default=None),'''),
    ('''        if path == "/api/earn":                           # 🏦 v3.36.82: إعدادات كرت Earn والفتات (لا أوامر)''',
     '''        if path == "/api/tz":                             # 🕐 v3.36.85: توقيت البرنامج
            try:
                return self._json(tz_do(data))
            except Exception as ex:
                return self._json({"ok": False, "msg": f"تعذّر: {type(ex).__name__}"})
        if path == "/api/earn":                           # 🏦 v3.36.82: إعدادات كرت Earn والفتات (لا أوامر)'''),
    # ⚙️ صف التوقيت
    ('''   ${G('🔊 الأصوات — لهذا الجهاز',''',
     '''   ${G('🕐 التوقيت',X('tz','🕐','توقيت البرنامج',gEsc(((d.tz||{}).label)||'توقيت الجهاز'),tzBody(d.tz||{})))}
   ${G('🔊 الأصوات — لهذا الجهاز','''),
    ('''function stTog(k){''',
     '''/* 🕐 v3.36.85: توقيت البرنامج — كل مناطق العالم (فارق ثابت) */
const TZS=[[-720,'جزيرة بيكر'],[-660,'ساموا الأمريكية'],[-600,'هاواي'],[-570,'جزر ماركيساس'],[-540,'ألاسكا'],[-480,'لوس أنجلوس'],[-420,'دنفر'],
  [-360,'مكسيكو سيتي · شيكاغو'],[-300,'نيويورك · بوغوتا · ليما'],[-240,'كاراكاس · سانتو دومينغو'],[-210,'نيوفاوندلاند'],[-180,'ساو باولو · بوينس آيرس'],
  [-120,'جورجيا الجنوبية'],[-60,'جزر الأزور · الرأس الأخضر'],[0,'التوقيت العالمي · لندن · لشبونة · داكار'],[60,'باريس · برلين · الجزائر · تونس · لاغوس'],
  [120,'طرابلس · الخرطوم · جوهانسبرغ · أثينا'],[180,'بغداد · الرياض · الكويت · الدوحة · عمّان · دمشق · إسطنبول · موسكو'],[210,'طهران'],[240,'دبي · مسقط · باكو'],
  [270,'كابل'],[300,'كراتشي · طشقند'],[330,'نيودلهي · كولومبو'],[345,'كاتماندو'],[360,'دكا · ألماتي'],[390,'يانغون'],[420,'بانكوك · جاكرتا · هانوي'],
  [480,'سنغافورة · كوالالمبور · بكين · مانيلا'],[525,'يوكلا'],[540,'طوكيو · سيول'],[570,'داروين'],[600,'بريزبن · غوام'],[630,'جزيرة لورد هاو'],
  [660,'نوميا · جزر سليمان'],[720,'فيجي · كامتشاتكا'],[765,'جزر تشاتام'],[780,'تونغا · ساموا'],[840,'كيريباتي (جزر لاين)']];
function tzL(m){const a=Math.abs(m),h=Math.floor(a/60),mi=a%60;return `UTC${m>=0?'+':'−'}${String(h).padStart(2,'0')}:${String(mi).padStart(2,'0')}`}
function tzBody(z){const cur=z.min==null?'':String(z.min);
  return `<div class="snote">مواعيد البوت الدوري ومسار القيمة (الساعة التي تكتبها عند النشر) · أوقات السجل والإشعارات · بداية «اليوم» في الأرباح والتقارير ·
    نهاية يوم Earn — كلها بهذا التوقيت. فارق ثابت: لا يتغيّر صيفاً ولا شتاءً من نفسه (بلا ساعة مكررة ولا ساعة ناقصة)؛ البلد الذي يغيّر ساعته صيفاً يختار الفارق الجديد هنا.</div>
   <div class="pollrow" style="align-items:center"><select id="tzSel" style="max-width:100%;font:inherit">
    <option value=""${cur===''?' selected':''}>توقيت الجهاز (كما هو)</option>${TZS.map(x=>`<option value="${x[0]}"${cur===String(x[0])?' selected':''}>${tzL(x[0])} — ${x[1]}</option>`).join('')}</select>
    <button type="button" onclick="tzSave()">💾 حفظ</button></div>
   <div class="snote">الساعة الآن في البرنامج: <b class="num" dir="ltr">${gEsc(z.now||'—')}</b>${z.live===false?' · على ويندوز يُطبَّق كاملاً بعد إعادة تشغيل البرنامج والبوتات':''}
    ${(z.old||[]).length?`<br>⚠️ بوتات تعمل منذ ما قبل هذا الإصدار تتبع التوقيت بعد إعادة تشغيلها مرة واحدة: ${(z.old||[]).map(gEsc).join(' · ')}`:''}
    <br>الموعد القادم المحفوظ لبوت دوري لا يتحرك (لحظته نفسها) — المواعيد التي بعده بالتوقيت الجديد.</div>`}
async function tzSave(){const v=($('#tzSel')||{}).value;try{const r=await api('/api/tz',{min:v===''?null:+v});toast(r.msg,r.ok);
  if(r.ok&&DATA)DATA.tz=r.tz}catch(e){}openSettings()}
function stTog(k){'''),
    ('''<label>🕘 الساعة (للأيام)</label><input id="vd_at" type="time"''',
     '''<label>🕘 الساعة (للأيام) — بتوقيت البرنامج</label><input id="vd_at" type="time"'''),
    ('''<label>🕘 الساعة (للأيام والأشهر)</label><input id="rd_at" type="time"''',
     '''<label>🕘 الساعة (للأيام والأشهر) — بتوقيت البرنامج</label><input id="rd_at" type="time"'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    compile(s, p, "exec")
    _k = s.index('_ONE_SRC = r"""') + len('_ONE_SRC = r"""')
    compile(s[_k:s.index('"""', _k)], "holy_one.py", "exec")      # the runner itself compiles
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
    print(f"✅ {len(R)} replacements · 🕐 the program's time zone: every zone of the world, fixed offset · the dashboard and every engine on one clock · {p}")
