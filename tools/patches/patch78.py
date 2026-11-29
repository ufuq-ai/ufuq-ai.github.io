# 1.6: حركات في «قبو أفق الذكاء» (طلب خالد: «حط كم انميشن حلو»):
#  غبار ذهبي يطفو في الخلفية، والأقسام تظهر واحدًا واحدًا عند النزول، ومقارنة بالسحب بين الشكل القديم والحالي
#  (تتحرك وحدها أول مرة لتدل على السحب)، ونقاط «رحلة أفق» تضيء عند النزول، وأسرار المفاجآت بطاقات تنقلب عند الضغط،
#  ولمعة ذهبية على عنوان غلاف النص الأول، وقصاصات احتفال عند صنع الشهادة. كلها تُلغى عند «تقليل الحركة».
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

rep('''.v-more summary{''','''.vault{position:relative;overflow:hidden}
.vault>*{position:relative;z-index:1}
.vault>.v-dust{position:absolute;inset:0;z-index:0;pointer-events:none}
.v-dust i{position:absolute;bottom:-10px;width:4px;height:4px;border-radius:50%;background:#ffd796;box-shadow:0 0 8px 2px rgba(255,215,150,.7);opacity:0;animation:v-float var(--t) linear var(--d) infinite}
@keyframes v-float{0%{transform:translate(0,0);opacity:0}10%{opacity:.8}90%{opacity:.5}100%{transform:translate(var(--x),-120vh);opacity:0}}
.v-rev{opacity:0;transform:translateY(26px);transition:opacity .7s ease,transform .7s cubic-bezier(.2,.8,.2,1)}
.v-rev.in{opacity:1;transform:none}
.v-tl li::before{transition:background .5s,box-shadow .5s,transform .5s}
.v-tl li:not(.lit)::before{background:#4b4470;box-shadow:none;transform:scale(.7)}
.v-tl li.lit::before{transform:scale(1.15)}
.v-cmp{position:relative;--x:50%;border-radius:14px;overflow:hidden;border:1px solid var(--sky-line);max-width:360px;margin-inline:auto;touch-action:pan-y}
.v-cmp img{display:block;width:100%;height:auto}
.v-cmp .v-old{position:absolute;inset:0;clip-path:inset(0 0 0 var(--x))}
.v-cmp .bar{position:absolute;top:0;bottom:0;left:var(--x);width:3px;margin-left:-1.5px;background:#ffd796;box-shadow:0 0 12px #ffd796;pointer-events:none}
.v-cmp .knob{position:absolute;top:50%;left:var(--x);width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;background:#ffd796;color:#2a1a06;display:grid;place-items:center;font-weight:800;box-shadow:0 4px 14px rgba(0,0,0,.4);pointer-events:none}
.v-cmp .lbl{position:absolute;top:10px;padding:2px 10px;border-radius:99px;background:rgba(5,4,12,.75);color:#ffd796;font-size:.78rem;pointer-events:none}
.v-cmp .lbl.old{right:10px}.v-cmp .lbl.now{left:10px}
.v-cmp input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:ew-resize;touch-action:pan-y}
.v-cmp input:focus-visible~.knob{outline:3px solid #fff;outline-offset:2px}
.v-caps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:8px;font-size:.85rem;color:var(--sky-muted);line-height:1.7}
.v-caps b{display:block;color:var(--sky-fg)}
.v-flips{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.v-flip{perspective:900px;background:none;border:0;padding:0;font:inherit;color:inherit;text-align:start;cursor:pointer;min-height:44px}
.v-flip .v-in{display:grid;transform-style:preserve-3d;transition:transform .6s cubic-bezier(.3,1.2,.5,1)}
.v-flip.on .v-in{transform:rotateY(180deg)}
.v-face{grid-area:1/1;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:14px;padding:12px 14px;line-height:1.8;border:1px solid var(--sky-line)}
.v-front{background:linear-gradient(160deg,rgba(255,215,150,.16),rgba(255,255,255,.04));display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;text-align:center;min-height:118px}
.v-front i{font-style:normal;font-size:1.8rem}
.v-front b{color:#ffd796;font-family:var(--f-display)}
.v-front small{color:var(--sky-muted)}
.v-back{background:rgba(255,255,255,.07);transform:rotateY(180deg)}
.v-back b{display:block;color:#ffd796;font-family:var(--f-display)}
@media (max-width:560px){.v-flips{grid-template-columns:minmax(0,1fr)}}
.v-cover b{background:linear-gradient(100deg,#efe9ff 40%,#ffd796 50%,#efe9ff 60%);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:v-shine 4.5s linear infinite}
@keyframes v-shine{from{background-position:100% 0}to{background-position:-100% 0}}
.v-confetti{position:fixed;left:50%;top:45%;z-index:50;pointer-events:none}
.v-confetti i{position:absolute;width:8px;height:12px;border-radius:2px;background:var(--c);animation:v-burst 1.3s cubic-bezier(.2,.7,.3,1) forwards}
@keyframes v-burst{0%{transform:translate(0,0) rotate(0);opacity:1}100%{transform:translate(var(--dx),var(--dy)) rotate(var(--r));opacity:0}}
@media (prefers-reduced-motion:reduce){.v-dust,.v-confetti{display:none}.v-rev{opacity:1;transform:none;transition:none}.v-flip .v-in{transition:none}.v-cover b{animation:none}.v-tl li::before{transition:none}}
.v-more summary{''')

# الغبار والظهور عند النزول
rep('''  if(!vaultSeen){vaultSeen=true;eggCount("vault");body.hidden=true;eggFx("vault",2700,()=>{body.hidden=false;});}''','''  if(!vaultSeen){vaultSeen=true;eggCount("vault");body.hidden=true;eggFx("vault",2700,()=>{body.hidden=false;});}
  if(!eggStill()){const d=el("div","v-dust");d.setAttribute("aria-hidden","true");for(let i=0;i<26;i++){const p=el("i");p.style.left=(Math.random()*100).toFixed(1)+"%";p.style.setProperty("--t",(9+Math.random()*9).toFixed(1)+"s");p.style.setProperty("--d",(-Math.random()*16).toFixed(1)+"s");p.style.setProperty("--x",Math.round(Math.random()*80-40)+"px");d.append(p);}body.append(d);}''')
rep('''  body.append(el("p","pt-src","لا تخبر أحدًا بالطريق إلى هنا… أو أخبر من تحب 😉"));
}''','''  body.append(el("p","pt-src","لا تخبر أحدًا بالطريق إلى هنا… أو أخبر من تحب 😉"));
  /* الأقسام تظهر واحدًا واحدًا، ونقاط رحلة أفق تضيء، عند النزول */
  const revs=[...body.querySelectorAll(".lab-card")],lis=[...body.querySelectorAll(".v-tl li")];
  if(eggStill()||!("IntersectionObserver" in window)){lis.forEach(l=>l.classList.add("lit"));return;}
  revs.forEach(c=>c.classList.add("v-rev"));
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;e.target.classList.add(e.target.tagName==="LI"?"lit":"in");io.unobserve(e.target);}),{threshold:.15});
  revs.forEach(c=>io.observe(c));lis.forEach(l=>io.observe(l));
}''')

# مقارنة بالسحب بدل الصورتين
i=s.index('''  {const c=card("الشكل القديم"),g=el("div","v-shots");''');j=s.index('''   c.append(g);}''',i)+len('''   c.append(g);}''')
s=s[:i]+'''  {const c=card("الشكل القديم"),cmp=el("div","v-cmp"),im=(src,alt,cls)=>{const x=el("img",cls);x.src=src;x.loading="lazy";x.alt=alt;x.width=540;x.height=1107;return x;};
   const r=el("input");r.type="range";r.min=0;r.max=100;r.value=50;r.setAttribute("aria-label","اسحب لتقارن الشكل القديم بالحالي");r.dir="ltr";
   const set=v=>cmp.style.setProperty("--x",v+"%");r.oninput=()=>{cmp.dataset.touched=1;set(r.value);};
   /* سحب بالإصبع من أي مكان في الصورة (الآيفون لا يحرّك شريط السحب إلا من مقبضه) */
   const upd=e=>{const q=cmp.getBoundingClientRect(),v=Math.max(0,Math.min(100,(e.clientX-q.left)/q.width*100));cmp.dataset.touched=1;set(v.toFixed(1));r.value=Math.round(v);};
   r.addEventListener("pointerdown",e=>{try{r.setPointerCapture(e.pointerId);}catch(_){}upd(e);});r.addEventListener("pointermove",e=>{if(r.hasPointerCapture&&r.hasPointerCapture(e.pointerId))upd(e);});
   cmp.append(im("vault/ufuq-2026-11-29.webp","أفق الذكاء في 29 نوفمبر 2026"),im("vault/ufuq-2026-11-16.webp","أول نسخة من أفق الذكاء في 16 نوفمبر 2026","v-old"),el("span","bar"),el("span","knob","⇆"),el("span","lbl old","16 نوفمبر"),el("span","lbl now","29 نوفمبر"),r);
   const caps=el("div","v-caps"),cp=(t,x)=>{const d=el("div");d.append(el("b",null,t),document.createTextNode(x));return d;};
   caps.append(cp("أول نسخة: 16 نوفمبر 2026، الساعة 5:17 فجرًا","ألوان أهدأ، وبحث في الموسوعة، و69 سؤالًا تنتظر الزائر."),cp("وبعد 13 يومًا: 29 نوفمبر 2026",`${KQ.length} معلومة موثقة بمصادرها، و«اسأل أفق»، والمختبر، والورش، وسماء الليلة… وسبع مفاجآت مخفية.`));
   c.append(el("p","muted","اسحب الخط يمينًا ويسارًا لتقارن."),cmp,caps);
   /* أول مرة يظهر فيها: يتحرك الخط وحده ليدل على السحب */
   if(!eggStill()&&"IntersectionObserver" in window){const o=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;o.disconnect();const t0=performance.now(),k=[50,82,18,50];
     const step=t=>{if(cmp.dataset.touched)return;const f=Math.min(1,(t-t0)/2400),seg=Math.min(2,Math.floor(f*3)),u=f*3-seg,e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,v=k[seg]+(k[seg+1]-k[seg])*e;set(v.toFixed(1));r.value=Math.round(v);if(f<1)requestAnimationFrame(step);};
     setTimeout(()=>requestAnimationFrame(step),500);},{threshold:.5});o.observe(cmp);}}'''+s[j:]

# أسرار المفاجآت: بطاقات تنقلب
rep('''  {const c=card("أسرار صنع المفاجآت"),g=el("div","v-sec");VAULT_SECRETS.forEach(([n,t])=>{const d=el("div");d.append(el("b",null,n),document.createTextNode(t));g.append(d);});c.append(g);}''','''  {const c=card("أسرار صنع المفاجآت"),g=el("div","v-flips"),ic=["📡","🪲","🪡","🚁","🎪","🟪","⚡"];
   VAULT_SECRETS.forEach(([n,t],i)=>{const b=el("button","v-flip"),inr=el("span","v-in"),fr=el("span","v-face v-front"),bk=el("span","v-face v-back");b.type="button";b.setAttribute("aria-pressed","false");
     fr.append(el("i",null,ic[i]||"🥚"),el("b",null,n),el("small",null,"اضغط لتكشف السر"));bk.append(el("b",null,n),document.createTextNode(t));inr.append(fr,bk);b.append(inr);
     b.onclick=()=>{const on=b.classList.toggle("on");b.setAttribute("aria-pressed",String(on));};g.append(b);});
   c.append(el("p","muted","اضغط أي بطاقة لتقلبها."),g);}''')

# قصاصات احتفال مع الشهادة
rep('''     out.append(img,dl);};}''','''     out.append(img,dl);
     if(!eggStill()){const cf=el("div","v-confetti"),cl=["#ffd796","#ff8a5c","#c4abff","#7dffb0","#ff4fd8"];cf.setAttribute("aria-hidden","true");
       for(let i=0;i<40;i++){const p=el("i"),a=Math.random()*Math.PI*2,d=120+Math.random()*220;p.style.setProperty("--c",cl[i%cl.length]);p.style.setProperty("--dx",Math.round(Math.cos(a)*d)+"px");p.style.setProperty("--dy",Math.round(Math.sin(a)*d-80)+"px");p.style.setProperty("--r",Math.round(Math.random()*720-360)+"deg");cf.append(p);}
       document.body.append(cf);setTimeout(()=>cf.remove(),1400);}};}''')
open(P,'w',encoding='utf-8').write(s);print('patch78 ok')
