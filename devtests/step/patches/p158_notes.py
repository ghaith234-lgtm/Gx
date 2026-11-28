# p158 — v3.36.81 📝 the notes (the owner 28-11: «اريد اسوي زر ملاحظات مع بين التنبيه والارشيف ، يخزن ارفع فيه صور وكتابات للتذكير
#   اقدر اعدل على الكتابة») — a button between 🛡️ الرقابة and 🗄️ الأرشيف · notes with a title, a text and pictures (from the phone or the
#   computer, made smaller in the page before they are sent) · edit the text and the pictures · pin to the top · delete (its pictures go
#   too) · search · kept in this folder only (Holy_Notes.json + notes_img/) — never sent anywhere, never in a log line (the request is
#   not journaled), served only to a signed-in page · checks: picture type by its first bytes (JPEG · PNG · WEBP · GIF), size, count,
#   file names the server makes (a name from the page is only kept if it is already one of that note's pictures)
#   (the notes block sits before the fonts block — devtests/t_fonts.py runs the fonts block alone)
#   python3 devtests/step/patches/p158_notes.py Holy_Dashboard.pyw
import os, sys

R = [
    # ── the server: the store
    ('''# 🔤 v3.36.40 (المالك 13-11: أرسل خط خالد وأرسلان وسام)''',
     '''NOTES_FILE = os.path.join(ROOT, "Holy_Notes.json")      # 📝 v3.36.81: ملاحظات المالك — هنا فقط (لا تُرسل ولا تُسجَّل)
NOTES_DIR = os.path.join(ROOT, "notes_img")
NOTE_IMG_MAX = 8 * 1024 * 1024
NOTE_IMG_N = 20
NOTE_TEXT_MAX = 20000
NOTES_MAX = 500
_NOTE_ID_RX = re.compile(r"^n[0-9a-f]{12}$")
_NOTE_IMG_RX = re.compile(r"^[0-9a-f]{20}\\.(?:jpg|png|webp|gif)$")
_NOTE_CT = {".jpg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".gif": "image/gif"}
_NOTES_LOCK = threading.Lock()


def notes_load():
    d = load_json(NOTES_FILE)
    L = d.get("notes") if isinstance(d, dict) else None
    return [n for n in L if isinstance(n, dict) and _NOTE_ID_RX.match(str(n.get("id") or ""))] if isinstance(L, list) else []


def notes_view():
    L = sorted(notes_load(), key=lambda n: (not n.get("pin"), -float(n.get("t_edit") or n.get("t") or 0)))
    return {"ok": True, "notes": L}


def _note_img_kind(raw):
    if raw[:3] == b"\\xff\\xd8\\xff":
        return "jpg"
    if raw[:8] == b"\\x89PNG\\r\\n\\x1a\\n":
        return "png"
    if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        return "webp"
    if raw[:6] in (b"GIF87a", b"GIF89a"):
        return "gif"
    return ""


def _note_img_put(data_url):
    """صورة من الصفحة (data URL) ⇒ ملف باسم يصنعه الخادم · (الاسم، None) أو (None، السبب)"""
    try:
        raw = _b64s.b64decode(str(data_url or "").split(",")[-1], validate=False)
    except Exception:
        return None, "صورة تالفة"
    if not raw:
        return None, "صورة فارغة"
    if len(raw) > NOTE_IMG_MAX:
        return None, "الصورة أكبر من 8 ميغابايت"
    kind = _note_img_kind(raw)
    if not kind:
        return None, "نوع الصورة غير مدعوم (JPG · PNG · WEBP · GIF)"
    os.makedirs(NOTES_DIR, exist_ok=True)
    name = _sc.token_hex(10) + "." + kind
    with open(os.path.join(NOTES_DIR, name), "wb") as fh:
        fh.write(raw)
    return name, None


def _note_img_drop(names):
    for nm in names or []:
        if _NOTE_IMG_RX.match(str(nm or "")):
            try:
                os.remove(os.path.join(NOTES_DIR, nm))
            except Exception:
                pass


def note_img_path(name):
    nm = str(name or "")
    if not _NOTE_IMG_RX.match(nm):
        return None, None
    p = os.path.join(NOTES_DIR, nm)
    return (p, _NOTE_CT[os.path.splitext(nm)[1]]) if os.path.isfile(p) else (None, None)


def notes_do(data):
    """📝 v3.36.81: حفظ (جديدة أو تعديل) · تثبيت · حذف — الصور القديمة تبقى بأسمائها والجديدة تُحفظ بأسماء جديدة"""
    act = str(data.get("act") or "")
    nid = str(data.get("id") or "")
    if nid and not _NOTE_ID_RX.match(nid):
        return {"ok": False, "msg": "ملاحظة غير معروفة"}
    with _NOTES_LOCK:
        L = notes_load()
        cur = next((n for n in L if n.get("id") == nid), None) if nid else None
        if nid and cur is None:
            return {"ok": False, "msg": "لم يُعثر على هذه الملاحظة — ربما حُذفت"}
        if act == "pin":
            cur["pin"] = not cur.get("pin")
            save_json_atomic(NOTES_FILE, {"v": 1, "notes": L})
            return {"ok": True, "msg": "📌 ثُبّتت في الأعلى" if cur["pin"] else "أُلغي التثبيت"}
        if act == "del":
            L = [n for n in L if n.get("id") != nid]
            save_json_atomic(NOTES_FILE, {"v": 1, "notes": L})
            _note_img_drop(cur.get("imgs"))
            return {"ok": True, "msg": "🗑 حُذفت الملاحظة وصورها"}
        if act != "save":
            return {"ok": False, "msg": "طلب غير صالح"}
        title = str(data.get("title") or "").strip()[:200]
        text = str(data.get("text") or "")
        if len(text) > NOTE_TEXT_MAX:
            return {"ok": False, "msg": f"النص أطول من {NOTE_TEXT_MAX} حرف"}
        own = list((cur or {}).get("imgs") or [])
        keep = [x for x in (data.get("imgs") or []) if isinstance(x, str) and x in own]
        new = [x for x in (data.get("new_imgs") or []) if isinstance(x, str)]
        if len(keep) + len(new) > NOTE_IMG_N:
            return {"ok": False, "msg": f"الحد {NOTE_IMG_N} صورة لكل ملاحظة"}
        if not title and not text.strip() and not keep and not new:
            return {"ok": False, "msg": "الملاحظة فارغة — اكتب شيئاً أو أضف صورة"}
        if cur is None and len(L) >= NOTES_MAX:
            return {"ok": False, "msg": f"الحد {NOTES_MAX} ملاحظة — احذف ما لا تحتاجه"}
        made = []
        for u in new:
            nm, why = _note_img_put(u)
            if why:
                _note_img_drop(made)
                return {"ok": False, "msg": "⛔ " + why}
            made.append(nm)
        now = time.time()
        if cur is None:
            cur = {"id": "n" + _sc.token_hex(6), "t": now, "pin": False}
            L.append(cur)
        gone = [x for x in own if x not in keep]
        cur.update(title=title, text=text, imgs=keep + made, t_edit=now)
        save_json_atomic(NOTES_FILE, {"v": 1, "notes": L})
        _note_img_drop(gone)
        return {"ok": True, "id": cur["id"], "msg": "📝 حُفظت الملاحظة"}


# 🔤 v3.36.40 (المالك 13-11: أرسل خط خالد وأرسلان وسام)'''),
    # ── GET: the list · a picture (a signed-in page only — same place as the owner's fonts)
    ('''        if u.path == "/api/fonts":                        # 🔤 v3.36.40: خطوط المالك (مجلد fonts)''',
     '''        if u.path == "/api/notes":                        # 📝 v3.36.81
            return self._json(notes_view())
        if u.path.startswith("/note_img/"):
            p, ct = note_img_path(u.path[10:])
            if not p:
                return self._json({"ok": False}, 404)
            try:
                with open(p, "rb") as fh:
                    body = fh.read()
            except Exception:
                return self._json({"ok": False}, 404)
            self.send_response(200)
            self.send_header("Content-Type", ct)
            self.send_header("Cache-Control", "private, max-age=31536000, immutable")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            try:
                self.wfile.write(body)
            except Exception:
                pass
            return
        if u.path == "/api/fonts":                        # 🔤 v3.36.40: خطوط المالك (مجلد fonts)'''),
    # ── POST: before the journal line (the notes never enter a log)
    ('''        if path == "/api/fonts":                          # 🔤 v3.36.40: ما ينكتب بالسجلات (الملف ميغابايتات نص)''',
     '''        if path == "/api/notes":                          # 📝 v3.36.81: ملاحظات المالك — لا تُكتب بالسجلات
            try:
                return self._json(notes_do(data))
            except Exception as ex:
                return self._json({"ok": False, "msg": f"تعذّر: {type(ex).__name__}"})
        if path == "/api/fonts":                          # 🔤 v3.36.40: ما ينكتب بالسجلات (الملف ميغابايتات نص)'''),
    # ── the button
    ('''      <button id="bArch" onclick="openArchive()"''',
     '''      <button id="bNotes" onclick="openNotes()" title="الملاحظات: كتابات وصور للتذكير — تُحفظ في جهازك فقط">📝 الملاحظات</button>
      <button id="bArch" onclick="openArchive()"'''),
    # ── the page
    ('''async function openArchive(){''',
     '''/* 📝 v3.36.81: الملاحظات — كتابات وصور للتذكير · تعديل · تثبيت · حذف · بحث · تُحفظ في مجلد اللوحة فقط */
let _NOTES=[],_NQ='',_NED=null;
function noteWhen(t){try{return new Date((+t||0)*1000).toLocaleString('ar-IQ',{year:'numeric',month:'short',day:'numeric',hour:'2-digit',minute:'2-digit'})}catch(e){return ''}}
function noteCard(n){const im=n.imgs||[];
  return `<div class="note${n.pin?' pinned':''}" data-id="${n.id}">
   <div class="noteh"><b class="notet">${n.pin?'📌 ':''}${gEsc(n.title||'بلا عنوان')}</b><span class="notew">${noteWhen(n.t_edit||n.t)}</span></div>
   ${n.text?`<div class="notex">${gEsc(n.text)}</div>`:''}
   ${im.length?`<div class="noteims">${im.map(x=>`<img src="/note_img/${x}" loading="lazy" alt="" onclick="noteImg('${x}')">`).join('')}</div>`:''}
   <div class="notebt"><button onclick="noteEdit('${n.id}')">✏️ تعديل</button><button onclick="notePin('${n.id}')">${n.pin?'إلغاء التثبيت':'📌 تثبيت'}</button>
   <button class="danger" onclick="noteDelAsk('${n.id}')">🗑 حذف</button></div></div>`}
function notesList(){const q=_NQ.trim().toLowerCase();
  const L=q?_NOTES.filter(n=>((n.title||'')+' '+(n.text||'')).toLowerCase().includes(q)):_NOTES;
  return L.length?L.map(noteCard).join(''):`<p class="vach0">${q?'لا ملاحظة تطابق البحث':'لا توجد ملاحظات بعد — أضف أول ملاحظة'}</p>`}
async function openNotes(){let r=null;try{r=await api('/api/notes',0,1)}catch(e){}
  _NOTES=(r&&r.notes)||[];
  showModal(`<h2>📝 الملاحظات</h2>
   <p class="sthelp">كتابات وصور للتذكير. تُحفظ في جهازك فقط (مجلد اللوحة) ولا تُرسل إلى أي جهة، ويمكنك تعديلها متى شئت.</p>
   <div class="notetop"><button class="primary" onclick="noteEdit()">➕ ملاحظة جديدة</button>
   <input id="noteQ" class="noteq" placeholder="🔎 بحث في الملاحظات" value="${gEsc(_NQ)}" oninput="_NQ=this.value;const b=$('#noteList');if(b)b.innerHTML=notesList()"></div>
   <div id="noteList" class="notelist">${notesList()}</div>
   <div class="mbtns"><button onclick="hideModal()">إغلاق</button></div>`)}
function noteImg(x){showModal(`<h2>🖼 صورة الملاحظة</h2><div style="text-align:center"><img src="/note_img/${x}" alt="" style="max-width:100%;max-height:75vh;border-radius:10px"></div>
   <div class="mbtns"><button onclick="openNotes()">↩ الملاحظات</button></div>`)}
function noteEdit(id){const n=id?_NOTES.find(x=>x.id===id):null;
  _NED={id:n?n.id:'',imgs:n?(n.imgs||[]).slice():[],add:[]};
  showModal(`<h2>${n?'✏️ تعديل الملاحظة':'📝 ملاحظة جديدة'}</h2>
   <div class="frm"><div class="fld" style="grid-column:1/-1"><label>العنوان</label><input id="noteTi" maxlength="200" value="${gEsc(n?n.title||'':'')}"></div>
   <div class="fld" style="grid-column:1/-1"><label>النص</label><textarea id="noteTx" rows="8" class="notetx">${gEsc(n?n.text||'':'')}</textarea></div></div>
   <div class="noteims" id="noteIms"></div>
   <div class="notetop"><button type="button" onclick="notePick()">🖼 أضف صوراً</button><span class="sthelp" style="margin:0">تُصغَّر الصورة قبل الحفظ · حتى 20 صورة</span></div>
   <input type="file" id="noteIn" accept="image/*" multiple hidden onchange="noteAdd(this)">
   <div class="mbtns"><button class="primary" id="noteSv" onclick="noteSave()">💾 حفظ</button><button onclick="openNotes()">إلغاء</button></div>`);
  noteImsDraw()}
function noteImsDraw(){const b=$('#noteIms');if(!b||!_NED)return;
  b.innerHTML=_NED.imgs.map((x,i)=>`<span class="noteim"><img src="/note_img/${x}" alt=""><button onclick="_NED.imgs.splice(${i},1);noteImsDraw()" title="إزالة">✕</button></span>`).join('')
   +_NED.add.map((u,i)=>`<span class="noteim"><img src="${u}" alt=""><button onclick="_NED.add.splice(${i},1);noteImsDraw()" title="إزالة">✕</button></span>`).join('')}
function notePick(){const i=$('#noteIn');if(i){i.value='';i.click()}}
function noteShrink(f){return new Promise(res=>{const rd=new FileReader();rd.onerror=()=>res(null);rd.onload=()=>{const im=new Image();
  im.onerror=()=>res(null);im.onload=()=>{const M=1600,k=Math.min(1,M/Math.max(im.width,im.height));
   if(k>=1&&f.size<=1500000&&/^image\\/(jpeg|png|webp)$/.test(f.type)){res(String(rd.result));return}
   const c=document.createElement('canvas');c.width=Math.max(1,Math.round(im.width*k));c.height=Math.max(1,Math.round(im.height*k));
   c.getContext('2d').drawImage(im,0,0,c.width,c.height);res(c.toDataURL('image/jpeg',0.85))};im.src=String(rd.result)};rd.readAsDataURL(f)})}
async function noteAdd(inp){const fs=[...((inp&&inp.files)||[])];if(!fs.length||!_NED)return;
  for(const f of fs){if(_NED.imgs.length+_NED.add.length>=20){toast('الحد 20 صورة لكل ملاحظة',false);break}
   if(!/^image\\//.test(f.type)){toast('اختر صوراً فقط',false);continue}
   const u=await noteShrink(f);if(u)_NED.add.push(u);else toast('تعذّرت قراءة صورة',false)}
  noteImsDraw()}
async function noteSave(){if(!_NED)return;const b=$('#noteSv');if(b)b.disabled=true;
  try{const r=await api('/api/notes',{act:'save',id:_NED.id,title:($('#noteTi')||{}).value||'',text:($('#noteTx')||{}).value||'',imgs:_NED.imgs,new_imgs:_NED.add});
   toast(r.msg,r.ok);if(r.ok){_NED=null;openNotes()}}catch(e){toast('تعذّر الحفظ',false)}finally{const g=$('#noteSv');if(g)g.disabled=false}}
async function notePin(id){try{const r=await api('/api/notes',{act:'pin',id});toast(r.msg,r.ok)}catch(e){}openNotes()}
function noteDelAsk(id){const n=_NOTES.find(x=>x.id===id);if(!n)return;
  showModal(`<h2>🗑 حذف الملاحظة</h2><p>«${gEsc(n.title||'بلا عنوان')}» — تُحذف مع صورها نهائياً.</p>
   <div class="mbtns"><button class="danger" onclick="noteDel('${id}')">🗑 احذف</button><button onclick="openNotes()">إلغاء</button></div>`)}
async function noteDel(id){try{const r=await api('/api/notes',{act:'del',id});toast(r.msg,r.ok)}catch(e){}openNotes()}
async function openArchive(){'''),
    # ── the look (theme colours only)
    ('''.bgb canvas{width:100%;max-width:132px;aspect-ratio:5/3;height:auto;border-radius:8px;display:block;background:var(--bg0)}''',
     '''.bgb canvas{width:100%;max-width:132px;aspect-ratio:5/3;height:auto;border-radius:8px;display:block;background:var(--bg0)}
/* 📝 v3.36.81: الملاحظات */
.notetop{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:6px 0 10px}
.noteq{flex:1;min-width:140px}
.notelist{display:flex;flex-direction:column;gap:10px;max-height:62vh;overflow-y:auto}
.note{border:1px solid var(--line);border-radius:12px;padding:10px 12px;background:rgb(var(--surf2-rgb)/.5)}
.note.pinned{border-color:var(--line2)}
.noteh{display:flex;gap:8px;align-items:baseline;justify-content:space-between;flex-wrap:wrap}
.notet{font-size:14px}.notew{font-size:11px;color:var(--mut2)}
.notex{white-space:pre-wrap;word-break:break-word;font-size:13px;line-height:1.8;margin:6px 0}
.noteims{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0}
.noteims img{width:84px;height:84px;object-fit:cover;border-radius:8px;cursor:pointer;border:1px solid var(--line)}
.noteim{position:relative;display:inline-block}
.noteim button{position:absolute;top:2px;inset-inline-end:2px;padding:0 6px;min-height:0;line-height:20px;font-size:11px;border-radius:8px}
.notebt{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.notetx{width:100%;min-height:150px;resize:vertical;box-sizing:border-box;font:inherit;font-size:13.5px;line-height:1.8;color:var(--tx);
  background:rgb(var(--ov-rgb)/.05);border:1px solid var(--line);border-radius:11px;padding:9px 12px;outline:none}
.notetx:focus{border-color:var(--cyan);box-shadow:0 0 0 3px rgb(var(--cyan-rgb)/.13)}'''),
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
    print(f"✅ {len(R)} replacements · 📝 the notes (text · pictures · edit · pin · delete · search) — this folder only · {p}")
