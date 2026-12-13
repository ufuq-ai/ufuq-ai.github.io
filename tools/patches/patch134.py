# 2.6.3 القاموس يربط كلمتين بمصطلح غير المقصود.
# قبله: في تعريف «الثقب الأسود» كلمة «عبور» («بعد عبور أفق الحدث») مربوطة بمصطلح «العبور»، وهو مرور كوكب أمام نجمه.
# وفي تعريف «ظل الثقب الأسود» ينقسم «تلسكوب أفق الحدث» إلى رابطين: «تلسكوب» ← «التلسكوب» و«أفق الحدث» ← «أفق الحدث»،
# وهو اسم تلسكوب واحد. ونفسه في النسخة الإنجليزية: «Event Horizon Telescope».
# الحل: عبارات تشبه اسم مصطلح ولا تعنيه تدخل قائمة الأسماء بلا مصطلح، فيتخطاها الربط كاملة (linked يتجاوز الاسم الفارغ أصلًا).
# فُحصت الروابط الـ49 في تعريفات القاموس كلها، والـ28 التي نصها غير اسم المصطلح حرفيًا: لم يكن فيها خطأ غير هذين.
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

AR_OLD='''    if(t.ar.startsWith("ال")&&t.ar.length>4)variant.set("لل"+t.ar.slice(2),t.ar);});
  const AR="\\u0621-\\u064A";'''
AR_NEW='''    if(t.ar.startsWith("ال")&&t.ar.length>4)variant.set("لل"+t.ar.slice(2),t.ar);});
  /* عبارات تشبه اسم مصطلح ولا تعنيه، يتخطاها الربط كاملة: «عبور» في «بعد عبور أفق الحدث» ليست عبور كوكب أمام نجمه،
     و«تلسكوب أفق الحدث» اسم تلسكوب واحد (2.6.3) */
  ["عبور","تلسكوب أفق الحدث"].forEach(v=>variant.set(v,""));
  const AR="\\u0621-\\u064A";'''
edit('src/ai-horizon.html',[
  (AR_OLD,AR_NEW),
  ('<small class="ver">الإصدار 2.6.2 · آخر تحديث 13 ديسمبر 2026</small>','<small class="ver">الإصدار 2.6.3 · آخر تحديث 13 ديسمبر 2026</small>'),
  ('fixes:[{v:"2.6.2",date:"2026-12-13",','fixes:[{v:"2.6.3",date:"2026-12-13",text:"في قاموس المصطلحات، كلمة «عبور» في تعريف الثقب الأسود لم تعد تفتح مصطلح «العبور» (مرور كوكب أمام نجمه)، و«تلسكوب أفق الحدث» لم يعد ينقسم إلى رابطين، لأنه اسم تلسكوب واحد."},{v:"2.6.2",date:"2026-12-13",'),
])
# النسخة الإنجليزية تستبدل كتلة الأسماء كلها، فتُحدَّث الكتلة القديمة فيها، وتُضاف العبارة الإنجليزية
edit('src/en/ui.py',[
  ('''    if(t.ar.startsWith("ال")&&t.ar.length>4)variant.set("لل"+t.ar.slice(2),t.ar);});
  const AR="\\u0621-\\u064A";''',AR_NEW),
  ('''    [v,/[^aeiou]y$/.test(v)?v.slice(0,-1)+"ies":/(s|x|ch|sh)$/.test(v)?v+"es":v+"s"].forEach(k=>{if(!variant.has(k))variant.set(k,t.ar);});});
  const AR="A-Za-z";''','''    [v,/[^aeiou]y$/.test(v)?v.slice(0,-1)+"ies":/(s|x|ch|sh)$/.test(v)?v+"es":v+"s"].forEach(k=>{if(!variant.has(k))variant.set(k,t.ar);});});
  /* a phrase that looks like a term but names something else is skipped whole: the Event Horizon Telescope is one telescope (2.6.3) */
  ["event horizon telescope"].forEach(v=>variant.set(v,""));
  const AR="A-Za-z";'''),
])
print("patch134 ok")
