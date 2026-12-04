# p187 — v3.36.92 (the owner 04-12: «عندما يبيع عملة ويشتري اخرى او العكس هل يحسب الدولار بالمضبوط … او عندما باع هل راح يكون مضمون
#   الشراء او العكس انا اريد تفحص كل شيء حتى ما يضيع شي»). The dollar audit (devtests/pair/t_usd.py) found the dollar exact everywhere —
#   the one gap was what the owner SEES when the second leg cannot complete for a long time (another bot holds the free dollar · the
#   exchange refuses · no connection): the card kept saying «يكمله البوت خلال ثوانٍ» for hours and no notice was sent.
#   · `_pair_op` — the swap in flight: since when · bought what · refused how many times · waiting for a price that does not lose
#   · the card, its skins and ⚙ its details: after 2 minutes «⚠️ تبديل لم يكتمل منذ 25 دقيقة: المنصة رفضت شراء XRP 12 مرة — يعيد المحاولة
#     تلقائياً · الدولار (39.9520 USDT) محجوز للبوت ولا يُحسب لغيره» · the bot stopped with a swap open ⇒ «شغّل البوت ليُكمله»
#   · one notice after 15 minutes (after the engine's own 10-minute wait for a price that does not lose) · one notice when it completes
#   · and the skins' «اليوم» now follows «الربح يذهب إلى» like the card (p186 missed the skins' line).
#   Display + notices only — the engine is untouched.
#   python3 devtests/step/patches/p187_pair_stuck_swap.py Holy_Dashboard.pyw
import os, sys

R = [
    ('''def _pair_snapshot(b, st):
    """🔀 v3.36.79: بيانات بطاقة «شبكة عملتين» — كلها من حالة المحرك (المحرك ما يقرا شي منها)"""''',
     '''def _pair_op(st, now=None):
    """🔀 v3.36.92: التبديل الجاري — منذ متى · ماذا باع · كم مرة رُفض شراؤه · هل ينتظر سعراً لا يخسر (للبطاقة والإشعار · عرض فقط)"""
    op = st.get("op") or {}
    if not isinstance(op, dict) or not op:
        return None
    f = lambda x: float(x or 0)
    return {"id": op.get("id"), "age": round(max(0.0, (now or time.time()) - f(op.get("ts"))), 1), "kind": op.get("kind"),
            "tries": int(op.get("tries") or 0), "wait_px": bool(op.get("waitlog")), "sold": f(op.get("sold"))}


def _pair_snapshot(b, st):
    """🔀 v3.36.79: بيانات بطاقة «شبكة عملتين» — كلها من حالة المحرك (المحرك ما يقرا شي منها)"""'''),
    ('''"swaps": (st.get("swaps") or [])[-12:], "in_flight": bool(st.get("op")),''',
     '''"swaps": (st.get("swaps") or [])[-12:], "in_flight": bool(st.get("op")), "op": _pair_op(st),'''),
    ('''                        prev["pair_n"] = _n
                    continue                                       # 🔀 لا يستعمل منطق الدولار أدناه''',
     '''                        prev["pair_n"] = _n
                    _safe(_pair_stuck_tick, b, st, prev, default=None)     # 🔀 v3.36.92: تبديل لم يكتمل ⇒ إشعار واحد + إشعار اكتماله
                    continue                                       # 🔀 لا يستعمل منطق الدولار أدناه'''),
    ('''def notifier_loop():
    while True:''',
     '''PAIR_STUCK_S = 900                  # 🔀 v3.36.92: تبديل لم يكتمل 15 دقيقة (بعد مهلة المحرك العشر دقائق لسعر لا يخسر) ⇒ إشعار واحد


def _ar_cnt(n, one, two, few, many):
    """العدد مع معدوده: 1 ⇒ مرة واحدة · 2 ⇒ مرتين · 3–10 ⇒ مرات · 11 فأكثر ⇒ مرة"""
    n = int(n)
    return one if n == 1 else two if n == 2 else f"{n} {few if 3 <= n % 100 <= 10 else many}"


def _ar_mins(m):
    m = max(1, int(m))
    if m < 60:
        return _ar_cnt(m, "دقيقة واحدة", "دقيقتين", "دقائق", "دقيقة")
    return _ar_cnt(m // 60, "ساعة واحدة", "ساعتين", "ساعات", "ساعة") + (" و" + _ar_cnt(m % 60, "دقيقة واحدة", "دقيقتين", "دقائق", "دقيقة") if m % 60 else "")


def _pair_stuck_tick(b, st, prev, now=None):
    """🔀 v3.36.92 (المالك 04-12: «انا اريد تفحص كل شيء حتى ما يضيع شي»): الرجل الثاني تأخّر 15 دقيقة ⇒ إشعار واحد للتبديل (الدولار
    محجوز للبوت ويعيد المحاولة) · ثم إشعار حين يكتمل · إشعار فقط — البوت هو من يكمله · الإقلاع الهادئ ⇒ ينتظر ولا يُحسب مرسلاً"""
    if getattr(_TG_QUIET, "on", False):
        return None
    now = now or time.time()
    q = _pair_op(st, now)
    o, mn = _pair_parts(b)
    s = prev.get("pair_stuck")
    if s and (not q or q.get("id") != s.get("id")):
        tg_send(f"✅ *اكتمل التبديل — شبكة عملتين `{o}/{mn}`*\\n"
                f"━━━━━━━━━━━━━\\n"
                f"عاد الدولار المحجوز عملةً بعد {_ar_mins((now - float(s.get('t') or now)) / 60)} من بدء التبديل")
        prev["pair_stuck"] = s = None
    if q and q["age"] >= PAIR_STUCK_S and not s:
        sold_c, buy_c = (mn, o) if q["kind"] == "buy" else (o, mn)
        why = ("ينتظر سعراً لا يخسر" if q["wait_px"] else
               (f"رفضت المنصة الشراء {_ar_cnt(q['tries'], 'مرة واحدة', 'مرتين', 'مرات', 'مرة')} (السبب في سجل البوت)" if q["tries"]
                else "ينتظر الاتصال بالمنصة"))
        tg_send(f"⚠️ *تبديل لم يكتمل — شبكة عملتين `{o}/{mn}`*\\n"
                f"━━━━━━━━━━━━━\\n"
                f"🔀 باع `{q['sold']:.8g}` {sold_c} وينتظر شراء {buy_c} منذ {_ar_mins(q['age'] / 60)}\\n"
                f"💵 `{float(st.get('usd_booked') or 0):.4f}` USDT محجوزة للبوت — لا تُحسب لأي بوت آخر\\n"
                f"🔁 {why} — يعيد المحاولة تلقائياً")
        prev["pair_stuck"] = {"id": q.get("id"), "t": now - q["age"]}
    return prev.get("pair_stuck")


def notifier_loop():
    while True:'''),
    ('''function pairDay(P,MN,O){''',
     '''/* 🔀 v3.36.92: التبديل الجاري — بعد دقيقتين: منذ متى ولماذا لم يكتمل (المالك: «اريد تفحص كل شيء حتى ما يضيع شي») */
function pairOpLate(P){return !!P.in_flight&&(+((P.op||{}).age)||0)>=120}
function pairOpTxt(P,MN,O,alive){const q=P.op||{},u=(+P.usd_booked||0)>0?` (\u2066${(+P.usd_booked).toFixed(4)} USDT\u2069)`:'',bc=q.kind==='buy'?O:MN;
  if(!P.in_flight)return '';
  if(alive===false)return `⛔ تبديل غير مكتمل والبوت متوقف — الدولار${u} محجوز له · شغّل البوت ليُكمله`;
  if(!pairOpLate(P))return `⏳ تبديل جارٍ عبر الدولار${u} — يكمله البوت خلال ثوانٍ`;
  const n=+q.tries||0,tt=n===1?'مرة واحدة':n===2?'مرتين':(n%100>=3&&n%100<=10?n+' مرات':n+' مرة');
  const why=q.wait_px?`ينتظر سعراً لا يخسر لشراء ${bc} (حتى 10 دقائق)`:(n>0?`رفضت المنصة شراء ${bc} ${tt} — يعيد المحاولة تلقائياً`:`ينتظر الاتصال بالمنصة لشراء ${bc}`);
  return `⚠️ تبديل لم يكتمل منذ ${appAgo(Date.now()/1000-(+q.age||0))}: ${why} · الدولار${u} محجوز للبوت ولا يُحسب لغيره`}
function pairDay(P,MN,O){'''),
    ('''  else if(P.in_flight)st=`⏳ تبديل جارٍ عبر الدولار${(+P.usd_booked||0)>0?` (${(+P.usd_booked).toFixed(4)} USDT)`:''} — يكمله البوت خلال ثوانٍ`;''',
     '''  else if(P.in_flight)st=pairOpTxt(P,MN,O,b.alive);                  // 🔀 v3.36.92: منذ متى ولماذا'''),
    ('''      <tr><td style="text-align:right">💲 السعران الآن</td>''',
     '''${P.in_flight?`      <tr><td style="text-align:right">⏳ التبديل الجاري</td><td>${gEsc(pairOpTxt(P,pairMN(b),pairON(b),b.alive))}</td></tr>`:''}
      <tr><td style="text-align:right">💲 السعران الآن</td>'''),
    ('''    M.pl=['اليوم',pairS(P.today)+' '+MN];M.pc=sign(P.today);''',
     '''    {const D_=pairDay(P,MN,O);M.pl=['اليوم',D_.s];M.pc=sign(D_.v)}     // 🔀 v3.36.92: الربحان حسب «الربح يذهب إلى» (مثل البطاقة)'''),
    ('''    M.chips=(P.in_flight?'<span class="chip gOn">⏳ تبديل جارٍ عبر الدولار</span>':'')''',
     '''    M.chips=(P.in_flight?(pairOpLate(P)?`<span class="chip">⚠️ تبديل لم يكتمل منذ ${appAgo(Date.now()/1000-(+(P.op||{}).age||0))}</span>`:'<span class="chip gOn">⏳ تبديل جارٍ عبر الدولار</span>'):'')'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    compile(s, p, "exec")
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        f.write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R)} replacements · 🔀 a stuck swap: since when and why on the card, its skins and details · one notice after 15 minutes "
          f"and one when it completes · the skins' «اليوم» by «الربح يذهب إلى» · {p}")
