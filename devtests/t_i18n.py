# 🌐 v3.38.0 — the English dictionary keeps up with the page (no browser · seconds)
#   ① every Arabic text the page carries (HTML · JS strings and templates · attributes · the server's «msg» replies) has an English
#      entry — a new text without one fails here: `python3 devtests/tools/i18n.py missing -o new.json` ⇒ translate ⇒ `… merge tr.json`
#   ② every entry: English (no Arabic letter) · not empty · the same number of {} holes as its key (or numbered {0}{1} to reorder)
#   ③ the keys are canonical (whitespace · Latin runs ⇒ {} · no bidi marks) — what the page's translator looks up
#   ④ the server: English is the default · HOLY_LANG wins · the English page is left-to-right with the dictionary before the translator,
#      the Arabic page is untouched · /api/lang accepts only «en» / «ar»
#   python3 devtests/t_i18n.py [Holy_Dashboard.pyw] [-q]
import importlib.util, json, os, re, sys, tempfile

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "tools"))
import i18n                                         # noqa: E402

Q = "-q" in sys.argv
DASH = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("-")), os.path.join(H, "..", "Holy_Dashboard.pyw")))
res = []


def ok(name, cond, det=""):
    res.append(bool(cond))
    if not Q or not cond:
        print(("✅ " if cond else "❌ ") + name + ("" if cond else f" — {str(det)[:1500]}"), flush=True)


_, _, _, D = i18n.load_dict(DASH)
K = i18n.collect(DASH)
miss = sorted(k for k in K if k not in D)
ok(f"① every text of the page has its English ({len(K)} texts · dictionary {len(D)})", not miss,
   f"{len(miss)} missing: " + " | ".join(m[:80] for m in miss[:12]))
bad = []
for k, v in D.items():
    if not isinstance(v, str) or not v.strip():
        bad.append(("empty", k)); continue
    if i18n.AR.search(v):
        bad.append(("Arabic", k)); continue
    nh = len(re.findall(r"\{\d*\}", v))
    if nh != i18n.holes(k) and not (i18n.holes(k) and re.search(r"\{\d+\}", v)):
        bad.append((f"holes {i18n.holes(k)}≠{nh}", k))
ok("② every entry is English · not empty · the same {} holes as its key", not bad, bad[:12])
nc = [k for k in D if i18n.canon(k)[0] != k]
ok("③ every key is canonical (what the translator looks up)", not nc, nc[:12])

# ④ the server side — load the dashboard as a module (its __main__ does not run) in an empty folder
os.environ.pop("HOLY_LANG", None)
tmp = tempfile.mkdtemp(prefix="t_i18n_")
cwd = os.getcwd(); os.chdir(tmp)
try:
    spec = importlib.util.spec_from_loader("hd_i18n", loader=None)
    m = importlib.util.module_from_spec(spec)
    m.__file__ = os.path.join(tmp, "Holy_Dashboard.pyw")
    exec(compile(open(DASH, encoding="utf-8").read(), DASH, "exec"), m.__dict__)
    m.app_cfg = lambda: {}
    ok("④ English is the default (no setting · no HOLY_LANG)", m.ui_lang() == "en", m.ui_lang())
    m.app_cfg = lambda: {"lang": "ar"}
    ok("④ the saved choice wins («ar» in the settings)", m.ui_lang() == "ar", m.ui_lang())
    os.environ["HOLY_LANG"] = "en"
    ok("④ HOLY_LANG wins over the saved choice", m.ui_lang() == "en", m.ui_lang())
    os.environ.pop("HOLY_LANG", None)
    page = m.HTML_PAGE
    en, ar = m._lang_html(page, "en"), m._lang_html(page, "ar")
    ok("④ the English page: lang=en dir=ltr · the dictionary script before the translator · right ⇒ left alignment",
       '<html lang="en" dir="ltr"' in en[:400] and "/i18n/en.js?v=" in en and en.index('src="/i18n/en.js') < en.index("W.HLANG")
       and "text-align:right" not in en and "toLocaleString('ar'" not in en)
    ok("④ the Arabic page is the source as it is (no dictionary · right-to-left)",
       '<html lang="ar" dir="rtl"' in ar[:400] and 'src="/i18n/en.js' not in ar and "<!--I18N_DICT-->" not in ar and ar.count("text-align:right") == page.count("text-align:right"))
    lg_en, lg_ar = m._lang_html(m.LOGIN_PAGE, "en"), m._lang_html(m.LOGIN_PAGE, "ar")
    ok("④ the login page: English carries the dictionary and the page's translator · Arabic is the source as it is",
       '<html lang="en" dir="ltr"' in lg_en[:200] and 'src="/i18n/en.js' in lg_en and "W.HLANG" in lg_en
       and lg_en.index('src="/i18n/en.js') < lg_en.index("W.HLANG") and "W.HLANG" not in lg_ar and "<!--I18N_DICT-->" not in lg_ar)
    raw = m.i18n_js()["js"]
    ok("④ /i18n/en.js carries the whole dictionary", raw.startswith(b"window.I18N=") and len(json.loads(raw[12:-1].decode("utf-8"))) == len(D),
       raw[:60])
    saved = {}
    m.app_cfg = lambda: {}
    m.save_app_cfg = lambda c: saved.update(c)
    r1, r2 = m.lang_do({"lang": "xx"}), m.lang_do({"lang": "ar"})
    ok("④ /api/lang: only «en» / «ar» (an unknown language is refused · «ar» is saved)",
       not r1.get("ok") and r2.get("ok") and saved.get("lang") == "ar", (r1, r2, saved))
finally:
    os.chdir(cwd)
print(f"✅ t_i18n: {sum(res)}/{len(res)}" if all(res) else f"❌ t_i18n: {sum(res)}/{len(res)}")
sys.exit(0 if all(res) else 1)
