/* ---- الصوت ---- كله مولّد بالكود، ولا يبدأ إلا بزر الزائر. score تكتب المشهد كاملًا على أي سياق صوتي، من لحظة from */
function score(x,out,from){const t0=x.currentTime+.06-from,at=t=>Math.max(x.currentTime,t0+t),live=t=>t>from-.02,sr=x.sampleRate;
 const nb=x.createBuffer(1,sr*2,sr),nd=nb.getChannelData(0);let s=7;for(let i=0;i<nd.length;i++){s=(s*16807)%2147483647;nd[i]=s/1073741823.5-1}
 /* صدى قاعة واسعة، محسوب */
 const ir=x.createBuffer(2,sr*3.6,sr);for(let c=0;c<2;c++){const d=ir.getChannelData(c);let l=0;for(let i=0;i<d.length;i++){s=(s*16807)%2147483647;const n=s/1073741823.5-1,k=i/d.length;l+=(n-l)*(.55*(1-k)+.03);d[i]=l*Math.pow(1-k,2.6)}}
 const rv=x.createConvolver();rv.buffer=ir;const rg=x.createGain();rg.gain.value=.55;rv.connect(rg);rg.connect(out);
 const env=(g,P)=>{/* نقاط [وقت، قيمة]، وتبدأ صحيحة ولو دخلنا في النص */let i=0;while(i<P.length&&P[i][0]<=from)i++;let v=i===0?P[0][1]:i>=P.length?P[P.length-1][1]:P[i-1][1]+(P[i][1]-P[i-1][1])*(from-P[i-1][0])/(P[i][0]-P[i-1][0]);g.setValueAtTime(v,x.currentTime);for(;i<P.length;i++)g.linearRampToValueAtTime(P[i][1],at(P[i][0]))};
 const osc=(ty,F,G,t1,t2,o={})=>{if(t2<=from)return;const a=x.createOscillator(),g=x.createGain();a.type=ty;env(a.frequency,F);env(g.gain,G);let n=a;if(o.lp){const f=x.createBiquadFilter();f.type='lowpass';f.Q.value=o.q||.7;env(f.frequency,o.lp);n.connect(f);n=f}n.connect(g);let e=g;if(o.pan!=null&&x.createStereoPanner){const p=x.createStereoPanner();p.pan.value=o.pan;g.connect(p);e=p}e.connect(out);if(o.rv){const r=x.createGain();r.gain.value=o.rv;e.connect(r);r.connect(rv)}if(o.det)a.detune.value=o.det;a.start(at(t1));a.stop(at(t2)+.05)};
 const noise=(ty,F,Q,G,t1,t2,o={})=>{if(t2<=from)return;const a=x.createBufferSource(),f=x.createBiquadFilter(),g=x.createGain();a.buffer=nb;a.loop=true;f.type=ty;f.Q.value=Q;env(f.frequency,F);env(g.gain,G);a.connect(f);f.connect(g);g.connect(out);if(o.rv){const r=x.createGain();r.gain.value=o.rv;g.connect(r);r.connect(rv)}a.start(at(t1));a.stop(at(t2)+.05)};
 /* ضربة عميقة تنسمع حتى من سماعة جوال: جسم منخفض، وتوافقياته فوق 180 هرتز، ونقرة قصيرة */
 const deep=(t,f0,f1,d,v)=>{osc('sine',[[t,f0],[t+d*.16,f1*1.4],[t+d,f1]],[[t-.008,0],[t,v],[t+d*.2,v*.6],[t+d,0]],t-.008,t+d,{rv:.25});osc('triangle',[[t,f0*3.2],[t+d*.2,f1*5],[t+d*.8,f1*4.1]],[[t-.008,0],[t,v*.42],[t+d*.25,v*.20],[t+d*.8,0]],t-.008,t+d*.8,{lp:[[t,1500],[t+d*.7,320]],q:1.2,rv:.4});osc('sawtooth',[[t,f1*6],[t+d*.5,f1*5.1]],[[t-.006,0],[t+.01,v*.10],[t+d*.5,0]],t-.006,t+d*.5,{lp:[[t,1200],[t+d*.5,260]],q:1});noise('bandpass',[[t,2600],[t+.05,1700]],.9,[[t-.002,0],[t,v*.55],[t+.05,0]],t-.002,t+.05)};
 /* همسة قصيرة مع كل جملة يقولها أفق */
 const say=(t,n)=>n.forEach((m,i)=>{const u=t+i*.11;osc('sine',[[u,hz(m)*.97],[u+.04,hz(m)]],[[u-.004,0],[u+.012,.085],[u+.24,0]],u-.004,u+.24,{rv:.6});osc('sine',[[u,hz(m+24)],[u+.05,hz(m+24)]],[[u-.002,0],[u+.004,.014],[u+.06,0]],u-.002,u+.06)});
 const hz=m=>440*Math.pow(2,(m-69)/12),a=A;
 /* 0. قبل الصفر: نبضات تقترب، وهدير يصعد وينقطع عند الصفر */
 for(let i=5;i>0;i--){const t=-i,v=.10+.05*(5-i);osc('sine',[[t,74],[t+.18,44]],[[t-.004,0],[t+.006,v*2.4],[t+.22,0]],t-.004,t+.22);osc('triangle',[[t,222],[t+.18,140]],[[t-.004,0],[t+.006,v*.55],[t+.16,0]],t-.004,t+.16);osc('sine',[[t+.24,66],[t+.40,42]],[[t+.236,0],[t+.246,v*1.5],[t+.44,0]],t+.236,t+.44);osc('sine',[[t,1900],[t+.03,1900]],[[t-.002,0],[t,v*.28],[t+.04,0]],t-.002,t+.04,{rv:.5})}
 osc('sawtooth',[[-5,41],[0,49]],[[-5,0],[-.12,.17],[-.02,0]],-5,0,{lp:[[-5,70],[0,330]],q:3});noise('bandpass',[[-3,400],[0,2400]],1.4,[[-3,0],[-.1,.12],[-.02,0]],-3,0);
 /* 1. سكون، ثم نقطة الضوء */
 osc('sine',[[a.spark,1900],[a.out,2600]],[[a.spark,0],[a.out-.15,.05],[a.out,0]],a.spark,a.out,{rv:.7});
 noise('bandpass',[[a.spark,500],[a.out,3800]],3,[[a.spark,0],[a.out-.03,.10],[a.out,0]],a.spark,a.out);
 /* 2. الضربة */
 say(.62,[76,73]);deep(a.hit,120,34,1.8,.9);[[a.fall+1.25,.5],[a.fall+2.45,.62]].forEach(([t,v])=>deep(t,92,38,1.1,v));
 noise('lowpass',[[a.hit,2600],[a.hit+.9,120]],.6,[[a.hit-.01,0],[a.hit,.55],[a.hit+.25,.22],[a.hit+1.3,0]],a.hit-.01,a.hit+1.3,{rv:.6});
 /* 3. البلع: هدير يصعد، ونغمة تهبط بلا نهاية */
 osc('sawtooth',[[a.hit,36.7],[a.solo,34],[a.dive,33],[a.dark,55]],[[a.hit,0],[a.fall+1,.13],[a.solo-.6,.30],[a.solo+.4,.12],[a.dive,.15],[a.dark-.12,.42],[a.dark-.02,0]],a.hit,a.dark,{lp:[[a.hit,90],[a.solo-.6,420],[a.solo+.4,130],[a.dive+.2,160],[a.dark-.1,900]],q:2});
 osc('sawtooth',[[a.hit,36.9],[a.dive,33.3],[a.dark,55.6]],[[a.hit,0],[a.solo-.6,.22],[a.solo+.4,.08],[a.dark-.12,.34],[a.dark-.02,0]],a.hit,a.dark,{lp:[[a.hit,80],[a.solo-.6,360],[a.solo+.4,120],[a.dark-.1,800]],q:2,pan:-.4});
 for(let i=0;i<4;i++){const f=880/Math.pow(2,i*.5);osc('sine',[[a.fall,f],[a.solo-.4,f/3.2]],[[a.fall,0],[a.fall+1.4+i*.3,.035],[a.solo-1,.05],[a.solo-.3,0]],a.fall,a.solo-.3,{pan:(i%2?.6:-.6),rv:.5})}
 noise('bandpass',[[a.fall,300],[a.solo-1,1500],[a.solo-.2,260]],1.1,[[a.fall,0],[a.solo-1.1,.30],[a.solo-.2,.02]],a.fall,a.solo-.2,{rv:.3});
 /* التمزق: طقطقة زجاج ورمل، أكثف مع كل بلعة */
 {let z=11;const rn=()=>(z=(z*16807)%2147483647)/2147483647;for(let i=0;i<96;i++){const g=i%3,t=a.fall+[0,1.25,2.45][g]+Math.pow(rn(),1.6)*[1,1,1.35][g],v=(.03+.10*Math.pow(rn(),3))*(1+g*.25),f=1800+rn()*4200,d=.012+.05*rn();noise('bandpass',[[t,f],[t+d,f*.6]],5+rn()*8,[[t-.001,0],[t,v*2.2],[t+d,0]],t-.001,t+d,i%5?{}:{rv:.4})}}
 for(let i=0;i<9;i++){const t=a.fall+.25+(a.span+.4)*Math.pow(i/8,.62);noise('bandpass',[[t,2300-i*90],[t+.4,260]],3,[[t,0],[t+.08,.09+.012*i],[t+.42,0]],t,t+.42,{rv:.3})}
 /* آخر كلمة: وتر مشدود، ثم ينقطع */
 osc('triangle',[[a.last,220],[a.snap,311],[a.snap+.6,58]],[[a.last-.4,0],[a.last+.5,.07],[a.snap-.05,.15],[a.snap+.55,.10],[a.snap+.65,0]],a.last-.4,a.snap+.65,{rv:.8});
 deep(a.snap+.55,96,34,1.3,.62);
 /* آخر نقطة نور: نغمة زجاجية خافتة تنزل وتبرد */
 osc('sine',[[a.snap+1.05,1318],[a.snap+1.7,1108],[a.dive,330]],[[a.snap+1.04,0],[a.snap+1.2,.026],[a.dive-.7,.020],[a.dive,0]],a.snap+1.04,a.dive,{rv:.9,pan:.3});
 /* الهيبة: وتر ثقيل بطيء لحاله */
 [[33,.11],[40,.09],[45,.085],[52,.07],[57,.045]].forEach(([m,v],i)=>osc('sawtooth',[[a.solo-.4,hz(m)],[a.dark,hz(m)*1.03]],[[a.solo-.4,0],[a.solo+1.1,v],[a.dive,v*1.2],[a.dark-.12,v*.6],[a.dark-.02,0]],a.solo-.4,a.dark,{lp:[[a.solo,420],[a.dive,1500],[a.dark,2400]],pan:(i%2?.35:-.35),rv:.6}));
 /* 4. السقوط */
 noise('bandpass',[[a.dive,180],[a.dark-.05,4200]],.8,[[a.dive,0],[a.dark-.12,.40],[a.dark-.02,0]],a.dive,a.dark);
 [0,7.02,12].forEach((k,i)=>osc('triangle',[[a.dive-.6,hz(45+k)],[a.dark-.04,hz(69+k)]],[[a.dive-.6,0],[a.dark-.14,.12-.025*i],[a.dark-.02,0]],a.dive-.6,a.dark,{rv:.2,pan:(i-1)*.5}));
 osc('sine',[[a.dive,55],[a.dark-.05,440]],[[a.dive,0],[a.dark-.1,.22],[a.dark-.02,0]],a.dive,a.dark);
 /* 5. ظلام: صمت مقصود. 6. الأسطرلاب: طبل ونفخة فخمة أكثر من اللازم */
 for(let i=0;i<9;i++){const t=a.joke+.05+i*.075;noise('lowpass',[[t,900],[t+.09,300]],.8,[[t,0],[t+.006,.10+.028*i],[t+.09,0]],t,t+.09,{rv:.3})}
 const br=(m,t,d,v)=>[-7,0,6].forEach((dt,i)=>osc('sawtooth',[[t,hz(m)*.985],[t+.07,hz(m)]],[[t,0],[t+.05,v],[t+d*.7,v*.8],[t+d,0]],t,t+d,{lp:[[t,500],[t+.09,2700],[t+d,900]],q:1,det:dt,pan:(i-1)*.45,rv:.4}));
 const J=a.joke+.78;[[58,0,.17],[58,.19,.17],[62,.38,.17],[65,.57,.62]].forEach(([m,t,d])=>{br(m,J+t,d,.19);br(m+12,J+t,d,.11)});[46,58,62,65,70,74].forEach(m=>br(m,J+1.27,1.7,.10));osc('sine',[[J+1.27,117],[J+1.9,58]],[[J+1.26,0],[J+1.28,.55],[J+2.4,0]],J+1.26,J+2.4);noise('highpass',[[J+1.27,5200],[J+3,7000]],.5,[[J+1.26,0],[J+1.28,.05],[J+3,0]],J+1.26,J+3,{rv:.5});
 [82,86,89,94].forEach((m,i)=>osc('sine',[[J+1.5,hz(m)],[J+2,hz(m)]],[[J+1.5+i*.07,0],[J+1.52+i*.07,.05],[J+2.6+i*.07,0]],J+1.5+i*.07,J+2.6+i*.07,{rv:.9}));
 /* وهو معروض: وتر دافي هادي ونقرات بطيئة، تنقطع قبل النقطة بشعرة */
 [[46,.030],[58,.026],[62,.022],[65,.020],[69,.012]].forEach(([m,v],i)=>osc('triangle',[[J+2.2,hz(m)],[a.plip,hz(m)]],[[J+2.2,0],[J+3.4+i*.15,v],[a.plip-.22,v],[a.plip-.12,0]],J+2.2,a.plip-.12,{lp:[[J+2.2,700],[a.plip,1300]],rv:.7,pan:(i-2)*.25}));
 [77,82,86,81,84,89].forEach((m,i)=>{const t=a.vote+.1+i*.72;if(t<a.plip-.6)osc('sine',[[t,hz(m)],[t+.9,hz(m)]],[[t-.004,0],[t+.01,.040],[t+.9,0]],t-.004,Math.min(t+.9,a.plip-.12),{rv:.9,pan:i%2?.3:-.3})});
 /* 7. نقطة، سكتة، شفطة، شرارة */
 osc('sine',[[a.plip,420],[a.plip+.05,980]],[[a.plip-.004,0],[a.plip+.004,.34],[a.plip+.09,0]],a.plip-.004,a.plip+.09,{rv:.15});
 osc('sawtooth',[[a.slurp,240],[a.slurp+.62,1500],[a.jend,90]],[[a.slurp,0],[a.slurp+.1,.10],[a.slurp+.62,.17],[a.jend,0]],a.slurp,a.jend,{lp:[[a.slurp,500],[a.slurp+.62,3400],[a.jend,200]],q:7});
 noise('bandpass',[[a.slurp,350],[a.slurp+.66,5200]],3,[[a.slurp,0],[a.slurp+.62,.42],[a.slurp+.72,0]],a.slurp,a.slurp+.72);
 osc('sine',[[a.jend+.12,190],[a.jend+.22,60]],[[a.jend+.11,0],[a.jend+.13,.4],[a.jend+.27,0]],a.jend+.11,a.jend+.27);
 [96,101,108].forEach((m,i)=>osc('sine',[[a.burp,hz(m)],[a.burp+.4,hz(m)]],[[a.burp+i*.05,0],[a.burp+.01+i*.05,.07],[a.burp+.45+i*.05,0]],a.burp+i*.05,a.burp+.45+i*.05,{rv:.8}));
 /* 8. الشروق: خيط واحد، ثم وتر يتفتح مع الشمس */
 [[50,.020],[57,.022],[62,.020],[69,.012]].forEach(([m,v],i)=>osc('triangle',[[a.line-.1,hz(m)],[a.sun,hz(m)]],[[a.line-.1,0],[a.line+1.2+i*.3,v],[a.dawn,v*1.3],[a.sun,0]],a.line-.1,a.sun,{lp:[[a.line,500],[a.dawn,900]],rv:.8,pan:(i-1.5)*.35}));say(a.line+.05,[74,78]);say(a.ask+.05,[78,74,69]);say(a.rep+.05,[69,74]);say(a.dress+.05,[74,76,81]);
 const D=a.dawn,S=a.sun,E=a.end+1.6;osc('sine',[[D,hz(74)],[E,hz(74)]],[[D+.1,0],[D+1.2,.045],[S,.05],[E,0]],D+.1,E,{rv:.9});
 [[38,.16],[45,.10],[50,.10],[57,.075],[62,.06],[66,.06],[69,.045],[76,.035]].forEach(([m,v],i)=>[-5,5].forEach(dt=>osc(i<2?'triangle':'sawtooth',[[D,hz(m)],[E,hz(m)]],[[D+.5+i*.09,0],[S-.2,v*.6],[S+.35,v*1.5],[S+1.9,v*1.1],[E,0]],D+.5,E,{lp:[[D,220],[S-.3,700],[S+.5,3000],[E,500]],det:dt,pan:dt/9,rv:.5})));
 osc('sine',[[S,73.4],[S+2.4,36.7]],[[S-.02,0],[S+.10,.42],[S+2.6,0]],S-.02,S+2.6);
 /* النقطة ترجع للشعار */osc('sine',[[a.page+.1,hz(81)],[a.page+1.1,hz(93)]],[[a.page+.1,0],[a.page+.5,.03],[a.page+1.1,0]],a.page+.1,a.page+1.1,{rv:.8});[93,98].forEach((m,i)=>osc('sine',[[a.page+1.28+i*.07,hz(m)],[a.page+2.2,hz(m)]],[[a.page+1.27+i*.07,0],[a.page+1.285+i*.07,.09],[a.page+2.3,0]],a.page+1.27+i*.07,a.page+2.3,{rv:.9}));noise('highpass',[[S-1.2,3000],[S,6500],[S+2,9000]],.4,[[S-1.2,0],[S,.026],[S+2.2,0]],S-1.2,S+2.2,{rv:.7});
 [74,78,81,86,88,93,98].forEach((m,i)=>{const t=S+.12+i*.17;osc('sine',[[t,hz(m)],[t+1.6,hz(m)]],[[t,0],[t+.012,.10],[t+1.6,0]],t,t+1.6,{rv:.9,pan:(i%2?.4:-.4)});osc('sine',[[t,hz(m)*3.01],[t+.3,hz(m)*3.01]],[[t,0],[t+.006,.014],[t+.3,0]],t,t+.3)})}
function soundOn(now){const X=window.AudioContext||window.webkitAudioContext;const x=new X(),m=x.createGain(),c=x.createDynamicsCompressor();c.threshold.value=-14;c.ratio.value=5;m.connect(c);c.connect(x.destination);let bus=null;const go=()=>{if(bus){const b=bus;b.gain.setTargetAtTime(0,x.currentTime,.05);setTimeout(()=>b.disconnect(),400)}bus=x.createGain();bus.gain.value=.66;bus.connect(m);score(x,bus,now())};x.resume&&x.resume();go();
 return{mute(v){m.gain.setTargetAtTime(v?0:1,x.currentTime,.04)},jump(){setTimeout(go,30)},end(){setTimeout(()=>{m.gain.setTargetAtTime(0,x.currentTime,.5);setTimeout(()=>x.close&&x.close(),2200)},1500)}}}
