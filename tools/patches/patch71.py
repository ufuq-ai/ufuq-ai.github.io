# 1.5: بيضة سادسة لهولو نايت، منفصلة عن سلكسونغ (طلب خالد)، ومعلومة K319.
#  هولو نايت مملكة حشرات (هالونست): في «تشريح الصاروخ» اضغط الحمولة (الكبسولة أو الغطاء الواقي) 5 مرات
#  ← حشرة صغيرة تطير، ثم: ذباب الفاكهة أول الحيوانات التي أُرسلت إلى الفضاء، على صواريخ «في-2» (K319، ناسا).
#  وبيضة القاموس صارت لسلكسونغ وحدها (Silksong أو هورنت).
import os,json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes','eggs_1_5.json')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
c=[x for x in json.load(open(N,encoding='utf-8'))['entries'] if x['id']=='K319'][0]
assert '\n["K319", ' not in s,'already applied'
i=s.index('\n["K318", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+'\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+','+s[j:]
rep('''Object.assign(SRC,{"K315":''','''Object.assign(SRC,{"K319": ["'''+c['url']+'''", "ناسا"], "K315":''')
assert len(c['a'])<=700
# سلكسونغ وحدها في القاموس
rep('''/silksong|سلكسونغ|سيلكسونغ|سلكسونج|سيلك سونغ|hornet|هورنت|hollow\\s*knight|هولو\\s*نايت/''','''/silksong|سلكسونغ|سيلكسونغ|سلكسونج|سيلك سونغ|hornet|هورنت/''')
rep('''kick:"مفاجأة مخفية · هولو نايت وسلكسونغ"''','''kick:"مفاجأة مخفية · سلكسونغ"''')
rep('''/* 1) هولو نايت وسلكسونغ: في بحث «القاموس» */''','''/* 1) سلكسونغ: في بحث «القاموس» */''')
rep('''const EGG_EV={silk:"بيضة: سلكسونغ",''','''const EGG_EV={hk:"بيضة: هولو نايت",silk:"بيضة: سلكسونغ",''')
rep('''/* 2) آليات القتل: بطاقة المريخ 5 مرات في «المجموعة الشمسية الآن» */''','''/* 6) هولو نايت: الحمولة 5 مرات في «تشريح الصاروخ» */
const EGG_BUG='<svg width="60" height="44" viewBox="0 0 60 44"><ellipse cx="22" cy="12" rx="12" ry="7" fill="#c9c3e6" opacity=".55" transform="rotate(-20 22 12)"/><ellipse cx="38" cy="12" rx="12" ry="7" fill="#c9c3e6" opacity=".55" transform="rotate(20 38 12)"/><ellipse cx="30" cy="26" rx="7" ry="11" fill="#8d7fd0"/><circle cx="30" cy="14" r="5" fill="#5a37c9"/><circle cx="27.5" cy="13" r="1.8" fill="#ff8a5c"/><circle cx="32.5" cy="13" r="1.8" fill="#ff8a5c"/><path d="M24 24l-8 4M24 29l-8 5M36 24l8 4M36 29l8 5" stroke="#c9c3e6" stroke-width="1.3"/></svg>';
function eggHK(){const go=()=>eggShow("hk",{kick:"مفاجأة مخفية · هولو نايت",title:"أول رواد الفضاء… حشرات!",wink:"قبل مملكة هالونست بزمن طويل، كانت الحشرات تسافر إلى الفضاء…",
    text:"تقول ناسا إن ذباب الفاكهة كان أول الحيوانات التي أُرسلت إلى الفضاء: حملته صواريخ «في-2» بين 1946 و1948. وما زال العلماء يدرسونه في الفضاء حتى اليوم.",
    ids:[["K319","اقرأ المعلومة ←"]],art:EGG_BUG});
  if(eggStill()){go();return;}const f=el("div","egg-fly");f.setAttribute("aria-hidden","true");f.innerHTML=EGG_BUG;document.body.append(f);setTimeout(()=>{f.remove();go();},1500);}
/* 2) آليات القتل: بطاقة المريخ 5 مرات في «المجموعة الشمسية الآن» */''')
rep('''  function pick(id){sel=sel===id?null:id;paint();''','''  function pick(id){if((id==="dragon"||id==="fairing")&&eggTap("hk",5,4000))eggHK();sel=sel===id?null:id;paint();''')
open(P,'w',encoding='utf-8').write(s);print('patch71 ok')
