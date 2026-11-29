# p161 — v3.36.82 ⏰ «ذكّرني» for a note (the owner 28-11: «خلي ذكرني بس اختياري تجي اشعار»): optional date and time per note ⇒ at
#   that time one notice (Telegram and the phone app, as the mute allows) and always a line in 🔔 — even when muted · it fires once
#   (a time missed while the dashboard was off fires at the next start, saying it is late) · only the note's TITLE goes out in the
#   notice: the text and the pictures never leave the device, and the journal gets neither the title nor the text
#   python3 devtests/step/patches/p161_note_remind.py Holy_Dashboard.pyw
import os, sys

SERVER = r'''

NOTE_REM_MAX = 5 * 366 * 86400        # ⏰ الموعد حتى 5 سنوات للأمام
NOTE_REM_EVERY = 20.0


def _note_rem_parse(v, now=None):
    """⏰ الموعد من الصفحة (ملّي ثانية من ساعة الجهاز) ⇒ ثوانٍ · 0/فارغ = بلا تذكير · (None, سبب) لو غلط"""
    now = time.time() if now is None else now
    if v in (None, "", 0, "0", False):
        return 0.0, None
    try:
        t = float(v) / 1000.0
    except Exception:
        return None, "موعد التذكير غير صالح"
    if not math.isfinite(t):
        return None, "موعد التذكير غير صالح"
    if t < now - 60:
        return None, "موعد التذكير مضى — اختر وقتاً قادماً"
    if t > now + NOTE_REM_MAX:
        return None, "موعد التذكير بعيد جداً (الحد 5 سنوات)"
    return round(t, 3), None


def notes_remind_tick(now=None):
    """⏰ كل 20 ثانية: ملاحظة حان موعدها ⇒ تُعلَّم أولاً (لا تتكرر) ثم إشعار بعنوانها فقط · سطر 🔔 دائماً حتى مع الكتم ·
    السجل: سطر عام بلا عنوان ولا نص"""
    now = time.time() if now is None else now
    due = []
    with _NOTES_LOCK:
        L = notes_load()
        for n in L:
            try:
                r = float(n.get("rem") or 0)
            except Exception:
                continue
            if r > 0 and r <= now and not n.get("rem_done"):
                n["rem_done"] = round(now, 3)
                due.append((r, str(n.get("title") or "").strip()))
        if due:
            save_json_atomic(NOTES_FILE, {"v": 1, "notes": L})
    for r, ti in due:
        late = now - r > 600
        msg = (f"⏰ تذكير: {ti[:80] or 'ملاحظة بلا عنوان'}"
               + (f" (موعده كان {datetime.fromtimestamp(r).strftime('%Y-%m-%d %H:%M')})" if late else "")
               + "\nافتحها من 📝 الملاحظات")
        DASH_EVENTS.insert(0, {"sym": "", "base": "", "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "msg": msg})
        del DASH_EVENTS[40:]
        try:
            journal("notify", "⏰ تذكير بملاحظة حان موعده — العنوان والنص لا يُكتبان في السجل", "info")
        except Exception:
            pass
        try:
            tg_send(msg, nolog=True)
        except Exception:
            pass
    return len(due)


def notes_remind_loop():
    while True:
        try:
            notes_remind_tick()
        except Exception:
            pass
        time.sleep(NOTE_REM_EVERY)
'''

R = [
    ('''        own = list((cur or {}).get("imgs") or [])
        keep = [x for x in (data.get("imgs") or []) if isinstance(x, str) and x in own]''',
     '''        rem, why = _note_rem_parse(data.get("rem"))        # ⏰ v3.36.82: «ذكّرني» اختياري
        if why:
            return {"ok": False, "msg": "⏰ " + why}
        own = list((cur or {}).get("imgs") or [])
        keep = [x for x in (data.get("imgs") or []) if isinstance(x, str) and x in own]'''),
    ('''        gone = [x for x in own if x not in keep]
        cur.update(title=title, text=text, imgs=keep + made, t_edit=now)''',
     '''        gone = [x for x in own if x not in keep]
        if float(cur.get("rem") or 0) != rem:
            cur.pop("rem_done", None)                         # ⏰ موعد جديد ⇒ يذكّر من جديد
        cur["rem"] = rem
        cur.update(title=title, text=text, imgs=keep + made, t_edit=now)'''),
    ('''        save_json_atomic(NOTES_FILE, {"v": 1, "notes": L})
        _note_img_drop(gone)
        return {"ok": True, "id": cur["id"], "msg": "📝 حُفظت الملاحظة"}
''',
     '''        save_json_atomic(NOTES_FILE, {"v": 1, "notes": L})
        _note_img_drop(gone)
        return {"ok": True, "id": cur["id"], "msg": "📝 حُفظت الملاحظة" + (" · ⏰ يصلك التذكير في موعده" if rem else "")}
''' + SERVER),
    # tg_send: nolog ⇒ نص الإشعار لا يدخل السجل (تذكير الملاحظة)
    ('''def tg_send(text, force=False, plain=False):''', '''def tg_send(text, force=False, plain=False, nolog=False):'''),
    ('''            journal("notify", "✈️ " + str(text)[:1800], "ok")''',
     '''            journal("notify", "✈️ " + ("⏰ تذكير بملاحظة — العنوان والنص لا يُكتبان في السجل" if nolog else str(text)[:1800]), "ok")'''),
    ('''        journal("notify", "✈️ لم يُرسَل: " + TG_DIAG["last"] + " — " + str(text)[:300], "err", rl="tgfail:" + str(j.get('description', ''))[:60])''',
     '''        journal("notify", "✈️ لم يُرسَل: " + TG_DIAG["last"] + " — " + ("⏰ تذكير بملاحظة" if nolog else str(text)[:300]), "err", rl="tgfail:" + str(j.get('description', ''))[:60])'''),
    ('''        threading.Thread(target=balances_loop, daemon=True).start()''',
     '''        threading.Thread(target=balances_loop, daemon=True).start()
        threading.Thread(target=notes_remind_loop, daemon=True).start()   # ⏰ v3.36.82: تذكير الملاحظات'''),
    # الواجهة
    ('''function noteCard(n){const im=n.imgs||[];
  return `<div class="note${n.pin?' pinned':''}" data-id="${n.id}">
   <div class="noteh"><b class="notet">${n.pin?'📌 ':''}${gEsc(n.title||'بلا عنوان')}</b><span class="notew">${noteWhen(n.t_edit||n.t)}</span></div>''',
     '''function noteRemIn(t){if(!(+t>0))return '';const d=new Date(+t*1000),p=x=>String(x).padStart(2,'0');
  return d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate())+'T'+p(d.getHours())+':'+p(d.getMinutes())}
function noteCard(n){const im=n.imgs||[];
  return `<div class="note${n.pin?' pinned':''}" data-id="${n.id}">
   <div class="noteh"><b class="notet">${n.pin?'📌 ':''}${gEsc(n.title||'بلا عنوان')}</b><span class="notew">${noteWhen(n.t_edit||n.t)}</span></div>
   ${+n.rem>0?`<div class="noterem${n.rem_done?' done':''}">${n.rem_done?'✅ ذُكّرت':'⏰ تذكير'} ${noteWhen(n.rem)}</div>`:''}'''),
    ('''   <p class="sthelp">كتابات وصور للتذكير. تُحفظ في جهازك فقط (مجلد اللوحة) ولا تُرسل إلى أي جهة، ويمكنك تعديلها متى شئت.</p>''',
     '''   <p class="sthelp">كتابات وصور للتذكير. تُحفظ في جهازك فقط (مجلد اللوحة) ولا تُرسل إلى أي جهة، ويمكنك تعديلها متى شئت.
    «⏰ ذكّرني» اختياري: في موعده يصلك إشعار بعنوان الملاحظة فقط (ويبقى في 🔔 حتى مع الكتم) — النص والصور لا يخرجان.</p>'''),
    ('''   <div class="fld" style="grid-column:1/-1"><label>النص</label><textarea id="noteTx" rows="8" class="notetx">${gEsc(n?n.text||'':'')}</textarea></div></div>''',
     '''   <div class="fld" style="grid-column:1/-1"><label>النص</label><textarea id="noteTx" rows="8" class="notetx">${gEsc(n?n.text||'':'')}</textarea></div>
   <div class="fld" style="grid-column:1/-1"><label>⏰ ذكّرني (اختياري)</label><div class="notetop" style="margin:0"><input id="noteRem" type="datetime-local" class="noteq" value="${n&&!n.rem_done?noteRemIn(n.rem):''}">
    <button type="button" onclick="const i=$('#noteRem');if(i)i.value=''">✕ بلا تذكير</button></div>
    <span class="sthelp" style="margin:4px 0 0">في الموعد: إشعار بعنوان الملاحظة فقط — مرة واحدة</span></div></div>'''),
    ('''{act:'save',id:_NED.id,title:($('#noteTi')||{}).value||'',text:($('#noteTx')||{}).value||'',imgs:_NED.imgs,new_imgs:_NED.add}''',
     '''{act:'save',id:_NED.id,title:($('#noteTi')||{}).value||'',text:($('#noteTx')||{}).value||'',imgs:_NED.imgs,new_imgs:_NED.add,
     rem:(()=>{const v=($('#noteRem')||{}).value;const t=v?new Date(v).getTime():0;return isFinite(t)?t:0})()}'''),
]

CSS = '''.noterem{font-size:11.5px;color:var(--amber);margin:2px 0 4px}.noterem.done{color:var(--mut2)}
'''

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    a = "/* 📝 v3.36.81: الملاحظات */"
    if s.count(a) != 1:
        print("❌ CSS anchor not found once — nothing written"); sys.exit(1)
    s = s.replace(a, a + "\n" + CSS.strip(), 1)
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
    print(f"✅ {len(R)} replacements + CSS · ⏰ note reminder (title only · once · 🔔 even when muted) · {p}")
