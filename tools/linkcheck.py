#!/usr/bin/env python3
"""روابط مصادر الموسوعة المطلوب فحصها هذا الأسبوع، بالتناوب 20 رابطًا كل أسبوع.

python3 tools/linkcheck.py            دفعة هذا الأسبوع
python3 tools/linkcheck.py --batch 3  دفعة محددة (تبدأ من 1)
python3 tools/linkcheck.py --all      كل الروابط

يقرأ خريطة SRC من tools/src/ai-horizon.html كما تقرؤها الصفحة: آخر Object.assign يغلب ما قبله،
ومصادر «اليوم في تاريخ الفضاء» من HSRC (تظهر بأرقام مثل HSRC:n)، ومصادر «إشارة أفق» من SGSRC (مثل SGSRC:hz)،
ومصادر صفحة «كسوف 2027» من ECSRC (مثل ECSRC:be)، ومصادر صفحة «اصنع ذكاءك بنفسك» من MYSRC (مثل MYSRC:bg)، ومصادر صفحة «حياة نجم» من SLSRC (مثل SLSRC:st)، ومصادر «قاعة التجارب» من XPSRC (مثل XPSRC:moon).
الروابط المشتركة بين أكثر من معلومة تظهر مرة واحدة مع كل أرقامها.
"""
import datetime
import json
import math
import os
import re
import sys

SIZE = 20
EPOCH = datetime.date(2026, 11, 24)  # أول فحص

here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(here, 'src', 'ai-horizon.html'), encoding='utf-8').read()

src = {}
for i, u, n in re.findall(r'"(K\d+)":\s*\["(https?://[^"]+)",\s*"([^"]*)"\]', s):
    src[i] = (u, n)  # later blocks override earlier ones, like Object.assign

# «اليوم في تاريخ الفضاء» sources: const HSRC={"n":["url","name"],...}
h = re.search(r'const HSRC=\{(.*?)\};', s)
if h:
    for key, u, nm in re.findall(r'"([a-z]+)":\s*\["(https?://[^"]+)",\s*"([^"]*)"\]', h.group(1)):
        src['HSRC:' + key] = (u, nm)

# «إشارة أفق» (2.0) sources: const SGSRC={"hz":["url","name"],...}
g = re.search(r'const SGSRC=\{(.*?)\};', s, re.S)
if g:
    for key, u, nm in re.findall(r'"([a-z]+)":\s*\["(https?://[^"]+)",\s*"([^"]*)"\]', g.group(1)):
        src['SGSRC:' + key] = (u, nm)

# «كسوف 2027» (2.3) sources: const ECSRC={"be":["url","name"],...}
e = re.search(r'const ECSRC=\{(.*?)\};', s, re.S)
if e:
    for key, u, nm in re.findall(r'"([a-z]+)":\s*\["(https?://[^"]+)",\s*"([^"]*)"\]', e.group(1)):
        src['ECSRC:' + key] = (u, nm)

# «اصنع ذكاءك بنفسك» (2.6) sources: const MYSRC={"bg":["url","name"],...}
y = re.search(r'const MYSRC=\{(.*?)\};', s, re.S)
if y:
    for key, u, nm in re.findall(r'"([a-z0-9]+)":\s*\["(https?://[^"]+)",\s*"([^"]*)"\]', y.group(1)):
        src['MYSRC:' + key] = (u, nm)

# «حياة نجم» (3.8) sources: const SLSRC={"st":["url","name"],...}
z = re.search(r'const SLSRC=\{(.*?)\};', s, re.S)
if z:
    for key, u, nm in re.findall(r'"([a-z0-9]+)":\s*\["(https?://[^"]+)",\s*"([^"]*)"\]', z.group(1)):
        src['SLSRC:' + key] = (u, nm)

# «قاعة التجارب» (3.13) sources: const XPSRC={nasaEl:["url","name"],...}
xq = re.search(r'const XPSRC=\{(.*?)\};', s, re.S)
if xq:
    for key, u, nm in re.findall(r'([A-Za-z0-9]+):\["(https?://[^"]+)",\s*"([^"]*)"\]', xq.group(1)):
        src['XPSRC:' + key] = (u, nm)

questions = {}
for m in re.finditer(r'\[\s*"(K\d+)"\s*,\s*"([a-z_]+)"\s*,\s*"((?:[^"\\]|\\.)*)"', s):
    questions.setdefault(m.group(1), m.group(3))

by_url = {}
for i, (u, n) in src.items():
    by_url.setdefault(u, {'url': u, 'name': n, 'ids': []})['ids'].append(i)
num = lambda i: int(i[1:]) if i.startswith('K') else 100000
items = sorted(by_url.values(), key=lambda x: min(num(i) for i in x['ids']))
for it in items:
    it['ids'].sort(key=num)
    it['questions'] = [questions.get(i, 'مصدر في صفحة «إشارة أفق» (SGSRC)' if i.startswith('SGSRC:') else 'مصدر في صفحة «كسوف 2027» (ECSRC)' if i.startswith('ECSRC:') else 'مصدر في صفحة «اصنع ذكاءك بنفسك» (MYSRC)' if i.startswith('MYSRC:') else 'مصدر في صفحة «حياة نجم» (SLSRC)' if i.startswith('SLSRC:') else 'مصدر في «قاعة التجارب» (XPSRC)' if i.startswith('XPSRC:') else 'مصدر لأحداث «اليوم في تاريخ الفضاء» (HSRC)') for i in it['ids']][:3]

batches = max(1, math.ceil(len(items) / SIZE))
args = sys.argv[1:]
if '--all' in args:
    sel, label = items, f'all {len(items)} urls'
else:
    if '--batch' in args:
        k = (int(args[args.index('--batch') + 1]) - 1) % batches
    else:
        k = ((datetime.date.today() - EPOCH).days // 7) % batches
    sel, label = items[k * SIZE:(k + 1) * SIZE], f'batch {k + 1} of {batches}'

print(json.dumps({'label': label, 'total_urls': len(items), 'urls': sel}, ensure_ascii=False, indent=1))
