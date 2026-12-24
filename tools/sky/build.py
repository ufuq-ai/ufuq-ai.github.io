"""«سماء أفق» (3.20): يبني sky/index.html. نجمة لكل زيارة سجّلها عدّاد أفق، ونجمة الزائر في جهازه فقط.

لتحديث العدد: غيّر السطر الوحيد في visits.json من لقطة العدّاد نفسها (العدد، وتاريخه، وعدد الدول، وزيارات كل دولة)، ثم ابنِ.
المصدر: page.html (الصفحة)، وdata.js (العدد والنور)، وapp.js (السماء)، وfest.js (الفعاليات والشبّة والرسم)، وgl.js وscene.frag (الرسم).
معلومات زخات الشهب من الموسوعة نفسها (RAIN)، فلا تُكتب هنا معلومة جديدة.
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RAIN = ['K63', 'K276', 'K277', 'K278', 'K279', 'K280']
read = lambda n: open(os.path.join(HERE, n), encoding='utf-8').read()


def visits():
    v = json.loads(read('visits.json'))
    assert sum(p[1] for p in v['places']) <= v['n'], 'sky/visits.json: زيارات الدول أكثر من العدد كله، فحدّثها معًا'
    assert v['located'] <= v['n'], 'sky/visits.json: located أكثر من العدد كله'
    return v


def build(src, out=None, extra=''):
    out = out or os.path.join(ROOT, 'sky')
    os.makedirs(out, exist_ok=True)
    spec = importlib.util.spec_from_file_location('me_build_for_sky', os.path.join(ROOT, 'tools', 'me', 'build.py'))
    me = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(me)
    js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    rain = {}
    for k in RAIN:
        m = re.search(r'^\["%s",.*\],?$' % k, src, re.M)
        assert m, 'sky/build: تغيّر سطر %s' % k
        a = json.loads(m.group(0).rstrip(','))
        rain[k] = [k, a[2], a[4], a[6]]
    facts = [f for f in os.listdir(os.path.join(ROOT, 'me')) if re.fullmatch(r'facts-\w+\.json', f)]
    assert len(facts) == 1, 'sky/build: ابنِ me/ أولًا'
    data = 'const SITE=true,TRY=false;\n' + read('data.js').replace('/*VISITS*/', js(visits())).replace('/*FACTS*/[]', js(me.facts(src)[:len(me.FIRST)]))
    app = read('app.js').replace('/*DATA*/', data).replace('/*FEST*/', read('fest.js').replace('/*RAINF*/{}', js(rain))).replace('/*KEND*/0', str(me.fest_end())).replace('/*GL*/', read('gl.js')).replace('/*FACTS_URL*/', facts[0])
    assert not re.search(r'/\*(DATA|FEST|GL|FACTS|RAINF|VISITS|FACTS_URL)\*/', app) and '</script' not in app + read('scene.frag')
    head = ('<meta name="description" content="سماء أفق: نجمة لكل زيارة سجّلها عدّاد أفق الذكاء، ونجمة لك. المس النجوم، واجمع نورك، واجلس عند شبّة الديرة.">\n'
            '<link rel="canonical" href="https://ufuq-ai.github.io/sky/">\n'
            '<meta property="og:title" content="سماء أفق"><meta property="og:description" content="نجمة لكل زيارة، ومكان ينتظر نجمتك."><meta property="og:image" content="https://ufuq-ai.github.io/sky/og.jpg"><meta property="og:url" content="https://ufuq-ai.github.io/sky/"><meta property="og:type" content="website"><meta property="og:locale" content="ar_SA"><meta name="twitter:card" content="summary_large_image">\n'
            '<link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../apple-touch-icon.png"><link rel="manifest" href="../manifest.webmanifest">\n'
            '<script>try{if((JSON.parse(localStorage.getItem("ufuq-set")||"{}")||{}).red)document.documentElement.className="red-mode"}catch(e){}</script>\n')
    home = re.search(r'<a id="home".*?</a>', open(os.path.join(ROOT, 'tools', 'me', 'page.html'), encoding='utf-8').read(), re.S).group(0)
    page = read('page.html')
    page, n = re.subn(r'<meta name="claude:search"[^>]*>\n', '', page)
    page, m = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis[^>]*>\n', lambda _: head + me.fonts_css() + '\n', page)
    assert n == m == 1, 'sky/build: رأس page.html'
    for a, b in (('<title>سماء أفق</title>', '<title>سماء أفق · أفق الذكاء</title>'), ('--b:"Cairo",Tahoma,sans-serif', '--b:"IBM Plex Sans Arabic",Tahoma,sans-serif'), ('<!--HOME-->', home + '\n'),
                 ('/*FRAG*/', read('scene.frag')), ('/*APP*/', app), ('</body>', '<noscript><p style="padding:90px 20px;text-align:center">هذه الصفحة تحتاج تشغيل جافاسكربت.</p></noscript>\n</body>'), ('</head>', extra + '</head>')):
        assert page.count(a) == 1, 'sky/build: ' + a
        page = page.replace(a, b)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    return visits()['n'], len(page)


if __name__ == '__main__':
    print('sky/', build(open(os.path.join(ROOT, 'tools', 'src', 'ai-horizon.html'), encoding='utf-8').read()))
