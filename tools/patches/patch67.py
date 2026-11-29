# بيضة «November 2011»: «لوحة حالة الطاقم» (فكرة خالد من مقطع في الترند).
#  في الترند لوحة بخمسة «رواد» بأسماء ستريمرز وحالاتهم («مفقود»…). عندنا: اللوحة تبدأ مشوشة («الحالة: مجهولة…»)،
#  ثم تنكشف عن الطاقم الحقيقي الذي زار المشتري: خمس مركبات آلية من ناسا، وحالة كل منها حقيقية ومؤرخة ولها مصدرها.
#  الحالات ثابتة (حدث في سنة معروفة) فلا تحتاج تحديثًا أسبوعيًا. لا أسماء أشخاص حقيقيين.
#  الأدلة الحرفية في tools/research/notes/jupiter_egg.json (crew).
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('''.egg-real{animation:egg-in .6s both 3.7s}''','''.egg-real{animation:egg-in .6s both 5s}
.egg-crew{background:#05040c;border:1px solid rgba(255,215,150,.35);border-radius:12px;overflow:hidden;margin-bottom:10px;animation:egg-in .5s both 3.4s}
.egg-crew h4{margin:0;padding:8px 12px;font-size:.84rem;color:#ffd796;border-bottom:1px solid rgba(255,215,150,.25);font-family:var(--f-display)}
.egg-row{display:grid;grid-template-columns:46px minmax(0,1fr);gap:10px;align-items:center;padding:8px 12px;border-top:1px solid rgba(255,255,255,.06)}
.egg-row:first-of-type{border-top:0}
.egg-yr{font-variant-numeric:tabular-nums;color:#ffd796;font-size:.8rem;text-align:center;border:1px solid rgba(255,215,150,.35);border-radius:8px;padding:2px 0}
.egg-cell{display:grid;min-width:0}
.egg-cell>div{grid-area:1/1;min-width:0;line-height:1.7}
.egg-m{align-self:center;color:#7d7699;font-size:.85rem;animation:egg-out .3s both var(--d)}
.egg-v{animation:egg-in .5s both calc(var(--d) + .3s)}
.egg-v b{display:block;font-family:var(--f-display);font-size:.95rem;color:#efebfa}
.egg-st{display:inline-block;font-size:.8rem;border-radius:999px;padding:0 8px;margin-block:2px;background:rgba(116,216,166,.14);color:#9fe8c2}
.egg-st.x{background:rgba(255,157,148,.14);color:#ffb4a8}
.egg-v small{display:block;color:#c9c3e6;font-size:.82rem;line-height:1.7}
.egg-v a{color:#ffd796;font-size:.78rem}
@keyframes egg-out{to{opacity:0;visibility:hidden}}''')
rep('''@media (prefers-reduced-motion:reduce){.egg-tx p,.egg-tx .egg-cut,.egg-real{animation:none}.egg-crawl{display:none}}''','''@media (prefers-reduced-motion:reduce){.egg-tx p,.egg-tx .egg-cut,.egg-real,.egg-crew,.egg-v{animation:none}.egg-crawl,.egg-m{display:none}}''')
rep('''function jupiterEgg(bubble){''','''/* «لوحة حالة الطاقم»: الطاقم الحقيقي الذي زار المشتري (مركبات ناسا الآلية). [سنة الوصول، الاسم، الحالة، انتهى؟، سطر، المصدر] */
const EGG_CREW=[
 ["1973","بايونير 10","انقطعت إشارته (2003)",1,"أول مركبة مرّت بالمشتري، في ديسمبر 1973. وأرسلت آخر إشارة إلى الأرض في يناير 2003.","https://science.nasa.gov/mission/pioneer-10/"],
 ["1979","فوييجر 1","خرج إلى ما بين النجوم (2012)",0,"مرّ بالمشتري في مارس 1979، وبلغ في 2026 مسافة يوم ضوئي كامل من الأرض.","https://science.nasa.gov/mission/voyager/voyager-1/"],
 ["1995","غاليليو","غاص في المشتري عمدًا (2003)",1,"أول مركبة دارت حول المشتري. أسقطته ناسا فيه لتحمي محيطًا محتملًا تحت جليد قمره يوروبا.","https://science.nasa.gov/mission/galileo/"],
 ["2007","نيو هورايزنز","أكمل طريقه إلى بلوتو (2015)",0,"مرّ بالمشتري في فبراير 2007 ليزيد سرعته، فاختصر رحلته إلى بلوتو ثلاث سنوات.","https://science.nasa.gov/mission/new-horizons/"],
 ["2016","جونو","دخل مدار المشتري (2016)",0,"انطلق في أغسطس 2011، ودخل مدار المشتري في يوليو 2016، وهو أول مركبة تعمل بالطاقة الشمسية هناك.","https://science.nasa.gov/mission/juno/"]];
function eggCrew(){
  const box=el("div","egg-crew");box.append(el("h4",null,"لوحة حالة الطاقم · بعثة المشتري"));
  EGG_CREW.forEach(([y,n,st,x,t,u],i)=>{const row=el("div","egg-row"),cell=el("div","egg-cell"),m=el("div","egg-m","█████ · الحالة: مجهولة…"),v=el("div","egg-v");
    cell.style.setProperty("--d",(3.9+i*.25)+"s");
    const a=el("a",null,"المصدر: ناسا");a.href=u;a.target="_blank";a.rel="noopener";
    v.append(el("b",null,n),el("span","egg-st"+(x?" x":""),st),el("small",null,t),a);
    cell.append(m,v);row.append(el("span","egg-yr",y),cell);box.append(row);});
  return box;
}
function jupiterEgg(bubble){''')
rep('''  real.append(el("p",null,"لحظة! هذه قصة خيالية من ترند على الإنترنت."),
    el("p",null,"والحقيقة أنه لم يصل أي إنسان إلى المشتري قط: أبعد ما بلغه البشر رحلة «أرتميس 2» حول القمر في أبريل 2026. والتي انطلقت إلى المشتري في 2011 مركبة آلية بلا رواد هي «جونو» من ناسا، ووصلت إليه في يوليو 2016."));''','''  real.append(el("p",null,"لحظة! هذه قصة خيالية من ترند على الإنترنت."),
    el("p",null,"والحقيقة أن طاقم المشتري الحقيقي هو هذه المركبات الآلية، ولم يصل إليه أي إنسان قط: أبعد ما بلغه البشر رحلة «أرتميس 2» حول القمر في أبريل 2026. والتي انطلقت إلى المشتري في 2011 هي «جونو»."));''')
rep('''  bubble.append(tx,real);
}''','''  bubble.append(tx,eggCrew(),real);
}''')
open(P,'w',encoding='utf-8').write(s);print('patch67 ok')
