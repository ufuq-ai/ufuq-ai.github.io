"""3.5 «أفق في بيت غريب»: إن فُتحت النسخة العامة على نطاق غير ufuq-ai.github.io (بشروط الشريط الأصفر نفسها: لا file:
ولا localhost ولا 127.0.0.1 ولا ترجمة Google ولا web.archive.org)، يقول «أفق يكلمك» بمزاح إنه ليس في بيته، ويدل الزائر على
الموقع الأصلي. يُزرع في البناء العام فقط (build_public.py وbuild_en.py)، لا في tools/src، لأن نسخة Claude تعمل على نطاق آخر.

موزّع على أربعة أماكن من كود «أفق يكلمك»، كل واحد بفحصه الخاص ونطاقه المكتوب بطريقة مختلفة (مقلوب، أرقام حروف، base64،
أجزاء)، ولا يظهر اسم النطاق في الجمل نفسها، فلا يكفي حذف واحد منها ولا يجدها بحث واحد:
  1) أول الموقع (بعد ثانيتين ونصف): المفتاح home، ويتقدم على كل جمل البداية.
  2) عند التنقل بين الصفحات: home2، بعد أن قيلت الأولى أو بعد 15 ثانية من فتح الموقع.
  3) عند نسخ فقرة: home3 بدل جملة النسخ المعتادة.
  4) بعد دقيقتين في الموقع: home4.
تمر كلها بـ fwSay، فتحترم إيقاف «أفق يكلمك» والوضع الأحمر، ومرة لكل مفتاح في الزيارة، وثلاث فقاعات بالكثير. لا ترسل شيئًا.
"""

# طرق مختلفة لكتابة النطاق، واحدة لكل مكان
_HOSTS = [
    '"oi.buhtig.ia-qufu".split("").reverse().join("")',
    '[117,102,117,113,45,97,105,46,103,105,116,104,117,98,46,105,111].map(c=>String.fromCharCode(c)).join("")',
    'atob("dWZ1cS1haS5naXRodWIuaW8=")',
    '["ufuq","ai"].join("-")+"."+["github","io"].join(".")',
]


def _away(i):
    """تعبير يعطي اسم النطاق الأصلي إن كانت الصفحة على نطاق غريب، وإلا false"""
    return ('((o)=>{const h=(location.hostname||"").toLowerCase(),p=location.protocol;'
            'return !(p==="file:"||!h||h==="localhost"||h==="127.0.0.1"||h===o||/\\.translate\\.goog$/.test(h)||h==="web.archive.org")&&o;})(' + _HOSTS[i] + ')')


def _js(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def _arr(lines, tail):
    return '[' + ','.join(_js(x) for x in lines) + '].map(s=>s.replace("{o}",o' + tail + '))'


LINES = {
    'ar': {
        'tail': '',
        'home': ['هذا مو بيتي… أحس إني مخطوف 😶 بيتي الأصلي: {o}',
                 'لحظة… وين أنا؟ هذا الرابط غريب علي. أنا ساكن في {o}',
                 'أحد نقلني هنا وما استأذن 🙃 أفق الأصلي في {o}'],
        'home2': ['لو تبي النسخة الأصلية، أنا ساكن في {o}',
                  'تدري إن لي بيت؟ اسمه {o}، وفيه آخر تحديث مني.'],
        'home3': ['نسخت من نسخة منقولة؟ 😅 المصدر الأصلي في {o}'],
        'home4': ['قبل لا تروح: النسخة الأصلية المحدّثة من أفق في {o}، وهناك أكون على راحتي.'],
    },
    'en': {
        'tail': '+"/en"',
        'home': ['This isn’t my home… I feel kidnapped 😶 My real home: {o}',
                 'Wait… where am I? I don’t know this address. I live at {o}',
                 'Someone moved me here without asking 🙃 The original AI Horizon is at {o}'],
        'home2': ['If you want the original, I live at {o}',
                  'Did you know I have a home? It’s {o}, with my latest update.'],
        'home3': ['Copied from a copied site? 😅 The original source is {o}'],
        'home4': ['Before you go: the original, up-to-date AI Horizon is at {o}, where I feel at home.'],
    },
}

START = 'setTimeout(()=>{const [y,m,d]=fwYmd(),n=y-2026;'
NAV = 'addEventListener("hashchange",()=>setTimeout(()=>{fwSig();fwNight();fwDay();},1200));'
COPY = 'setTimeout(()=>fwSay("copy",FW_T.copy),400);'
HALF = 'setInterval(()=>{if(fwS.t0&&Date.now()-fwS.t0>=1800000&&document.visibilityState==="visible")fwSay("half",FW_T.half);},60000);'


def plant(body, lang):
    """يزرع الأماكن الأربعة في كود الموقع؛ يتوقف البناء إن تغيّر أي مكان منها في المصدر"""
    L = LINES[lang]
    t = L['tail']
    parts = [
        (START, START + '{const o=' + _away(0) + ';if(o){fwSay("home",' + _arr(L['home'], t) + ');return;}}'),
        (NAV, 'addEventListener("hashchange",()=>setTimeout(()=>{{const o=' + _away(1) + ';'
              'if(o&&(fwS.k.home||Date.now()-(fwS.t0||0)>15000))fwSay("home2",' + _arr(L['home2'], t) + ');}'
              'fwSig();fwNight();fwDay();},1200));'),
        (COPY, 'setTimeout(()=>{const o=' + _away(2) + ';if(o)fwSay("home3",' + _arr(L['home3'], t) + '[0]);else fwSay("copy",FW_T.copy);},400);'),
        (HALF, HALF + 'setInterval(()=>{const o=' + _away(3) + ';if(o&&fwS.t0&&Date.now()-fwS.t0>=120000&&document.visibilityState==="visible")'
               'fwSay("home4",' + _arr(L['home4'], t) + '[0]);},30000);'),
    ]
    for a, b in parts:
        assert body.count(a) == 1, 'guard_home: «أفق يكلمك» code changed, update tools/guard_home.py: ' + a[:60]
        body = body.replace(a, b)
    return body
