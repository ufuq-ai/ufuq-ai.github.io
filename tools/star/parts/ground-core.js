/* الأرض تحت النجم. رسم ثنائي بإضاءة حقيقية: التضاريس شبكة أوجه، ونور كل وجه وظله محسوبان من مكان النجم ولونه.
   والأشياء (ديناصور، شجر، أبراج) أشكال مسطحة تُنفخ بالضوء. كل مشهد يُرسم مرة ثم يُحفظ، وعند الانتقال تتشكل الأرض نفسها من مشهد إلى الذي بعده */
function Ground(c,W,H,HZ,DPR){
 DPR=DPR||2;const mk=(w,h)=>{if(typeof window!=="undefined"&&window.__MK)return window.__MK(w,h);const k=document.createElement("canvas");k.width=w;k.height=h;return k;};
 const TAU=Math.PI*2,sag=W*.05,cx=W/2,S=clamp(Math.min(W/390,H/690),.74,1.4),F=351*Math.min(W,560)/390,HW=Math.min(W/2,300),PM=(W/2+26)/HW,NC=Math.min(88,Math.round(42*PM)),NR=17,ZN=4.2,ZF=60;
 const Y=x=>HZ+sag*Math.pow((x-cx)/(W/2),2),X=p=>cx+p*HW,gy=(p,Z)=>Y(X(p))+F/Z;
 const css=(a,k=1)=>rgb(a,k),rgb=(a,k=1)=>"rgba("+(clamp(a[0],0,1)*255|0)+","+(clamp(a[1],0,1)*255|0)+","+(clamp(a[2],0,1)*255|0)+","+k+")",ss=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x);},mul=(a,b)=>[a[0]*b[0],a[1]*b[1],a[2]*b[2]],add=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k],sc=(a,k)=>[a[0]*k,a[1]*k,a[2]*k],hx=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255);
 const hs=(x,y)=>{let h=Math.imul(x|0,374761393)^Math.imul(y|0,668265263);h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296;};
 const N=(x,y)=>{const a=Math.floor(x),b=Math.floor(y),u=io(x-a),v=io(y-b);return lerp(lerp(hs(a,b),hs(a+1,b),u),lerp(hs(a,b+1),hs(a+1,b+1),u),v)*2-1;};
 const fb=(x,y)=>(N(x,y)+.5*N(x*2.1+7,y*2.1+3)+.25*N(x*4.3+1,y*4.3+9))/1.75, rg=(x,y)=>1-Math.abs(fb(x,y))*2;
 const cone=(p,Z,p0,Z0,w,d,h)=>h*Math.max(0,1-Math.hypot((p-p0)/w,Math.log(Z/Z0)/d));
 let sd=7;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};
 let ST=[1,.8,.45],AM=1,T=0,SX=cx,D=0,SY=HZ*.6;

 /* ===== المشاهد: h ارتفاع الأرض بالبكسل، m مادتها [ر،خ،ز،توهج] ===== */
 const side=(p,a=.2,b=1)=>ss(a,b,Math.abs(p));
 const SEA=[.14,.22,.62];
 const G={
  bare:{h:(p,Z)=>2+2.6*fb(p*3,Z*.35),m:()=>[.34,.25,.62],amb:[.30,.22,.62],haze:[.46,.30,.95],fog:.9},
  lava:{h:(p,Z)=>{const v=cone(p,Z,.60,30,.62,.75,150);return Math.max(v>112?112-(v-112)*1.4:v,0)*(.93+.07*fb(p*7,Z*.3))+cone(p,Z,-.72,38,.5,.6,86)*(.85+.25*fb(p*8,Z))+cone(p,Z,-1.12,14,.42,.6,74)+side(p,.12,.9)*(9+9*fb(p*6,Math.log(Z)*5))-3.5;},
   m:(p,Z,E,r)=>{const L=Math.log(Z/30);if(E<=0)return[.26,.10,.14,.10+.85*r*r*r+.22*Math.exp(-p*p*14)];if(E>104&&Z>26&&Z<36&&Math.abs(p-.6)<.10)return[.6,.2,.1,.9];return[.30+.06*r,.18,.30];},amb:[.34,.16,.36],haze:[.95,.38,.26],fog:1,liq:1},
  sea:{h:(p,Z)=>{const v=cone(p,Z,.62,36,.50,.6,112);return(v>84?84-(v-84)*1.2:v)*(.94+.08*fb(p*8,Z*.3))+cone(p,Z,-1.0,11,.52,.42,78)*(.8+.35*fb(p*7,Z))+cone(p,Z,-.55,50,.42,.35,30)-7;},m:(p,Z,E,r)=>E<=0?[...SEA,0,1]:[.32+.05*r,.24,.44],amb:[.26,.22,.60],haze:[.74,.46,.92],fog:.95},
  rock:{h:(p,Z)=>cone(p,Z,-.86,34,.62,.6,82)*(.8+.35*fb(p*8,Z*.4))+cone(p,Z,.98,42,.5,.5,60)*(.8+.3*fb(p*8,Z*.4))+cone(p,Z,.86,8.5,.50,.42,40)+cone(p,Z,-1.1,7,.4,.4,40)-6,m:(p,Z,E,r)=>E<=0?[...SEA,0,1]:[.40+.06*r,.31,.50],amb:[.27,.22,.60],haze:[.76,.48,.95],fog:.95},
  strom:{h:(p,Z)=>cone(p,Z,-.75,46,.62,.45,42)*(.8+.35*fb(p*8,Z*.4))+cone(p,Z,.9,50,.5,.4,34)+side(p,.34,1)*(10+3*fb(p*5,Z))*(1-ss(15,26,Z*(1+.25*fb(p*5,3))))-5,m:(p,Z,E,r)=>E<=0?[.10,.24,.50,0,1]:Z<24?[.50,.38,.44]:[.38,.30,.50],amb:[.27,.25,.62],haze:[.72,.52,.98],fog:.95},
  cell:{h:(p,Z)=>cone(p,Z,-.82,36,.62,.55,80)*(.8+.35*fb(p*8,Z*.4))+cone(p,Z,.95,46,.5,.4,40)+cone(p,Z,-1.05,8,.42,.42,42)-6,m:(p,Z,E,r)=>E<=0?[.08,.22,.54,0,1]:[.36+.05*r,.30,.50],amb:[.24,.27,.66],haze:[.52,.56,1],fog:.95},
  ice:{h:(p,Z)=>{const q=Math.floor(p*9+N(p*4,3)*.9);const cl=(.55+.55*hs(q,5));return side(p,.20,.62)*cl*(Z>13?92:0)*ss(13,17,Z)*(1-ss(44,60,Z))+cone(p,Z,-1.05,6.5,.42,.35,46)+cone(p,Z,1.08,7.5,.42,.35,52)+2.4+2*fb(p*4,Z*.5);},m:(p,Z,E,r)=>[.52+.08*r,.62+.06*r,.86],amb:[.36,.44,.86],haze:[.74,.80,1],fog:.8},
  trilo:{h:(p,Z)=>cone(p,Z,-.9,38,.62,.55,70)*(.8+.35*fb(p*8,Z*.4))+cone(p,Z,.95,44,.55,.42,46)*(.8+.3*fb(p*8,Z))+cone(p,Z,-1.0,7.5,.46,.42,44)-6,m:(p,Z,E,r)=>E<=0?[.08,.26,.58,0,1]:[.48+.05*r,.33,.40],amb:[.25,.27,.66],haze:[.56,.58,1],fog:.95},
  wood:{h:(p,Z)=>side(p,.18,1)*(44*rg(p*2.3+3,Z*.04)+26)*ss(20,40,Z)+side(p-.10*Math.sin(Z*.4),.16,.7)*(10+4*fb(p*5,Z*.6))-3.4,m:(p,Z,E,r)=>E<=0?[.10,.26,.58,0,1]:Z>26?[.22,.34+.04*r,.46]:[.20+.03*r,.40+.06*r,.36],amb:[.22,.28,.60],haze:[.48,.60,.98],fog:1.05},
  ash:{h:(p,Z)=>side(p,.18,1)*(44*rg(p*2.3+3,Z*.04)+22)*ss(20,40,Z)+side(p-.10*Math.sin(Z*.4),.16,.7)*(9+5*fb(p*6,Z*.6))-2.5,m:(p,Z,E,r)=>E<=0?[.15,.10,.22]:[.30+.05*r,.22,.32],amb:[.30,.15,.32],haze:[.80,.28,.34],fog:1.05},
  city:{h:(p,Z)=>side(p,.1,1)*6*ss(20,40,Z)+(5+7*Math.sin(p*5+Math.log(Z)*3.1)+4*fb(p*4,Z*.5))*(1-ss(22,34,Z))+cone(p,Z,-.62,9,.75,.5,15)+1,m:(p,Z,E,r)=>[.56+.05*r,.40,.52],amb:[.30,.22,.60],haze:[.66,.40,.96],fog:.95},
  dry:{h:(p,Z)=>{const a=side(p-.06*Math.sin(Z*.5),.30,.84),st=Math.floor(a*5+.35*fb(p*5,Z*.2))/5;return st*(Z>12?86:0)*ss(12,17,Z)*(1-ss(46,60,Z))+cone(p,Z,-1.1,6.5,.4,.4,40)+1.2+1.2*fb(p*4,Z*.5)-(D<64&&Math.abs(p)<.34*(1-ss(55.7,64,D))&&Z>13?4:0);},m:(p,Z,E,r)=>E<=0?[.16,.16,.42,0,1]:E>6?[.52+.05*r,.33,.44]:[.60+.05*r,.44,.52],amb:[.36,.20,.44],haze:[1,.56,.42],fog:1},
  burn:{h:(p,Z)=>cone(p,Z,.80,34,.6,.6,74)*(.7+.5*fb(p*8,Z*.4))+cone(p,Z,-.78,30,.62,.6,88)*(.7+.5*fb(p*8,Z*.4))+cone(p,Z,1.1,8,.42,.42,50)+cone(p,Z,-1.08,7,.42,.42,42)+3*fb(p*7,Z)-3.2,m:(p,Z,E,r)=>E<=0?[.15,.08,.13,.06+.80*r*r*r*r+.16*Math.exp(-p*p*9)]:[.24+.05*r,.15,.24,r>.93?.5:0],amb:[.36,.13,.26],haze:[.92,.34,.18],fog:1.1,liq:1},
  dark:{h:(p,Z)=>cone(p,Z,.80,34,.6,.6,72)*(.72+.45*fb(p*8,Z*.4))+cone(p,Z,-.78,30,.62,.6,86)*(.72+.45*fb(p*8,Z*.4))+cone(p,Z,1.1,8,.42,.42,48)+cone(p,Z,-1.08,7,.42,.42,40)+2.4+2*fb(p*6,Z*.6),m:(p,Z,E,r)=>[.40+.10*r,.44+.10*r,.62+.08*r],amb:[.10,.12,.32],haze:[.24,.30,.66],fog:.8},
  redrock:{h:(p,Z)=>{const q=Math.floor(p*7+N(p*3,8)*.8);return side(p,.24,.7)*(.45+.75*hs(q,2))*(Z>17?88:0)*ss(17,22,Z)*(1-ss(44,60,Z))+cone(p,Z,-1.08,7,.46,.45,50)+cone(p,Z,1.12,6,.4,.4,40)+2.5+3.4*fb(p*4,Z*.5);},m:(p,Z,E,r)=>[.50+.06*r,.30,.42],amb:[.34,.16,.44],haze:[.92,.28,.36],fog:1}};
 G.air=Object.assign({},G.strom,{amb:[.22,.30,.68],haze:[.46,.62,1]});G.dawn=G.wood;G.dino=G.wood;

 /* ===== شبكة المشهد: مواضع، ولون الظل، ولون النور ===== */
 const ZJ=[];for(let j=0;j<=NR;j++)ZJ.push(ZF*Math.pow(ZN/ZF,j/NR)); /* من البعيد إلى القريب */
 const P=[];for(let i=0;i<=NC;i++)P.push(-PM+2*PM*i/NC);
 const NT=NC*NR*2,V=(NC+1)*(NR+1),SCX=new Float32Array(V),SB=new Float32Array(V);for(let j=0;j<=NR;j++)for(let i=0;i<=NC;i++){const k=j*(NC+1)+i;SCX[k]=X(P[i]+(i&&i<NC?(hs(i,j)-.5)*.6*2*PM/NC:0));SB[k]=Y(SCX[k])+F/ZJ[j];}
 const LP=[0,17,34]; /* مكان النور في العالم */
 function mesh(e){const g=G[e],h=new Float32Array(V),A=new Float32Array(NT*3),L=new Float32Array(NT*3),em=[],px=k=>(SCX[k]-cx)/HW;let sky0=null;
  const wat=new Uint8Array(NT);
  for(let k=0;k<V;k++)h[k]=g.h(px(k),ZJ[k/(NC+1)|0]);
  const pos=k=>{const Z=ZJ[k/(NC+1)|0];return[(SCX[k]-cx)/F*Z,Math.max(0,h[k])*S*Z/F,Z];};
  const at=(x,z)=>{if(z>ZF||z<ZN)return 0;const p=x/z*F/HW,j=Math.log(z/ZF)/Math.log(ZN/ZF)*NR,i=(p+PM)/(2*PM)*NC;if(i<0||i>=NC||j>=NR)return 0;const a=i|0,b=j|0,u=i-a,v=j-b,q=b*(NC+1)+a;return Math.max(0,lerp(lerp(h[q],h[q+1],u),lerp(h[q+NC+1],h[q+NC+2],u),v))*S*z/F;};
  let n=0;for(let j=0;j<NR;j++)for(let i=0;i<NC;i++)for(let s=0;s<2;s++,n++){const a=j*(NC+1)+i,f=(i+j)&1,t=f?(s?[a+1,a+NC+2,a+NC+1]:[a,a+1,a+NC+1]):(s?[a,a+NC+2,a+NC+1]:[a,a+1,a+NC+2]);
   const p0=pos(t[0]),p1=pos(t[1]),p2=pos(t[2]),m=[(p0[0]+p1[0]+p2[0])/3,(p0[1]+p1[1]+p2[1])/3,(p0[2]+p1[2]+p2[2])/3],ex=p1.map((v,q)=>v-p0[q]),ey=p2.map((v,q)=>v-p0[q]);
   let nx=ex[1]*ey[2]-ex[2]*ey[1],ny=ex[2]*ey[0]-ex[0]*ey[2],nz=ex[0]*ey[1]-ex[1]*ey[0],l=Math.hypot(nx,ny,nz)||1;if(ny<0)l=-l;nx/=l;ny/=l;nz/=l;
   const E=(h[t[0]]+h[t[1]]+h[t[2]])/3,Z=m[2],pp=m[0]/Z*F/HW,r=hs(n,31),M=g.m(pp,Z,E,r),fogk=(1-Math.exp(-Math.pow(Z/44,1.8)*g.fog*1.1)),near=Math.exp(-Math.pow(pp/.42,2));
   let lx=LP[0]-m[0],ly=LP[1]-m[1],lz=LP[2]-m[2],ll=Math.hypot(lx,ly,lz);lx/=ll;ly/=ll;lz/=ll;let dif=Math.max(0,nx*lx+ny*ly+nz*lz),am,li;
   if(M[4]){/* ماء: يعكس السماء، وما وراءه من جبال */wat[n]=1;const fr=.25+.75*ss(5,40,Z);am=add(sc(M,.80),mul(g.haze,[.55,.55,.7]),fr*.62);let rf=0;for(let q=1;q<9;q++){const z2=Z*(1+q*q*.11);if(at(m[0]/Z*z2,z2)>(z2-Z)/Z*1.05){rf=1-q*.05;break;}}am=sc(am,(1-.52*rf)*(.94+.12*r));li=sc([1,1,1],(.05+.42*near*fr)*(1-.6*rf));}
   else{let sh=1;for(let q=1;q<=7;q++){const d=q*q*.42+.4,yy=at(m[0]+lx*d,m[2]+lz*d);if(yy>m[1]+ly*d+.05){sh=Math.min(sh,clamp((1-(yy-m[1]-ly*d)*1.6),.0,1));}}
    am=mul(M,g.amb);am=sc(am,(.55+.75*Math.max(0,ny))*(1+.25*-nz)*(.93+.14*r));li=sc(M,(1.55*Math.pow(dif,.85)*sh+.10*Math.max(0,ny))*(.95+.1*r));
    if(M[3]){am=add(am,mix3([.80,.10,.09],[1,.50,.16],Math.min(1,M[3]*M[3]*1.2)),M[3]*1.05);em.push([n,M[3],r*9]);}}
   const hz=add(sc(g.haze,.42),sc(g.haze,.30),near);for(let q=0;q<3;q++){A[n*3+q]=lerp(am[q],hz[q],fogk*.86);L[n*3+q]=lerp(li[q],.34*near+.05,fogk*.86);}}
  return{h,A,L,em,wat,e};}
 const IDX=new Uint16Array(NT*3);{let n=0;for(let j=0;j<NR;j++)for(let i=0;i<NC;i++)for(let s=0;s<2;s++,n++){const a=j*(NC+1)+i,f=(i+j)&1,t=f?(s?[a+1,a+NC+2,a+NC+1]:[a,a+1,a+NC+1]):(s?[a,a+NC+2,a+NC+1]:[a,a+1,a+NC+2]);IDX.set(t,n*3);}}
 const YS=new Float32Array(V);
 function land(x,a,b,k){/* يرسم الشبكة، أو ما بين مشهدين */
  for(let v=0;v<V;v++)YS[v]=SB[v]-Math.max(0,b&&k>0?lerp(a.h[v],b.h[v],k):a.h[v])*S;
  const st=sc(mix3(ST,[1,.92,.88],.34),AM*.94);let n=0;x.lineJoin="round";x.lineWidth=.9;
  for(let j=0;j<NR;j++)for(let i=0;i<NC;i++)for(let s=0;s<2;s++,n++){const q=n*3,t0=IDX[q],t1=IDX[q+1],t2=IDX[q+2],y0=YS[t0],y1=YS[t1],y2=YS[t2],x0=SCX[t0],x1=SCX[t1],x2=SCX[t2];
   if((x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)<-.01)continue;if(y0>H&&y1>H&&y2>H)continue;
   let r=0,g=0,l=0;const m=b&&k>0;const A0=m?lerp(a.A[q],b.A[q],k):a.A[q],A1=m?lerp(a.A[q+1],b.A[q+1],k):a.A[q+1],A2=m?lerp(a.A[q+2],b.A[q+2],k):a.A[q+2],L0=m?lerp(a.L[q],b.L[q],k):a.L[q],L1=m?lerp(a.L[q+1],b.L[q+1],k):a.L[q+1],L2=m?lerp(a.L[q+2],b.L[q+2],k):a.L[q+2];
   r=A0+L0*st[0];g=A1+L1*st[1];l=A2+L2*st[2];x.fillStyle=x.strokeStyle="rgb("+(Math.min(1,r)*255|0)+","+(Math.min(1,g)*255|0)+","+(Math.min(1,l)*255|0)+")";x.beginPath();x.moveTo(x0,y0);x.lineTo(x1,y1);x.lineTo(x2,y2);x.closePath();x.fill();if(!m)x.stroke();}
  /* حافة النور على كل ما يعلو الأفق */
  x.lineCap="round";for(let i=0;i<NC;i++){let y0=1e9,y1=1e9;for(let j=0;j<=NR;j++){y0=Math.min(y0,YS[j*(NC+1)+i]);y1=Math.min(y1,YS[j*(NC+1)+i+1]);}const xx=(SCX[i]+SCX[i+1])/2;const x0=X(P[i]),x1=X(P[i+1]),up=Math.min(Y(x0)-y0,Y(x1)-y1);if(up<3)continue;const slope=(y1-y0)/(x1-x0)*(xx<cx?1:-1),f=clamp(.62+slope*.9,.10,1)*(.35+.65*Math.exp(-Math.pow((xx-cx)/(HW*.85),2)));x.strokeStyle=rgb(mix3(ST,[1,1,1],.35),f*AM*.9);x.lineWidth=1.25*S;x.beginPath();x.moveTo(x0,y0);x.lineTo(x1,y1);x.stroke();}}

 /* ===== أشكال تُنفخ بالضوء ===== */
 const Q=Math.min(DPR,2.5),mst=()=>mix3(ST,[1,.92,.88],.30);
 function puff(w,h,parts,o={}){/* parts: [مسار، لون، نصف قطر الانتفاخ] بإحداثيات أصلها موضع القدم */const q=Q*(o.s||1)*(o.r||1),ox=o.ox==null?w/2:o.ox,oy=o.oy==null?h-2:o.oy,PW=Math.ceil(w*q),PH=Math.ceil(h*q),wr={willReadFrequently:true},out=mk(PW,PH),x=out.getContext("2d",wr),lx=(o.lx||-1)*.72,ly=-.52,lz=.46,amb=o.amb||[.30,.24,.60],st=o.st||mst();
  /* كلها تُقرأ وتُكتب كثيرًا، فتبقى في ذاكرة المعالج */const tmp=mk(PW,PH),fc=mk(PW,PH),rc=mk(PW,PH),t=tmp.getContext("2d",wr);
  for(const [d,col,bul,opt={}] of parts){const pw=PW,ph=PH;t.setTransform(1,0,0,1,0,0);t.clearRect(0,0,pw,ph);t.setTransform(q,0,0,q,ox*q,oy*q);t.fillStyle="#fff";if(typeof d==="string")t.fill(new Path2D(d));else{t.strokeStyle="#fff";t.lineCap="round";t.lineJoin="round";d(t);}
   const im=t.getImageData(0,0,pw,ph),a=im.data,n=pw*ph,ds=new Float32Array(n);const B=(bul||8)*q;
   let bx=pw,by=ph,ex=0,ey=0;for(let y=0,i=0;y<ph;y++)for(let v=0;v<pw;v++,i++)if(a[i*4+3]>0){if(a[i*4+3]>127)ds[i]=1e4;if(v<bx)bx=v;if(v>ex)ex=v;if(y<by)by=y;if(y>ey)ey=y;}ex=Math.min(pw,ex+1);ey=Math.min(ph,ey+1);
   for(let y=by;y<ey;y++)for(let i=bx;i<ex;i++){const k=y*pw+i;if(!ds[k])continue;let v=ds[k];if(i)v=Math.min(v,ds[k-1]+1);else v=1;if(y){v=Math.min(v,ds[k-pw]+1);if(i)v=Math.min(v,ds[k-pw-1]+1.414);if(i<pw-1)v=Math.min(v,ds[k-pw+1]+1.414);}ds[k]=v;}
   for(let y=ey-1;y>=by;y--)for(let i=ex-1;i>=bx;i--){const k=y*pw+i;if(!ds[k])continue;let v=ds[k];if(i<pw-1)v=Math.min(v,ds[k+1]+1);if(y<ph-1){v=Math.min(v,ds[k+pw]+1);if(i<pw-1)v=Math.min(v,ds[k+pw+1]+1.414);if(i)v=Math.min(v,ds[k+pw-1]+1.414);}ds[k]=v;}
   const hh=new Float32Array(n);for(let y=by;y<ey;y++)for(let v=bx;v<ex;v++){const i=y*pw+v;if(!ds[i])continue;const u=1-Math.min(1,ds[i]/B);hh[i]=B*Math.sqrt(1-u*u);}
   if(o.smooth){const e=Math.max(1,Math.round(q*.8)),al=opt.k==null?1:opt.k;
   for(let y=by;y<ey;y++)for(let i=bx;i<ex;i++){const k=y*pw+i;if(!a[k*4+3])continue;const L=hh[y*pw+Math.max(0,i-e)],Rr=hh[y*pw+Math.min(pw-1,i+e)],U=hh[Math.max(0,y-e)*pw+i],Dn=hh[Math.min(ph-1,y+e)*pw+i];let nx=(L-Rr)/(2*e),ny=(U-Dn)/(2*e),l=Math.hypot(nx,ny,1);nx/=l;ny/=l;const nz=1/l;let f=nx*lx+ny*ly+nz*lz;f=clamp(f,0,1);
    /* أربع درجات بحواف ناعمة: رسم، لا مجسّم */const g=f*4,b0=Math.floor(g),fr=ss(.34,.66,g-b0);f=(b0+fr)/4;const bk=.62+.38*clamp(-ny*.6+.6,0,1),rim=ds[k]<1.5*q&&nx*lx+ny*ly>.30?1:0;
    for(let c3=0;c3<3;c3++){let v=col[c3]*(amb[c3]*bk*1.25+st[c3]*f*1.05*al);if(rim)v=lerp(v,Math.min(1,st[c3]*.75+.30),.80*al);a[k*4+c3]=clamp(v,0,1)*255;}}t.setTransform(1,0,0,1,0,0);t.putImageData(im,0,0);}
   else{/* أوجه: ارتفاع كل رأس من شكل الجسم، ونور كل وجه من ميله */const f=fc,z=f.getContext("2d",wr);z.globalCompositeOperation="source-over";z.clearRect(0,0,pw,ph);const g=(opt.g||o.g||8)*q,nx0=Math.ceil((ex-bx)/g)+3,ny0=Math.ceil((ey-by)/(g*.86))+3,al=opt.k==null?1:opt.k,vx=[],hv=(X0,Y0)=>{const i=X0|0,y=Y0|0;return i<0||y<0||i>=pw||y>=ph?0:hh[y*pw+i];};let sdd=(parts.indexOf(parts.find(v=>v[0]===d))+1)*13;
    for(let b=0;b<ny0;b++)for(let a1=0;a1<nx0;a1++){const X0=bx+(a1-1+(b&1?.5:0)+(hs(a1+sdd,b)-.5)*.62)*g,Y0=by+(b-.8+(hs(a1,b+sdd+50)-.5)*.62)*g*.86;vx.push([X0,Y0,hv(X0,Y0)]);}
    z.lineWidth=1;z.lineJoin="round";const tri=(a1,b1,c1)=>{const e1=[b1[0]-a1[0],b1[1]-a1[1],b1[2]-a1[2]],e2=[c1[0]-a1[0],c1[1]-a1[1],c1[2]-a1[2]];let nx=e1[1]*e2[2]-e1[2]*e2[1],ny=e1[2]*e2[0]-e1[0]*e2[2],nz=e1[0]*e2[1]-e1[1]*e2[0],l=Math.hypot(nx,ny,nz)||1;if(nz<0)l=-l;nx/=l;ny/=l;nz/=l;{const mx=(a1[0]+b1[0]+c1[0])/3,my=(a1[1]+b1[1]+c1[1])/3,w=g*.9;let sx2=(hv(mx-w,my)-hv(mx+w,my))/(2*w),sy2=(hv(mx,my-w)-hv(mx,my+w))/(2*w),l2=Math.hypot(sx2,sy2,1);nx=lerp(nx,sx2/l2,.55);ny=lerp(ny,sy2/l2,.55);nz=lerp(nz,1/l2,.55);}const f1=clamp(nx*lx+ny*ly+nz*lz*.80,0,1),bk=.60+.40*clamp(-ny*.7+.55,0,1),rn=.93+.14*hs(a1[0]|0,c1[1]|0);z.fillStyle=z.strokeStyle=rgb([0,1,2].map(c3=>col[c3]*(amb[c3]*bk*1.2+st[c3]*Math.pow(f1,1.25)*1.45*al)*rn));z.beginPath();z.moveTo(a1[0],a1[1]);z.lineTo(b1[0],b1[1]);z.lineTo(c1[0],c1[1]);z.closePath();z.fill();z.stroke();};
    for(let b=0;b<ny0-1;b++)for(let a1=0;a1<nx0-1;a1++){const k=b*nx0+a1,A1=vx[k],B1=vx[k+1],C1=vx[k+nx0],D1=vx[k+nx0+1];if(b&1){tri(A1,B1,D1);tri(A1,D1,C1);}else{tri(A1,B1,C1);tri(B1,D1,C1);}}
    z.globalCompositeOperation="destination-in";z.drawImage(tmp,0,0);z.globalCompositeOperation="source-over";
    /* حافة النور من جهة النجم */for(let y=by;y<ey;y++)for(let i=bx;i<ex;i++){const k=y*pw+i;let v=0;if(ds[k]&&ds[k]<1.7*q){const e=Math.max(1,Math.round(q)),nx=hh[y*pw+Math.max(0,i-e)]-hh[y*pw+Math.min(pw-1,i+e)],ny=hh[Math.max(0,y-e)*pw+i]-hh[Math.min(ph-1,y+e)*pw+i],l=Math.hypot(nx,ny)||1;v=clamp(((nx*lx+ny*ly)/l-.35)*1.5,0,.85)*al*(ds[k]<1.1*q?1:.45);}a[k*4]=Math.min(1,st[0]*.75+.30)*255;a[k*4+1]=Math.min(1,st[1]*.75+.30)*255;a[k*4+2]=Math.min(1,st[2]*.75+.30)*255;a[k*4+3]=Math.min(a[k*4+3],v*255);}
    t.setTransform(1,0,0,1,0,0);t.clearRect(0,0,pw,ph);rc.getContext("2d",wr).putImageData(im,0,0);z.drawImage(rc,0,0);t.drawImage(f,0,0);}
   x.drawImage(tmp,0,0);if(opt.over){x.save();x.setTransform(q,0,0,q,ox*q,oy*q);opt.over(x);x.restore();}}
  /* ظلها */const sh=mk(PW,PH),y=sh.getContext("2d",wr);y.drawImage(out,0,0);y.globalCompositeOperation="source-in";y.fillStyle="#07041c";y.fillRect(0,0,PW,PH);return{cv:out,sh,w:w*(o.s||1),h:h*(o.s||1),ox:ox*(o.s||1),oy:oy*(o.s||1)};}
 function put(x,s,px,py,o={}){const k=o.k==null?1:o.k;if(k<=.01)return;const z=(o.z||1)*S,fl=o.fl?-1:1;x.save();x.translate(px,py);if(!o.ns){x.save();x.globalAlpha*=.42*Math.min(1,k)*AM;x.transform(z*fl,0,((px-cx)/HW*-.62),-.30*z*k,0,-1);x.drawImage(s.sh,-s.ox,-s.oy,s.w,s.h);x.restore();}x.globalAlpha*=o.a==null?1:o.a;x.scale(z*fl,z*k);if(o.r)x.rotate(o.r);x.drawImage(s.cv,-s.ox,-s.oy,s.w,s.h);x.restore();}
 const C={};const spr=(k,f)=>C[k]||(C[k]=f());
 const LX=p=>p<0?1:-1; /* النجم في الوسط: ما على اليمين يضيئه يساره */

 //@@PROPS@@

 /* ===== الأرض الأساس وخط الأفق (خط الشعار) ===== */
 function base(x,g){const r=x.createLinearGradient(0,HZ-2,0,HZ+80*S),near=add(sc(g.haze,.50),g.amb,.3);r.addColorStop(0,rgb(near));r.addColorStop(.5,rgb(sc(near,.5)));r.addColorStop(1,"#07041a");x.beginPath();x.moveTo(-2,Y(0));for(let i=0;i<=W+6;i+=6)x.lineTo(i,Y(i));x.lineTo(W+4,H+2);x.lineTo(-2,H+2);x.closePath();x.fillStyle=r;x.fill();}
 function line(x,k=1){const g=x.createLinearGradient(0,0,W,0),m=clamp(SX/W,.05,.95);g.addColorStop(0,"rgba(180,150,255,.34)");g.addColorStop(Math.max(.01,m-.30),"rgba(214,196,255,.72)");g.addColorStop(m,rgb(mix3(ST,[1,1,1],.62),.55+.45*Math.min(1,AM)));g.addColorStop(Math.min(.99,m+.30),"rgba(214,196,255,.72)");g.addColorStop(1,"rgba(180,150,255,.34)");const a0=x.globalAlpha;for(const [w,a] of [[9,.10],[4.5,.22],[1.8,1]]){x.globalAlpha=a0*a*k;x.strokeStyle=g;x.lineWidth=w;x.beginPath();for(let i=-4;i<=W+6;i+=6)i<0?x.moveTo(i,Y(i)):x.lineTo(i,Y(i));x.stroke();}x.globalAlpha=a0;}
 const MS={},mk1=e=>e==="dry"?"dry"+Math.round(clamp(D,55,64)):e,mesh1=e=>MS[mk1(e)]||(MS[mk1(e)]=mesh(e));
 function still(x,e){/* كل ما لا يتحرك في المشهد */base(x,G[e]);line(x);land(x,mesh1(e));if(STAT[e])STAT[e](x,1);}
 let B={k:"",cv:null},warm=null;const TOP=Math.max(0,Math.floor(HZ-215*S)),BH=Math.min(H,Math.ceil(HZ+92*S))-TOP;
 const ck=e=>e+"|"+ST.map(v=>Math.round(v*24)).join()+"|"+Math.round(AM*36)+(e==="dry"?"|"+Math.round(clamp(D,55,64)):"");
 function bake(e){const k=ck(e);if(B.k===k)return B;const cv=B.cv||mk(Math.ceil(W*Q),Math.ceil(BH*Q)),x=cv.getContext("2d",{willReadFrequently:true});x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cv.width,cv.height);x.setTransform(Q,0,0,Q,0,-TOP*Q);still(x,e);B={k,cv};return B;}

 const floor=()=>{if(TOP+BH<H){c.fillStyle="#07041a";c.fillRect(0,TOP+BH-1,W,H-TOP-BH+1);}},QM=Math.min(Q,1.35);let MO=null;
 function morph(){if(!MO){MO=mk(Math.ceil(W*QM),Math.ceil(BH*QM));}const x=MO.getContext("2d",{willReadFrequently:true});x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.clearRect(0,0,MO.width,MO.height);x.setTransform(QM,0,0,QM,0,-TOP*QM);return x;}

 /* قمر مرسوم: يبدأ ملتهبًا وقريبًا، ثم يبرد ويبتعد */
 function moon(k,d){if(k<=0)return;const n=clamp(Math.log10(Math.max(d,.6)/.6)/1.9,0,1),r=lerp(33,11,n)*Math.min(W,520)/390,x=W*.83,y=H*.155,hot=clamp(1-(d-.6)/1.1,0,1);c.save();c.globalAlpha*=k;const h=c.createRadialGradient(x,y,r*.6,x,y,r*2.3);h.addColorStop(0,css(mix3([.72,.66,1],[1,.42,.2],hot),.30));h.addColorStop(1,"rgba(120,90,255,0)");c.fillStyle=h;c.fillRect(x-r*3,y-r*3,r*6,r*6);c.beginPath();c.arc(x,y,r,0,7);c.fillStyle=css(mix3([.80,.77,.95],[.92,.40,.22],hot));c.fill();c.save();c.clip();c.fillStyle=css(mix3([.62,.58,.84],[.55,.13,.16],hot),.75);for(const [a,b,q] of [[-.35,-.25,.26],[.28,.10,.34],[-.12,.48,.2],[.42,-.48,.16],[-.62,.30,.15]]){c.beginPath();c.arc(x+a*r,y+b*r,q*r,0,7);c.fill();}c.fillStyle="rgba(24,12,72,.55)";c.beginPath();c.arc(x+r*.42,y-r*.22,r*1.12,0,7);c.rect(x+r*2,y-r*2,-r*4,r*4);c.fill("evenodd");c.restore();c.restore();}
 /* كواكب ترابيست-1 السبعة */
 function seven(k){if(k<=0)return;const C=["#c77a6a","#e0a37a","#8fb0e8","#7fc4d8","#9aa7e8","#b79be8","#cfc6ee"],R0=[5.4,7.2,5.2,6.2,6.8,7.1,5];c.save();c.globalAlpha*=k;for(let i=0;i<7;i++){const x=W*(.10+.80*i/6),y=HZ*.20-Math.sin(i/6*Math.PI)*HZ*.08,r=R0[i]*S;c.beginPath();c.arc(x,y,r,0,7);c.fillStyle="#150a3c";c.fill();c.save();c.clip();const dx=SX-x,dy=HZ*.6-y,l=Math.hypot(dx,dy);c.beginPath();c.arc(x+dx/l*r*.55,y+dy/l*r*.55,r,0,7);c.fillStyle=C[i];c.fill();c.restore();}c.restore();}
 return {Y,S,hit:HIT,draw(o){ST=o.col;AM=o.amt;SX=o.x;SY=o.y;T=o.t;D=o.d||0;c.clearRect(0,0,W,H);const a=o.from,b=o.to,k=o.k==null?1:o.k;c.save();
   moon(o.moon||0,D);seven(o.seven||0);
   if(o.ring){c.save();c.globalAlpha=o.ringA==null?.9:o.ringA;c.setLineDash([4,7]);c.lineCap="round";c.lineWidth=1.8;c.strokeStyle="#f0e6ff";c.beginPath();c.arc(o.x,o.y,o.ring,0,7);c.stroke();c.restore();}
   const fx=(e,g)=>{if(LIVE[e])LIVE[e](c,g,o);};
   if(k<1&&a&&a!==b){const g=io(k),A=G[a],Bb=G[b],mx={haze:mix3(A.haze,Bb.haze,g),amb:mix3(A.amb,Bb.amb,g)};/* الأرض وهي تتشكل: آلاف الأوجه كل لقطة، فتُرسم أصغر وفي ذاكرة المعالج، ثم صورة واحدة إلى الشاشة */const x=morph();base(x,mx);line(x);land(x,mesh1(a),mesh1(b),g);if(STAT[a]!==STAT[b]){if(STAT[a])STAT[a](x,1-ss(0,.5,k));if(STAT[b])STAT[b](x,ss(.42,1,k));}else if(STAT[b])STAT[b](x,1);c.drawImage(MO,0,TOP,W,BH);floor();fx(a,1-ss(0,.5,k));fx(b,ss(.45,1,k));}
   else{/* المشهد الساكن يُرسم مرة في صورة (في ذاكرة المعالج)، ولا يُعاد إلا إذا تغير نوره */const z=bake(b);c.drawImage(z.cv,0,TOP,W,BH);floor();fx(b,1);}
   if(o.rock!=null)comet(o.rock);
   if(o.veil){/* تعتيم بالضرب حتى لا يخضرّ لون الحمم، ثم أرض داكنة للكلام */const hv=82*Math.max(1,S),g=c.createLinearGradient(0,HZ,0,HZ+hv),q=c.createLinearGradient(0,HZ,0,HZ+hv);g.addColorStop(0,"#fff");g.addColorStop(.14,"#ece6f6");g.addColorStop(.52,"#4a4066");g.addColorStop(1,"#0a0720");q.addColorStop(0,"rgba(7,4,26,0)");q.addColorStop(.4,"rgba(7,4,26,.10)");q.addColorStop(1,"#07041a");c.save();c.beginPath();c.moveTo(-2,Y(0));for(let i=0;i<=W+6;i+=6)c.lineTo(i,Y(i));c.lineTo(W+4,H+2);c.lineTo(-2,H+2);c.clip();c.globalCompositeOperation="multiply";c.fillStyle=g;c.fillRect(0,HZ,W,hv+1);c.globalCompositeOperation="source-over";c.fillStyle=q;c.fillRect(0,HZ,W,H-HZ);c.restore();}
   if(o.peek>.01&&LENS.peek)LENS.peek(o.peek);
   c.restore();},/* يجهّز رسوم مشهد قادم شيئًا فشيئًا */warm(e){const L=WARM[e]||[];if(!MS[mk1(e)]&&G[e])return void mesh1(e),true;for(const f of L){const n=Object.keys(C).length;f();if(Object.keys(C).length>n)return true;}return false;}};
}
