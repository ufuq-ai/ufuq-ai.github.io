#!/usr/bin/env python3
"""بصمة أفق المخفية.

يستعملها build_public.py ليضع في كل معلومة من الموسوعة (في النسخة العامة فقط) بصمتين من حروف لا تُرى،
فيها رقم المعلومة. من ينسخ النص من الموقع تنتقل معه البصمة دون أن يراها.

كشف البصمة في نص مشبوه:
  python3 tools/fingerprint.py check ملف.txt      (أو ملف HTML محفوظ من موقع آخر)
  python3 tools/fingerprint.py check < نص.txt
"""
import hashlib
import re
import sys

# 2-bit symbols and a marker, all default-ignorable format characters: invisible, no effect on Arabic joining
# (they sit right after a space), ignored by the site's search.
SYM = ['​', '⁠', '⁡', '⁢']
MARK = '⁣'
TAG = 0xAF
ALL = ''.join(SYM) + MARK
STRIP_RE = re.compile('[' + ALL + ']')
FIND_RE = re.compile(MARK + '([' + ''.join(SYM) + ']{16})' + MARK)


def _sym(byte):
    return ''.join(SYM[(byte >> s) & 3] for s in (6, 4, 2, 0))


def encode(n):
    hi, lo = (n >> 8) & 255, n & 255
    data = [TAG, hi, lo, TAG ^ hi ^ lo ^ 0x5A]
    return MARK + ''.join(_sym(b) for b in data) + MARK


def decode(chunk):
    vals = [SYM.index(c) for c in chunk]
    data = [(vals[i] << 6) | (vals[i + 1] << 4) | (vals[i + 2] << 2) | vals[i + 3] for i in range(0, 16, 4)]
    if data[0] != TAG or data[3] != (TAG ^ data[1] ^ data[2] ^ 0x5A):
        return None
    return (data[1] << 8) | data[2]


def mark_text(text, n, at=(0.2, 0.65)):
    """Insert the mark for entry number n right after a space near each relative position."""
    sig = encode(n)
    out, used = text, set()
    for frac in sorted(at, reverse=True):  # from the end, so earlier positions stay valid
        i = out.find(' ', int(len(out) * frac))
        if i < 0 or i in used:
            continue
        used.add(i)
        out = out[:i + 1] + sig + out[i + 1:]
    return out


# a KB_RAW row up to the opening quote of its 5th field (the answer), with either spacing style
ROW_RE = re.compile(r'(\[\s*"K(\d+)"\s*,\s*"[a-z_]+"\s*,\s*"(?:[^"\\]|\\.)*"\s*,\s*"(?:[^"\\]|\\.)*"\s*,\s*")((?:[^"\\]|\\.)*)"')


def mark_kb(html):
    """Mark every encyclopedia answer (5th field of each KB_RAW row). Returns (html, count)."""
    count = 0

    def sub(m):
        nonlocal count
        count += 1
        return m.group(1) + mark_text(m.group(3), int(m.group(2))) + '"'
    return ROW_RE.sub(sub, html), count


# 1.8.1: البصمة في بقية نصوص الموسوعة، كل نوع في مجال أرقام خاص به:
#   K: معلومات «اسأل أفق» (1–9999)، G: شرح مصطلحات القاموس (10000 + ترتيب المصطلح)،
#   M: تصحيحات «حقيقة أم خرافة» (20000 + الترتيب)، T: فقرات شرح المواضيع (30000 + رقم الموضوع×100 + الفقرة؛ 90 السهل و91 العميق).
G_BASE, M_BASE, T_BASE = 10000, 20000, 30000
STR_RE = r'"((?:[^"\\]|\\.)*)"'


def label(n):
    if n < G_BASE:
        return 'K%d' % n
    if n < M_BASE:
        return 'G%d' % (n - G_BASE)
    if n < T_BASE:
        return 'خرافة %d' % (n - M_BASE)
    sec, par = divmod(n - T_BASE, 100)
    return 'موضوع %d %s' % (sec + 1, {90: 'سهل', 91: 'عميق'}.get(par, 'فقرة %d' % (par + 1)))


def mark_sentence(text, n):
    """For glossary definitions: after a sentence end, never inside a multi-word term name (the glossary links term names)."""
    sig = encode(n)
    i = text.find('. ')
    return text[:i + 2] + sig + text[i + 2:] if i >= 0 else text + sig


def _block(html, start, end='\n];'):
    a = html.index(start)
    b = html.index(end, a)
    return a, b


def mark_more(html):
    """Mark glossary definitions, myth corrections and topic articles. Returns (html, count)."""
    count = 0
    # glossary: TERMS rows ["ar", "en", "definition", "cat"]
    a, b = _block(html, 'const TERMS = [')
    blk, i = html[a:b], 0
    out = []
    for line in blk.split('\n'):
        m = re.match(r'^(\s*\[' + STR_RE + r',\s*' + STR_RE + r',\s*")((?:[^"\\]|\\.)*)(".*)$', line)
        if m:
            i += 1
            count += 1
            line = m.group(1) + mark_sentence(m.group(4), G_BASE + i) + m.group(5)
        out.append(line)
    html = html[:a] + '\n'.join(out) + html[b:]
    # myths: MYTHS rows ["claim",true|false,"correction","K.."]
    a, b = _block(html, 'const MYTHS=[')
    blk, i = html[a:b], 0
    out = []
    for line in blk.split('\n'):
        m = re.match(r'^(\s*\[' + STR_RE + r',(?:true|false),")((?:[^"\\]|\\.)*)(".*)$', line)
        if m:
            i += 1
            count += 1
            line = m.group(1) + mark_text(m.group(3), M_BASE + i) + m.group(4)
        out.append(line)
    html = html[:a] + '\n'.join(out) + html[b:]
    # topic articles: SECTIONS body paragraphs, then LEVELS easy/deep
    a, b = _block(html, 'const SECTIONS = [')
    blk, sec, par, ids, out = html[a:b], -1, 0, [], []
    for line in blk.split('\n'):
        m = re.match(r'^\s*\{id:"([a-z_]+)"', line)
        if m:
            sec += 1
            par = 0
            ids.append(m.group(1))
        m = re.match(r'^(    ")((?:[^"\\]|\\.)*)(",?|"\],?)$', line)
        if m and sec >= 0:
            count += 1
            line = m.group(1) + mark_text(m.group(2), T_BASE + sec * 100 + par) + m.group(3)
            par += 1
        out.append(line)
    html = html[:a] + '\n'.join(out) + html[b:]
    a, b = _block(html, 'const LEVELS={', '\n};')
    blk, out, cur = html[a:b], [], None
    for line in blk.split('\n'):
        m = re.match(r'^( ([a-z_]+):\{easy:")((?:[^"\\]|\\.)*)(".*)$', line)
        if m and m.group(2) in ids:
            cur = ids.index(m.group(2))
            count += 1
            line = m.group(1) + mark_text(m.group(3), T_BASE + cur * 100 + 90) + m.group(4)
        else:
            m = re.match(r'^(  deep:")((?:[^"\\]|\\.)*)(".*)$', line)
            if m and cur is not None:
                count += 1
                line = m.group(1) + mark_text(m.group(2), T_BASE + cur * 100 + 91) + m.group(3)
        out.append(line)
    html = html[:a] + '\n'.join(out) + html[b:]
    return html, count


def build_id(src, version):
    return 'v%s-%s' % (version, hashlib.sha256(src.encode('utf-8')).hexdigest()[:8])


def find(text):
    return [n for n in (decode(c) for c in FIND_RE.findall(text)) if n is not None]


def main():
    if len(sys.argv) < 2 or sys.argv[1] != 'check':
        print(__doc__)
        return
    text = open(sys.argv[2], encoding='utf-8', errors='replace').read() if len(sys.argv) > 2 else sys.stdin.read()
    ids = find(text)
    sig = 'UFUQ-AI' in text or 'ufuq-ai.github.io' in text
    if ids:
        uniq = sorted(set(ids))
        print('وُجدت بصمة أفق المخفية %d مرة، من %d نصًا: %s' % (len(ids), len(uniq), '، '.join(label(n) for n in uniq[:40])))
    else:
        print('لا توجد بصمة نصية مخفية.')
    if sig:
        print('ويوجد في النص توقيع أفق أو رابطه.')
    stray = len(STRIP_RE.findall(text))
    if stray and not ids:
        print('تنبيه: في النص %d حرفًا خفيًا من حروف البصمة بلا بصمة كاملة، ربما نُسخ جزء منها.' % stray)


if __name__ == '__main__':
    main()
