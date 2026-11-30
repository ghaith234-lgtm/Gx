# p179 — v3.36.87 (the owner 30-11: «خلي تنبيه السعر في الملاحظات يجي كل ساعه حتى ما يضيع ويه الاشعارات وينطفي من الملاحظات · الشريط الي
#   يتحرك … وخلي بالاعدادات الموجودة اتجاه · عند رفع التحديث وترسيت السيرفر تاتيني اشعارات ، اريد ياتي اشعار البوتات المشتفلة باشعار واحد
#   ورقم تحديث الداشبورد بأشعار واخر التداولات زيله»):
#   · 💲 the note's price reminder repeats every hour once the price was reached (with the price now) — until «🔕 أوقف تذكير السعر» on
#     the note · a new price re-arms it
#   · 📈 the moving strips (prices · indicators) take a direction in their settings: toward the left (as before) or toward the right
#   · 🖥️ at the dashboard's start ONE notice with its version («الإصدار v… · تحدّثت من v…» · how long it was off) · then ONE notice with
#     the bots running (instead of one notice per bot relaunched by the guard) · the trades the bots record while catching up after the
#     start are not sent one by one: for the first two minutes after the guard's start-up pass the trade notices only mark what is seen
#     (Telegram · the phone · 🔔) — the trades stay in the bots' logs, cards and books
#   python3 devtests/step/patches/p179_boot_px_dir.py Holy_Dashboard.pyw
import os, sys

R = [
    # ١ · الإقلاع: إصدار اللوحة بإشعار واحد · البوتات بإشعار واحد · صمت التداولات أول دقيقتين
    ('''def _hb_write():
    try: save_json_atomic(HEARTBEAT, {"t": time.time(), "pid": os.getpid()})
    except Exception: pass''',
     '''_BOOT = {"t0": time.time(), "quiet": time.time() + 600.0}   # 🖥️ v3.36.87: صمت إشعارات التداول حتى دقيقتين بعد جولة الحارس الأولى (حد أقصى 10 دقائق)
BOOT_QUIET_S = 120.0


def boot_quiet():
    """🖥️ v3.36.87: أول دقائق التشغيل — إشعارات التداول (ما تلحقه البوتات بعد الإقلاع) تُعلَّم مقروءة بلا إرسال"""
    return time.time() < _BOOT["quiet"]


def _hb_write():
    try: save_json_atomic(HEARTBEAT, {"t": time.time(), "pid": os.getpid(), "v": APP_VERSION})
    except Exception: pass'''),
    ('''def _boot_notice_inner():
    prev = load_json(HEARTBEAT) or {}
    last = float(prev.get("t") or 0)
    _hb_write()
    if last <= 0:
        tg_send("🚀 *[اللوحة تعمل]*\\nبدأت لأول مرة على هذا الجهاز.")
        return
    gap = time.time() - last
    if gap < 180:
        return                       # إعادة تشغيل عادية — لا داعي للإزعاج
    mins = gap / 60.0
    dur = (f"{mins:.0f} دقيقة" if mins < 90 else
           f"{mins/60:.1f} ساعة" if mins < 1440 else f"{mins/1440:.1f} يوم")
    when = time.strftime("%Y-%m-%d %H:%M", time.localtime(last))
    tg_send(f"⚡ *[عادت اللوحة]*\\nكانت متوقفة `{dur}`\\n"
            f"آخر نبضة: `{when}`\\nسيعيد الحارس إطلاق البوتات تلقائياً.")''',
     '''def _boot_notice_inner():
    """🖥️ v3.36.87: إشعار واحد عند كل تشغيل للوحة — رقم إصدارها (وما تحدّثت منه) ومدة التوقف إن طالت"""
    prev = load_json(HEARTBEAT) or {}
    last = float(prev.get("t") or 0)
    pv = str(prev.get("v") or "")
    _hb_write()
    L = [f"🖥️ *اللوحة تعمل* — الإصدار `v{APP_VERSION}`"]
    if last <= 0:
        L.append("أول تشغيل على هذا الجهاز")
    elif pv and pv != APP_VERSION:
        L.append(f"🆕 تحدّثت من `v{pv}`")
    elif pv:
        L.append("إعادة تشغيل بالإصدار نفسه")
    gap = time.time() - last if last > 0 else 0
    if gap >= 180:
        mins = gap / 60.0
        dur = (f"{mins:.0f} دقيقة" if mins < 90 else
               f"{mins/60:.1f} ساعة" if mins < 1440 else f"{mins/1440:.1f} يوم")
        when = time.strftime("%Y-%m-%d %H:%M", time.localtime(last))
        L.append(f"⏸️ كانت متوقفة `{dur}` (آخر نبضة `{when}`)")
    tg_send("\\n".join(L))'''),
    ('''def watchdog_loop():
    time.sleep(3)
    # عند الإقلاع: شغّل كل بوت معلَّم auto_restart (إقلاع مع ويندوز = اللوحة تقلع والبوتات وراها)
    for b in bot_dirs().values():
        if b["cfg"].get("auto_restart") and WATCHDOG["on"]:
            sp, _, _ = paths_of(b)
            if not is_alive(b["dir"], sp)[0]:
                ok, _ = launch(b)
                if ok:
                    _tg_b(b, f"🤖 *الحارس* — أعاد إطلاق `{b['symbol']}` عند الإقلاع")
            time.sleep(0.6)
    while True:''',
     '''def _wd_boot_pass(pause=0.6):
    """🤖 عند الإقلاع: شغّل كل بوت معلَّم auto_restart (إقلاع مع ويندوز = اللوحة تقلع والبوتات وراها) ·
    🖥️ v3.36.87: ثم إشعار **واحد** بالبوتات العاملة (بدل إشعار لكل بوت) · ثم دقيقتان من صمت إشعارات التداول"""
    re_ = []
    for b in bot_dirs().values():
        if b["cfg"].get("auto_restart") and WATCHDOG["on"]:
            sp, _, _ = paths_of(b)
            if not is_alive(b["dir"], sp)[0]:
                ok, _ = launch(b)
                if ok and not b["cfg"].get("is_demo"):
                    re_.append(b["dir"])
            time.sleep(pause)
    real = [b for b in bot_dirs().values() if not b["cfg"].get("is_demo")]
    run, off = [], []
    for b in real:
        try:
            on = b["dir"] in re_ or bool(is_alive(b["dir"], paths_of(b)[0])[0])     # أُطلق الآن بنجاح ⇒ يعمل
        except Exception:
            on = b["dir"] in re_
        lb = f"{(_BOT_KINDS.get(str(b['cfg'].get('bot_type') or 'grid')) or {}).get('ico', '🤖')} {b['symbol']}"
        (run if on else off).append(lb)
    if real:
        tg_send(f"🤖 *البوتات بعد التشغيل* — تعمل `{len(run)}` من `{len(real)}`\\n"
                + (" · ".join(run[:40]) + (f" · و{len(run) - 40} غيرها" if len(run) > 40 else "") if run else "لا بوت يعمل")
                + (f"\\n🔄 أعاد الحارس إطلاق `{len(re_)}` منها" if re_ else "")
                + (f"\\n⏸️ متوقفة: " + " · ".join(off[:20]) + (f" · و{len(off) - 20} غيرها" if len(off) > 20 else "") if off else ""))
    _BOOT["quiet"] = min(_BOOT["quiet"], time.time() + BOOT_QUIET_S)
    return run, off, re_


def watchdog_loop():
    time.sleep(3)
    _safe(_wd_boot_pass, default=None)
    while True:'''),
    ('''_TG_DEMO = threading.local()''',
     '''_TG_DEMO = threading.local()
_TG_QUIET = threading.local()          # 🖥️ v3.36.87: حلقة الإشعارات أول دقائق التشغيل ⇒ تُعلَّم مقروءة بلا إرسال'''),
    ('''def tg_send(text, force=False, plain=False, nolog=False):
    if getattr(_TG_DEMO, "on", False):                 # 🧪 v3.36.59: فعل يخص بوت ديمو ⇒ ولا إشعار (ولا حتى «إجباري»)
        return False''',
     '''def tg_send(text, force=False, plain=False, nolog=False):
    if getattr(_TG_DEMO, "on", False):                 # 🧪 v3.36.59: فعل يخص بوت ديمو ⇒ ولا إشعار (ولا حتى «إجباري»)
        return False
    if getattr(_TG_QUIET, "on", False):                # 🖥️ v3.36.87: تداولات ما بعد الإقلاع — مقروءة بلا إرسال
        return False'''),
    ('''def notifier_loop():
    while True:
        try:
            _FATE_USD.clear()''',
     '''def notifier_loop():
    while True:
        _TG_QUIET.on = boot_quiet()                       # 🖥️ v3.36.87: أول دقيقتين بعد الإقلاع — آخر التداولات لا تُرسل
        try:
            _FATE_USD.clear()'''),
    ('''            if v is None:
                if R["init"]:
                    R["seq"] += 1
                    v = [R["seq"], now]''',
     '''            if v is None:
                if R["init"] and (not boot_quiet() or k.startswith("dash|")):   # 🖥️ v3.36.87: أسطر البوتات أول دقائق التشغيل = نقطة البداية (إشعارات اللوحة نفسها تبقى جديدة)
                    R["seq"] += 1
                    v = [R["seq"], now]'''),
    ('''        tg_send(f"🔌 *[اللوحة تنطفئ]*\\nكان يعمل `{alive}` بوت.\\n"
                f"سبب الإشارة: `{signum}`\\nراح أنبّهك لما ترجع.")''',
     '''        tg_send(f"🔌 *اللوحة تتوقف* — كان يعمل `{alive}` بوت · الإشارة `{signum}`\\n"
                "حين تعود تصلك رسالة برقم إصدارها ثم رسالة بالبوتات العاملة")          # 🖥️ v3.36.87: بالفصحى'''),
    # ٢ · تذكير السعر يتكرر كل ساعة حتى «🔕 أوقف»
    ('''NOTE_PX_MAX = 30                       # 💲 عملات بالجولة على الأكثر''',
     '''NOTE_PX_MAX = 30                       # 💲 عملات بالجولة على الأكثر
NOTE_PX_REPEAT = 3600.0                # 💲 v3.36.87: بعد الوصول يتكرر كل ساعة حتى «🔕 أوقف تذكير السعر»'''),
    ('''        want = sorted({str((n.get("px") or {}).get("sym") or "") for n in notes_load() if n.get("px") and not n.get("px_done")} - {""})[:NOTE_PX_MAX]''',
     '''        want = sorted({str((n.get("px") or {}).get("sym") or "") for n in notes_load() if n.get("px") and not n.get("px_off")
                       and (not n.get("px_done") or now - float(n.get("px_last") or n.get("px_done") or 0) >= NOTE_PX_REPEAT)} - {""})[:NOTE_PX_MAX]'''),
    ('''            P = n.get("px") or {}
            s = P.get("sym")
            if not P or n.get("px_done") or s not in px:
                continue
            cur, tgt = px[s], float(P.get("p") or 0)''',
     '''            P = n.get("px") or {}
            s = P.get("sym")
            if not P or n.get("px_off"):
                continue
            if n.get("px_done"):                               # 🔁 وصل قبل ⇒ تكرار كل ساعة حتى «🔕 أوقف»
                if now - float(n.get("px_last") or n.get("px_done") or 0) >= NOTE_PX_REPEAT:
                    n["px_last"] = round(now, 3)
                    ch = True
                    hit.append((str(n.get("title") or "").strip(), s, px.get(s), P.get("op") or ">=", float(P.get("p") or 0), True))
                continue
            if s not in px:
                continue
            cur, tgt = px[s], float(P.get("p") or 0)'''),
    ('''            if (P["op"] == ">=" and cur >= tgt) or (P["op"] == "<=" and cur <= tgt):
                n["px_done"] = round(now, 3)
                ch = True
                hit.append((str(n.get("title") or "").strip(), s, cur, P["op"], tgt))''',
     '''            if (P["op"] == ">=" and cur >= tgt) or (P["op"] == "<=" and cur <= tgt):
                n["px_done"] = n["px_last"] = round(now, 3)
                ch = True
                hit.append((str(n.get("title") or "").strip(), s, cur, P["op"], tgt, False))'''),
    ('''    for ti, s, cur, op, tgt in hit:
        msg = (f"💲 تذكير بالسعر: {ti[:80] or 'ملاحظة بلا عنوان'}\\n{s} وصل {_okx_num(cur)} ({'≥' if op == '>=' else '≤'} {_okx_num(tgt)})"
               "\\nافتحها من 📝 الملاحظات")''',
     '''    for ti, s, cur, op, tgt, again in hit:
        if again:
            msg = (f"💲 تذكير بالسعر (يتكرر كل ساعة): {ti[:80] or 'ملاحظة بلا عنوان'}\\n{s} وصل {'≥' if op == '>=' else '≤'} {_okx_num(tgt)}"
                   + (f" · الآن {_okx_num(cur)}" if cur else "") + "\\n🔕 أوقفه من 📝 الملاحظات")
        else:
            msg = (f"💲 تذكير بالسعر: {ti[:80] or 'ملاحظة بلا عنوان'}\\n{s} وصل {_okx_num(cur)} ({'≥' if op == '>=' else '≤'} {_okx_num(tgt)})"
                   "\\n🔁 يتكرر كل ساعة حتى توقفه من 📝 الملاحظات")'''),
    ('''            if (_px0.get("sym"), float(_px0.get("p") or 0), _px0.get("dir")) != (px["sym"], px["p"], px["dir"]):
                cur.pop("px_done", None)                      # 💲 سعر جديد ⇒ يذكّر من جديد
                cur["px"] = px''',
     '''            if (_px0.get("sym"), float(_px0.get("p") or 0), _px0.get("dir")) != (px["sym"], px["p"], px["dir"]):
                for _k in ("px_done", "px_last", "px_off"):
                    cur.pop(_k, None)                         # 💲 سعر جديد ⇒ يذكّر من جديد
                cur["px"] = px'''),
    ('''        if act == "del":
            L = [n for n in L if n.get("id") != nid]''',
     '''        if act == "px_off":                               # 🔕 v3.36.87: إيقاف تكرار تذكير السعر
            if not cur.get("px"):
                return {"ok": False, "msg": "لا تذكير سعر في هذه الملاحظة"}
            cur["px_off"] = round(time.time(), 3)
            save_json_atomic(NOTES_FILE, {"v": 1, "notes": L})
            return {"ok": True, "msg": "🔕 أُوقف تذكير السعر لهذه الملاحظة"}
        if act == "del":
            L = [n for n in L if n.get("id") != nid]'''),
    ('''   ${n.px?`<div class="noterem${n.px_done?' done':''}">${n.px_done?'✅ ذُكّرت بالسعر':'💲 تذكير بالسعر'} <span dir="ltr">${gEsc(n.px.sym)} ${n.px.op==='<='?'≤':n.px.op==='>='?'≥':'='} ${stN(n.px.p)}</span></div>`:''}''',
     '''   ${n.px?`<div class="noterem${n.px_off?' done':''}">${n.px_off?'🔕 أُوقف تذكير السعر':n.px_done?'🔁 وصل السعر — يذكّرك كل ساعة':'💲 تذكير بالسعر'} <span dir="ltr">${gEsc(n.px.sym)} ${n.px.op==='<='?'≤':n.px.op==='>='?'≥':'='} ${stN(n.px.p)}</span>
     ${n.px_done&&!n.px_off?`<button class="ernbtn" onclick="notePxOff('${n.id}')">🔕 أوقف تذكير السعر</button>`:''}</div>`:''}'''),
    ('''async function notePin(id){''',
     '''async function notePxOff(id){try{const r=await api('/api/notes',{act:'px_off',id});toast(r.msg,r.ok)}catch(e){}openNotes()}
async function notePin(id){'''),
    ('''value="${gEsc(n&&n.px&&!n.px_done?String(n.px.sym).replace(/-USDT$/,''):'')}">''',
     '''value="${gEsc(n&&n.px&&!n.px_off?String(n.px.sym).replace(/-USDT$/,''):'')}">'''),
    ('''<option value="up"${n&&n.px&&!n.px_done&&n.px.dir==='up'?' selected':''}>''', '''<option value="up"${n&&n.px&&!n.px_off&&n.px.dir==='up'?' selected':''}>'''),
    ('''<option value="down"${n&&n.px&&!n.px_done&&n.px.dir==='down'?' selected':''}>''', '''<option value="down"${n&&n.px&&!n.px_off&&n.px.dir==='down'?' selected':''}>'''),
    ('''value="${n&&n.px&&!n.px_done?stN(n.px.p):''}">''', '''value="${n&&n.px&&!n.px_off?stN(n.px.p):''}">'''),
    ('''    <span class="sthelp" style="margin:4px 0 0">حين يصل سعر العملة إليه: إشعار بعنوان الملاحظة وسعر العملة فقط — مرة واحدة · «حين يصل إليه» يعرف الاتجاه من السعر الآن</span></div></div>''',
     '''    <span class="sthelp" style="margin:4px 0 0">حين يصل سعر العملة إليه: إشعار بعنوان الملاحظة وسعر العملة فقط — ثم يتكرر كل ساعة حتى تضغط «🔕 أوقف تذكير السعر» على الملاحظة ·
     «حين يصل إليه» يعرف الاتجاه من السعر الآن</span></div></div>'''),
    # ٣ · اتجاه حركة الشريطين
    ('''    return {"on": bool(c.get("ticker_on", True)), "coins": coins[:20],
            "speed": max(20, min(180, int(c.get("ticker_speed") or 45)))}''',
     '''    return {"on": bool(c.get("ticker_on", True)), "coins": coins[:20],
            "speed": max(20, min(180, int(c.get("ticker_speed") or 45))),
            "dir": "right" if c.get("ticker_dir") == "right" else "left"}      # 📈 v3.36.87: اتجاه الحركة'''),
    ('''    return {"on": c["on"], "coins": c["coins"], "speed": c["speed"], "rows": TICKER["rows"],''',
     '''    return {"on": c["on"], "coins": c["coins"], "speed": c["speed"], "dir": c["dir"], "rows": TICKER["rows"],'''),
    ('''                _c["ticker_speed"] = max(20, min(180, int(v.get("speed") or 45)))''',
     '''                _c["ticker_speed"] = max(20, min(180, int(v.get("speed") or 45)))
                _c["ticker_dir"] = "right" if v.get("dir") == "right" else "left"      # 📈 v3.36.87'''),
    ('''        oninput="$('#tk_spv').textContent=this.value+'s'" style="flex:1"> <b id="tk_spv">${+T.speed||45}s</b></div>''',
     '''        oninput="$('#tk_spv').textContent=this.value+'s'" style="flex:1"> <b id="tk_spv">${+T.speed||45}s</b></div>
    <div style="margin-top:10px;font-size:12px;display:flex;align-items:center;gap:8px;flex-wrap:wrap">↔️ اتجاه الحركة (الشريطان):
      <select id="tk_dir" style="font:inherit"><option value="left"${T.dir!=='right'?' selected':''}>⬅️ نحو اليسار</option>
      <option value="right"${T.dir==='right'?' selected':''}>➡️ نحو اليمين</option></select></div>'''),
    ('''  const v={on:b.dataset.off!=='1',coins:TKC,speed:+(($('#tk_sp')||{}).value||45),''',
     '''  const v={on:b.dataset.off!=='1',coins:TKC,speed:+(($('#tk_sp')||{}).value||45),dir:(($('#tk_dir')||{}).value||'left'),'''),
    ('''  TAPES.p.setLoop(Math.max(20,+T.speed||45));''',
     '''  TAPES.p.setLoop(Math.max(20,+T.speed||45));TAPES.p.setDir(T.dir==='right'?-1:1);'''),
    ('''  TAPES.i.setLoop(Math.max(30,(+((DATA||{}).ticker||{}).speed||45)*1.4));''',
     '''  TAPES.i.setLoop(Math.max(30,(+((DATA||{}).ticker||{}).speed||45)*1.4));TAPES.i.setDir((((DATA||{}).ticker||{}).dir)==='right'?-1:1);'''),
    ('''  target(){return (this.hover||this.covered||document.documentElement.classList.contains('lite'))?0:-this.auto}''',
     '''  target(){return (this.hover||this.covered||document.documentElement.classList.contains('lite'))?0:-this.auto*(this.dir||1)}
  setDir(d){d=d<0?-1:1;if(this.dir===d)return;this.dir=d;if(this.anim)this.halt();this.kick()}   // 📈 v3.36.87: 1 نحو اليسار · −1 نحو اليمين'''),
    ('''  kick(){ if(this.anim){ if(this.gpu()&&this.target()===-this.as&&this.ah===this.hw)return; this.halt() }''',
     '''  kick(){ if(this.anim){ if(this.gpu()&&this.target()===-this.as*(this.dir||1)&&this.ah===this.hw)return; this.halt() }'''),
    ('''  cur(){const a=this.anim; if(!a)return this.x; return -((((a.currentTime||0)/1000)*this.as)%(this.ah||1))}
  halt(){ if(!this.anim)return; this.x=this.cur(); this.wrapX(); this.v=-this.as; this.anim.cancel(); this.anim=null; this._t=null; this.apply() }
  glide(){ const h=this.hw; if(h<=0||!this.auto)return; this.as=this.auto; this.ah=h;
    this.anim=this.i.animate([{transform:'translate3d(0px,0,0)'},{transform:`translate3d(${(-h).toFixed(1)}px,0,0)`}],{duration:h/this.as*1000,iterations:Infinity,easing:'linear'});
    this.anim.currentTime=(-this.x/this.as)*1000 }''',
     '''  cur(){const a=this.anim; if(!a)return this.x; const p=(((a.currentTime||0)/1000)*this.as)%(this.ah||1);
    return (this.dir||1)<0?-(this.ah||1)+p:-p}
  halt(){ if(!this.anim)return; this.x=this.cur(); this.wrapX(); this.v=-this.as*(this.dir||1); this.anim.cancel(); this.anim=null; this._t=null; this.apply() }
  glide(){ const h=this.hw; if(h<=0||!this.auto)return; this.as=this.auto; this.ah=h; const r=(this.dir||1)<0;
    const a0=r?`translate3d(${(-h).toFixed(1)}px,0,0)`:'translate3d(0px,0,0)',a1=r?'translate3d(0px,0,0)':`translate3d(${(-h).toFixed(1)}px,0,0)`;
    this.anim=this.i.animate([{transform:a0},{transform:a1}],{duration:h/this.as*1000,iterations:Infinity,easing:'linear'});
    this.anim.currentTime=(r?(this.x+h):-this.x)/this.as*1000 }'''),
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
    print(f"✅ {len(R)} replacements · 🖥️ one notice for the version and one for the bots · no catch-up trades at start · 💲 hourly until stopped · 📈 the strips' direction · {p}")
