# p172 — v3.36.84 🔌 the exchange mark in its right place (the owner 29-11, with a screenshot of a compact row whose «OKX» badge was
#   stretched across the row: «مكان علامة okx خطء وصايرة بالوضع المختصر ، خليها داخلل الكرت بالمختصر فقط اكتب كتابة»):
#   · the compact row: no badge — the exchange's short name as plain text at the start of the row's second line («OKX · شبكي · نشط»)
#     (the badge sat in a column-flex box and stretched to the row's full width) · still none on the 🧪 demo
#   · the full card keeps the badge (the exchange's own icon + its short name) — and now in EVERY look: the looks ج · ب · OKX draw their
#     own head, which had no badge (it showed only in the old look) ⇒ beside the coin's symbol in each of them
#   python3 devtests/step/patches/p172_compact_ex_text.py Holy_Dashboard.pyw
import os, sys

R = [
    # ١ · السطر المختصر: كتابة فقط بأول السطر الثاني
    ('''<span class="cm-mid"><b class="cm-sym"></b>${src&&!src.demo?exBadge(src.ex,1):''}<span class="cm-ln"><span class="cm-typ"></span>''',
     '''<span class="cm-mid"><b class="cm-sym"></b><span class="cm-ln">${src&&!src.demo?exText(src.ex):''}<span class="cm-typ"></span>'''),
    ('''.cm-ln{display:flex;flex-wrap:wrap;align-items:center;gap:2px 8px;font-size:11.5px;color:var(--mut)}''',
     '''.cm-ln{display:flex;flex-wrap:wrap;align-items:center;gap:2px 8px;font-size:11.5px;color:var(--mut)}
.cm-exn{font-weight:700;letter-spacing:.3px;color:var(--mut2);flex:0 0 auto}
.sk-top .t .exb{margin-inline-start:6px;vertical-align:2px}.sk-top .t .exb b,.ok-hd .t .exb b{display:inline;font-size:inherit;font-weight:700;color:inherit;white-space:nowrap}'''),
    ('''function exBadge(id,sm){''',
     '''function exText(id){const e=EXS[id||'okx']||{};return `<span class="cm-exn" title="${gEsc(e.name||e.short||String(id||'').toUpperCase())}">${gEsc(e.short||e.name||String(id||'').toUpperCase())}</span>`}   // 🔌 v3.36.84: السطر المختصر — كتابة فقط
function exBadge(id,sm){'''),
    # ٢ · الشارة داخل الكرت بكل الأشكال (ج · ب · OKX ترسم رأسها بنفسها)
    ('''sym:b.symbol||b.name||'',kind:'',sub:'',st:'نشط',stc:'',big:'',unit:'',pill:'',pc:'',''',
     '''sym:b.symbol||b.name||'',ex:b.demo?'':(b.ex||'okx'),kind:'',sub:'',st:'نشط',stc:'',big:'',unit:'',pill:'',pc:'','''),
    ('''function skHead(el,M){return `<div class="sk-top">${M.img}<div class="t"><b>${SKE(M.sym)}</b>''',
     '''function skHead(el,M){return `<div class="sk-top">${M.img}<div class="t"><b>${SKE(M.sym)}${M.ex?' '+exBadge(M.ex,1):''}</b>'''),
    ('''  return `<div class="ok-hd">${M.img}<div class="t"><b>${SKE(M.sym)}</b><span class="ok-tag">''',
     '''  return `<div class="ok-hd">${M.img}<div class="t"><b>${SKE(M.sym)}</b>${M.ex?exBadge(M.ex,1):''}<span class="ok-tag">'''),
]

if __name__ == "__main__":
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for i, (a, b) in enumerate(R):
        if s.count(a) != 1:
            print(f"❌ replacement {i}: found {s.count(a)} times — nothing written: {a[:90]!r}"); sys.exit(1)
        s = s.replace(a, b)
    compile(s, p, "exec")
    open(p + ".tmp", "w", encoding="utf-8").write(s)
    os.replace(p + ".tmp", p)
    print(f"✅ {len(R)} replacements · 🔌 compact row = the exchange's name as text · the badge inside the card in every look · {p}")
