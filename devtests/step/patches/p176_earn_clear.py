# p176 — v3.36.85 🏦 Earn in plain words (the owner 29-11: «افحص الearn لان كل البوتات تتداول بالدولار شوفها شلون راح تتقاسم بالدولار ·
#   كلمة فتات زيلها بغير كلمة ، وما اعرف كيف يحسب الearn التجميع والركن التلقاىي والارقام الي واضعها خليها مفهومة اكثر»):
#   · HOW THE BOTS SHARE THE DOLLARS: a wallet's dollar need is the SUM of every bot on it (each: what it holds free for its orders + what
#     it would buy if the price moved 15% against it) — running or stopped, the accumulators and the temporary pauses too · the park keeps
#     that sum + the margin in trading. Now each park row shows each bot's share («♾️ SUI-USDT 130$ · 🔁 XRP-USDT 40$ …»)
#   · «فتات» is gone: «🌾 حصاد» = what Earn made in that coin since you last sold it · «🟢 جاهز للبيع» · the 🧹 button is «✅ بعته»
#     (the value path's rounding leftovers are «كسور التقريب»)
#   · the auto-park explained as a small table with a REAL example from the wallet (its largest dollar need) and the owner's own numbers:
#     what stays in trading · when it comes back · when it is parked · when a coin stops — and the four fields say it in words
#   · «❓ كيف تُحسب الأرقام» in each wallet's page: the day's profit (the growth of the accumulated earnings every two minutes), the
#     harvest and when it turns green
#   python3 devtests/step/patches/p176_earn_clear.py Holy_Dashboard.pyw
import os, sys

R = [
    # ١ · حصة كل بوت من الحاجة
    ('''    need, who = {}, {}

    def add(c, q, nm):
        if q > 0:
            need[c] = need.get(c, 0.0) + q
            who.setdefault(c, [])
            if nm not in who[c]:
                who[c].append(nm)''',
     '''    need, who, per = {}, {}, {}

    def add(c, q, nm, lb=None):
        if q > 0:
            need[c] = need.get(c, 0.0) + q
            who.setdefault(c, [])
            if nm not in who[c]:
                who[c].append(nm)
            P_ = per.setdefault(c, {})                    # 🏦 v3.36.85: حصة كل بوت (للعرض: كيف تتقاسم البوتات الدولار)
            P_[lb or nm] = P_.get(lb or nm, 0.0) + q'''),
    ('''        nm = os.path.basename(str(b["dir"]).rstrip("/\\\\")) or b.get("symbol")
        for src in ((_safe(_gd_free_claims, b, st, default={}) or {}), (_safe(_pk_future, b, st, cp, default={}) or {})):
            for c, q in src.items():
                add(c, float(q or 0), nm)''',
     '''        nm = os.path.basename(str(b["dir"]).rstrip("/\\\\")) or b.get("symbol")
        _lb = f"{(_BOT_KINDS.get(str(cfg.get('bot_type') or 'grid')) or {}).get('ico', '🤖')} {b.get('symbol')}"
        for src in ((_safe(_gd_free_claims, b, st, default={}) or {}), (_safe(_pk_future, b, st, cp, default={}) or {})):
            for c, q in src.items():
                add(c, float(q or 0), nm, _lb)'''),
    ('''            add(q, float(_cw_held(wid, q) or 0), "⏳ وقف شراء مؤقت")
    except Exception:
        pass
    return need, who''',
     '''            add(q, float(_cw_held(wid, q) or 0), "⏳ وقف شراء مؤقت")
    except Exception:
        pass
    _PK_PER[(wid, eid)] = per
    return need, who


_PK_PER = {}                   # 🏦 v3.36.85: (محفظة، منصة) ⇒ {عملة: {بوت: كمية}} — آخر حساب للحاجة (للعرض فقط)'''),
    ('''        need, who = _safe(_pk_needs, wid, w.get("ex"), default=({}, {})) or ({}, {})''',
     '''        need, who = _safe(_pk_needs, wid, w.get("ex"), default=({}, {})) or ({}, {})
        per = _PK_PER.get((wid, w.get("ex"))) or {}'''),
    ('''"fail": float(S.get("fail") or 0) > now, "t_park": S.get("t_park"), "rate": _earn_apr_of(c, w.get("ex")), "ex": w.get("ex")})''',
     '''"fail": float(S.get("fail") or 0) > now, "t_park": S.get("t_park"), "rate": _earn_apr_of(c, w.get("ex")), "ex": w.get("ex"),
                         "per": sorted(([k, round(v, 10)] for k, v in (per.get(c) or {}).items() if v > 0), key=lambda x: -x[1])[:10]})'''),
    ('''    ${x.who&&x.who.length?`<div class="ernr2 ernmut">${x.who.map(gEsc).join(' · ')}</div>`:''}''',
     '''    ${(x.per||[]).length?`<div class="ernr2 ernmut pkper">🤖 حصة كل بوت: ${x.per.map(p=>`${gEsc(p[0])} <span class="num" dir="ltr">${/^USD/.test(x.ccy)?'$'+vaD(p[1]):stN(p[1])}</span>`).join(' · ')}</div>`
      :(x.who&&x.who.length?`<div class="ernr2 ernmut">${x.who.map(gEsc).join(' · ')}</div>`:'')}'''),
    # ٢ · شرح الركن بجدول ومثال حقيقي
    ('''   <p class="sthelp" style="margin:6px 0">يترك في حساب التداول <b>حاجة البوتات + ${+C.keep}%</b> لكل عملة وللدولار، ويركن الزائد في Earn المرن ليربح.
    الحاجة = ما تمسكه البوتات حراً + ما ستشتريه (أو تبيعه) إذا تحرك السعر ضدها ${P.drop||15}%.
    إذا نزل الحر إلى الحاجة + ${+C.low}% يعود الفرق من Earn فوراً · وإذا زاد إلى الحاجة + ${+C.high}% يُركن الزائد (مرة كل 12 ساعة لكل عملة على الأكثر).
    لا حركة أقل من ${P.min||10}$ · عملة مجموعها أقل من ${P.small||25}$ لا تُلمس · عملة مجموعها (التداول + Earn) يصل <b>${+C.floor}$</b> تعود كلها إلى التداول ويتوقف ركنها حتى توافق ▶️.
    Earn المرن فقط — لا يلمس الثابت ولا أوامر البوتات · كل حركة طلبان فقط · يصلك إشعار مع كل ركن وسحب وتوقف.</p>
   <div class="pkset"><label>الإبقاء +<input id="pkKeep" type="number" min="1" max="300" step="1" value="${+C.keep}" class="ernin" dir="ltr">%</label>
    <label>السحب عند +<input id="pkLow" type="number" min="0" max="299" step="1" value="${+C.low}" class="ernin" dir="ltr">%</label>
    <label>الركن عند +<input id="pkHigh" type="number" min="2" max="600" step="1" value="${+C.high}" class="ernin" dir="ltr">%</label>
    <label>حد العملة<input id="pkFloor" type="number" min="${P.small||25}" step="5" value="${+C.floor}" class="ernin" dir="ltr">$</label>''',
     '''   <p class="sthelp" style="margin:6px 0">المال الذي لا تحتاجه بوتاتك الآن يربح في Earn المرن، ويعود إلى التداول وحده قبل أن تحتاجه.
    <b>حاجة البوتات</b> لكل عملة وللدولار = مجموع ما يحتاجه كل بوت على المحفظة: ما يمسكه حراً لأوامره + ما سيشتريه (أو يبيعه) إذا تحرك السعر ضده ${P.drop||15}% —
    البوتات العاملة والموقوفة والمُراكِمات معاً، وفي صفحة كل محفظة ترى حصة كل بوت.</p>
   ${pkExample(R,C)}
   <p class="sthelp" style="margin:6px 0">لا حركة أقل من ${P.min||10}$ · عملة مجموعها أقل من ${P.small||25}$ لا تُلمس · Earn المرن فقط — لا يلمس الثابت ولا أوامر البوتات ·
    كل حركة طلبان فقط · يصلك إشعار مع كل ركن وسحب وتوقف.</p>
   <div class="pkset"><label>🟢 يبقى في التداول: حاجة البوتات +<input id="pkKeep" type="number" min="1" max="300" step="1" value="${+C.keep}" class="ernin" dir="ltr">%</label>
    <label>↩️ يعود من Earn إذا نزل الحر إلى: الحاجة +<input id="pkLow" type="number" min="0" max="299" step="1" value="${+C.low}" class="ernin" dir="ltr">%</label>
    <label>🅿️ يُركن في Earn إذا زاد الحر على: الحاجة +<input id="pkHigh" type="number" min="2" max="600" step="1" value="${+C.high}" class="ernin" dir="ltr">%</label>
    <label>⏸️ يتوقف ركن العملة إذا أصبح مجموعها (التداول + Earn):<input id="pkFloor" type="number" min="${P.small||25}" step="5" value="${+C.floor}" class="ernin" dir="ltr">$ أو أقل</label>'''),
    ('''async function parkSet(b){''',
     '''/* 🏦 v3.36.85: مثال الركن بأرقام المالك — من أكبر حاجة دولار في محافظه (وإلا 1000$) */
function pkExample(R,C){const ex=(R||[]).filter(x=>/^USD/.test(x.ccy)&&+x.need>0).sort((a,b)=>b.need-a.need)[0];
  const n=ex?+ex.need:1000,k=+C.keep||20,lo=+C.low||10,hi=+C.high||30,f=v=>'$'+vaD(Math.round(v*100)/100);
  const kv=n*(1+k/100),lv=n*(1+lo/100),hv=n*(1+hi/100);
  return `<div class="pkex"><b>مثال${ex?` من محفظتك (${gEsc(ex.ccy)}${ex.w?' · 👛 '+gEsc(ex.w):''})`:''}:</b> بوتاتك تحتاج <b class="num" dir="ltr">${f(n)}</b>
   <table><tr><td>🟢 يبقى في التداول</td><td>حاجة البوتات + ${k}% = <b class="num" dir="ltr">${f(kv)}</b></td></tr>
   <tr><td>↩️ إذا نزل الحر إلى</td><td>الحاجة + ${lo}% = <b class="num" dir="ltr">${f(lv)}</b> ⇐ يعود الفرق من Earn فوراً حتى <b class="num" dir="ltr">${f(kv)}</b></td></tr>
   <tr><td>⚪ بين الحدّين</td><td>لا حركة</td></tr>
   <tr><td>🅿️ إذا زاد الحر على</td><td>الحاجة + ${hi}% = <b class="num" dir="ltr">${f(hv)}</b> ⇐ يُركن الزائد في Earn حتى يبقى <b class="num" dir="ltr">${f(kv)}</b> (مرة كل 12 ساعة لكل عملة على الأكثر)</td></tr>
   <tr><td>⏸️ إذا أصبح مجموع العملة</td><td>(التداول + Earn) <b class="num" dir="ltr">${f(+C.floor||100)}</b> أو أقل ⇐ يعود كل ما في Earn إلى التداول ويتوقف ركنها حتى توافق ▶️</td></tr></table></div>`}
async function parkSet(b){'''),
    ('''.erws{display:grid;''', '''.pkex{margin:8px 0;font-size:12px;line-height:1.7}.pkex table{width:100%;border-collapse:collapse;margin-top:4px}
.pkex td{padding:5px 6px;border-top:1px solid var(--line);vertical-align:top}.pkex td:first-child{white-space:nowrap;color:var(--mut2)}
.pkset label{display:flex;align-items:center;gap:6px;flex-wrap:wrap}.pkper{line-height:1.8}
.ernhow{margin-top:10px;font-size:12px;line-height:1.8}.ernhow summary{cursor:pointer;font-weight:700}.ernhow p{margin:6px 0}
.erws{display:grid;'''),
    # ٣ · «فتات» ⇒ «حصاد»
    ('''${x.green?` · <span class="erngo">🟢 فتات قابل للبيع: ${x.green}</span>`:''}''',
     '''${x.green?` · <span class="erngo">🌾 حصاد جاهز للبيع: ${x.green}</span>`:''}'''),
    ('''اضغط خانة المحفظة لترى عملاتها والفتات والركن فيها''', '''اضغط خانة المحفظة لترى عملاتها وحصادها والركن فيها'''),
    ('''   <p style="color:var(--mut2);font-size:10.5px;line-height:1.7;margin:8px 0 0">🟢 <b>أخضر</b> = الفتات (ربح Earn منذ آخر «🧹») أصبح قابلاً للبيع: أكثر من ${vaD(r.crumb_usd)}$ و≥ ${r.crumb_min} × أقل كمية في المنصة — إشارة فقط، لا يُباع شيء.
    بعد أن تبيعها بنفسك اضغط «🧹» ليبدأ العد من جديد.</p></div>`;''',
     '''   <details class="ernhow"><summary>❓ كيف تُحسب الأرقام هنا</summary>
    <p><b>📅 ربح اليوم:</b> المنصة تعطي لكل عملة في Earn «الربح المتجمّع» (كل ما ربحته منذ دخلت Earn). اللوحة تقرؤه كل دقيقتين، والزيادة بين قراءتين هي ربح
     تلك الدقيقتين — تُجمع لليوم بعملتها وبالدولار بسعرها. السحب أو انتهاء منتج لا يُحسب خسارة.</p>
    <p><b>🌾 الحصاد:</b> ما ربحته العملة في Earn منذ آخر مرة ضغطت «✅ بعته». يصبح <b>🟢 جاهزاً للبيع</b> إذا زادت قيمته على ${vaD(r.crumb_usd)}$ وكان ≥ ${r.crumb_min} × أقل كمية
     تقبلها المنصة — إشارة فقط، لا يُباع شيء آلياً. بعد أن تبيعه بنفسك اضغط «✅ بعته» ليبدأ العد من جديد (الدولار لا يحتاج بيعاً).</p>
    <p><b>🏦 في Earn الآن:</b> قيمة ما في Earn المرن والثابت بسعر العملة الآن · <b>العائد %:</b> عائد الإقراض السنوي الحقيقي للعملة في آخر ساعة.</p></details></div>`;'''),
    ('''(+c.crumb>0?`<span class="${c.green?'erngo':'ernmut'}">${c.green?'🟢 قابل للبيع':'🌱 فتات'} +<span class="num" dir="ltr">${stN(c.crumb)}</span> ≈ $${vaD(c.crumb_usd)}</span>`:'');''',
     '''(+c.crumb>0?`<span class="${c.green?'erngo':'ernmut'}">${c.green?'🌾 حصاد 🟢 جاهز للبيع':'🌾 حصاد'} +<span class="num" dir="ltr">${stN(c.crumb)}</span> ≈ $${vaD(c.crumb_usd)}</span>`:'');'''),
    ('''title="بعتها بنفسك؟ ابدأ العد من الآن">🧹</button>''', '''title="بعت حصاد هذه العملة بنفسك؟ يبدأ العد من الآن">✅ بعته</button>'''),
    ('''"msg": f"🧹 صُفّر فتات {ccy} — يبدأ العد من الآن" if n0''', '''"msg": f"✅ بدأ حصاد {ccy} من جديد — يُعدّ من الآن" if n0'''),
    ('''— ما في Earn وربح اليوم والشهر والفتات القابل للبيع">🏦 Earn</button>''', '''— ما في Earn وربح اليوم والشهر والحصاد الجاهز للبيع">🏦 Earn</button>'''),
    ('''title="فتات التقريب الذي لا يُباع بخطوة المنصة''', '''title="كسور التقريب التي لا تُباع بخطوة المنصة'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    import re as _re
    left = [ln for ln in s.split("\n") if "فتات" in ln and not ln.lstrip().startswith("#") and '"""' not in ln]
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
    print(f"✅ {len(R)} replacements · 🏦 each bot's share of the dollars · «🌾 حصاد» instead of «فتات» · the park in a table with a real example · {p}"
          + (f"\n   ℹ️ «فتات» left only in code comments/docstrings: {len(left)} line(s)" if left else ""))
