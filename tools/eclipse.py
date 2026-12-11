#!/usr/bin/env python3
"""كسوف الشمس الكلي، الاثنين 2 أغسطس 2027: أوقاته في مدن صفحة «كسوف 2027» (#eclipse)، لملفات التقويم في الآيفون.

سفاري في الآيفون لا يقبل ملفات التقويم المصنوعة داخل الصفحة، فيكتب calfiles.py ملفًا لكل مدينة في القائمة:
cal/ecl-<خط العرض>-<خط الطول>.ics بالمئات من الدرجة (جدة: cal/ecl-2149-3919.ics)، وهو الاسم الذي تفتحه الصفحة (ecKey).
يقرأ هذا الملف عناصر بيسل (const EC) والمدن (const ECITY) من الصفحة نفسها، ويحسب بالخطوات نفسها التي في الصفحة
(eAt وeContact وeState وeLocal)، ويكتب نص الحدث بالكلمات نفسها (ecEvent)، فلا تتكرر الأرقام في مكانين.
ومنذ 2.5 فيها مدن الدول العربية برمز دولتها، وتوقيت كل دولة يوم الكسوف في const ECC، فيكتب وقت كل مدينة بتوقيت بلدها.
وtools/tests/flows.js يتأكد أن كل ملف يطابق ما تصنعه الصفحة للمدينة نفسها.
تجربة: python3 tools/eclipse.py   (يطبع نوع الكسوف وأوقاته في كل مدينة بتوقيت بلدها)
"""
import calendar
import datetime as dt
import math
import os
import re
import sys

RD = math.pi / 180
SG_OFF = 3 * 36e5  # توقيت السعودية بالملّي ثانية، كما في الصفحة
UNITS = [(86400, ['يوم', 'يومين', 'أيام', 'يومًا']), (3600, ['ساعة', 'ساعتين', 'ساعات', 'ساعة']),
         (60, ['دقيقة', 'دقيقتين', 'دقائق', 'دقيقة']), (1, ['ثانية', 'ثانيتين', 'ثوانٍ', 'ثانية'])]


def elements(src):
    """عناصر بيسل من const EC في الصفحة، أو None إن لم تكن فيها."""
    m = re.search(r'const EC=\{(.*?)\};', src, re.S)
    if not m:
        return None
    b = m.group(1)
    E = {k: [float(x) for x in re.search(r'\b' + k + r':\[([^\]]*)\]', b).group(1).split(',')]
         for k in ('x', 'y', 'd', 'm', 'l1', 'l2')}
    for k in ('t0', 'dT', 'f1', 'f2'):
        E[k] = float(re.search(r'\b' + k + r':(-?[\d.]+)', b).group(1))
    y, mo, d = (int(v) for v in re.search(r'\bday:Date\.UTC\((\d+),(\d+),(\d+)\)', b).groups())
    E['day'] = calendar.timegm((y, mo + 1, d, 0, 0, 0)) * 1000.0  # مثل Date.UTC: الشهر يبدأ من صفر
    return E


def cities(src):
    """[(الاسم، خط العرض، خط الطول، رمز الدولة)] من const ECITY في الصفحة. المدن السعودية بلا رمز فيها، ورمزها هنا sa."""
    m = re.search(r'const ECITY=\[(.*?)\];', src, re.S)
    return [(n, float(a), float(b), cc or 'sa')
            for n, a, b, cc in re.findall(r'\["([^"]+)",(-?[\d.]+),(-?[\d.]+)(?:,"([a-z]{2})")?\]', m.group(1))] if m else []


def countries(src):
    """{رمز الدولة: (اسمها، فرق توقيتها عن التوقيت العالمي يوم الكسوف بالدقائق)} من const ECC في الصفحة (2.5)."""
    m = re.search(r'const ECC=\{(.*?)\};', src, re.S)
    return {k: (n, int(o)) for k, n, o in re.findall(r'([a-z]{2}):\["([^"]+)",(-?\d+)\]', m.group(1))} if m else {'sa': ('السعودية', 180)}


def _round(x):  # Math.round في الصفحة
    return int(math.floor(x + 0.5))


def key(lat, lon):
    """اسم ملف التقويم للمدينة دون .ics، مثل ecKey في الصفحة."""
    return 'ecl-%d-%d' % (_round(lat * 100), _round(lon * 100))


def _pv(a, t):
    s = 0.0
    for c in reversed(a):
        s = s * t + c
    return s


def _pd(a, t):
    s = 0.0
    for i in range(len(a) - 1, 0, -1):
        s = s * t + i * a[i]
    return s


def _obs(lat, lon):
    f = lat * RD
    U = math.atan(0.99664719 * math.tan(f))
    return {'f': f, 'lon': lon, 'ps': 0.99664719 * math.sin(U), 'pc': math.cos(U)}


def _at(E, o, t):
    x, y = _pv(E['x'], t), _pv(E['y'], t)
    d, dd = _pv(E['d'], t) * RD, _pd(E['d'], t) * RD
    H = (_pv(E['m'], t) + o['lon'] - 0.00417807 * E['dT']) * RD
    dm = _pd(E['m'], t) * RD
    sd, cd, sH, cH = math.sin(d), math.cos(d), math.sin(H), math.cos(H)
    xi = o['pc'] * sH
    eta = o['ps'] * cd - o['pc'] * cH * sd
    zeta = o['ps'] * sd + o['pc'] * cH * cd
    a = _pd(E['x'], t) - dm * o['pc'] * cH
    b = _pd(E['y'], t) - (dm * xi * sd - zeta * dd)
    return {'u': x - xi, 'v': y - eta, 'a': a, 'b': b, 'n2': a * a + b * b,
            'L1': _pv(E['l1'], t) - zeta * E['f1'], 'L2': _pv(E['l2'], t) - zeta * E['f2'], 'sd': sd, 'cd': cd, 'cH': cH}


def _contact(E, o, t, k, s):
    for _ in range(50):
        e = _at(E, o, t)
        L, n = abs(e[k]), math.sqrt(e['n2'])
        q = (e['a'] * e['v'] - e['u'] * e['b']) / (n * L)
        if q * q > 1:
            return float('nan')
        dt_ = -(e['u'] * e['a'] + e['v'] * e['b']) / e['n2'] + s * math.sqrt(1 - q * q) * L / n
        t += dt_
        if abs(dt_) < 1e-7:
            break
    return t


def _alt(o, e):
    return math.asin(e['sd'] * math.sin(o['f']) + e['cd'] * math.cos(o['f']) * e['cH']) / RD


def _acos(x):
    return math.acos(max(-1.0, min(1.0, x)))


def _state(E, o, t):
    e = _at(E, o, t)
    m, L1, L2 = math.hypot(e['u'], e['v']), e['L1'], e['L2']
    mag, k = (L1 - m) / (L1 + L2), (L1 - L2) / (L1 + L2)
    if mag <= 0:
        ob = 0.0
    elif m <= abs(L2):
        ob = 1.0 if L2 < 0 else k * k
    else:
        c = _acos((L1 * L1 + L2 * L2 - 2 * m * m) / (L1 * L1 - L2 * L2))
        b = _acos((L1 * L2 + m * m) / m / (L1 + L2))
        ob = ((k * k * (math.pi - b - c) + b) - k * math.sin(c)) / math.pi
    return {'mag': mag, 'obsc': min(1.0, max(0.0, ob)), 'tot': L2 < 0 and m < -L2, 'alt': _alt(o, e), 'L1': L1, 'L2': L2}


def local(E, lat, lon):
    """ظروف الكسوف في موقع: type 0 لا كسوف، 1 جزئي، 3 كلي؛ وt1..t4 والذروة tMax بالساعات من t0."""
    o, t = _obs(lat, lon), 0.0
    for _ in range(50):
        e = _at(E, o, t)
        dt_ = -(e['u'] * e['a'] + e['v'] * e['b']) / e['n2']
        t += dt_
        if abs(dt_) < 1e-7:
            break
    mx = _state(E, o, t)
    n = math.sqrt(_at(E, o, t)['n2'])
    r = {'tMax': t, 'max': mx, 'type': 0 if mx['mag'] <= 0 else 3 if mx['tot'] else 1}
    if r['type']:
        r['t1'] = _contact(E, o, t - mx['L1'] / n, 'L1', -1)
        r['t4'] = _contact(E, o, t + mx['L1'] / n, 'L1', 1)
        if r['type'] == 3:
            w = -mx['L2'] / n
            r['t2'] = _contact(E, o, t - w, 'L2', -1)
            r['t3'] = _contact(E, o, t + w, 'L2', 1)
        r['alt1'] = _alt(o, _at(E, o, r['t1']))
        r['alt4'] = _alt(o, _at(E, o, r['t4']))
    return r


def ms(E, t):
    """اللحظة بالملّي ثانية منذ 1970 (بالتوقيت العالمي)، مثل eMs في الصفحة."""
    return E['day'] + (E['t0'] + t - E['dT'] / 3600) * 36e5


def clock(x, off=180):
    """الساعة مثل ecAt في الصفحة: «1:22 م» (بلا ثوانٍ منذ 2.3.2، تُسقط ولا تقرّب)، بتوقيت فرقه عن التوقيت العالمي off دقيقة.
    180 توقيت السعودية (ecClock). والحساب بالخطوات نفسها التي في الصفحة، فلا يختلف الكسر في آخر الملّي ثانية."""
    s = math.trunc((x + (off - 180) * 6e4) + SG_OFF) // 1000 % 86400
    h = s // 3600
    return '%d:%02d %s' % (h % 12 or 12, s // 60 % 60, 'م' if h >= 12 else 'ص')


def _ar_n(n, w):
    if n == 1:
        return w[0]
    if n == 2:
        return w[1]
    return '{:,}'.format(n) + ' ' + (w[2] if 3 <= n % 100 <= 10 else w[3])


def dur(sec):
    """المدة بالكلمات مثل sgDur في الصفحة: «5 دقائق و59 ثانية»، «ساعتين و31 دقيقة»."""
    r, i = math.floor(sec + 1e-6), 0
    while i < 3 and r < UNITS[i][0]:
        i += 1
    a = math.floor(r / UNITS[i][0] + 1e-9)
    out = [_ar_n(a, UNITS[i][1])]
    if i < 3:
        b = math.floor((r - a * UNITS[i][0]) / UNITS[i + 1][0] + 1e-9)
        if b > 0:
            out.append(_ar_n(b, UNITS[i + 1][1]))
    return ' و'.join(out)


def _num(v):  # الرقم كما يكتبه String() في الصفحة: 89 لا 89.0
    s = repr(v)
    return s[:-2] if s.endswith('.0') else s


def event(E, name, lat, lon, cc='sa', C=None):
    """حدث التقويم للمدينة بتوقيت بلدها، بالكلمات نفسها التي في ecEvent بالصفحة، أو None إن لم يُرَ الكسوف منها.
    C قاموس الدول من countries()."""
    cn, off = (C or {'sa': ('السعودية', 180)})[cc]
    r = local(E, lat, lon)
    if not r['type'] or max(r['max']['alt'], r['alt1'], r['alt4']) <= 0:
        return None
    L, inS = (lambda t: clock(ms(E, t), off)), 'في ' + name
    if r['type'] == 3:
        note = 'كسوف كلي %s لمدة %s، من %s إلى %s.' % (inS, dur(_round((r['t3'] - r['t2']) * 3600)), L(r['t2']), L(r['t3']))
    else:
        note = 'كسوف جزئي %s: يختفي %s%% من الشمس في الذروة %s.' % (inS, _num(math.floor(r['max']['obsc'] * 1000) / 10), L(r['tMax']))
    note += ' يبدأ %s وينتهي %s بتوقيت %s. لا تنظر إلى الشمس إلا بنظارة كسوف معتمدة.' % (L(r['t1']), L(r['t4']), cn)
    start = dt.datetime.fromtimestamp(math.trunc(ms(E, r['t1'])) / 1000, dt.timezone.utc)
    return {'t': 'كسوف الشمس ' + inS, 'note': note, 'start': start,
            'end': start + dt.timedelta(minutes=math.ceil((r['t4'] - r['t1']) * 60)), 'hash': '#eclipse', 'key': key(lat, lon)}


def events(src):
    """أحداث التقويم لكل مدن الصفحة. يرفض قائمة فيها مدينتان لهما الاسم نفسه للملف."""
    E = elements(src)
    if not E:
        return []
    C = countries(src)
    out = [e for e in (event(E, *c, C=C) for c in cities(src)) if e]
    keys = [e['key'] for e in out]
    assert len(keys) == len(set(keys)), 'مدينتان لهما ملف التقويم نفسه في ECITY'
    return out


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    src = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'src', 'ai-horizon.html'), encoding='utf-8').read()
    E, CC = elements(src), countries(src)
    for n, lat, lon, cc in cities(src):
        r = local(E, lat, lon)
        C = lambda t: clock(ms(E, t), CC[cc][1])
        n = '%s، %s' % (n, CC[cc][0])
        if r['type'] == 3:
            print('%-34s كلي  %s  من %s إلى %s  (%s - %s)' % (n, dur(_round((r['t3'] - r['t2']) * 3600)), C(r['t2']), C(r['t3']), C(r['t1']), C(r['t4'])))
        elif r['type']:
            print('%-34s جزئي %s%%  الذروة %s  (%s - %s)' % (n, _num(math.floor(r['max']['obsc'] * 1000) / 10), C(r['tMax']), C(r['t1']), C(r['t4'])))
        else:
            print('%-34s لا كسوف' % n)
