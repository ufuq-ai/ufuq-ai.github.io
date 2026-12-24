"""«وجهك في أفق» (3.19): يبني me/index.html وملف المعلومات me/facts-<بصمة>.json.

المصدر في هذا المجلد: page.html (الصفحة والتنسيق)، وapp.js (الشخصية والكوكب)، وscene.frag (الرسم).
يستدعيه tools/build_public.py مع كل بناء، ويعمل وحده أيضًا: python3 tools/me/build.py
المعلومات من الموسوعة نفسها، فلا تُكتب هنا معلومة جديدة: نختار الأجوبة القصيرة التي تُقرأ في نظرة.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
FIRST = ['K100', 'K20', 'K117', 'K36', 'K86', 'K70', 'K50', 'K110']  # أول ما يقرؤه الزائر على كوكبه


def facts(src):
    out = {}
    for line in re.findall(r'^\["K\d+",.*\],?$', src, re.M):
        try:
            a = json.loads(line.rstrip(','))
        except ValueError:
            continue
        if len(a) > 6 and isinstance(a[4], str) and len(a[2]) <= 62 and 80 <= len(a[4]) <= 235 and a[6]:
            out[a[0]] = [a[0], a[2], a[4], a[6]]
    missing = [k for k in FIRST if k not in out]
    assert not missing, 'me/build: %s لم تعد قصيرة أو تغيّر شكل سطرها، فعدّل FIRST' % missing
    rest = [k for k in out if k not in FIRST]
    rest.sort(key=lambda k: hashlib.sha1(k.encode()).hexdigest())  # ترتيب ثابت يخلط المواضيع
    return [out[k] for k in FIRST + rest]


def fonts_css():
    import fonts
    want = {('Cairo', 700), ('Cairo', 800), ('IBM Plex Sans Arabic', 400), ('IBM Plex Sans Arabic', 600)}
    css = '\n'.join(b for f, w, b in fonts.rules() if (f, w) in want)
    css = re.sub(r'url\((?:\.\./fonts/|fonts/|\./)?([\w-]+\.woff2)\)', r'url(../fonts/\1)', css)
    assert css.count('../fonts/') >= 4, 'me/build: تغيّر شكل fonts/fonts.css'
    return ('<link rel="preload" href="../fonts/cairo-arabic.woff2" as="font" type="font/woff2" crossorigin>\n<style>' + css + '</style>')


def fest_end():
    """3.21: نهاية أيام «ليلة الألف» بالمللي ثانية، من tools/fest/when.json"""
    import datetime
    return int(datetime.datetime.fromisoformat(json.load(open(os.path.join(HERE, '..', 'fest', 'when.json')))['end']).timestamp() * 1000)


def build(src, out=None, extra=''):
    out = out or os.path.join(ROOT, 'me')
    os.makedirs(out, exist_ok=True)
    fs = facts(src)
    data = json.dumps(fs, ensure_ascii=False, separators=(',', ':'))
    name = 'facts-%s.json' % hashlib.sha1(data.encode()).hexdigest()[:10]
    for f in os.listdir(out):
        if re.fullmatch(r'facts-\w+\.json', f) and f != name:
            os.remove(os.path.join(out, f))
    open(os.path.join(out, name), 'w', encoding='utf-8').write(data)
    read = lambda n: open(os.path.join(HERE, n), encoding='utf-8').read()
    app = read('app.js').replace('/*FACTS*/[]', json.dumps(fs[:len(FIRST)], ensure_ascii=False, separators=(',', ':'))).replace('/*FACTS_URL*/', name).replace('/*KEND*/0', str(fest_end())).replace('/*KN*/', '{:,}'.format(json.load(open(os.path.join(HERE, '..', 'sky', 'visits.json'), encoding='utf-8'))['n']))
    frag = read('scene.frag')
    page = read('page.html')
    for k in ('/*FONTS*/', '/*FRAG*/', '/*APP*/'):
        assert page.count(k) == 1, 'me/build: ' + k
    assert '</script' not in app and '</script' not in frag
    page = page.replace('/*FONTS*/', fonts_css()).replace('/*FRAG*/', frag).replace('/*APP*/', app).replace('</head>', extra + '</head>', 1)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    return len(fs), len(page)


if __name__ == '__main__':
    print('me/', build(open(os.path.join(ROOT, 'tools', 'src', 'ai-horizon.html'), encoding='utf-8').read()))
