# 2.20 «أسرار بطابعها» (16 ديسمبر 2026): تطوير المفاجآت المخفية بصريًا، الدفعة الأولى: قليتش وهولو نايت وسلكسونغ.
# لكل منها لحظة ظهور جديدة (EGG_FX)، ومشهد متحرك في رأس بطاقتها (EGG_SCENE)، وألوان بطاقة من عالمها (.egg-th).
# المشاهد مرسومة من الصفر ومستوحاة من عوالم الألعاب بلا رسوم أو شخصيات منقولة منها.
# أبواب المفاجآت ومدد ظهورها وعدّها كما هي. يُطبَّق بعد patch153 (2.19).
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
JS_NEW=r"""/* 2.20: «أسرار بطابعها». لكل مفاجأة لحظة ظهور جديدة، ومشهد متحرك في رأس بطاقتها من عالمها،
   مستوحى منه بلا رسوم أو شخصيات منقولة من الألعاب. البطاقة داكنة في الوضعين فألوانها ثابتة،
   وعند «تقليل الحركة» لا تظهر لحظة الظهور، ويقف المشهد على هيئته الأخيرة.
   الدفعة الأولى: قليتش، وهولو نايت، وسلكسونغ. الأبواب نفسها لم تتغير. */
const EGG_SCENE={};
const egHex=(r,n)=>{let s="";for(let j=0;j<n;j++)s+=Math.floor(r()*65536).toString(16).toUpperCase().padStart(4,"0")+" ";return s.trim();};
/* قليتش: الشاشة تتشقق ألوانًا، وذاكرة تتدفق، والكلمة نفسها تتكسر */
EGG_FX.glitch=fx=>{const r=mulberry32(Date.now()&65535),C=["#ff2d55","#00e5ff","#f4f1ff"];let s="",h="";
  for(let i=0;i<7;i++)s+=`<i style="top:${(r()*92).toFixed(1)}%;height:${(2+r()*7).toFixed(1)}%;--x:${Math.round(r()*60-30)}px;--d:${(r()*.4).toFixed(2)}s;--c:${C[i%3]}"></i>`;
  for(let k=0;k<14;k++)h+=`<span style="--d:${(k*.018).toFixed(3)}s">${egHex(r,6)}</span>`;
  fx.innerHTML=`<div class="fx-hexd" dir="ltr">${h}</div>${s}<b class="fx-gl" data-t="خلل">خلل</b><span class="fx-lines"></span><span class="fx-tear"></span><small class="fx-gcode" dir="ltr">FDS · 0x3F00 · CHECKSUM ERR</small>`;};
/* هولو نايت: حبر يسيل من أعلى الشاشة، وأرواح باهتة تصعد، وضربتان بالسيف، ثم وميض */
EGG_FX.hk=fx=>{let p="";for(let i=0;i<22;i++)p+=`<i style="left:${(3+Math.random()*94).toFixed(1)}%;--t:${(1.2+Math.random()*.8).toFixed(2)}s;--d:${(Math.random()*.7).toFixed(2)}s;--x:${Math.round(Math.random()*90-45)}px;--s:${(.5+Math.random()*.9).toFixed(2)}"></i>`;
  fx.innerHTML=`<span class="fx-hglow"></span><svg class="fx-ink" viewBox="0 0 400 300" preserveAspectRatio="none"><path d="M0 0H400V34C392 34 390 92 382 92S372 40 360 40 352 150 342 150 330 46 318 46 308 70 300 70 292 38 282 38 272 118 262 118 250 44 238 44 228 60 220 60 210 30 200 30 190 104 180 104 170 42 160 42 150 84 140 84 130 36 120 36 108 168 98 168 86 48 74 48 64 66 56 66 46 32 38 32 28 120 18 120 8 40 0 40Z"/></svg>${p}<svg class="fx-slash" viewBox="0 0 400 240" preserveAspectRatio="none"><path pathLength="1" d="M30 200 Q190 10 380 150"/><path class="b" pathLength="1" d="M384 50 Q200 190 16 110"/></svg><span class="fx-flash"></span>`;};
/* سلكسونغ: شبكة تُنسج، وقطرات ندى تلمع عليها، ثم إبرة تخيط الشاشة بخيط أحمر */
EGG_FX.silk=fx=>{let w="",d="";for(let a=0;a<12;a++){const t=a*Math.PI/6;w+=`<line pathLength="1" x1="200" y1="200" x2="${(200+190*Math.cos(t)).toFixed(1)}" y2="${(200+190*Math.sin(t)).toFixed(1)}" style="--d:${(a*.05).toFixed(2)}s"/>`;}
  [40,80,120,160].forEach((R,k)=>{const p=[];for(let a=0;a<12;a++){const t=a*Math.PI/6,x=(200+R*Math.cos(t)).toFixed(1),y=(200+R*Math.sin(t)).toFixed(1);p.push(x+","+y);if(k>1&&(a+k)%3===0)d+=`<circle class="fx-dew" cx="${x}" cy="${y}" r="3.2" style="--d:${(1+a*.06).toFixed(2)}s"/>`;}w+=`<polygon pathLength="1" points="${p.join(" ")}" style="--d:${(.6+k*.18).toFixed(2)}s"/>`;});
  fx.innerHTML=`<svg class="fx-web" viewBox="0 0 400 400">${w}${d}</svg><svg class="fx-stitch" viewBox="0 0 400 800" preserveAspectRatio="none"><path pathLength="1" d="M430 190C300 240 360 360 220 410S80 540 -30 650"/><path class="b" pathLength="1" d="M430 190C300 240 360 360 220 410S80 540 -30 650"/></svg><span class="fx-needle"></span>`;};

EGG_SCENE.glitch=()=>{const r=mulberry32(1977);let t="";
  for(let k=0;k<9;k++){const y=22+k*15;t+=k===5?`<text class="es-bad" x="34" y="${y}">${egHex(r,5).replace(/[0-9A-F]{4}/g,m=>r()<.5?"!?#%":m)}</text><text class="es-fix" x="34" y="${y}">${egHex(r,5)}</text>`:`<text x="34" y="${y}" style="--d:${(k*.05).toFixed(2)}s">${egHex(r,5)}</text>`;}
  return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><rect width="400" height="150" fill="#07060d"/>
<g class="es-hex" font-family="'IBM Plex Mono',monospace" font-size="10" fill="#26314d">${t}</g>
<g fill="#f4f1ff" opacity=".75"><circle cx="300" cy="18" r=".9"/><circle cx="356" cy="34" r="1.2"/><circle cx="318" cy="118" r=".8"/><circle cx="268" cy="128" r="1"/><circle cx="364" cy="104" r=".7"/><circle cx="244" cy="24" r=".7"/></g><circle cx="342" cy="70" r="15" fill="#3b82f6" opacity=".16"/><circle cx="342" cy="70" r="6.5" fill="#4f8ff7"/><path d="M338 66q3 1 2 4t3 3" fill="none" stroke="#7dffb0" stroke-width="1.4" opacity=".8"/>
<g class="es-wave" fill="none" stroke="#00e5ff" stroke-width="1.6" stroke-linecap="round"><path d="M248 58q9 12 0 24" style="--d:0s"/><path d="M262 50q15 20 0 40" style="--d:.3s"/><path d="M276 42q21 28 0 56" style="--d:.6s"/></g>
<g transform="translate(222 70)"><g class="es-voy">
<path d="M-12 0L-66 -30M-8 6L-44 32M-10 -6L-36 -34" stroke="#8b92b2" stroke-width="1.4"/>
<rect x="-50" y="22" width="9" height="6" rx="1.5" fill="#6d7493" transform="rotate(36 -45 25)"/><rect x="-40" y="-36" width="8" height="7" rx="1" fill="#6d7493"/>
<rect x="-16" y="-9" width="14" height="18" rx="2" fill="#5d6380"/>
<ellipse cx="0" cy="0" rx="9" ry="25" fill="#e6e9f5"/><ellipse cx="2" cy="0" rx="5" ry="17" fill="#c9cee2"/><path d="M2 0H15" stroke="#e6e9f5" stroke-width="1.6"/><circle cx="15" cy="0" r="1.8" fill="#ffd796"/></g></g>
<rect class="es-scan" x="0" y="0" width="400" height="2" fill="#00e5ff"/></svg><span class="es-tag">فوييجر 1 · على بعد 24 مليار كم</span>`;};

EGG_SCENE.hk=()=>{let m="";const r=mulberry32(1947);for(let i=0;i<16;i++)m+=`<circle cx="${(20+r()*360).toFixed(0)}" cy="${(30+r()*100).toFixed(0)}" r="${(.8+r()*1.6).toFixed(1)}" style="--t:${(3+r()*3).toFixed(1)}s;--d:-${(r()*5).toFixed(1)}s"/>`;
  return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs><radialGradient id="esh-g" cx=".5" cy=".6" r=".65"><stop offset="0" stop-color="#22385c"/><stop offset=".55" stop-color="#0c1322"/><stop offset="1" stop-color="#05070d"/></radialGradient><radialGradient id="esh-l"><stop offset="0" stop-color="#eaf6ff" stop-opacity=".5"/><stop offset="1" stop-color="#eaf6ff" stop-opacity="0"/></radialGradient></defs>
<rect width="400" height="150" fill="url(#esh-g)"/><circle class="es-lamp" cx="200" cy="74" r="66" fill="url(#esh-l)"/>
<g class="es-motes" fill="#eaf6ff">${m}</g>
<g class="es-rise"><path class="es-trail" d="M200 120V150" stroke="#eaf6ff" stroke-width="6" stroke-linecap="round" opacity=".18"/><path class="es-flame" d="M194 118Q200 140 206 118Z" fill="#ffd796"/>
<path d="M200 44C206 54 208 68 208 80V114H192V80C192 68 194 54 200 44Z" fill="#eef3fb"/><path d="M192 82H200V96H192ZM200 96H208V110H200Z" fill="#131a2b"/><path d="M193 100L181 120H193ZM207 100L219 120H207Z" fill="#131a2b"/>
<circle cx="200" cy="66" r="7.5" fill="#0c1322" stroke="#9fc4ee" stroke-width="1.2"/><g class="es-fly"><ellipse cx="196.6" cy="63.5" rx="3.3" ry="1.6" fill="#cfe8ff" opacity=".75" transform="rotate(-25 196.6 63.5)"/><ellipse cx="203.4" cy="63.5" rx="3.3" ry="1.6" fill="#cfe8ff" opacity=".75" transform="rotate(25 203.4 63.5)"/></g><ellipse cx="200" cy="67.5" rx="2" ry="3.2" fill="#c9a36b"/><circle cx="198.8" cy="64.2" r="1" fill="#ff5a4a"/><circle cx="201.2" cy="64.2" r="1" fill="#ff5a4a"/></g>
<path fill="#04060b" d="M0 0H400V22L388 30L380 18L366 44L354 16L338 26L326 12L312 34L298 14L284 22L270 10L256 30L240 12L226 20L214 8L200 16L186 8L172 24L160 12L146 36L132 14L118 26L104 10L92 40L78 16L64 26L50 12L38 32L24 14L12 28L0 18Z"/>
<path fill="#04060b" d="M0 150V132Q30 120 60 128T120 124Q150 116 176 126L188 130H212L224 126Q250 116 280 124T340 128Q370 120 400 130V150Z"/></svg><span class="es-tag">صاروخ «في-2» · 1947</span>`;};

EGG_SCENE.silk=()=>{const cx=140,cy=80;let sp="",dw="",s="";
  for(let a=0;a<12;a++){const t=a*Math.PI/6;sp+=`<line pathLength="1" x1="${cx}" y1="${cy}" x2="${(cx+58*Math.cos(t)).toFixed(1)}" y2="${(cy+58*Math.sin(t)).toFixed(1)}" style="--d:${(.15+a*.04).toFixed(2)}s"/>`;}
  for(let i=0;i<=120;i++){const t=i/120*Math.PI*9,R=7+45*i/120;s+=(i?"L":"M")+(cx+R*Math.cos(t)).toFixed(1)+" "+(cy+R*Math.sin(t)).toFixed(1);}
  [[3,28],[7,40],[1,47],[10,34],[5,52],[9,20]].forEach(([a,R],i)=>{const t=a*Math.PI/6;dw+=`<circle class="es-dew" cx="${(cx+R*Math.cos(t)).toFixed(1)}" cy="${(cy+R*Math.sin(t)).toFixed(1)}" r="2" style="--d:${(i*.4).toFixed(1)}s"/>`;});
  return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs><linearGradient id="ess-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2c0d24"/><stop offset="1" stop-color="#0b0513"/></linearGradient><linearGradient id="ess-e" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4ff"/><stop offset=".1" stop-color="#2a63c4"/><stop offset="1" stop-color="#0e2350"/></linearGradient></defs>
<rect width="400" height="150" fill="url(#ess-g)"/><g fill="#f3eefe" opacity=".7"><circle cx="250" cy="22" r="1"/><circle cx="312" cy="48" r=".8"/><circle cx="360" cy="18" r="1.2"/><circle cx="214" cy="60" r=".7"/><circle cx="386" cy="70" r=".8"/></g>
<circle cx="330" cy="372" r="250" fill="url(#ess-e)"/><circle cx="330" cy="372" r="252" fill="none" stroke="#9fd6ff" stroke-width="2" opacity=".35"/>
<g class="es-web" fill="none" stroke="#f3eefe" stroke-width=".9" opacity=".85">${sp}<path class="es-spi" pathLength="1" d="${s}"/></g>
<g fill="#eaf6ff">${dw}</g>
<path class="es-drag" d="M${cx} 0V${cy-6}" stroke="#f3eefe" stroke-width=".8" opacity=".6"/>
<g transform="translate(${cx} ${cy})"><g class="es-spd"><g stroke="#e9e2f7" stroke-width="1.1" fill="none" stroke-linecap="round"><path d="M-2 -2L-9 -9L-12 -4M-2 0L-11 -2L-14 3M-2 2L-10 6L-12 12M-1 4L-6 11L-6 16M2 -2L9 -9L12 -4M2 0L11 -2L14 3M2 2L10 6L12 12M1 4L6 11L6 16"/></g><circle cx="0" cy="-3.5" r="3" fill="#e9e2f7"/><ellipse cx="0" cy="4" rx="4.6" ry="6" fill="#e9e2f7"/><path d="M0 1V7M-2 4H2" stroke="#c8283f" stroke-width="1.2"/></g></g>
<path class="es-thr" pathLength="1" d="M410 26C356 6 330 62 284 44S250 24 232 36" fill="none" stroke="#e23b4f" stroke-width="1.8" stroke-linecap="round"/>
<g class="es-ndl"><path d="M232 36L202 47" stroke="#e8e6f2" stroke-width="2.2" stroke-linecap="round"/><ellipse cx="229" cy="37" rx="2.6" ry="1.1" fill="none" stroke="#2c0d24" stroke-width=".9" transform="rotate(-20 229 37)"/></g></svg><span class="es-tag">سكايلاب 3 · 1973</span>`;};
/* المفاجآت السبع: تُحفظ في جهاز الزائر فقط"""
CSS_OLD="/* قبو أفق الذكاء */"
CSS_NEW=r"""/* 2.20: أسرار بطابعها. البطاقة داكنة في الوضعين، ولكل سر ألوانه:
   قليتش: سماوي الشاشة وقرمزي الخلل على أسود. هولو نايت: ضوء أرواح باهت على حبر كهف. سلكسونغ: حرير عاجي وخيط أحمر على غسق. */
.egg-pop{background:rgba(5,4,12,.62);-webkit-backdrop-filter:blur(5px);backdrop-filter:blur(5px)}
.egg-pop[data-egg=glitch]{--eg-a:#00e5ff;--eg-b:#ff2d55;--eg-bg:#07060d;--eg-line:rgba(0,229,255,.34);--eg-btn:#00e5ff;--eg-ink:#00151a}
.egg-pop[data-egg=hk]{--eg-a:#cfe8ff;--eg-b:#7fa8dc;--eg-bg:#090d18;--eg-line:rgba(207,232,255,.24);--eg-btn:#e6f2ff;--eg-ink:#07101e}
.egg-pop[data-egg=silk]{--eg-a:#ff9aa8;--eg-b:#c8283f;--eg-bg:#140712;--eg-line:rgba(255,154,168,.34);--eg-btn:#c8283f;--eg-ink:#fff}
.egg-th .egg-card{border-color:var(--eg-line);box-shadow:0 24px 70px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.06)}
.egg-pop[data-egg=glitch] .egg-card{background:repeating-linear-gradient(0deg,rgba(255,255,255,.022) 0 1px,transparent 1px 3px),radial-gradient(90% 50% at 100% 100%,rgba(255,45,85,.13),transparent 60%),#07060d}
.egg-pop[data-egg=hk] .egg-card{background:radial-gradient(90% 40% at 50% 100%,rgba(127,168,220,.12),transparent 70%),linear-gradient(180deg,#0a0f1c,#06080f)}
.egg-pop[data-egg=silk] .egg-card{background:radial-gradient(90% 45% at 0% 100%,rgba(200,40,63,.2),transparent 62%),linear-gradient(170deg,#170816,#0d0511)}
.egg-art.egg-scene{position:relative;display:block;flex:none;margin:-18px -18px 6px;height:150px;overflow:hidden;border-radius:17px 17px 0 0}
.egg-scene svg{display:block;width:100%;height:100%}
.egg-scene::after{content:"";position:absolute;inset:auto 0 0;height:44px;background:linear-gradient(rgba(0,0,0,0),var(--eg-bg));pointer-events:none}
.es-tag{position:absolute;z-index:1;inset-inline-start:12px;bottom:10px;font-size:.74rem;line-height:1.5;padding:2px 10px;border-radius:999px;background:rgba(0,0,0,.5);border:1px solid var(--eg-line);color:var(--eg-a)}
.egg-th .egg-card .kick{align-self:flex-start;display:inline-flex;align-items:center;gap:7px;font-size:.8rem;padding:2px 11px;border-radius:999px;border:1px solid var(--eg-line);background:rgba(255,255,255,.04);color:var(--eg-a)}
.egg-th .egg-card .kick::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--eg-a);box-shadow:0 0 8px var(--eg-a)}
.egg-th .egg-card .egg-wink{color:var(--eg-a)}
.egg-th .egg-card>p:not(.egg-wink){color:#e9e6f4}
.egg-th .egg-card a{color:var(--eg-a)}
.egg-th .egg-acts .btn-accent{background:var(--eg-btn);color:var(--eg-ink);border-color:transparent}
.egg-th .egg-acts .btn-ghost{border-color:var(--eg-line);color:#f1eefa}
.egg-th .egg-prog{color:var(--eg-a)}
.egg-th .egg-bar::after{background:linear-gradient(90deg,var(--eg-a),var(--eg-b))}
.egg-th .egx::before{background:linear-gradient(90deg,transparent,var(--eg-a),transparent)}
.egg-pop[data-egg=glitch] h3{color:#f4f1ff;text-shadow:1.5px 0 rgba(255,45,85,.75),-1.5px 0 rgba(0,229,255,.75)}
.egg-pop[data-egg=hk] h3{color:#f2f7ff;text-shadow:0 0 18px rgba(170,210,255,.45)}
.egg-pop[data-egg=silk] h3{color:#fff;align-self:flex-start;padding-bottom:6px;background:repeating-linear-gradient(90deg,#e23b4f 0 9px,transparent 9px 13px) right bottom/100% 2px no-repeat}
/* المشاهد في هيئتها الأخيرة (هكذا تبقى عند «تقليل الحركة») */
.es-bad{fill:#ff2d55;opacity:0}
.es-fix{fill:#7dffb0}
.es-scan{opacity:0}
.es-wave path{opacity:.85}
/* لحظات الظهور */
.egg-fx-glitch{background:radial-gradient(circle at 50% 45%,rgba(20,10,40,.78),rgba(4,3,10,.96))}
.egg-fx-glitch i{background:var(--c);opacity:.5}
.fx-hexd{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:space-around;padding:10px 14px;font-family:var(--f-mono,"IBM Plex Mono",monospace);font-size:clamp(.7rem,3.2vw,.95rem);color:rgba(0,229,255,.32);white-space:nowrap;overflow:hidden}
.fx-hexd span:nth-child(5n+2){color:rgba(255,45,85,.55)}
.fx-gl::before,.fx-gl::after{content:attr(data-t);position:absolute;inset:0;display:grid;place-items:center;pointer-events:none}
.fx-gl::before{color:#ff2d55;mix-blend-mode:screen;clip-path:inset(10% 0 55% 0);transform:translateX(-7px)}
.fx-gl::after{color:#00e5ff;mix-blend-mode:screen;clip-path:inset(60% 0 8% 0);transform:translateX(7px)}
.fx-tear{position:absolute;left:0;right:0;top:58%;height:9%;background:linear-gradient(90deg,rgba(0,229,255,.0),rgba(0,229,255,.35),rgba(255,45,85,.35),rgba(255,45,85,0));mix-blend-mode:screen}
.fx-gcode{position:absolute;left:0;right:0;bottom:calc(18% + env(safe-area-inset-bottom,0px));text-align:center;font-family:var(--f-mono,"IBM Plex Mono",monospace);font-size:.8rem;color:#ff2d55;text-shadow:0 0 10px rgba(255,45,85,.7)}
.egg-fx-hk{background:radial-gradient(120% 80% at 50% 100%,rgba(10,16,30,.5),rgba(2,3,7,.97))}
.fx-hglow{position:absolute;left:50%;top:46%;width:min(80vw,380px);aspect-ratio:1;border-radius:50%;transform:translate(-50%,-50%);background:radial-gradient(circle,rgba(234,246,255,.32),rgba(234,246,255,0) 65%)}
.fx-ink{position:absolute;left:0;top:0;width:100%;height:42%;fill:#010205;transform-origin:top}
.egg-fx-hk i{width:calc(6px * var(--s));height:calc(6px * var(--s))}
.fx-slash path.b{animation-delay:.62s,1.05s}
.fx-flash{position:absolute;inset:0;background:#eaf6ff;opacity:0}
.fx-dew{fill:#eaf6ff;opacity:0}
.fx-stitch{position:absolute;inset:0;width:100%;height:100%}
.fx-stitch path.b{stroke:#ffd2d8;stroke-width:1;stroke-dasharray:.012 .02;stroke-dashoffset:0;filter:none;opacity:0;animation:fx-in .3s 1.85s forwards}
.fx-stitch path{fill:none;stroke:#e23b4f;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 6px rgba(226,59,79,.8));animation:fxdraw .55s ease-in 1.3s forwards}
@media (prefers-reduced-motion:no-preference){
.egg-th .egg-card{animation:eg-rise .6s cubic-bezier(.2,1.1,.3,1) both}
@keyframes eg-rise{from{transform:translateY(46px) scale(.97);opacity:0}to{transform:none;opacity:1}}
.egg-scene svg{animation:eg-scene .7s ease-out both}
@keyframes eg-scene{from{opacity:0;transform:scale(1.06)}to{opacity:1;transform:none}}
.es-tag{animation:egg-in .5s .9s both}
/* قليتش */
.es-hex text{animation:es-type .5s steps(3) var(--d,0s) both}
@keyframes es-type{from{opacity:0}to{opacity:1}}
.es-bad{animation:es-bad 1.9s .3s both}
@keyframes es-bad{0%,88%{opacity:1}10%{transform:translateX(5px)}20%{transform:translateX(-4px);opacity:.4}32%{transform:translateX(2px);opacity:1}50%{transform:none}100%{opacity:0}}
.es-fix{animation:es-fix .5s 2.1s both}
@keyframes es-fix{from{opacity:0}to{opacity:1}}
.es-wave path{animation:es-wave 1.8s ease-out var(--d) infinite}
@keyframes es-wave{0%{opacity:0}35%{opacity:1}100%{opacity:0}}
.es-scan{opacity:.45;animation:es-scan 2.8s linear infinite}
@keyframes es-scan{from{transform:translateY(0)}to{transform:translateY(150px)}}
.es-voy{animation:es-float 4s ease-in-out infinite alternate}
@keyframes es-float{from{transform:translateY(-3px) rotate(-2deg)}to{transform:translateY(3px) rotate(2deg)}}
.egg-pop[data-egg=glitch] h3{animation:es-rgb .1s steps(2) .25s 8}
@keyframes es-rgb{0%{text-shadow:5px 0 rgba(255,45,85,.9),-5px 0 rgba(0,229,255,.9);transform:translateX(-2px)}100%{text-shadow:-3px 0 rgba(255,45,85,.9),3px 0 rgba(0,229,255,.9);transform:translateX(2px)}}
/* هولو نايت */
.es-rise{animation:es-launch 1.8s cubic-bezier(.15,.8,.3,1) .15s both}
@keyframes es-launch{from{transform:translateY(34px)}to{transform:none}}
.es-flame{transform-box:fill-box;transform-origin:50% 0;animation:es-flick .14s steps(2) infinite alternate}
@keyframes es-flick{from{transform:scaleY(.7)}to{transform:scaleY(1.15)}}
.es-fly{transform-box:fill-box;transform-origin:50% 100%;animation:es-buzz .07s linear infinite alternate}
@keyframes es-buzz{from{transform:scaleY(.55)}to{transform:none}}
.es-lamp{animation:es-breathe 3.2s ease-in-out infinite alternate}
@keyframes es-breathe{from{opacity:.55}to{opacity:1}}
.es-motes circle{animation:es-mote var(--t) linear var(--d) infinite}
@keyframes es-mote{0%{transform:translateY(20px);opacity:0}20%{opacity:.9}100%{transform:translateY(-50px);opacity:0}}
/* سلكسونغ */
.es-web line,.es-spi{stroke-dasharray:1;animation:fxdraw-f .5s ease-out var(--d,0s) both}
.es-spi{animation-duration:1.5s;animation-delay:.55s}
@keyframes fxdraw-f{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
.es-drag{stroke-dasharray:1;animation:fxdraw-f .4s ease-out both}
.es-spd{animation:es-drop .9s cubic-bezier(.3,1.4,.5,1) .2s both}
@keyframes es-drop{from{transform:translateY(-80px)}to{transform:none}}
.es-dew{animation:es-tw 2.6s ease-in-out var(--d) infinite}
@keyframes es-tw{0%,100%{opacity:.25}50%{opacity:1}}
.es-thr{stroke-dasharray:1;animation:fxdraw-f 1s ease-in-out 1.6s both}
.es-ndl{animation:es-ndl 1s ease-in-out 1.6s both}
@keyframes es-ndl{from{transform:translate(200px,-12px);opacity:0}20%{opacity:1}to{transform:none;opacity:1}}
.egg-pop[data-egg=silk] h3{animation:es-stitch .9s ease-out 1.2s both}
@keyframes es-stitch{from{background-size:0 2px}to{background-size:100% 2px}}
/* لحظات الظهور */
.egg-fx-glitch{animation:fxfade 1.4s both,fx-shake .08s steps(2) 10}
@keyframes fx-shake{from{transform:translate(2px,-1px)}to{transform:translate(-2px,1px)}}
.fx-hexd span{animation:fx-hexin .3s steps(2) var(--d) both}
@keyframes fx-hexin{from{opacity:0;transform:translateX(-12px)}to{opacity:1;transform:none}}
.fx-gl::before{animation:fx-glb .09s steps(2) 14 alternate}
.fx-gl::after{animation:fx-glb .11s steps(2) 12 alternate-reverse}
@keyframes fx-glb{from{transform:translateX(-9px);clip-path:inset(8% 0 60% 0)}to{transform:translateX(8px);clip-path:inset(55% 0 12% 0)}}
.fx-tear{animation:fx-tearm .16s steps(2) 8}
@keyframes fx-tearm{0%{top:22%;transform:translateX(-12px)}50%{top:61%;transform:translateX(16px)}100%{top:40%;transform:none}}
.fx-gcode{animation:fx-blink .2s steps(2) 6}
.egg-fx-hk{animation:fxfade 2.2s both}
.fx-ink{animation:fx-inkdrip 1.6s cubic-bezier(.4,0,.2,1) both}
@keyframes fx-inkdrip{from{transform:scaleY(.15)}to{transform:scaleY(1.2)}}
.fx-hglow{animation:fx-hg 2.2s ease-in-out both}
@keyframes fx-hg{0%{opacity:0;transform:translate(-50%,-50%) scale(.6)}50%{opacity:1}100%{opacity:.3;transform:translate(-50%,-50%) scale(1.1)}}
.fx-flash{animation:fx-flash .5s ease-out .42s both}
@keyframes fx-flash{0%{opacity:0}15%{opacity:.5}100%{opacity:0}}
.fx-dew{animation:fx-dew 1s ease-out var(--d) forwards}
@keyframes fx-dew{0%{opacity:0;transform:scale(0)}50%{opacity:1;transform:scale(1.6)}100%{opacity:.8;transform:none}}
.fx-dew{transform-box:fill-box;transform-origin:center}
}
/* قبو أفق الذكاء */"""
SHOW_OLD=r"""  if(o.art){const a=el("div","egg-art");a.setAttribute("aria-hidden","true");a.innerHTML=o.art;c.append(a);}"""
SHOW_NEW=r"""  if(o.art||EGG_SCENE[k]){const a=el("div","egg-art");a.setAttribute("aria-hidden","true");if(EGG_SCENE[k]){a.classList.add("egg-scene");a.innerHTML=EGG_SCENE[k]();w.classList.add("egg-th");}else a.innerHTML=o.art;c.append(a);} /* 2.20 */"""
CL_NEW=r""" {v:"2.20",date:"2026-12-16",title:"أسرار بطابعها",items:["صار لمفاجآت قليتش وهولو نايت وسلكسونغ لحظات ظهور جديدة: الشاشة تتشقق ألوانًا مع قليتش، ويسيل الحبر وتصعد الأرواح مع هولو نايت، وتُنسج شبكة ثم تخيطها إبرة بخيط أحمر مع سلكسونغ.","وفي رأس بطاقة كل منها مشهد متحرك من قصتها: ذاكرة فوييجر 1 تُصلَح من على بعد 24 مليار كيلومتر، وصاروخ «في-2» يحمل ذباب الفاكهة سنة 1947، وعنكبوت «سكايلاب 3» ينسج شبكته فوق الأرض.","ولكل بطاقة منها ألوان من عالمها، والطريق إلى كل مفاجأة كما هو."]},
"""
edit('src/ai-horizon.html',[
 (JS_OLD,JS_NEW),(CSS_OLD,CSS_NEW),(SHOW_OLD,SHOW_NEW),
 ("الإصدار 2.19 · آخر تحديث 16 ديسمبر 2026","الإصدار 2.20 · آخر تحديث 16 ديسمبر 2026"),
 (' {v:"2.19",date:"2026-12-16",title:"قفزة على كل عالم",items:[',CL_NEW+' {v:"2.19",date:"2026-12-16",title:"قفزة على كل عالم",items:['),
])
