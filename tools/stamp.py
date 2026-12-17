"""3.5 «ختم زمني لكل إصدار»: بصمة لكل ملفات أفق في سجل زمني عام لا يتعدّل (OpenTimestamps، مربوط بسلسلة بيتكوين).

الفكرة بخطوتين:
1. قائمة البصمات proofs/ufuq-<الإصدار>.sha256: سطر لكل ملف في المستودع، فيه بصمته SHA-256 ومساره
   (بصيغة sha256sum نفسها). لا تدخلها ملفات proofs/ ولا .github/.
2. ختم القائمة: ots stamp يرسل بصمة القائمة وحدها (لا الملفات) إلى خوادم OpenTimestamps، فيرجع ملف الإثبات
   proofs/ufuq-<الإصدار>.sha256.ots. بعد ساعات تُدخل الخوادم البصمة في كتلة بيتكوين، و`ots upgrade` يضيف ذلك
   إلى ملف الإثبات، فيصير يثبت التاريخ وحده حتى لو اختفت خوادم OpenTimestamps.

يعمل تلقائيًا في GitHub Actions (.github/workflows/stamp.yml) بعد كل دمج في main، ويرقّي الإثباتات المعلّقة كل 6 ساعات،
لأن الختم يحتاج الإنترنت وخوادم OpenTimestamps. الأوامر:
  python3 tools/stamp.py ci              ما يفعله GitHub: قائمة للإصدار الحالي إن تغيّر شيء، ثم ختم كل قائمة بلا إثبات، ثم الترقية
  python3 tools/stamp.py list [--ref R]  يكتب قائمة الإصدار الحالي فقط (أو إصدار في commit أو فرع قديم R)، بلا ختم
  python3 tools/stamp.py check 3.5       يقارن ملفات المجلد الحالي بقائمة الإصدار 3.5 ويطبع ما تغيّر
التحقق من التاريخ بلا أي برنامج: افتح https://opentimestamps.org واسحب إليه ملف .ots ثم ملف .sha256 نفسه.
التفاصيل في tools/README.md («البصمة والحقوق»).
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROOFS = os.path.join(ROOT, 'proofs')
SKIP = ('proofs/', '.github/')


def git(*args, binary=False):
    out = subprocess.run(['git', '-C', ROOT] + list(args), capture_output=True, check=True).stdout
    return out if binary else out.decode('utf-8')


def files(ref=None):
    """كل ملفات المستودع المتتبَّعة (في الشجرة الحالية، أو في ref)، مرتبة، بلا proofs/ و.github/"""
    if ref:
        names = git('ls-tree', '-r', '-z', '--name-only', ref).split('\0')
    else:
        names = git('ls-files', '-z').split('\0')
    return sorted(n for n in names if n and not n.startswith(SKIP))


def content(name, ref=None):
    if ref:
        return git('show', ref + ':' + name, binary=True)
    with open(os.path.join(ROOT, name), 'rb') as f:
        return f.read()


def version(ref=None):
    html = content('index.html', ref).decode('utf-8')
    m = re.search(r'الإصدار ([0-9.]+) · آخر تحديث', html)
    if not m:
        sys.exit('stamp: لم أجد رقم الإصدار في index.html')
    return m.group(1)


def manifest(ref=None):
    lines = []
    for n in files(ref):
        if not ref and not os.path.isfile(os.path.join(ROOT, n)):
            continue  # ملف حُذف ولم يُرفع حذفه بعد
        lines.append(hashlib.sha256(content(n, ref)).hexdigest() + '  ' + n)
    return '\n'.join(lines) + '\n'


def existing():
    """القوائم الموجودة، الأقدم أولًا حسب الإصدار ثم الرقم بعده (ufuq-3.5.sha256 ثم ufuq-3.5-2.sha256)"""
    if not os.path.isdir(PROOFS):
        return []
    def key(n):
        m = re.match(r'ufuq-([0-9.]+?)(?:-(\d+))?\.sha256$', n)
        return ([int(x) for x in m.group(1).split('.')], int(m.group(2) or 1)) if m else ([0], 0)
    return sorted((n for n in os.listdir(PROOFS) if re.match(r'ufuq-[0-9.]+(-\d+)?\.sha256$', n)), key=key)


def write_list(ref=None):
    """يكتب قائمة الإصدار إن لم تكن قائمة بالمحتوى نفسه موجودة. يرجع اسم الملف الجديد أو None"""
    text, ver = manifest(ref), version(ref)
    os.makedirs(PROOFS, exist_ok=True)
    for n in existing():
        if open(os.path.join(PROOFS, n), encoding='utf-8').read() == text:
            print('stamp: الملفات كما هي في', n)
            return None
    name, i = 'ufuq-%s.sha256' % ver, 2
    while os.path.exists(os.path.join(PROOFS, name)):  # محتوى جديد بالرقم نفسه: ufuq-3.5-2.sha256
        name, i = 'ufuq-%s-%d.sha256' % (ver, i), i + 1
    with open(os.path.join(PROOFS, name), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('stamp: كتبت', name, '(%d ملفًا)' % text.count('\n'))
    return name


def ots(*args):
    exe = shutil.which('ots')
    if not exe:
        sys.exit('stamp: برنامج ots غير مثبت (pip install opentimestamps-client). لم يُصنع أي إثبات.')
    return subprocess.run([exe] + list(args), capture_output=True, text=True)


def stamp_all():
    """يختم كل قائمة ليس لها ملف إثبات. إن فشل الختم (الشبكة أو الخوادم) لا يُكتب ملف، ويتوقف بخطأ"""
    bad = []
    for n in existing():
        p = os.path.join(PROOFS, n)
        if os.path.exists(p + '.ots'):
            continue
        r = ots('stamp', p)
        print((r.stdout + r.stderr).strip())
        if r.returncode != 0 or not os.path.exists(p + '.ots'):
            bad.append(n)
            if os.path.exists(p + '.ots'):
                os.remove(p + '.ots')
    if bad:
        sys.exit('stamp: فشل ختم ' + '، '.join(bad) + '. لم يُكتب لها إثبات، وستُختم في المحاولة القادمة.')


def upgrade_all():
    """يضيف إلى كل إثبات معلّق كتلة بيتكوين التي دخلها، إن صارت جاهزة. لا يفشل إن لم تجهز بعد"""
    for n in existing():
        p = os.path.join(PROOFS, n + '.ots')
        if not os.path.exists(p):
            continue
        r = ots('upgrade', p)
        msg = (r.stdout + r.stderr).strip()
        print(n + '.ots:', msg.splitlines()[-1] if msg else ('ok' if r.returncode == 0 else 'لم يكتمل بعد'))
        if os.path.exists(p + '.bak'):
            os.remove(p + '.bak')


def check(ver):
    name = os.path.join(PROOFS, 'ufuq-%s.sha256' % ver)
    if not os.path.exists(name):
        sys.exit('stamp: لا توجد قائمة للإصدار ' + ver)
    changed = 0
    for line in open(name, encoding='utf-8'):
        h, n = line.rstrip('\n').split('  ', 1)
        p = os.path.join(ROOT, n)
        if not os.path.isfile(p):
            print('غير موجود:', n); changed += 1
        elif hashlib.sha256(open(p, 'rb').read()).hexdigest() != h:
            print('تغيّر:', n); changed += 1
    print('كل الملفات تطابق الإصدار ' + ver if not changed else '%d ملفًا لا يطابق الإصدار %s' % (changed, ver))
    return 0 if not changed else 1


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['ci']:
        write_list()
        stamp_all()
        upgrade_all()
    elif a[:1] == ['list']:
        write_list(a[a.index('--ref') + 1] if '--ref' in a else None)
    elif a[:1] == ['check'] and len(a) == 2:
        sys.exit(check(a[1]))
    else:
        sys.exit(__doc__)
