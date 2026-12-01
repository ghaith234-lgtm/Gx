# p185 — v3.36.90 (the owner 01-12: «ادراج وشطب العملات زيله»): the listing and delisting notices of OKX and Binance are removed —
#   ⚡ the early signals are the 🎲 prediction markets only (Polymarket · a jump of 15 points or more in a day ⇒ one notice per event per day ·
#   the news' daily cap and quiet hours · its own switch · the strip). No request to the exchanges' announcement pages any more · the saved
#   announcements leave the file at the first round · 🗞️ the important news no longer have a «listing or delisting» topic either.
#   python3 devtests/step/patches/p185_no_listings.py Holy_Dashboard.pyw
import os, sys

SRV = r'''# ═══════════════ ⚡ v3.36.89: الإشارات المبكرة — أسواق التوقعات · عرض وإشعار فقط ═══════════════
#   (المالك 01-12: «وابدي بالاشارات المبكرة» · v3.36.90: «ادراج وشطب العملات زيله» ⇒ أسواق التوقعات وحدها) · بيانات عامة بلا مفتاح · لا أمر
EARLY_FILE = os.path.join(ROOT, "Holy_Early.json")
EARLY_PM_EVERY = 30 * 60
EARLY_PM_URL = "https://gamma-api.polymarket.com/events?closed=false&limit=100&order=volume24hr&ascending=false"
_EARLY_KW = re.compile(r"\b(?:fed|fomc|rates?|interest|inflation|cpi|recession|bitcoin|btc|ethereum|ether|eth|xrp|ripple|solana|crypto|etf|sec|"
                       r"stablecoins?|tether|tariffs?|ipo|microstrategy|strategy|coinbase|binance)\b", re.I)
_EARLY_PX = re.compile(r"\b(?:price|above|below|hit|reach|dip|close|up or down)\b|\$\s?\d|___", re.I)
EARLY_JUMP = 0.15                       # 🎲 قفزة 15 نقطة أو أكثر خلال يوم
EARLY_MINVOL = 50000.0                  # 🎲 تداول اليوم بالدولار حتى يُعدّ السوق
EARLY = {"view": None}


def _early_db():
    db = _safe(load_json, EARLY_FILE, default={}) or {}
    return db if isinstance(db, dict) else {}


def early_fetch_pm(db, now):
    """🎲 أسواق التوقعات (Polymarket — عام): أحداث موضوعاتنا الأكثر تداولاً (لا رهانات «السعر فوق/تحت») · احتمال «نعم» لكل سوق كل 30 دقيقة"""
    j = _http_json(EARLY_PM_URL, timeout=20)
    if not isinstance(j, list):
        db["pm_ok"] = False
        return
    ev = []
    for e in j:
        ti = str((e or {}).get("title") or "")
        try:
            v24 = float(e.get("volume24hr") or 0)
        except Exception:
            v24 = 0.0
        if not _EARLY_KW.search(ti) or _EARLY_PX.search(ti) or v24 < EARLY_MINVOL:
            continue
        mk = []
        for m_ in e.get("markets") or []:
            if m_.get("closed") or m_.get("active") is False:
                continue
            try:
                p = float(json.loads(m_.get("outcomePrices") or "[]")[0])
            except Exception:
                continue
            if 0 <= p <= 1:
                mk.append({"id": str(m_.get("id")), "l": str(m_.get("groupItemTitle") or m_.get("question") or "")[:120], "p": round(p, 4)})
        if mk:
            slug = str(e.get("slug") or "")
            ev.append({"id": str(e.get("id")), "ti": ti[:200], "v24": round(v24), "ln": ("https://polymarket.com/event/" + slug) if re.match(r"^[\w-]+$", slug) else "",
                       "mk": sorted(mk, key=lambda x: -x["p"])[:6]})
    ev.sort(key=lambda x: -x["v24"])
    ev = ev[:12]
    H = db.setdefault("pmh", {})
    for e in ev:
        for x in e["mk"]:
            h = H.setdefault(x["id"], [])
            h.append([round(now), x["p"]])
            del h[:-160]
    keep = {x["id"] for e in ev for x in e["mk"]}
    for k in [k for k, h in H.items() if k not in keep and (not h or now - h[-1][0] > 3 * 86400)]:
        H.pop(k, None)
    db["pm"], db["pm_ok"], db["pm_ts"] = ev, True, round(now)


def _early_ago(h, now, sec=86400):
    """القيمة قبل يوم (أقرب نقطة عمرها 22 ساعة فأكثر) — None إن لم يكتمل يوم من التسجيل"""
    old = [p for t, p in h if now - t >= sec - 2 * 3600]
    return old[-1] if old else None


def early_build(db, now):
    H = db.get("pmh") or {}
    pm = []
    for e in db.get("pm") or []:
        rows = []
        for x in e["mk"]:
            p0 = _early_ago(H.get(x["id"]) or [], now)
            rows.append(dict(x, p0=p0, d=(round(x["p"] - p0, 4) if p0 is not None else None)))
        pm.append(dict(e, mk=rows, jump=any(r["d"] is not None and abs(r["d"]) >= EARLY_JUMP and max(r["p"], r["p0"]) >= 0.25 for r in rows)))
    return {"pm": pm, "pm_ok": db.get("pm_ok"), "pm_ts": db.get("pm_ts")}


def _early_vol(v):
    return f"{v / 1e6:,.1f} مليون $" if v >= 1e6 else f"{v / 1e3:,.0f} ألف $"


def early_tick(now=None, send=True):
    """⏱️ من حلقة الأخبار — كل 30 دقيقة · قفزة سوق توقعات ⇒ إشعار واحد للحدث في اليوم · الحد اليومي وساعات الهدوء مشتركة مع الأخبار"""
    now = now or time.time()
    with NEWS["lock"]:
        db = _early_db()
        for k in ("ann", "ann_ok", "ann_ts"):
            db.pop(k, None)                                   # 🧹 v3.36.90: إعلانات الإدراج والشطب أُزيلت (طلب المالك)
        if now - float(db.get("pm_ts") or 0) >= EARLY_PM_EVERY or not db.get("pm_ts"):
            _safe(early_fetch_pm, db, now, default=None)
        V = early_build(db, now)
        cfg = _news_cfg()
        first = not db.get("init")
        seen = db.setdefault("seen", {})
        nd = _news_db()
        day = datetime.fromtimestamp(now).strftime("%Y-%m-%d")
        sent = nd.setdefault("sent", {})
        if sent.get("day") != day:
            sent.update(day=day, n=0)
        quiet = _safe(_sg_quiet, sg_cfg(), now, default=False)
        out = []
        for e in V["pm"]:                                     # 🎲 حدث واحد = إشعار واحد في اليوم (اختياراته المتقابلة تقفز معاً)
            js = [r for r in e["mk"] if r["d"] is not None and abs(r["d"]) >= EARLY_JUMP and max(r["p"], r["p0"]) >= 0.25]
            if not js:
                continue
            key = f"p|{e['id']}|{day}"
            if key in seen:
                continue
            seen[key] = round(now)
            if first or not send or not cfg["early"] or quiet or int(sent.get("n") or 0) >= cfg["cap"]:
                continue
            r = max(js, key=lambda r: (r["d"] > 0, abs(r["d"])))
            ti, lb = re.sub(r"[_*`\[\]]", "", e["ti"]), re.sub(r"[_*`\[\]]", "", r["l"])
            txt = (f"⚡ إشارة مبكرة — 🎲 أسواق التوقعات\n«{ti}»{(' · «' + lb + '»') if lb and lb != e['ti'] else ''}: {round(r['p'] * 100)}% "
                   f"(كان {round(r['p0'] * 100)}% قبل يوم)\nتداول اليوم {_early_vol(e['v24'])} · أموال حقيقية على حدث قادم — ليست توقّعاً من اللوحة"
                   "\nالتفاصيل في 🗞️ الأخبار ← ⚡ الإشارات المبكرة")
            tg_send(txt)
            _safe(_dash_event, "السوق", f"🎲 {ti[:120]}: {round(r['p'] * 100)}% (كان {round(r['p0'] * 100)}%)", default=None)
            sent["n"] = int(sent.get("n") or 0) + 1
            out.append(key)
        db["init"] = True
        for k in [k for k, v in seen.items() if now - float(v) > 35 * 86400]:
            seen.pop(k, None)
        save_json_atomic(EARLY_FILE, db)
        save_json_atomic(NEWS_FILE, nd)
        EARLY["view"] = V
        return out


def early_view():
    """⚡ GET /api/early — أسواق التوقعات + الإعدادات"""
    V = EARLY["view"] or early_build(_early_db(), time.time())
    return {"ok": True, "pm": V["pm"], "cfg": _news_cfg(), "pm_ok": V.get("pm_ok"), "ts": V.get("pm_ts")}


def early_tape(now):
    """📰 الشريط: قفزات أسواق التوقعات (آخر يوم)"""
    V = EARLY["view"] or early_build(_early_db(), now)
    out = []
    for e in [e for e in V["pm"] if e.get("jump")][:2]:
        r = max(e["mk"], key=lambda r: abs(r["d"] or 0))
        out.append({"k": "x:p" + e["id"], "g": "x", "ico": "🎲", "t": f"أسواق التوقعات: {e['ti']} — {round(r['p'] * 100)}% (كان {round(r['p0'] * 100)}% قبل يوم)",
                    "sub": r["l"], "go": "early"})
    return out


'''

JS = r'''function earlyRender(r){const b=$('#nw_body');if(!b)return;const C=r.cfg||{};
  const pc=p=>Math.round((+p||0)*100)+'%',dd=d=>d==null?'<small class="nw-a">يظهر التغيّر بعد يوم من التسجيل</small>':`<b style="color:${d>0?'var(--green)':d<0?'var(--red)':'var(--mut)'}">${d>0?'▲':d<0?'▼':'•'} ${Math.abs(Math.round(d*100))} نقطة خلال يوم</b>`;
  const pm=(r.pm||[]).map(e=>`<div class="nw-it${e.jump?' nw-mine':''}"><div class="nw-h"><b>🎲 ${e.jump?'⚡ قفزة · ':''}تداول اليوم ${gEsc(e.v24>=1e6?(e.v24/1e6).toFixed(1)+' مليون $':Math.round(e.v24/1e3)+' ألف $')}</b></div>
    ${e.ln?`<a class="nw-t" href="${gEsc(e.ln)}" target="_blank" rel="noopener noreferrer" dir="auto">${gEsc(e.ti)}</a>`:`<div class="nw-t" dir="auto">${gEsc(e.ti)}</div>`}
    ${e.mk.slice(0,3).map(m=>`<div class="nw-s"><bdi dir="auto">${gEsc(m.l)}</bdi> — <b>${pc(m.p)}</b> · ${dd(m.d)}</div>`).join('')}</div>`).join('')
    ||'<div class="snote">لا أسواق توقعات على موضوعاتنا الآن.</div>';
  b.innerHTML=`<div class="sthelp" style="margin:0 0 10px">إشارات قد تسبق الخبر: في <b>أسواق التوقعات</b> يراهن الناس بأموال حقيقية على أحداث قادمة (قرار الفائدة · صناديق ETF ·
    القوانين …) فتتحرك النسبة غالباً قبل الخبر — نِسَب المتراهنين لا توقّعات اللوحة.</div>
    <div class="nw-sec">🎲 أسواق التوقعات — Polymarket</div><div class="nw-list">${pm}</div>
    <div class="nw-cfg"><span>🔔 إشعارات الإشارات المبكرة</span>
      <button id="ea_on" class="${C.early?'on':''}" onclick="newsSet({early:${C.early?'false':'true'}})">${C.early?'✅ تعمل':'⏸️ متوقفة'}</button>
      <small>· قفزة 15 نقطة أو أكثر خلال يوم · إشعار واحد للحدث في اليوم · الحد اليومي نفسه للأخبار (${+C.cap||0}) · لا شيء في ساعات الهدوء</small></div>`}
function newsMini(){return `<div class="ind-al" style="margin-top:10px"><div class="ind-al-h"><b>🗞️ الأخبار المهمة والإشارات المبكرة — مصدران موثوقان أو جهة رسمية · أسواق التوقعات</b>
  <span style="display:flex;gap:6px"><button onclick="openNews('news')">🗞️ الأخبار</button><button onclick="openNews('early')">⚡ الإشارات المبكرة</button></span></div>
  <div class="ind-sub" style="margin-top:6px">أخبار حقيقية لا إشاعات موقع واحد · ما قد يسبق الخبر · إشعار عند المهم فقط (الحد اليومي · ساعات الهدوء) · لا أوامر</div></div>`}'''


def cut(s, a, b, new, need=()):
    if s.count(a) != 1 or s.count(b) != 1 or s.index(a) > s.index(b):
        print(f"❌ anchors: {a[:60]!r} … {b[:60]!r}"); sys.exit(1)
    i, j = s.index(a), s.index(b)
    blk = s[i:j]
    for x in need:
        if x not in blk:
            print(f"❌ the block is not what was expected (no {x!r})"); sys.exit(1)
    return s[:i] + new + s[j:]


if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    s = cut(s, "# ═══════════════ ⚡ v3.36.89: الإشارات المبكرة", '_TAPE_IT = {"t": 0.0, "v": []}', SRV, need=("def early_fetch_ann", "EARLY_ANN", "def early_tape"))
    # newsMini ends with «…</div></div>`}» on its own line followed by «function newsRender»
    s = cut(s, "function earlyRender(r){", "\nfunction newsRender(r){", JS, need=("الإدراج والشطب", "function newsMini()"))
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
    for a_, b_ in ((r'''    "listing": ("📣", "إدراج أو شطب", r"\b(?:list(?:s|ing|ed)|delist\w*)\b", r"إدراج|شطب"),
''', ""),
                   ("عن صناديق ETF أو الفائدة والتضخم أو القوانين أو الاختراقات أو الإدراج أو العملات المستقرة أو",
                    "عن صناديق ETF أو الفائدة والتضخم أو القوانين أو الاختراقات أو العملات المستقرة أو")):
        if s.count(a_) != 1:
            print(f"❌ found {s.count(a_)} times: {a_[:70]!r}"); sys.exit(1)
        s = s.replace(a_, b_)                          # 🗞️ ولا موضوع «إدراج أو شطب» في الأخبار المهمة
    if "early_fetch_ann" in s or "announcements-delistings" in s:
        print("❌ the listing code is still there"); sys.exit(1)
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        f.write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ the listing and delisting notices removed — ⚡ the early signals = 🎲 prediction markets · {p}")
