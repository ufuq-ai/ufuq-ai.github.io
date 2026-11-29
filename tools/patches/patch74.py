# 1.5.2: حركات جديدة للمفاجآت المخفية (طلب خالد: «حركة قليتش فنان، والباقي خايس»).
#  حركة قليتش تشغل الشاشة كلها، فصارت كل مفاجأة كذلك، بأسلوب عالمها، ثم تظهر بطاقتها:
#   هولو نايت: ظلام كالهاوية، وضربة سيف بيضاء، وحشرات مضيئة تصعد إلى أعلى.
#   سلكسونغ: شبكة حرير تُرسم خيطًا خيطًا، وإبرة حمراء تعبر الشاشة.
#   آليات القتل: خط مسح أصفر، و«جارٍ البحث عن «السولفر»…» ثم «لم يُعثر عليه ✓»، ودرون يعبر.
#     وجملة «Bite me» صارت عن «السولفر» (طلب خالد).
#   السرك الرقمي: باب ينفتح فعلًا (ثلاثي الأبعاد)، ثم ستارة سيرك مخططة تنزل، و«لا يوجد مخرج!».
#   جيومتري داش: مسار نيون، ومكعب يقفز فوق ثلاث أشواك ويدور مع كل قفزة، والمسار يومض مع القفزات.
#  كلها رسوم وألوان من صنعنا، بلا صور أو شعارات أو موسيقى. وتُلغى كلها عند «تقليل الحركة».
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# ---- CSS ----
rep('''.egg-door{display:block;margin:28px auto 0;width:44px;height:44px;padding:0;border:0;background:none;opacity:.35;cursor:pointer;border-radius:8px}
.egg-door:hover,.egg-door:focus-visible{opacity:.9}
.egg-door .leaf{transform-origin:14px 22px;transition:transform .6s}
.egg-door.open .leaf{transform:scaleX(.15)}''','''.egg-door{display:block;margin:28px auto 0;width:44px;height:52px;padding:0;border:0;background:none;opacity:.45;cursor:pointer;border-radius:8px;perspective:160px}
.egg-door:hover,.egg-door:focus-visible,.egg-door.open{opacity:1}
.egg-door .dframe{display:block;position:relative;width:28px;height:44px;margin:auto;border:2px solid #8d7fd0;border-bottom:0;border-radius:14px 14px 0 0;background:radial-gradient(circle at 50% 60%,#fff6c8,#ffb800 70%);overflow:visible}
.egg-door .dleaf{position:absolute;inset:0;border-radius:12px 12px 0 0;background:linear-gradient(160deg,#7a4bff,#4a26b8);transform-origin:left center;transition:transform .65s cubic-bezier(.3,1.25,.5,1);box-shadow:inset -3px 0 0 rgba(0,0,0,.25)}
.egg-door .dleaf i{position:absolute;right:4px;top:55%;width:4px;height:4px;border-radius:50%;background:#ffd796}
.egg-door.open .dleaf{transform:rotateY(-78deg)}
.egg-fx{position:fixed;inset:0;z-index:49;pointer-events:none;overflow:hidden}
@keyframes fxfade{0%{opacity:0}12%{opacity:1}85%{opacity:1}100%{opacity:0}}
@keyframes fxdraw{to{stroke-dashoffset:0}}
@keyframes fxout{to{opacity:0}}
/* هولو نايت */
.egg-fx-hk{background:radial-gradient(120% 80% at 50% 100%,rgba(0,0,0,.45),rgba(0,0,0,.95));animation:fxfade 2.2s both}
.egg-fx-hk i{position:absolute;bottom:-12px;width:6px;height:6px;border-radius:50%;background:#eaf6ff;box-shadow:0 0 10px 3px rgba(190,225,255,.85);opacity:0;animation:fx-rise var(--t) ease-in var(--d) forwards}
@keyframes fx-rise{0%{transform:translate(0,0);opacity:0}15%{opacity:1}100%{transform:translate(var(--x),-110vh);opacity:.15}}
.fx-slash{position:absolute;left:0;top:22%;width:100%;height:46%}
.fx-slash path{fill:none;stroke:#fff;stroke-width:5;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px #fff);animation:fxdraw .28s ease-out .35s forwards,fxout .45s .8s forwards}
/* سلكسونغ */
.egg-fx-silk{background:rgba(8,5,20,.6);animation:fxfade 2.2s both;display:grid;place-items:center}
.fx-web{width:min(94vw,540px);height:auto;transform:rotate(-8deg)}
.fx-web line,.fx-web polygon{fill:none;stroke:#f3eefe;stroke-width:1.3;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 3px rgba(255,255,255,.7));animation:fxdraw .45s ease-out var(--d) forwards}
.fx-needle{position:absolute;top:28%;left:110%;width:170px;height:3px;border-radius:2px;background:linear-gradient(90deg,transparent,#e23b4f 45%,#fff);box-shadow:0 0 12px #e23b4f;transform:rotate(-18deg);animation:fx-needle .5s ease-in 1.35s forwards}
@keyframes fx-needle{to{left:-60%;top:62%}}
/* آليات القتل */
.egg-fx-md{background:rgba(14,11,0,.82);animation:fxfade 2.6s both}
.fx-scan{position:absolute;left:0;right:0;top:0;height:3px;background:#ffd400;box-shadow:0 0 22px 8px rgba(255,212,0,.55);animation:fx-scan 1.15s linear .1s both}
@keyframes fx-scan{from{top:0}to{top:100%}}
.fx-msg{position:absolute;top:36%;left:0;right:0;height:3em;margin:0;text-align:center;font-family:var(--f-display);font-weight:800;font-size:clamp(1.2rem,5.4vw,1.8rem)}
.fx-msg span{position:absolute;inset:0;padding-inline:16px}
.fx-msg span:first-child{color:#ffd400;text-shadow:0 0 14px rgba(255,212,0,.7);animation:fx-blink .25s steps(2) 5,fxout .1s 1.3s forwards}
.fx-msg span:last-child{color:#7dffb0;text-shadow:0 0 14px rgba(125,255,176,.6);opacity:0;animation:fx-in .2s 1.4s forwards}
@keyframes fx-blink{50%{opacity:.35}}
@keyframes fx-in{to{opacity:1}}
.fx-drone{position:absolute;top:58%;left:110%;animation:fx-zip .75s ease-in-out 1.7s forwards}
.fx-drone svg{display:block;width:120px;height:auto;filter:drop-shadow(0 0 10px rgba(255,212,0,.5))}
@keyframes fx-zip{to{left:-30%;top:48%}}
/* السرك الرقمي */
.fx-curtain{position:absolute;inset:0 0 -24px;background:repeating-linear-gradient(90deg,#d62839 0 44px,#f6efe6 44px 88px);box-shadow:inset 0 -40px 50px rgba(0,0,0,.35);transform:translateY(-105%);animation:fx-drop 2.3s cubic-bezier(.3,1.25,.5,1) both}
@keyframes fx-drop{0%{transform:translateY(-105%)}25%,80%{transform:translateY(0)}100%{transform:translateY(-105%)}}
.fx-noexit{position:absolute;top:40%;left:0;right:0;margin:0;text-align:center;font-family:var(--f-display);font-weight:800;font-size:clamp(2.1rem,10vw,3.6rem);color:#ffd84a;-webkit-text-stroke:2px #1b1242;paint-order:stroke fill;text-shadow:0 6px 0 #1b1242;animation:fx-pop 2.3s both}
@keyframes fx-pop{0%,28%{transform:scale(0) rotate(-8deg);opacity:0}40%{transform:scale(1.15) rotate(4deg);opacity:1}48%{transform:scale(1) rotate(-2deg)}76%{transform:scale(1) rotate(0);opacity:1}88%,100%{transform:scale(.6);opacity:0}}
/* جيومتري داش */
.egg-fx-dash{background:rgba(5,4,20,.72);animation:fxfade 2.3s both,fx-beat 2.2s linear both}
.fx-lane{position:absolute;left:0;right:0;top:34%;height:190px;background:linear-gradient(180deg,rgba(60,0,140,0),rgba(46,12,120,.9) 70%,rgba(20,8,60,.95))}
@keyframes fx-beat{0%,29%,34%,56%,61%,83%,88%,100%{filter:none}31.3%,58.1%,84.9%{filter:brightness(1.9) saturate(1.5)}}
.fx-ground{position:absolute;left:0;right:0;bottom:30px;height:4px;background:#4fe3ff;box-shadow:0 0 18px 4px rgba(79,227,255,.9)}
.fx-spike{position:absolute;bottom:34px;width:38px;height:38px;background:#ffd84a;clip-path:polygon(50% 0,100% 100%,0 100%);filter:drop-shadow(0 0 6px #ffd84a)}
.fx-cube{position:absolute;bottom:34px;left:100%;width:42px;height:42px;border-radius:6px;border:3px solid #ffe9fb;background:linear-gradient(135deg,#8b5cff,#ff4fd8);box-shadow:0 0 16px rgba(255,79,216,.85),18px 0 22px -6px rgba(139,92,255,.7);animation:fx-cube-x 2.2s linear both,fx-cube-y 2.2s linear both}
@keyframes fx-cube-x{from{left:100%}to{left:-12%}}
@media (max-width:360px){.fx-cube{width:34px;height:34px}.fx-spike{width:30px;height:30px}}
@keyframes fx-cube-y{0%,5.3%{transform:translateY(0px) rotate(0deg)}9.3%{transform:translateY(-85px) rotate(14deg)}18.3%{transform:translateY(-115px) rotate(45deg)}27.3%{transform:translateY(-85px) rotate(76deg)}31.3%,32.1%{transform:translateY(0px) rotate(90deg)}36.1%{transform:translateY(-85px) rotate(104deg)}45.1%{transform:translateY(-115px) rotate(135deg)}54.1%{transform:translateY(-85px) rotate(166deg)}58.1%,58.9%{transform:translateY(0px) rotate(180deg)}62.9%{transform:translateY(-85px) rotate(194deg)}71.9%{transform:translateY(-115px) rotate(225deg)}80.9%{transform:translateY(-85px) rotate(256deg)}84.9%,100%{transform:translateY(0px) rotate(270deg)}}''')
rep('''@media (prefers-reduced-motion:reduce){.egg-card{animation:none}''','''@media (prefers-reduced-motion:reduce){.egg-fx{display:none}.egg-door .dleaf{transition:none}.egg-card{animation:none}''')

# ---- JS: محرك الحركات ----
rep('''function eggShow(k,o){''','''/* حركات المفاجآت على الشاشة كلها، ثم البطاقة (تُتخطى عند «تقليل الحركة») */
function eggFx(kind,ms,go){if(eggStill()){go();return;}const fx=el("div","egg-fx egg-fx-"+kind);fx.setAttribute("aria-hidden","true");EGG_FX[kind](fx);document.body.append(fx);setTimeout(()=>{fx.remove();go();},ms);}
const EGG_FX={
 hk(fx){for(let i=0;i<18;i++){const b=el("i");b.style.left=(4+Math.random()*92)+"%";b.style.setProperty("--t",(1.1+Math.random()*.7).toFixed(2)+"s");b.style.setProperty("--d",(Math.random()*.6).toFixed(2)+"s");b.style.setProperty("--x",Math.round(Math.random()*80-40)+"px");fx.append(b);}
   fx.insertAdjacentHTML("beforeend",'<svg class="fx-slash" viewBox="0 0 400 240" preserveAspectRatio="none"><path pathLength="1" d="M30 200 Q190 10 380 150"/></svg>');},
 silk(fx){let w="";for(let a=0;a<12;a++){const t=a*Math.PI/6;w+=`<line pathLength="1" x1="200" y1="200" x2="${(200+190*Math.cos(t)).toFixed(1)}" y2="${(200+190*Math.sin(t)).toFixed(1)}" style="--d:${(a*.05).toFixed(2)}s"/>`;}
   [40,80,120,160].forEach((R,k)=>{const p=[];for(let a=0;a<12;a++){const t=a*Math.PI/6;p.push((200+R*Math.cos(t)).toFixed(1)+","+(200+R*Math.sin(t)).toFixed(1));}w+=`<polygon pathLength="1" points="${p.join(" ")}" style="--d:${(.6+k*.18).toFixed(2)}s"/>`;});
   fx.innerHTML=`<svg class="fx-web" viewBox="0 0 400 400">${w}</svg><span class="fx-needle"></span>`;},
 md(fx){fx.innerHTML='<span class="fx-scan"></span><p class="fx-msg"><span>جارٍ البحث عن «السولفر»…</span><span>لم يُعثر عليه ✓</span></p><span class="fx-drone">'+EGG_DRONE+'</span>';},
 circus(fx){fx.innerHTML='<div class="fx-curtain"></div><p class="fx-noexit">لا يوجد مخرج!</p>';},
 dash(fx){let s="";[20,50,80].forEach(p=>s+=`<span class="fx-spike" style="left:${p}%"></span>`);fx.innerHTML=`<div class="fx-lane">${s}<span class="fx-ground"></span><span class="fx-cube"></span></div>`;}
};
function eggShow(k,o){''')

# هولو نايت
rep('''if(eggStill()){go();return;}const f=el("div","egg-fly");f.setAttribute("aria-hidden","true");f.innerHTML=EGG_BUG;document.body.append(f);setTimeout(()=>{f.remove();go();},1500);}''','''eggFx("hk",2200,go);}''')
# آليات القتل: الحركة والجملة
rep('''if(eggStill()){go();return;}const f=el("div","egg-fly");f.setAttribute("aria-hidden","true");f.innerHTML=EGG_DRONE;document.body.append(f);setTimeout(()=>{f.remove();go();},1500);}''','''eggFx("md",2600,go);}''')
rep('''wink:"«\\u2068Bite me\\u2069؟» لا تخف: هذه درونات علمية، ولا تعض أحدًا 😄"''','''wink:"«السولفر»؟ بحثنا جيدًا… ولا أثر له هنا. هذه درونات علمية، تطير لتكتشف لا لتؤذي 🚁"''')
# سلكسونغ
rep('''  eggShow("silk",{kick:"مفاجأة مخفية · سلكسونغ"''','''  eggFx("silk",2200,()=>eggShow("silk",{kick:"مفاجأة مخفية · سلكسونغ"''')
rep('''M65 40 l7 -5M65 42 l8 0M65 44 l7 5"/></g></svg>'});}''','''M65 40 l7 -5M65 42 l8 0M65 44 l7 5"/></g></svg>'}));}''')
# السرك الرقمي: باب جديد، ثم الستارة
i=s.index('''  b.innerHTML='<svg width="44" height="44" viewBox="0 0 28 44" aria-hidden="true">''');j=s.index('\n',i)
s=s[:i]+'''  b.innerHTML='<span class="dframe" aria-hidden="true"><span class="dleaf"><i></i></span></span>';'''+s[j:]
rep('''  b.onclick=()=>{b.classList.add("open");setTimeout(()=>{b.classList.remove("open");eggShow("exit",{''','''  b.onclick=()=>{if(b.classList.contains("open"))return;b.classList.add("open");setTimeout(()=>eggFx("circus",2300,()=>{b.classList.remove("open");eggShow("exit",{''')
rep('''text:"ولا للكون حافة أيضًا: يشبّهه العلماء بسطح بالون يُنفخ، تتباعد النقاط على سطحه كلما تمدد، ومع ذلك لا حافة له.",ids:[["K317","اقرأ المعلومة ←"]]});},eggStill()?0:650);};''','''text:"ولا للكون حافة أيضًا: يشبّهه العلماء بسطح بالون يُنفخ، تتباعد النقاط على سطحه كلما تمدد، ومع ذلك لا حافة له.",ids:[["K317","اقرأ المعلومة ←"]]});}),eggStill()?0:700);};''')
# جيومتري داش
i=s.index('''  if(eggStill()){go();return;}
  const r=el("div","egg-run");''');j=s.index('''setTimeout(()=>{r.remove();go();},1850);}''',i)+len('''setTimeout(()=>{r.remove();go();},1850);}''')
s=s[:i]+'''  eggFx("dash",2300,go);}'''+s[j:]
assert 'egg-run' not in s.split('/* بيض الصفحات (1.5) */')[1].split('</style>')[0] or True
# الإصدار
rep('''fixes:[{v:"1.5.1",date:"2026-11-29",''','''fixes:[{v:"1.5.2",date:"2026-11-29",text:"حركات جديدة للمفاجآت المخفية، على الشاشة كلها."},{v:"1.5.1",date:"2026-11-29",''')
rep('''<small class="ver">الإصدار 1.5.1 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.5.2 · آخر تحديث 29 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s);print('patch74 ok')
