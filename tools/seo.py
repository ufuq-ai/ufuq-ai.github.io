"""3.18 «أفق في نتائج البحث»: صفحة ثابتة لكل موضوع من مواضيع الموسوعة الثمانية، وصفحة للقاموس.

    python3 tools/seo.py            (يشغّله build_public.py مع كل بناء)

لماذا: الموقع صفحة واحدة يتنقل بالعلامة # (#topic-galaxies، #k-K13)، ومحركات البحث تتجاهل ما بعد #، فكل الموسوعة
عندها رابط واحد. هذه الصفحات لها روابط حقيقية (topic/galaxies/ وglossary/) فيها نص كل سؤال وجوابه ومصدره، بعنوان
ووصف خاصين بالموضوع، فيجدها من يبحث عن سؤاله في Google. وكل سؤال فيها له رابط يفتحه في الموقع نفسه (#k-...).
تُبنى من المصدر نفسه (SECTIONS وKB_RAW وSRC وTERMS)، فلا تتأخر عن الموقع، ولا تُكتب يدويًا. خفيفة بلا كود،
بخطوط الموقع وألوانه (فاتح أو غامق حسب الجهاز). وتدخل في sitemap.xml (build_public.py)، وتدلّ عليها روابط
<noscript> في الصفحة الرئيسية لمن لا يشغّل الكود.
"""
import os
import re
import json
import html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = 'https://ufuq-ai.github.io/'

_t = open(os.path.join(HERE, 'build_en.py'), encoding='utf-8').read()
exec(_t[_t.index('TOK = re.compile'):_t.index('q = lambda x')])  # js_data وgrab: قارئ بيانات المصدر نفسه في build_en.py


def data(src):
    SECTIONS = grab(src, 'const SECTIONS = [', '\n];')[2]
    TERMS = grab(src, 'const TERMS = [', '\n];')[2]
    ka = src.index('const KB_RAW = [\n')
    kb = src.index('\n];', ka) + 3
    KB = js_data(src[ka + len('const KB_RAW = '):kb - 1])
    s1, s2 = src.index('const SRC = {'), src.index('\nconst KB = [')
    SRC = {}
    for line in src[s1:s2].split('\n'):
        m = re.match(r'^(?:const SRC = |Object\.assign\(SRC,)(\{.*\})\)?;$', line)
        if m:
            SRC.update(js_data(m.group(1)))
    return SECTIONS, TERMS, KB, SRC


e = lambda t: html.escape(str(t), quote=True)


def first_sentence(t, n=150):
    t = re.sub(r'\s+', ' ', t).strip()
    if len(t) <= n:
        return t
    cut = t[:n]
    k = max(cut.rfind('،'), cut.rfind('.'), cut.rfind(' '))
    return cut[:k].rstrip('،. ') + '…'


TAG = {'تقدير': 'تقدير', 'استنتاج': 'استنتاج', 'سؤال مفتوح': 'سؤال مفتوح'}

CSS = '''
:root{color-scheme:light dark;--bg:#f7f6fb;--surface:#fff;--fg:#1c1930;--muted:#5f5979;--line:#e3dfef;--accent:#5a37c9;--accent-soft:#ede7ff;--gold:#9a6400;
 --f-d:"Cairo","IBM Plex Sans Arabic",system-ui,sans-serif;--f-b:"IBM Plex Sans Arabic","Cairo",system-ui,sans-serif}
@media (prefers-color-scheme:dark){:root{--bg:#0f0d1c;--surface:#17142a;--fg:#ebe7f7;--muted:#a7a0c0;--line:#2c2846;--accent:#b49cff;--accent-soft:#251e45;--gold:#ffcd7a}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.0625rem/1.95 var(--f-b);padding:env(safe-area-inset-top,0) 0 env(safe-area-inset-bottom,0)}
a{color:var(--accent);text-underline-offset:3px}
.wrap{max-width:780px;margin:0 auto;padding:0 20px}
.sky{position:relative;overflow:hidden;background:#0b0918;color:#efebfa;padding:18px 0 64px}
.sky svg.bg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.sky .wrap{position:relative}
.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:34px}
.brand{display:flex;align-items:center;gap:9px;color:#fff;text-decoration:none;font:800 1.15rem/1 var(--f-d)}
.brand svg{width:30px;height:30px}
.open{display:inline-flex;align-items:center;gap:6px;color:#160f2e;background:#c4abff;text-decoration:none;font:700 .92rem/1 var(--f-d);padding:11px 16px;border-radius:999px;white-space:nowrap}
.open:hover{background:#d8c8ff}
.crumbs{font-size:.85rem;color:#aca4ca;margin:0 0 6px}.crumbs a{color:#cbbcff}
.kick{display:inline-block;font:700 .8rem/1 var(--f-d);color:#ffcd7a;letter-spacing:.02em;margin-bottom:10px}
h1{font:800 clamp(2rem,7vw,2.9rem)/1.25 var(--f-d);margin:0 0 14px;color:#fff}
.lede p{margin:0 0 10px;color:#dcd5f3;max-width:62ch}
.stats{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;padding:0;margin:-38px 0 8px;position:relative}
.stats li{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px 16px;box-shadow:0 6px 24px rgba(20,10,60,.08)}
.stats b{display:block;font:800 1.15rem/1.4 var(--f-d);color:var(--accent)}.stats span{font-size:.88rem;color:var(--muted);line-height:1.6}
h2{font:800 1.45rem/1.4 var(--f-d);margin:38px 0 6px}.sub{color:var(--muted);margin:0 0 18px;font-size:.95rem}
.q{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:18px 20px 14px;margin:0 0 12px;scroll-margin-top:16px}
.q h3{font:700 1.13rem/1.6 var(--f-d);margin:0 0 6px}
.q p{margin:0 0 10px}
.meta{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;font-size:.86rem;color:var(--muted);border-top:1px dashed var(--line);padding-top:9px}
.meta a{font-weight:600}
.tag{display:inline-block;font:700 .74rem/1 var(--f-d);color:var(--gold);border:1px solid currentColor;border-radius:999px;padding:5px 9px;margin-inline-start:6px;vertical-align:3px}
dl.terms{display:grid;gap:10px;margin:0}
.terms div{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px 18px}
.terms dt{font:700 1.05rem/1.6 var(--f-d)}.terms dt small{font:500 .82rem/1 var(--f-b);color:var(--muted);margin-right:8px;direction:ltr;unicode-bidi:isolate}
.terms dd{margin:4px 0 0}
.topics{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0}
.topics a{display:inline-block;text-decoration:none;background:var(--accent-soft);color:var(--fg);border:1px solid var(--line);border-radius:999px;padding:8px 14px;font:600 .92rem/1.2 var(--f-d)}
.topics a[aria-current]{background:var(--accent);color:var(--surface);border-color:var(--accent)}
.cta{margin:36px 0 0;background:var(--accent-soft);border:1px solid var(--line);border-radius:20px;padding:20px 22px}
.cta h2{margin:0 0 4px;font-size:1.2rem}.cta p{margin:0 0 12px;color:var(--muted)}
.cta a.btn{display:inline-block;background:var(--accent);color:var(--surface);text-decoration:none;font:700 .95rem/1 var(--f-d);padding:12px 18px;border-radius:999px}
footer{margin:40px 0 0;padding:22px 0 34px;border-top:1px solid var(--line);color:var(--muted);font-size:.85rem}
@media (max-width:480px){.q{padding:16px 16px 12px}}
'''

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#8b5cff"/><stop offset="1" stop-color="#ffcd7a"/></linearGradient></defs>'
        '<circle cx="16" cy="20" r="7" fill="#ffcd7a"/><rect x="0" y="20" width="32" height="12" fill="#0b0918"/>'
        '<path d="M2 20.5Q16 13 30 20.5" stroke="url(#lg)" stroke-width="2.4" fill="none" stroke-linecap="round"/></svg>')


def sky_svg(seed):
    """سماء ثابتة: نجوم من مولّد بسيط ببذرة الموضوع، وأفق منحنٍ متوهج في أسفلها مثل شعار أفق."""
    x = seed or 1
    stars = []
    for _ in range(70):
        x = (x * 1103515245 + 12345) % 2147483648
        a = x / 2147483648
        x = (x * 1103515245 + 12345) % 2147483648
        b = x / 2147483648
        x = (x * 1103515245 + 12345) % 2147483648
        r = .4 + (x / 2147483648) * 1.1
        stars.append('<circle cx="%.1f" cy="%.1f" r="%.2f"/>' % (a * 800, b * 300, r))
    return ('<svg class="bg" viewBox="0 0 800 340" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>'
            '<radialGradient id="gl" cx=".5" cy="1.05" r=".75"><stop offset="0" stop-color="#8b5cff" stop-opacity=".55"/>'
            '<stop offset=".55" stop-color="#3b1f8f" stop-opacity=".25"/><stop offset="1" stop-color="#0b0918" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="hz" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8b5cff" stop-opacity="0"/>'
            '<stop offset=".5" stop-color="#ffcd7a"/><stop offset="1" stop-color="#8b5cff" stop-opacity="0"/></linearGradient></defs>'
            '<rect width="800" height="340" fill="url(#gl)"/><g fill="#fff" opacity=".75">' + ''.join(stars) + '</g>'
            '<path d="M-40 345Q400 262 840 345" stroke="url(#hz)" stroke-width="2.2" fill="none"/></svg>')


def page(path, title, desc, crumbs, kicker, h1, lede_html, inner, open_href, open_label, topics, current, n_facts):
    depth = path.count('/')
    up = '../' * depth
    url = SITE + path
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + h} for i, (n, h) in enumerate(crumbs)]},
        {'@type': 'WebPage', 'name': title, 'url': url, 'inLanguage': 'ar', 'description': desc,
         'isPartOf': {'@type': 'WebSite', 'name': 'أفق الذكاء', 'url': SITE}}]}
    nav = ''.join('<li><a href="%stopic/%s/"%s>%s</a></li>' % (up, t['id'], ' aria-current="page"' if t['id'] == current else '', e(t['name'])) for t in topics)
    nav += '<li><a href="%sglossary/"%s>القاموس</a></li>' % (up, ' aria-current="page"' if current == 'glossary' else '')
    crumb_html = ' › '.join('<a href="%s">%s</a>' % (up + h, e(n)) for n, h in crumbs[:-1])
    return ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            '<title>%s</title><meta name="description" content="%s">'
            '<link rel="canonical" href="%s"><meta name="theme-color" content="#0b0918">'
            '<link rel="icon" href="%sfavicon.svg" type="image/svg+xml"><link rel="icon" href="%sfavicon-32.png" sizes="32x32" type="image/png">'
            '<link rel="apple-touch-icon" href="%sapple-touch-icon.png">'
            '<meta name="author" content="خالد يزيد العنزي، تركي عبدالكريم الدغيمان"><meta name="copyright" content="© 2026 خالد يزيد العنزي وتركي عبدالكريم الدغيمان. جميع الحقوق محفوظة.">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="أفق الذكاء"><meta property="og:locale" content="ar_SA">'
            '<meta property="og:url" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
            '<meta property="og:image" content="%sog.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            '<meta name="twitter:card" content="summary_large_image">'
            '<link rel="preload" href="%sfonts/cairo-arabic.woff2" as="font" type="font/woff2" crossorigin>'
            '<link rel="preload" href="%sfonts/plex-arabic-400-arabic.woff2" as="font" type="font/woff2" crossorigin>'
            '<link rel="stylesheet" href="%sfonts/fonts.css"><style>%s</style>'
            '<script type="application/ld+json">%s</script></head><body>'
            '<header class="sky">%s<div class="wrap"><div class="bar"><a class="brand" href="%s">%sأفق الذكاء</a>'
            '<a class="open" href="%s"><span class="l">%s</span> ←</a></div>'
            '<p class="crumbs">%s</p><span class="kick">%s</span><h1>%s</h1><div class="lede">%s</div></div></header>'
            '<main class="wrap">%s'
            '<section class="cta"><h2>الموسوعة كاملة في أفق</h2><p>ابحث في %d معلومة موثقة، واسأل «اسأل أفق» بلهجتك، وجرّب الألعاب والتجارب والمختبر.</p>'
            '<a class="btn" href="%s">افتح أفق الذكاء</a></section>'
            '<h2>مواضيع الموسوعة</h2><ul class="topics">%s</ul></main>'
            '<footer class="wrap">© 2026 خالد يزيد العنزي وتركي عبدالكريم الدغيمان · «أفق الذكاء» موسوعة عربية للفلك والفضاء، وكل معلومة فيها بمصدرها.</footer>'
            '</body></html>\n') % (
        e(title), e(desc), url, up, up, up, url, e(title), e(desc), SITE, up, up, up, CSS.strip(),
        json.dumps(ld, ensure_ascii=False).replace('</', '<\\/'), sky_svg(sum(map(ord, path))), up, LOGO, up + open_href, e(open_label),
        crumb_html, e(kicker), e(h1), lede_html, inner, n_facts, up, nav)


def build(src, root=ROOT):
    SECTIONS, TERMS, KB, SRC = data(src)
    n_facts = len(KB)
    pages = []
    for t in SECTIONS:
        facts = [r for r in KB if r[1] == t['id']]
        first = re.search(r'"%s":(\[[^\]]*\])' % t['id'], re.search(r'const TOPIC_FIRST=(\{.*?\});', src).group(1))  # 4.0.3: ترتيب صفحة الموضوع في أفق نفسه
        first = json.loads(first.group(1)) if first else []
        facts.sort(key=lambda r: first.index(r[0]) if r[0] in first else len(first))
        terms = [x for x in TERMS if x[3] == t['id']]
        stats = ''.join('<li><b>%s</b><span>%s</span></li>' % (e(f['v']), e(f['l'])) for f in t.get('facts', []))
        qs = []
        for r in facts:
            fid, _, q, _, a, tag, sname = r
            u, name = SRC.get(fid, ['', sname])
            src_html = ('المصدر: <a href="%s" rel="noopener">%s</a>' % (e(u), e(name or sname))) if u else 'المصدر: ' + e(name or sname)
            qs.append('<article class="q" id="%s"><h3>%s%s</h3><p>%s</p><p class="meta"><span>%s</span><a href="../../#k-%s">افتحها في أفق</a></p></article>' % (
                fid, e(q), ('<span class="tag">%s</span>' % e(TAG.get(tag, tag))) if tag else '', e(a), src_html, fid))
        inner = (('<ul class="stats">%s</ul>' % stats) if stats else '') + \
            '<h2>أسئلة وأجوبة عن %s</h2><p class="sub">%d سؤالًا، لكل جواب مصدره.</p>%s' % (e(t['name']), len(facts), ''.join(qs))
        if terms:
            inner += '<h2>مصطلحات %s</h2><dl class="terms">%s</dl>' % (e(t['name']), ''.join(
                '<div><dt>%s<small>%s</small></dt><dd>%s</dd></div>' % (e(x[0]), e(x[1]), e(x[2])) for x in terms))
        path = 'topic/%s/' % t['id']
        title = '%s: أسئلة وأجوبة موثقة · أفق الذكاء' % t['name']
        desc = first_sentence('%s في %d سؤالًا وجوابًا بمصادرها: %s' % (t['name'], len(facts), t['body'][0]), 158)
        lede = ''.join('<p>%s</p>' % e(p) for p in t['body'])
        pages.append((path, page(path, title, desc, [('أفق الذكاء', ''), (t['name'], path)], 'موضوع من موسوعة أفق الذكاء',
                                 t['name'], lede, inner, '#topic-' + t['id'], 'افتح في أفق', SECTIONS, t['id'], n_facts)))
    # القاموس
    by = {}
    for x in TERMS:
        by.setdefault(x[3], []).append(x)
    inner = ''
    for t in SECTIONS:
        if by.get(t['id']):
            inner += '<h2>%s</h2><dl class="terms">%s</dl>' % (e(t['name']), ''.join(
                '<div><dt>%s<small>%s</small></dt><dd>%s</dd></div>' % (e(x[0]), e(x[1]), e(x[2])) for x in by[t['id']]))
    path = 'glossary/'
    pages.append((path, page(path, 'قاموس مصطلحات الفلك والفضاء (%d مصطلحًا) · أفق الذكاء' % len(TERMS),
                             first_sentence('قاموس عربي لمصطلحات الفلك والفضاء والذكاء الاصطناعي: %d مصطلحًا، لكل مصطلح اسمه الإنجليزي وشرح قصير، من الوحدة الفلكية إلى أفق الحدث.' % len(TERMS), 158),
                             [('أفق الذكاء', ''), ('القاموس', path)], 'من موسوعة أفق الذكاء', 'قاموس مصطلحات الفلك والفضاء',
                             '<p>%d مصطلحًا من مواضيع الموسوعة الثمانية، لكل مصطلح اسمه بالإنجليزية وشرح قصير بالعربية.</p>' % len(TERMS),
                             inner, '#glossary', 'افتح في أفق', SECTIONS, 'glossary', n_facts)))
    for path, body in pages:
        d = os.path.join(root, path)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(body)
    return [p for p, _ in pages], SECTIONS, n_facts


if __name__ == '__main__':
    src = open(os.path.join(HERE, 'src', 'ai-horizon.html'), encoding='utf-8').read()
    paths, _, n = build(src)
    print('seo pages', len(paths), paths)
