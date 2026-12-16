# 2.23 «أسرار بطابعها 4» (16 ديسمبر 2026): الدفعة الرابعة من تطوير المفاجآت بصريًا: أسرار «أسرار أعمق».
# مشاهد متحركة وألوان لبطاقات المظلوم (EGG_SCENE.pluto) وإشارة النجوم (bin) وليلة في السماء (sky، بثلاثة مشاهد بحسب الحدث)،
# وإطار ذهبي للجواب السري في «اسأل أفق»، ولحظة التقاط جديدة لإشارة «واو!» (EGG_FX.wow). الأبواب كما هي. يُطبَّق بعد patch156 (2.22).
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
JS_NEW=r"""/* 2.23: الدفعة الرابعة من «أسرار بطابعها»: أسرار «أسرار أعمق»: المظلوم، وإشارة النجوم، وليلة في السماء، وسؤال لا يُسأل. */
function esStars(seed,n,x0,x1,y0,y1){let s="";const r=mulberry32(seed);for(let i=0;i<n;i++)s+=`<circle class="es-tw" cx="${(x0+r()*(x1-x0)).toFixed(1)}" cy="${(y0+r()*(y1-y0)).toFixed(1)}" r="${(.4+r()*1.1).toFixed(2)}" fill="#eef0ff" opacity="${(.3+r()*.6).toFixed(2)}" style="--t:${(2+r()*3).toFixed(1)}s;--d:${(-r()*4).toFixed(1)}s"/>`;return s;}
/* المظلوم: بلوتو بقلبه الشهير كما صوّرته «نيو هورايزنز»، وقمره شارون، والشمس نقطة بعيدة، وصف الكواكب الثمانية وخانة تاسعة فارغة */
EGG_SCENE.pluto=()=>{const P=[[1.5,"#b9a99a"],[2.3,"#e8c98f"],[2.4,"#5fa8ff"],[1.9,"#e0704c"],[4.6,"#d9b08a"],[4,"#e6cf9a"],[3.1,"#9fe0e6"],[3,"#5d7dff"]];
  const row=P.map(([r,c],i)=>`<circle cx="${46+i*15}" cy="128" r="${r}" fill="${c}"/>`).join("");
  return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs>
<linearGradient id="esp-s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04030b"/><stop offset="1" stop-color="#110c1e"/></linearGradient>
<radialGradient id="esp-g" cx=".36" cy=".32" r=".8"><stop offset="0" stop-color="#f3e1cb"/><stop offset=".55" stop-color="#c99c78"/><stop offset="1" stop-color="#6d4633"/></radialGradient>
<radialGradient id="esp-t" cx=".3" cy=".28" r=".95"><stop offset=".5" stop-color="#04030b" stop-opacity="0"/><stop offset="1" stop-color="#04030b" stop-opacity=".82"/></radialGradient>
<radialGradient id="esp-c" cx=".35" cy=".32" r=".8"><stop offset="0" stop-color="#c9c5cf"/><stop offset="1" stop-color="#55525e"/></radialGradient></defs>
<rect width="400" height="150" fill="url(#esp-s)"/>${esStars(1930,30,30,370,6,110)}
<circle cx="56" cy="36" r="7" fill="#fff4d0" opacity=".16"/><circle cx="56" cy="36" r="2.2" fill="#fff8e0"/>
<circle cx="292" cy="88" r="72" fill="#f3c9a4" opacity=".06"/>
<g transform="translate(292 88)"><circle r="64" fill="url(#esp-g)"/>
<path d="M-62 14Q-44 4 -30 18T-6 34Q-14 52 -36 56Q-56 50 -62 30Z" fill="#5a2f22" opacity=".75"/>
<g class="es-heart"><path d="M2 -2C-12 -20 -38 -10 -26 12L4 40L28 10C40 -8 16 -20 2 -2Z" fill="#fbf1e4"/><path d="M2 -2C-12 -20 -38 -10 -26 12L4 40L28 10C40 -8 16 -20 2 -2Z" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1"/></g>
<circle r="64" fill="url(#esp-t)"/></g>
<g transform="translate(160 52)"><g class="es-cha"><circle r="13" fill="url(#esp-c)"/><ellipse cx="-1" cy="-8" rx="7" ry="3.2" fill="#7a3f2c" opacity=".7"/></g></g>
<path d="M38 128H170" stroke="#f3c9a4" stroke-opacity=".18"/>${row}
<g class="es-nine"><circle cx="171" cy="128" r="6.5" fill="none" stroke="#f3c9a4" stroke-width="1.2" stroke-dasharray="2 2.4"/><text x="171" y="131" text-anchor="middle" font-size="8" font-weight="700" fill="#f3c9a4">9</text></g>
</svg><span class="es-tag">بلوتو وقلبه · «نيو هورايزنز» 2015</span>`;};
/* إشارة النجوم: تلسكوب أريسيبو في واديه يرسل الرسالة نبضةً نبضة نحو العنقود النجمي M13 */
EGG_SCENE.bin=()=>{const r=mulberry32(1974);let cl="",bits="";
  for(let i=0;i<70;i++){const a=r()*Math.PI*2,d=Math.pow(r(),1.6)*17;cl+=`<circle cx="${(330+Math.cos(a)*d).toFixed(1)}" cy="${(36+Math.sin(a)*d).toFixed(1)}" r="${(.4+r()*.7).toFixed(2)}" fill="#fff3d8" opacity="${(.45+r()*.5).toFixed(2)}"/>`;}
  [...SEC_BIN].forEach((b,i)=>{const x=176+i*13,y=70-i*2.6,s=b==="1"?6:3.6;bits+=`<rect class="es-bit${b==="1"?" on":""}" x="${(x-s/2).toFixed(1)}" y="${(y-s/2).toFixed(1)}" width="${s}" height="${s}" rx="1" fill="${b==="1"?"#c9a6ff":"#4a3a78"}" style="--d:${(i*.14).toFixed(2)}s"/>`;});
  return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs>
<linearGradient id="esb-s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040f"/><stop offset="1" stop-color="#170d33"/></linearGradient>
<radialGradient id="esb-d" cx=".5" cy=".2" r=".8"><stop offset="0" stop-color="#cfd6e6"/><stop offset="1" stop-color="#4b5266"/></radialGradient></defs>
<rect width="400" height="150" fill="url(#esb-s)"/>${esStars(1974,40,30,370,6,96)}
<circle cx="330" cy="36" r="24" fill="#ffe6b0" opacity=".08"/><circle class="es-m13" cx="330" cy="36" r="12" fill="#ffe6b0" opacity=".14"/>${cl}
<path d="M150 80L318 40" stroke="#c9a6ff" stroke-opacity=".18" stroke-width="10" stroke-linecap="round"/>${bits}
<path d="M0 112Q40 92 70 98Q96 104 108 120H192Q204 104 230 98Q262 92 290 104Q340 96 400 108V150H0Z" fill="#0b1a16"/>
<ellipse cx="150" cy="122" rx="44" ry="8" fill="url(#esb-d)"/><path d="M110 122Q150 128 190 122M118 119Q150 124 182 119M128 125Q150 128 172 125" stroke="#2a3040" stroke-width=".6" fill="none" opacity=".7"/>
<path d="M98 120V66M202 120V66M150 128V56" stroke="#8a90a6" stroke-width="1.6"/>
<path d="M98 66L144 80M202 66L156 80M150 56L150 76" stroke="#8a90a6" stroke-width=".7" opacity=".85"/>
<rect x="138" y="76" width="24" height="5" rx="1" fill="#b8bfd2"/><path d="M144 81A6 6 0 0 0 156 81Z" fill="#dfe4f0"/>
<circle class="es-tx" cx="150" cy="84" r="3" fill="#c9a6ff"/>
<text x="330" y="66" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-size="8" fill="#b3a6d8" opacity=".8">M13</text>
</svg><span class="es-tag">أريسيبو 1974 · رسالة إلى العنقود M13</span>`;};
/* ليلة في السماء: مشهد بحسب الحدث الجاري: شهب، أو قمر أحمر، أو كسوف */
EGG_SCENE.sky=()=>{const s=skyCur||{k:"m"};queueMicrotask(()=>{const w=document.getElementById("egg-pop");if(w&&w.dataset.egg==="sky")w.dataset.sk=s.k==="m"||s.k==="r"?s.k:"e";});
  const dunes='<path d="M0 124Q60 110 120 120T250 116Q320 106 400 120V150H0Z" fill="#05070f"/>';
  if(s.k==="m"){let m="";const r=mulberry32(1214);for(let i=0;i<11;i++){const a=(150+r()*60),x=(296+Math.cos(a*Math.PI/180)*(30+r()*90)).toFixed(0),y=(30-Math.sin(a*Math.PI/180)*(10+r()*60)+r()*40).toFixed(0);
      m+=`<g transform="translate(${x} ${y}) rotate(${(a-180).toFixed(0)})"><g class="es-met" style="--d:${(i*.38+r()*.3).toFixed(2)}s"><path d="M0 0L-${(34+r()*26).toFixed(0)} 0" stroke="url(#ess-m)" stroke-width="1.8" stroke-linecap="round"/><circle r="1.6" fill="#fff"/></g></g>`;}
    return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs>
<linearGradient id="ess-s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#02040f"/><stop offset=".75" stop-color="#0c1a3c"/><stop offset="1" stop-color="#1b2a52"/></linearGradient>
<radialGradient id="ess-mw"><stop offset="0" stop-color="#b9c8ff" stop-opacity=".16"/><stop offset="1" stop-color="#b9c8ff" stop-opacity="0"/></radialGradient>
<linearGradient id="ess-m" x1="0" y1="0" x2="-60" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#b9dcff"/><stop offset="1" stop-color="#9fd0ff" stop-opacity="0"/></linearGradient></defs>
<rect width="400" height="150" fill="url(#ess-s)"/><ellipse cx="190" cy="70" rx="230" ry="22" transform="rotate(-24 190 70)" fill="url(#ess-mw)"/>${esStars(2026,56,20,380,4,116)}
<circle cx="300" cy="30" r="16" fill="#9fd0ff" opacity=".08"/><circle cx="300" cy="30" r="5" fill="#cfe6ff" opacity=".25"/>${m}${dunes}
<path d="M84 126L98 106L112 126Z" fill="#0b1020" stroke="#2a3558" stroke-width=".8"/><path d="M98 106L98 126" stroke="#2a3558" stroke-width=".6"/>
<circle class="es-fire" cx="124" cy="124" r="6" fill="#ffb04a" opacity=".35"/><circle cx="124" cy="125" r="1.8" fill="#ffd796"/></svg><span class="es-tag">زخة شهب في سماء الليلة</span>`;}
  if(s.k==="r")return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs>
<linearGradient id="ess-r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06030a"/><stop offset="1" stop-color="#240c12"/></linearGradient>
<radialGradient id="ess-mn" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#e5784a"/><stop offset=".7" stop-color="#9a2e18"/><stop offset="1" stop-color="#4a120a"/></radialGradient></defs>
<rect width="400" height="150" fill="url(#ess-r)"/>${esStars(1504,30,20,380,4,110)}
<circle cx="230" cy="66" r="72" fill="#000" opacity=".28"/><circle cx="230" cy="66" r="52" fill="#000" opacity=".22"/>
<circle class="es-rglow" cx="230" cy="66" r="44" fill="#ff6a3d" opacity=".14"/><circle cx="230" cy="66" r="30" fill="url(#ess-mn)"/>
<circle cx="220" cy="58" r="7" fill="#5a1a0e" opacity=".35"/><circle cx="238" cy="74" r="5" fill="#5a1a0e" opacity=".3"/><circle cx="242" cy="56" r="3.5" fill="#5a1a0e" opacity=".3"/>
${dunes}</svg><span class="es-tag">القمر داخل ظل الأرض</span>`;
  let ray="";for(let i=0;i<8;i++)ray+=`<ellipse cx="0" cy="0" rx="${i%2?58:80}" ry="${i%2?5:7}" fill="#fff3d0" opacity="${i%2?.1:.14}" transform="rotate(${i*22.5+8})"/>`;
  const sky=[[50,22],[72,36],[92,16],[118,30],[300,26],[322,40],[346,22]].map(([x,h])=>`<rect x="${x}" y="${124-h}" width="${16}" height="${h+30}" fill="#04050c"/>`).join("");
  return `<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" style="direction:ltr"><defs>
<radialGradient id="ess-e"><stop offset=".35" stop-color="#fff6dc"/><stop offset=".55" stop-color="#ffe3a0" stop-opacity=".5"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient></defs>
<rect width="400" height="150" fill="#03040b"/>${esStars(2027,22,20,380,4,110)}
<g transform="translate(200 66)"><g class="es-cor">${ray}</g><circle r="58" fill="url(#ess-e)"/><circle r="27" fill="#03040b"/>
<g class="es-dia"><circle cx="19" cy="-19" r="3.4" fill="#fff"/><circle cx="19" cy="-19" r="10" fill="#fff6dc" opacity=".35"/></g></g>
${sky}<path d="M0 132H400V150H0Z" fill="#04050c"/></svg><span class="es-tag">${s.tot?"كسوف كلي فوق "+(s.city||"مدينتك"):"كسوف الشمس"}</span>`;};
/* المفاجآت السبع: تُحفظ في جهاز الزائر فقط"""
CSS_OLD="/* قبو أفق الذكاء */"
CSS_NEW=r"""/* 2.23: أسرار «أسرار أعمق» بطابعها.
   المظلوم: كريمي قلب بلوتو وبنّي سطحه على سواد بعيد. إشارة النجوم: بنفسجي البكسل وأخضر الإشارة.
   ليلة في السماء: أزرق الشهب، أو أحمر الخسوف، أو ذهب هالة الكسوف. */
.egg-pop[data-egg=pluto]{--eg-a:#f6cfa8;--eg-b:#c46a45;--eg-bg:#0b0912;--eg-line:rgba(246,207,168,.32);--eg-btn:#f6cfa8;--eg-ink:#2a140a}
.egg-pop[data-egg=bin]{--eg-a:#c9a6ff;--eg-b:#7dffb0;--eg-bg:#0c0820;--eg-line:rgba(201,166,255,.34);--eg-btn:#c9a6ff;--eg-ink:#160a2e}
.egg-pop[data-egg=sky]{--eg-a:#9fd0ff;--eg-b:#ffd796;--eg-bg:#06102a;--eg-line:rgba(159,208,255,.32);--eg-btn:#9fd0ff;--eg-ink:#04122a}
.egg-pop[data-egg=sky][data-sk=r]{--eg-a:#ff9a6c;--eg-b:#ffcf9e;--eg-bg:#1a0a10;--eg-line:rgba(255,154,108,.34);--eg-btn:#ff9a6c;--eg-ink:#2a0a04}
.egg-pop[data-egg=sky][data-sk=e]{--eg-a:#ffe3a0;--eg-b:#fff6dc;--eg-bg:#05060e;--eg-line:rgba(255,227,160,.32);--eg-btn:#ffe3a0;--eg-ink:#1a1200}
.egg-pop[data-egg=pluto] .egg-card{background:radial-gradient(90% 45% at 0% 100%,rgba(196,106,69,.18),transparent 62%),linear-gradient(180deg,#110d18,#08070d)}
.egg-pop[data-egg=bin] .egg-card{background:linear-gradient(90deg,rgba(201,166,255,.05) 1px,transparent 1px) 0 0/8px 8px,radial-gradient(90% 45% at 100% 100%,rgba(125,255,176,.1),transparent 62%),linear-gradient(180deg,#120b2a,#0a0718)}
.egg-pop[data-egg=sky] .egg-card{background:radial-gradient(90% 45% at 100% 0%,rgba(159,208,255,.12),transparent 62%),linear-gradient(180deg,#0a1734,#050b1c)}
.egg-pop[data-egg=sky][data-sk=r] .egg-card{background:radial-gradient(90% 45% at 100% 0%,rgba(255,106,61,.16),transparent 62%),linear-gradient(180deg,#1e0b12,#0d0509)}
.egg-pop[data-egg=sky][data-sk=e] .egg-card{background:radial-gradient(90% 45% at 50% 0%,rgba(255,227,160,.12),transparent 62%),linear-gradient(180deg,#0a0b16,#04050a)}
.egg-pop[data-egg=pluto] h3{color:#ffeedd;text-shadow:0 0 16px rgba(246,207,168,.35)}
.egg-pop[data-egg=bin] h3{color:#f3ecff;text-shadow:2px 2px 0 rgba(125,255,176,.28)}
.egg-pop[data-egg=sky] h3{color:#eef6ff;text-shadow:0 0 16px rgba(159,208,255,.4)}
.egg-pop[data-egg=sky][data-sk=r] h3{color:#ffe1d2;text-shadow:0 0 16px rgba(255,106,61,.45)}
.egg-pop[data-egg=sky][data-sk=e] h3{color:#fff6dc;text-shadow:0 0 18px rgba(255,227,160,.45)}
.es-heart{filter:drop-shadow(0 0 5px rgba(255,240,220,.55))}
/* سؤال لا يُسأل: جواب سري في «اسأل أفق» بإطار ذهبي ونجوم */
.msg.bot:has(>.sec-kick){position:relative;border:1px solid rgba(255,215,150,.55);background:radial-gradient(120% 90% at 0% 0%,rgba(255,215,150,.16),transparent 55%),radial-gradient(1px 1px at 18% 30%,#fff8,transparent),radial-gradient(1px 1px at 72% 18%,#fff6,transparent),radial-gradient(1.4px 1.4px at 88% 64%,#ffd796,transparent),linear-gradient(160deg,#1a1338,#0c0a1d);color:#f2edff;box-shadow:0 0 0 3px rgba(255,215,150,.08),0 10px 28px rgba(0,0,0,.35)}
.msg .sec-kick{display:inline-flex;align-items:center;gap:6px;width:max-content;padding:1px 12px;border-radius:999px;background:rgba(255,215,150,.14);border:1px solid rgba(255,215,150,.45);color:#ffd796;font-weight:700;margin-bottom:8px}
@media (prefers-reduced-motion:no-preference){
.es-tw{animation:es-tw var(--t) ease-in-out var(--d) infinite alternate}
@keyframes es-tw{to{opacity:.12}}
.es-heart{transform-box:fill-box;transform-origin:center;animation:es-heart 2.4s ease-in-out infinite}
@keyframes es-heart{0%,100%{transform:none}12%{transform:scale(1.07)}24%{transform:scale(.99)}36%{transform:scale(1.05)}}
.es-cha{animation:es-cha 7s ease-in-out infinite alternate}
@keyframes es-cha{to{transform:translate(-14px,6px)}}
.es-nine{animation:es-nine 1.6s steps(2) infinite}
@keyframes es-nine{50%{opacity:.25}}
.es-bit{opacity:.35;animation:es-bit 2.4s ease-out var(--d) infinite}
@keyframes es-bit{0%{opacity:.35}8%{opacity:1}40%,100%{opacity:.35}}
.es-tx{transform-box:fill-box;transform-origin:center;animation:es-tx 2.4s ease-out infinite}
@keyframes es-tx{0%{transform:scale(1);opacity:1}30%{transform:scale(2.4);opacity:.2}100%{transform:scale(1);opacity:1}}
.es-m13{transform-box:fill-box;transform-origin:center;animation:es-m13 3s ease-in-out infinite alternate}
@keyframes es-m13{to{transform:scale(1.35);opacity:.05}}
.es-met{animation:es-met 3.6s cubic-bezier(.3,.6,.4,1) var(--d) infinite both}
@keyframes es-met{0%{transform:translateX(0);opacity:0}6%{opacity:1}30%{transform:translateX(-80px);opacity:0}100%{transform:translateX(-80px);opacity:0}}
.es-rglow{transform-box:fill-box;transform-origin:center;animation:es-rglow 3.2s ease-in-out infinite alternate}
@keyframes es-rglow{to{transform:scale(1.18);opacity:.05}}
.es-cor{animation:es-cor 40s linear infinite}
@keyframes es-cor{to{transform:rotate(360deg)}}
.es-dia{transform-box:fill-box;transform-origin:center;animation:es-dia 3s ease-in-out infinite}
@keyframes es-fire{to{transform:scale(1.4);opacity:.15}}
.es-fire{transform-box:fill-box;transform-origin:center;animation:es-fire .9s ease-in-out infinite alternate}
@keyframes es-dia{0%,100%{opacity:.4;transform:scale(.8)}45%{opacity:1;transform:scale(1.25)}}
}
/* قبو أفق الذكاء */"""
CL_NEW=r""" {v:"2.23",date:"2026-12-16",title:"أسرار بطابعها 4",items:["صارت لأسرار «أسرار أعمق» مشاهد من عوالمها: بلوتو بقلبه الذي صوّرته «نيو هورايزنز» وقمره شارون، وصف الكواكب الثمانية وخانة تاسعة فارغة. وتلسكوب أريسيبو يرسل رسالته نبضةً نبضة نحو العنقود M13.","وبطاقة «ليلة في السماء» تتغير مع الحدث: شهب تعبر السماء، أو قمر أحمر داخل ظل الأرض، أو هالة الشمس حول القمر في الكسوف. والجواب السري في «اسأل أفق» صار بإطار ذهبي، ولحظة التقاط «إشارة واو!» صارت شاشة رادار تمسح السماء حتى تظهر الإشارة."]},
"""
WJ_NEW=r"""/* إشارة «واو!»: شاشة رادار تمسح السماء، فتظهر نقطة الإشارة، وترتفع قمتها على خط الاستقبال */
EGG_FX.wow=fx=>{let d="M0 34";const r=mulberry32(1977);for(let x=4;x<=240;x+=4){const p=Math.exp(-Math.pow((x-120)/16,2));d+=`L${x} ${(34-p*30+(r()-.5)*(4-p*3)).toFixed(1)}`;}
  fx.innerHTML=`<div class="fx-wscope"><span class="fx-wsweep"></span><i class="fx-wblip"></i></div><svg class="fx-wwave" viewBox="0 0 240 40" preserveAspectRatio="none" aria-hidden="true"><path d="${d}" pathLength="1"/></svg><b>الهوائي يلتقط شيئًا…</b>`;};"""
WC_NEW=r"""/* إشارة «واو!»: لحظة الالتقاط */
.egg-fx-wow{flex-direction:column;gap:16px;background:repeating-linear-gradient(0deg,rgba(255,255,255,.04) 0 2px,transparent 2px 4px),radial-gradient(circle at 50% 42%,rgba(10,34,22,.93),rgba(3,8,6,.98) 70%)}
.egg-fx-wow b{letter-spacing:normal;font-size:1.3rem}
.fx-wscope{position:relative;width:min(62vw,230px);aspect-ratio:1;border-radius:50%;overflow:hidden;border:1px solid rgba(125,255,176,.55);box-shadow:0 0 30px rgba(125,255,176,.25),inset 0 0 40px rgba(0,0,0,.6);background:linear-gradient(rgba(125,255,176,.22),rgba(125,255,176,.22)) center/100% 1px no-repeat,linear-gradient(90deg,rgba(125,255,176,.22),rgba(125,255,176,.22)) center/1px 100% no-repeat,repeating-radial-gradient(circle,transparent 0 17%,rgba(125,255,176,.22) 17% calc(17% + 1px)),radial-gradient(circle,#0b2418,#030a06)}
.fx-wsweep{position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 0deg,rgba(125,255,176,.55),rgba(125,255,176,0) 75deg,transparent);animation:fx-wsw 1.05s linear infinite}
@keyframes fx-wsw{to{transform:rotate(360deg)}}
.fx-wblip{position:absolute;left:64%;top:30%;width:12px;height:12px;margin:-6px;border-radius:50%;background:#c8ffe0;box-shadow:0 0 12px 4px rgba(125,255,176,.85);opacity:0;animation:fx-in .2s .6s forwards,fx-wbl .7s ease-out .65s infinite}
@keyframes fx-wbl{0%{box-shadow:0 0 12px 4px rgba(125,255,176,.85),0 0 0 0 rgba(125,255,176,.6)}100%{box-shadow:0 0 12px 4px rgba(125,255,176,.85),0 0 0 26px rgba(125,255,176,0)}}
.fx-wwave{width:min(70vw,260px);height:46px;overflow:visible}
.fx-wwave path{fill:none;stroke:#7dffb0;stroke-width:2;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 4px rgba(125,255,176,.8));stroke-dasharray:1;stroke-dashoffset:1;animation:fx-wdraw 1s ease-out .35s forwards}
@keyframes fx-wdraw{to{stroke-dashoffset:0}}
@media (prefers-reduced-motion:reduce){.sg-live .sg-wave b::after"""
edit('src/ai-horizon.html',[
 (' {v:"2.22",date:"2026-12-16",title:"أسرار بطابعها 3",items:[',CL_NEW+' {v:"2.22",date:"2026-12-16",title:"أسرار بطابعها 3",items:['),
 (JS_OLD,JS_NEW),(CSS_OLD,CSS_NEW),
 ('EGG_FX.wow=fx=>{fx.append(el("b",null,"📡 الهوائي يلتقط شيئًا…"));};',WJ_NEW),
 ("@media (prefers-reduced-motion:reduce){.sg-live .sg-wave b::after",WC_NEW),
 ("الإصدار 2.22 · آخر تحديث 16 ديسمبر 2026","الإصدار 2.23 · آخر تحديث 16 ديسمبر 2026"),
])
