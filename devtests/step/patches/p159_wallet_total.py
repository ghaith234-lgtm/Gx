# p159 — v3.36.82 💰 the whole wallet in one figure (the owner 28-11: «خلي مجموع كل المحفظة في ان واحد»): 💰 محفظتي showed the
#   trading account only as the big number · now the big number = trading + Earn flexible + Earn fixed/staking + funding, with a
#   breakdown line under it (each part apart) · more than one wallet ⇒ the total of all wallets at the top · display only (no bot
#   reads it, no profit total uses it)
#   python3 devtests/step/patches/p159_wallet_total.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''async function openWalletView(){let s={wallets:[]};try{s=await api('/api/settings')}catch(e){}
 const ws=s.wallets||[], bf=s.bot_fx||[];let h='';''',
     '''/* 💰 v3.36.82: كل المحفظة برقم واحد = التداول + Earn المرن + Earn الثابت والستيكنغ + التمويل (عرض فقط) */
function wAll(w){const U=((w||{}).earn||{}).usd||{},t=w&&w.eq!=null?+w.eq||0:null;
  const p={trade:t,flex:+U.flex||0,fixed:+U.fixed||0,fund:+U.fund||0},has=!!((w||{}).earn&&(w.earn||{}).t);
  p.all=t==null&&!has?null:Math.round(((t||0)+p.flex+p.fixed+p.fund)*100)/100;p.earn=has;return p}
function wAllLine(p){const it=[['🔄','التداول',p.trade],['🏦','Earn المرن',p.flex],['🔒','Earn الثابت والستيكنغ',p.fixed],['💼','التمويل',p.fund]];
  return `<div class="wall" style="display:flex;flex-wrap:wrap;gap:6px 12px;font-size:11.5px;color:var(--mut2);margin:-4px 0 10px">${it.filter((x,i)=>i===0||+x[2]>0).map(x=>
    `<span>${x[0]} ${x[1]} <b class="num" dir="ltr" style="color:var(--tx)">${x[2]==null?'—':'$'+vaD(x[2])}</b></span>`).join('<span style="color:var(--line)">·</span>')}${p.earn?'':
    '<span>🏦 Earn ⏳ جارٍ القراءة</span>'}</div>`}
async function openWalletView(){let s={wallets:[]};try{s=await api('/api/settings')}catch(e){}
 const ws=s.wallets||[], bf=s.bot_fx||[];let h='';
 if(ws.length>1){const A=ws.map(wAll),g=A.reduce((a,p)=>a+(+p.all||0),0);
  h+=`<div class="panel wallsum" style="margin-bottom:12px;display:flex;align-items:center;gap:10px;flex-wrap:wrap"><b style="font-size:14px">💰 مجموع كل المحافظ</b>
   <span class="num" dir="ltr" style="font-size:20px;background:linear-gradient(92deg,var(--cyan),var(--vio));-webkit-background-clip:text;background-clip:text;color:transparent">$${vaD(g)}</span>
   <span style="font-size:11px;color:var(--mut2)">${ws.length} محافظ · التداول وEarn والتمويل معاً</span></div>`}'''),
    ('''<b style="font-size:15px">👛 ${w.name}</b><span class="num" style="font-size:19px;background:linear-gradient(92deg,var(--cyan),var(--vio));-webkit-background-clip:text;background-clip:text;color:transparent">${w.eq!=null?'$'+w.eq:'—'}</span>${w.fx&&w.fx.n?fxChip(w.fx.usd,true):''}${w.err?('<span style="color:var(--red);font-size:11px">'+w.err+'</span>'):''}</div>`;''',
     '''<b style="font-size:15px">👛 ${w.name}</b><span class="num" dir="ltr" title="كل المحفظة: التداول + Earn + التمويل" style="font-size:19px;background:linear-gradient(92deg,var(--cyan),var(--vio));-webkit-background-clip:text;background-clip:text;color:transparent">${(()=>{const p=wAll(w);return p.all!=null?'$'+vaD(p.all):'—'})()}</span>${w.fx&&w.fx.n?fxChip(w.fx.usd,true):''}${w.err?('<span style="color:var(--red);font-size:11px">'+w.err+'</span>'):''}</div>${wAllLine(wAll(w))}`;'''),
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
    print(f"✅ {len(R)} replacements · 💰 the whole wallet in one figure · {p}")
