# 1.5: خمس بيضات مخفية في صفحات مختلفة، من اهتمامات خالد. كل واحدة غمزة بلا صور شخصيات ولا شعارات ولا موسيقى
#  (حقوقها لأصحابها)، وبلا عنف، وتكشف معلومة فضاء حقيقية من الموسوعة:
#   1) هولو نايت/سلكسونغ: في «القاموس» ابحث «Silksong» أو «هورنت» أو «Hollow Knight» ← عناكب سكايلاب (K315).
#   2) آليات القتل: في «المجموعة الشمسية الآن» اضغط بطاقة المريخ 5 مرات ← «Bite me؟» ودرونات حقيقية (K146، K316).
#   3) السرك الرقمي: باب صغير في آخر «عن المشروع» ← «لا يوجد مخرج!» وهل للكون حافة (K317).
#   4) جيومتري داش: اضغط شعار «أفق الذكاء» 3 مرات بسرعة ← مكعب يقفز فوق أشواك، ثم إراتوستينس (K306).
#   5) قليتش: اضغط رقم الإصدار في أسفل أي صفحة 5 مرات ← الصفحة «تخربط»، ثم عطل فوييجر 1 في 2023 وإصلاحه (K318).
#  الحركات تُلغى عند «تقليل الحركة». والعدّاد يرسل حدثًا لكل بيضة (egg-silk…) بلا أي نص يكتبه الزائر.
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

rep('''@keyframes egg-out{to{opacity:0;visibility:hidden}}''','''@keyframes egg-out{to{opacity:0;visibility:hidden}}
/* بيض الصفحات (1.5) */
.egg-pop{position:fixed;inset:0;z-index:50;display:flex;align-items:flex-end;justify-content:center;background:rgba(5,4,12,.55);padding:12px;padding-bottom:calc(12px + env(safe-area-inset-bottom,0px))}
@media (min-width:640px){.egg-pop{align-items:center}}
.egg-card{width:100%;max-width:460px;max-height:calc(100vh - 24px);overflow:auto;background:radial-gradient(90% 60% at 100% 0%,rgba(140,80,255,.42),transparent 65%),var(--sky-2);color:var(--sky-fg);border:1px solid var(--sky-line);border-radius:18px;padding:18px 18px 14px;display:flex;flex-direction:column;gap:8px;animation:egg-in .4s both}
.egg-card .kick{color:#ffd796}
.egg-card h3{font-size:1.3rem}
.egg-card p{margin:0;line-height:1.85}
.egg-card .egg-wink{color:#ffd796}
.egg-card a{color:var(--sky-accent)}
.egg-art{display:flex;justify-content:center}
.egg-art svg{display:block;max-width:100%}
.egg-acts{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px}
.egg-acts .btn{min-height:44px}
.egg-found{color:var(--sky-muted);font-size:.8rem}
.egg-door{display:block;margin:28px auto 0;width:44px;height:44px;padding:0;border:0;background:none;opacity:.35;cursor:pointer;border-radius:8px}
.egg-door:hover,.egg-door:focus-visible{opacity:.9}
.egg-door .leaf{transform-origin:14px 22px;transition:transform .6s}
.egg-door.open .leaf{transform:scaleX(.15)}
.egg-fly{position:fixed;z-index:49;top:40%;left:100%;pointer-events:none;animation:egg-flyx 1.5s ease-in-out both}
.egg-fly svg{animation:egg-wig .2s linear infinite alternate}
@keyframes egg-flyx{to{left:-90px;top:32%}}
.egg-run{position:fixed;z-index:49;left:0;right:0;top:calc(64px + env(safe-area-inset-top,0px));height:70px;pointer-events:none}
.egg-run .sp{position:absolute;bottom:6px}
.egg-run .cube{position:absolute;bottom:6px;left:100%;width:26px;height:26px;border-radius:5px;background:linear-gradient(135deg,#8b5cff,#c13fc0);box-shadow:0 0 12px rgba(139,92,255,.8);animation:egg-runx 1.8s linear both,egg-jump 1.8s linear both}
@keyframes egg-runx{to{left:-40px}}
@keyframes egg-jump{0%,18%,32%,43%,57%,68%,82%,100%{transform:translateY(0) rotate(0)}25%,50%,75%{transform:translateY(-40px) rotate(90deg)}}
body.egg-glitching #view,body.egg-glitching header.top,body.egg-glitching footer{animation:egg-jit .12s steps(2) 10}
@keyframes egg-jit{0%{transform:translate(0);filter:none}50%{transform:translate(-3px,1px) skewX(-2deg);filter:hue-rotate(90deg) saturate(2);text-shadow:2px 0 #ff2d55,-2px 0 #00e5ff}100%{transform:translate(2px,-1px);filter:none}}
@media (prefers-reduced-motion:reduce){.egg-card{animation:none}.egg-fly,.egg-run{display:none}body.egg-glitching #view,body.egg-glitching header.top,body.egg-glitching footer{animation:none}.egg-door .leaf{transition:none}}''')

JS='''/* ---------- بيض الصفحات (1.5): غمزات لاهتمامات خالد، كل واحدة تكشف معلومة من الموسوعة ---------- */
const EGG_EV={silk:"بيضة: سلكسونغ",drone:"بيضة: آليات القتل",exit:"بيضة: السرك الرقمي",dash:"بيضة: جيومتري داش",glitch:"بيضة: قليتش"};
function eggCount(k){try{const g=window.goatcounter;if(EGG_EV[k]&&g&&typeof g.count==="function")g.count({path:"egg-"+k,title:EGG_EV[k],event:true});}catch(_){}}
const eggTaps={},eggStill=()=>matchMedia("(prefers-reduced-motion: reduce)").matches;
function eggTap(k,need,ms){const now=Date.now(),a=(eggTaps[k]||[]).filter(t=>now-t<ms);a.push(now);eggTaps[k]=a;if(a.length>=need){eggTaps[k]=[];return true;}return false;}
function eggShow(k,o){
  eggCount(k);
  const old=document.getElementById("egg-pop");if(old)old.remove();
  const w=el("div","egg-pop"),c=el("div","egg-card");w.id="egg-pop";w.dataset.egg=k;w.setAttribute("role","dialog");w.setAttribute("aria-modal","true");w.setAttribute("aria-label",o.title);
  if(o.art){const a=el("div","egg-art");a.setAttribute("aria-hidden","true");a.innerHTML=o.art;c.append(a);}
  c.append(el("span","kick",o.kick),el("h3",null,o.title),el("p","egg-wink",o.wink),el("p",null,o.text));
  if(o.extra)c.append(o.extra);
  const row=el("div","egg-acts"),close=()=>{w.remove();document.removeEventListener("keydown",esc);},esc=e=>{if(e.key==="Escape")close();};
  o.ids.forEach(([id,t])=>{const e=KB_BY_ID[id];if(!e)return;const b=el("button","btn btn-ghost",t);b.type="button";b.onclick=()=>{close();goTo(e);};row.append(b);});
  const x=el("button","btn btn-accent","تم");x.type="button";x.onclick=close;row.append(x);
  c.append(row,el("small","egg-found","وجدت مفاجأة مخفية في أفق! وفي الموقع مفاجآت أخرى…"));
  w.append(c);w.onclick=e=>{if(e.target===w)close();};document.addEventListener("keydown",esc);document.body.append(w);x.focus({preventScroll:true});
}
/* 1) هولو نايت وسلكسونغ: في بحث «القاموس» */
let eggSilkShown=false;
function eggSilk(q){const n=knorm(q);if(eggSilkShown||!/silksong|سلكسونغ|سيلكسونغ|سلكسونج|سيلك سونغ|hornet|هورنت|hollow\\s*knight|هولو\\s*نايت/.test(n))return;eggSilkShown=true;
  eggShow("silk",{kick:"مفاجأة مخفية · هولو نايت وسلكسونغ",title:"خيط في الفضاء",wink:"هورنت ليست وحدها التي تنسج الحرير…",
    text:"في 1973 أخذت رحلة «سكايلاب 3» عناكب إلى أول محطة فضاء أمريكية، في تجربة اقترحتها طالبة ثانوية. فأثبتت أن العناكب تنسج شباكها حتى بلا جاذبية.",
    ids:[["K315","اقرأ المعلومة ←"]],
    art:'<svg width="220" height="70" viewBox="0 0 220 70"><path d="M4 12 Q60 66 112 34 T216 20" fill="none" stroke="#e8e2ff" stroke-width="1.4" stroke-dasharray="3 3"/><g stroke="#ffd796" stroke-width="2.4" stroke-linecap="round"><path d="M150 30 L206 10"/></g><ellipse cx="203" cy="11" rx="3.4" ry="1.6" transform="rotate(-20 203 11)" fill="none" stroke="#ffd796" stroke-width="1.4"/><g fill="#c9c3e6"><circle cx="60" cy="40" r="5"/><circle cx="60" cy="47" r="3.4"/></g><g stroke="#c9c3e6" stroke-width="1.3"><path d="M55 40 l-7 -5M55 42 l-8 0M55 44 l-7 5M65 40 l7 -5M65 42 l8 0M65 44 l7 5"/></g></svg>'});}
/* 2) آليات القتل: بطاقة المريخ 5 مرات في «المجموعة الشمسية الآن» */
const EGG_DRONE='<svg width="76" height="46" viewBox="0 0 76 46"><path d="M8 8h60M8 15h60" stroke="#c9c3e6" stroke-width="2.5" stroke-linecap="round"/><path d="M38 8v18" stroke="#c9c3e6" stroke-width="2"/><rect x="27" y="24" width="22" height="13" rx="3" fill="#8d7fd0"/><circle cx="38" cy="30" r="3" fill="#ffd25a"/><path d="M29 37l-6 8M47 37l6 8M38 37v8" stroke="#c9c3e6" stroke-width="1.6"/></svg>';
function eggDrone(){const go=()=>eggShow("drone",{kick:"مفاجأة مخفية · آليات القتل",title:"درونات حقيقية على عوالم أخرى",wink:"«\\u2068Bite me\\u2069؟» لا تخف: هذه درونات علمية، ولا تعض أحدًا 😄",
    text:"حققت المروحية «إنجينيويتي» في 2021 أول طيران آلي على كوكب آخر، وأتمت على المريخ 72 رحلة. وتستعد ناسا لإرسال «دراغونفلاي» لتطير فوق تيتان، قمر زحل، ولا يسبق إطلاقها يوليو 2028.",
    ids:[["K146","إنجينيويتي ←"],["K316","دراغونفلاي ←"]],art:EGG_DRONE});
  if(eggStill()){go();return;}const f=el("div","egg-fly");f.setAttribute("aria-hidden","true");f.innerHTML=EGG_DRONE;document.body.append(f);setTimeout(()=>{f.remove();go();},1500);}
/* 3) السرك الرقمي: باب صغير في آخر «عن المشروع» */
function eggDoor(){const ab=view.querySelector(".about");if(!ab)return;
  const b=el("button","egg-door");b.type="button";b.setAttribute("aria-label","باب صغير");
  b.innerHTML='<svg width="44" height="44" viewBox="0 0 28 44" aria-hidden="true"><rect x="2" y="2" width="24" height="40" rx="2" fill="#120e26" stroke="#8d7fd0"/><g class="leaf"><rect x="4" y="4" width="20" height="36" rx="1.5" fill="#5a37c9"/><circle cx="20" cy="23" r="1.8" fill="#ffd796"/></g></svg>';
  b.onclick=()=>{b.classList.add("open");setTimeout(()=>{b.classList.remove("open");eggShow("exit",{kick:"مفاجأة مخفية · السرك الرقمي",title:"لا يوجد مخرج!",wink:"تبحث عن المخرج؟ آسفون… 🎪",
    text:"ولا للكون حافة أيضًا: يشبّهه العلماء بسطح بالون يُنفخ، تتباعد النقاط على سطحه كلما تمدد، ومع ذلك لا حافة له.",ids:[["K317","اقرأ المعلومة ←"]]});},eggStill()?0:650);};
  ab.append(b);}
/* 4) جيومتري داش: شعار «أفق الذكاء» 3 مرات بسرعة */
function eggDash(){const go=()=>eggShow("dash",{kick:"مفاجأة مخفية · جيومتري داش",title:"قفزة هندسية!",wink:"المكعب نجا من الأشواك.",
    text:"وبالهندسة وحدها قدّر إراتوستينس محيط الأرض: كانت شمس الظهر تميل في الإسكندرية بزاوية 7.2 درجة، أي 1/50 من الدائرة، فحسب منها محيط الأرض كلها.",
    ids:[["K306","اقرأ المعلومة ←"]]});
  if(eggStill()){go();return;}
  const r=el("div","egg-run");r.setAttribute("aria-hidden","true");
  [25,50,75].forEach(p=>{const s=el("span","sp");s.style.left=p+"%";s.innerHTML='<svg width="22" height="20" viewBox="0 0 22 20"><path d="M1 20L11 1L21 20Z" fill="#ffd796"/></svg>';r.append(s);});
  r.append(el("span","cube"));document.body.append(r);setTimeout(()=>{r.remove();go();},1850);}
/* 5) قليتش: رقم الإصدار في أسفل أي صفحة 5 مرات */
function eggGlitch(){const go=()=>{const ex=el("p"),a=el("a",null,"سبب العطل المحتمل: ناسا");
    a.href="https://science.nasa.gov/blogs/voyager/2024/04/04/engineers-pinpoint-cause-of-voyager-1-issue-are-working-on-solution/";a.target="_blank";a.rel="noopener";ex.append(a);ex.style.fontSize=".85rem";
    eggShow("glitch",{kick:"مفاجأة مخفية · Glitch",title:"خلل؟ ليس أول مرة!",wink:"حتى المركبات الفضائية يصيبها خلل أحيانًا…",
    text:"في نوفمبر 2023 بدأ فوييجر 1 يرسل بيانات غير مفهومة، لأن رقاقة في ذاكرة أحد حواسيبه تعطلت. ورجّح المهندسون أن جسيمًا عالي الطاقة من الفضاء ضربها، أو أنها بليت بعد 46 عامًا. فنقلوا برنامجه إلى مكان آخر في ذاكرته، وهو على بعد 24 مليار كيلومتر، فعاد يرسل بياناته في أبريل 2024.",
    extra:ex,ids:[["K318","اقرأ المعلومة ←"]]});};
  if(eggStill()){go();return;}document.body.classList.add("egg-glitching");setTimeout(()=>{document.body.classList.remove("egg-glitching");go();},1250);}
{const br=document.querySelector(".brand");if(br)br.addEventListener("click",()=>{if(eggTap("dash",3,1500))eggDash();});
 const vl=document.querySelector(".ver-link");if(vl)vl.addEventListener("click",()=>{if(eggTap("glitch",5,3000))eggGlitch();});}

/* ---------- sky tools ---------- */'''
rep('''  </section>`;
}

/* ---------- sky tools ---------- */''','''  </section>`;
  eggDoor();
}

'''+JS)
rep('''  f.addEventListener("input",()=>{letter="";paintChips();draw();});''','''  f.addEventListener("input",()=>{letter="";paintChips();draw();eggSilk(f.value);});''')
rep('''  function pick(p){if(p==="earth")return;''','''  function pick(p){if(p==="earth")return;if(p==="mars"&&eggTap("drone",5,4000))eggDrone();''')
rep('''ونعدّ كذلك كم مرة فُتح «اسأل أفق» وكم مرة وجد جوابًا أو اعتذر، دون أن نحفظ نص أي سؤال.''','''ونعدّ كذلك كم مرة فُتح «اسأل أفق» وكم مرة وجد جوابًا أو اعتذر، وكم مرة وُجدت المفاجآت المخفية في الموقع، دون أن نحفظ نص أي سؤال.''')
open(P,'w',encoding='utf-8').write(s);print('patch70 ok')
