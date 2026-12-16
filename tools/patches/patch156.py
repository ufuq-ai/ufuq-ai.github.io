# 2.22 «أسرار بطابعها 3» (16 ديسمبر 2026): الدفعة الثالثة من تطوير المفاجآت بصريًا: إشارة من المشتري، وقبو أفق الذكاء.
# شاشة تسجيل فوق بث المشتري (eggJupScene) ولوحة طاقم بمصابيح حالة، ولحظة فتح جديدة للقبو (EGG_FX.vault)،
# ورأس صفحة القبو بلون القبو في الوضعين مع باب تضيء مصابيحه السبعة بعدد ما وجده الزائر (vaultArt). الأبواب كما هي. يُطبَّق بعد patch155 (2.21).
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
JS_NEW=r"""/* 2.22: الدفعة الثالثة من «أسرار بطابعها»: إشارة من المشتري، وقبو أفق الذكاء. */
/* إشارة من المشتري: شاشة تسجيل فوق البث: المشتري بأحزمته وبقعته الحمراء، وقمر «آيو» يدور، وموجة إشارة تتحرك */
function eggJupScene(){let st="",w="";const r=mulberry32(2011);
  for(let i=0;i<22;i++)st+=`<circle cx="${(r()*190).toFixed(1)}" cy="${(4+r()*84).toFixed(1)}" r="${(.4+r()*.9).toFixed(2)}" fill="#e9e4ff" opacity="${(.25+r()*.6).toFixed(2)}"/>`;
  /* موجة متكررة: مقطعان متطابقان طول كل منهما 150، لتتحرك بلا قفزة */
  const seg=[];for(let x=0;x<=150;x+=3){const b=x>40&&x<78?1:x>104&&x<126?.7:.18;seg.push([x,(Math.sin(x*.9)*.5+(r()-.5))*22*b]);}
  let d="M12 56";for(let k=0;k<2;k++)seg.forEach(([x,y],i)=>{if(k&&!i)return;d+=`L${(12+k*150+x).toFixed(1)} ${(56+y).toFixed(1)}`;});
  const bands=[[4,"#e9d2a8"],[14,"#b8764a"],[24,"#efdcb8"],[36,"#c48b5c"],[48,"#f3e3c4"],[58,"#a8643c"],[70,"#e6c69a"],[84,"#b98052"],[96,"#efd9b2"],[108,"#9d5e38"]];
  const bd=bands.map(([y,c],i)=>`<path d="M196 ${y}Q262 ${y+(i%2?4:-3)} 328 ${y}V${y+(i%3?9:7)}Q262 ${y+(i%2?11:6)} 196 ${y+9}Z" fill="${c}"/>`).join("");
  const t=document.createElement("template");t.innerHTML=`<svg class="egg-jsc" viewBox="0 0 320 92" preserveAspectRatio="xMidYMid slice" style="direction:ltr" aria-hidden="true"><defs>
<clipPath id="ejc"><circle cx="262" cy="62" r="60"/></clipPath><clipPath id="ejw"><rect x="12" y="24" width="150" height="64"/></clipPath>
<radialGradient id="ejg" cx=".32" cy=".3" r=".85"><stop offset="0" stop-color="#f6e3c0"/><stop offset=".7" stop-color="#c98a58"/><stop offset="1" stop-color="#6b3c22"/></radialGradient>
<radialGradient id="ejt" cx=".28" cy=".25" r=".95"><stop offset=".45" stop-color="#05040c" stop-opacity="0"/><stop offset="1" stop-color="#05040c" stop-opacity=".78"/></radialGradient>
<linearGradient id="ejb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#05040c"/><stop offset="1" stop-color="#110c22"/></linearGradient></defs>
<rect width="320" height="92" fill="url(#ejb)"/>${st}
<circle cx="262" cy="62" r="70" fill="#e8b27a" opacity=".07"/><circle cx="262" cy="62" r="63" fill="#e8b27a" opacity=".1"/>
<g clip-path="url(#ejc)"><circle cx="262" cy="62" r="60" fill="url(#ejg)"/><g opacity=".78">${bd}</g>
<ellipse cx="236" cy="80" rx="13" ry="7" fill="#c0482e"/><ellipse cx="236" cy="80" rx="8" ry="4" fill="#e0704c" opacity=".8"/>
<circle cx="262" cy="62" r="60" fill="url(#ejt)"/></g>
<g transform="translate(262 62)"><g class="ej-orb"><circle cx="-84" cy="0" r="2.8" fill="#f3e27a"/><circle cx="-84" cy="0" r="6" fill="#f3e27a" opacity=".18"/></g></g>
<path d="M12 56H162" stroke="#7dffb0" stroke-opacity=".14" stroke-width="1"/>
<g clip-path="url(#ejw)"><g class="ej-scroll"><path d="${d}" fill="none" stroke="#7dffb0" stroke-width="1.6" stroke-linejoin="round" opacity=".9"/></g></g>
<circle class="ej-rec" cx="17" cy="14" r="3.6" fill="#ff4b3e"/><text x="25" y="17.5" font-family="ui-monospace,Menlo,monospace" font-size="9.5" font-weight="700" fill="#ff8d80">REC</text>
<text x="56" y="17.5" font-family="ui-monospace,Menlo,monospace" font-size="8.5" fill="#8f87b3">JUPITER ORBIT · CH 7</text></svg>`;return t.content.firstElementChild;}

/* القبو: رسم الباب في رأس الصفحة. مصابيحه السبعة تضيء بعدد ما وجده الزائر، ويُفتح الباب حين يكتمل العدد */
function vaultArt(found,open){let l="",b="";
  EGG_ALL.forEach(([k],i)=>{const a=(i/7*Math.PI*2)-Math.PI/2,x=(60+50*Math.cos(a)).toFixed(1),y=(60+50*Math.sin(a)).toFixed(1),on=found.has(k);
    l+=`<circle cx="${x}" cy="${y}" r="${on?4.2:3.2}" fill="${on?"#ffd796":"#3a3460"}"${on?' class="on"':""}/>`;});
  for(let i=0;i<12;i++){const a=i/12*Math.PI*2,x=(60+38*Math.cos(a)).toFixed(1),y=(60+38*Math.sin(a)).toFixed(1);b+=`<circle cx="${x}" cy="${y}" r="2.2" fill="#cfc8ec" opacity=".75"/>`;}
  const door=`<circle cx="60" cy="60" r="42" fill="url(#vah-m)" stroke="#a69ccf" stroke-width="3"/>${b}<circle cx="60" cy="60" r="30" fill="none" stroke="rgba(255,255,255,.14)" stroke-dasharray="3 4"/>
<g class="v-whl"><circle cx="60" cy="60" r="14" fill="none" stroke="#ffd796" stroke-width="4"/><path d="M60 38V82M41 49L79 71M41 71L79 49" stroke="#ffd796" stroke-width="3.5" stroke-linecap="round"/><circle cx="60" cy="60" r="4" fill="#ffd796"/></g>`;
  return `<span class="v-art${open?" open":""}" aria-hidden="true"><svg viewBox="0 0 120 120"><defs>
<radialGradient id="vah-l"><stop offset="0" stop-color="#fff6c8"/><stop offset=".55" stop-color="#ffb800" stop-opacity=".55"/><stop offset="1" stop-color="#ffb800" stop-opacity="0"/></radialGradient>
<radialGradient id="vah-m" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#dcd6f4"/><stop offset=".55" stop-color="#6e6790"/><stop offset="1" stop-color="#2e2850"/></radialGradient></defs>
<circle cx="60" cy="60" r="57" fill="#0d0a22" stroke="rgba(255,215,150,.35)" stroke-width="1.5"/>${open?`<circle cx="60" cy="60" r="44" fill="url(#vah-l)"/><g class="v-ray">${[0,45,90,135].map(a=>`<path d="M60 60L${(60+60*Math.cos(a*Math.PI/180-.12)).toFixed(1)} ${(60+60*Math.sin(a*Math.PI/180-.12)).toFixed(1)}L${(60+60*Math.cos(a*Math.PI/180+.12)).toFixed(1)} ${(60+60*Math.sin(a*Math.PI/180+.12)).toFixed(1)}Z" fill="#ffd796" opacity=".16"/>`).join("")}</g><g transform="translate(6 0) scale(.32 1)">${door}</g>`:door}${l}</svg></span>`;}

/* لحظة فتح القبو: سبعة مصابيح تضيء واحدًا تلو الآخر، ثم تنسحب المزاليج ويدور المقبض، فينفتح الباب على ضوء ذهبي */
EGG_FX.vault=fx=>{let w="",bo="",la="";for(let i=0;i<3;i++)w+=`<i style="--r:${i*60}deg"></i>`;
  for(let i=0;i<12;i++)bo+=`<b style="--a:${i*30}deg"></b>`;
  for(let i=0;i<7;i++)la+=`<em style="--a:${(i/7*360).toFixed(1)}deg;--d:${(.15+i*.1).toFixed(2)}s"></em>`;
  fx.innerHTML=`<span class="fx-vrays"></span><span class="fx-vlight"></span><div class="fx-vdoor"><span class="fx-vb">${bo}</span><span class="fx-vbolts"></span><span class="fx-vl">${la}</span><span class="fx-vwheel">${w}</span></div><p class="fx-vn"><b>7 / 7</b>وجدت المفاجآت كلها</p>`;};

/* المفاجآت السبع: تُحفظ في جهاز الزائر فقط"""
CSS_OLD="/* قبو أفق الذكاء */"
CSS_NEW=r"""/* 2.22: إشارة من المشتري: شاشة تسجيل فوق البث */
.egg-jsc{display:block;width:100%;height:auto;aspect-ratio:320/92;border:1px solid rgba(232,178,122,.42);border-bottom:0;border-radius:12px 12px 0 0}
.egg-jsc+.egg-tx{border-top-left-radius:0;border-top-right-radius:0;border-color:rgba(232,178,122,.42);border-top:1px dashed rgba(125,255,176,.22)}
.egg-tx{background:linear-gradient(180deg,#0b0818,#05040c);color:#c8f5d8;text-shadow:0 0 6px rgba(125,255,176,.28)}
.egg-tx::after{content:"";position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(255,255,255,.035) 0 1px,transparent 1px 3px);border-radius:inherit}
.egg-tx .egg-h{color:#f2c98e;text-shadow:0 0 8px rgba(242,201,142,.35);font-family:var(--f-display)}
.egg-tx .egg-yell{color:#c9c0e8;text-shadow:none}
.egg-tx .egg-cut{color:#ff8d80;text-shadow:0 0 10px rgba(255,75,62,.55);font-weight:700}
.egg-snd{border-color:rgba(232,178,122,.55);background:rgba(232,178,122,.1);color:#f2c98e;position:relative;z-index:1}
.egg-crew{background:linear-gradient(180deg,#0f0b1e,#05040c);border-color:rgba(232,178,122,.42)}
.egg-crew h4{display:flex;align-items:center;gap:8px;color:#f2c98e;background:linear-gradient(90deg,rgba(232,178,122,.16),rgba(232,178,122,0) 70%);border-bottom-color:rgba(232,178,122,.28)}
.egg-crew h4::before{content:"";width:8px;height:8px;border-radius:50%;background:#7dffb0;box-shadow:0 0 8px #7dffb0;flex:none}
.egg-yr{color:#f2c98e;border-color:rgba(232,178,122,.4);background:rgba(232,178,122,.07);font-family:ui-monospace,Menlo,monospace}
.egg-m{color:transparent;background:repeating-linear-gradient(90deg,#2a2444 0 14px,#1d1934 14px 18px);border-radius:4px;height:14px;overflow:hidden}
.egg-st{display:inline-flex;align-items:center;gap:6px}
.egg-st::before{content:"";width:7px;height:7px;border-radius:50%;background:#7dffb0;box-shadow:0 0 7px #7dffb0;flex:none}
.egg-st.x::before{background:#ff6b5e;box-shadow:0 0 7px rgba(255,107,94,.8)}
.egg-v a{color:#f2c98e}
.egg-real>p:first-child{display:inline-block;margin-bottom:6px;padding:2px 12px;border-radius:999px;background:rgba(232,178,122,.14);color:var(--fg);border:1px solid rgba(232,178,122,.4);font-weight:700}
@media (prefers-reduced-motion:no-preference){
.ej-orb{animation:ej-orb 9s linear infinite}
@keyframes ej-orb{to{transform:rotate(-360deg)}}
.ej-scroll{animation:ej-scroll 2.2s linear infinite}
@keyframes ej-scroll{to{transform:translateX(-150px)}}
.ej-rec{animation:ej-rec 1.1s steps(2) infinite}
@keyframes ej-rec{50%{opacity:.15}}
.egg-tx .egg-cut{animation:egg-in .5s both 3s,ej-cut .5s steps(3) 3.2s 3}
@keyframes ej-cut{0%{transform:translateX(0)}33%{transform:translateX(-3px);opacity:.6}66%{transform:translateX(3px)}100%{transform:none}}
}
/* 2.22: قبو أفق الذكاء: رأس بلون القبو في الوضعين، وباب تضيء مصابيحه بعدد ما وجدت */
.page-head.v-head{position:relative;overflow:hidden;background:radial-gradient(90% 120% at 12% 30%,rgba(255,184,0,.2),rgba(255,184,0,0) 60%),linear-gradient(180deg,#120d2c,#0a0718);border-bottom-color:rgba(255,215,150,.22);color:#efe9ff}
.v-head h1{color:#fff3d6;text-shadow:0 0 24px rgba(255,200,90,.25)}
.v-head .muted{color:#cfc6ec}
.v-head .kick{display:inline-flex;align-items:center;gap:6px;padding:2px 12px;border-radius:999px;border:1px solid rgba(255,215,150,.45);background:rgba(255,215,150,.1);color:#ffd796}
.v-head .wrap{position:relative}
.v-art{position:absolute;inset-inline-end:14px;top:-8px;width:92px;height:92px;pointer-events:none}
.v-art svg{display:block;width:100%;height:100%;overflow:visible}
.v-art circle.on{filter:drop-shadow(0 0 4px #ffb800)}
.v-head h1{max-width:calc(100% - 104px)}
@media (prefers-reduced-motion:no-preference){
.v-art .v-whl{transform-box:fill-box;transform-origin:center;animation:v-whl 14s linear infinite}
@keyframes v-whl{to{transform:rotate(360deg)}}
.v-art.open .v-ray{transform-box:view-box;transform-origin:60px 60px;animation:v-whl 18s linear infinite}
.v-art circle.on{animation:v-lamp 2.4s ease-in-out infinite alternate}
@keyframes v-lamp{to{opacity:.6}}
}
/* لحظة الفتح */
.egg-fx-vault{background:radial-gradient(circle at 50% 46%,#2a2150,#05040c 70%)}
.egg-fx-vault::before{display:none}
.fx-vlight{grid-area:1/1;width:min(80vw,330px);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#fff6c8,#ffb800 55%,rgba(255,184,0,0) 72%);opacity:0;transform:scale(.6);animation:fx-vlight .8s cubic-bezier(.2,.8,.2,1) 1.45s forwards}
@keyframes fx-vlight{to{opacity:1;transform:scale(1.25)}}
.fx-vrays{position:absolute;left:50%;top:50%;width:150vmax;height:150vmax;margin:-75vmax 0 0 -75vmax;background:repeating-conic-gradient(rgba(255,215,150,.22) 0 6deg,rgba(255,215,150,0) 6deg 20deg);-webkit-mask:radial-gradient(circle,#000 10%,transparent 60%);mask:radial-gradient(circle,#000 10%,transparent 60%);opacity:0;animation:fx-vrays 2.7s linear forwards}
@keyframes fx-vrays{0%,52%{opacity:0;transform:rotate(0)}70%{opacity:1}100%{opacity:1;transform:rotate(40deg)}}
.fx-vdoor{--s:min(72vw,300px);width:var(--s);background:radial-gradient(circle at 35% 30%,#e2ddf6,#7a7399 52%,#2e2850);border:12px solid #8d84b8;box-shadow:0 0 0 6px #241f42,0 0 0 9px rgba(255,215,150,.25),0 24px 70px rgba(0,0,0,.7),inset 0 0 30px rgba(0,0,0,.45);animation:fx-vopen .8s cubic-bezier(.55,0,.3,1) 1.5s forwards}
.fx-vbolts{inset:12%;border:2px dashed rgba(255,255,255,.22)}
.fx-vb b{position:absolute;left:50%;top:50%;width:12px;height:24px;margin:-12px 0 0 -6px;border-radius:4px;background:linear-gradient(90deg,#f4f1ff,#9a92c4);box-shadow:0 2px 4px rgba(0,0,0,.4);transform:rotate(var(--a)) translateY(calc(var(--s) * -.5 + 4px));animation:fx-vbolt .3s cubic-bezier(.5,0,.5,1) 1s forwards}
@keyframes fx-vbolt{to{transform:rotate(var(--a)) translateY(calc(var(--s) * -.5 + 26px));opacity:.85}}
.fx-vl em{position:absolute;left:50%;top:50%;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;background:#3a3460;box-shadow:inset 0 1px 2px rgba(0,0,0,.5);transform:rotate(var(--a)) translateY(calc(var(--s) * -.33));animation:fx-vlamp .25s ease-out var(--d) forwards}
@keyframes fx-vlamp{to{background:#ffd796;box-shadow:0 0 12px 3px rgba(255,184,0,.85)}}
.fx-vwheel{inset:30%;border-color:#ffd796;box-shadow:0 0 14px rgba(255,215,150,.5);animation:fx-vspin .7s cubic-bezier(.5,0,.3,1) .85s both}
.fx-vn{position:absolute;left:0;right:0;top:calc(50% + min(36vw,150px) + 26px);margin:0;display:flex;flex-direction:column;align-items:center;gap:2px;text-align:center;color:#e9dcff;font-size:.95rem;opacity:0;animation:fx-in .35s .95s forwards}
.fx-vn b{direction:ltr;font-family:var(--f-display);font-weight:800;font-size:1.5rem;color:#ffd796;text-shadow:0 0 14px rgba(255,184,0,.75)}
@keyframes fx-vopen{to{transform:rotateY(-100deg);opacity:.12}}
.vault .lab-card .muted{color:var(--sky-muted)}
/* قبو أفق الذكاء */"""
CL_NEW=r""" {v:"2.22",date:"2026-12-16",title:"أسرار بطابعها 3",items:["صار لبث «إشارة من المشتري» في «اسأل أفق» شاشة تسجيل: المشتري بأحزمته وبقعته الحمراء وقمره «آيو» يدور حوله، وموجة إشارة تتحرك، ولوحة الطاقم صارت بمصابيح حالة: أخضر لمن لا يزال يعمل، وأحمر لمن انتهت رحلته.","وللقبو لحظة فتح جديدة: سبعة مصابيح تضيء بعدد المفاجآت، ثم تنسحب المزاليج ويدور المقبض وينفتح الباب على ضوء ذهبي. ورأس صفحته صار بلون القبو، وفيه باب تضيء مصابيحه بعدد ما وجدت."]},
"""
edit('src/ai-horizon.html',[
 (JS_OLD,JS_NEW),(CSS_OLD,CSS_NEW),
 ("الإصدار 2.21 · آخر تحديث 16 ديسمبر 2026","الإصدار 2.22 · آخر تحديث 16 ديسمبر 2026"),
 (' {v:"2.21",date:"2026-12-16",title:"أسرار بطابعها 2",items:[',CL_NEW+' {v:"2.21",date:"2026-12-16",title:"أسرار بطابعها 2",items:['),
 ('if(isJupiterEgg(q)){jupiterEgg(addMsg("bot egg"));refocus();log.scrollTop=log.scrollHeight;return;}','if(isJupiterEgg(q)){const eb=addMsg("bot egg");jupiterEgg(eb);refocus();log.scrollTop+=eb.getBoundingClientRect().top-log.getBoundingClientRect().top-8;return;} /* 2.22: يبدأ العرض من أول البث */'),
 ("  bubble.append(tx,eggCrew(),real);","  bubble.append(eggJupScene(),tx,eggCrew(),real);"),
 ('<section class="page-head" style="--h:38"><div class="wrap"><span class="kick">سرّي</span><h1>قبو أفق الذكاء 🔐</h1>','<section class="page-head v-head" style="--h:38"><div class="wrap">${vaultArt(found,open)}<span class="kick">سرّي</span><h1>قبو أفق الذكاء</h1>'),
])
