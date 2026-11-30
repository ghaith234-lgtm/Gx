# p183 — v3.36.88 (the owner 30-11: «اريد اتخلي فيه اخبار المهمه فقط تجلب لي اخبار من مواقع موثوقة وحسب اللغة … يهمني الاخبار الحقيقية»):
#   🗞️ «الأخبار المهمة» — display and notices only:
#   · the sources that answered a program in ci/news_check.py: CoinDesk · The Block · Decrypt · Cointelegraph · Bitcoin Magazine · the
#     official ones (the Federal Reserve · the CFTC · the European Central Bank) · in Arabic: BBC عربي · سكاي نيوز عربية · الشرق الأوسط
#     (general sites ⇒ only what speaks of crypto, the Fed, interest, inflation or tariffs) — every 15 minutes, the last 72 hours kept
#   · «important» = on our topics (ETF · interest and inflation · laws and cases · hacks · listing/delisting · stablecoins · big companies ·
#     politics and wars) AND told by two trusted sources (the same story by word overlap) or by an official body — real news, not one
#     site's rumour (the check: ≈ 1 story a day passes)
#   · by language: the program is Arabic ⇒ Arabic stories in Arabic, the English ones with their Arabic topic and kind beside the original
#     headline (no machine translation — nothing sent to a translator) · an English program later ⇒ English
#   · its kind, not a forecast: «✅ من نوع الأخبار الإيجابية عادةً» / «⚠️ من نوع الأخبار السلبية عادةً» / «↔️ أثره غير واضح»
#   · a notice when a story becomes important (Telegram · the phone · 🔔): at most 5 a day (the owner can change it) · one per topic every
#     6 hours · not in the quiet hours of the market notices · the stories already there at the first start are not sent
#   · the window: the stories (topic · kind · headline with its link · sources · «منذ …») · the notices switch and the daily cap · which
#     sources answer · the strip shows the last day's stories («🗞️ …») · a «🗞️ الأخبار» button on the strip
#   Public feeds only · no key · a plain reader name (nothing personal) · titles shown as text (escaped) · links only http(s).
#   python3 devtests/step/patches/p183_news.py Holy_Dashboard.pyw
import os, sys

SRV = r'''# ═══════════════ 🗞️ v3.36.88: الأخبار المهمة فقط — مصادر موثوقة · مصدران أو جهة رسمية · بلغة البرنامج · عرض وإشعار فقط ═══════════════
#   (المالك 30-11: «اريد اتخلي فيه اخبار المهمه فقط تجلب لي اخبار من مواقع موثوقة وحسب اللغة … يهمني الاخبار الحقيقية»)
#   المصادر التي تجيب برنامجاً (ci/news_check.py) · «مهم» = على موضوعاتنا + مصدران موثوقان للخبر نفسه أو جهة رسمية · لا مفتاح · لا ترجمة آلية
NEWS_FILE = os.path.join(ROOT, "Holy_News.json")
NEWS_EVERY = 15 * 60
NEWS_KEEP = 72 * 3600
NEWS_FEEDS = (   # (المفتاح · الاسم · اللغة · النوع · الرابط)
    ("coindesk", "CoinDesk", "en", "crypto", "https://www.coindesk.com/arc/outboundfeeds/rss/"),
    ("theblock", "The Block", "en", "crypto", "https://www.theblock.co/rss.xml"),
    ("decrypt", "Decrypt", "en", "crypto", "https://decrypt.co/feed"),
    ("cointelegraph", "Cointelegraph", "en", "crypto", "https://cointelegraph.com/rss"),
    ("btcmag", "Bitcoin Magazine", "en", "crypto", "https://bitcoinmagazine.com/.rss/full/"),
    ("fed", "الاحتياطي الفيدرالي", "en", "official", "https://www.federalreserve.gov/feeds/press_all.xml"),
    ("cftc", "هيئة تداول السلع الأمريكية", "en", "official", "https://www.cftc.gov/RSS/RSSGP/rssgp.xml"),
    ("ecb", "البنك المركزي الأوروبي", "en", "official", "https://www.ecb.europa.eu/rss/press.html"),
    ("bbc_ar", "BBC عربي", "ar", "general", "https://feeds.bbci.co.uk/arabic/rss.xml"),
    ("skynews_ar", "سكاي نيوز عربية", "ar", "general", "https://www.skynewsarabia.com/web/rss"),
    ("aawsat", "الشرق الأوسط", "ar", "general", "https://aawsat.com/feed"),
)
_NEWS_T = {   # الموضوع ⇒ (الأيقونة · الاسم · إنكليزي · عربي)
    "etf": ("🏦", "صناديق ETF", r"\bETFs?\b|exchange-traded", r"صناديق (?:المؤشرات|الاستثمار) المتداولة|صندوق متداول"),
    "rates": ("🏛️", "الفائدة والتضخم", r"\b(?:Fed|FOMC|rate (?:cut|hike)s?|interest rates?|Powell|inflation|CPI)\b",
              r"الفيدرالي|الاحتياطي الفيدرالي|سعر الفائدة|أسعار الفائدة|الفائدة الأمريكية|التضخم|باول"),
    "law": ("⚖️", "قوانين وقضايا", r"\b(?:SEC|CFTC|lawsuit|court|regulat\w*|bill|ban|Congress|Senate|MiCA)\b", r"هيئة الأوراق المالية|تشريع|قانون العملات"),
    "hack": ("🚨", "اختراق أو سرقة", r"\b(?:hack\w*|exploit\w*|stolen|breach|drained)\b", r"اختراق|سرقة"),
    "listing": ("📣", "إدراج أو شطب", r"\b(?:list(?:s|ing|ed)|delist\w*)\b", r"إدراج|شطب"),
    "stable": ("💵", "العملات المستقرة", r"\b(?:Tether|USDT|USDC|Circle|stablecoins?|depeg\w*)\b", r"العملات المستقرة|تيذر"),
    "corp": ("🏢", "شركات كبرى", r"\b(?:IPO|treasury|buys? \$?\d|acquires?|MicroStrategy|Strategy)\b", r"اكتتاب|استحواذ"),
    "geo": ("🌍", "سياسة وحروب", r"\b(?:war|sanction\w*|tariff\w*|missile|invasion)\b", r"الرسوم الجمركية|رسوم جمركية"),
}
_NEWS_AR_GATE = re.compile(r"بيتكوين|البيتكوين|العملات الرقمية|العملات المشفرة|الكريبتو|إيثريوم|ريبل|الفيدرالي|سعر الفائدة|أسعار الفائدة|"
                           r"التضخم|الرسوم الجمركية|رسوم جمركية|صناديق (?:المؤشرات|الاستثمار) المتداولة")
_NEWS_CRYPTO_AR = re.compile(r"بيتكوين|البيتكوين|العملات الرقمية|العملات المشفرة|الكريبتو|إيثريوم|ريبل")
_NEWS_BAD = re.compile(r"\b(?:hack\w*|exploit\w*|stolen|drain\w*|delist\w*|ban(?:s|ned)?|lawsuit|sues?|charged|outflows?|crash\w*|plunge\w*|"
                       r"liquidat\w*|insolven\w*|bankrupt\w*|sanction\w*|slide\w*|tumble\w*)\b|اختراق|سرقة|شطب|حظر|دعوى|انهيار|هبوط|عقوبات|إفلاس|تراجع", re.I)
_NEWS_GOOD = re.compile(r"\b(?:approv\w*|inflows?|adopt\w*|buys?|bought|launch\w*|rate cuts?|cuts? rates|partnership|rall(?:y|ies)|surge\w*|record high)\b|"
                        r"موافقة|اعتماد|ارتفاع|صعود|خفض الفائدة|إدراج|تدفقات", re.I)
_NEWS_STOP = set("the a an of to in on for and or with by at as is are be from after over new says said will its it this that how why what "
                 "في من إلى على عن مع بعد قبل أن إن هذا هذه التي الذي كان قد ما لا".split())
NEWS = {"lock": threading.Lock(), "view": None}


def _news_db():
    db = _safe(load_json, NEWS_FILE, default={}) or {}
    return db if isinstance(db, dict) else {}


def _news_cfg():
    c = app_cfg()
    return {"on": bool(c.get("news_on", True)), "cap": max(0, min(20, int(c.get("news_cap", 5) or 0))), "lang": "ar" if c.get("ui_lang") != "en" else "en"}


def _news_ts(s):
    s = (s or "").strip()
    if not s:
        return None
    try:
        from email.utils import parsedate_to_datetime as _pd
        return _pd(s).timestamp()
    except Exception:
        pass
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except Exception:
        return None


def _news_parse(b):
    """📰 RSS 2.0 · Atom · RSS 1.0 (RDF) ⇒ [(العنوان · الرابط · الوقت)] — النص نص فقط (يُهرَّب عند العرض) · الروابط http(s) فقط"""
    import xml.etree.ElementTree as _ET
    import html as _h
    try:
        root = _ET.fromstring(b or b"")
    except Exception:
        return []
    out = []
    for it in root.iter():
        tag = it.tag.rsplit("}", 1)[-1]
        if tag not in ("item", "entry"):
            continue
        ti = ln = dt = None
        for ch in it:
            t2 = ch.tag.rsplit("}", 1)[-1]
            if t2 == "title":
                ti = "".join(ch.itertext())
            elif t2 == "link":
                ln = ch.get("href") or (ch.text or "")
            elif t2 in ("pubDate", "date", "updated", "published") and not dt:
                dt = ch.text
        ti = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", "", ti or ""))).strip()
        ln = (ln or "").strip()
        if ti:
            out.append((ti[:300], ln if re.match(r"^https?://", ln) else "", _news_ts(dt)))
    return out


def _news_words(t):
    t = re.sub(r"[ً-ْ]", "", t.lower())
    return {re.sub(r"^ال", "", w) for w in re.findall(r"[a-z0-9]+|[ء-ي]+", t) if len(w) > 2 and w not in _NEWS_STOP}


def _news_topics(t, lang):
    return [k for k, (_i, _n, en, ar) in _NEWS_T.items() if re.search(en if lang == "en" else ar, t, re.I)] or \
        (["crypto"] if lang == "ar" and _NEWS_CRYPTO_AR.search(t) else [])


def news_fetch(db, now):
    """📥 كل المصادر مرة (كل 15 دقيقة) ⇒ آخر 72 ساعة"""
    import hashlib as _hl
    its, src = db.setdefault("items", {}), db.setdefault("src", {})
    for key, nm, lang, kind, url in NEWS_FEEDS:
        got = _news_parse(_pro_bytes(url, timeout=20))
        src[key] = {"ok": bool(got), "n": len(got), "t": round(now)}
        for ti, ln, ts in got:
            if lang == "ar" and not _NEWS_AR_GATE.search(ti):
                continue                                      # موقع عام ⇒ ما يخص الكريبتو والاقتصاد فقط
            ts = min(float(ts or now), now)
            if now - ts > NEWS_KEEP:
                continue
            i = _hl.sha1(f"{key}|{ln or ti}".encode("utf-8")).hexdigest()[:16]
            if i not in its:
                its[i] = {"s": key, "l": lang, "k": kind, "ti": ti, "ln": ln, "t": round(ts)}
        time.sleep(0.3)
    for i in [i for i, x in its.items() if now - float(x.get("t") or 0) > NEWS_KEEP]:
        its.pop(i, None)
    db["ts"] = round(now)


def news_build(db, now):
    """🧩 القصص المهمة: على موضوعاتنا + مصدران موثوقان للقصة نفسها (تشابه الكلمات · خلال 36 ساعة) أو جهة رسمية"""
    names = {k: nm for k, nm, *_ in NEWS_FEEDS}
    items = sorted((x for x in (db.get("items") or {}).values() if now - float(x.get("t") or 0) <= NEWS_KEEP), key=lambda x: x["t"])
    cl = []
    for x in items:
        tp = _news_topics(x["ti"], x["l"])
        if not tp:
            continue
        w = _news_words(x["ti"])
        for c in cl:
            if c["l"] == x["l"] and abs(x["t"] - c["t2"]) <= 36 * 3600 and any(
                    len(w & y) >= 3 and len(w & y) / max(1, min(len(w), len(y))) >= 0.4 for y in c["w"]):
                c["it"].append(x); c["w"].append(w); c["t2"] = max(c["t2"], x["t"]); c["tp"] |= set(tp)
                break
        else:
            cl.append({"l": x["l"], "it": [x], "w": [w], "t": x["t"], "t2": x["t"], "tp": set(tp)})
    out = []
    for c in cl:
        srcs = []
        for y in c["it"]:
            if y["s"] not in srcs:
                srcs.append(y["s"])
        off = any(y["k"] == "official" for y in c["it"])
        if len(srcs) < 2 and not off:
            continue
        lead = next((y for y in c["it"] if y["k"] == "official"), c["it"][0])
        tp = sorted(c["tp"], key=lambda k: list(_NEWS_T).index(k) if k in _NEWS_T else 99)[0]
        txt = " ".join(y["ti"] for y in c["it"])
        bad, good = bool(_NEWS_BAD.search(txt)), bool(_NEWS_GOOD.search(txt))
        kind = ("b" if bad and not good else "g" if good and not bad else "u")
        import hashlib as _hl
        out.append({"id": _hl.sha1(f"{lead['s']}|{lead['ln'] or lead['ti']}".encode("utf-8")).hexdigest()[:16], "l": c["l"], "tp": tp,
                    "ti": lead["ti"], "ln": lead["ln"], "src": [names.get(s, s) for s in srcs], "off": off, "t": c["t"], "t2": c["t2"],
                    "kind": kind})
    out.sort(key=lambda s: -s["t2"])
    return out


def _news_label(s):
    ico, nm = _NEWS_T.get(s["tp"], ("🪙", "العملات الرقمية"))[:2]
    kd = {"g": "✅ من نوع الأخبار الإيجابية عادةً", "b": "⚠️ من نوع الأخبار السلبية عادةً"}.get(s["kind"], "↔️ أثره غير واضح")
    return ico, nm, kd


def news_tick(now=None, send=True):
    """⏱️ كل دقيقة من حلقته — الجلب كل 15 دقيقة · قصة أصبحت مهمة ⇒ إشعار (الحد اليومي · موضوع واحد كل 6 ساعات · ساعات الهدوء)"""
    now = now or time.time()
    with NEWS["lock"]:
        db = _news_db()
        if now - float(db.get("ts") or 0) >= NEWS_EVERY:
            news_fetch(db, now)
        cfg = _news_cfg()
        S = news_build(db, now)
        seen = db.setdefault("seen", {})
        first = not db.get("init")
        day = datetime.fromtimestamp(now).strftime("%Y-%m-%d")
        sent = db.setdefault("sent", {})
        if sent.get("day") != day:
            sent.update(day=day, n=0)
        cool = db.setdefault("cool", {})
        quiet = _safe(_sg_quiet, sg_cfg(), now, default=False)
        out = []
        for s in reversed(S):
            if s["id"] in seen:
                continue
            seen[s["id"]] = round(now)
            if first or not send or not cfg["on"] or quiet or (cfg["lang"] == "en" and s["l"] != "en"):
                continue
            if int(sent.get("n") or 0) >= cfg["cap"] or now - float(cool.get(s["tp"]) or 0) < 6 * 3600:
                continue
            ico, nm, kd = _news_label(s)
            ti = re.sub(r"[_*`\[\]]", "", s["ti"])
            txt = (f"🗞️ خبر مهم — {ico} {nm} · {kd}\n{ti}\nالمصادر: {' · '.join(s['src'][:4])}" + (" (جهة رسمية)" if s["off"] else "")
                   + "\nالتفاصيل في 🗞️ الأخبار")
            tg_send(txt)
            _safe(_dash_event, "السوق", f"🗞️ {nm}: {s['ti'][:160]}", default=None)
            sent["n"] = int(sent.get("n") or 0) + 1
            cool[s["tp"]] = round(now)
            out.append(s)
        db["init"] = True
        for k in [k for k, v in seen.items() if now - float(v) > 5 * 86400]:
            seen.pop(k, None)
        save_json_atomic(NEWS_FILE, db)
        NEWS["view"] = {"t": round(now), "S": S, "src": db.get("src") or {}, "ts": db.get("ts")}
        return out


def news_view():
    """🗞️ GET /api/news — القصص المهمة (آخر 72 ساعة) بلغة البرنامج + المصادر + الإعدادات"""
    v = NEWS["view"]
    if v is None:
        db = _news_db()
        v = {"t": round(time.time()), "S": news_build(db, time.time()), "src": db.get("src") or {}, "ts": db.get("ts")}
    cfg = _news_cfg()
    rows = []
    for s in v["S"]:
        if cfg["lang"] == "en" and s["l"] != "en":
            continue
        ico, nm, kd = _news_label(s)
        rows.append(dict(s, ico=ico, nm=nm, kd=kd))
    names = {k: (nm, lang, kind) for k, nm, lang, kind, _u in NEWS_FEEDS}
    src = [{"k": k, "nm": names[k][0], "lang": names[k][1], "kind": names[k][2], "ok": bool((v["src"].get(k) or {}).get("ok")),
            "t": (v["src"].get(k) or {}).get("t")} for k in names]
    return {"ok": True, "rows": rows[:60], "src": src, "cfg": cfg, "ts": v.get("ts")}


def news_set(v):
    c = app_cfg()
    if "on" in v:
        c["news_on"] = bool(v.get("on"))
    if "cap" in v:
        try:
            c["news_cap"] = max(0, min(20, int(v.get("cap"))))
        except Exception:
            return {"ok": False, "msg": "🗞️ الحد اليومي رقم من 0 إلى 20"}
    save_app_cfg(c)
    cf = _news_cfg()
    return {"ok": True, "msg": "🗞️ إشعارات الأخبار: " + (f"تعمل — حتى {cf['cap']} في اليوم" if cf["on"] and cf["cap"] else "متوقفة")}


def news_tape(now):
    """📰 الشريط: قصص آخر 24 ساعة المهمة (3 على الأكثر)"""
    out = []
    for s in (news_view().get("rows") or [])[:3]:
        if now - float(s.get("t2") or 0) > 86400:
            continue
        out.append({"k": "n:" + s["id"], "g": "n", "ico": "🗞️", "t": f"{s['nm']}: {s['ti']}", "sub": "المصادر: " + " · ".join(s["src"][:4]),
                    "ts": int(s["t2"]), "go": "news"})
    return out


def news_loop():
    time.sleep(40)
    while True:
        _safe(news_tick, default=None)
        time.sleep(60)


'''

JS = r'''/* 🗞️ v3.36.88: الأخبار المهمة فقط — مصادر موثوقة · مصدران للقصة نفسها أو جهة رسمية · بلغة البرنامج */
async function openNews(){
  showModal(`<h2>🗞️ الأخبار المهمة</h2><div id="nw_body"><div class="snote">⏳ تحميل…</div></div>`);
  try{newsRender(await api('/api/news'))}catch(e){const b=$('#nw_body');if(b)b.innerHTML='<div class="snote">تعذّر تحميل الأخبار</div>'}}
function newsRender(r){const b=$('#nw_body');if(!b)return;const C=r.cfg||{},R=r.rows||[];
  const kc=k=>k==='g'?'var(--green)':k==='b'?'var(--red)':'var(--mut)';
  const it=R.map(s=>`<div class="nw-it"><div class="nw-h"><b>${gEsc(s.ico)} ${gEsc(s.nm)}</b> <span style="color:${kc(s.kind)}">${gEsc(s.kd)}</span>
      <small class="nw-a">${tkAgo(s.t2)}</small></div>
    ${s.ln?`<a class="nw-t" href="${gEsc(s.ln)}" target="_blank" rel="noopener noreferrer" dir="auto">${gEsc(s.ti)}</a>`:`<div class="nw-t" dir="auto">${gEsc(s.ti)}</div>`}
    <div class="nw-s">المصادر: ${s.src.map(gEsc).join(' · ')}${s.off?' · <b>جهة رسمية</b>':''}</div></div>`).join('')
    ||'<div class="snote">لا أخبار مهمة خلال آخر 72 ساعة — يظهر الخبر هنا حين ينشره مصدران موثوقان أو جهة رسمية.</div>';
  const src=(r.src||[]).map(x=>`<span class="nw-src${x.ok?'':' off'}" title="${x.ok?'يعمل':'لا يستجيب الآن'}">${x.ok?'🟢':'⚪'} ${gEsc(x.nm)}</span>`).join(' ');
  b.innerHTML=`<div class="sthelp" style="margin:0 0 10px">الخبر «مهم» حين يكون عن صناديق ETF أو الفائدة والتضخم أو القوانين أو الاختراقات أو الإدراج أو العملات المستقرة أو
    الشركات الكبرى أو السياسة والحروب، <b>وينشره مصدران موثوقان أو جهة رسمية</b> — لا إشاعات موقع واحد. نوع الخبر (إيجابي/سلبي عادةً) وصف لا توقّع.</div>
    <div class="nw-list">${it}</div>
    <div class="nw-cfg"><span>🔔 إشعارات الأخبار</span>
      <button id="nw_on" class="${C.on?'on':''}" onclick="newsSet({on:${C.on?'false':'true'}})">${C.on?'✅ تعمل':'⏸️ متوقفة'}</button>
      <label>حتى <select id="nw_cap" style="font:inherit" onchange="newsSet({cap:+this.value})">${[1,2,3,5,8,10].map(n=>`<option value="${n}"${+C.cap===n?' selected':''}>${n}</option>`).join('')}</select> في اليوم</label>
      <small>· خبر واحد لكل موضوع كل 6 ساعات · لا شيء في ساعات الهدوء</small></div>
    <div class="nw-srcs"><b>المصادر:</b> ${src}</div>`}
async function newsSet(v){try{const r=await api('/api/control',{action:'news_set',value:v});toast(r.msg,r.ok)}catch(e){}openNews()}
'''

CSS = '''.nw-it{padding:9px 0;border-bottom:1px solid var(--line)}.nw-h{display:flex;flex-wrap:wrap;gap:8px;align-items:baseline;font-size:12px}
.nw-a{color:var(--mut2);margin-inline-start:auto}.nw-t{display:block;margin:4px 0;color:var(--tx);text-decoration:none;font-size:13.5px;line-height:1.5;unicode-bidi:plaintext}
a.nw-t:hover{text-decoration:underline}.nw-s{font-size:11.5px;color:var(--mut2)}
.nw-cfg{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:12px;padding-top:10px;border-top:1px solid var(--line);font-size:12px}
.nw-srcs{margin-top:8px;font-size:11.5px;color:var(--mut2);line-height:1.9}.nw-src.off{opacity:.55}
'''

R = [
    ('''_TAPE_IT = {"t": 0.0, "v": []}''', SRV + '''_TAPE_IT = {"t": 0.0, "v": []}'''),
    ('''    out = ev
    try:
        cal = sorted(''', '''    out = ev + (_safe(news_tape, now, default=[]) or [])           # 🗞️ الأخبار المهمة (آخر 24 ساعة)
    try:
        cal = sorted('''),
    ('''        if u.path == "/api/guide":                        # 📖 v3.33.0''',
     '''        if u.path == "/api/news":                         # 🗞️ v3.36.88: الأخبار المهمة فقط
            return self._json(_safe(news_view, default={"ok": False, "rows": [], "src": [], "msg": "تعذّر تحميل الأخبار"}))
        if u.path == "/api/guide":                        # 📖 v3.33.0'''),
    ('''            if act == "pxa_set":                          # 🔔 v3.26.6''',
     '''            if act == "news_set":                         # 🗞️ v3.36.88: إشعارات الأخبار · الحد اليومي
                return self._json(news_set((data.get("value") if isinstance(data.get("value"), dict) else {})))
            if act == "pxa_set":                          # 🔔 v3.26.6'''),
    ('''        threading.Thread(target=indic_loop, daemon=True).start()    # 📊 شريط المؤشرات''',
     '''        threading.Thread(target=indic_loop, daemon=True).start()    # 📊 شريط المؤشرات
        threading.Thread(target=news_loop, daemon=True).start()     # 🗞️ v3.36.88: الأخبار المهمة'''),
    ('''    if(it){try{openInd(it.dataset.go)}catch(_){}}})}''',
     '''    if(it){try{it.dataset.go==='news'?openNews():openInd(it.dataset.go)}catch(_){}}})}
''' + JS),
    ('''>📊 المؤشرات</button><div class="tapewrap"><div id="tape2in" class="tapein"></div></div></div>''',
     '''>📊 المؤشرات</button><button id="newsBtn" class="indbtn" onclick="openNews()" title="🗞️ الأخبار المهمة فقط — ما ينشره مصدران موثوقان أو جهة رسمية">🗞️<span class="nwl"> الأخبار</span></button><div class="tapewrap"><div id="tape2in" class="tapein"></div></div></div>'''),
    ('''/* ═══ 📊 شريط المؤشرات ═══ */''', '''/* ═══ 📊 شريط المؤشرات ═══ */
''' + CSS + '''@media (max-width:560px){.nwl{display:none}}'''),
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
    print(f"✅ {len(R)} replacements · 🗞️ important news only (two trusted sources or an official body · by language · ≤ 5 notices a day) · {p}")
