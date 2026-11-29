# p170 — v3.36.83 🔌 batch 3: the exchange on every card (the owner 29-11: «وياخذ رمز المنصه الحقيقي مال okx يخليه على الكروت»):
#   · every bot card (♾️ ➕ 🎚️ 🪜 · DCA · 🔁 · 💹 · 🔀) and every 🪙 accumulator card shows its exchange: the exchange's own icon, loaded
#     from the exchange's site when the page shows it (never copied into the program), with its short name always beside it (so it
#     reads even when the icon cannot load) · the same on the compact rows · the 🧪 demo cards show none (a paper wallet)
#   · the bot data carries its exchange (`ex`) · each accumulator its wallet's exchange
#   · 💰 محفظتي and 🔗 الارتباط show each wallet's exchange · adding a wallet chooses its exchange (the list comes from the exchange layer;
#     an exchange without a passphrase hides that field) · the deploy forms name the exchange beside each wallet when there are several
#   · the key-check texts no longer say «OKX» when the wallet may be on another exchange
#   python3 devtests/step/patches/p170_exch_badges.py Holy_Dashboard.pyw
import os, sys

R = [
    # ١ · البيانات
    ('''            "demo": bool(b["cfg"].get("is_demo")), "grid_pct": float(b["cfg"].get("grid_percentage", 0)) * 100,''',
     '''            "demo": bool(b["cfg"].get("is_demo")), "ex": ex_id_of_bot(b), "grid_pct": float(b["cfg"].get("grid_percentage", 0)) * 100,'''),
    ('''            "id": a["id"], "name": a.get("name") or sym, "start": a.get("start"), "symbol": sym,''',
     '''            "id": a["id"], "name": a.get("name") or sym, "start": a.get("start"), "symbol": sym, "ex": _acc_ex(a),'''),
    ('''def acc_wids():''',
     '''def _acc_ex(a):
    """🔌 v3.36.83: منصة المُراكِم = منصة محفظته"""
    w = acc_wid(a)
    try:
        for x in app_cfg().get("wallets") or []:
            if x.get("api") and _gd_wid(str(x.get("api")).strip()) == w:
                return ex_id_of_wallet(x)
    except Exception:
        pass
    return EX_DEFAULT


def acc_wids():'''),
    # ٢ · رؤوس الكروت
    ('''onerror="cfb(this,'${BASE}')"> ${b.symbol}</span>
    <span class="gtb ctag" title="نوع الشبكة">''',
     '''onerror="cfb(this,'${BASE}')"> ${b.symbol}</span>${b.demo?'':exBadge(b.ex,1)}
    <span class="gtb ctag" title="نوع الشبكة">'''),
    ('''onerror="cfb(this,'${BASE}')"> ${b.symbol}</span>
    <span class="dcatag rectag">${sell?''',
     '''onerror="cfb(this,'${BASE}')"> ${b.symbol}</span>${b.demo?'':exBadge(b.ex,1)}
    <span class="dcatag rectag">${sell?'''),
    ('''onerror="cfb(this,'${O}')"> ${O}/${MN}</span>
    <span class="dcatag pairtag">''',
     '''onerror="cfb(this,'${O}')"> ${O}/${MN}</span>${b.demo?'':exBadge(b.ex,1)}
    <span class="dcatag pairtag">'''),
    ('''onerror="cfb(this,'${BASE}')"> ${b.symbol}</span>
    <span class="dcatag rectag vatag" data-k="tag">''',
     '''onerror="cfb(this,'${BASE}')"> ${b.symbol}</span>${b.demo?'':exBadge(b.ex,1)}
    <span class="dcatag rectag vatag" data-k="tag">'''),
    ('''onerror="cfb(this,'${BASE}')"> ${b.symbol}</span>
    <span class="dcatag">${b.bot_type==='dca_buy'?''',
     '''onerror="cfb(this,'${BASE}')"> ${b.symbol}</span>${b.demo?'':exBadge(b.ex,1)}
    <span class="dcatag">${b.bot_type==='dca_buy'?'''),
    ('''        <span class="ctag">مُراكِم</span>''',
     '''        ${exBadge(a.ex,1)}<span class="ctag">مُراكِم</span>'''),
    # ٣ · السطر المختصر
    ('''    row.innerHTML=`<span class="cm-ic">${im?'':`<b>${gEsc(M.base.slice(0,1))}</b>`}</span><span class="cm-mid"><b class="cm-sym"></b><span class="cm-ln">''',
     '''    row.innerHTML=`<span class="cm-ic">${im?'':`<b>${gEsc(M.base.slice(0,1))}</b>`}</span><span class="cm-mid"><b class="cm-sym"></b>${src&&!src.demo?exBadge(src.ex,1):''}<span class="cm-ln">'''),
    # ٤ · المحافظ
    ('''<b style="font-size:15px">👛 ${w.name}</b><span class="num" dir="ltr" title="كل المحفظة: التداول + Earn + التمويل"''',
     '''<b style="font-size:15px">👛 ${w.name}</b>${exBadge(w.ex)}<span class="num" dir="ltr" title="كل المحفظة: التداول + Earn + التمويل"'''),
    ('''<div class="wline" style="flex-wrap:wrap">👛 <b>${gEsc(w.name)}</b>${w.acc?''',
     '''<div class="wline" style="flex-wrap:wrap">👛 <b>${gEsc(w.name)}</b>${exBadge(w.ex,1)}${w.acc?'''),
    ('''<button style="padding:5px 9px" title="فحص المفتاح في OKX (قراءة فقط)" onclick="testWallet(${q(w.name)})">🔑 فحص</button>''',
     '''<button style="padding:5px 9px" title="فحص المفتاح في منصته (قراءة فقط)" onclick="testWallet(${q(w.name)})">🔑 فحص</button>'''),
    ('''async function openWallets(){openPage('wallets');
  try{const s=await api('/api/settings');''',
     '''async function openWallets(){openPage('wallets');
  try{await exLoad();nwExFill()}catch(e){}
  try{const s=await api('/api/settings');'''),
    ('''  showDialog('<h2>🔑 فحص مفتاح '+gEsc(n)+'</h2><p style="color:var(--mut);font-size:12px">⏳ يسأل OKX (قراءة فقط — دون أي أمر)…</p>');''',
     '''  showDialog('<h2>🔑 فحص مفتاح '+gEsc(n)+'</h2><p style="color:var(--mut);font-size:12px">⏳ يسأل المنصة (قراءة فقط — دون أي أمر)…</p>');'''),
    ('''  <p style="color:var(--mut);font-size:12px;line-height:1.8">تتحدّث <b>بمكانها</b> — نفس الاسم والترتيب (المُراكِم يبقى عليها). ينفحص المفتاح بـOKX قبل الحفظ.<br>''',
     '''  <p style="color:var(--mut);font-size:12px;line-height:1.8">تتحدّث <b>بمكانها</b> — نفس الاسم والترتيب والمنصة (المُراكِم يبقى عليها). يُفحص المفتاح في منصتها قبل الحفظ.<br>'''),
    ('''async function refreshBal(){toast('🔄 أجلب الأرصدة من OKX…',true);''',
     '''async function refreshBal(){toast('🔄 أجلب الأرصدة من المنصات…',true);'''),
    ('''async function addWallet(){const r=await api('/api/wallet',{op:'add',name:$('#nw_name').value,api:$('#nw_api').value,sec:$('#nw_sec').value,pass:$('#nw_pass').value});''',
     '''/* 🔌 v3.36.83: منصة المحفظة الجديدة — القائمة من طبقة المنصات · منصة بلا Passphrase تخفي حقلها */
function nwExFill(){const s=$('#nw_ex');if(!s)return;const v=s.value||'okx';
  s.innerHTML=Object.values(EXS).map(e=>`<option value="${gEsc(e.id)}">${gEsc(e.name)}</option>`).join('');s.value=EXS[v]?v:'okx';nwExCh()}
function nwExCh(){const s=$('#nw_ex'),p=$('#nw_pass');if(!s||!p)return;const e=EXS[s.value]||{},f=e.features||{};
  const need=f.passphrase!==false;const box=p.closest('.fld');if(box)box.style.display=need?'':'none';
  const b=$('#nw_exb');if(b)b.innerHTML=exBadge(s.value)}
function exOpt(w,ws){const n=new Set((ws||[]).map(x=>x.ex||'okx')).size;return n>1?` · ${gEsc((EXS[w.ex||'okx']||{}).short||w.ex||'')}`:''}
async function addWallet(){const r=await api('/api/wallet',{op:'add',name:$('#nw_name').value,api:$('#nw_api').value,sec:$('#nw_sec').value,pass:$('#nw_pass').value,
    exchange:($('#nw_ex')||{}).value||'okx'});'''),
    ('''      <div class="fld"><label>الاسم</label><input id="nw_name" placeholder="المحفظة الرئيسية"></div>''',
     '''      <div class="fld"><label>المنصة <span id="nw_exb"></span></label><select id="nw_ex" onchange="nwExCh()"><option value="okx">OKX</option></select></div>
      <div class="fld"><label>الاسم</label><input id="nw_name" placeholder="المحفظة الرئيسية"></div>'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    # قوائم المحافظ بنماذج النشر: القيمة = الاسم (كما كانت ضمناً) + المنصة بجانبه حين تتعدد المنصات
    for a, n in (('ws.map(w=>`<option>${gEsc(w.name)}</option>`)', 4), ('ws.map(w=>`<option>${w.name}</option>`)', 2)):
        if s.count(a) != n:
            print(f"❌ wallet options {a!r}: found {s.count(a)} (want {n}) — nothing written"); sys.exit(1)
        s = s.replace(a, 'ws.map(w=>`<option value="${gEsc(w.name)}">${gEsc(w.name)}${exOpt(w,ws)}</option>`)')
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
    print(f"✅ {len(R)} replacements + 6 wallet lists · 🔌 the exchange on every card, wallet and form · {p}")
