# 1.11 (طلب خالد: «نستخدم الرسومات البيانية… زي ذي اللي بصفحة السعودية والفضاء»، ثم «السبعة كلها داخل المعلومات»):
#  سبعة رسوم بيانية داخل جواب المعلومة نفسها، في صفحة القسم وفي نتائج البحث (chartFor بجانب funFor).
#  K97 أحجام الكواكب بمقياس واحد، K77 متوسط الحرارة، K102 مدة الدوران حول النفس (مقياس لوغاريتمي)،
#  K193 أطوال الصواريخ وتمثال الحرية، K243 مكونات الكون (شريط مقسّم)، K313 زمن وصول الضوء (لوغاريتمي)،
#  K280 المعدل المعلن للشهب وما يُرى فعلًا. الأرقام وأدلتها في tools/research/notes/charts_1_11.json.
#  الألوان مختبرة بمدقق التباين وعمى الألوان للوضعين الفاتح والداكن، ولكل رسم وصف للقارئات الصوتية وجدول أرقام.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
CSS=r'''/* رسومات بيانية داخل المعلومات (1.11): ألوان مختبرة لعمى الألوان، ولكل وضع درجاته، والكتابة بألوان النص */
:root{--ch-1:#6a2ff5;--ch-2:#9a5a00;--ch-3:#05668f;--ch-ref:#8a84a3;--ch-in:#fff}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--ch-1:#8f73ee;--ch-2:#cf8f2a;--ch-3:#22a0cc;--ch-ref:#7d7898;--ch-in:#16112e}}
:root[data-theme="dark"],:root.red-mode{--ch-1:#8f73ee;--ch-2:#cf8f2a;--ch-3:#22a0cc;--ch-ref:#7d7898;--ch-in:#16112e}
.chart{margin:4px 0 0;padding-top:12px;border-top:1px solid var(--line);min-width:0}
.q .ans .chart{margin-inline-end:-34px}
.ch-t{font-family:var(--f-display);font-weight:700;font-size:1rem;line-height:1.6;margin-bottom:8px}
.ch-svg{display:block;width:100%;max-width:440px;height:auto;overflow:visible;direction:ltr}
.ch-svg text{font-family:var(--f-body);direction:rtl}
.ch-svg .ch-num{direction:ltr}
.ch-name{fill:var(--fg);font-size:13.5px}
.ch-strong{font-weight:600}
.ch-svg .ch-sm{font-size:12.5px}
.ch-val{fill:var(--fg);font-size:13.5px;font-weight:600;paint-order:stroke;stroke:var(--surface);stroke-width:4px;stroke-linejoin:round}
.ch-tick{fill:var(--muted);font-size:12px}
.ch-in{fill:var(--ch-in);font-size:13.5px;font-weight:600}
.ch-grid{stroke:var(--line);stroke-width:1}
.ch-zero{stroke:var(--muted);stroke-width:1}
.ch-link{stroke:var(--muted);stroke-width:2;stroke-linecap:round;opacity:.45}
.ch-ring{stroke:var(--surface);stroke-width:2}
.ch-c1{fill:var(--ch-1);background:var(--ch-1)}
.ch-c2{fill:var(--ch-2);background:var(--ch-2)}
.ch-c3{fill:var(--ch-3);background:var(--ch-3)}
.ch-ref{fill:var(--ch-ref);background:var(--ch-ref)}
.ch-key{display:flex;flex-wrap:wrap;gap:4px 16px;margin-top:10px;font-size:.88rem;line-height:1.7}
.ch-key span{display:inline-flex;align-items:center;gap:6px}
.ch-sw{display:inline-block;width:12px;height:12px;border-radius:3px;flex:none}
.ch-sw.ch-dot{border-radius:50%}
.chart p.ch-note{color:var(--muted);font-size:.88rem;line-height:1.8;margin-top:8px}
.chart p.ch-src{color:var(--muted);font-size:.8rem;line-height:1.8;margin-top:2px}
.ch-src a{color:var(--accent)}
.chart .ch-tbl>summary{display:inline-flex;flex-direction:row;align-items:center;min-height:44px;padding:0;gap:6px;cursor:pointer;list-style:none;font-weight:600;font-size:.9rem;color:var(--accent)}
.chart .ch-tbl>summary::-webkit-details-marker{display:none}
.ch-tbl .ch-cl,.ch-tbl[open] .ch-op{display:none}
.ch-tbl[open] .ch-cl{display:inline}
.ch-tbl table{width:100%;border-collapse:collapse;font-size:.9rem;line-height:1.6}
.ch-tbl th,.ch-tbl td{text-align:start;padding:6px 8px;border-bottom:1px solid var(--line);font-weight:400}
.ch-tbl thead th{color:var(--muted);font-weight:600;font-size:.8rem}
.ch-tbl tbody th{font-weight:600}
@media (forced-colors:active){.ch-m{stroke:CanvasText;stroke-width:1}.ch-sw{border:1px solid CanvasText}}
'''
JS=r'''/* ---------- رسومات بيانية داخل المعلومات (1.11) ----------
   كل رسم مربوط بمعلومة (CHARTS[رقمها]) ويظهر تحت جوابها، في صفحة القسم وفي نتائج البحث.
   الأرقام من نص المعلومة نفسها أو من معلومات أخرى في الموسوعة أو من «جدول بيانات الكواكب» في ناسا،
   والأدلة في tools/research/notes/charts_1_11.json. الألوان رموز --ch-* مختبرة لعمى الألوان في الوضعين،
   والكتابة بألوان النص لا بألوان البيانات. لكل رسم عنوان، ووصف للقارئات الصوتية، وأرقام مكتوبة عليه، وجدول «اعرض الأرقام». */
const CH_NS="http://www.w3.org/2000/svg",CH_FS="https://nssdc.gsfc.nasa.gov/planetary/factsheet/",CH_W=360;
function chN(tag,at,txt){const e=document.createElementNS(CH_NS,tag);for(const k in at)e.setAttribute(k,at[k]);if(txt!=null)e.textContent=txt;return e;}
function chSvg(h,label){return chN("svg",{viewBox:`0 0 ${CH_W} ${h}`,role:"img","aria-label":label,class:"ch-svg"});}
function chTip(e,t){e.append(chN("title",{},t));return e;}
const chR=v=>Math.round(v*10)/10,chF=n=>Number(n).toLocaleString("en-US");
/* نص: a="r" يبدأ من x ويمتد يسارًا (الكتابة عربية)، و"l" ينتهي عند x، و"m" في الوسط */
function chT(x,y,t,cls,a){return chN("text",{x:chR(x),y:chR(y),"text-anchor":a==="r"?"start":a==="l"?"end":"middle",class:cls},t);}
/* عمود أو شريط، زاويتاه مستديرتان في طرف القيمة فقط: t أعلى، b أسفل، l يسار */
function chBar(x,y,w,h,end,cls,tip){const r=Math.min(4,w/2,h/2),f=chR;let d;
  if(end==="t")d=`M${f(x)},${f(y+h)}V${f(y+r)}A${r},${r} 0 0 1 ${f(x+r)},${f(y)}H${f(x+w-r)}A${r},${r} 0 0 1 ${f(x+w)},${f(y+r)}V${f(y+h)}Z`;
  else if(end==="b")d=`M${f(x)},${f(y)}H${f(x+w)}V${f(y+h-r)}A${r},${r} 0 0 1 ${f(x+w-r)},${f(y+h)}H${f(x+r)}A${r},${r} 0 0 1 ${f(x)},${f(y+h-r)}Z`;
  else d=`M${f(x+w)},${f(y)}H${f(x+r)}A${r},${r} 0 0 0 ${f(x)},${f(y+r)}V${f(y+h-r)}A${r},${r} 0 0 0 ${f(x+r)},${f(y+h)}H${f(x+w)}Z`;
  return chTip(chN("path",{d,class:"ch-m "+cls}),tip);}
/* أعمدة من اليمين إلى اليسار على خط الصفر: القيمة عند رأس العمود، والاسم عند الخط من الجهة الأخرى */
function chCols(rows,o){
  const n=rows.length,L=2,R=CH_W-2,cw=(R-L)/n,bw=Math.min(o.bw||28,cw*.64),top=o.top||24,ph=o.ph||170,H=top+ph+(o.bot||28);
  const s=chSvg(H,o.label),y=v=>top+ph*(o.max-v)/(o.max-o.min),y0=y(0);
  rows.forEach((r,i)=>{const cx=R-cw*(i+.5),up=r.v>=0,h=Math.max(1.5,Math.abs(y0-y(r.v)));
    s.append(chBar(cx-bw/2,up?y0-h:y0,bw,h,up?"t":"b",r.cls||"ch-c1",r.name+": "+r.lab),
      chT(cx,up?y0-h-7:y0+h+16,r.lab,"ch-val"+(o.num?" ch-num":""),"m"),
      chT(cx,up?y0+18:y0-8,r.name,"ch-name"+(o.sm?" ch-sm":""),"m"));});
  s.append(chN("line",{x1:L,x2:R,y1:chR(y0),y2:chR(y0),class:"ch-zero"}));
  return s;}
/* أشرطة أفقية تبدأ من خط عند R وتمتد يسارًا، والاسم على يمينها، والقيمة عند طرفها */
function chRows(rows,o){
  const rh=o.rh||28,top=o.top||6,yb=top+rows.length*rh,R=o.R,len=o.len,s=chSvg(yb+(o.ticks?24:4),o.label);
  const x=v=>R-len*(o.map(v)-o.min)/(o.max-o.min);
  (o.ticks||[]).forEach(([v,t])=>{const xx=chR(x(v));s.append(chN("line",{x1:xx,x2:xx,y1:top,y2:yb,class:"ch-grid"}),chT(xx,yb+17,t,"ch-tick","m"));});
  rows.forEach((r,i)=>{const cy=top+i*rh+rh/2,w=Math.max(2,R-x(r.v));
    s.append(chT(CH_W-6,cy+4.5,r.name,"ch-name","r"),chBar(R-w,cy-7,w,14,"l",r.cls||"ch-c1",r.name+": "+r.lab),chT(R-w-6,cy+4.5,r.lab,"ch-val","r"));});
  s.append(chN("line",{x1:R,x2:R,y1:top,y2:yb,class:"ch-zero"}));
  return s;}
/* الكواكب: الاسم، القطر بالكيلومتر، متوسط الحرارة (°م)، مدة الدوران حول نفسه بالساعات (ناسا) */
const CH_PL=[["عطارد",4879,167,1407.6],["الزهرة",12104,464,5832.5],["الأرض",12756,15,23.9],["المريخ",6792,-65,24.6],["المشتري",142984,-110,9.9],["زحل",120536,-140,10.7],["أورانوس",51118,-195,17.2],["نبتون",49528,-200,16.1]];
const chDeg=v=>(v<0?"−":"")+Math.abs(v)+"°",chDur=h=>h>=48?chF(+(h/24).toFixed(h/24>=100?0:1))+" يومًا":chF(h)+" ساعة";
const CH_NASA=["أرقام الرسم من ",["ناسا: جدول بيانات الكواكب",CH_FS],"."];
const CHARTS={
 K97:{t:"أحجام الكواكب بمقياس واحد",note:"كل دائرة بقطر الكوكب الحقيقي، والأرقام بالكيلومتر. والكواكب الصخرية في الصف الثاني بالمقياس نفسه، والأرض بلون مختلف. حلقات زحل غير مرسومة.",
  src:CH_NASA,cols:["الكوكب","القطر (كم)"],rows:CH_PL.map(p=>[p[0],chF(p[1])]),
  draw(){const s=chSvg(238,"أحجام الكواكب الثمانية بمقياس واحد: المشتري أكبرها ثم زحل، والأرض صغيرة جدًا بجانبهما"),big=CH_PL.slice(4),gap=12,
    k=(CH_W-12-gap*3)/big.reduce((a,p)=>a+p[1],0),
    ball=(cx,base,p,cls)=>{const r=Math.max(p[1]*k/2,1.5);s.append(chTip(chN("circle",{cx:chR(cx),cy:chR(base-r),r:chR(r),class:"ch-m "+cls}),p[0]+": "+chF(p[1])+" كم"),
      chT(cx,base+18,p[0],"ch-name"+(cls==="ch-c3"?" ch-strong":""),"m"),chT(cx,base+34,chF(p[1]),"ch-tick","m"));};
    let x=CH_W-6;big.forEach(p=>{const d=p[1]*k;ball(x-d/2,130,p,"ch-c1");x-=d+gap;});
    const slot=(CH_W-12)/4;CH_PL.slice(0,4).forEach((p,i)=>ball(CH_W-6-slot*(i+.5),198,p,p[0]==="الأرض"?"ch-c3":"ch-c1"));
    return s;}},
 K77:{t:"متوسط حرارة الكواكب",note:"الزهرة أسخن من عطارد مع أنها أبعد منه عن الشمس، لأن غلافها الكثيف يحبس الحرارة. والكواكب الغازية لا سطح لها، فحرارتها مقيسة في غلافها عند ضغط يقارب ضغط الهواء عندنا.",
  src:CH_NASA,cols:["الكوكب","متوسط الحرارة (°م)"],rows:CH_PL.map(p=>[p[0],chDeg(p[2])]),
  draw(){return chCols(CH_PL.map(p=>({name:p[0],v:p[2],lab:chDeg(p[2]),cls:p[2]>=0?"ch-c2":"ch-c3"})),
    {label:"متوسط حرارة الكواكب: الزهرة أسخنها بـ464 درجة مئوية، ونبتون أبردها بـ200 تحت الصفر",max:480,min:-215,top:24,ph:196,bot:20,bw:26,num:1,sm:1});}},
 K102:{t:"كم يحتاج كل كوكب ليدور حول نفسه مرة؟",note:"كل خط في الرسم عشرة أضعاف الذي قبله، وإلا لما ظهر شريط المشتري أصلًا بجانب الزهرة. والزهرة وأورانوس يدوران عكس اتجاه بقية الكواكب.",
  src:CH_NASA,cols:["الكوكب","مدة الدوران حول نفسه"],rows:CH_PL.map(p=>[p[0],chDur(p[3])]),
  draw(){return chRows(CH_PL.map(p=>({name:p[0],v:p[3],lab:chDur(p[3])})),
    {label:"مدة دوران الكواكب حول نفسها: المشتري أسرعها بـ9.9 ساعة، والزهرة أبطؤها بـ243 يومًا",map:Math.log10,min:0,max:4,R:290,len:212,rh:27,ticks:[[10,"10"],[100,"100"],[1000,"1000 ساعة"]]});}},
 K193:{t:"أطوال صواريخ بجانب تمثال الحرية",note:"تمثال الحرية، بقاعدته، للمقارنة فقط.",
  src:["أرقام الرسم من هذه المعلومة، ومن معلومتي ",["SLS","#k-K194"]," و",["فالكون 9","#k-K189"],"."],
  cols:["الاسم","الطول (متر)"],rows:[["ساترن 5","111"],["SLS","98"],["تمثال الحرية","93"],["فالكون 9","70"]],
  draw(){return chCols([{name:"ساترن 5",v:111,lab:"111 م"},{name:"SLS",v:98,lab:"98 م"},{name:"تمثال الحرية",v:93,lab:"93 م",cls:"ch-ref"},{name:"فالكون 9",v:70,lab:"70 م"}],
    {label:"أطوال الصواريخ: ساترن 5 بطول 111 مترًا، وSLS بطول 98، وتمثال الحرية 93، وفالكون 9 بطول 70 مترًا",max:111,min:0,top:24,ph:150,bot:26,bw:34});}},
 K243:{t:"مم يتكون الكون؟",note:"كل ما نراه، من نجوم وكواكب وغاز وأجسامنا، هو الجزء الصغير: المادة العادية.",
  src:["أرقام الرسم من مصدر هذه المعلومة."],key:[["الطاقة المظلمة","ch-c1"],["المادة المظلمة","ch-c2"],["المادة العادية 5%","ch-c3"]],
  cols:["المكوّن","النسبة"],rows:[["الطاقة المظلمة","68%"],["المادة المظلمة","27%"],["المادة العادية","5%"]],
  draw(){const s=chSvg(36,"مكونات الكون: الطاقة المظلمة 68%، والمادة المظلمة 27%، والمادة العادية 5% فقط"),gap=2,tot=CH_W-12-gap*2;let x=CH_W-6;
    [["الطاقة المظلمة",68,"ch-c1"],["المادة المظلمة",27,"ch-c2"],["المادة العادية",5,"ch-c3"]].forEach(([n,v,c])=>{const w=tot*v/100;x-=w;
      s.append(chTip(chN("rect",{x:chR(x),y:4,width:chR(w),height:28,rx:4,class:"ch-m "+c}),n+": "+v+"%"));
      if(w>=48)s.append(chT(x+w-10,23,v+"%","ch-in","r"));x-=gap;});
    return s;}},
 K313:{t:"كم يحتاج الضوء ليصلنا؟",note:"المقياس هنا مضغوط: كل خطوة إلى اليسار زمن أطول بكثير، وإلا لما ظهر شريط القمر والشمس أصلًا.",
  src:["أرقام الرسم من معلومات أفق عن ",["الشمس","#k-K73"]," و",["بروكسيما","#k-K74"]," و",["أندروميدا","#k-K224"],"، ومنكب الجوزاء من هذه المعلومة. وزمن القمر محسوب من بعده في ",["جدول ناسا",CH_FS],"."],
  cols:["من","زمن وصول الضوء"],rows:[["القمر","1.3 ثانية"],["الشمس","8 دقائق و20 ثانية"],["بروكسيما قنطورس","4.24 سنة"],["منكب الجوزاء","نحو 700 سنة"],["أندروميدا","نحو 2.5 مليون سنة"]],
  draw(){const Y=31557600;return chRows([{name:"القمر",v:1.3,lab:"1.3 ثانية"},{name:"الشمس",v:500,lab:"8 دقائق و20 ثانية"},{name:"بروكسيما",v:4.24*Y,lab:"4.24 سنة"},{name:"منكب الجوزاء",v:700*Y,lab:"700 سنة"},{name:"أندروميدا",v:2.5e6*Y,lab:"2.5 مليون سنة"}],
    {label:"زمن وصول الضوء إلينا: من القمر ثانية وثلث، ومن الشمس 8 دقائق، ومن أقرب نجم 4 سنوات، ومن أندروميدا 2.5 مليون سنة",map:Math.log10,min:-.6,max:14.2,R:276,len:186,rh:28,ticks:[[1,"ثانية"],[Y,"سنة"],[1e6*Y,"مليون سنة"]]});}},
 K280:{t:"المعدل المعلن للشهب وما تراه فعلًا",note:"الأرقام عدد الشهب في الساعة وقت الذروة. والمعدل المعلن تقدير لظروف رصد مثالية، وما يراه الراصد عادة أقل منه.",
  src:["أرقام الرسم من مصدر هذه المعلومة."],key:[["المعدل المعلن","ch-c1 ch-dot"],["ما تراه فعلًا","ch-c2 ch-dot"]],
  cols:["الزخة","المعدل المعلن","ما يُرى عادة"],rows:[["البرشاويات","100","30 إلى 50"],["الربعيات","120","نحو 25"]],
  draw(){const rh=50,top=8,R=272,len=258,x=v=>R-len*v/130,yb=top+2*rh,s=chSvg(yb+24,"شهب البرشاويات: المعلن 100 في الساعة، وما تراه 30 إلى 50. والربعيات: المعلن 120، وما تراه نحو 25");
    [0,50,100].forEach(v=>{const xx=chR(x(v));s.append(chN("line",{x1:xx,x2:xx,y1:top,y2:yb,class:v?"ch-grid":"ch-zero"}),chT(xx,yb+17,String(v),"ch-tick","m"));});
    [["البرشاويات",100,30,50,"30 إلى 50"],["الربعيات",120,25,25,"نحو 25"]].forEach(([n,a,b1,b2,bl],i)=>{const cy=top+i*rh+rh/2,xa=x(a),x1=x(b1),x2=x(b2);
      s.append(chT(CH_W-6,cy+4.5,n,"ch-name","r"),chN("line",{x1:chR(xa),x2:chR(x2),y1:cy,y2:cy,class:"ch-link"}),
        chTip(b1===b2?chN("circle",{cx:chR(x1),cy,r:7,class:"ch-m ch-c2 ch-ring"}):chN("rect",{x:chR(x2),y:cy-7,width:chR(x1-x2),height:14,rx:7,class:"ch-m ch-c2 ch-ring"}),n+": ما تراه "+bl),
        chTip(chN("circle",{cx:chR(xa),cy,r:7,class:"ch-m ch-c1 ch-ring"}),n+": المعلن "+a),
        chT(xa,cy-13,String(a),"ch-val","m"),chT((x1+x2)/2,cy+23,bl,"ch-val","m"));});
    return s;}}
};
function chartFor(e){const c=e&&CHARTS[e.id];if(!c)return null;
  const f=el("figure","chart");f.dataset.chart=e.id;f.append(el("figcaption","ch-t",c.t),c.draw());
  if(c.key){const k=el("div","ch-key");c.key.forEach(([n,cls])=>{const i=el("span");i.append(el("i","ch-sw "+cls),n);k.append(i);});f.append(k);}
  if(c.note)f.append(el("p","ch-note",c.note));
  if(c.src){const p=el("p","ch-src");c.src.forEach(x=>{if(typeof x==="string")return p.append(x);const a=el("a",null,x[0]);a.href=x[1];if(x[1][0]!=="#"){a.target="_blank";a.rel="noopener noreferrer";}p.append(a);});f.append(p);}
  const d=el("details","ch-tbl"),sm=el("summary"),tb=el("table"),hd=el("thead"),hr=el("tr"),bd=el("tbody");
  sm.append(el("span","ch-op","اعرض الأرقام"),el("span","ch-cl","أخفِ الأرقام"));
  c.cols.forEach(h=>{const th=el("th",null,h);th.scope="col";hr.append(th);});hd.append(hr);
  c.rows.forEach(r=>{const tr=el("tr");r.forEach((v,i)=>{const td=el(i?"td":"th");if(!i)td.scope="row";
    if(/^[−-]\d/.test(v)){const n=el("span",null,v);n.dir="ltr";td.append(n);}else td.textContent=v;tr.append(td);});bd.append(tr);});
  tb.append(hd,bd);d.append(sm,tb);f.append(d);return f;}
'''
rep('''@media (prefers-reduced-motion:reduce){.fun-b.hit{animation:none}}
</style>''','''@media (prefers-reduced-motion:reduce){.fun-b.hit{animation:none}}
'''+CSS+'''</style>''')
# الرسم تحت الجواب ومصدره، وقبل تعليقات «وضع المزح»: في نتائج البحث وفي صفحة القسم
rep('''    {const fx=funFor(e);if(fx)ans.append(fx);}''','''    {const cx=chartFor(e);if(cx)ans.append(cx);}
    {const fx=funFor(e);if(fx)ans.append(fx);}''',2)
rep('''function funFor(e){''',JS+'''function funFor(e){''')
rep('''const CHANGELOG=[
''','''const CHANGELOG=[
 {v:"1.11",date:"2026-12-04",title:"رسومات بيانية",fixes:[],items:[
  "رسومات بيانية جديدة داخل سبع معلومات: أحجام الكواكب بمقياس واحد، ومتوسط حرارتها، ومدة دورانها حول نفسها، وأطوال الصواريخ بجانب تمثال الحرية، ومم يتكون الكون، وكم يحتاج الضوء ليصلنا، والمعدل المعلن للشهب وما تراه فعلًا.",
  "لكل رسم مصدر أرقامه، وزر «اعرض الأرقام» لمن يريدها مكتوبة في جدول، وألوان واضحة في المظهرين الفاتح والداكن ولمن عنده عمى ألوان."]},
''')
rep('''<small class="ver">الإصدار 1.10.3 · آخر تحديث 4 ديسمبر 2026</small>''','''<small class="ver">الإصدار 1.11 · آخر تحديث 4 ديسمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
print('patch96 ok')
