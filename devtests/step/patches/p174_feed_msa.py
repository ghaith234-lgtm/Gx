# p174 — v3.36.85 🔔 the notices (the owner 29-11, with a screenshot of the 🔔 window after deleting the XLM hybrid bot: old
#   «⚡ البوت الدوري انطلق» notices of SUI and XRP from 21–22 November came out as new, above the new ones, with dialect words —
#   «عند ايقاف بوت الهجين خرجت لي هذه الاشعارات افحصها وصلحها واذا اكو مشاكل مشابهة صلحها»):
#   · THE CAUSE: the 🔔 list is the 60 newest lines of all the bots · deleting a bot takes its lines out ⇒ older lines of the other bots
#     enter the 60 · the page took every line it had not seen as new (top of the list · sound · toast) — the same happened when a hidden
#     line came back (the dollar-outage filter closing)
#   · THE FIX: the server gives every line a number the first time it sees it among ALL the candidates (before the cut to 60 and before
#     hiding) and the highest number given so far · the page counts as new only a number above the highest it was told · a line that
#     only moved into the list (or was hidden and shows now) keeps its old number ⇒ never new · a new run of the server = a new starting
#     point (its first read is number 0)
#   · THE WORDS: the engines write their log lines in the dialect (the engines are not touched) ⇒ the dashboard shows them in MSA
#     where the customer sees them: 🔔 · 📜 the bot's log · the card's last line — the file and everything that reads it (profit, guard,
#     health) keep the engine's own words
#   python3 devtests/step/patches/p174_feed_msa.py Holy_Dashboard.pyw
import os, sys

MSA = '''

# 🗣️ v3.36.85: أسطر المحركات تُعرض بالفصحى حيث يراها الزبون (🔔 · 📜 سجل البوت · آخر سطر بالكرت) — المحرك وملف السجل كما هما
#    (الأرباح والرقابة والصحة تقرأ الملف نفسه بكلماته) · الأطول أولاً · كلمة كاملة فقط (لا داخل كلمة أخرى)
_ENG_MSA = (
    ("على حدا", "على حدة"), ("ما نفّذ بالمنصة", "لم يُنفَّذ في المنصة"), ("ما يكفي", "لا يكفي"), ("ما انرسل ثاني", "لم يُرسل مرة ثانية"),
    ("ما وصلها", "لم يصلها"), ("ما انسحب شي", "لم يُسحب شيء"), ("ما بقت", "لم تبقَ"), ("ما تنلغى", "لا تُلغى"), ("ما تشتري", "لا تشتري"),
    ("ما كو", "لا يوجد"), ("بالموعد الجاي", "في الموعد القادم"), ("لحد ما يرجع", "حتى يعود"), ("أمر وحد هسه بداله", "أمر واحد الآن بدلاً منه"), ("ويطلع ويّا", "ويخرج مع"),
    ("ولما يرجع", "وعندما يعود"), ("لما يرجع", "عندما يعود"), ("الدرع اشتغل", "الدرع بدأ العمل"),
    ("الجاي", "القادم"), ("الفايتة", "الفائتة"), ("رجعت", "عادت"), ("يرجع", "يعود"), ("ترجع", "تعود"), ("رجع", "عاد"),
    ("يكمّل", "يُكمل"), ("كمّل", "أكمل"), ("انلغى", "أُلغي"), ("تنلغى", "تُلغى"), ("ينرسل", "يُرسل"), ("انرسل", "أُرسل"),
    ("انحسم", "حُسم"), ("انحذف", "حُذف"), ("ينحسب", "يُحسب"), ("يبدي", "يبدأ"), ("شغّالة", "تعمل"), ("شغّال", "يعمل"),
    ("اشتغل", "عمل"), ("تشتغل", "تعمل"), ("مطفي", "مطفأ"), ("أوطى", "أدنى"), ("برّه", "خارج"), ("هسه", "الآن"), ("بداله", "بدلاً منه"),
    ("وحد", "واحد"), ("خلصت", "انتهت"), ("بيها", "بها"), ("بيه", "به"), ("صار", "أصبح"), ("بقت", "بقيت"), ("ويّا", "مع"),
    ("لحد", "حتى"), ("شي", "شيء"), ("ماركت", "بسعر السوق"), ("ولما", "وعندما"), ("لما", "عندما"),
)
_ENG_MSA_RX = re.compile(r"(?<![\\u0621-\\u064A\\w])(" + "|".join(re.escape(a) for a, _ in _ENG_MSA) + r")(?![\\u0621-\\u064A\\w])")
_ENG_MSA_D = dict(_ENG_MSA)
_ENG_MSA_N = re.compile(r"(\\d+) بيعة(?![\\u0621-\\u064A])")


def eng_msa(s):
    """🗣️ سطر محرك ⇒ فصحى للعرض فقط (لا يغيّر الملف ولا ما يقرؤه)"""
    if not s or not isinstance(s, str):
        return s
    try:
        return _ENG_MSA_N.sub(r"\\1 بيعات", _ENG_MSA_RX.sub(lambda m: _ENG_MSA_D.get(m.group(1), m.group(1)), s))
    except Exception:
        return s


def history_view(d, limit=200):
    """📜 سجل البوت للعرض: نفس `history_of` بأسطر فصحى"""
    return [dict(e, msg=eng_msa(e.get("msg"))) if isinstance(e, dict) and e.get("msg") else e for e in history_of(d, limit)]
'''

FEED_A = "def feed_all(limit=60):\n"
FEED_B = "def series_of(d):"
FEED_NEW = '''_FEED_REG = {"seq": 0, "keys": {}, "boot": f"{int(time.time())}-{os.getpid()}-{os.urandom(3).hex()}", "init": False}
_FEED_LOCK = threading.Lock()


def _feed_number(reg):
    """🔔 v3.36.85: رقم أول ظهور لكل سطر بين **كل** المرشّحين (قبل قصّ الستين وقبل الإخفاء) — حذف بوت يُخرج أسطره من القائمة فتدخلها
    أسطر أقدم لبوتات أخرى: تحمل أرقامها القديمة فلا تُعرض جديدة · أول قراءة بعد تشغيل اللوحة = نقطة البداية (صفر)"""
    now = time.time()
    with _FEED_LOCK:
        R = _FEED_REG
        K = R["keys"]
        for it, k in reg:
            v = K.get(k)
            if v is None:
                if R["init"]:
                    R["seq"] += 1
                    v = [R["seq"], now]
                else:
                    v = [0, now]
                K[k] = v
            else:
                v[1] = now
            it["n"] = v[0]
            it["b"] = R["boot"]
        for it, _k in reg:
            it["m"] = R["seq"]                           # أكبر رقم أعطته اللوحة (حتى لسطر مخفي) ⇒ سطر يظهر لاحقاً لا يُعدّ جديداً
        R["init"] = True
        if len(K) > 4000:
            cut = now - 86400
            for k in [k for k, v in K.items() if v[1] < cut]:
                K.pop(k, None)


def feed_all(limit=60):
    """يدمج آخر الأحداث عبر كل البوتات، مرتّبة بالأحدث — لمركز الإشعارات الداخلي ·
    🔔 v3.36.85: كل سطر برقم أول ظهوره (`n`) وتشغيل اللوحة (`b`) — الصفحة تعدّ جديداً ما رقمه أكبر مما رأت فقط"""
    out, reg = [], []
    for b in bot_dirs().values():
        if b["cfg"].get("is_demo"):
            continue  # الديمو معزول — لا يظهر بالإشعارات
        base = b["symbol"].split("-")[0]
        _, hp, _ = paths_of(b)
        _dr = os.path.relpath(b["dir"], ROOT)
        for e in (load_json(hp) or [])[:25]:
            if isinstance(e, dict) and e.get("msg"):
                it = {"sym": b["symbol"], "base": base, "time": e.get("time", ""), "msg": e.get("msg", ""), "dir": _dr}
                reg.append((it, f"{_dr}|{it['time']}|{it['msg']}"))   # يُرقَّم حتى لو أُخفي الآن (لو ظهر لاحقاً لا يُعدّ جديداً)
                if any(x in str(e.get("msg")) for x in _FEED_SKIP) or _cut_line(e):   # 🔌 v3.36.49: ولا أسطر الانقطاع
                    continue                            # 🔕 v3.21.10 (ب٣٠): سطر عبور/حجز الإيقاف — إشعاره «📦 عبر N درجة» يطلع مرة وحدة من اللوحة
                if _CW_LOWQ and b["symbol"].split("-")[-1] in _CW_LOWQ and any(x in str(e.get("msg")) for x in _CW_FEED):
                    continue                            # 💵 v3.36.44: رسالة نفاد الدولار مفتوحة ⇒ أسطر «ما يكفي» المكررة تبقى بسجل البوت
                out.append(it)
    # 🪙 أحداث المُراكِمات (شراء · بيع · ترحيل · سحب)
    try:
        _st = acc_state()
        for _a in acc_cfgs():
            _e = _st.get(_a["id"]) or {}
            _nm = _a.get("name") or _a.get("symbol")
            _bs = str(_a.get("symbol", "")).split("-")[0]
            _sy = _a.get("symbol", "")
            def _add(lst, fmt, n=8):
                for _x in (lst or [])[:n]:
                    try:
                        it = {"sym": _sy, "base": _bs, "time": datetime.fromtimestamp(_x["ts"]).strftime("%Y-%m-%d %H:%M:%S"),
                              "msg": fmt(_x), "acc": True}
                        reg.append((it, f"acc|{_a['id']}|{it['time']}|{it['msg']}"))
                        out.append(it)
                    except Exception:
                        pass
            _add(_e.get("buys"), lambda x: (f"🪙 [{_nm}] شراء {x['qty']} {_bs} بـ {x['usd']}$ "
                                            f"@ {x['px']} ({x.get('why','آلي')})"))
            _add(_e.get("sells"), lambda x: (f"💰 [{_nm}] بيع {x['qty']} {_bs} بـ {x['usd']}$ "
                                             f"@ {x['px']} · ربح {x.get('profit',0):+.2f}$"))
            _add(_e.get("moves"), lambda x: f"📦 [{_nm}] نُقل {x['usd']}$ للمتراكم ({x.get('why','')})", 5)
            _add(_e.get("wlog"), lambda x: f"📤 [{_nm}] تحوّل {x['usd']}$ من المتراكم للصندوق النهائي", 5)
            _add(_e.get("cout"), lambda x: f"📤 [{_nm}] تحوّل {x['qty']} {_bs} من المخزون للصندوق النهائي", 5)
    except Exception:
        pass
    for e in list(DASH_EVENTS):                          # 📦 v3.21.1: إشعارات اللوحة نفسها (عبور درجات الإيقاف)
        it = dict(e)
        reg.append((it, f"dash|{it.get('sym', '')}|{it.get('time', '')}|{it.get('msg', '')}"))
        out.append(it)
    _safe(_feed_number, reg, default=None)
    for it in out:
        if it.get("dir"):
            it["msg"] = eng_msa(it["msg"])               # 🗣️ سطر المحرك بالفصحى (بعد الترقيم — المفتاح هو السطر نفسه)
    out.sort(key=lambda x: x.get("time", ""), reverse=True)
    return out[:limit]

'''

R = [
    ('''def history_of(d, limit=200):''', MSA.lstrip("\n") + '''

def history_of(d, limit=200):'''),
    ('''            return self._json(history_of(q.get("dir", [""])[0]))''',
     '''            return self._json(history_view(q.get("dir", [""])[0]))       # 🗣️ v3.36.85: بالفصحى للعرض'''),
    ('''"eng_old": _eng_old(b), "last_event": last_event,''',
     '''"eng_old": _eng_old(b), "last_event": eng_msa(last_event),'''),
    # الصفحة: الجديد = رقم أكبر مما رأت (لا «سطر لم أره»)
    ('''let NOTIFS=[],NSEEN=new Set(),npOpen=false,npReady=false;''',
     '''let NOTIFS=[],NSEEN=new Set(),npOpen=false,npReady=false,NBOOT=null,NMAXN=0;   // 🔔 v3.36.85: تشغيل اللوحة · أكبر رقم رأته الصفحة'''),
    ('''        NOTIFS=feed.slice(0,NOTIF_MAX).map(e=>({...e,seen:true}));
        feed.forEach(e=>NSEEN.add((e.time||'')+e.msg));
        npReady=true;renderNotif();''',
     '''        NOTIFS=feed.slice(0,NOTIF_MAX).map(e=>({...e,seen:true}));
        feed.forEach(e=>{NSEEN.add((e.time||'')+e.msg);if(e.b)NBOOT=e.b;NMAXN=Math.max(NMAXN,+e.n||0,+e.m||0)});
        npReady=true;renderNotif();'''),
    ('''        let fresh=0;
        // الأحدث أولاً؛ نمر عكسياً لإضافتها بالترتيب الصحيح
        for(let i=feed.length-1;i>=0;i--){const e=feed[i];const k=(e.time||'')+e.msg;
          if(!NSEEN.has(k)){NSEEN.add(k);NOTIFS.unshift({...e,seen:npOpen});fresh++}}''',
     '''        let fresh=0;
        // 🔔 v3.36.85: جديد = رقمه أكبر مما رأت — سطر قديم دخل القائمة لأن غيره خرج منها (حذف بوت) يبقى قديماً · تشغيل جديد للوحة ⇒ يبدأ العد
        const bt=(feed.find(e=>e.b)||{}).b;if(bt&&bt!==NBOOT){NBOOT=bt;NMAXN=0}
        let mx=NMAXN;
        // الأحدث أولاً؛ نمر عكسياً لإضافتها بالترتيب الصحيح
        for(let i=feed.length-1;i>=0;i--){const e=feed[i];const k=(e.time||'')+e.msg,nw=e.n==null?!NSEEN.has(k):(+e.n>NMAXN&&!NSEEN.has(k));
          NSEEN.add(k);mx=Math.max(mx,+e.n||0,+e.m||0);
          if(nw){NOTIFS.unshift({...e,seen:npOpen});fresh++}}
        NMAXN=mx;'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    if s.count(FEED_A) != 1:
        print("❌ feed_all start not found once — nothing written"); sys.exit(1)
    i = s.index(FEED_A)
    j = s.index(FEED_B, i)
    s = s[:i] + FEED_NEW + s[j:]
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
    print(f"✅ {len(R) + 1} replacements · 🔔 every line numbered at its first sight (a line that only moved into the list is not new) · engine lines in MSA where shown · {p}")
