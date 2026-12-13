# 2.6.4 الموقع يناقض نفسه في موعد التوأميات.
# قبله (13 ديسمبر 2026): شريط «حدث الأسبوع» يقول «اليوم · 13 ديسمبر»، وبطاقة «سماء اليوم» وقائمة «ماذا ينتظرنا في السماء؟»
# تقولان «غدًا · نحو 14 ديسمبر». السبب: قائمة الأحداث تضع الذروة nextAnnual(12,14) الساعة 22:00، أي ليلة 14 إلى 15،
# والذروة ليلة 13 إلى 14: أعلى معدل في 2026 من 3:00 إلى 14:00 بالتوقيت العالمي يوم 14 (يونيفرس توداي)، أي فجر 14 بتوقيت السعودية.
# والتوأميات عادة تبلغ ذروتها يوم 14 بالتوقيت العالمي، فليلة 13 إلى 14 هي الأفضل في السعودية أغلب السنين.
# 1) القائمة: التوأميات nextAnnual(12,13) الساعة 22:00. ولزخات الشهب الثلاث mins:480 (من 22:00 إلى 6:00)، فيبقى الحدث
#    «اليوم» طوال ليلته، ولا تقفز بطاقة «سماء اليوم» إلى الحدث التالي الساعة 10 مساءً وهو في ذروته (evEnd).
# 2) شريط «حدث الأسبوع»: يحسب «اليوم» بتوقيت السعودية كما يقول تعليق WEEK_EVENT، لا بساعة جهاز الزائر.
#    كان زائر في أمريكا يرى «حدث» صباح 14 بتوقيته وما زالت الليلة عندنا، أو العكس. (daysN: نص الأيام من عددها)
# 3) calfiles.py: لا يكتب الحدث مرتين في ملف اليوم نفسه إذا كان حدث الأسبوع هو حدث القائمة نفسه (نفس العنوان واليوم).
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

edit('src/ai-horizon.html',[
  # 1) القائمة
  ('{t:"ذروة شهب التوأميات",d:nextAnnual(12,14),note:"من أغزر زخات السنة. أفضل وقت بعد منتصف الليل، بعيدًا عن أضواء المدينة."},',
   '{t:"ذروة شهب التوأميات",d:nextAnnual(12,13),note:"من أغزر زخات السنة، وذروتها ليلة 13 إلى 14 ديسمبر. أفضل وقت بعد منتصف الليل، بعيدًا عن أضواء المدينة.",mins:480},'),
  ('{t:"ذروة شهب الربعيات",d:nextAnnual(1,3),note:"ذروتها قصيرة لا تتجاوز ساعات، في أول ليالي يناير."},',
   '{t:"ذروة شهب الربعيات",d:nextAnnual(1,3),note:"ذروتها قصيرة لا تتجاوز ساعات، في أول ليالي يناير.",mins:480},'),
  ('{t:"ذروة شهب البرشاويات",d:nextAnnual(8,12),note:"أشهر زخات الصيف، من بقايا المذنب سويفت-تتل."}',
   '{t:"ذروة شهب البرشاويات",d:nextAnnual(8,12),note:"أشهر زخات الصيف، من بقايا المذنب سويفت-تتل.",mins:480}'),
  ('const upcoming=()=>allEvents().filter(e=>e.d.getTime()>Date.now());',
   '/* نهاية الحدث: mins دقائق بعد بدايته (ليلة زخة الشهب 480)، وإلا لحظة بدايته (2.6.4) */\nconst evEnd=e=>e.d.getTime()+(e.mins||0)*6e4;\nconst upcoming=()=>allEvents().filter(e=>evEnd(e)>Date.now());'),
  ('evs.forEach(e=>{const past=e.d.getTime()<=Date.now();',
   'evs.forEach(e=>{const past=evEnd(e)<=Date.now();'),
  # 2) الشريط بتوقيت السعودية
  ('function daysText(d){const t0=new Date();t0.setHours(0,0,0,0);const t1=new Date(d);t1.setHours(0,0,0,0);const n=Math.round((t1-t0)/864e5);return n<=0?"اليوم":n===1?"غدًا":n===2?"بعد يومين":n<=10?`بعد ${n} أيام`:`بعد ${n} يومًا`;}',
   'function daysN(n){return n<=0?"اليوم":n===1?"غدًا":n===2?"بعد يومين":n<=10?`بعد ${n} أيام`:`بعد ${n} يومًا`;}\nfunction daysText(d){const t0=new Date();t0.setHours(0,0,0,0);const t1=new Date(d);t1.setHours(0,0,0,0);return daysN(Math.round((t1-t0)/864e5));}'),
  ('''  const t0=new Date();t0.setHours(0,0,0,0);const d=day(E.date);
  if(t0>day(E.until||E.date)){box.remove();return;}
  const past=t0>d,today=t0.getTime()===d.getTime(),e=E.entry?KB_BY_ID[E.entry]:null;''',
   '''  /* «اليوم» بتوقيت السعودية لا بساعة جهاز الزائر، لأن date وuntil بتوقيت السعودية (2.6.4) */
  const ks=new Date(Date.now()+3*36e5).toISOString().slice(0,10),d=day(E.date);
  if(ks>(E.until||E.date)){box.remove();return;}
  const past=ks>E.date,today=ks===E.date,e=E.entry?KB_BY_ID[E.entry]:null;'''),
  ('+`<span class="wk-when"><b>${past?"حدث":daysText(d)}</b>',
   '+`<span class="wk-when"><b>${past?"حدث":daysN(Math.round((Date.parse(E.date)-Date.parse(ks))/864e5))}</b>'),
  # الإصدار
  ('<small class="ver">الإصدار 2.6.3 · آخر تحديث 13 ديسمبر 2026</small>','<small class="ver">الإصدار 2.6.4 · آخر تحديث 13 ديسمبر 2026</small>'),
  ('fixes:[{v:"2.6.3",date:"2026-12-13",','fixes:[{v:"2.6.4",date:"2026-12-13",text:"صار الموقع يتفق على موعد ذروة شهب التوأميات: ليلة 13 إلى 14 ديسمبر، في شريط «حدث الأسبوع» وبطاقة «سماء اليوم» وقائمة الأحداث، ويبقى الحدث ظاهرًا طوال ليلته. وشريط «حدث الأسبوع» يحسب اليوم بتوقيت السعودية أينما كنت."},{v:"2.6.3",date:"2026-12-13",'),
])
edit('calfiles.py',[
  ("""        if d >= now.astimezone(RIY).date():
            out.append(""","""        same = any(x['t'] == _js(t) and x['key'] == d.strftime('%Y%m%d') for x in out)  # 2.6.4: نفس حدث القائمة
        if d >= now.astimezone(RIY).date() and not same:
            out.append("""),
])
print("patch135 ok")
