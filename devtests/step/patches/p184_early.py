# p184 — v3.36.89 (the owner 01-12, with screenshots of «📈 شريط الأسعار» and the strip's buttons: «نافذة الاخبار خليها تحت في شريط الاسعار
#   يعني زيله من قرب المؤشرات ، وسميه شريط الاسعار والاحداث ، وابدي بالاشارات المبكرة»):
#   · the «🗞️ الأخبار» button leaves the strip (beside «📊 المؤشرات») ⇒ a box at the bottom of the window, like «🔔 تنبيهات السوق», with
#     «🗞️ الأخبار» and «⚡ الإشارات المبكرة» · the window is named «📈 شريط الأسعار والأحداث» (and its ⚙️ row)
#   · ⚡ early signals (display and notices only — public data, no key):
#     – 🎲 prediction markets (Polymarket — real money on coming events; the share often moves before the news): the events on our
#       topics (the Fed · interest · inflation · recession · ETF · SEC · stablecoins · tariffs · IPO · big crypto companies) with the most
#       trading — not the price-target bets (they only mirror the price) · every 30 minutes · a jump of 15 points or more in a day ⇒ a
#       notice (once per market per day)
#     – 📣 listing and delisting notices of OKX and Binance · every 15 minutes · one that names one of your coins (your bots' and your
#       strip's) ⇒ a notice · a delisting of your coin ⇒ urgent (beyond the daily cap and the quiet hours) — a pair in another currency only
#       is not urgent · the others are in the window only
#     – the notices share the news' daily cap and quiet hours · their own switch · the first start sends nothing · the strip shows them
#   python3 devtests/step/patches/p184_early.py Holy_Dashboard.pyw
import os, sys

SRV = r'''# ═══════════════ ⚡ v3.36.89: الإشارات المبكرة — أسواق التوقعات · إعلانات الإدراج والشطب · عرض وإشعار فقط ═══════════════
#   (المالك 01-12: «وابدي بالاشارات المبكرة») · بيانات عامة بلا مفتاح · لا أمر ولا لمس لأي بوت
EARLY_FILE = os.path.join(ROOT, "Holy_Early.json")
EARLY_PM_EVERY = 30 * 60
EARLY_ANN_EVERY = 15 * 60
EARLY_PM_URL = "https://gamma-api.polymarket.com/events?closed=false&limit=100&order=volume24hr&ascending=false"
EARLY_ANN = (   # (المصدر · النوع · الطلب)
    ("okx", "list", "/api/v5/support/announcements?annType=announcements-new-listings"),
    ("okx", "delist", "/api/v5/support/announcements?annType=announcements-delistings"),
    ("binance", "list", "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&catalogId=48&pageNo=1&pageSize=20"),
    ("binance", "delist", "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&catalogId=161&pageNo=1&pageSize=20"),
)
_EARLY_KW = re.compile(r"\b(?:fed|fomc|rates?|interest|inflation|cpi|recession|bitcoin|btc|ethereum|ether|eth|xrp|ripple|solana|crypto|etf|sec|"
                       r"stablecoins?|tether|tariffs?|ipo|microstrategy|strategy|coinbase|binance)\b", re.I)
_EARLY_PX = re.compile(r"\b(?:price|above|below|hit|reach|dip|close|up or down)\b|\$\s?\d|___", re.I)
EARLY_JUMP = 0.15                       # 🎲 قفزة 15 نقطة أو أكثر خلال يوم
EARLY_MINVOL = 50000.0                  # 🎲 تداول اليوم بالدولار حتى يُعدّ السوق
EARLY = {"view": None}


def _early_db():
    db = _safe(load_json, EARLY_FILE, default={}) or {}
    return db if isinstance(db, dict) else {}


def _early_mine():
    """🪙 عملاتك: عملات بوتاتك + عملات الشريط (بلا العملات المستقرة)"""
    out = set()
    for b in bot_dirs().values():
        if not b["cfg"].get("is_demo"):
            out |= {x for x in str(b["symbol"]).upper().split("-") if x}
    for s in (ticker_cfg().get("coins") or []):
        out.add(str(s).upper().split("-")[0])
    return {x for x in out if re.match(r"^[A-Z0-9]{2,10}$", x)} - {"USDT", "USDC", "USD", "EUR", "DAI", "FDUSD"}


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


def early_fetch_ann(db, now):
    """📣 إعلانات الإدراج والشطب (OKX · Binance — عامة) ⇒ آخر 30 يوماً"""
    A = db.setdefault("ann", {})
    ok = {}
    for src, kind, q in EARLY_ANN:
        got = []
        if src == "okx":
            j = _okx_pub(q) or {}
            for d in (j.get("data") or []) if str(j.get("code")) == "0" else []:
                for x in (d.get("details") or []) if isinstance(d, dict) else []:
                    got.append((str(x.get("title") or ""), str(x.get("url") or ""), int(x.get("pTime") or 0) / 1000.0))
        else:
            j = _http_json(q, timeout=15) or {}
            for c in ((j.get("data") or {}).get("catalogs") or []) if isinstance(j, dict) else []:
                for x in c.get("articles") or []:
                    cd = str(x.get("code") or "")
                    got.append((str(x.get("title") or ""), ("https://www.binance.com/en/support/announcement/" + cd) if re.match(r"^\w+$", cd) else "",
                                int(x.get("releaseDate") or 0) / 1000.0))
        ok[f"{src}:{kind}"] = bool(got)
        for ti, ln, ts in got:
            if not ti or now - ts > 30 * 86400:
                continue
            ln = ln if re.match(r"^https://(?:www\.)?(?:okx\.com|binance\.com)/", ln) else ""
            i = f"{src}|{kind}|{ln or ti}"[:200]
            if i not in A:
                A[i] = {"s": src, "k": kind, "ti": ti[:300], "ln": ln, "t": round(min(ts or now, now))}
        time.sleep(0.4)
    for i in [i for i, x in A.items() if now - float(x.get("t") or 0) > 30 * 86400]:
        A.pop(i, None)
    db["ann_ok"], db["ann_ts"] = ok, round(now)


def _early_coins(ti, mine):
    return sorted({w for w in re.findall(r"\b[A-Z0-9]{2,10}\b", ti or "")} & mine)


def _early_pair_only(ti, b):
    """الإعلان يخص زوجاً بعملة أخرى فقط (مثل XRP/EUR) لا زوج USDT"""
    return bool(re.search(rf"\b{b}\s*[/-]\s*(?!USDT\b)[A-Z]{{2,5}}\b", ti)) and not re.search(rf"\b{b}\s*[/-]\s*USDT\b", ti)


def early_build(db, now, mine=None):
    mine = _early_mine() if mine is None else mine
    H = db.get("pmh") or {}
    pm = []
    for e in db.get("pm") or []:
        rows = []
        for x in e["mk"]:
            p0 = _early_ago(H.get(x["id"]) or [], now)
            rows.append(dict(x, p0=p0, d=(round(x["p"] - p0, 4) if p0 is not None else None)))
        pm.append(dict(e, mk=rows, jump=any(r["d"] is not None and abs(r["d"]) >= EARLY_JUMP and max(r["p"], r["p0"]) >= 0.25 for r in rows)))
    ann = []
    for i, x in sorted((db.get("ann") or {}).items(), key=lambda kv: -float(kv[1].get("t") or 0)):
        cs = _early_coins(x["ti"], mine)
        ann.append(dict(x, id=i, mine=cs, urgent=bool(x["k"] == "delist" and any(not _early_pair_only(x["ti"], b) for b in cs))))
    return {"pm": pm, "ann": ann[:40], "pm_ok": db.get("pm_ok"), "ann_ok": db.get("ann_ok") or {}, "pm_ts": db.get("pm_ts"), "ann_ts": db.get("ann_ts")}


def _early_vol(v):
    return f"{v / 1e6:,.1f} مليون $" if v >= 1e6 else f"{v / 1e3:,.0f} ألف $"


def early_tick(now=None, send=True):
    """⏱️ من حلقة الأخبار — الجلب بمواعيده · الإشعار: قفزة سوق توقعات · إعلان يذكر عملتك (الشطب عاجل) · الحد اليومي وساعات الهدوء مشتركة مع الأخبار"""
    now = now or time.time()
    with NEWS["lock"]:
        db = _early_db()
        if now - float(db.get("pm_ts") or 0) >= EARLY_PM_EVERY or not db.get("pm_ts"):
            _safe(early_fetch_pm, db, now, default=None)
        if now - float(db.get("ann_ts") or 0) >= EARLY_ANN_EVERY or not db.get("ann_ts"):
            _safe(early_fetch_ann, db, now, default=None)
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

        def _go(key, txt, urgent=False):
            if key in seen:
                return
            seen[key] = round(now)
            if first or not send or not cfg["early"]:
                return
            if not urgent and (quiet or int(sent.get("n") or 0) >= cfg["cap"]):
                return
            tg_send(txt)
            _safe(_dash_event, "السوق", txt.split("\n")[0] + " · " + (txt.split("\n")[1] if "\n" in txt else "")[:160], default=None)
            if not urgent:
                sent["n"] = int(sent.get("n") or 0) + 1
            out.append(key)
        for x in reversed(V["ann"]):
            if not x["mine"]:
                seen.setdefault("a|" + x["id"], round(now))
                continue
            src = "OKX" if x["s"] == "okx" else "Binance"
            ti = re.sub(r"[_*`\[\]]", "", x["ti"])
            head = (f"⛔ إشارة مبكرة — شطب يذكر عملتك {' · '.join(x['mine'])}" if x["k"] == "delist" else f"📣 إشارة مبكرة — إدراج يذكر عملتك {' · '.join(x['mine'])}")
            tail = ("\nراجع البوتات التي تتداولها — اللوحة لا تغيّر شيئاً وحدها" if x["urgent"] else "") + "\nالتفاصيل في 🗞️ الأخبار ← ⚡ الإشارات المبكرة"
            _go("a|" + x["id"], f"{head}\n{src}: {ti}{tail}", urgent=x["urgent"])
        for e in V["pm"]:                                     # 🎲 حدث واحد = إشعار واحد في اليوم (اختياراته المتقابلة تقفز معاً)
            js = [r for r in e["mk"] if r["d"] is not None and abs(r["d"]) >= EARLY_JUMP and max(r["p"], r["p0"]) >= 0.25]
            if not js:
                continue
            r = max(js, key=lambda r: (r["d"] > 0, abs(r["d"])))
            ti, lb = re.sub(r"[_*`\[\]]", "", e["ti"]), re.sub(r"[_*`\[\]]", "", r["l"])
            _go(f"p|{e['id']}|{day}", f"⚡ إشارة مبكرة — 🎲 أسواق التوقعات\n«{ti}»{(' · «' + lb + '»') if lb and lb != e['ti'] else ''}: {round(r['p'] * 100)}% "
                     f"(كان {round(r['p0'] * 100)}% قبل يوم)\nتداول اليوم {_early_vol(e['v24'])} · أموال حقيقية على حدث قادم — ليست توقّعاً من اللوحة"
                     "\nالتفاصيل في 🗞️ الأخبار ← ⚡ الإشارات المبكرة")
        db["init"] = True
        for k in [k for k, v in seen.items() if now - float(v) > 35 * 86400]:
            seen.pop(k, None)
        save_json_atomic(EARLY_FILE, db)
        save_json_atomic(NEWS_FILE, nd)
        EARLY["view"] = V
        return out


def early_view():
    """⚡ GET /api/early — أسواق التوقعات وإعلانات الإدراج والشطب (عملاتك أولاً) + الإعدادات"""
    V = EARLY["view"] or early_build(_early_db(), time.time())
    ann = sorted(V["ann"], key=lambda x: (not x["mine"], -float(x.get("t") or 0)))[:25]
    return {"ok": True, "pm": V["pm"], "ann": ann, "mine": sorted(_early_mine()), "cfg": _news_cfg(), "pm_ok": V.get("pm_ok"),
            "ann_ok": V.get("ann_ok") or {}, "ts": max(float(V.get("pm_ts") or 0), float(V.get("ann_ts") or 0)) or None}


def early_tape(now):
    """📰 الشريط: قفزات أسواق التوقعات (آخر يوم) · إعلانات عملاتك (آخر يومين)"""
    V = EARLY["view"] or early_build(_early_db(), now)
    out = []
    for x in [x for x in V["ann"] if x["mine"] and now - float(x.get("t") or 0) <= 2 * 86400][:2]:
        out.append({"k": "x:" + x["id"][:60], "g": "x", "ico": "⛔" if x["k"] == "delist" else "📣",
                    "t": f"{'شطب' if x['k'] == 'delist' else 'إدراج'} يذكر عملتك {' · '.join(x['mine'])} ({'OKX' if x['s'] == 'okx' else 'Binance'})",
                    "sub": x["ti"][:200], "ts": int(x["t"]), "go": "early"})
    for e in [e for e in V["pm"] if e.get("jump")][:2]:
        r = max(e["mk"], key=lambda r: abs(r["d"] or 0))
        out.append({"k": "x:p" + e["id"], "g": "x", "ico": "🎲", "t": f"أسواق التوقعات: {e['ti']} — {round(r['p'] * 100)}% (كان {round(r['p0'] * 100)}% قبل يوم)",
                    "sub": r["l"], "go": "early"})
    return out


'''

JSNEW = r'''let NWTAB='news';
async function openNews(tab){NWTAB=tab==='early'?'early':'news';
  showModal(`<h2>🗞️ الأخبار والإشارات المبكرة</h2><div class="nw-tabs"><button class="${NWTAB==='news'?'on':''}" onclick="openNews('news')">🗞️ الأخبار المهمة</button>
    <button class="${NWTAB==='early'?'on':''}" onclick="openNews('early')">⚡ الإشارات المبكرة</button></div><div id="nw_body"><div class="snote">⏳ تحميل…</div></div>`);
  try{NWTAB==='early'?earlyRender(await api('/api/early')):newsRender(await api('/api/news'))}
  catch(e){const b=$('#nw_body');if(b)b.innerHTML='<div class="snote">تعذّر التحميل</div>'}}
function earlyRender(r){const b=$('#nw_body');if(!b)return;const C=r.cfg||{};
  const pc=p=>Math.round((+p||0)*100)+'%',dd=d=>d==null?'<small class="nw-a">يظهر التغيّر بعد يوم من التسجيل</small>':`<b style="color:${d>0?'var(--green)':d<0?'var(--red)':'var(--mut)'}">${d>0?'▲':d<0?'▼':'•'} ${Math.abs(Math.round(d*100))} نقطة خلال يوم</b>`;
  const ann=(r.ann||[]).map(x=>`<div class="nw-it${x.mine&&x.mine.length?' nw-mine':''}"><div class="nw-h"><b>${x.k==='delist'?'⛔ شطب':'📣 إدراج'} · ${x.s==='okx'?'OKX':'Binance'}</b>
      ${x.mine&&x.mine.length?`<span style="color:${x.urgent?'var(--red)':'var(--amber)'}">يذكر عملتك ${x.mine.map(gEsc).join(' · ')}${x.urgent?' — عاجل':''}</span>`:''}<small class="nw-a">${tkAgo(x.t)}</small></div>
    ${x.ln?`<a class="nw-t" href="${gEsc(x.ln)}" target="_blank" rel="noopener noreferrer" dir="auto">${gEsc(x.ti)}</a>`:`<div class="nw-t" dir="auto">${gEsc(x.ti)}</div>`}</div>`).join('')
    ||'<div class="snote">لا إعلانات إدراج أو شطب خلال آخر 30 يوماً.</div>';
  const pm=(r.pm||[]).map(e=>`<div class="nw-it${e.jump?' nw-mine':''}"><div class="nw-h"><b>🎲 ${e.jump?'⚡ قفزة · ':''}تداول اليوم ${gEsc(e.v24>=1e6?(e.v24/1e6).toFixed(1)+' مليون $':Math.round(e.v24/1e3)+' ألف $')}</b></div>
    ${e.ln?`<a class="nw-t" href="${gEsc(e.ln)}" target="_blank" rel="noopener noreferrer" dir="auto">${gEsc(e.ti)}</a>`:`<div class="nw-t" dir="auto">${gEsc(e.ti)}</div>`}
    ${e.mk.slice(0,3).map(m=>`<div class="nw-s"><bdi dir="auto">${gEsc(m.l)}</bdi> — <b>${pc(m.p)}</b> · ${dd(m.d)}</div>`).join('')}</div>`).join('')
    ||'<div class="snote">لا أسواق توقعات على موضوعاتنا الآن.</div>';
  b.innerHTML=`<div class="sthelp" style="margin:0 0 10px">إشارات قد تسبق الخبر: <b>إعلانات المنصات</b> عن إدراج العملات أو شطبها، و<b>أسواق التوقعات</b> حيث يراهن الناس بأموال
    حقيقية على أحداث قادمة فتتحرك النسبة غالباً قبل الخبر — نِسَب المتراهنين لا توقّعات اللوحة. عملاتك: ${(r.mine||[]).map(gEsc).join(' · ')||'—'}</div>
    <div class="nw-sec">📣 الإدراج والشطب — OKX · Binance</div><div class="nw-list">${ann}</div>
    <div class="nw-sec">🎲 أسواق التوقعات — Polymarket</div><div class="nw-list">${pm}</div>
    <div class="nw-cfg"><span>🔔 إشعارات الإشارات المبكرة</span>
      <button id="ea_on" class="${C.early?'on':''}" onclick="newsSet({early:${C.early?'false':'true'}})">${C.early?'✅ تعمل':'⏸️ متوقفة'}</button>
      <small>· إعلان يذكر عملتك · قفزة 15 نقطة في يوم · الحد اليومي نفسه للأخبار (${+C.cap||0}) · شطب عملتك عاجل يصل دائماً</small></div>`}
function newsMini(){return `<div class="ind-al" style="margin-top:10px"><div class="ind-al-h"><b>🗞️ الأخبار المهمة والإشارات المبكرة — مصدران موثوقان أو جهة رسمية · إدراج عملاتك وشطبها · أسواق التوقعات</b>
  <span style="display:flex;gap:6px"><button onclick="openNews('news')">🗞️ الأخبار</button><button onclick="openNews('early')">⚡ الإشارات المبكرة</button></span></div>
  <div class="ind-sub" style="margin-top:6px">أخبار حقيقية لا إشاعات موقع واحد · ما قد يسبق الخبر · إشعار عند المهم فقط (الحد اليومي · ساعات الهدوء) · لا أوامر</div></div>`}'''

CSS = '''.nw-tabs{display:flex;gap:6px;margin:0 0 10px;flex-wrap:wrap}.nw-tabs button.on{border-color:var(--accent,var(--cyan))}
.nw-sec{margin:14px 0 4px;font-weight:700;font-size:13px}.nw-mine{background:rgb(var(--ov-rgb)/.04);border-radius:8px;padding-inline:8px}
'''

R = [
    ('''_TAPE_IT = {"t": 0.0, "v": []}''', SRV + '''_TAPE_IT = {"t": 0.0, "v": []}'''),
    ('''    return {"on": bool(c.get("news_on", True)), "cap": max(0, min(20, int(c.get("news_cap", 5) or 0))), "lang": "ar" if c.get("ui_lang") != "en" else "en"}''',
     '''    return {"on": bool(c.get("news_on", True)), "cap": max(0, min(20, int(c.get("news_cap", 5) or 0))), "lang": "ar" if c.get("ui_lang") != "en" else "en",
            "early": bool(c.get("early_on", True))}                    # ⚡ v3.36.89: إشعارات الإشارات المبكرة'''),
    ('''    if "on" in v:
        c["news_on"] = bool(v.get("on"))
    if "cap" in v:''', '''    if "on" in v:
        c["news_on"] = bool(v.get("on"))
    if "early" in v:
        c["early_on"] = bool(v.get("early"))
        save_app_cfg(c)
        return {"ok": True, "msg": "⚡ إشعارات الإشارات المبكرة: " + ("تعمل" if c["early_on"] else "متوقفة")}
    if "cap" in v:'''),
    ('''        _safe(news_tick, default=None)
        time.sleep(60)''', '''        _safe(news_tick, default=None)
        _safe(early_tick, default=None)                   # ⚡ v3.36.89: الإشارات المبكرة
        time.sleep(60)'''),
    ('''    out = ev + (_safe(news_tape, now, default=[]) or [])           # 🗞️ الأخبار المهمة (آخر 24 ساعة)''',
     '''    out = ev + (_safe(news_tape, now, default=[]) or []) + (_safe(early_tape, now, default=[]) or [])   # 🗞️ الأخبار المهمة · ⚡ الإشارات المبكرة'''),
    ('''        if u.path == "/api/news":                         # 🗞️ v3.36.88: الأخبار المهمة فقط''',
     '''        if u.path == "/api/early":                        # ⚡ v3.36.89: الإشارات المبكرة
            return self._json(_safe(early_view, default={"ok": False, "pm": [], "ann": [], "msg": "تعذّر تحميل الإشارات المبكرة"}))
        if u.path == "/api/news":                         # 🗞️ v3.36.88: الأخبار المهمة فقط'''),
    # الواجهة: الزر يغادر الشريط ⇒ مربع بأسفل نافذة الشريط · الاسم
    ('''<button id="newsBtn" class="indbtn" onclick="openNews()" title="🗞️ الأخبار المهمة فقط — ما ينشره مصدران موثوقان أو جهة رسمية">🗞️<span class="nwl"> الأخبار</span></button>''', ''),
    ('''@media (max-width:560px){.nwl{display:none}}''', CSS),
    ('''async function openNews(){
  showModal(`<h2>🗞️ الأخبار المهمة</h2><div id="nw_body"><div class="snote">⏳ تحميل…</div></div>`);
  try{newsRender(await api('/api/news'))}catch(e){const b=$('#nw_body');if(b)b.innerHTML='<div class="snote">تعذّر تحميل الأخبار</div>'}}''', JSNEW),
    ('''async function newsSet(v){try{const r=await api('/api/control',{action:'news_set',value:v});toast(r.msg,r.ok)}catch(e){}openNews()}''',
     '''async function newsSet(v){try{const r=await api('/api/control',{action:'news_set',value:v});toast(r.msg,r.ok)}catch(e){}openNews(NWTAB)}'''),
    ('''    if(it){try{it.dataset.go==='news'?openNews():openInd(it.dataset.go)}catch(_){}}})}''',
     '''    if(it){try{const g=it.dataset.go;g==='news'?openNews('news'):g==='early'?openNews('early'):openInd(g)}catch(_){}}})}'''),
    ('''function pxaRender(){const el=$('#tk_pxa');if(el)el.innerHTML=(PXAV?pxaPanel(PXAV):'')+sgMini()}''',
     '''function pxaRender(){const el=$('#tk_pxa');if(el)el.innerHTML=(PXAV?pxaPanel(PXAV):'')+sgMini()+newsMini()}     // 🗞️ v3.36.89: الأخبار والإشارات المبكرة بأسفل النافذة'''),
    ('''  showModal(`<h2>📈 شريط الأسعار</h2>''', '''  showModal(`<h2>📈 شريط الأسعار والأحداث</h2>'''),
    ('''L('📈','شريط الأسعار وإشعاراته','openTicker()','العملات في الشريط · إشعارات الأسعار')''',
     '''L('📈','شريط الأسعار والأحداث','openTicker()','العملات في الشريط · إشعارات الأسعار · الأخبار والإشارات المبكرة')'''),
    ('''title="أسعار حية — من الإعدادات ⚙️ ← 📈 شريط الأسعار">''', '''title="أسعار حية — من الإعدادات ⚙️ ← 📈 شريط الأسعار والأحداث">'''),
    ('''اضغط أي عنصر لتفتح تفاصيله · من ⚙️ الإعدادات ← 📈 شريط الأسعار">''', '''اضغط أي عنصر لتفتح تفاصيله · من ⚙️ الإعدادات ← 📈 شريط الأسعار والأحداث">'''),
    ('''المؤشرات متوقفة — شغّلها من ⚙️ الإعدادات ← 📈 شريط الأسعار (التوقعات تعمل معها)''', '''المؤشرات متوقفة — شغّلها من ⚙️ الإعدادات ← 📈 شريط الأسعار والأحداث (التوقعات تعمل معها)'''),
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
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        f.write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R)} replacements · 🗞️ the news box at the bottom of «📈 شريط الأسعار والأحداث» · ⚡ early signals (prediction markets · listings) · {p}")
