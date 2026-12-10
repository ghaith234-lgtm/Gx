# 🌐 v3.38.0 — the English dictionary of the dashboard (I18N_EN_JSON inside Holy_Dashboard.pyw)
#   python3 devtests/tools/i18n.py keys    [dash] [-o out.json]     every Arabic text of the page (HTML · JS strings · templates · attributes)
#                                                                    + the server's «msg» texts, as canonical keys (the same i18n_canon as the
#                                                                    page's translator) — prints how many are still missing
#   python3 devtests/tools/i18n.py missing [dash] [-o out.json]     only the keys the dictionary lacks (to translate next)
#   python3 devtests/tools/i18n.py merge   tr.json [dash]           adds {key: English} to the dictionary (checks the {} count · no Arabic left)
#   python3 devtests/tools/i18n.py stats   [dash]
# The canonical key: whitespace collapsed · every run of Latin letters/digits (with . , : / + - × % $ € # @ & * ') ⇒ {} · ${…} of a template ⇒ {}
import json, re, sys

AR = re.compile(r"[؀-ۿ]")
CA = re.compile(r"[A-Za-z0-9٠-٩]")
C = re.compile(r"[A-Za-z0-9٠-٩._,:/+\-−×%$€#@&*'’]+")
SENT = ""
ATTRS = ("title", "aria-label", "placeholder", "alt", "data-s", "data-x")


BIDI = re.compile("[\u200e\u200f\u202a-\u202e\u2066-\u2069]")


def canon(s):
    a = []

    def rep(m):
        if not CA.search(m.group(0)):
            return m.group(0)
        a.append(m.group(0))
        return "{}"
    k = C.sub(rep, re.sub(r"\s+", " ", BIDI.sub("", s)).strip())
    return k, a


def holes(k):
    return k.count("{}")


# ── a small JavaScript reader: strings · templates (with ${…} nesting) · comments · regex literals
_RX_PREV = set("(,=:[!&|?{};+-*%<>~^")
_RX_KW = ("return", "typeof", "case", "in", "of", "delete", "void", "throw", "new", "else", "do")


def js_strings(src):
    """every string / template literal of a script ⇒ its text (a template's ${…} ⇒ SENT · strings inside ${…} found too)"""
    out = []
    i, n = 0, len(src)

    def prev_sig(j):
        j -= 1
        while j >= 0 and src[j] in " \t\r\n":
            j -= 1
        if j < 0:
            return "", ""
        w = j
        while w >= 0 and (src[w].isalnum() or src[w] in "_$"):
            w -= 1
        return src[j], src[w + 1:j + 1]

    def read_template(j):
        """src[j] == '`' ⇒ (end index after the closing `, text with SENT)"""
        j += 1
        buf = []
        while j < n:
            ch = src[j]
            if ch == "\\":
                buf.append(src[j:j + 2]); j += 2; continue
            if ch == "`":
                return j + 1, "".join(buf)
            if ch == "$" and j + 1 < n and src[j + 1] == "{":
                j = read_code(j + 2, stop="}")
                buf.append(SENT)
                continue
            buf.append(ch); j += 1
        return j, "".join(buf)

    def read_quote(j):
        q = src[j]; j += 1; buf = []
        while j < n:
            ch = src[j]
            if ch == "\\":
                buf.append(src[j:j + 2]); j += 2; continue
            if ch == q or ch == "\n":
                return j + 1, "".join(buf)
            buf.append(ch); j += 1
        return j, "".join(buf)

    def read_code(j, stop=None):
        depth = 0
        while j < n:
            ch = src[j]
            if stop and ch == "}" and depth == 0:
                return j + 1
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            if ch in "'\"":
                j, s = read_quote(j); out.append(s); continue
            if ch == "`":
                j, s = read_template(j); out.append(s); continue
            if ch == "/" and j + 1 < n and src[j + 1] == "/":
                e = src.find("\n", j); j = n if e < 0 else e; continue
            if ch == "/" and j + 1 < n and src[j + 1] == "*":
                e = src.find("*/", j + 2); j = n if e < 0 else e + 2; continue
            if ch == "/":
                p, w = prev_sig(j)
                if p == "" or p in _RX_PREV or w in _RX_KW:
                    j += 1; cls = False
                    while j < n:
                        c2 = src[j]
                        if c2 == "\\":
                            j += 2; continue
                        if c2 == "[":
                            cls = True
                        elif c2 == "]":
                            cls = False
                        elif c2 == "/" and not cls:
                            j += 1; break
                        elif c2 == "\n":
                            break
                        j += 1
                    while j < n and src[j].isalpha():
                        j += 1
                    continue
            j += 1
        return j

    while i < n:
        i = read_code(i)
    return out


_TAG = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9\-]*)((?:[^<>\"']|\"[^\"]*\"|'[^']*')*)>")
_ATT = re.compile(r"""([a-zA-Z\-:]+)\s*=\s*("([^"]*)"|'([^']*)')""")


def html_frags(s):
    """an HTML-ish text ⇒ its text pieces between tags + the translatable attributes"""
    s = re.sub(r"<!--[\s\S]*?-->", " ", s)
    out = []
    pos = 0
    for m in _TAG.finditer(s):
        out.append(s[pos:m.start()])
        for a in _ATT.finditer(m.group(3) or ""):
            if a.group(1).lower() in ATTRS:
                out.append(a.group(3) if a.group(3) is not None else a.group(4))
        pos = m.end()
    out.append(s[pos:])
    return out


def page_parts(dash):
    t = open(dash, encoding="utf-8").read()
    pages = []
    for name in ("HTML_PAGE", "LOGIN_PAGE"):
        m = re.search(r'^%s = r?"""' % name, t, re.M)
        if m:
            e = t.find('"""', m.end())
            pages.append(t[m.end():e])
    return t, pages


# names written in their own language on purpose (the language switch) — never translated
KEEP = {"العربية", "🌐 العربية"}


def collect(dash):
    """{canonical key: example original}"""
    t, pages = page_parts(dash)
    K = {}

    def add(s):
        s = s.replace("\\n", "\n").replace("\\'", "'").replace('\\"', '"').replace("\\`", "`")
        for piece in html_frags(s):
            if not AR.search(piece):
                continue
            k, _ = canon(piece)
            if k and AR.search(k) and len(k) < 2000 and k not in KEEP:
                K.setdefault(k, piece.strip()[:300])
    for pg in pages:
        pg = re.sub(r"<!--[\s\S]*?-->", " ", pg)
        pos = 0
        for m in re.finditer(r"<(script|style)\b[^>]*>([\s\S]*?)</\1>", pg):
            add(pg[pos:m.start()])
            if m.group(1) == "script":
                for s in js_strings(m.group(2)):
                    add(s)
            pos = m.end()
        add(pg[pos:])
    # the server's messages shown in the page (toasts · windows): "msg": "…" / f"…"
    for m in re.finditer(r'"msg"\s*:\s*f?"((?:[^"\\\n]|\\.)*)"', t):
        s = re.sub(r"\{[^{}]*\}", SENT, m.group(1))
        add(s)
    return K


def load_dict(dash):
    t = open(dash, encoding="utf-8").read()
    m = re.search(r'^I18N_EN_JSON = r"""', t, re.M)
    e = t.find('"""', m.end())
    return t, m.end(), e, json.loads(t[m.end():e])


def save_dict(dash, D):
    t, a, e, _ = load_dict(dash)
    body = "{\n" + ",\n".join(json.dumps(k, ensure_ascii=False) + ": " + json.dumps(D[k], ensure_ascii=False) for k in sorted(D)) + "\n}"
    assert '"""' not in body
    open(dash, "w", encoding="utf-8").write(t[:a] + body + t[e:])


def main():
    args = [a for a in sys.argv[1:]]
    cmd = args.pop(0) if args else "stats"
    out = None
    if "-o" in args:
        i = args.index("-o"); out = args[i + 1]; del args[i:i + 2]
    if cmd == "merge":
        src = args.pop(0)
    dash = args[0] if args else "Holy_Dashboard.pyw"
    _, _, _, D = load_dict(dash)
    if cmd in ("keys", "missing", "stats"):
        K = collect(dash)
        miss = {k: v for k, v in K.items() if k not in D}
        print(f"keys {len(K)} · translated {len(K) - len(miss)} · missing {len(miss)} · dictionary {len(D)}")
        if out:
            json.dump(K if cmd == "keys" else miss, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        return
    if cmd == "merge":
        T = json.load(open(src, encoding="utf-8"))
        bad = []
        for k, v in T.items():
            if not isinstance(v, str) or not v.strip():
                bad.append((k, "empty")); continue
            if AR.search(v):
                bad.append((k, "Arabic left")); continue
            nh = len(re.findall(r"\{\d*\}", v))
            if nh != holes(k) and not (holes(k) and re.search(r"\{\d+\}", v)):
                bad.append((k, f"holes {holes(k)} ≠ {nh}")); continue
            D[k] = v
        save_dict(dash, D)
        print(f"merged {len(T) - len(bad)} · rejected {len(bad)} · dictionary {len(D)}")
        for b in bad[:40]:
            print("  ✗", b[1], "|", b[0][:120])
        return


if __name__ == "__main__":
    main()
