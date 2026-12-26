# يربط المشاهد الحية (الألعاب والتجارب) برسم scenes.js، بلا لمس الحساب ولا التحكم
def lazy(z):
    def r(a,b,n=1):
        nonlocal z
        assert z.count(a)==n,(z.count(a),a[:90]);z=z.replace(a,b)
    ON='UP.S.on()'
    r('function gmSprite(k,r,dpr){','function gmSprite(k,r,dpr){if(UP.S.on())return UP.S.sprite(k,r,dpr);')
    r('function gmImg(k,r){const key=k+"|"+(r||52);','function gmImg(k,r){const key=k+"|"+(r||52)+UP.S.on();')
    r('<img alt="" src="${gmImg(k,60)}">','<img alt="" src="${gmImg(k,60)}"${UP.S.on()?k==="saturn"?\' style="inset:-59.5%;width:219%;height:219%"\':k==="uranus"?\' style="inset:-34.5%;width:169%;height:169%"\':"":""}>')
    r('function gdEarth(k){','function gdEarth(k){if(UP.S.on())return UP.S.guardEarth(k,GD_E.r);')
    r('function gmSpacePaint(b,W,H,R,pal){','function gmSpacePaint(b,W,H,R,pal){if(UP.S.on())return UP.S.space(b,W,H,R,pal);')
    r('function gmGalaxy(b,cx,cy,r,rot,col){','function gmGalaxy(b,cx,cy,r,rot,col){if(UP.S.on())return UP.S.galaxy(b,cx,cy,r,rot,col);')
    r('function gmCatchBg(kind,W,H,dpr){','function gmCatchBg(kind,W,H,dpr){if(UP.S.on())return UP.S.catchBg(kind,W,H,dpr,gmRnd(gmHash("catch-"+kind)));')
    r('function gmProbe(x,s,gold,t){','function gmProbe(x,s,gold,t){if(UP.S.on())return UP.S.probe(x,s,gold);')
    r('function gmDrawStars(x,bg,t,RM,a){','function gmDrawStars(x,bg,t,RM,a){if(UP.S.on()){x.fillStyle="#fff";for(let i=0;i<bg.length;i+=2){const [sx,sy,sr,ph]=bg[i];x.globalAlpha=(a||1)*(.3+.4*(RM?.5:(.5+.5*Math.sin(t*.0012+ph))));x.beginPath();x.arc(sx,sy,.35+sr*.5,0,7);x.fill();}x.globalAlpha=1;return;}')
    # بطاقة النتيجة: الأجرام بعيدة عن اسم الصالة والعنوان
    r('dp=1;[[pl[0],880,300,120],[pl[1],170,1010,92],[pl[2],930,1080,54]].forEach(','dp=1;(UP.S.on()?[[pl[0],196,226,104],[pl[1],902,1000,88],[pl[2],150,1090,52]]:[[pl[0],880,300,120],[pl[1],170,1010,92],[pl[2],930,1080,54]]).forEach(')
    # رمية الكواكب
    r('b.scale(dpr,dpr);const T=TH_SKY[L.w],R=gmRnd(gmHash(L.n));\n','b.scale(dpr,dpr);const T=TH_SKY[L.w],R=gmRnd(gmHash(L.n)),U=UP.S.on()?UP.S.throwBg(b,W,H,gy,L.w,R):0;if(!U){\n')
    r('    /* علامات المسافة */','    }/* علامات المسافة */')
    r('ww=Math.max(10,.9*S);const rg=','ww=Math.max(10,.9*S);if(U){UP.S.wall(b,wx,gy,ww,wh,U);b.fillStyle="rgba(255,255,255,.85)";b.font="700 11px Cairo,sans-serif";b.fillText(gmNum(L.wall[1],0)+" م",wx,gy-wh-10);return;}const rg=')
    r('function drawAstro(px,py,arm,t){x.save();x.translate(px,py);','function drawAstro(px,py,arm,t){x.save();x.translate(px,py);if(UP.S.on()){UP.S.astro(x,arm);x.restore();return;}')
    r('if(L.mv){x.save();x.translate(cx,gy);','if(L.mv&&UP.S.on()){x.save();x.translate(cx,gy);UP.S.rover(x);x.restore();}else if(L.mv){x.save();x.translate(cx,gy);')
    # حارس الأرض
    r('function rock(a,r,tt){','function rock(a,r,tt){if(UP.S.on())return UP.S.asteroid(x,a,r);')
    # عجلة الفصول
    r('    {const g=x.createRadialGradient(X0,Y0,4,X0,Y0,R*.34);','    if(UP.S.on())UP.S.sun(x,X0,Y0,R*.15,3.2,.6);else{const g=x.createRadialGradient(X0,Y0,4,X0,Y0,R*.34);')
    r('const [ex,ey]=ePos(doy),er=Math.max(11,R*.11),s=gmSprite("earth",Math.round(er),dpr);x.drawImage(s,ex-s.width/dpr/2,ey-s.height/dpr/2,s.width/dpr,s.height/dpr);\n    {const a=','const [ex,ey]=ePos(doy),er=Math.max(11,R*.11),nw=UP.S.on(),s=nw?0:gmSprite("earth",Math.round(er),dpr);if(nw)UP.S.half(x,"earth",ex,ey,er,Math.atan2(Y0-ey,X0-ex));else x.drawImage(s,ex-s.width/dpr/2,ey-s.height/dpr/2,s.width/dpr,s.height/dpr);\n    if(!nw){const a=')
    r('x.beginPath();x.arc(ix,iy,ir,0,7);x.fillStyle="#1d4da8";x.fill();x.save();x.clip();x.fillStyle="#2f74d8";x.beginPath();x.arc(ix,iy,ir,-Math.PI/2,Math.PI/2);x.fill();','if(UP.S.on()){UP.S.half(x,"earth0",ix,iy,ir,0);x.save();x.beginPath();x.arc(ix,iy,ir,0,7);x.clip();}else{x.beginPath();x.arc(ix,iy,ir,0,7);x.fillStyle="#1d4da8";x.fill();x.save();x.clip();x.fillStyle="#2f74d8";x.beginPath();x.arc(ix,iy,ir,-Math.PI/2,Math.PI/2);x.fill();}')
    # المقلاع
    r('    if(L.sun){const cx=ox+180*S','    if(L.sun&&UP.S.on())UP.S.sun(b,ox+180*S,oy+(SL_H+150)*S,260*S,1.7,.6);else if(L.sun){const cx=ox+180*S')
    r('{const [gx,gy,gr]=L.g,T=RM?0:t*.001;x.save();x.translate(gx,gy);const sc=1+warp*.35;x.scale(sc,sc);','{const [gx,gy,gr]=L.g,T=RM?0:t*.001;x.save();x.translate(gx,gy);const sc=1+warp*.35;x.scale(sc,sc);if(UP.S.on()){UP.S.gate(x,gr,T);x.restore();}else{')
    r('x.beginPath();x.arc(0,0,gr*.64,0,Math.PI*1.3);x.stroke();x.restore();}','x.beginPath();x.arc(0,0,gr*.64,0,Math.PI*1.3);x.stroke();x.restore();}}')
    # التجارب
    r('function xpEarth(x,cx,cy,r,sunA,t){','function xpEarth(x,cx,cy,r,sunA,t){if(UP.S.on())return UP.S.half(x,"earth",cx,cy,r,-(sunA==null?0:sunA));')
    r('function moonDisc(x,cx,cy,r,e,dim){','function moonDisc(x,cx,cy,r,e,dim){if(UP.S.on())return UP.S.phase(x,cx,cy,r,e);')
    r('x.beginPath();x.arc(mx,my,mr,0,7);x.fillStyle="#2a2640";x.fill();x.beginPath();x.arc(mx,my,mr,-Math.PI/2,Math.PI/2);x.fillStyle="#f1ead2";x.fill();','if(UP.S.on())UP.S.half(x,"moon",mx,my,mr,0);else{x.beginPath();x.arc(mx,my,mr,0,7);x.fillStyle="#2a2640";x.fill();x.beginPath();x.arc(mx,my,mr,-Math.PI/2,Math.PI/2);x.fillStyle="#f1ead2";x.fill();}')
    r('mr=W*.03;x.beginPath();x.arc(mx,my,mr,0,7);x.fillStyle="#2a2640";x.fill();\n    x.beginPath();x.arc(mx,my,mr,sunDir-Math.PI/2,sunDir+Math.PI/2);x.fillStyle="#f1ead2";x.fill();','mr=W*.03;if(UP.S.on())UP.S.half(x,"moon",mx,my,mr,sunDir);else{x.beginPath();x.arc(mx,my,mr,0,7);x.fillStyle="#2a2640";x.fill();\n    x.beginPath();x.arc(mx,my,mr,sunDir-Math.PI/2,sunDir+Math.PI/2);x.fillStyle="#f1ead2";x.fill();}')
    r('function xpMotif(b,W,H,k,R){','function xpMotif(b,W,H,k,R){if(UP.S.on())return UP.S.motif(b,W,H,k,R);')
    r('function drawStar(x,cx,cy,r,c,L,t){','function drawStar(x,cx,cy,r,c,L,t){if(UP.S.on())return UP.S.star(x,cx,cy,r,c,L);')
    r('else{xpGlow(x,cx,cy,r*2.2,"#ffb35a",.4);const g=','else if(UP.S.on())UP.S.sun(x,cx,cy,r,2.4,.55);else{xpGlow(x,cx,cy,r*2.2,"#ffb35a",.4);const g=')
    r('function mk(k){if(tex[k])return tex[k];','function mk(k){if(tex[k])return tex[k];if(UP.S.on()&&k!=="cluster")return tex[k]=UP.S.scopeTex(k,700,gmRnd(3));')
    r('x.fillStyle="#0a0718";x.beginPath();x.moveTo(0,H);x.lineTo(0,H*.8);','if(UP.S.on())UP.S.dune(x,W,H);else{x.fillStyle="#0a0718";x.beginPath();x.moveTo(0,H);x.lineTo(0,H*.8);')
    r('x.lineTo(W,H);x.closePath();x.fill();\n    const palm=','x.lineTo(W,H);x.closePath();x.fill();}\n    const palm=')
    # ميزان الكون: العارضة خط أفق بنفس بطاقة اللعبة
    r('<ellipse cx="160" cy="22" rx="46" ry="30" fill="url(#gsb-o)"/>','<ellipse cx="160" cy="22" rx="46" ry="30" fill="url(#gsb-o)"/>${UP.S.on()?\'<path d="M157.5 26h5l3.5 60h-12z" fill="#b9abe0"/><path d="M118 91Q160 80 202 91Z" fill="#4a3aa8"/><path d="M118 91Q160 80 202 91" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><g class="gm-arm"><path d="M52 24Q160 13 268 24" fill="none" stroke="#c4abff" stroke-width="11" opacity=".16"/><path d="M52 24Q160 13 268 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/><circle cx="70" cy="22" r="4.2" fill="#ffd796"/><circle cx="250" cy="22" r="4.2" fill="#ffd796"/></g><circle cx="160" cy="19" r="8" fill="#1d1450" stroke="#ffd796" stroke-width="2.4"/><circle cx="160" cy="19" r="2.6" fill="#ffd796"/>\':""}')
    r('<path d="M156 26h8l5 62h-18z" fill="url(#gsb-p)"/>','${UP.S.on()?"<!--":""}<path d="M156 26h8l5 62h-18z" fill="url(#gsb-p)"/>')
    r('4.4 1.6-4.4 1.6-1.6 4.4-1.6-4.4-4.4-1.6 4.4-1.6z" fill="#ffd796"/></svg>','4.4 1.6-4.4 1.6-1.6 4.4-1.6-4.4-4.4-1.6 4.4-1.6z" fill="#ffd796"/>${UP.S.on()?"-->":""}</svg>')
    # الجولة الثانية
    r('function xpOriginDraw(x,W,H,k,u,t){','function xpOriginDraw(x,W,H,k,u,t){if(UP.S.on())return UP.S.origin(x,W,H,k,u,t);')
    r('function xpOrArt(k,s){s=s||56;','function xpOrArt(k,s){s=s||56;if(UP.S.on())return UP.S.orArt(k,s);')
    r('function drawIns(t){const {x,W,H}=ins;','function drawIns(t){const {x,W,H}=ins,nw=UP.S.on();if(nw)UP.S.insBg(x,W,H,S.d);else{')
    i=z.index('function drawIns(t){');j=z.index('const k=S.d,cx=W*.32',i);z=z[:j].rstrip()+'}\n    '+z[j:]
    r('if(k===7){x.fillStyle="#f4f1ff";x.beginPath();x.ellipse(cx+12*s','if(nw)UP.S.ins(x,k,cx,cy,s);else if(k===7){x.fillStyle="#f4f1ff";x.beginPath();x.ellipse(cx+12*s')
    r('x.strokeStyle="#1c2340";x.lineWidth=10;x.beginPath();x.arc(cx,cy,Rf+5,0,7);x.stroke();','if(UP.S.on())UP.S.eyeRim(x,cx,cy,Rf);else{x.strokeStyle="#1c2340";x.lineWidth=10;x.beginPath();x.arc(cx,cy,Rf+5,0,7);x.stroke();')
    r('x.lineTo(cx+Math.cos(a)*(Rf+(i%5?5:9)),cy+Math.sin(a)*(Rf+(i%5?5:9)));x.stroke();}','x.lineTo(cx+Math.cos(a)*(Rf+(i%5?5:9)),cy+Math.sin(a)*(Rf+(i%5?5:9)));x.stroke();}}')
    r('const sg=x.createLinearGradient(W,0,W*.5,0);','if(UP.S.on())UP.S.sunSide(x,W,H);else{const sg=x.createLinearGradient(W,0,W*.5,0);')
    r('x.fillStyle=sg;x.fillRect(W*.5,0,W*.5,H);','x.fillStyle=sg;x.fillRect(W*.5,0,W*.5,H);}')
    r('x.strokeStyle=tg;x.lineWidth=o.r*1.15;x.beginPath();','if(UP.S.on())UP.S.trail(x,o.x,o.y,ux,uy,o.r);else{x.strokeStyle=tg;x.lineWidth=o.r*1.15;x.beginPath();')
    r('x.lineTo(o.x-ux*tl,o.y-uy*tl);x.stroke();','x.lineTo(o.x-ux*tl,o.y-uy*tl);x.stroke();}')
    r('UP.S.half(x,"earth0",ix,iy,ir,0);','UP.S.sideEarth(x,ix,iy,ir,de);')
    r('LW=Math.max(60,Math.round(W/2));LH=Math.max(50,Math.round(H/2));','const lq=UP.S.on()?1:2;LW=Math.max(60,Math.round(W/lq));LH=Math.max(50,Math.round(H/lq));')
    r('if(!bgC||Math.round(W/2)!==LW)paint();','if(!bgC||Math.max(60,Math.round(W/(UP.S.on()?1:2)))!==LW)paint();')
    r('    /* البوصلة: في خرائط السماء الشرق على اليسار */\n','    if(UP.S.on())UP.S.lowRim(x,W,H);\n')
    r('function xpIcon(k){','function xpIcon(k){if(UP.S.on())return UP.S.xpIcon(k);')
    r('x.fill();}x.globalAlpha=1;\n  /* أجرام اللعبة في الخلفية */','x.fill();}x.globalAlpha=1;if(UP.S.on())UP.S.cardHz(x,W,H,H-184);\n  /* أجرام اللعبة في الخلفية */')
    r('  /* طيف الشمس بخطوطه، علامة القاعة */\n','  if(UP.S.on())UP.S.cardHz(x,W,H,H-184);\n  /* طيف الشمس بخطوطه، علامة القاعة */\n')
    r('gmGalaxy(x,W*.82,H*.2,260,-.5,XP_ACC[o.k]||"#c4abff");','if(!UP.S.on())gmGalaxy(x,W*.82,H*.2,260,-.5,XP_ACC[o.k]||"#c4abff");')
    LN='x.moveTo(84,H-176);x.lineTo(W-84,H-176);x.stroke();'
    assert z.count(LN)==2;z=z.replace(LN,'x.moveTo(84,H-176);x.lineTo(W-84,H-176);if(!UP.S.on())x.stroke();')
    return z
def page(s):
    import re
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    O='UP.S.on()'
    # ---- الأسرار: مشاهد الظهور ورؤوس البطاقات ----
    ON='window.UP&&UP.X&&UP.S.on()'
    r('function eggFx(kind,ms,go){if(eggStill()){go();return;}','function eggFx(kind,ms,go){if(UP.sx(()=>eggFx(kind,ms,go)))return;if(eggStill()){go();return;}if('+ON+'&&UP.X.fx[kind]){UP.X.both=teamFound().length===2;UP.X.play(kind,go);return;}')
    r('w.classList.add("egg-th");}else a.innerHTML=o.art;c.append(a);}','w.classList.add("egg-th");{const h=k==="sky"?"sky"+(skyCur?skyCur.k:"m"):k;UP.hx(()=>{if(UP.S.on()&&UP.X.head[h]){a.classList.add("up-hd");UP.X.mount(a,h,190);}});}}else a.innerHTML=o.art;c.append(a);}')
    for f,k in [('secBin','bin'),('plutoEgg','pluto')]:
        r('function '+f+'(){','function '+f+'(z){if(!z&&UP.sx('+f+'))return;if(!z&&!eggStill()&&'+ON+'){UP.X.play("'+k+'",()=>'+f+'(1));return;}')
    r('function skyCard(){const s=skyCur;if(!s)return;','function skyCard(z){const s=skyCur;if(!s)return;if(z!==1&&UP.sx(skyCard))return;if(z!==1&&!eggStill()&&'+ON+'&&(s.k!=="e"||s.tot)){UP.X.play("sky"+s.k,()=>skyCard(1));return;}')
    r('document.body.classList.add("egg-glitching");eggFx(','if(!UP.S.on())document.body.classList.add("egg-glitching");eggFx(')
    r('function eggJupScene(){','function eggJupScene(){if(UP.S.on()){const d=el("div","up-jup");d.style.minHeight="168px";UP.hx(()=>UP.X.mount(d,"jup",168));return d;}')
    r('${teamSky(k,both,"tm-scene")}<div class="wrap narrow tm-body"','${UP.S.on()?`<div class="tm-scene up-tsc"></div>`:teamSky(k,both,"tm-scene")}<div class="wrap narrow tm-body"')
    r('view.querySelector(".tm-head h1").textContent=T.name;','view.querySelector(".tm-head h1").textContent=T.name;{const z=view.querySelector(".up-tsc");if(z){const H=Math.round(Math.min(340,innerWidth*.62));z.style.minHeight=H+"px";UP.hx(()=>UP.X.mount(z,UP.X.thead(k,both),H));}}')
    r('${tmWswSky()}</div>`;','${UP.S.on()?"":tmWswSky()}</div>`;if(UP.S.on()){const z=a.firstChild;z.style.minHeight="190px";UP.hx(()=>UP.X.mount(z,UP.X.c.wsw,190));}')
    # رسومات التحديات الستة
    r('function eggxBox(k){','function eggxBox(k){UP.hx();')
    def blk(a,b,new):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:80]);i=s.index(a);j=s.index(b,i);assert j-i<2600,(j-i,a);s=s[:i]+'if('+ON+'){'+new+'}else{'+s[i:j]+'}'+s[j:]
    blk('/* سماء الظهيرة */','const P=t=>[cx+R*','UP.X.c.noon(g,w,h,cx,cy,R);')
    r('g.fillText("الزاوية مكبَّرة في الرسم لتراها",w/2,16);','if('+ON+')eggxTag(g,"الزاوية مكبَّرة في الرسم لتراها",w/2,18);else g.fillText("الزاوية مكبَّرة في الرسم لتراها",w/2,16);')
    blk('g.strokeStyle="#fff7e6";g.lineWidth=3.2;g.beginPath();g.moveTo(sx,sy);g.lineTo(sx,sy-L);','g.lineCap="butt";\n','UP.X.c.stick(g,sx,sy,sx,sy-L);UP.X.c.stick(g,ax,ay,tx,ty);')
    blk('const sk=g.createLinearGradient(0,0,0,gy);sk.addColorStop(0,p.s1)','const x=w/2,by=gy-10-y','UP.X.c.fly(g,w,h,gy,pl);')
    blk('g.save();g.translate(x,by+10);g.scale(1.35,1.35);','eggxTag(g,p.n,12,18','UP.X.heli(g,x,by+10-35*.95,.95,performance.now()/1000,sp>.05?Math.min(1,sp*1.25):0,still?0:ang);')
    blk('g.clearRect(0,0,w,h);eggxDrawStars(g,S,.8);const R=R0*s*1.05,','const halo=g.','UP.X.c.uni(g,w,h);') if 0 else None
    r('const draw=()=>{g.clearRect(0,0,w,h);eggxDrawStars(g,S,.8);const R=R0*s*1.05,','const draw=()=>{g.clearRect(0,0,w,h);if('+ON+')UP.X.c.uni(g,w,h);else eggxDrawStars(g,S,.8);const R=R0*s*1.05,')
    blk('const halo=g.createRadialGradient(cx,cy,R*.9','const [hx,hy]=pos(D[home],s);','UP.X.c.ball(g,cx,cy,R);')
    r('const gal=(x,y,i,c)=>{g.save();g.translate(x,y);g.rotate(i*.7);const gl','const gal=(x,y,i,c)=>{if('+ON+')return UP.X.c.gal(g,x,y,i,c.startsWith("rgba(125")?"#7dffb0":c.startsWith("rgba(255,138")?"#ff8a94":"");g.save();g.translate(x,y);g.rotate(i*.7);const gl')
    blk('g.shadowColor=EGGX_C.gold;g.shadowBlur=12;g.fillStyle=EGGX_C.gold;g.font="20px sans-serif"','eggxTag(g,"× "+s.toFixed(2)','UP.X.spark(g,hx,hy,17,"#ffd27a");UP.S.disc(g,hx,hy,3,"#fff");')
    blk('const sk=g.createLinearGradient(0,0,0,h);sk.addColorStop(0,"#03020c");','g.font=eggxFont(10);g.fillStyle="rgba(239,234,255,.55)";g.textAlign="right";[50','UP.X.c.up(g,w,h);')
    r('trail.forEach((t,i)=>{g.fillStyle=`rgba(220,220,235,','trail.forEach((t,i)=>{if('+ON+')return UP.X.c.puff(g,x,yOf(t)+8,i/trail.length,i);g.fillStyle=`rgba(220,220,235,')
    blk('if(open){g.fillStyle="#ff8a5c";g.beginPath();g.arc(x,y-26','eggxTag(g,Math.round(alt)+" كم"','if(open)UP.X.c.para(g,x,y);UP.X.c.rk(g,x,y,on&&fuel>0);')
    blk('const bg=g.createLinearGradient(0,0,0,h);bg.addColorStop(0,"#2a2f3f")','const ax=w*.4,ay=14','UP.X.c.lab(g,w,h,t);')
    blk('const k=grav?0:Math.sin(t*3);g.strokeStyle="#b9b2db"','if(grav){g.strokeStyle=EGGX_C.gold;g.lineWidth=2;g.beginPath();g.moveTo(sx+30','UP.X.spid(g,sx,sy,1.25,t*(grav?.5:1.4));')
    # قمر الخسوف وهالة الكسوف فوق الصفحة
    r('if(s.k==="r")skyEl.append(el("div","sky-moon"));','if(s.k==="r")skyEl.append(el("div","sky-moon"));if(s.k!=="m")UP.hx(()=>{const d=skyEl&&skyEl.querySelector(".sky-moon,.sky-corona");if(!d||!UP.S.on())return;d.classList.add("up-sk");UP.X.mount(d,UP.X.c[s.k==="r"?"red":"cor"],168);UP.X.skyAt(d);});')
    r('const body=$("#v-body"),card=t=>','UP.hx(()=>{const h=view.querySelector(".v-head"),i=EGG_ALL.map(e=>e[0]);h.classList.add("up-vh");const b=el("div","up-vbg");h.prepend(b);UP.X.mount(b,UP.X.vhead(new Set(i.map((k,n)=>found.has(k)?n:-1)),open),Math.max(230,h.offsetHeight));});const body=$("#v-body"),card=t=>')
    # خلفيات الرسوم التوضيحية
    s,n=re.subn(r'g\.fillStyle="#0(?:7060f|4030b|5050c)";g\.fillRect\(0,0,w,h\);','if(UP.S.on())UP.S.diag(g,w,h);else{g.fillStyle="#07060f";g.fillRect(0,0,w,h);}',s);assert n>=11,n
    # الأرض الصغيرة
    s,n=re.subn(r'(const eg=g\.createRadialGradient\([^)]*\);eg\.addColorStop\(0,"#9fe8ff"\);eg\.addColorStop\(1,"#1d5bd8"\);)g\.fillStyle=eg;g\.beginPath\(\);g\.arc\((\w+),(\w+),(\d+),0,7\);g\.fill\(\);',r'\1if(UP.S.on())UP.S.globe(g,"earth",\2,\3,\4*1.15,.7,-.5);else{g.fillStyle=eg;g.beginPath();g.arc(\2,\3,\4,0,7);g.fill();}',s);assert n==4,n
    # وزنك وعمرك
    r('function pwWorld(g,w,h,gy,n){','function pwWorld(g,w,h,gy,n){if(UP.S.on())return UP.S.world(g,w,h,gy,n);')
    r('function pwAstro(g,x,y,s,sq){','function pwAstro(g,x,y,s,sq){if(UP.S.on())return UP.S.astroW(g,x,y,s,sq);')
    r('    g.fillStyle="#06051a";g.fillRect(0,0,w,h);\n','    const nw=UP.S.on();if(nw)UP.S.diag(g,w,h);else{g.fillStyle="#06051a";g.fillRect(0,0,w,h);\n')
    r('plStars(g,w,h,1919,Math.round(w*h/380),.85);','plStars(g,w,h,1919,Math.round(w*h/380),.85);}')
    r('const sg=g.createRadialGradient(cx,cy,0,cx,cy,22);','if(nw)UP.S.sun(g,cx,cy,9,3,.6);else{const sg=g.createRadialGradient(cx,cy,0,cx,cy,22);')
    r('g.fillStyle=sg;g.beginPath();g.arc(cx,cy,22,0,7);g.fill();\n','g.fillStyle=sg;g.beginPath();g.arc(cx,cy,22,0,7);g.fill();}\n')
    r('const pg=g.createRadialGradient(o.x-r*.35,o.y-r*.35,.5,o.x,o.y,r);','if(nw)UP.S.globe(g,UP.S.key(o.n),o.x,o.y,r*(o.n==="زحل"?.95:1.1),cx-o.x,cy-o.y,.7);else{const pg=g.createRadialGradient(o.x-r*.35,o.y-r*.35,.5,o.x,o.y,r);')
    r('g.ellipse(o.x,o.y,r*2,r*.6,-.35,0,7);g.stroke();}','g.ellipse(o.x,o.y,r*2,r*.6,-.35,0,7);g.stroke();}}')
    # سائق على المريخ
    r('function mdGround(g,w,h,seed){','function mdGround(g,w,h,seed){if(UP.S.on())return UP.S.marsMap(g,w,h,seed);')
    r('function mdRock(g,x,y,r){','function mdRock(g,x,y,r){if(UP.S.on())return UP.S.marsRock(g,x,y,r);')
    r('function mdSand(g,x,y,r){','function mdSand(g,x,y,r){if(UP.S.on())return UP.S.marsSand(g,x,y,r);')
    r('function mdRover(g,x,y,a,s){','function mdRover(g,x,y,a,s){if(UP.S.on())return UP.S.marsRover(g,x,y,a,s||1);')
    # محكمة القمر
    r('function moonGround(g,w,h,y0,k){','function moonGround(g,w,h,y0,k){if(UP.S.on())return UP.S.moonGround(g,w,h,y0,k);')
    r('ly=y0+h*.08,s=Math.min(w,h)/260;\n','ly=y0+h*.08,s=Math.min(w,h)/260,ax=w*.3,ay=y0+h*.17;if(UP.S.on()){UP.S.lander(g,lx,ly,s*1.12,L,k);UP.S.astroL(g,ax,ay,s,L,k);}else{\n')
    r('const ax=w*.3,ay=y0+h*.17;g.fillStyle=L(.82)','g.fillStyle=L(.82)')
    r('g.arc(ax+1.5*s,ay-30*s,4.6*s,-.9,1.4);g.fill();\n','g.arc(ax+1.5*s,ay-30*s,4.6*s,-.9,1.4);g.fill();}\n')
    r('g.fillStyle=air?"#9cc7ff":"#000";g.fillRect(0,0,w,h);','if(UP.S.on()&&!air)UP.S.diag(g,w,h,3);else{g.fillStyle=air?(UP.S.on()?UP.S.lg(g,[[0,"#4a55c8"],[1,"#c3b8ff"]],0,0,0,h*.8):"#9cc7ff"):"#000";g.fillRect(0,0,w,h);}')
    r('g.fillStyle="#7fa86a";g.fillRect(0,y0,w,h-y0);','g.fillStyle=UP.S.on()?UP.S.lg(g,[[0,"#4f9a7c"],[1,"#24505a"]],0,y0,0,h):"#7fa86a";g.fillRect(0,y0,w,h-y0);')
    r('g.fillStyle=mg;g.beginPath();g.arc(mx,y,22,0,7);g.fill();','if(UP.S.on())UP.S.globe(g,"moon",mx,y,23,.7,-.5,.6);else{g.fillStyle=mg;g.beginPath();g.arc(mx,y,22,0,7);g.fill();')
    r('g.beginPath();g.arc(mx+a,y+b,r,0,7);g.fill();});\n','g.beginPath();g.arc(mx+a,y+b,r,0,7);g.fill();});}\n')
    r('for(let i=0;i<40;i++){g.fillStyle="rgba(220,225,255,.5)";','if(!UP.S.on())for(let i=0;i<40;i++){g.fillStyle="rgba(220,225,255,.5)";')
    # الصاروخ
    r('g.fillStyle="#e9e5ff";g.fillRect(X-bw/2,Y-bh,bw,bh);','if(UP.S.on())return UP.S.booster(g,X,Y,bw,bh,s.legs);g.fillStyle="#e9e5ff";g.fillRect(X-bw/2,Y-bh,bw,bh);')
    r('const gr=g.createLinearGradient(0,Y,0,Y+fl);gr.addColorStop(0,"#fff4c2")','if(UP.S.on())UP.S.flame(g,X,Y-2,4.5,fl*1.25);const gr=g.createLinearGradient(0,Y,0,Y+fl);gr.addColorStop(0,"#fff4c2")')
    r('g.moveTo(X-4.5,Y);g.lineTo(X+4.5,Y);g.lineTo(X,Y+fl);g.fill();','g.moveTo(X-4.5,Y);g.lineTo(X+4.5,Y);g.lineTo(X,Y+fl);if(!UP.S.on())g.fill();')
    r('sky.addColorStop(1,"#14213d");g.fillStyle=sky;g.fillRect(0,0,w,h);','sky.addColorStop(1,"#14213d");if(UP.S.on())UP.S.diag(g,w,h,9);else{g.fillStyle=sky;g.fillRect(0,0,w,h);}')
    r('g.fillStyle="#1c2b4a";g.fillRect(0,G.B,w,h-G.B);g.fillStyle="#4a4363";g.fillRect(G.x-30,G.B-3,60,5);','if(UP.S.on()){UP.S.sea(g,w,h,G.B);g.fillStyle="#d9d0ff";g.beginPath();g.roundRect?g.roundRect(G.x-32,G.B-3,64,6,3):g.rect(G.x-32,G.B-3,64,6);g.fill();}else{g.fillStyle="#1c2b4a";g.fillRect(0,G.B,w,h-G.B);g.fillStyle="#4a4363";g.fillRect(G.x-30,G.B-3,60,5);}')
    r('g.fillStyle=eg;g.beginPath();g.arc(cx,cy,R,0,7);g.fill();\n      g.strokeStyle="rgba(127,211,255,.35)";g.lineWidth=3;g.beginPath();g.arc(cx,cy,R+2,0,7);g.stroke();\n      g.fillStyle="#7a6a58";','if(UP.S.on())UP.S.globe(g,"earth",cx,cy,R,-.6,-.6,.6);else{g.fillStyle=eg;g.beginPath();g.arc(cx,cy,R,0,7);g.fill();\n      g.strokeStyle="rgba(127,211,255,.35)";g.lineWidth=3;g.beginPath();g.arc(cx,cy,R+2,0,7);g.stroke();}\n      g.fillStyle=UP.S.on()?"#d9d0ff":"#7a6a58";')
    r('let a=7;const r=()=>(a=(a*16807)%2147483647)/2147483647;g.fillStyle="#fff";for(let i=0;i<40;i++){','let a=7;const r=()=>(a=(a*16807)%2147483647)/2147483647;g.fillStyle="#fff";if(!UP.S.on())for(let i=0;i<40;i++){')
    # المجموعة الشمسية
    r('const sun=(g,x,y,r)=>{const sg=','const sun=(g,x,y,r)=>{if(UP.S.on())return UP.S.sun(g,x,y,r,3,.6);const sg=')
    r('const dot=(g,x,y,r,c,glow)=>{g.fillStyle=c;','const dot=(g,x,y,r,c,glow)=>{if(UP.S.on())return UP.S.orb(g,x,y,r,c,glow);g.fillStyle=c;')
    # سماء الليلة
    r('sky.addColorStop(1,"#1c1638");g.fillStyle=sky;g.fillRect(0,0,w,h);','sky.addColorStop(1,"#1c1638");if(UP.S.on()){g.fillStyle=UP.S.lg(g,[[0,"#070520"],[.7,"#141046"],[1,"#3a2a7c"]],0,0,0,h);g.fillRect(0,0,w,h);}else{g.fillStyle=sky;g.fillRect(0,0,w,h);}')
    r('g.fillStyle="#08070f";g.beginPath();g.moveTo(0,h);const R2=','if(UP.S.on()){const p=new Path2D();p.moveTo(-4,h-24);p.quadraticCurveTo(w/2,h-31,w+4,h-24);const q=new Path2D(p);q.lineTo(w+4,h);q.lineTo(-4,h);q.closePath();g.fillStyle="#0c0828";g.fill(q);UP.S.rim(g,p,0,w,"#c4abff",1.8,.25);}else{g.fillStyle="#08070f";g.beginPath();g.moveTo(0,h);const R2=')
    r('g.strokeStyle="rgba(200,190,255,.25)";g.beginPath();g.moveTo(0,h-26);g.lineTo(w,h-26);g.stroke();','g.strokeStyle="rgba(200,190,255,.25)";g.beginPath();g.moveTo(0,h-26);g.lineTo(w,h-26);g.stroke();}')
    r('g.fillStyle=gr;g.beginPath();g.arc(x,y,b.r*2.4,0,7);g.fill();g.fillStyle="#f1ead2";g.beginPath();g.arc(x,y,b.r,0,7);g.fill();continue;','g.fillStyle=gr;g.beginPath();g.arc(x,y,b.r*2.4,0,7);g.fill();if(UP.S.on())UP.S.globe(g,"moon",x,y,b.r,-.6,-.6,0);else{g.fillStyle="#f1ead2";g.beginPath();g.arc(x,y,b.r,0,7);g.fill();}continue;')
    r('g.fillStyle=sg;g.beginPath();g.arc(cx,cy,16,0,7);g.fill();','if(UP.S.on())UP.S.sun(g,cx,cy,8,3,.6);else{g.fillStyle=sg;g.beginPath();g.arc(cx,cy,16,0,7);g.fill();}')
    r('g.fillStyle="#1d5bd8";g.beginPath();g.arc(E[0],E[1],6,0,7);g.fill();','if(UP.S.on())UP.S.half(g,"earth",E[0],E[1],7,ang);else{g.fillStyle="#1d5bd8";g.beginPath();g.arc(E[0],E[1],6,0,7);g.fill();')
    r('g.arc(E[0],E[1],6,ang-Math.PI/2,ang+Math.PI/2);g.fill();','g.arc(E[0],E[1],6,ang-Math.PI/2,ang+Math.PI/2);g.fill();}')
    r('g.fillStyle=P.c;g.shadowColor=P.c;g.shadowBlur=8;g.beginPath();g.arc(Q[0],Q[1],5,0,7);g.fill();g.shadowBlur=0;','if(UP.S.on())UP.S.orb(g,Q[0],Q[1],5.5,P.c);else{g.fillStyle=P.c;g.shadowColor=P.c;g.shadowBlur=8;g.beginPath();g.arc(Q[0],Q[1],5,0,7);g.fill();g.shadowBlur=0;}')
    # ورشة الصواريخ: السماء والأرض والخريطة
    r('function skyCols(h){const P=[','function skyCols(h){const P=UP.S.on()?UP.S.launchSky:[')
    r('ctx.fillStyle=eg;ctx.beginPath();ctx.arc(W/2,cy,R,0,7);ctx.fill();\n','if(UP.S.on())return UP.S.limb(ctx,W,H,W/2,cy,R);ctx.fillStyle=eg;ctx.beginPath();ctx.arc(W/2,cy,R,0,7);ctx.fill();\n')
    r('ctx.fillStyle="rgba(255,255,255,.62)";for(let i=0;i<5;i++){','if(UP.S.on())return UP.S.cloud(ctx,x,y,cl.w,cl.h);ctx.fillStyle="rgba(255,255,255,.62)";for(let i=0;i<5;i++){')
    r('g.addColorStop(0,"#2a6fb5");g.addColorStop(1,"#123a6e");ctx.fillStyle=g;ctx.fillRect(-20,gy,W+40,H-gy+40);','g.addColorStop(0,"#2a6fb5");g.addColorStop(1,"#123a6e");if(UP.S.on()){ctx.save();ctx.translate(-20,0);UP.S.sea(ctx,W+40,Math.max(H+20,gy+1),gy);ctx.restore();}else{ctx.fillStyle=g;ctx.fillRect(-20,gy,W+40,H-gy+40);}')
    r('ctx.fillStyle="#2f6b45";ctx.fillRect(-20,gy,W+40,H-gy+40);ctx.fillStyle="#3f8a59";ctx.fillRect(-20,gy,W+40,4);','if(UP.S.on()){ctx.fillStyle=UP.S.lg(ctx,[[0,"#3f7a78"],[1,"#1d3a4e"]],0,gy,0,Math.max(H,gy+40));ctx.fillRect(-20,gy,W+40,H-gy+40);const p=new Path2D();p.moveTo(-20,gy);p.lineTo(W+20,gy);UP.S.rim(ctx,p,0,W,"#ffd0c8",2,.35);}else{ctx.fillStyle="#2f6b45";ctx.fillRect(-20,gy,W+40,H-gy+40);ctx.fillStyle="#3f8a59";ctx.fillRect(-20,gy,W+40,4);}')
    r('ctx.fillStyle="#4a4363";ctx.beginPath();ctx.moveTo(c.x-RW_D*k*2.2,gy);','ctx.fillStyle=UP.S.on()?"#8d82c4":"#4a4363";ctx.beginPath();ctx.moveTo(c.x-RW_D*k*2.2,gy);')
    r('ctx.strokeStyle="#6f6890";ctx.lineWidth=1.2;ctx.strokeRect(tx,gy-th,12,th);','ctx.strokeStyle=UP.S.on()?"#c9befa":"#6f6890";ctx.lineWidth=1.2;ctx.strokeRect(tx,gy-th,12,th);')
    r('g.addColorStop(0,"#1c3f8f");g.addColorStop(1,"#86bce9");','g.addColorStop(0,UP.S.on()?"#3a3f9e":"#1c3f8f");g.addColorStop(1,UP.S.on()?"#ffb3ae":"#86bce9");')
    r('ctx.fillStyle="#2f6b45";ctx.fillRect(x0,yg,iw,ih);','ctx.fillStyle=UP.S.on()?"#3f7a78":"#2f6b45";ctx.fillRect(x0,yg,iw,ih);')
    r('ctx.fillStyle="#02030b";ctx.fillRect(-20,-20,W+40,H+40);','ctx.fillStyle=UP.S.on()?UP.S.lg(ctx,[[0,"#0a0822"],[1,"#1a1346"]],0,0,0,H):"#02030b";ctx.fillRect(-20,-20,W+40,H+40);')
    r('    ctx.fillStyle=eg;ctx.beginPath();ctx.arc(ex,ey,R,0,7);ctx.fill();\n    ctx.save()','    if(UP.S.on())UP.S.globe(ctx,"earth",ex,ey,R,-.6,-.5,.75);else{ctx.fillStyle=eg;ctx.beginPath();ctx.arc(ex,ey,R,0,7);ctx.fill();\n    ctx.save()')
    r('ctx.arc(ex,ey,R+2,0,7);ctx.stroke();\n','ctx.arc(ex,ey,R+2,0,7);ctx.stroke();}\n')
    r('if(F.moon){ctx.fillStyle="#e9e4cf";ctx.beginPath();ctx.arc(mxp,myp,mr,0,7);ctx.fill();ctx.fillStyle="#cfc8ad";','if(F.moon){if(UP.S.on())UP.S.globe(ctx,"moon",mxp,myp,mr,-.6,-.5,.6);else{ctx.fillStyle="#e9e4cf";ctx.beginPath();ctx.arc(mxp,myp,mr,0,7);ctx.fill();}ctx.fillStyle="#cfc8ad";if(!UP.S.on())')
    # رسوم SVG
    r('<rect width="600" height="600" rx="22" fill="#0b0820"/>','<defs><radialGradient id="slrbg"><stop offset="0" stop-color="#2a1d6e"/><stop offset=".55" stop-color="#140f3e"/><stop offset="1" stop-color="#0b0822"/></radialGradient><radialGradient id="slrsn"><stop offset="0" stop-color="#fffdf4"/><stop offset=".5" stop-color="#ffe08a"/><stop offset="1" stop-color="#ffb347"/></radialGradient><radialGradient id="slrgl"><stop offset="0" stop-color="#ffb84a" stop-opacity=".6"/><stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient><radialGradient id="slrsh" cx=".3" cy=".3" r=".85"><stop offset=".45" stop-color="#04020f" stop-opacity="0"/><stop offset="1" stop-color="#04020f" stop-opacity=".6"/></radialGradient></defs><rect width="600" height="600" rx="22" fill="${UP.S.on()?"url(#slrbg)":"#0b0820"}"/>')
    r('<circle cx="300" cy="300" r="13" fill="#ffd25a"/><circle cx="300" cy="300" r="24" fill="#ffd25a" opacity=".12"/>','${UP.S.on()?\'<circle cx="300" cy="300" r="46" fill="url(#slrgl)"/><circle cx="300" cy="300" r="14" fill="url(#slrsn)"/>\':\'<circle cx="300" cy="300" r="13" fill="#ffd25a"/><circle cx="300" cy="300" r="24" fill="#ffd25a" opacity=".12"/>\'}')
    r('r="${r}" fill="${P.c}"/>`;','r="${r}" fill="${P.c}"/>`+(UP.S.on()?`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="url(#slrsh)" pointer-events="none"/>`:"");')
    r('<stop offset="0" stop-color="#1a1440"/><stop offset="1" stop-color="#0a0820"/>','<stop offset="0" stop-color="${UP.S.on()?"#0d0a30":"#1a1440"}"/><stop offset="${UP.S.on()?".7":"1"}" stop-color="${UP.S.on()?"#17114a":"#0a0820"}"/><stop offset="1" stop-color="${UP.S.on()?"#3a2a86":"#0a0820"}"/>')
    r('<circle cx="${C}" cy="${C}" r="${R}" fill="none" stroke="#8d7fd0" stroke-width="1.5"/>','<circle cx="${C}" cy="${C}" r="${R}" fill="none" stroke="${UP.S.on()?"#c4abff":"#8d7fd0"}" stroke-opacity="${UP.S.on()?.25:1}" stroke-width="${UP.S.on()?7:1.5}"/>${UP.S.on()?`<circle cx="${C}" cy="${C}" r="${R}" fill="none" stroke="#f1ebff" stroke-width="1.8"/>`:""}')
    r('r="9" fill="#f1ead2" filter="url(#skg)"/>','r="9" fill="${UP.S.on()?"#efe8fb":"#f1ead2"}" filter="url(#skg)"/>${UP.S.on()?`<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(.088)">${UP.B.M}</g>`:""}')
    r('<stop offset="0" stop-color="#1e5a8c"/><stop offset="1" stop-color="#0b1f3a"/>','<stop offset="0" stop-color="${UP.S.on()?"#5f8dff":"#1e5a8c"}"/><stop offset="1" stop-color="${UP.S.on()?"#1d1a66":"#0b1f3a"}"/>')
    r('stroke="#7fd3ff" stroke-opacity=".5" stroke-width="2"/>','stroke="${UP.S.on()?"#fff":"#7fd3ff"}" stroke-opacity="${UP.S.on()?.9:.5}" stroke-width="2"/>${UP.S.on()?`<path d="M0 226 Q300 196 600 226" fill="none" stroke="#8fb4ff" stroke-opacity=".22" stroke-width="9"/>`:""}')
    # صاروخ فالكون المقسّم: لونين مسطحين وضوء من جهة واحدة
    r('<linearGradient id="rkb" x1="0" x2="1"><stop offset="0" stop-color="#bdb5dc"/><stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#a99fcf"/>','<linearGradient id="rkb" x1="0" x2="1">${UP.S.on()?\'<stop offset="0" stop-color="#a797e6"/><stop offset=".36" stop-color="#a797e6"/><stop offset=".36" stop-color="#f4f0ff"/><stop offset="1" stop-color="#f4f0ff"/>\':\'<stop offset="0" stop-color="#bdb5dc"/><stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#a99fcf"/>\'}')
    r('<linearGradient id="rkd" x1="0" x2="1"><stop offset="0" stop-color="#15122a"/><stop offset=".5" stop-color="#3a3556"/><stop offset="1" stop-color="#15122a"/>','<linearGradient id="rkd" x1="0" x2="1">${UP.S.on()?\'<stop offset="0" stop-color="#1d1450"/><stop offset=".36" stop-color="#1d1450"/><stop offset=".36" stop-color="#4a3aa8"/><stop offset="1" stop-color="#4a3aa8"/>\':\'<stop offset="0" stop-color="#15122a"/><stop offset=".5" stop-color="#3a3556"/><stop offset="1" stop-color="#15122a"/>\'}')
    # مقارنة الأطوال: تقف على خط أفق
    r('${ticks}${sat}${sls}${f9}<path d="M0 ${g}h360" stroke="#bdb3e6"/></svg>','${ticks}${sat}${sls}${f9}${UP.S.on()?`<path d="M0 ${g}h360" stroke="#c4abff" stroke-width="8" opacity=".16"/><path d="M0 ${g}h360" stroke="#fff" stroke-width="2"/>`:`<path d="M0 ${g}h360" stroke="#bdb3e6"/>`}</svg>')
    # خزنة الأسرار: باب بلونين وحافة مضيئة
    r('<radialGradient id="vah-m" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#dcd6f4"/><stop offset=".55" stop-color="#6e6790"/><stop offset="1" stop-color="#2e2850"/></radialGradient>','${UP.S.on()?\'<linearGradient id="vah-m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3aa8"/><stop offset="1" stop-color="#1d1450"/></linearGradient>\':\'<radialGradient id="vah-m" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#dcd6f4"/><stop offset=".55" stop-color="#6e6790"/><stop offset="1" stop-color="#2e2850"/></radialGradient>\'}')
    r('stroke="#a69ccf" stroke-width="3"/>${b}','stroke="${UP.S.on()?"#6a56d0":"#a69ccf"}" stroke-width="3"/>${UP.S.on()?\'<path d="M24 38.500A42 42 0 0 1 96 38.500" fill="none" stroke="#c4abff" stroke-width="7" opacity=".22"/><path d="M24 38.500A42 42 0 0 1 96 38.500" fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round"/>\':""}${b}'.replace('8.500','8.5').replace('2.200','2.2'))
    # المشتري في التسجيل المسرّب: أشرطة مسطحة وحافة أفق
    r('const bands=[[4,"#e9d2a8"]','const bands=UP.S.on()?[[8,"#c98a58"],[22,"#c98a58"],[44,"#a8643c"],[62,"#c98a58"],[78,"#a8643c"]]:[[4,"#e9d2a8"]')
    r('<g clip-path="url(#ejc)"><circle cx="262" cy="62" r="60" fill="url(#ejg)"/>','<g clip-path="url(#ejc)"><circle cx="262" cy="62" r="60" fill="${UP.S.on()?"#efd3a6":"url(#ejg)"}"/>')
    r('<circle cx="262" cy="62" r="60" fill="url(#ejt)"/></g>','<circle cx="262" cy="62" r="60" fill="url(#ejt)"/></g>${UP.S.on()?\'<path d="M203 50A60 60 0 0 1 270 2.5" fill="none" stroke="#ffd796" stroke-width="7" opacity=".25"/><path d="M203 50A60 60 0 0 1 270 2.5" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>\':""}')
    # مشاهد الأسرار: طابعها يبقى، ويدخلها ضوء خط الأفق
    r('<circle cx="330" cy="372" r="252" fill="none" stroke="#9fd6ff" stroke-width="2" opacity=".35"/>','<circle cx="330" cy="372" r="252" fill="none" stroke="#9fd6ff" stroke-width="2" opacity=".35"/>${UP.S.rimS("M110 252A250 250 0 0 1 420 139","#7cc4ff",2)}')
    r('340 128Q370 120 400 130V150Z"/></svg>','340 128Q370 120 400 130V150Z"/>${UP.S.rimS("M0 132Q30 120 60 128T120 124Q150 116 176 126L188 130H212L224 126Q250 116 280 124T340 128Q370 120 400 130","#7fb6ff")}</svg>'.replace('340 128Q370 120 400 130V150Z"/>${','340 128Q370 120 400 130V150Z"/>${',1))
    r('T240 98Q300 88 400 104V150H0Z" fill="#8c4527"/>','T240 98Q300 88 400 104V150H0Z" fill="#8c4527"/>${UP.S.rimS("M0 108Q60 92 120 102T240 98Q300 88 400 104","#ffb27a")}')
    r("""const dunes='<path d="M0 124Q60 110 120 120T250 116Q320 106 400 120V150H0Z" fill="#05070f"/>';""","""const dunes='<path d="M0 124Q60 110 120 120T250 116Q320 106 400 120V150H0Z" fill="#05070f"/>'+UP.S.rimS("M0 124Q60 110 120 120T250 116Q320 106 400 120","#8fb4ff");""")
    r('Q340 96 400 108V150H0Z" fill="#0b1a16"/>','Q340 96 400 108V150H0Z" fill="${UP.S.on()?"#140d38":"#0b1a16"}"/>${UP.S.rimS("M0 112Q40 92 70 98Q96 104 108 120H192Q204 104 230 98Q262 92 290 104Q340 96 400 108","#c4abff")}')
    r('<g transform="translate(292 88)"><circle r="64" fill="url(#esp-g)"/>','<g transform="translate(292 88)"><circle r="64" fill="${UP.S.on()?"#d9ae88":"url(#esp-g)"}"/>')
    r('<circle r="64" fill="url(#esp-t)"/></g>','<circle r="64" fill="url(#esp-t)"/>${UP.S.on()?\'<path d="M-62 -16A64 64 0 0 1 16 -62" fill="none" stroke="#ffd796" stroke-width="7" opacity=".25"/><path d="M-62 -16A64 64 0 0 1 16 -62" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>\':""}</g>')
    r('x.fill();}x.globalAlpha=1;\n  x.direction="rtl";x.textAlign="right";x.textBaseline="alphabetic";\n  const lg=await cardLogoImg()','x.fill();}x.globalAlpha=1;if(UP.S.on())UP.S.cardHz(x,W,H,H-218);\n  x.direction="rtl";x.textAlign="right";x.textBaseline="alphabetic";\n  const lg=await cardLogoImg()',2)
    a='x.globalAlpha=1;\n  x.strokeStyle="#ffd796";x.lineWidth=6;x.strokeRect(40,40,1520,1050);';assert s.count(a)==2,s.count(a)
    q=s.index(a);s=s[:q]+a.replace('=1;','=1;if(UP.S.on())UP.S.cardHz(x,1600,1130,862);',1)+s[q+len(a):];q=s.index(a,q+10);s=s[:q]+a.replace('=1;','=1;if(UP.S.on())UP.S.cardHz(x,1600,1130,862,"#ffcf7a",["#7a4a12","#2a1806"]);',1)+s[q+len(a):]
    return s
if __name__=='__main__':
    import glob;z=open(glob.glob('/home/claude/ufuq-ai/ufuq-ai.github.io/lazy/hall-*.js')[0],encoding='utf8').read();open('/tmp/z.js','w',encoding='utf8').write(lazy(z))
