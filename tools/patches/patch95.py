# 1.10.3 (طلب خالد: «لا تحسب زياراتي»، ثم «اي لي انا بس»): إيقاف عدّاد الزيارات في جهاز خالد، مخفي عن الزوار.
#  الرابط السري ufuq-ai.github.io/#no-count يوقف العدّ في الجهاز (ufuq-set.nocount)، و#count-me يعيده.
#  مع الإيقاف لا يُحمَّل عدّاد GoatCounter أصلًا (build_public.py)، فلا زيارات ولا أحداث، ويتوقف فورًا في الزيارة نفسها.
#  وصف «لا تحسب زياراتي» في الإعدادات لا يظهر إلا في جهاز أوقف العدّ، ليعيده منه إن شاء.
#  (أُعيد بناؤه فوق 1.10.2 الأسبوعي؛ كانت المحاولة الأولى في طلب الدمج #24 بالرقم 1.10.2 وزر ظاهر للجميع.)
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
B=os.path.join(D,'..','build_public.py')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('''      <div class="set-row"><div><b>امسح بياناتي</b>''','''      <div class="set-row" id="set-nc-row" hidden><div><b id="set-nc-l">لا تحسب زياراتي</b><small>عدّاد الزيارات متوقف في هذا الجهاز. أطفئ الزر ليعود العدّ.</small></div><button class="sw" id="set-nc" type="button" role="switch" aria-checked="false" aria-labelledby="set-nc-l"></button></div>
      <div class="set-row"><div><b>امسح بياناتي</b>''')
rep('''  setRed.setAttribute("aria-checked",String(!!setGet().red));$("#set-fun").setAttribute("aria-checked",String(!!setGet().fun));''','''  setRed.setAttribute("aria-checked",String(!!setGet().red));$("#set-fun").setAttribute("aria-checked",String(!!setGet().fun));
  $("#set-nc").setAttribute("aria-checked",String(!!setGet().nocount));$("#set-nc-row").hidden=!setGet().nocount;''')
rep('''setRed.onclick=()=>setPut({red:!setGet().red});''','''setRed.onclick=()=>setPut({red:!setGet().red});
/* «لا تحسب زياراتي» (1.10.3، لخالد): #no-count يوقف العدّ في هذا الجهاز و#count-me يعيده. لا يُحمَّل العدّاد بعدها (build_public.py)، ويتوقف فورًا هنا */
function ncSet(on){setPut({nocount:on});const g=window.goatcounter;if(on&&g&&typeof g.count==="function")g.count=function(){};
  toast(on?"تمام، لن تُحسب زياراتك من هذا الجهاز.":"رجع العدّ في هذا الجهاز من زيارتك القادمة.");}
$("#set-nc").onclick=()=>ncSet(!setGet().nocount);''')
rep('''function route(){
''','''function route(){
  if(/^#(no-count|count-me)$/.test(location.hash)){ncSet(location.hash==="#no-count");history.replaceState(null,"","#home");}
''')
rep(''' {v:"1.10",date:"2026-12-02",title:"للطلاب وللمعلمين",fixes:[{v:"1.10.2",''',''' {v:"1.10",date:"2026-12-02",title:"للطلاب وللمعلمين",fixes:[{v:"1.10.3",date:"2026-12-04",text:"تحسين في عدّاد الزيارات ليعطينا أرقامًا أدق عن زوار الموقع."},{v:"1.10.2",''')
rep('''<small class="ver">الإصدار 1.10.2 · آخر تحديث 4 ديسمبر 2026</small>''','''<small class="ver">الإصدار 1.10.3 · آخر تحديث 4 ديسمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read()
o='''GC=('<script>if(location.hostname==="ufuq-ai.github.io"){\''''
assert b.count(o)==1,b.count(o)
b=b.replace(o,'''# «لا تحسب زياراتي» (1.10.3): إن كان ufuq-set.nocount، أو فُتح الرابط السري #no-count، فلا يُحمَّل العدّاد أصلًا.
GC=('<script>if(location.hostname==="ufuq-ai.github.io"&&location.hash!=="#no-count"&&!(function(){try{return (JSON.parse(localStorage.getItem("ufuq-set")||"{}")||{}).nocount}catch(e){return false}})()){\'''')
open(B,'w',encoding='utf-8').write(b)
print('patch95 ok')
