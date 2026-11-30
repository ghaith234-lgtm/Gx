# p178 — v3.36.86 (the owner 30-11, with screenshots of the map's Earn node and of ⚙️: «كتابه طالعه بالearn بسطها بدون هذه الارقام الكثير
#   سويها اصغر وearn زيله من الاعدادات · ضيف للملاحظات تذكير عند السعر كذلك»):
#   · 🗺️ the map's «🏦 Earn» node made small and simple: today in dollars · what was added to coin trading, in dollars (≈ at today's
#     prices) with the number of coins · what is in Earn now — no list of coins with eight decimals (the coins are on its Earn page:
#     a tap opens it) · the long sentence moved into the node's tooltip
#   · ⚙️ no «🏦 Earn» group any more (the 🏦 Earn button in the top bar opens it)
#   · 📝 «💲 ذكّرني عند سعر» on every note (beside «⏰ ذكّرني»): a coin and a price · «حين يصل إليه» chooses the direction from the price
#     at saving (up to it or down to it) · or «إذا صعد إليه أو أعلى» / «إذا نزل إليه أو أقل» · checked every 20 seconds from the public
#     price (the dashboard's own prices first — no key) · once: a notice with the note's title and the coin's price only (🔔 even when
#     muted) · the journal keeps neither title nor text · a new price on the note re-arms it
#   python3 devtests/step/patches/p178_note_px.py Holy_Dashboard.pyw
import os, sys

R = [
    # ١ · عقدة Earn بالخريطة: صغيرة وبسيطة
    ('''            "today_usd": round(tu, 6), "tot": {c: round(q, 10) for c, q in tot.items() if q > 0}, "usd": round(usd, 2)}''',
     '''            "today_usd": round(tu, 6), "tot": {c: round(q, 10) for c, q in tot.items() if q > 0}, "usd": round(usd, 2),
            "tot_usd": round(sum(q * (_earn_px(c) or 0) for c, q in tot.items() if q > 0), 6)}     # 🏦 v3.36.86: بالدولار (بسعر اليوم)'''),
    ('''function flEarn(w){const E=w.earn||{},td=Object.entries(E.today||{}),tt=Object.entries(E.tot||{});
  return `<div class="fl-n fl-b fl-e" data-id="${flE(E.id)}" data-u="0" data-c="1" onclick="openEarnW(${ernQ(E.w)})" title="اضغط: صفحة Earn لهذه المحفظة">
    <h4><span class="dot on"></span>🏦 Earn <small>${flE(E.w)}</small></h4>
    <div class="r"><span>🪙 اليوم</span><b class="c">${td.length?td.map(([k,v])=>`+${stN(+v)} ${flE(k)}`).join(' · '):'—'}</b></div>
    <div class="r"><span>💵 بالدولار اليوم</span><b class="u">+${fl$(E.today_usd)}</b></div>
    <div class="r"><span>📒 أُضيف لتداول العملات حتى الآن</span></div><div class="fl-ec" dir="ltr">${tt.length?tt.map(([k,v])=>`${stN(+v)} ${flE(k)}`).join(' · '):'—'}</div>
    <div class="r"><span>🏦 في Earn الآن</span><b>${fl$(E.usd)}</b></div>
    <div class="fl-why">يبقى في Earn ويُضاف إلى «🪙 ربح تداول العملات» بعملته في نهاية اليوم — كأنه بوت</div></div>`}''',
     '''function flEarn(w){const E=w.earn||{},n=Object.keys(E.tot||{}).length;   // 🏦 v3.36.86: صغيرة — الدولار فقط · العملات في صفحته
  return `<div class="fl-n fl-b fl-e" data-id="${flE(E.id)}" data-u="0" data-c="1" onclick="openEarnW(${ernQ(E.w)})"
    title="ربح Earn يبقى في Earn ويُضاف إلى «🪙 ربح تداول العملات» بعملته في نهاية كل يوم — كأنه بوت · اضغط: صفحة Earn لهذه المحفظة (كل عملة وحدها)">
    <h4><span class="dot on"></span>🏦 Earn <small>${flE(E.w)}</small></h4>
    <div class="r"><span>💵 اليوم</span><b class="u">+${fl$(E.today_usd)}</b></div>
    <div class="r" title="${n?`عدد العملات: ${n}`:''}"><span>📒 أُضيف للتداول</span><b class="c">${n?`≈ ${fl$(E.tot_usd)}`:'—'}</b></div>
    <div class="r"><span>🏦 في Earn</span><b>${fl$(E.usd)}</b></div></div>`}'''),
    # ٢ · ⚙️ بلا مجموعة Earn
    ('''   ${G('🏦 Earn',L('🏦','Earn والركن التلقائي','openEarn()','كل عملاتك في Earn · ربح اليوم والشهر · ركن الزائد تلقائياً وإعداداته'))}
''', ''),
    # ٣ · 💲 تذكير السعر بالملاحظات
    ('''        rem, why = _note_rem_parse(data.get("rem"))        # ⏰ v3.36.82: «ذكّرني» اختياري
        if why:
            return {"ok": False, "msg": "⏰ " + why}''',
     '''        rem, why = _note_rem_parse(data.get("rem"))        # ⏰ v3.36.82: «ذكّرني» اختياري
        if why:
            return {"ok": False, "msg": "⏰ " + why}
        px, why = _note_px_parse(data)                      # 💲 v3.36.86: «ذكّرني عند سعر» اختياري
        if why:
            return {"ok": False, "msg": "💲 " + why}'''),
    ('''        if float(cur.get("rem") or 0) != rem:
            cur.pop("rem_done", None)                         # ⏰ موعد جديد ⇒ يذكّر من جديد
        cur["rem"] = rem''',
     '''        if float(cur.get("rem") or 0) != rem:
            cur.pop("rem_done", None)                         # ⏰ موعد جديد ⇒ يذكّر من جديد
        cur["rem"] = rem
        _px0 = cur.get("px") or {}
        if px is None:
            cur.pop("px", None)
            cur.pop("px_done", None)
        else:
            if (_px0.get("sym"), float(_px0.get("p") or 0), _px0.get("dir")) != (px["sym"], px["p"], px["dir"]):
                cur.pop("px_done", None)                      # 💲 سعر جديد ⇒ يذكّر من جديد
                cur["px"] = px
            else:
                px = cur["px"]'''),
    ('''        return {"ok": True, "id": cur["id"], "msg": "📝 حُفظت الملاحظة" + (" · ⏰ يصلك التذكير في موعده" if rem else "")}''',
     '''        return {"ok": True, "id": cur["id"], "msg": "📝 حُفظت الملاحظة" + (" · ⏰ يصلك التذكير في موعده" if rem else "")
                + (f" · 💲 يصلك التذكير حين يصل {px['sym']} إلى {_okx_num(px['p'])}" if px else "")}'''),
    ('''def notes_remind_loop():''',
     '''_NOTE_PX_RX = re.compile(r"^[A-Z0-9]{1,15}-(?:USDT|USDC)$")
NOTE_PX_MAX = 30                       # 💲 عملات بالجولة على الأكثر


def _note_px_parse(data):
    """💲 «ذكّرني عند سعر»: العملة + السعر + الاتجاه (auto ⇒ من السعر الآن) ⇒ (dict أو None، سبب)"""
    s = str(data.get("px_sym") or "").strip().upper().replace("/", "-")
    pv = data.get("px_p")
    if not s and pv in (None, "", 0, "0"):
        return None, None
    if s and "-" not in s:
        s += "-USDT"
    if not _NOTE_PX_RX.match(s):
        return None, "اكتب رمز العملة مثل XRP أو XRP-USDT"
    try:
        p = float(pv)
    except Exception:
        return None, "اكتب السعر رقماً"
    if not (math.isfinite(p) and p > 0):
        return None, "السعر يجب أن يكون أكبر من صفر"
    d = str(data.get("px_dir") or "auto")
    op = ">=" if d == "up" else "<=" if d == "down" else ""
    if not op:
        cur = _safe(_acc_price, s, default=0) or 0
        op = (">=" if p >= cur else "<=") if cur > 0 else ""          # لا سعر الآن ⇒ يُحدَّد الاتجاه في أول فحص
    return {"sym": s, "p": p, "op": op, "dir": d}, None


def notes_px_tick(now=None):
    """💲 كل 20 ثانية: ملاحظة سعرها وصل ⇒ تُعلَّم أولاً (لا تتكرر) ثم إشعار بعنوانها وسعر العملة فقط · 🔔 حتى مع الكتم ·
    السعر: أسعار اللوحة أولاً ثم الرابط العام (بلا مفاتيح) · السجل: سطر عام بلا عنوان ولا نص"""
    now = time.time() if now is None else now
    with _NOTES_LOCK:
        want = sorted({str((n.get("px") or {}).get("sym") or "") for n in notes_load() if n.get("px") and not n.get("px_done")} - {""})[:NOTE_PX_MAX]
    if not want:
        return 0
    px = {}
    for s in want:
        v = _safe(_acc_price, s, default=0) or 0
        if v > 0:
            px[s] = float(v)
    hit = []
    with _NOTES_LOCK:
        L = notes_load()
        ch = False
        for n in L:
            P = n.get("px") or {}
            s = P.get("sym")
            if not P or n.get("px_done") or s not in px:
                continue
            cur, tgt = px[s], float(P.get("p") or 0)
            if not P.get("op"):                                # الاتجاه من أول سعر معروف
                P["op"] = ">=" if tgt >= cur else "<="
                ch = True
                continue
            if (P["op"] == ">=" and cur >= tgt) or (P["op"] == "<=" and cur <= tgt):
                n["px_done"] = round(now, 3)
                ch = True
                hit.append((str(n.get("title") or "").strip(), s, cur, P["op"], tgt))
        if ch:
            save_json_atomic(NOTES_FILE, {"v": 1, "notes": L})
    for ti, s, cur, op, tgt in hit:
        msg = (f"💲 تذكير بالسعر: {ti[:80] or 'ملاحظة بلا عنوان'}\\n{s} وصل {_okx_num(cur)} ({'≥' if op == '>=' else '≤'} {_okx_num(tgt)})"
               "\\nافتحها من 📝 الملاحظات")
        DASH_EVENTS.insert(0, {"sym": s, "base": s.split("-")[0], "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "msg": msg})
        del DASH_EVENTS[40:]
        try:
            journal("notify", "💲 تذكير بملاحظة وصل سعرها — العنوان والنص لا يُكتبان في السجل", "info")
        except Exception:
            pass
        try:
            tg_send(msg, nolog=True)
        except Exception:
            pass
    return len(hit)


def notes_remind_loop():'''),
    ('''    while True:
        try:
            notes_remind_tick()
        except Exception:''',
     '''    while True:
        try:
            notes_remind_tick()
        except Exception:
            pass
        try:
            notes_px_tick()                                   # 💲 v3.36.86
        except Exception:'''),
    # الصفحة
    ('''   ${+n.rem>0?`<div class="noterem${n.rem_done?' done':''}">${n.rem_done?'✅ ذُكّرت':'⏰ تذكير'} ${noteWhen(n.rem)}</div>`:''}''',
     '''   ${+n.rem>0?`<div class="noterem${n.rem_done?' done':''}">${n.rem_done?'✅ ذُكّرت':'⏰ تذكير'} ${noteWhen(n.rem)}</div>`:''}
   ${n.px?`<div class="noterem${n.px_done?' done':''}">${n.px_done?'✅ ذُكّرت بالسعر':'💲 تذكير بالسعر'} <span dir="ltr">${gEsc(n.px.sym)} ${n.px.op==='<='?'≤':n.px.op==='>='?'≥':'='} ${stN(n.px.p)}</span></div>`:''}'''),
    ('''    «⏰ ذكّرني» اختياري: في موعده يصلك إشعار بعنوان الملاحظة فقط (ويبقى في 🔔 حتى مع الكتم) — النص والصور لا يخرجان.</p>''',
     '''    «⏰ ذكّرني» اختياري: في موعده يصلك إشعار بعنوان الملاحظة فقط (ويبقى في 🔔 حتى مع الكتم) — النص والصور لا يخرجان.
    و«💲 ذكّرني عند سعر» كذلك: حين يصل سعر العملة إلى ما كتبته.</p>'''),
    ('''    <span class="sthelp" style="margin:4px 0 0">في الموعد: إشعار بعنوان الملاحظة فقط — مرة واحدة</span></div></div>''',
     '''    <span class="sthelp" style="margin:4px 0 0">في الموعد: إشعار بعنوان الملاحظة فقط — مرة واحدة</span></div>
   <div class="fld" style="grid-column:1/-1"><label>💲 ذكّرني عند سعر (اختياري)</label><div class="notetop" style="margin:0;flex-wrap:wrap">
    <input id="notePxS" class="noteq" dir="ltr" placeholder="XRP" maxlength="24" style="max-width:130px" value="${gEsc(n&&n.px&&!n.px_done?String(n.px.sym).replace(/-USDT$/,''):'')}">
    <select id="notePxD" style="font:inherit"><option value="auto">حين يصل إليه</option><option value="up"${n&&n.px&&!n.px_done&&n.px.dir==='up'?' selected':''}>إذا صعد إليه أو أعلى</option>
     <option value="down"${n&&n.px&&!n.px_done&&n.px.dir==='down'?' selected':''}>إذا نزل إليه أو أقل</option></select>
    <input id="notePxP" class="noteq" dir="ltr" type="number" step="any" min="0" placeholder="السعر" style="max-width:150px" value="${n&&n.px&&!n.px_done?stN(n.px.p):''}">
    <button type="button" onclick="['notePxS','notePxP'].forEach(k=>{const i=$('#'+k);if(i)i.value=''})">✕ بلا تذكير سعر</button></div>
    <span class="sthelp" style="margin:4px 0 0">حين يصل سعر العملة إليه: إشعار بعنوان الملاحظة وسعر العملة فقط — مرة واحدة · «حين يصل إليه» يعرف الاتجاه من السعر الآن</span></div></div>'''),
    ('''     rem:(()=>{const v=($('#noteRem')||{}).value;const t=v?new Date(v).getTime():0;return isFinite(t)?t:0})()});''',
     '''     rem:(()=>{const v=($('#noteRem')||{}).value;const t=v?new Date(v).getTime():0;return isFinite(t)?t:0})(),
     px_sym:(($('#notePxS')||{}).value||'').trim(),px_p:(($('#notePxP')||{}).value||'').trim(),px_dir:($('#notePxD')||{}).value||'auto'});'''),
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
    print(f"✅ {len(R)} replacements · 🗺️ a small Earn node · ⚙️ without Earn · 📝 «💲 ذكّرني عند سعر» on notes · {p}")
