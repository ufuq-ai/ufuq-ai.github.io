# 3.9 (19 ديسمبر 2026): بطلب خالد («ابي افق ياخذ و يعطي… قلت له تمام شكرا و ما قدر يرد»):
#  «اسأل أفق» يسولف: يفهم «تمام شكرا» و«حلو» و«واو» و«اي» و«لا» و«زهقان» و«ليش؟» و«وضح أكثر» و«والنجوم؟»،
#  ويرد بكلام مكتوب بأيدينا (patch181_chat.js)، ويقترح بعد كل رد سؤالًا قريبًا يجيبه إن قال الزائر «اي».
#  كل معلومة في ردوده من الموسوعة نفسها؛ لا نموذج لغوي ولا مفتاح في الموقع.
#  الاختبار: tools/tests/chat.js (محادثات كاملة + حارس: لا يسرق السوالف أي سؤال من أسئلة الاختبار وبنك الصيغ).
import os,re
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
def cut(a,b,new):
    """يستبدل كل ما بين بداية a وبداية b (b يبقى)"""
    global s
    assert s.count(a)==1,('a',a[:60]);i=s.index(a);j=s.index(b,i);assert j>i
    s=s[:i]+new+s[j:]

CHATJS=open(os.path.join(D,'patch181_chat.js'),encoding='utf-8').read().rstrip()+'\n'

# ===== الحالة =====
rep('const CHAT={name:"",last:null,turn:0,subj:null};',
    'const CHAT={name:"",last:null,turn:0,subj:null,offer:null,offerTurn:-9,seen:new Set(),asked:""}; /* 3.9: offer = السؤال الذي اقترحه أفق، seen = ما أجابه */')

# ===== السوالف =====
cut('function chatSmall(q){','const CH_ENT=',CHATJS)

# ===== المتابعة =====
rep('const CH_WHY=/^(?:و ?)?(?:ليش|ليه|لماذا|كيف|كيف يعني|يعني|وش يعني|يعني ايش|يعني كيف|مثل ايش|مثل وش|اشرح|اشرح اكثر|وضح|وضح اكثر|فصل|ما فهمت|مافهمت)$/;',
    '''const CH_WHY=/^(?:و ?)?(?:طيب )?(?:ليش|ليه|لماذا|لمه|عليش|ليش كذا|ليه كذا|ليش يعني|طيب ليش|ليش طيب|السبب|وش السبب|ايش السبب|ما السبب)(?: يا افق)?$/;
/* 3.9: «وضح أكثر» و«وش يعني كذا؟» و«ما فهمت»: يبسّط الجواب السابق من نصه، ويشرح مصطلحات القاموس التي فيه (chatExplain) */
const CH_EXPL=/^(?:و ?)?(?:طيب )?(?:كيف|كيف يعني|كيف كذا|يعني|وش يعني|يعني ايش|ايش يعني|يعني وش|يعني كيف|مثل ايش|مثل وش|مثل|مثال|عطني مثال|اعطني مثال|اشرح|اشرحها|اشرحه|اشرح اكثر|اشرح لي|اشرحها لي|اشرحه لي|وضح|وضحها|وضحه|وضح اكثر|وضح لي|وضحها لي|فصل|فصلها|فصل اكثر|ما فهمت|مافهمت|ما فهمتها|مافهمتها|ما فهمته|مافهمته|ما فهمت شي|ما وضحت|مو واضح|مب واضح|مو واضحه|صعبه|صعب|معقد|معقده|بسط|بسطها|بسطه|بسطها لي|ابسط|بشكل ابسط|بطريقه ابسط|ببساطه|اشرح ببساطه|بالعربي|بالعامي|بالعاميه|(?:وش|ايش|ما|شو) (?:يعني|معني|معناه|معنا|المقصود|القصد)(?: ب)?(?: كذا| ذا| هذا| هذي| هاذا| هذه| ذي| ذلك| الكلام| هالكلام| هالشي| ذا الشي| الجواب)?|(?:ما|وش|ايش) (?:قصدك|تقصد)(?: بكذا| بهذا| بذا)?)(?: يا افق)?$/;''')
cut('function chatFollow(q){','function chatChips(',r'''function chatFollow(q){
  const L=CHAT.last,n=chatN(q),ws=n.split(" ").filter(Boolean);
  if(!ws.length||ws.length>6)return null;
  const why=CH_WHY.test(n),expl=CH_EXPL.test(n),more=CH_MORE.test(n);
  if(!L)return why||expl||more?{first:1}:null;
  if(ws.length>5)return null;
  if(more)return {more:1};
  if(why)return {why:1};
  if(expl)return {explain:1};
  if(CH_SURE.test(n))return {sure:1};
  const rest=ws.filter(w=>!/^(?:طيب|طب|اوك|اوكي|زين|وطيب|عن|وعن|بالنسبه|يا|افق|و|وماذا|وش|ايش|وايش|ووش|حلو|تمام)$/.test(w));
  if(rest.length===1){const ne=chatEntOf(rest[0]);
    if(ne){const f=chatEntIn(L.q)||(L.e&&chatEntIn(L.e.t));
      if(f&&f.e!==ne.e){const w=f.ws.slice();w[f.i]=chatForms(ne.e)[f.f];return {q:w.join(" "),subj:{ent:ne.e,s:ne.e},lead:"فهمت أنك تسأل السؤال نفسه عن "+ne.e+":"};}
      return null;}}
  const raw=String(q).replace(/[؟?!.,،؛:]+/g," ").trim().split(/\s+/).filter(Boolean),sj=L.subj;
  if(sj&&raw.length<=4&&!raw.some(w=>chatEntOf(chatN(w)))&&((raw.length<=2&&/^و(?:كم|متي|ليش|ليه|كيف|وش|ايش|وين|اين|هل|مين|من|ماذا|لماذا)$/.test(knorm(raw[0])))||raw.some(chatPron)))
    return {q:raw.join(" ")+" "+sj.s,subj:sj,lead:"فهمت أنك تكمل سؤالك عن "+(sj.ent||"«"+sj.s+"»")+":"};
  /* 3.9: «والنجوم؟» بعد «كم عمر الشمس؟»: السؤال نفسه عن شيء ليس من الأجرام المعروفة. يُقبل فقط إن كان الجواب عنه، وإلا يُبحث عنه وحده */
  const rw=raw.filter(w=>!/^(?:طيب|طب|اوك|اوكي|زين|حلو|تمام|يا|افق)$/.test(knorm(w)));
  if(L.q&&rw.length>=1&&rw.length<=2&&/^وال../.test(knorm(rw[0]))){
    const nw=[rw[0].replace(/^و/,""),...rw.slice(1)].join(" "),nk=knorm(nw);
    if(!KSTOP.has(nk)&&!chatPron(rw[0].slice(1))&&chatWords(nw).length){
      const f=chatEntIn(L.q);let q2=null;
      if(f){const w=f.ws.slice();w[f.i]=nw;q2=w.join(" ");}
      else if(sj&&sj.s&&!sj.ent&&L.q.includes(sj.s))q2=L.q.replace(sj.s,nw);
      if(q2&&chatN(q2)!==chatN(L.q))return {q:q2,subj:{ent:"",s:nw},lead:"فهمت أنك تسأل السؤال نفسه عن «"+nw+"»:",loose:nw};}}
  return null;
}
''')
cut('function chatChips(','function localTurn(',r'''function chatChips(bubble,list,offer){if(!list||!list.length)return;const more=el("div","schips");more.style.marginTop="8px";
  list.forEach((t,i)=>{const c=el("button","schip"+(offer&&!i?" offer":""),t);c.type="button";c.onclick=()=>ask(t);more.append(c);});bubble.append(more);}
/* 3.9: أول جملة من نص (بلا علامات البصمة الخفية في العدّ) */
function chatFirst(t){const a=String(t),m=a.match(/^[\s\S]*?[.!؟?](?=\s|$)/);return (m?m[0]:a).trim();}
/* مصطلحات القاموس المذكورة في نص (الأطول أولًا، ولا يتكرر مصطلح داخل مصطلح أطول) */
const chatBare=t=>" "+knorm(t).replace(/[^\p{L}\p{N}\s]/gu," ").split(/\s+/).filter(Boolean).map(w=>w.replace(/^(?:وال|بال|فال|كال|لل|ال)(?=..)/,"")).join(" ")+" ";
function chatTerms(e,n){const txt=chatBare(e.t+" "+e.a),me=chatBare(e.t),out=[];
  KB.filter(g=>g.c==="glossary"&&g!==e).map(g=>[g,chatBare(g.t)])
    /* مصطلح من كلمة واحدة يُقبل بـ«ال» فقط: «بعد عبور أفق الحدث» ليست «العبور» (مرور كوكب أمام نجمه) */
    .filter(([g,b])=>b.length>=6&&b!==me&&txt.includes(b)&&(b.trim().includes(" ")||!knorm(g.t).startsWith("ال")||(" "+knorm(e.t+" "+e.a).replace(/[^\p{L}\p{N}\s]/gu," ")+" ").includes(" "+knorm(g.t)+" ")))
    .sort((x,y)=>y[1].length-x[1].length).forEach(([g,b])=>{if(out.length<n&&!out.some(o=>chatBare(o.t).includes(b)))out.push(g);});
  return out;}
/* «وضح أكثر»: الخلاصة من أول جملة، ومعاني المصطلحات من القاموس، ثم أسئلة قريبة. كلها نصوص الموسوعة كما هي */
function chatExplain(bubble,L,lead,head){
  const e=L.e,tm=chatTerms(e,2),first=chatFirst(e.a);
  bubble.classList.remove("thinking");bubble.replaceChildren();
  if(lead)bubble.append(el("p","lead",lead));
  bubble.append(el("p",null,head||(tm.length?"خلّني أبسّطها لك:":chV("expl",["هذا أبسط ما عندي عنها:","باختصار:"]))));
  const b=el("p");if(tm.length||head)b.append(el("strong",null,"الخلاصة: "));b.append(first);bubble.append(b);
  tm.forEach(g=>{const p=el("p","ch-term");p.append(el("strong",null,"«"+g.t+"»")," تعني: "+chatFirst(g.a));bubble.append(p);});
  const nx=chatNext(3);if(nx.length){CHAT.offer=nx[0];CHAT.offerTurn=CHAT.turn;}
  bubble.append(el("p",null,(e.src?"والتفاصيل كلها في مصدرها («"+e.src+"») تحت جوابي السابق. ":"")+(nx.length?"وهذه أسئلة قريبة قد توضّحها أكثر:":"")));
  chatChips(bubble,nx.map(x=>x.t),1);askCount("chat");}
/* «زهقان» و«عطني معلومة»: معلومة من الموسوعة لم تُعرض بعد، من التي لها تعليق في «وضع المزح» (أطرف ما فيها) */
function chatFact(){const pool=KB.filter(e=>e.c!=="glossary"&&e.id!=="K187"&&!CHAT.seen.has(e.id)&&(typeof FUN==="object"&&FUN[e.id]));
  const p=pool.length?pool:KB.filter(e=>e.c!=="glossary"&&!CHAT.seen.has(e.id));if(!p.length)return KB[0];
  return p[((CH_V.factI=(CH_V.factI||0)+1)*37+chatAge())%p.length];}
''')
cut('function localTurn(bubble,q){','/* بيضة «November 2011»: ترند',r'''function localTurn(bubble,q){
  CHAT.turn++;
  const say=(lead,text,chips,ev,offer)=>{bubble.classList.remove("thinking");bubble.replaceChildren();if(lead)bubble.append(el("p","lead",lead));bubble.append(el("p",null,text));chatChips(bubble,chips,offer);askCount(ev||"chat");};
  const sm=chatSmall(q);
  if(sm&&sm.reply){say("",sm.reply,sm.chips,null,sm.offer);return;}
  /* «اي» بعد سؤال اقترحه أفق: يجيبه */
  if(sm&&sm.act==="yes"){const o=CHAT.offer;CHAT.offer=null;CHAT.subj=chatSubj(o.t);answerLocal(bubble,searchKB(o.t),o.t,null,chV("yes",["تفضّل 👇","حاضر! 👇","بكل سرور 👇"]));return;}
  /* «معلومة ثانية» و«زيدني» بعد معلومة «زهقان»: معلومة أخرى */
  if(sm&&sm.act==="fact"||CHAT.factTurn===CHAT.turn-1&&CH_MORE.test(chatN(q))){const e=chatFact();CHAT.factTurn=CHAT.turn;CHAT.offer=null;CHAT.subj=chatSubj(e.t);
    answerLocal(bubble,searchKB(e.t),e.t,null,chV("fact",["عندي لك معلومة 🎲","خذ هذه، وقل لي رأيك 👇","هل كنت تعرف هذه؟ 🤔"]));return;}
  const lead=sm&&sm.lead||"",qq=sm&&sm.rest||q,f=chatFollow(qq),L=CHAT.last;
  const prev=()=>{const has=L.rel.length>0;return {lt:"«"+L.e.t.replace(/[؟?]+$/,"")+"»",has,chips:has?L.rel.map(e=>e.t):chatNext(3).map(e=>e.t)};};
  const all=({lt,has})=>"جوابي السابق فيه كل ما في الموسوعة الآن عن "+lt+(L.e.url?"، وتجد تفاصيل أكثر في مصدره":"")+". "+(has?"وهذه معلومات قريبة قد تفيدك:":"وجرّب سؤالًا آخر، مثل:");
  if(f&&f.first){const o=chatOffer("first");say(lead,"اسألني أولًا عن شيء في الفضاء، وبعدها أشرح لك وأزيدك 😄 "+(o.text||""),o.chips,null,o.offer);return;}
  if(f&&!f.q){
    if(!L.e){say(lead,f.sure?"بحثت في كل معلومات الموسوعة، ولم أجد فيها جواب سؤالك السابق بعد. وأفضّل أن أقول «لا أعرف» على أن أخمّن.":"لم أجد جواب سؤالك السابق في الموسوعة بعد. اسألني عن شيء آخر، مثل:",f.sure?[]:chatPicks(3));return;}
    const P=prev();
    if(f.more)say(lead,P.has?"هذه معلومات أخرى قريبة من "+P.lt+":":"لا أعرف عن "+P.lt+" أكثر مما في جوابي السابق. اسألني عن شيء آخر، مثل:",P.chips);
    else if(f.explain)chatExplain(bubble,L,lead);
    else if(f.why)chatExplain(bubble,L,lead,"الموسوعة لا تذكر عن "+P.lt+" سببًا أبعد مما في جوابي. لكن خلّني أبسّطه لك:");
    else say(lead,"هذا نص "+(L.e.c==="glossary"?"القاموس":"الموسوعة")+" كما هو"+(L.e.src?"، ومصدره («"+L.e.src+"») مذكور تحت الجواب، فافتحه وتأكد بنفسك.":"."),[]);
    return;}
  if(f){const h2=searchKB(f.q),pk=kbPick(h2),ld=(lead?lead+" ":"")+f.lead;
    /* «والنجوم؟»: إن لم يكن الجواب عن الشيء الجديد، يُسأل عنه وحده كأنه سؤال جديد */
    if(f.loose&&!(pk&&pk.e!==(L&&L.e)&&chatAbout(pk.e,f.subj)&&!kbOff(h2))){CHAT.subj=chatSubj(f.loose);answerLocal(bubble,searchKB(f.loose),f.loose,null,lead);return;}
    CHAT.subj=f.subj;
    if(pk&&L.e&&pk.e===L.e){const P=prev();say(ld,all(P),P.chips);return;}
    if((pk&&!chatAbout(pk.e,f.subj))||kbOff(h2)){const ab=h2.filter(h=>chatAbout(h.e,f.subj)).slice(0,3).map(h=>h.e.t);CHAT.last={e:null,q:f.q,rel:[],subj:f.subj,no:1};
      say(ld,"لم أجد في الموسوعة جوابًا عن هذا بعد."+(ab.length?" وهذه معلومات عن "+(f.subj.ent||"«"+f.subj.s+"»")+":":" جرّب سؤالًا آخر، مثل:"),ab.length?ab:chatPicks(2),"decline");return;}
    answerLocal(bubble,h2,f.q,null,ld);return;}
  CHAT.subj=chatSubj(qq.replace(GLOSS_TAIL,""));
  answerLocal(bubble,searchKB(qq.replace(GLOSS_TAIL,"")),qq,null,lead);
}
''')

# ===== بعد كل جواب: سؤالان قريبان على الأقل، ولا يُقترح ما أجابه =====
rep('''    const rel=good.filter(h=>h!==pick&&h.score>=pick.score*.5).sort((x,y)=>(y.e.c===e.c)-(x.e.c===e.c)||y.score-x.score).slice(0,3);''',
    '''    const rel=good.filter(h=>h!==pick&&h.score>=pick.score*.5&&!CHAT.seen.has(h.e.id)).sort((x,y)=>(y.e.c===e.c)-(x.e.c===e.c)||y.score-x.score).slice(0,3);
    /* 3.9: إن قلّت الاقتراحات أكملها من جارات المعلومة في قسمها (المعلومات المتجاورة في الموسوعة عن الموضوع نفسه غالبًا) */
    if(rel.length<2){const sib=KB.filter(x=>x.c===e.c),i=sib.indexOf(e);
      for(let d=1;rel.length<2&&d<8;d++)[sib[i+d],sib[i-d]].forEach(x=>{if(rel.length<2&&x&&x!==e&&x.t.length<=70&&!CHAT.seen.has(x.id)&&!rel.some(h=>h.e===x))rel.push({e:x,score:0});});}''')
rep('''    CHAT.last={e,q,rel:rel.map(h=>h.e),subj:CHAT.subj};''',
    '''    CHAT.last={e,q,rel:rel.map(h=>h.e),subj:CHAT.subj};CHAT.seen.add(e.id);CHAT.offer=null;''')

# ===== الحركة: رد السوالف لا «يبحث في 429 معلومة» =====
rep('''    const steps=["يقرأ سؤالك","يبحث في "+arN(KB.length,W_INFO),"يرتّب أقرب ما وجد"],per=(650+Math.min(650,q.length*9))/steps.length;''',
    '''    const small=typeof chatIsSmall==="function"&&chatIsSmall(q),steps=small?["يكتب"]:["يقرأ سؤالك","يبحث في "+arN(KB.length,W_INFO),"يرتّب أقرب ما وجد"],per=small?420:(650+Math.min(650,q.length*9))/steps.length;''')

# ===== التنسيق =====
rep('.msg .schip{min-height:44px;padding:8px 14px}',
    '''.msg .schip{min-height:44px;padding:8px 14px}
/* 3.9: السؤال الذي يقترحه أفق في سوالفه (تجيبه «اي») */
.msg .schip.offer{border-color:var(--sky-accent);background:color-mix(in srgb,var(--sky-accent) 12%,transparent);font-weight:600}
.msg .schip.offer::before{content:"✦ ";color:var(--sky-accent)}
.msg .ch-term{border-inline-start:3px solid var(--sky-accent);padding-inline-start:10px;margin:8px 0}''')

# ===== الإصدار =====
rep('<small class="ver">الإصدار 3.8 · آخر تحديث 19 ديسمبر 2026</small>','<small class="ver">الإصدار 3.9 · آخر تحديث 19 ديسمبر 2026</small>')
rep('const CHANGELOG=[\n','''const CHANGELOG=[
 {v:"3.9",date:"2026-12-19",title:"«اسأل أفق» يسولف",items:["«اسأل أفق» صار يرد على الكلام العادي: «تمام شكرًا» و«حلو» و«واو» و«كيفك» و«مع السلامة»، ويقترح عليك بعدها سؤالًا قريبًا مما سألت عنه، فإن قلت «اي» أجابك عنه، وإن قلت «لا» ترك لك الاختيار.","وصار يكمل معك: «ليش؟» و«وضح أكثر» و«وش يعني كذا؟» تبسّط جوابه السابق وتشرح المصطلحات التي فيه من القاموس، و«والنجوم؟» بعد «كم عمر الشمس؟» تسأل السؤال نفسه عن النجوم.","وإن قلت «زهقان» أو «عطني معلومة» أعطاك معلومة من الموسوعة لم تقرأها بعد. وكل ما يقوله من الموسوعة نفسها، وسؤالك لا يخرج من جهازك."]},
''')
open(P,'w',encoding='utf-8').write(s)
print('patch181 OK')
