# 3.21.4: قدّم خالد موعد العدّ إلى الأحد 27 ديسمبر 2026، 9 مساءً («خلها 27»). الاحتفال نفسه يبقى حتى 31 ديسمبر كما وعدنا، فصار للعدّ موعده: count في tools/fest/when.json
import os,json
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def ed(p,L):
    p=os.path.join(T,p);s=open(p,encoding='utf-8').read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:80]);s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
json.dump({"end":"2026-12-31T21:00:00+03:00","count":"2026-12-27T21:00:00+03:00"},open(os.path.join(T,'fest','when.json'),'w'))
ed('fest/fest.js',[
 ('وينتهي كله والعدّ في لحظة واحدة (KF_END في الموقع، من tools/fest/when.json)','وينتهي كله عند KF_END، والعدّ عند KF_CD (الاثنان في الموقع، من tools/fest/when.json)'),
 ('const kfLeft=()=>Math.max(0,KF_END-Date.now());','const kfLeft=()=>Math.max(0,KF_END-Date.now()),kfWait=()=>Math.max(0,KF_CD-Date.now());'),
 ('n=kfLeft(),f=kfC(n/(KF_END-KF_T0),0,1)','n=kfWait(),f=kfC(n/(KF_CD-KF_T0),0,1)'),
 ('لا نقول ما هو. الخميس 31 ديسمبر، 9 مساءً','لا نقول ما هو. الأحد 27 ديسمبر، 9 مساءً'),
 ('b.tick=()=>{const n=kfLeft();','b.tick=()=>{const n=kfWait();'),
 ('/* عند الصفر ينتهي الاحتفال كله بهدوء: لا يقف العدّ على صفر، ولا يبقى منه شيء في الصفحة المفتوحة */\nfunction kfTick(){if(kfLeft()){document.querySelectorAll(".kf-cd").forEach(b=>b.tick&&b.tick());return;}','/* عند الصفر تختفي بطاقة العدّ بهدوء ولا تقف على صفر، ويبقى الاحتفال حتى KF_END، ثم لا يبقى منه شيء في الصفحة المفتوحة */\nfunction kfTick(){if(kfLeft()){const w=kfWait();document.querySelectorAll(".kf-cd").forEach(b=>w?b.tick&&b.tick():(b.closest(".kf-sec")||b).remove());return;}'),
 ('const q=$("#fact"),z=q&&q.closest("section");if(z){','const q=$("#fact"),z=q&&q.closest("section");if(z&&kfWait()){')])
ed('src/ai-horizon.html',[
 ('const KF_JS="",KF_CSS="",KF_END=0;','const KF_JS="",KF_CSS="",KF_END=0,KF_CD=0;'),
 ('ولا يُطلبان بعد KF_END. وهي فارغة','ولا يُطلبان بعد KF_END. وKF_CD موعد العدّ. وهي فارغة'),
 ('if(kfOn()&&T("العد التنازلي|','if(kfOn()&&Date.now()<KF_CD&&T("العد التنازلي|'),
 ('موعده الخميس 31 ديسمبر 2026، الساعة 9 مساءً','موعده الأحد 27 ديسمبر 2026، الساعة 9 مساءً'),
 ('fixes:[{v:"3.21.3",','fixes:[{v:"3.21.4",date:"2026-12-25",text:"قدّمنا موعد العدّ في الصفحة الرئيسية: صار الأحد 27 ديسمبر 2026، الساعة 9 مساءً بتوقيت السعودية. واحتفال الألف باقٍ حتى 31 ديسمبر."},{v:"3.21.3",'),
 ('الإصدار 3.21.3 · آخر تحديث 25 ديسمبر 2026','الإصدار 3.21.4 · آخر تحديث 25 ديسمبر 2026')])
ed('build_public.py',[
 ("KF_END=int(datetime.datetime.fromisoformat(json.load(open(os.path.join(KFD,'when.json')))['end']).timestamp()*1000)","KF_END,KF_CD=[int(datetime.datetime.fromisoformat(json.load(open(os.path.join(KFD,'when.json')))[k]).timestamp()*1000) for k in ('end','count')]  # 3.21.4: للعدّ موعده"),
 ("KF='const KF_JS=\"\",KF_CSS=\"\",KF_END=0;'","KF='const KF_JS=\"\",KF_CSS=\"\",KF_END=0,KF_CD=0;'"),
 ("'const KF_JS=\"%s\",KF_CSS=\"%s\",KF_END=%d;'%(KF_F['js'],KF_F['css'],KF_END)","'const KF_JS=\"%s\",KF_CSS=\"%s\",KF_END=%d,KF_CD=%d;'%(KF_F['js'],KF_F['css'],KF_END,KF_CD)")])
ed('README.md',[('- **موعد النهاية:** السطر الوحيد في `tools/fest/when.json`، ومنه يأخذ الموقع و`sky/` و`me/`. عنده يختفي الاحتفال والعدّ معًا','- **الموعدان:** في `tools/fest/when.json`: `count` موعد العدّ (3.21.4: 27 ديسمبر)، وعنده تختفي بطاقته وحدها، و`end` نهاية الاحتفال (31 ديسمبر)، ومنه يأخذ الموقع و`sky/` و`me/`. عند النهاية يختفي الاحتفال')])
print('patch203 ok')
