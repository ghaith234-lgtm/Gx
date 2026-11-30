# p181 — v3.36.88 (the owner 30-11: «خلي فيه ٣ و ٥ واشعارات التوقعات … اي شيله خلي شي توضيحي مثل الاشعارات»): the moving strip under the
#   prices becomes «📰 شريط السوق والأحداث» — no more per-coin readings; clear sentences instead:
#   · ⑤ the market as a whole, always: the money coming in (stablecoins) · Bitcoin's share · USDT's share · the Coinbase premium · the
#     whole market's size — each «name: what it means» with its number (coloured by its direction)
#   · ③ + 🔮 what happened, last 24 hours: the market notices themselves (📲 and 👁 — the same sentences as the notices, newest first,
#     «منذ …») + the next high-impact US news within 24 hours («⏰ بعد 3 س 20 د: التضخم الأمريكي …») · nothing ⇒ «لا أحداث خاصة …»
#   · a tap on an item opens its window (📈 the market · the notices' record) — a drag still drags
#   · 📅 the US news names stay Arabic without Latin letters («الوظائف الأمريكية (NFP)» ⇒ «الوظائف الأمريكية») — before, any name with a
#     Latin abbreviation became «خبر اقتصادي أمريكي عالي التأثير» (in the 30-minute notice too)
#   Display only (the market's public readings and the dashboard's own notices) · cached 30 s.
#   python3 devtests/step/patches/p181_tape_events.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''def indic_view():
    c = indic_cfg()''',
     '''_TAPE_IT = {"t": 0.0, "v": []}


def tape_items(now=None):
    """📰 v3.36.88: شريط السوق والأحداث — جمل واضحة مثل الإشعارات (المالك: «خلي فيه ٣ و ٥ واشعارات التوقعات … شيله خلي شي توضيحي»):
    ما حدث آخر 24 ساعة (تنبيهات السوق نفسها · الأحدث أولاً) + موعد الخبر الأمريكي القادم خلال 24 ساعة + السوق كله دائماً — عرض فقط"""
    now = now or time.time()
    if now - _TAPE_IT["t"] < 30 and _TAPE_IT["v"]:
        return _TAPE_IT["v"]
    ev, seen = [], set()
    for x in _sg_st().get("log") or []:
        try:
            ts = float(x.get("ts") or 0)
        except Exception:
            continue
        t = str(x.get("t") or "").strip()
        if now - ts > 86400 or not t or t in seen:
            continue
        seen.add(t)
        ev.append({"k": f"e:{int(ts)}:{t[:40]}", "g": "e", "ico": "🌐" if str(x.get("sym")) == "السوق" else "📣", "t": t,
                   "sub": str(x.get("b") or "")[:300], "ts": int(ts), "go": "log"})
        if len(ev) >= 10:
            break
    if not ev:
        ev.append({"k": "e:none", "g": "e", "ico": "✅", "t": "لا أحداث خاصة في السوق خلال آخر 24 ساعة", "go": "log"})
    out = ev
    try:
        cal = sorted(((_pro_db().get("cal") or {}).get("ev") or []), key=lambda x: float(x.get("t") or 0))
        nx = next((x for x in cal if x.get("im") == "h" and 0 < float(x.get("t") or 0) - now <= 86400), None)
    except Exception:
        nx = None
    if nx:
        dt = float(nx["t"]) - now
        nm = _cal_ar(nx.get("ti"))
        out.append({"k": f"c:{int(nx['t'])}", "g": "c", "ico": "⏰", "t": f"بعد {int(dt // 3600)} س {int(dt % 3600 // 60)} د: {nm} — الحركة حوله عادةً أكبر من المعتاد",
                    "go": "mkt"})
    for r in (_safe(mkt_view, default=None) or {}).get("rows") or []:
        if r.get("k") in ("st", "btcd", "usdtd", "cb", "mc") and "يسجّل" not in str(r.get("txt") or ""):
            out.append({"k": "m:" + r["k"], "g": "m", "ico": r.get("ico") or "🌐", "t": f"{r.get('name')}: {r.get('txt')}", "v": r.get("val"),
                        "s": r.get("s") or 0, "sub": str(r.get("sub") or ""), "go": "mkt"})
    _TAPE_IT.update(t=now, v=out)
    return out


def indic_view():
    c = indic_cfg()'''),
    ('''            "cs": _safe(_tape_sum, default={})}                                  # 🎞️ v3.36.27: ملخص كل عملة للشريط''',
     '''            "cs": _safe(_tape_sum, default={}),                                  # 🎞️ v3.36.27: ملخص كل عملة (نافذة 📊)
            "items": _safe(tape_items, default=[])}                              # 📰 v3.36.88: الشريط — السوق كله وما حدث فيه'''),
    ('''  if(!I.on||(!rows.length&&f.v==null)){el.style.display='none';fcShow(false);indBtnSync(d);return}''',
     '''  const its=I.items||[];
  if(!I.on||(!its.length&&f.v==null)){el.style.display='none';fcShow(false);indBtnSync(d);return}'''),
    ('''<div id="tape2" class="tape tape2" style="display:none" title="مؤشرات العملات المختارة — من ⚙️ الإعدادات ← 📈 شريط الأسعار">''',
     '''<div id="tape2" class="tape tape2" style="display:none" title="السوق كله وما حدث فيه آخر 24 ساعة — اضغط أي عنصر لتفتح تفاصيله · من ⚙️ الإعدادات ← 📈 شريط الأسعار">'''),
    ('''      <div style="font-size:12px;color:var(--mut2);max-width:60%">📊 <b>شريط المؤشرات</b> تحته — لكل عملة: الاتجاه · القوة النسبية ·
        تذبذب الساعة · موقع السعر بمدى 7 أيام. ببدايته زر «📊 المؤشرات» (فيه الخوف والطمع). (نفس العملات المختارة)</div>''',
     '''      <div style="font-size:12px;color:var(--mut2);max-width:60%">📰 <b>شريط السوق والأحداث</b> تحته — السوق كله (السيولة · حصة البيتكوين ·
        علاوة كوينبيس …) وما حدث فيه آخر 24 ساعة (تنبيهات السوق والتوقعات · موعد الخبر الأمريكي القادم) بجمل واضحة · اضغط أي عنصر لتفتح
        تفاصيله. ببدايته زر «📊 المؤشرات» (فيه الخوف والطمع).</div>'''),
]

R += [
    ('''        nm = _cal_name(x.get("ti"))
        if re.search(r"[A-Za-z]", nm or ""):
            nm = "خبر اقتصادي أمريكي عالي التأثير"
        g = time.gmtime(t)''',
     '''        nm = _cal_ar(x.get("ti"))
        g = time.gmtime(t)'''),
    ('''_AR_WD = (''',
     '''def _cal_ar(ti):
    """📅 v3.36.88: اسم الخبر بالعربية بلا حروف لاتينية — «الوظائف الأمريكية (NFP)» ⇐ «الوظائف الأمريكية» (قبل: أي اسم فيه اختصار لاتيني
    كان يصير «خبر اقتصادي أمريكي عالي التأثير») · اسم بلا ترجمة ⇐ «خبر اقتصادي أمريكي عالي التأثير»"""
    nm = re.sub(r"\\s*\\([A-Za-z0-9 .&/+-]+\\)", "", _cal_name(ti) or "").strip()
    return nm if re.search(r"[\\u0600-\\u06FF]", nm) and not re.search(r"[A-Za-z]", nm) else "خبر اقتصادي أمريكي عالي التأثير"


_AR_WD = ('''),
]

# the per-coin rendering ⇒ the items (a slice between two anchors that each occur once)
A0 = "  const sig=rows.map(r=>r.sym).join(',');"
A1 = "\nfunction tkToggle2(){"
NEW = r"""  // 📰 v3.36.88: شريط السوق والأحداث — ما حدث (الأحدث أولاً) · موعد الخبر القادم · السوق كله — جمل واضحة · الضغط يفتح التفاصيل
  const sig=its.map(x=>x.k+'|'+x.t+'|'+(x.v||'')).join('§');
  if(inn.dataset.sig!==sig){
    const C=s=>s>0?'var(--green)':s<0?'var(--red)':'var(--tx)';
    const one=its.map(x=>`<span class="ik ik-${gEsc(x.g||'e')}" data-go="${gEsc(x.go||'mkt')}"${x.ts?` data-ts="${+x.ts}"`:''} title="${gEsc(x.sub||'')}">`
      +`<b class="ikb">${gEsc(x.ico||'•')}</b><i class="iv">${x.ts?'<small class="ika"></small> ':''}${gEsc(x.t)}`
      +`${x.v?` <b style="color:${C(+x.s||0)}">${gEsc(x.v)}</b>`:''}</i></span>`).join('');
    inn.innerHTML=one+one; inn.dataset.sig=sig;
  }
  inn.querySelectorAll('.ik[data-ts]').forEach(e=>{const a=e.querySelector('.ika');if(a)a.textContent=tkAgo(+e.dataset.ts)});
  if(!TAPES.i)TAPES.i=new Tape($('#tape2 .tapewrap')||el,inn);
  tapeTap(el);
  indBtnSync(d);
  TAPES.i.setLoop(Math.max(30,(+((DATA||{}).ticker||{}).speed||45)*1.4));TAPES.i.setDir((((DATA||{}).ticker||{}).dir)==='right'?-1:1);
}
function tkAgo(ts){const s=Math.max(0,Date.now()/1000-(+ts||0));
  return s<3600?`منذ ${Math.max(1,Math.round(s/60))} د ·`:`منذ ${Math.round(s/3600)} س ·`}
/* 📰 ضغطة (لا سحب) على عنصر بالشريط ⇒ نافذته */
function tapeTap(el){if(!el||el.dataset.tap)return;el.dataset.tap='1';const w=$('#tape2 .tapewrap')||el;let x0=0,y0=0;
  w.addEventListener('pointerdown',e=>{x0=e.clientX;y0=e.clientY},true);
  w.addEventListener('click',e=>{if(Math.abs(e.clientX-x0)>6||Math.abs(e.clientY-y0)>6)return;
    const t=document.elementFromPoint(e.clientX,e.clientY),it=t&&t.closest?t.closest('.ik[data-go]'):null;
    if(it){try{openInd(it.dataset.go)}catch(_){}}})}"""

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    if s.count(A0) != 1 or s.count(A1) != 1 or s.index(A0) > s.index(A1):
        print("❌ the per-coin strip block's anchors"); sys.exit(1)
    i0, i1 = s.index(A0), s.index(A1)
    blk = s[i0:i1]
    if "const CS=I.cs||{}" not in blk or "TAPES.i.setDir" not in blk:
        print("❌ the per-coin strip block is not what was expected"); sys.exit(1)
    s = s[:i0] + NEW + s[i1:]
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
    print(f"✅ {len(R) + 1} replacements · 📰 the strip: what happened + the next US news + the market as a whole — clear sentences · tap opens · {p}")
