"""Build the English edition of AI Horizon (en/index.html) from the Arabic source.

    python3 tools/build_en.py en/index.html

The Arabic site is never touched. This script reads tools/src/ai-horizon.html, then:
  1. swaps the topic texts and the glossary for the English in tools/src/en/content.json,
  2. applies the exact replacements in tools/src/en/ui.py (each must be found the expected number of
     times, so a change in the Arabic source stops this build with a clear message instead of
     leaving Arabic on an English page),
  3. adds tools/src/en/en.css and tools/src/en/overrides.js (English home and about pages,
     the pages not translated yet, the language switch in Settings),
  4. wraps it all in an English page (lang="en" dir="ltr").

Stage 1 (December 2026): the topics and the glossary. The facts, tools, lab, quiz and Ask Ufuq are
still Arabic-only, so their pages are hidden in English and the page is marked noindex.
It is separate from build_public.py on purpose: a problem here never blocks the Arabic site.
"""
import sys
import os
import re
import json
import runpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fingerprint as fp

EN = os.path.join(HERE, 'src', 'en')
src = open(os.path.join(HERE, 'src', 'ai-horizon.html'), encoding='utf-8').read()
content = json.load(open(os.path.join(EN, 'content.json'), encoding='utf-8'))
PAIRS = runpy.run_path(os.path.join(EN, 'ui.py'))['PAIRS']
CSS = open(os.path.join(EN, 'en.css'), encoding='utf-8').read()
JS = open(os.path.join(EN, 'overrides.js'), encoding='utf-8').read()


def stop(msg):
    sys.exit('build_en: ' + msg)


def rep(s, old, new, n=1):
    c = s.count(old)
    if c != n:
        stop('expected %d × %r, found %d. The Arabic source changed: update tools/src/en/ui.py' % (n, old[:90], c))
    return s.replace(old, new)


# ---------- read the Arabic data blocks (JS literals in this site's own style) ----------
TOK = re.compile(r'"(?:[^"\\\n]|\\.)*"|/\*.*?\*/|//[^\n]*|[A-Za-z_$][\w$]*|\s+|.', re.S)


def js_data(lit):
    parts = []
    for m in TOK.finditer(lit):
        t = m.group(0)
        if t.startswith('/*') or t.startswith('//'):
            continue
        if t in (']', '}'):  # drop a trailing comma
            k = len(parts) - 1
            while k >= 0 and parts[k].isspace():
                k -= 1
            if k >= 0 and parts[k] == ',':
                parts[k] = ''
        elif t[0].isalpha() or t[0] in '_$':
            if t not in ('true', 'false', 'null'):
                t = '"' + t + '"'  # bare object key
        parts.append(t)
    return json.loads(''.join(parts))


def grab(s, start, end):
    """start ends with the opening bracket, end with the closing bracket and ';'."""
    a = s.index(start)
    b = s.index(end, a) + len(end)
    return a, b, js_data(s[a + len(start) - 1:b - 1])


q = lambda x: json.dumps(x, ensure_ascii=False)
AR_TAG = {'تقدير': 'Estimate', 'استنتاج': 'Inference', 'سؤال مفتوح': 'Open question'}

sa, sb, SECTIONS = grab(src, 'const SECTIONS = [', '\n];')
la, lb, LEVELS = grab(src, 'const LEVELS={', '\n};')
ba, bb, BLURB = grab(src, 'const BLURB={', '};')
ta, tb, TERMS = grab(src, 'const TERMS = [', '\n];')

# ---------- check the English against the Arabic it was translated from ----------
missing, stale = [], []
by_id = {t['id']: t for t in content['topics']}
for s in SECTIONS:
    if set(s) - {'id', 'name', 'en', 'body', 'facts'}:
        stop('topic %s has a new field %s: teach build_en.py about it' % (s['id'], sorted(set(s) - {'id', 'name', 'en', 'body', 'facts'})))
    e = by_id.get(s['id'])
    if not e:
        missing.append('topic ' + s['id'])
        continue
    now = {'name': s['name'], 'blurb': BLURB[s['id']], 'body': s['body'], 'easy': LEVELS[s['id']]['easy'],
           'deep': LEVELS[s['id']]['deep'], 'facts': s['facts']}
    for k, v in now.items():
        if e['ar'].get(k) != v:
            stale.append('topic %s: %s' % (s['id'], k))
    if len(e['body']) != len(s['body']) or len(e['facts']) != len(s['facts']):
        missing.append('topic %s: the Arabic has %d paragraphs and %d number cards, the English %d and %d'
                       % (s['id'], len(s['body']), len(s['facts']), len(e['body']), len(e['facts'])))
    for f in e['facts']:
        if f.get('k') and f['k'] not in AR_TAG.values():
            stop('topic %s: unknown tag %r (use Estimate, Inference or Open question)' % (s['id'], f['k']))
by_ar = {t['ar']: t for t in content['terms']}
for ar, en, d, cat in TERMS:
    e = by_ar.get(ar)
    if not e:
        missing.append('term «%s» (%s)' % (ar, en))
    elif e['def_ar'] != d:
        stale.append('term «%s» (%s)' % (ar, en))
if missing:
    stop('no English yet for:\n  ' + '\n  '.join(missing) + '\nAdd it to tools/src/en/content.json (with the Arabic in "ar" / "def_ar").')
for x in stale:
    print('build_en: the Arabic changed after translation, check the English of', x)

# ---------- the English data, in the same line layout as the Arabic (fingerprint.mark_more reads it) ----------
topics = [by_id[s['id']] for s in SECTIONS]
L = ['const SECTIONS = [']
for i, s in enumerate(SECTIONS):
    e = topics[i]
    L.append('  {id:%s, name:%s, en:%s,' % (q(s['id']), q(e['name']), q(s['name'])))
    L.append('   body:[')
    L += ['    ' + q(p) + (',' if j < len(e['body']) - 1 else '],') for j, p in enumerate(e['body'])]
    L.append('   facts:[')
    for j, f in enumerate(e['facts']):
        row = '{v:%s, l:%s%s}' % (q(f['v']), q(f['l']), ', k:' + q(f['k']) if f.get('k') else '')
        L.append('    ' + row + (',' if j < len(e['facts']) - 1 else ']}' + (',' if i < len(SECTIONS) - 1 else '')))
L.append('];')
EN_SECTIONS = '\n'.join(L)
L = ['const LEVELS={']
for i, e in enumerate(topics):
    L.append(' %s:{easy:%s,' % (e['id'], q(e['easy'])))
    L.append('  deep:%s}%s' % (q(e['deep']), ',' if i < len(topics) - 1 else ''))
L.append('};')
EN_LEVELS = '\n'.join(L)
EN_BLURB = 'const BLURB={' + ','.join('%s:%s' % (e['id'], q(e['blurb'])) for e in topics) + '};'
L = ['const TERMS = [']
for i, (ar, en, d, cat) in enumerate(TERMS):
    L.append('  [%s, %s, %s, %s]%s' % (q(en), q(ar), q(by_ar[ar]['def']), q(cat), ',' if i < len(TERMS) - 1 else ''))
L.append('];')
EN_TERMS = '\n'.join(L)

# replace from the end of the file backwards, so the earlier positions stay valid
for a, b, new in sorted([(sa, sb, EN_SECTIONS), (la, lb, EN_LEVELS), (ba, bb, EN_BLURB), (ta, tb, EN_TERMS)], reverse=True):
    src = src[:a] + new + src[b:]

# stage 1: no facts yet (the 322 facts, their sources and charts stay Arabic-only for now)
ka = src.index('const KB_RAW = [\n')
kb = src.index('\n];', ka) + 3
cats = re.findall(r'\[\s*"K\d+"\s*,\s*"([a-z_]+)"', src[ka:kb])
n_facts = len(cats)
per_topic = {c: cats.count(c) for c in dict.fromkeys(cats)}
src = src[:ka] + 'const KB_RAW = [\n];' + src[kb:]
src, n = re.subn(r'^const SRC = \{.*\};$', 'const SRC = {};', src, flags=re.M)
if n != 1:
    stop('could not find the SRC line')

# ---------- interface text ----------
for p in PAIRS:
    old, new, cnt = p if len(p) == 3 else (p[0], p[1], 1)
    src = rep(src, old, new, cnt)

# version line: «الإصدار 1.12 · آخر تحديث 5 ديسمبر 2026» → "Version 1.12 · Updated 5 December 2026"
MONTHS = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
EN_MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
m = re.search(r'<a class="ver-link" href="#changelog" title="سجل التحديثات"><small class="ver">الإصدار ([0-9.]+) · آخر تحديث (\d+) (\S+) (\d{4})</small><span class="sr-only"> \(سجل التحديثات\)</span></a>', src)
if not m or m.group(3) not in MONTHS:
    stop('could not read the version line in the footer')
version = m.group(1)
src = src.replace(m.group(0), '<p class="ver"><small>Version %s · Updated %s %s %s</small></p>'
                  % (version, m.group(2), EN_MONTHS[MONTHS.index(m.group(3))], m.group(4)))

# English styles after the Arabic ones; English code just before the site starts (function declarations here
# replace the Arabic ones of the same name, e.g. renderHome and renderAbout)
src = rep(src, '\n</style>', '\n' + CSS + '\n</style>')
JS = rep(rep(JS, '__AR_FACTS__', str(n_facts)), '__AR_Q__', json.dumps(per_topic))
src = rep(src, '\nroute();\n</script>', '\n/* ===== English edition (tools/src/en/overrides.js) ===== */\n' + JS + '\nroute();\n</script>')

# ---------- the page ----------
i = src.index('</style>') + len('</style>')
head, body = src[:i], src[i:]
head = head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
bid = fp.build_id(src, 'en' + version)
body, marked = fp.mark_more(body)
NAMES = '<span lang="ar" dir="rtl">خالد يزيد العنزي</span> and <span lang="ar" dir="rtl">تركي عبدالكريم الدغيمان</span>'
SIG = ('<!-- AI Horizon (أفق الذكاء), English edition · https://ufuq-ai.github.io/en/ · © 2026 خالد يزيد العنزي and تركي عبدالكريم الدغيمان. '
       'All rights reserved. Copying or republishing the code or content without written permission is not allowed. Build: ' + bid + ' -->'
       '<meta name="ufuq-build" content="' + bid + '">')
# the same two guards as the Arabic site (build_public.py), in English: a copy on another host gets a banner
# that names the original. They never run on the site itself, in file: or on localhost.
OK_HOST = ('var o=["oi.buhtig.ia-qufu"].map(function(s){return s.split("").reverse().join("")}),h=(location.hostname||"").toLowerCase(),p=location.protocol;'
           'if(p==="file:"||!h||h==="localhost"||h==="127.0.0.1"||o.indexOf(h)>=0||/\\.translate\\.goog$/.test(h)||h==="web.archive.org")return;')
BANNER = ('var a="<a href=\\"https://ufuq-ai.github.io/en/\\" style=\\"color:#5a2d00;text-decoration:underline;white-space:nowrap\\">ufuq-ai.github.io/en</a>";'
          'if(!document.querySelector(".ufq-copy")){var b=document.createElement("div");b.setAttribute("role","note");b.className="ufq-copy";'
          'b.style.cssText="position:relative;z-index:60;background:#ffd796;color:#2a1a00;text-align:center;font:700 14px/1.7 system-ui,sans-serif;padding:8px 14px;direction:ltr";'
          'b.innerHTML="This is a copy of AI Horizon. The original site: "+a;document.body.insertBefore(b,document.body.firstChild);}')
GUARD = ('<script>/* AI Horizon · ' + bid + ' */(function(){try{' + OK_HOST +
         'console.log("%cAI Horizon","font:700 20px sans-serif;color:#7b45ff","\\n© 2026 the AI Horizon team. All rights reserved.\\nThe original site: https://ufuq-ai.github.io/en/\\nCopying the code or content without written permission is not allowed.\\nBuild: ' + bid + '");'
         + BANNER + '}catch(e){}})();</script>')
GUARD2 = (';(function(){function g(){try{' + OK_HOST + BANNER +
          'var f=document.querySelector("footer.foot");if(f&&!f.querySelector(".ufq-orig")){var n=document.createElement("p");n.className="ufq-orig";'
          'n.style.cssText="margin:18px auto 0;display:inline-block;background:#ffd796;color:#2a1a00;border-radius:999px;padding:4px 14px;font-weight:700";'
          'n.innerHTML="The original site: "+a;f.appendChild(n);}}catch(e){}}'
          'addEventListener("hashchange",g);setTimeout(g,1500);setInterval(g,20000);})();')
HC = 'addEventListener("hashchange",route);'
body = rep(body, HC, HC + GUARD2)
# copying a long passage adds the source under it
COPYSRC = ('<script>document.addEventListener("copy",function(e){try{'
           'var t=e.target,el=t&&(t.nodeType===1?t:t.parentElement);if(el&&el.closest&&el.closest("input,textarea,[contenteditable]"))return;'
           'var s=window.getSelection();if(!s||s.isCollapsed||!s.rangeCount||!e.clipboardData)return;'
           'var x=s.toString();if(x.replace(/[\\s\\u200b\\u2060-\\u2064]/g,"").length<40)return;'
           'var h=location.hash,u="https://ufuq-ai.github.io/en/"+(/^#[\\w-]+$/.test(h)?h:""),l="Source: AI Horizon "+u,d=document.createElement("div");'
           'for(var i=0;i<s.rangeCount;i++)d.appendChild(s.getRangeAt(i).cloneContents());'
           'e.clipboardData.setData("text/plain",x+"\\n\\n"+l);'
           'e.clipboardData.setData("text/html",d.innerHTML+"<p>Source: AI Horizon <a href=\\""+u+"\\">"+u+"</a></p>");'
           'e.preventDefault();}catch(_){}});</script>')
# the same visit counter as the Arabic site (GoatCounter, no cookies, no personal data); the path starts with /en/
GC = ('<script>if(location.hostname==="ufuq-ai.github.io"&&location.hash!=="#no-count"&&!(function(){try{return (JSON.parse(localStorage.getItem("ufuq-set")||"{}")||{}).nocount}catch(e){return false}})()){'
      'window.goatcounter={path:function(){return location.pathname+location.hash}};'
      'addEventListener("hashchange",function(){var g=window.goatcounter;if(g&&g.count)g.count({path:location.pathname+location.hash})});'
      'var gc=document.createElement("script");gc.async=true;gc.src="https://gc.zgo.at/count.js";'
      'gc.setAttribute("data-goatcounter","https://ufuq-ai.goatcounter.com/count");document.head.appendChild(gc)}</script>')
out = ('<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8">' + SIG +
       '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
       '<meta name="robots" content="noindex">'  # stage 1 is a preview: search engines wait for the full edition
       '<meta name="description" content="AI Horizon: an encyclopedia of astronomy, space and the role of artificial intelligence in them. English edition, in preview.">'
       '<meta name="theme-color" content="#0b0822"><link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon-32.png" sizes="32x32" type="image/png">'
       '<link rel="apple-touch-icon" href="../apple-touch-icon.png"><link rel="canonical" href="https://ufuq-ai.github.io/en/">'
       '<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>'
       + head + '</head><body>' + body + GUARD + COPYSRC + GC + '</body></html>')
for p in sys.argv[1:]:
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(out)
print('built en', len(out), 'marked', marked, 'build', bid, 'stale', len(stale), 'facts left in Arabic', n_facts)
