# 3.13 «قاعة التجارب» (20 ديسمبر 2026): بطلب خالد («طيب خل ناخذ افكار من الموقع هذاك بس مو ألعاب اشياء ثانيه ... خلها فنااانه ...
# نفس المستوى» من الإصدارين 3.11 و3.12). من مختبر العلوم العربي أخذنا أفكارًا غير الألعاب، لا شكلها ولا نصوصها:
#  1) قاعة جديدة (#exp) فيها خمس تجارب موجهة بالاستقصاء (توقّع، ثم جرّب، ثم اكتشف)، في كل واحدة ثلاثة اكتشافات:
#     «من أين جاءت ذرّاتك؟» (#exp-elements، من فكرة الجدول الدوري التفاعلي: جدول ناسا لأصول العناصر)، و«أطوار القمر» (#exp-moon)،
#     و«مختبر النجوم» (#exp-stars: ألوان النجوم وأحجامها وسطوعها)، و«اصنع ثقبًا أسود» (#exp-bh)، و«التلسكوب» (#exp-scope).
#     الواجهة في patch187_exp.js، والحسابات في patch187_models.js (ويختبرها tests/exp.js)، والتنسيق في patch187.css.
#  2) «دفتر المختبر» (#exp-book، من فكرة «ورقة النتائج»): كل اكتشاف مع التوقع والقياس والتاريخ، ويُطبع.
#  3) رابط «جرّبها بيدك» تحت إجابات «اسأل أفق» والبحث وصفحات المواضيع للمعلومات المرتبطة بالتجارب (من فكرة المساعد الذي يربط الجواب بالتجربة).
#  4) تسع معلومات جديدة K352-K360 وأدلتها في tools/research/notes/exp_3_13.json، وصيغها في ai/askq.txt (قانون أفق)، وترجمتها.
#  الإنجليزية: القاعة بالعربية فقط مثل الصالة، والمعلومات التسع مترجمة.
import os,json
D=os.path.dirname(os.path.abspath(__file__))
R=os.path.join(D,'..','..')
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)
assert 'function renderExp' not in s,'already applied'
rd=lambda f:open(os.path.join(D,f),encoding='utf-8').read()
models=rd('patch187_models.js');models=models[:models.index('if(typeof module!=="undefined")')].rstrip()
ui=rd('patch187_exp.js').rstrip();css=rd('patch187.css').rstrip()

# ===== التنسيق =====
rep('\n</style>','\n'+css+'\n</style>')

# ===== الكود قبل route، والمسار =====
rep('\nfunction route(){','\n'+models+'\n'+ui+'\nfunction route(){')
rep('  else if(/^games(-|$)/.test(h)) renderGames(h.slice(6)); /* 3.10: الصالة، و#games-catch وأخواتها تفتح اللعبة فوقها */',
    '  else if(/^games(-|$)/.test(h)) renderGames(h.slice(6)); /* 3.10: الصالة، و#games-catch وأخواتها تفتح اللعبة فوقها */\n'
    '  else if(/^exp(-|$)/.test(h)) renderExp(h.slice(4)); /* 3.13: قاعة التجارب، و#exp-moon وأخواتها صفحات التجارب، و#exp-book الدفتر */')

# ===== رابط التجربة تحت الإجابات (البحث، وصفحات المواضيع، و«اسأل أفق») =====
rep('{const sx=slFor(e);if(sx)ans.append(sx);}','{const sx=slFor(e);if(sx)ans.append(sx);}{const xx=xpFor(e);if(xx)ans.append(xx);}',2)
rep('{const sx=slFor(e);if(sx)bubble.append(sx);}','{const sx=slFor(e);if(sx)bubble.append(sx);}{const xx=xpFor(e);if(xx)bubble.append(xx);}')

# ===== الرئيسية، و«جرّب بنفسك»، و«كل أقسام أفق» =====
rep('  <div id="gm-home"></div>\n','  <div id="xp-home"></div>\n  <div id="gm-home"></div>\n')
rep('  gmHome(); /* 3.10 */\n','  xpHome(); /* 3.13 */\n  gmHome(); /* 3.10 */\n')
rep('  $("#t-birth").replaceWith(','  $("section.tools").prepend(xpTease()); /* 3.13 */\n  $("#t-birth").replaceWith(')
i=s.index('<h3 class="sheet-h">جرّب والعب</h3>');j=s.index('\n',i)
s=s[:j]+('\n    <a href="#exp" data-d="exp"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
  '<path d="M9.5 3v6.2L4.6 17.8A2.2 2.2 0 0 0 6.5 21h11a2.2 2.2 0 0 0 1.9-3.2L14.5 9.2V3M8 3h8"/><path d="M7.2 15h9.6"/></svg></i><b>قاعة التجارب</b><small>توقّع، ثم جرّب، ثم اكتشف</small></a>')+s[j:]

# ===== المعلومات الجديدة =====
d=json.load(open(os.path.join(N,'exp_3_13.json'),encoding='utf-8'))
cards=d['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))
i=s.index('\n["K351", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
k=s.index('\n/* 3.11 «الصالة الكبرى»، 20 ديسمبر 2026 */\nObject.assign(SRC,');k=s.index('\n',k+1);k=s.index('\n',k+1)
s=s[:k]+'\n/* 3.13 «قاعة التجارب»، 20 ديسمبر 2026 */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');'+s[k:]

# ===== الإصدار وسجل التحديثات =====
rep('الإصدار 3.12 · آخر تحديث 20 ديسمبر 2026','الإصدار 3.13 · آخر تحديث 20 ديسمبر 2026')
rep('\n {v:"3.12",date:"2026-12-20"','\n {v:"3.13",date:"2026-12-20",title:"قاعة التجارب",items:['
    '"قاعة جديدة فيها خمس تجارب تكتشف فيها بنفسك: «من أين جاءت ذرّاتك؟» جدول دوري كامل يبين أين صُنع كل عنصر في الكون، و«أطوار القمر» تحرك فيه القمر حول الأرض وتراه من فوق ومن الأرض معًا، و«مختبر النجوم» تصنع فيه نجمًا وتغير حرارته وحجمه فترى لونه وطيفه وسطوعه، و«اصنع ثقبًا أسود» تضغط فيه الأرض أو الشمس حتى تصير ثقبًا أسود ثم تراه يحني ضوء النجوم، و«التلسكوب» تنظر فيه إلى القمر وزحل وعنقود نجمي بعينك ثم بتلسكوبات تكبر حتى جيمس ويب.",'
    '"في كل تجربة ثلاثة اكتشافات: تتوقع أولًا، ثم تجرّب، ثم يظهر لك التفسير وهل أصاب توقعك.",'
    '"وكل ما تكتشفه يُكتب في «دفتر المختبر» مع توقعك وقياسك وتاريخه، وتقدر تطبعه أو تحفظه ملف PDF.",'
    '"وتحت إجابات «اسأل أفق» المرتبطة بالتجارب صار فيه رابط يأخذك إلى التجربة لتجربها بيدك.",'
    '"وتسع معلومات جديدة في الموسوعة: من أين جاءت العناصر التي في جسمك، وهل صنعت النجوم كل العناصر، وقانون فين، وكم يزيد سطوع النجم إذا تضاعفت حرارته، وحجم الأرض لو صارت ثقبًا أسود، والأهم في التلسكوب، وكم يجمع جيمس ويب من الضوء مقارنة بهابل، ولماذا الشهر القمري 29.5 يومًا، ومتى يطلع القمر في كل طور. و«اسأل أفق» يجيب عنها كلها."]},'
    '\n {v:"3.12",date:"2026-12-20"')
open(P,'w',encoding='utf-8').write(s)

# ===== عدد المعلومات في وصف الرابط =====
B=os.path.join(D,'..','build_public.py');b=open(B,encoding='utf-8').read()
assert b.count('351 معلومة موثقة')==1
open(B,'w',encoding='utf-8').write(b.replace('351 معلومة موثقة','360 معلومة موثقة'))

# ===== قانون أفق: صيغ الأسئلة =====
Q=os.path.join(R,'ai','askq.txt');q=open(Q,encoding='utf-8').read()
new=open(os.path.join(N,'exp313_askq.txt'),encoding='utf-8').read().strip()
for c in cards: assert ('\n'+c['id']+'|') not in q,c['id']
for l in new.split('\n'): assert len(l.split('|'))>=11,l[:20]
open(Q,'w',encoding='utf-8').write(q.rstrip('\n')+'\n'+new+'\n')

# ===== الإنجليزية: المعلومات التسع مترجمة =====
C=os.path.join(D,'..','src','en','content.json');cj=json.load(open(C,encoding='utf-8'))
have={f['id'] for f in cj['facts']}
for c in cards:
    assert c['id'] not in have,c['id']
    t,a=d['english'][c['id']]
    cj['facts'].append({"id":c['id'],"t":t,"a":a,"ar":{"t":c['q'],"a":c['a'],"tag":c['tag']}})
for ar,en in [('مجلة سكاي آند تلسكوب','Sky & Telescope'),('جامعة نبراسكا-لينكولن','University of Nebraska-Lincoln'),('جامعة ولاية بنسلفانيا','Penn State University')]:
    cj['sources'].setdefault(ar,en)
open(C,'w',encoding='utf-8').write(json.dumps(cj,ensure_ascii=False,indent=1)+'\n')
print('patch187 ok',len(cards),'facts')
