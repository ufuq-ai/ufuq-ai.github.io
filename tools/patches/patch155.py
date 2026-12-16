# 2.21 «أسرار بطابعها 2» (16 ديسمبر 2026): الدفعة الثانية من تطوير المفاجآت المخفية بصريًا: آليات القتل والسرك الرقمي وجيومتري داش.
# لحظات ظهور جديدة (EGG_FX.md وcircus وdash)، ومشاهد متحركة في رأس بطاقاتها (EGG_SCENE.drone وexit وdash)، وألوان من عوالمها.
# وظلام أعمق للحظة هولو نايت في الوضع الفاتح. الأبواب ومدد الظهور كما هي. يُطبَّق بعد patch154 (2.20).
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)
JS_OLD="/* المفاجآت السبع: تُحفظ في جهاز الزائر فقط"
JS_NEW=r"""/* 2.21: الدفعة الثانية من «أسرار بطابعها»: آليات القتل، والسرك الرقمي، وجيومتري داش. */
/* آليات القتل: عدسة درون تمسح الشاشة، وأشرطة تحذير تنزلق، ثم يعبر الدرون */
EGG_FX.md=fx=>{fx.innerHTML='<span class="fx-haz t"></span><span class="fx-haz b"></span><span class="fx-hud"><b></b><b></b><b></b><b></b></span><span class="fx-grid"></span><span class="fx-scan"></span><p class="fx-msg"><span>جارٍ البحث عن «السولفر»…</span><span>لم يُعثر عليه ✓</span></p><span class="fx-drone">'+EGG_DRONE+'</span>';};
/* السرك الرقمي: تنزل الستارة، وتدور الأضواء، ويتطاير ورق ملون */
EGG_FX.circus=fx=>{let c="";const C=["#ffd84a","#e8364a","#3a4bd8","#f6efe6","#7dffb0"];for(let i=0;i<26;i++)c+=`<i style="left:${(Math.random()*100).toFixed(1)}%;--c:${C[i%5]};--t:${(1.1+Math.random()*.8).toFixed(2)}s;--d:${(.5+Math.random()*.6).toFixed(2)}s;--r:${Math.round(Math.random()*720-360)}deg;--x:${Math.round(Math.random()*80-40)}px"></i>`;
  fx.innerHTML=`<div class="fx-curtain"></div><span class="fx-beam l"></span><span class="fx-beam r"></span>${c}<p class="fx-noexit">لا يوجد مخرج!</p>`;};
/* جيومتري داش: أرضية نيون بمنظور، ومكعب يقفز على الإيقاع، وحلقات عند كل قفزة */
EGG_FX.dash=fx=>{let s="";[20,50,80].forEach(p=>s+=`<span class="fx-spike" style="left:${p}%"></span><span class="fx-ring" style="left:${p}%"></span>`);fx.innerHTML=`<span class="fx-floor"></span><div class="fx-lane">${s}<span class="fx-ground"></span><span class="fx-cube"></span></div>`;};

EGG_SCENE.drone=()=>`<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs><linearGradient id="esd-s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1610"/><stop offset=".7" stop-color="#7a3a22"/><stop offset="1" stop-color="#b8643c"/></linearGradient></defs>
<rect width="400" height="150" fill="url(#esd-s)"/><circle cx="318" cy="38" r="8" fill="#f2e7c9" opacity=".75"/><circle cx="318" cy="38" r="18" fill="#f2e7c9" opacity=".12"/>
<path d="M0 108Q60 92 120 102T240 98Q300 88 400 104V150H0Z" fill="#8c4527"/><path d="M0 124Q80 112 160 122T320 118Q360 114 400 120V150H0Z" fill="#5e2c17"/>
<ellipse class="es-shad" cx="200" cy="128" rx="22" ry="3.5" fill="#2a1208" opacity=".55"/>
<path class="es-path" d="M70 96Q110 40 160 64T200 70" fill="none" stroke="#ffd400" stroke-width="1.2" stroke-dasharray="2 5" opacity=".7"/>
<g transform="translate(200 70)"><g class="es-heli">
<g class="es-rot"><ellipse cx="0" cy="-26" rx="34" ry="2.2" fill="#e8e2d0" opacity=".55"/><ellipse cx="0" cy="-20" rx="34" ry="2.2" fill="#e8e2d0" opacity=".45"/></g>
<path d="M0 -27V2" stroke="#cfc8b4" stroke-width="1.8"/><circle cx="0" cy="-30" r="2.4" fill="#cfc8b4"/>
<rect x="-9" y="0" width="18" height="13" rx="2.5" fill="#d9d2be"/><rect x="-6" y="3" width="12" height="4" rx="1" fill="#1a1410"/><circle class="es-eye" cx="-3" cy="5" r="1.2" fill="#ffd400"/><circle class="es-eye" cx="3" cy="5" r="1.2" fill="#ffd400"/>
<path d="M-8 13L-16 30M8 13L16 30M-3 13L-6 30M3 13L6 30" stroke="#cfc8b4" stroke-width="1.3"/><rect x="-12" y="-6" width="24" height="5" rx="1" fill="#3a3326"/></g></g>
<g class="es-hudc" fill="none" stroke="#ffd400" stroke-width="2"><path d="M38 28V14H54M362 28V14H346M38 122V136H54M362 122V136H346"/></g>
<text class="es-ro" x="46" y="34" font-family="'IBM Plex Mono',monospace" font-size="9" fill="#ffd400">FLIGHTS 72 · 2021–2024</text></svg><span class="es-tag">إنجينيويتي · المريخ 2021</span>`;

EGG_SCENE.exit=()=>{let st="",gx="";const r=mulberry32(2023);for(let i=0;i<14;i++){const a=r()*Math.PI*2,R=6+r()*26;gx+=`<circle cx="${(Math.cos(a)*R).toFixed(1)}" cy="${(Math.sin(a)*R).toFixed(1)}" r="${(1+r()*1.3).toFixed(1)}"/>`;}
  for(let i=0;i<12;i++)st+=`<path d="M200 -40L${-20+i*40} 150L${i*40} 150Z" fill="${i%2?"#f6efe6":"#e8364a"}"/>`;
  let ck="";for(let row=0;row<3;row++)for(let col=0;col<14;col++)if((row+col)%2)ck+=`<rect x="${col*30-10+row*4}" y="${122+row*10}" width="30" height="10"/>`;
  return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs><clipPath id="esx-c"><rect width="400" height="122"/></clipPath><radialGradient id="esx-b" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#5a74ff"/><stop offset="1" stop-color="#1d2a9c"/></radialGradient></defs>
<rect width="400" height="150" fill="#141a5c"/><g clip-path="url(#esx-c)" opacity=".38">${st}</g><rect width="400" height="122" fill="#141a5c" opacity=".45"/>
<rect y="120" width="400" height="30" fill="#f6efe6"/><g fill="#1b1242">${ck}</g>
<path class="es-spot" d="M70 0L150 122H-10Z" fill="#fff6c8" opacity=".12"/><path class="es-spot b" d="M330 0L410 122H250Z" fill="#fff6c8" opacity=".12"/>
<g transform="translate(200 66)"><g class="es-bal"><circle r="42" fill="url(#esx-b)"/><g class="es-gx" fill="#ffd84a">${gx}</g><ellipse cx="-14" cy="-18" rx="9" ry="5" fill="#fff" opacity=".28" transform="rotate(-30 -14 -18)"/><path d="M-4 41L0 47L4 41Z" fill="#1d2a9c"/></g><path d="M0 47Q-6 58 2 66T-2 84" fill="none" stroke="#f6efe6" stroke-width="1.2" opacity=".7"/></g></svg><span class="es-tag">الكون بالون بلا حافة</span>`;};

EGG_SCENE.dash=()=>{let g="";for(let i=-6;i<=6;i++)g+=`<path d="M${200+i*14} 112L${200+i*70} 150"/>`;[118,126,138].forEach(y=>g+=`<path d="M0 ${y}H400"/>`);
  return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs><linearGradient id="esg-d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0624"/><stop offset=".75" stop-color="#2a0f6e"/><stop offset="1" stop-color="#14063a"/></linearGradient><radialGradient id="esg-s"><stop offset="0" stop-color="#fff3b0"/><stop offset=".45" stop-color="#ffd84a"/><stop offset="1" stop-color="#ffd84a" stop-opacity="0"/></radialGradient></defs>
<rect width="400" height="150" fill="url(#esg-d)"/><g fill="#f4f1ff" opacity=".7"><circle cx="60" cy="22" r=".9"/><circle cx="190" cy="14" r="1.1"/><circle cx="246" cy="44" r=".8"/><circle cx="160" cy="40" r=".7"/><circle cx="372" cy="78" r=".9"/></g><g fill="rgba(139,92,255,.12)" stroke="#8b5cff" stroke-width="1.4" opacity=".7"><rect x="36" y="88" width="24" height="24"/><rect x="36" y="64" width="24" height="24"/><rect x="60" y="88" width="24" height="24"/><rect x="344" y="76" width="18" height="18"/><rect x="344" y="94" width="18" height="18"/><rect x="326" y="94" width="18" height="18"/><rect x="170" y="94" width="18" height="18"/></g><circle class="es-sun" cx="318" cy="34" r="30" fill="url(#esg-s)"/>
<g class="es-rays" stroke="#ffd84a" stroke-width="1.2" opacity=".55"><path d="M118 18L124.4 68"/><path d="M106 18L110.6 54"/><path d="M130 18L136 66"/></g>
<g stroke="#4fe3ff" stroke-width="1" opacity=".35" fill="none">${g}</g><path d="M0 112H400" stroke="#4fe3ff" stroke-width="2.5"/><path d="M0 112H400" stroke="#4fe3ff" stroke-width="8" opacity=".18"/>
<path d="M116 112L121 54L126 112Z" fill="#ff4fd8"/><path d="M116 112L121 54L126 112Z" fill="none" stroke="#ffe9fb" stroke-width="1" opacity=".6"/><path d="M121 58L119 52L123 52Z" fill="#ffd84a"/><path d="M124 112H131" stroke="#0a0624" stroke-width="3"/>
<text x="134" y="64" font-family="'IBM Plex Mono',monospace" font-size="12" font-weight="700" fill="#ffd84a">7.2°</text>
<g fill="#ffd84a"><path d="M220 112L230 94L240 112Z"/><path d="M300 112L310 94L320 112Z"/></g>
<g transform="translate(262 101)"><g class="es-run"><g class="es-cb"><rect x="-10" y="-10" width="20" height="20" rx="3" fill="#8b5cff" stroke="#ffe9fb" stroke-width="2"/><rect x="-4" y="-4" width="8" height="8" rx="1" fill="#ffe9fb" opacity=".8"/></g></g></g></svg><span class="es-tag">7.2° = 1/50 من الدائرة</span>`;};
/* المفاجآت السبع: تُحفظ في جهاز الزائر فقط"""
CSS_OLD="/* قبو أفق الذكاء */"
CSS_NEW=r"""/* 2.21: أسرار بطابعها، الدفعة الثانية.
   آليات القتل: أصفر التحذير على غبار المريخ. السرك الرقمي: أحمر الخيمة وعاجها وذهب الأضواء على أزرق ملكي. جيومتري داش: نيون سماوي ووردي وأصفر على بنفسجي ليلي. */
.egg-pop[data-egg=drone]{--eg-a:#ffd400;--eg-b:#ff7a3d;--eg-bg:#120c08;--eg-line:rgba(255,212,0,.32);--eg-btn:#ffd400;--eg-ink:#1a1200}
.egg-pop[data-egg=exit]{--eg-a:#ffd84a;--eg-b:#e8364a;--eg-bg:#10154a;--eg-line:rgba(255,216,74,.35);--eg-btn:#ffd84a;--eg-ink:#1b1242}
.egg-pop[data-egg=dash]{--eg-a:#4fe3ff;--eg-b:#ff4fd8;--eg-bg:#0d0628;--eg-line:rgba(79,227,255,.35);--eg-btn:#4fe3ff;--eg-ink:#06122a}
.egg-pop[data-egg=drone] .egg-card{background:repeating-linear-gradient(135deg,rgba(255,212,0,.06) 0 10px,transparent 10px 20px) top/100% 6px no-repeat,radial-gradient(90% 45% at 100% 100%,rgba(184,100,60,.22),transparent 62%),linear-gradient(180deg,#140d09,#0b0806)}
.egg-pop[data-egg=exit] .egg-card{background:radial-gradient(80% 40% at 50% 100%,rgba(232,54,74,.2),transparent 65%),linear-gradient(180deg,#121852,#0b0f36)}
.egg-pop[data-egg=dash] .egg-card{background:linear-gradient(rgba(79,227,255,.05) 1px,transparent 1px) 0 0/22px 22px,linear-gradient(90deg,rgba(79,227,255,.05) 1px,transparent 1px) 0 0/22px 22px,radial-gradient(90% 45% at 0% 100%,rgba(255,79,216,.18),transparent 62%),#0d0628}
.egg-pop[data-egg=drone] h3{color:#fff6cc;text-shadow:0 0 14px rgba(255,212,0,.35)}
.egg-pop[data-egg=exit] h3{color:#ffd84a;-webkit-text-stroke:1px #1b1242;paint-order:stroke fill;text-shadow:0 3px 0 #e8364a}
.egg-pop[data-egg=dash] h3{color:#fff;text-shadow:0 0 10px rgba(79,227,255,.8),0 0 24px rgba(255,79,216,.45)}
.es-hudc{opacity:.85}
/* هولو نايت (من الدفعة الأولى): الظلام أعمق في الوضع الفاتح أيضًا */
.egg-fx-hk{background:radial-gradient(120% 80% at 50% 100%,rgba(10,16,30,.84),rgba(2,3,7,.98))}
/* لحظات الظهور */
.fx-haz{position:absolute;left:0;right:0;height:18px;background:repeating-linear-gradient(135deg,#ffd400 0 14px,#141008 14px 28px);opacity:.9}
.fx-haz.t{top:0}.fx-haz.b{bottom:0}
.fx-hud{position:absolute;inset:12%}
.fx-hud b{position:absolute;width:34px;height:34px;border:3px solid #ffd400;filter:drop-shadow(0 0 6px rgba(255,212,0,.6))}
.fx-hud b:nth-child(1){top:0;left:0;border-width:3px 0 0 3px}.fx-hud b:nth-child(2){top:0;right:0;border-width:3px 3px 0 0}.fx-hud b:nth-child(3){bottom:0;left:0;border-width:0 0 3px 3px}.fx-hud b:nth-child(4){bottom:0;right:0;border-width:0 3px 3px 0}
.fx-grid{position:absolute;inset:0;background:linear-gradient(rgba(255,212,0,.07) 1px,transparent 1px) 0 0/100% 26px,linear-gradient(90deg,rgba(255,212,0,.07) 1px,transparent 1px) 0 0/26px 100%}
.egg-fx-circus i{position:absolute;top:-16px;width:8px;height:12px;border-radius:2px;background:var(--c);opacity:0}
.fx-beam{position:absolute;top:-10%;width:46vw;height:120%;background:linear-gradient(180deg,rgba(255,246,200,.45),rgba(255,246,200,0) 85%);clip-path:polygon(45% 0,55% 0,100% 100%,0 100%);opacity:0}
.fx-beam.l{left:-6vw;transform-origin:50% 0}.fx-beam.r{right:-6vw;transform-origin:50% 0}
.fx-floor{position:absolute;left:-30%;right:-30%;top:calc(34% + 160px);height:60%;background:linear-gradient(rgba(79,227,255,.45) 2px,transparent 2px) 0 0/100% 34px,linear-gradient(90deg,rgba(79,227,255,.45) 2px,transparent 2px) 0 0/46px 100%;transform:perspective(260px) rotateX(58deg);transform-origin:top;-webkit-mask-image:linear-gradient(#000,transparent);mask-image:linear-gradient(#000,transparent)}
.fx-ring{position:absolute;bottom:52px;width:16px;height:16px;margin-left:3px;border-radius:50%;border:2px solid #ffe9fb;opacity:0}
@media (prefers-reduced-motion:no-preference){
/* آليات القتل */
.es-heli{animation:es-hover 2.4s ease-in-out infinite alternate}
@keyframes es-hover{from{transform:translateY(-4px)}to{transform:translateY(4px)}}
.es-shad{transform-box:fill-box;transform-origin:center;animation:es-shad 2.4s ease-in-out infinite alternate}
@keyframes es-shad{from{transform:scaleX(.82);opacity:.4}to{transform:none;opacity:.6}}
.es-rot ellipse{transform-box:fill-box;transform-origin:center;animation:es-spin .12s linear infinite alternate}
.es-rot ellipse+ellipse{animation-direction:alternate-reverse}
@keyframes es-spin{from{transform:scaleX(1)}to{transform:scaleX(.25)}}
.es-eye{animation:es-blinkeye 3.5s steps(1) 1s infinite}
@keyframes es-blinkeye{0%,94%{opacity:1}95%,100%{opacity:0}}
.es-path{animation:es-march 1.2s linear infinite}
@keyframes es-march{to{stroke-dashoffset:-14}}
.es-hudc{animation:es-hudin .5s cubic-bezier(.3,1.3,.5,1) .2s both}
@keyframes es-hudin{from{opacity:0;transform:scale(1.08)}to{opacity:.85;transform:none}}
.es-hudc{transform-box:view-box;transform-origin:center}
.es-ro{animation:fx-blink .25s steps(2) .3s 4}
.egg-fx-md{animation:fxfade 2.6s both}
.fx-haz.t{animation:fx-hazl 2.6s linear both}.fx-haz.b{animation:fx-hazr 2.6s linear both}
@keyframes fx-hazl{from{background-position:0 0}to{background-position:-280px 0}}
@keyframes fx-hazr{from{background-position:0 0}to{background-position:280px 0}}
.fx-hud{animation:fx-hudz .45s cubic-bezier(.3,1.3,.5,1) both}
@keyframes fx-hudz{from{transform:scale(1.4);opacity:0}to{transform:none;opacity:1}}
/* السرك الرقمي */
.es-bal{animation:es-inflate 2.4s ease-in-out .2s both}
@keyframes es-inflate{0%{transform:scale(.55)}60%{transform:scale(1.04)}100%{transform:none}}
.es-gx{animation:es-spread 2.4s ease-in-out .2s both}
@keyframes es-spread{from{transform:scale(.4)}to{transform:none}}
.es-spot{transform-box:view-box;transform-origin:70px 0;animation:es-sway 3.2s ease-in-out infinite alternate}
.es-spot.b{transform-origin:330px 0;animation-direction:alternate-reverse}
@keyframes es-sway{from{transform:rotate(-12deg)}to{transform:rotate(12deg)}}
.egg-pop[data-egg=exit] h3{animation:es-bounce .7s cubic-bezier(.3,1.6,.5,1) .3s both}
@keyframes es-bounce{from{transform:scale(.6) rotate(-4deg);opacity:0}to{transform:none;opacity:1}}
.egg-fx-circus i{animation:fx-conf var(--t) ease-in var(--d) forwards}
@keyframes fx-conf{0%{opacity:1;transform:translate(0,0) rotate(0)}100%{opacity:1;transform:translate(var(--x),110vh) rotate(var(--r))}}
.fx-beam{animation:fx-beam 2.3s ease-in-out both}
.fx-beam.r{animation-name:fx-beamr}
@keyframes fx-beam{0%,20%{opacity:0;transform:rotate(-25deg)}35%{opacity:1}70%{opacity:1;transform:rotate(18deg)}100%{opacity:0;transform:rotate(10deg)}}
@keyframes fx-beamr{0%,20%{opacity:0;transform:rotate(25deg)}35%{opacity:1}70%{opacity:1;transform:rotate(-18deg)}100%{opacity:0;transform:rotate(-10deg)}}
/* جيومتري داش */
.es-run{animation:es-runx 2.6s linear infinite}
@keyframes es-runx{from{transform:translateX(-300px)}to{transform:translateX(160px)}}
.es-cb{transform-box:fill-box;transform-origin:center;animation:es-jumpy 2.6s linear infinite}
@keyframes es-jumpy{0%,50%,66%,68%,84%,100%{transform:none}58%{transform:translateY(-26px) rotate(90deg)}76%{transform:translateY(-26px) rotate(180deg)}}
.es-sun{transform-box:fill-box;transform-origin:center;animation:es-pulse .65s ease-out infinite}
@keyframes es-pulse{0%{transform:scale(1.15)}100%{transform:none}}
.egg-pop[data-egg=dash] h3{animation:es-neon .65s ease-out 3}
@keyframes es-neon{0%{text-shadow:0 0 16px rgba(79,227,255,1),0 0 34px rgba(255,79,216,.8)}100%{text-shadow:0 0 10px rgba(79,227,255,.8),0 0 24px rgba(255,79,216,.45)}}
.fx-floor{animation:fx-floor .4s linear infinite}
@keyframes fx-floor{from{background-position:0 0,0 0}to{background-position:0 34px,0 0}}
.fx-ring:nth-of-type(2){animation:fx-ring .5s ease-out .62s both}
.fx-ring:nth-of-type(4){animation:fx-ring .5s ease-out 1.21s both}
.fx-ring:nth-of-type(6){animation:fx-ring .5s ease-out 1.8s both}
@keyframes fx-ring{0%{opacity:1;transform:scale(.4)}100%{opacity:0;transform:scale(4)}}
}
/* قبو أفق الذكاء */"""
CL_NEW=r""" {v:"2.21",date:"2026-12-16",title:"أسرار بطابعها 2",items:["ولمفاجآت آليات القتل والسرك الرقمي وجيومتري داش لحظات ظهور جديدة: عدسة درون تمسح الشاشة بين شريطي تحذير، وستارة سرك تنزل مع الأضواء والورق الملون، ومكعب يقفز على أرضية نيون مع الإيقاع.","وفي رؤوس بطاقاتها مشاهد من قصصها: المروحية «إنجينيويتي» تحوم فوق المريخ، وبالون يتمدد فتتباعد المجرات على سطحه كما يتمدد الكون، ومسلّة إراتوستينس وظلها تحت شمس الظهر."]},
"""
edit('src/ai-horizon.html',[
 (JS_OLD,JS_NEW),(CSS_OLD,CSS_NEW),
 ("الإصدار 2.20 · آخر تحديث 16 ديسمبر 2026","الإصدار 2.21 · آخر تحديث 16 ديسمبر 2026"),
 (' {v:"2.20",date:"2026-12-16",title:"أسرار بطابعها",items:[',CL_NEW+' {v:"2.20",date:"2026-12-16",title:"أسرار بطابعها",items:['),
])
