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

Stage 1 (December 2026): the topics and the glossary. Stage 2 (December 2026): the 322 facts and the
names of their sources. The charts, tools, lab, quiz and Ask Ufuq are still Arabic-only, so they are
hidden in English. Since 1.13 «English» in the Arabic Settings opens this page, and since 1.13.1 search engines
may show it (no noindex; it is in sitemap.xml, and the two pages link to each other with hreflang). Its link shows
its own picture in chat apps (og: tags and og-en.jpg, made from tools/brand/og-en.html).
A fact shows in English only when its translation matches the Arabic it was translated from (same text,
same numbers). Otherwise the build lists it and leaves it out, and the topic page says how many questions
are still only in Arabic: an English page never shows a fact the Arabic has since corrected.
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
import fonts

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

# ---------- the facts (stage 2): English rows in the Arabic layout (fingerprint.mark_kb reads it) ----------
ka = src.index('const KB_RAW = [\n')
kb = src.index('\n];', ka) + 3
KB_AR = js_data(src[ka + len('const KB_RAW = '):kb - 1])
n_facts = len(KB_AR)
per_topic = {}
for r in KB_AR:
    if len(r) != 7:
        stop('fact %s has %d fields, not 7: teach build_en.py about it' % (r[0], len(r)))
    per_topic[r[1]] = per_topic.get(r[1], 0) + 1
# the source of each fact: the first SRC line and the Object.assign lines after it, each one object on one line
s1, s2 = src.index('const SRC = {'), src.index('\nconst KB = [')
SRC_AR = {}
for line in src[s1:s2].split('\n'):
    m = re.match(r'^(?:const SRC = |Object\.assign\(SRC,)(\{.*\})\)?;$', line)
    if m:
        SRC_AR.update(js_data(m.group(1)))
    elif not re.match(r'^\s*(/\*.*\*/)?\s*$', line):
        stop('unexpected line in the SRC block: %r' % line[:90])
ARABIC = re.compile('[؀-ۿ]')
NUM = re.compile(r'\d+(?:[.,]\d+)*')
nums = lambda t: {re.sub(r',(?=\d{3}\b)', '', x) for x in NUM.findall(t)}  # without thousands commas
facts_en = {f['id']: f for f in content.get('facts', [])}
names_en, new_names = content.get('sources', {}), set()


def src_en(name, url=''):
    """the English name of a source (content.json "sources"); a new Arabic name shows as the link's host until it is added"""
    if not name or name in names_en or not ARABIC.search(name):
        return names_en.get(name, name)
    new_names.add(name)
    return re.sub(r'^www\.', '', re.sub(r'^https?://([^/]+).*$', r'\1', url)) if url.startswith('http') else ''


rows, left = [], {'not translated yet': [], 'the Arabic changed after translation': [], 'its numbers differ from the Arabic': []}
for k, c, t, kw, a, tag, sname in KB_AR:
    if tag and tag not in AR_TAG:
        stop('fact %s: unknown tag %r (teach AR_TAG in build_en.py)' % (k, tag))
    e = facts_en.get(k)
    if not e:
        left['not translated yet'].append(k)
    elif (e['ar']['t'], e['ar']['a'], e['ar']['tag']) != (t, a, tag):
        left['the Arabic changed after translation'].append(k)
    elif nums(t + ' ' + a) - set(e.get('nums_ok', [])) != nums(e['t'] + ' ' + e['a']) - set(e.get('nums_ok', [])):
        left['its numbers differ from the Arabic'].append(k)
    elif ARABIC.search(e['t'] + e['a']):
        stop('fact %s: Arabic letters in the English of content.json' % k)
    else:  # keywords: the Latin ones from the Arabic keywords (the filter also searches the question and answer)
        # the source shown is SRC's when the fact has one there (as in the KB line of the Arabic site), else the row's own
        name = src_en(SRC_AR[k][1], SRC_AR[k][0]) if k in SRC_AR else src_en(sname)
        rows.append([k, c, e['t'], ' '.join(w for w in kw.split() if not ARABIC.search(w)), e['a'], AR_TAG.get(tag, ''), name])
gone = sorted(set(facts_en) - {r[0] for r in KB_AR}, key=lambda x: int(x[1:]))
EN_KB = 'const KB_RAW = [\n' + ''.join('[%s]%s\n' % (', '.join(q(x) for x in r), ',' if i < len(rows) - 1 else '') for i, r in enumerate(rows)) + '];'
EN_SRC = 'const SRC = {' + ', '.join('%s: [%s, %s]' % (q(k), q(v[0]), q(src_en(v[1], v[0]))) for k, v in SRC_AR.items()) + '};'
src = src[:s1] + EN_SRC + src[s2:]  # SRC comes after KB_RAW, so it goes first
src = src[:ka] + EN_KB + src[kb:]
for why, ids in left.items():
    if ids:
        print('build_en: %d fact(s) left out of English, %s: %s' % (len(ids), why, ' '.join(ids)))
if new_names:
    print('build_en: no English name yet for the source(s) %s; add them to "sources" in content.json' % ', '.join('«%s»' % x for x in sorted(new_names)))
if gone:
    print('build_en: content.json has facts the Arabic no longer has (remove them):', ' '.join(gone))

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
# 2.2.5: the same self-hosted fonts as the Arabic site (tools/fonts.py), from ../fonts/; English text uses the latin files
head = fonts.swap(head, '../fonts/', ['plex-sans-latin.woff2', 'cairo-latin.woff2'])
bid = fp.build_id(src, 'en' + version)
body, marked_kb = fp.mark_kb(body)  # the facts' answers, as in the Arabic site
body, marked = fp.mark_more(body)
marked += marked_kb
SIG = ('<!-- AI Horizon (أفق الذكاء), English edition · https://ufuq-ai.github.io/en/ · © 2026 Khalid Yazid Al-Anazi and Turki Abdulkareem Al-Dughaiman. '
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
# 3.5: the same report as the Arabic site (guard_report.py): a copy on another host sends the counter one event with
# that host's name only, path copy-en-<host>, from both guards.
from guard_report import report
REPORT = report('copy-en-', 'English copy at ')
GUARD = ('<script>/* AI Horizon · ' + bid + ' */(function(){try{' + OK_HOST + REPORT +
         'console.log("%cAI Horizon","font:700 20px sans-serif;color:#7b45ff","\\n© 2026 the AI Horizon team. All rights reserved.\\nThe original site: https://ufuq-ai.github.io/en/\\nCopying the code or content without written permission is not allowed.\\nBuild: ' + bid + '");'
         + BANNER + '}catch(e){}})();</script>')
GUARD2 = (';(function(){function g(){try{' + OK_HOST + REPORT + BANNER +
          'var f=document.querySelector("footer.foot");if(f&&!f.querySelector(".ufq-orig")){var n=document.createElement("p");n.className="ufq-orig";'
          'n.style.cssText="margin:18px auto 0;display:inline-block;background:#ffd796;color:#2a1a00;border-radius:999px;padding:4px 14px;font-weight:700";'
          'n.innerHTML="The original site: "+a;f.appendChild(n);}}catch(e){}}'
          'addEventListener("hashchange",g);setTimeout(g,1500);setInterval(g,20000);})();')
HC = 'addEventListener("hashchange",route);'
body = rep(body, HC, HC + GUARD2)
# 3.5: in a copy on another host, «AI Horizon talks to you» jokes that it isn't home, from four places (tools/guard_home.py)
from guard_home import plant
body = plant(body, 'en')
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
       '<meta name="description" content="AI Horizon: an encyclopedia of astronomy, space and the role of artificial intelligence in them, with eight topics, a glossary and sourced facts. The English edition of a student project.">'
       '<meta name="theme-color" content="#0b0822"><link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="icon" href="../favicon-32.png" sizes="32x32" type="image/png">'
       '<link rel="apple-touch-icon" href="../apple-touch-icon.png"><link rel="canonical" href="https://ufuq-ai.github.io/en/">'
       '<link rel="alternate" hreflang="ar" href="https://ufuq-ai.github.io/"><link rel="alternate" hreflang="en" href="https://ufuq-ai.github.io/en/"><link rel="alternate" hreflang="x-default" href="https://ufuq-ai.github.io/">'
       '<meta property="og:type" content="website"><meta property="og:site_name" content="AI Horizon"><meta property="og:locale" content="en_US"><meta property="og:locale:alternate" content="ar_SA">'
       '<meta property="og:url" content="https://ufuq-ai.github.io/en/"><meta property="og:title" content="AI Horizon · An encyclopedia of astronomy and space">'
       '<meta property="og:description" content="Eight topics, a glossary and facts with their sources, on astronomy, space and the role of artificial intelligence in them. The English edition of a student project.">'
       '<meta property="og:image" content="https://ufuq-ai.github.io/og-en.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
       '<meta property="og:image:alt" content="AI Horizon: an encyclopedia of astronomy, space and artificial intelligence"><meta name="twitter:card" content="summary_large_image">'
       '<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>'
       + head + '</head><body>' + body + GUARD + COPYSRC + GC + '</body></html>')
# 3.18: the games hall and the experiments hall (between /*@hall*/ and /*@/hall*/ in the source) are Arabic-only, so the English
# page leaves their code and styles out (in the Arabic site they are a file of their own, loaded when needed: see build_public.py)
out = re.sub(r'/\*@hall\*/.*?/\*@/hall\*/', '', out, flags=re.S)
for p in sys.argv[1:]:
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(out)
print('built en', len(out), 'marked', marked, 'build', bid, 'stale', len(stale), 'facts in English', len(rows), 'of', n_facts)
