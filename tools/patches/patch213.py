# 4.1 «نجمتك تعيش» (28 ديسمبر 2026)، على كلمة خالد «انشرها» بعد ما جرّب المعاينة. من جذر المستودع: python3 tools/patches/patch213.py
# مصدر الصفحة في tools/star/، والمعلومات في patch213_facts.json (بالعربية) وpatch213_facts_en.json.
# صفحة star/، وبابها في «ابدأ من هنا»، ونجمة الزائر فوق أفق الرئيسية بعد ولادتها، و17 معلومة يعرفها «اسأل أفق».
import json,os,re,sys
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.join(H,'..','..');P=os.path.join(RT,'tools','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]);s=s.replace(o,n)
assert 'LIFE_URL' not in s,'already applied'
# 1) المعلومات ومصادرها وصيغ أسئلتها
F=json.load(open(os.path.join(H,'patch213_facts.json'),encoding='utf-8'))
i=s.index('\n["K363"');j=s.index('\n',i+1);line=s[i:j]
add=''.join('\n'+json.dumps([k,v[0],v[1],v[2],v[3],v[4],v[5]],ensure_ascii=False)+',' for k,v in F.items())
s=s[:i]+line.rstrip(',')+','+add.rstrip(',')+(',' if line.endswith(',') else '')+s[j:]
rep('Object.assign(SRC,{"K361": [','Object.assign(SRC,'+json.dumps({k:[v[6],v[5]] for k,v in F.items()},ensure_ascii=False)+');\nObject.assign(SRC,{"K361": [')
Q=os.path.join(RT,'ai','askq.txt');q=open(Q,encoding='utf-8').read().rstrip('\n').split('\n');at=max(n for n,l in enumerate(q) if l.startswith('K'))
q[at+1:at+1]=[k+'|'+'|'.join(v[7]) for k,v in F.items()];open(Q,'w',encoding='utf-8').write('\n'.join(q)+'\n')
rep('"K337","K338"]);\nfunction slFor','"K337","K338","K364","K365","K366","K367","K372"]);\nfunction slFor')
# 2) الرئيسية
rep('/* ===== 3.20: سماء أفق =====','''/* ===== «نجمتك تعيش» ===== صفحتها star/، والمفتاح ufuq-life في جهاز الزائر. هنا نقرؤه فقط.
   بلا نجمة: باب عريض أول «ابدأ من هنا». وبعد الولادة: نجمته نفسها فوق خط الأفق، وسطر يقول وش صار وهو غائب. */
const LIFE_URL="",LIFE_ST={},LIFE_IMG={};
function lifeNow(){const r=store.get("ufuq-life",null),x=r&&Array.isArray(r.a)?r.a[r.i|0]:null;if(!x||!LIFE_ST[x.t]||!Number.isFinite(x.b))return null;
  const d=Math.max(0,(Date.now()+/*LOFF*/0-x.b)/864e5),L=LIFE_ST[x.t],w=L.filter(z=>z[0]>(+x.ack||0)&&z[0]<=d),nx=L.find(z=>z[0]>d),y=d*1e8,f=(v,n,a,b,c)=>{const z=+v.toFixed(n);return z===1?a+" سنة":z===2?b+" سنة":z+" "+(Number.isInteger(z)&&z>2&&z<11?c:a)+" سنة";},M=["مليون","مليوني","ملايين"],G=["مليار","ملياري","مليارات"];
  return {t:x.t,d,w,nx,dead:x.t==="blue"?d>=.07:x.t==="sun"&&d>=123,age:y<1e6?Math.floor(y).toLocaleString("en-US")+" سنة":y<1e9?f(y/1e6,y<1e7?1:0,...M):y<1e12?f(y/1e9,2,...G):f(y/1e12,1,"تريليون","تريليوني","تريليونات")};}
const lifeIn=ms=>{const m=Math.floor(ms/6e4),h=Math.round(ms/36e5),D=Math.round(ms/864e5);return m<60?(m<1?"أقل من دقيقة":arN(m,["دقيقة","دقيقتين","دقائق","دقيقة"])):h<48?arN(h,["ساعة","ساعتين","ساعات","ساعة"]):D<366?arN(D,["يوم","يومين","أيام","يومًا"]):arN(Math.round(D/365.25),["سنة","سنتين","سنوات","سنة"]);};
function lifeHome(){if(!LIFE_URL)return;document.querySelectorAll(".lf,.lf-star").forEach(e=>e.remove());const x=lifeNow(),a=el("a","lf"+(x?" mine":"")),t=el("span","lf-t"),ic=el("span","lf-i");a.href=LIFE_URL;
  if(!x){ic.innerHTML='<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="20" fill="none" stroke="#f0e6ff" stroke-width="2" stroke-dasharray="3 6" stroke-linecap="round"/><circle cx="24" cy="24" r="5.5" fill="#ffd796"/><circle cx="24" cy="24" r="10" fill="#ffd796" opacity=".25"/></svg>';t.append(el("b",null,"ولّد نجمتك"),el("small",null,"تعيش وتكبر وأنت غائب"));a.append(ic,t,el("i",null,"←"));
    const st=$("#start-sec .start-steps");if(st)st.before(a);else{const w=$("#hero-stats");if(w){a.classList.add("solo");w.before(a);}}return;}
  const pic=()=>{const p=el("span","lf-p "+(x.dead?x.t==="blue"?"bh":"wd":x.t));if(!x.dead){const m=el("img");m.src=LIFE_IMG[x.t];m.alt="";p.append(m);}return p;};
  ic.append(pic());t.append(el("b",null,x.dead?(x.t==="blue"?"نجمتك صارت ثقبًا أسود":"نجمتك صارت قزمًا أبيض"):"نجمتك عمرها "+x.age),el("small",x.w.length?"new":null,x.w.length?"وأنت غائب: "+x.w[x.w.length-1][1]+(x.w.length>1?"، وأكثر":""):x.nx?"القادم: "+x.nx[1]+"، بعد "+lifeIn((x.nx[0]-x.d)*864e5):"باقية في سمائك"));a.append(ic,t,el("i",null,"←"));
  const q=$("#ask1");if(q)q.before(a);const hz=document.querySelector(".hero .up-hz");if(hz){const k=el("a","lf-star"+(x.w.length?" new":""));k.href=LIFE_URL;k.tabIndex=-1;k.append(pic());hz.append(k);}}
if(LIFE_URL){addEventListener("pageshow",e=>{if(e.persisted)lifeHome();});addEventListener("storage",e=>{if(e.key==="ufuq-life")lifeHome();});}
/* ===== 3.20: سماء أفق =====''')
rep('  skyHome(); /* 3.20 */','  skyHome(); /* 3.20 */\n  lifeHome();')
rep('  let t=0;const set0=store.set;','''  if(LIFE_URL){const l=el("a");l.href=LIFE_URL;l.id="more-life";l.innerHTML='<i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="10" r="4"/><path d="M12 2.500v1M12 16.500v1M4.500 10h1M18.500 10h1M6.700 4.700l.7.7M16.600 14.600l.7.7M17.300 4.700l-.7.7M7.400 14.600l-.7.7M3 21c5.500-2 12.500-2 18 0"/></svg></i><b>نجمتك تعيش</b><small>نجمة تكبر وأنت غائب</small>';a.after(l);}
  let t=0;const set0=store.set;''')
# «حياة نجم»: هناك يقرؤها، وهنا يعيشها
rep('    <ol class="sl-road" id="sl-road"></ol>','    <ol class="sl-road" id="sl-road"></ol>\n    ${LIFE_URL?`<p style="text-align:center;margin-top:22px"><a class="btn btn-accent" href="${LIFE_URL}">ولّد نجمة تعيش هذا كله ←</a></p>`:""}')
rep('/* المواضيع على الجوال: ثمانيتها في نظرة واحدة','''/* «نجمتك تعيش» في الرئيسية */
.lf{display:flex;align-items:center;gap:12px;max-width:640px;margin:0 auto;padding:10px 12px;border-radius:16px;text-align:start;text-decoration:none;color:#fff;border:1px solid rgba(255,215,150,.42);background:linear-gradient(100deg,rgba(110,60,220,.50),rgba(40,20,100,.55))}
.lf-t{flex:1;min-width:0}.lf b{display:block;font-family:var(--f-display);font-size:1.12rem;line-height:1.45}.lf small{display:block;font-size:.88rem;line-height:1.55;color:#ddd3fa}.lf small.new{color:#ffd796;font-weight:600}.lf>i{flex:none;font-style:normal;color:#ffd796;font-size:1.2rem}
.lf-i{flex:none;width:46px;height:46px;position:relative}.lf-i svg{display:block;width:46px;height:46px}.lf:active{transform:scale(.985)}.lf:focus-visible{outline:3px solid #ffd796;outline-offset:3px}
.lf.solo{margin-top:18px}.start .lf{margin:6px 0 8px}.lf.mine{margin-top:16px}html.up .lf.mine .lf-i{display:none}html.up .lf.mine{padding-inline:16px}
.lf-p{position:absolute;left:50%;top:50%;display:block}.lf-p img{position:absolute;left:0;top:0;max-width:none;width:var(--w);height:var(--w);margin:calc(var(--w)/-2)}.lf-p.sun{--w:76px}.lf-p.red{--w:56px}.lf-p.blue{--w:92px}
.lf-p.bh{width:22px;height:22px;margin:-11px;border-radius:50%;background:#000;box-shadow:0 0 0 2px #ffe9c9,0 0 14px 3px rgba(255,215,160,.55)}.lf-p.wd{width:9px;height:9px;margin:-4.500px;border-radius:50%;background:#fff;box-shadow:0 0 14px 5px rgba(180,205,255,.8)}
html.up .up-hz>a.lf-star{display:block;pointer-events:auto;z-index:2;left:calc(50% - 146px);top:-16px;width:64px;height:64px;margin:-32px;border-radius:50%}
html.up .up-hz>a.lf-star::before{content:"";position:absolute;left:50%;top:65px;width:90px;height:16px;margin-left:-45px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,215,150,.75),transparent)}
.lf-star.new::after{content:"";position:absolute;right:4px;top:6px;width:12px;height:12px;border-radius:50%;background:#ffd796;box-shadow:0 0 0 3px #2a1266}
@media (prefers-reduced-motion:no-preference){.lf-star .lf-p{animation:lf-f 5s ease-in-out infinite}@keyframes lf-f{50%{transform:translateY(-4px)}}}
@media (min-width:821px){html.up .up-hz>a.lf-star{left:calc(50% - 250px)}}
/* المواضيع على الجوال: ثمانيتها في نظرة واحدة''')
open(P,'w',encoding='utf-8').write(s)
# 3) البناء: star/ من tools/star/، والقيم في الصفحة من المصدر نفسه
B=os.path.join(RT,'tools','build_public.py');b=open(B,encoding='utf-8').read()
def rb(o,n):
    global b
    assert b.count(o)==1,(b.count(o),o[:80]);b=b.replace(o,n)
rb("# 3.21: ليلة الألف. ملفا fest/","""# «نجمتك تعيش»: star/ من tools/star/، وأسماء محطاتها وصورها الصغيرة للرئيسية من ملفاتها نفسها
_sd=os.path.join(os.path.dirname(os.path.abspath(__file__)),'star');_dj=open(os.path.join(_sd,'data.js'),encoding='utf-8').read();_st={}
for _k,_b in re.findall(r'^ (red|sun|blue):\\[\\n(.*?)\\](?:,\\n|\\};)',_dj[_dj.index('const ST='):],re.M|re.S):_st[_k]=[[float(a),t] for a,t in re.findall(r'\\{id:"\\w+",d:([\\d.]+),t:"([^"]+)"',_b)]
assert [len(_st[k]) for k in ('blue','sun','red')]==[4,17,8],'star: تغيّر شكل المحطات في data.js'
LF='const LIFE_URL="",LIFE_ST={},LIFE_IMG={};'
assert body.count(LF)==1
body=body.replace(LF,'const LIFE_URL="star/",LIFE_ST=%s,LIFE_IMG=%s;'%(json.dumps(_st,ensure_ascii=False,separators=(',',':')),open(os.path.join(_sd,'thumbs-s.json')).read()))
# 3.21: ليلة الألف. ملفا fest/""")
rb("        SEO=SEO+['me/','sky/']","""        _sp=importlib.util.spec_from_file_location('star_build',os.path.join(os.path.dirname(os.path.abspath(__file__)),'star','build.py'));star_build=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(star_build)
        print('star/ (bytes):',star_build.build(ROOT0,os.path.join(ROOT0,'star'),extra=SIG+GC+SW.replace('register("sw.js")','register("../sw.js")')))
        SEO=SEO+['me/','sky/','star/']""")
b=b.replace("import importlib.util\n        _sp=","import importlib.util;ROOT0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))\n        _sp=",1)
open(B,'w',encoding='utf-8').write(b)
# 4) الإصدار 4.1
s=open(P,encoding='utf-8').read()
rep('الإصدار 4.0.3 · آخر تحديث 28 ديسمبر 2026','الإصدار 4.1 · آخر تحديث 28 ديسمبر 2026')
rep('const CHANGELOG=[\n','''const CHANGELOG=[
 {v:"4.1",date:"2026-12-28",title:"نجمتك تعيش",items:["صفحة جديدة: اختر نجمة تولد الآن، وتعيش وتكبر وأنت غائب. كل يوم عندك 100 مليون سنة من عمرها. الزرقاء الضخمة تنفجر بعد ساعة و40 دقيقة، والتي مثل الشمس تعيش 123 يومًا، والحمراء الصغيرة أطول من عمرنا كلنا.","ترجع فترى ما فاتك محطة محطة، ومع كل محطة معلومة بمصدرها. وتحت النجمة أرض تتغير مع عمرها: من الحمم والبحار الأولى إلى الديناصورات ويومنا هذا وما بعده.","بابها في «ابدأ من هنا»، وبعد ولادتها تظهر نجمتك فوق أفق الصفحة الرئيسية بعمرها الآن. وتبقى في جهازك وحده، ومعها كود يرجعها إن ضاعت.","17 معلومة جديدة عن أعمار النجوم وتاريخ الأرض، مثل: متى تصير الشمس عملاقًا أحمر، وما أقدم صخرة، وهل تجمّدت الأرض كلها يومًا. و«اسأل أفق» يجيب عنها كلها."]},
''')
rep('const mil=["0.1","1.0","2.0","3.0"]','const mil=["0.1","1.0","2.0","3.0","4.0"]')
rep('ويكبر نورها مما تقرؤه وتلعبه وتكتشفه هنا. "+at;','ويكبر نورها مما تقرؤه وتلعبه وتكتشفه هنا. "+at+(LIFE_URL&&T("(?:^| )نجمتي(?: |$)")?" أما النجمة التي ولّدتها في «نجمتك تعيش»، فبابها في أول الصفحة الرئيسية.":"");')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read();rb('363 معلومة موثقة بمصادرها، وألعاب','380 معلومة موثقة بمصادرها، وألعاب');open(B,'w',encoding='utf-8').write(b)
# سجل التحديثات في جهاز ساعته قبل لحظة 4.0: ما بعد 4.0 لا يُذكر أيضًا
U=os.path.join(RT,'tools','up','boot.js');b=open(U,encoding='utf-8').read()
rb('top=CHANGELOG[0];const news=on=>{const i=CHANGELOG.indexOf(top);if(on&&i<0)CHANGELOG.unshift(top);if(!on&&i===0)CHANGELOG.shift();','top=CHANGELOG.filter(r=>+r.v>=4);const news=on=>{const i=CHANGELOG.indexOf(top[0]);if(on&&i<0)CHANGELOG.unshift(...top);if(!on&&i===0)CHANGELOG.splice(0,top.length);')
assert b.count('top[0]')==1 and 'indexOf(top)' not in b;open(U,'w',encoding='utf-8').write(b)
# دون إنترنت: star/ مثل me/ وsky/
W=os.path.join(RT,'sw.js');b=open(W,encoding='utf-8').read()
rb('const CACHE = "ufuq-v5"','const CACHE = "ufuq-v6"');rb('و3.20: ufuq-v5 لصفحة sky/)','و3.20: ufuq-v5 لصفحة sky/، و4.1: ufuq-v6 لصفحة star/)')
rb('''e.respondWith(page(r, "./sky/")); return; }''','''e.respondWith(page(r, "./sky/"));
      else if (u.pathname === "/star/" || u.pathname === "/star/index.html") e.respondWith(page(r, "./star/")); return; }''')
open(W,'w',encoding='utf-8').write(b)
# 5) الإنجليزية: المعلومات وأسماء مصادرها. الصفحة نفسها بالعربية، فلا باب لها في الإنجليزية (LIFE_URL فارغ)
C=os.path.join(RT,'tools','src','en','content.json');c=json.load(open(C,encoding='utf-8'));E=json.load(open(os.path.join(H,'patch213_facts_en.json'),encoding='utf-8'))
c['facts']+=[{"id":k,"t":E[k][0],"a":E[k][1],"ar":{"t":v[1],"a":v[3],"tag":v[4]}} for k,v in F.items()]
c['sources'].update({"نماذج جنيف (إكستروم وزملاؤه، 2012)":"Geneva models (Ekström et al., 2012)","شابرييه وباراف، 1997":"Chabrier & Baraffe, 1997","شرودر وسميث، 2008":"Schröder & Smith, 2008","ناسا (علم الأحياء الفلكي)":"NASA Astrobiology","جامعة هارفارد":"Harvard University","أفق الذكاء":"AI Horizon","المتحف الأمريكي للتاريخ الطبيعي":"American Museum of Natural History","هيئة المسح الجيولوجي الأمريكية":"U.S. Geological Survey","ناسا (مختبر الدفع النفاث)":"NASA Jet Propulsion Laboratory"})
open(C,'w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=1)+'\n')
# 6) شرح الصيانة
M=os.path.join(RT,'tools','README.md');b=open(M,encoding='utf-8').read()
rb('## سماء أفق (صفحة sky/، 3.20)','''## نجمتك تعيش (صفحة star/، 4.1)

الزائر يختار نجمة من ثلاث، تولد لحظتها وتكبر بالوقت الحقيقي وهو غائب: كل يوم 100 مليون سنة. المصدر في `tools/star/`، ويبنيها `tools/build_public.py`.
- **الملفات:** `data.js` المحطات وأعمارها ومصادرها ومراحل الأرض (`ERA`)، و`app.js` الاختيار والولادة والرجوع، و`scene.frag` السماء والنجمة، و`parts/` الأرض (المحرك ثم الرسومات)، و`thumbs.json` صور الاختيار، و`thumbs-s.json` صورها الصغيرة للرئيسية. و`star/og.jpg` مرسومة مرة واحدة، ولا يعيدها البناء.
- **الجهاز:** المفتاح `ufuq-life` (النوع ووقت الولادة وآخر محطة شاهدها)، ويمسحه «امسح بياناتي». لا يُرسل منه شيء. وكود النجمة (`NJ-…`) يرجعها في جهاز آخر أو بعد أن يمسح المتصفح ذاكرته.
- **في الموقع** (`patches/patch213.py`): باب في «ابدأ من هنا» لمن لا نجمة له، وبعد الولادة سطر بعمرها ونجمة فوق خط الأفق، وباب في «المزيد». وكلها خلف `LIFE_URL`، وهو فارغ في نسخة Claude وفي الإنجليزية.
- **الأرقام:** أي عمر يتغير في `data.js` يتغير معه سطره في الموسوعة (K364 إلى K380) وصيغه في `ai/askq.txt`.
- **الاختبار:** `node star.js` من `tools/tests` (`--only=webkit` لسفاري).

## سماء أفق (صفحة sky/، 3.20)''')
open(M,'w',encoding='utf-8').write(b)
print('patch213 ok')
