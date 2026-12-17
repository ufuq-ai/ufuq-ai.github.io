# «اسأل أفق» 3.3: يكتب بنك صيغ الأسئلة (tools/ai/ask_bank.json) في ai/askq.txt، ملف مستقل يجلبه الموقع عند فتح «اسأل أفق».
# لكل معلومة ومصطلح: facts (جرد ما في نص الجواب من معلومات، للمراجعة فقط ولا يدخل الموقع) وq (صيغ يسألها الناس، تدخل الموقع).
# شغّله بعد أي تعديل على البنك أو بعد إضافة معلومة جديدة، ثم ابنِ الموقع (build_public.py يضع بصمة الملف في رابطه):
#   python3 tools/ai/askq.py
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, '..', '..', 'ai', 'askq.txt')
bank = json.load(open(os.path.join(D, 'ask_bank.json'), encoding='utf-8'))
lines = []
for k, v in bank.items():
    qs = [re.sub(r'\s+', ' ', q.replace('|', ' ')).strip() for q in v['q']]
    qs = [q for q in qs if q]
    if qs:
        lines.append(k + '|' + '|'.join(qs))
raw = '\n'.join(lines)
open(OUT, 'w', encoding='utf-8').write(raw)
print('askq:', len(lines), 'entries,', sum(len(l.split('|')) - 1 for l in lines), 'phrasings,', len(raw.encode()), 'bytes -> ai/askq.txt')
