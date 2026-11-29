# بيضة مخفية لترند «November 2011» (طلب خالد): قصة خيالية منتشرة عن طاقم مركبة اختفى عند المشتري في نوفمبر 2011.
#  من يكتب في «اسأل أفق» «November 2011» أو «نوفمبر 2011» أو «تشرين الثاني 2011» أو «حادثة المشتري» يرى «تسجيلًا مشوشًا» قصيرًا،
#  ثم يكشف أفق الحقيقة: لم يصل إنسان إلى المشتري (أبعد ما بلغه البشر القمر، K264)، والتي انطلقت إليه في 2011 مركبة آلية هي جونو (K314 الجديدة).
#  لا أصوات، ولا أصوات الستريمرز، ولا وجوه مخيفة: مفتاح ذهبي صغير غمزةً للترند. والحركة تُلغى عند «تقليل الحركة».
#  العدّاد يرسل حدث ask-egg فقط، بلا نص السؤال. وفي «نجم يوم ميلادك» تلميح لمن وُلد في نوفمبر 2011.
import os,json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes','jupiter_egg.json')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
cards=json.load(open(N,encoding='utf-8'))['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
i=s.index('\n["K313", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
k=s.index('\n/* 1.3: صفحة «نجم يوم ميلادك» */\n');k=s.index('\n',k+1);k=s.index('\n',k+1)
s=s[:k]+'\n/* بيضة «November 2011» */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');'+s[k:]
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))

rep('''.bs-how h2{font-size:clamp(1.2rem,3.6vw,1.45rem)}''','''.bs-how h2{font-size:clamp(1.2rem,3.6vw,1.45rem)}
.bs-egg{font-size:.85rem;color:#ffd796;line-height:1.8}
.bs-egg button{background:none;border:0;padding:0;color:inherit;text-decoration:underline;font:inherit;min-height:32px}
/* بيضة «November 2011» في «اسأل أفق» */
.egg-tx{background:#05040c;border:1px solid rgba(255,215,150,.35);border-radius:12px;padding:12px 14px;font-size:.9rem;line-height:1.9;color:#cfe8c8;display:flex;flex-direction:column;gap:2px;margin-bottom:10px}
.egg-tx p{margin:0;animation:egg-in .5s both}
.egg-tx p:nth-child(2){animation-delay:.6s}.egg-tx p:nth-child(3){animation-delay:1.3s}.egg-tx p:nth-child(4){animation-delay:2s}.egg-tx p:nth-child(5){animation-delay:2.7s}
.egg-tx .egg-h{color:#ffd796}
.egg-tx .egg-cut{color:#ff9d94;animation:egg-in .5s both 2.7s,egg-flick 1.2s steps(2) 3.2s 2}
.egg-key{display:inline-block;vertical-align:-3px;margin-inline-start:6px}
.egg-real{animation:egg-in .6s both 3.4s}
@keyframes egg-in{from{opacity:0;filter:blur(2px)}to{opacity:1;filter:none}}
@keyframes egg-flick{50%{opacity:.25}}
@media (prefers-reduced-motion:reduce){.egg-tx p,.egg-tx .egg-cut,.egg-real{animation:none}}''')

rep('''const ASK_EV={open:"اسأل أفق: انفتح",answer:"اسأل أفق: جاوب",decline:"اسأل أفق: اعتذر"};''','''const ASK_EV={open:"اسأل أفق: انفتح",answer:"اسأل أفق: جاوب",decline:"اسأل أفق: اعتذر",egg:"اسأل أفق: بيضة المشتري"};''')

rep('''async function ask(q){
  q=(q||"").trim();if(!q||busy)return;
  $("#starter").hidden=true;
  addMsg("user",q);''','''/* بيضة «November 2011»: ترند قصة خيالية عن طاقم اختفى عند المشتري. نعرض «تسجيلًا» قصيرًا ثم الحقيقة من K314 وK264 */
function isJupiterEgg(q){const n=knorm(q).replace(/[٠-٩]/g,d=>"٠١٢٣٤٥٦٧٨٩".indexOf(d));
  return /november\\s*2011|نوفمبر\\s*2011|تشرين\\s*الثاني\\s*2011|حادث[ةه]?\\s*(ال)?مشتري|jupiter\\s*incident|2011\\s*jupiter/.test(n);}
function jupiterEgg(bubble){
  askCount("egg");
  const tx=el("div","egg-tx"),key='<svg class="egg-key" width="22" height="12" viewBox="0 0 22 12" aria-hidden="true"><circle cx="5" cy="6" r="4" fill="none" stroke="#ffd25a" stroke-width="2"/><path d="M9 6h12M17 6v4M20 6v3" stroke="#ffd25a" stroke-width="2" fill="none"/></svg>';
  [["egg-h","▮ تسجيل مُسرَّب · نوفمبر 2011 · مدار المشتري"],[null,"…الإشارة ضعيفة جدًا…"],[null,"…نسمع غناءً في فتحات التهوية…"],[null,"…المفاتيح تقترب"],["egg-cut","[انقطع البث]"]]
    .forEach(([c,t],i)=>{const p=el("p",c,t);if(i===3)p.insertAdjacentHTML("beforeend",key);tx.append(p);});
  const real=el("div","egg-real"),e=KB_BY_ID.K314,r=KB_BY_ID.K264;
  real.append(el("p",null,"لحظة! هذه قصة خيالية من ترند على الإنترنت."),
    el("p",null,"والحقيقة أنه لم يصل أي إنسان إلى المشتري قط: أبعد ما بلغه البشر رحلة «أرتميس 2» حول القمر في أبريل 2026. والتي انطلقت إلى المشتري في 2011 مركبة آلية بلا رواد هي «جونو» من ناسا، ووصلت إليه في يوليو 2016."));
  const more=el("div","schips");more.style.marginTop="8px";
  [e,r].forEach(x=>{if(!x)return;const c=el("button","schip",x.t);c.type="button";c.onclick=()=>ask(x.t);more.append(c);});
  real.append(more,el("span","note","وجدت البيضة المخفية في أفق! شاركها: اكتب November 2011 في «اسأل أفق»."));
  bubble.append(tx,real);
}
async function ask(q){
  q=(q||"").trim();if(!q||busy)return;
  $("#starter").hidden=true;
  addMsg("user",q);
  if(isJupiterEgg(q)){jupiterEgg(addMsg("bot egg"));refocus();log.scrollTop=log.scrollHeight;return;}''')

# تلميح في «نجم يوم ميلادك» لمن وُلد في نوفمبر 2011
rep('''    card.append(act,src);out.append(card);ruler(age,pick,bt);''','''    card.append(act,src);
    if(/^2011-11-/.test(v)){const eg=el("p","bs-egg","وُلدت في نوفمبر 2011؟ يقولون إن إشارة غريبة وصلت من المشتري في ذلك الشهر… "),b=el("button",null,"اسأل أفق عنها");b.type="button";b.onclick=()=>openDrawer("November 2011");eg.append(b);card.append(eg);}
    out.append(card);ruler(age,pick,bt);''')
open(P,'w',encoding='utf-8').write(s);print('patch63 ok')
