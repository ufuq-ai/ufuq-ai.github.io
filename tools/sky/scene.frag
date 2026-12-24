#version 300 es
precision highp float;precision highp int;precision highp sampler2D;
out vec4 O;
uniform vec2 uR;uniform float uT;
uniform vec3 uCam,uTgt;uniform float uFov;
uniform int uHead,uEye,uSuit,uAcc,uPath;
uniform vec3 uC1,uC2,uC3;
uniform float uStage,uFace,uJump,uWalk,uWalkA,uBlink,uWave,uSq,uShow,uHappy;
uniform vec2 uLook;
uniform float uTh,uDawn,uSkyY,uEvo,uOpen,uMode,uOrb,uCut,uGnd;
uniform sampler2D uHst;uniform float uUse;uniform vec2 uJit;uniform vec3 uMn,uH1,uH2;
uniform sampler2D uLet;uniform float uSit,uFire;
#define PI 3.14159265
#define sat(x) clamp(x,0.,1.)
const float RP=7.;
mat2 rt(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float h1(float n){return fract(sin(n*127.1)*43758.5453);}
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
 return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){return n3(p)*.5+n3(p*2.03+7.)*.27+n3(p*4.1+3.)*.15+n3(p*8.2)*.08;}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 pa=p-a,ba=b-a;return length(pa-ba*sat(dot(pa,ba)/dot(ba,ba)))-r;}
float cap2(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=sat(dot(pa,ba)/dot(ba,ba));return length(pa-ba*h)-mix(r1,r2,h);}
float ell(vec3 p,vec3 r){float k=length(p/r);return k*(k-1.)/max(length(p/(r*r)),1e-4);}
float box(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float tor(vec3 p,float R,float r){return length(vec2(length(p.xz)-R,p.y))-r;}
float cyl(vec3 p,float r,float h,float k){vec2 d=vec2(length(p.xz)-r,abs(p.y)-h)+k;return min(max(d.x,d.y),0.)+length(max(d,0.))-k;}
float cone(vec3 p,float r1,float r2,float h){ /* y 0..h */ vec2 q=vec2(length(p.xz),p.y-h*.5);h*=.5;vec2 k1=vec2(r2,h),k2=vec2(r2-r1,2.*h);
 vec2 ca=vec2(q.x-min(q.x,(q.y<0.)?r1:r2),abs(q.y)-h),cb=q-k1+k2*sat(dot(k1-q,k2)/dot(k2,k2));float s=(cb.x<0.&&ca.y<0.)?-1.:1.;return s*sqrt(min(dot(ca,ca),dot(cb,cb)));}
float star5(vec2 p,float r,float rf){const vec2 k1=vec2(.809016994,-.587785252),k2=vec2(-.809016994,-.587785252);p.x=abs(p.x);p-=2.*max(dot(k1,p),0.)*k1;p-=2.*max(dot(k2,p),0.)*k2;p.x=abs(p.x);p.y-=r;
 vec2 ba=rf*vec2(-k1.y,k1.x)-vec2(0,1);float h=clamp(dot(p,ba)/dot(ba,ba),0.,r);return length(p-ba*h)*sign(p.y*ba.x-p.x*ba.y);}
float gD,gM,gPx=.004;
float fil(float k){k*=gPx;return exp(-k*k*.4);}
void U(float d,float m){if(d<gD){gD=d;gM=m;}}
/* ---------- الشخصية ---------- */
const vec3 HC=vec3(0,1.62,0);
float gS;
vec3 toCh(vec3 p){p.y-=uJump;p.xz=rt(uFace)*p.xz;float s=gS;p/=s;p.y/=uSq;p.xz*=sqrt(uSq);return p;}
vec3 toHd(vec3 p){p-=HC+vec3(0,.018*sin(uT*1.7)+.03*uWalkA*abs(sin(uWalk)),0);p.xz=rt(uLook.x)*p.xz;p.yz=rt(uLook.y)*p.yz;p.xy=rt(.05*sin(uT*.9)+.07*uWalkA*sin(uWalk))*p.xy;return p;}
float headD(vec3 q){
 if(uHead==0){float d2=star5(q.xy-vec2(0,.02),.66,.52);float z=abs(q.z)-.26*sqrt(sat(-d2/.36));float st=.72*(length(max(vec2(d2,z),0.))+min(max(d2,z),0.)-.13);return smin(st,ell(q-vec3(0,-.03,.05),vec3(.45,.42,.40)),.16);}
 if(uHead==1){float d=length(q)-.58;d=smax(d,-(length(q-vec3(.42,.36,.33))-.16),.06);d=smax(d,-(length(q-vec3(-.5,.3,.2))-.12),.05);d=smax(d,-(length(q-vec3(-.2,.56,.2))-.1),.05);d=smax(d,-(length(q-vec3(.47,-.3,.28))-.1),.05);d=smax(d,-(length(q-vec3(.1,.3,-.6))-.22),.07);return d;}
 if(uHead==2)return length(q*vec3(1,1.04,1))-.55;
 if(uHead==4)return length(q)-.55-.018*sin(q.x*9.+1.)*sin(q.y*11.)*sin(q.z*10.);
 return length(q)-.56;}
void charMap(vec3 P){
 vec3 p=toCh(P);
 float bob=.03*uWalkA*abs(sin(uWalk)),br=.008*sin(uT*1.7);
 vec3 b=p-vec3(0,bob,0);
 vec3 q=toHd(p);
 U(headD(q),1.);
 if(uHead==2){vec3 r=q+vec3(0,.13,0);r.xy=rt(-.32)*r.xy;r.yz=rt(.20)*r.yz;float l=length(r.xz);U(max(abs(l-.92)-.16,abs(r.y)-.012)-.006,20.);}
 if(uHead==3){vec3 r=q+vec3(0,.17,0);r.xy=rt(-.28)*r.xy;r.yz=rt(.16)*r.yz;float l=length(r.xz);U(max(abs(l-.86)-.2,abs(r.y)-.008)*.8,21.);}
 if(uHead==4){vec3 a=normalize(vec3(.35,.86,-.42));float al=dot(q,a);vec3 rd=q-a*al;rd+=.07*vec3(sin(al*6.-uT*5.),0,cos(al*5.-uT*4.))*sat(al);float ang=atan(rd.x,rd.z);float w=mix(.53,.0,sat(al/1.35));
  U((length(rd)-w-.05*sin(ang*7.+al*3.)*sat(al*2.)*sat(1.4-al))*.55+max(-al-.05,0.),22.);}
 /* أطراف */
 float sw=sin(uWalk)*uWalkA;bool robe=(uSuit==1||uSuit==2);
 float body;
 vec3 ax=vec3(abs(b.x),b.yz);float sd=sign(b.x);
 if(robe){
  float fl=.015*sin(atan(b.x,b.z)*8.+uT*1.5)*sat(1.-b.y);
  float w=.05*uWalkA*sin(uWalk);
  vec3 c=b;c.z+=w*sat(.8-c.y);
  if(uSuit==1){
   body=cone(c-vec3(0,.12,0),.36+fl*.6,.2,.92)-.05;U(body*.9,2.);
   float o=cone(c-vec3(0,.17,-.04),.52+fl,.25,.9)-.045;float cut=c.z*1.-abs(c.x)*1.35+.10;/* فتحة أمامية */
   float sh=max(o,-(cone(c-vec3(0,.1,-.04),.47+fl,.2,.95)-.04));U(smax(sh,cut-.02,.03)*.85,31.);
   float rv=b.x>0.?uWave:0.;vec3 e1=mix(vec3(.42,.78,.03),vec3(.5,.86,.1),rv),e2=mix(vec3(.52,.55,.1),vec3(.74+.05*sin(uT*9.),1.10,.17),rv);U(smin(cap(ax,vec3(.24,1.02,0),e1,.12),cap2(ax,e1,e2,.13,.145),.06),31.);
  }else{
   float o=cone(c-vec3(0,.1,0),.55+fl*2.4,.2,.95)-.05;U(o*.8,32.);
   U(tor((b-vec3(0,1.06,-.06))*vec3(1,1.1,1),.27,.1),32.);
   float rv=b.x>0.?uWave:0.;U(cap2(ax,vec3(.24,1.,0),mix(vec3(.5,.62,.12),vec3(.72+.05*sin(uT*9.),1.08,.16),rv),.11,.16),32.);
  }
  vec3 f=ax-mix(vec3(.15,.08,.12+.1*sw*sd),vec3(.20,.42,.52),uSit);U(ell(f,vec3(.13,.09,.2)),5.);
  float rv=b.x>0.?uWave:0.;vec3 hd=mix(vec3(.54,.5,.14),vec3(.80+.05*sin(uT*9.),1.22,.18),rv);U(length(ax-hd)-.11,6.);
 }else{
  float fat=uSuit==0?.03:uSuit==3?.045:uSuit==5?.02:0.;
  body=cap2(b*vec3(1,1,1.12),vec3(0,.52,0),vec3(0,.86,0),.3+fat+br,.25+fat+br);
  body=smin(body,cap(ax,vec3(.0,.98,0),vec3(.24,.96,0),.1+fat),.12);
  U(body,2.);
  for(int i=0;i<2;i++){float s=i==0?1.:-1.;float g=sw*s;
   vec3 hip=vec3(.15*s,.46,0),ft=hip+mix(vec3(.02*s,-.33+.07*max(g,0.),.27*g),vec3(.13*s,.02,.40),uSit);
   vec3 kn=mix(hip,ft,.5)+vec3(0,.07*uSit,.05*max(g,0.));
   U(smin(cap(b,hip,kn,.125+fat*.5),cap(b,kn,ft,.12+fat*.5),.05),uSuit==3||uSuit==4?5.:2.);
   vec3 f=b-ft-vec3(0,-.05,.05);U(max(ell(f,vec3(.15,.12,.21)),-f.y-.07),33.);
   U(tor(b-ft-vec3(0,.05,0),.125+fat*.4,.028),3.);
   float ga=-g;vec3 sh=vec3(.3*s,.95,0),ha=sh+vec3(.2*s,-.38,.06+.26*ga);
   float wv=s>0.?uWave:0.;ha=mix(ha,sh+vec3(.06*s,-.33,.27),uSit);ha=mix(ha,sh+vec3(.36,.36+.05*sin(uT*9.),.05),wv);if(s>0.&&wv>.0)ha.x+=.07*sin(uT*9.)*wv;
   vec3 el=mix(sh,ha,.5)+vec3(.05*s,-.02,0);
   U(smin(cap2(b,sh,el,.115+fat*.6,.1+fat*.6),cap2(b,el,ha,.1+fat*.6,.1+fat*.6),.05),2.);
   U(length(b-ha-normalize(ha-el)*.07)-.118,6.);
   U(length(b-ha)-.128-fat*.4+.0,3.);
   if(uSuit==5){U(max(length(b-sh-vec3(.03*s,.06,0))-.2,-(b.y-sh.y+.02)),4.);}
  }
  U(tor(b-vec3(0,1.055,0),.215+fat,.05),uSuit==3?2.:4.);
  if(uSuit==0){U(box(b-vec3(0,.76,.3),vec3(.13,.09,.05),.03),34.);U(box(b-vec3(0,.8,-.36),vec3(.22,.27,.13),.08),3.);}
  if(uSuit==3){U(tor((b-vec3(0,1.03,-.16))*vec3(1,1.2,1),.2,.1),2.);U(box(b-vec3(0,.56,.29),vec3(.17,.09,.05),.05),3.);}
  if(uSuit==4){float o=cone(b-vec3(0,.3,0),.44,.31,.72)-.02;float in_=cone(b-vec3(0,.28,0),.4,.27,.78)-.02;float cut=b.z-abs(b.x)*2.4;U(smax(smax(o,-in_,.02),cut-.12,.02)*.85,35.);U(cap(ax,vec3(.3,.95,0),vec3(.42,.78,.02),.135),35.);}
  if(uSuit==5){U(box(b-vec3(0,.86,.2),vec3(.2,.14,.11),.07),4.);U(length(b-vec3(0,.86,.31))-.065,9.);}
 }
 /* اللمسة */
 if(uAcc==1){vec3 r=q;float sh=ell(r-vec3(0,.03,-.03),vec3(.655,.665,.665));float dr=cone(r-vec3(0,-.78,-.12),.62+.03*sin(atan(r.x,r.z)*9.),.6,.8)-.02;float o=smin(sh,max(dr,-r.y-.78),.12);
  float in_=min(ell(r-vec3(0,.0,-.02),vec3(.615,.625,.625)),cone(r-vec3(0,-.95,-.12),.585,.57,1.)-.01);
  float face=max(abs(r.x)-.47+.1*sat(-r.y-.1),max(-r.z+.02,r.y-.36));U(smax(max(o,-in_),-face,.03)*.75,7.);
  vec3 g=r-vec3(0,.36,-.03);g.yz=rt(-.1)*g.yz;U(min(tor(g,.565,.042),tor(g-vec3(0,.075,0),.535,.042)),8.);}
 if(uAcc==2){vec3 r=q-vec3(0,.02,0);U(max(length(vec2(length(r.xy)-.68,r.z))-.045,-r.y-.02),4.);vec3 c=vec3(abs(r.x)-.63,r.y+.02,r.z);U(cyl(c.yxz,.2,.09,.05),3.);U(cyl((c-vec3(.07,0,0)).yxz,.12,.05,.03),9.);}
 if(uAcc==3){vec3 r=vec3(abs(q.x)-.21,q.y-.015,q.z-(uHead==0?.44:.56));float a=tor(r.xzy,.175,.025);U(a,8.);U(cap(vec3(abs(q.x),q.yz),vec3(0,.03,uHead==0?.46:.585),vec3(.05,.03,uHead==0?.46:.58),.022),8.);U(cap(vec3(abs(q.x),q.yz),vec3(.38,.05,uHead==0?.42:.52),vec3(.6,.06,.02),.02),8.);}
 if(uAcc==6){vec3 r=q-vec3(0,.42,-.02);r.yz=rt(.12)*r.yz;float br_=ell(r-vec3(0,.28*r.x*r.x,0),vec3(.98,.05,.72));float cr=smin(ell(r-vec3(0,.2,0),vec3(.42,.36,.46)),1e3,.1);cr=smax(cr,-(ell(r-vec3(0,.62,0),vec3(.12,.16,.4))),.08);U(min(br_*.7,cr)*.8,36.);U(tor(r-vec3(0,.07,0),.43,.035),4.);}
 if(uAcc==7){vec3 r=q-vec3(.36,.56,.20);r.xy=rt(.5)*r.xy;vec3 a=vec3(abs(r.x),r.yz);a-=vec3(.18,.02,0);a.xy=rt(-.25)*a.xy;U(max(ell(a,vec3(.19,.135,.085)),-ell(a-vec3(.03,0,.07),vec3(.11,.07,.05)))*.8,37.);U(ell(r,vec3(.08,.09,.09)),3.);}
 /* مرحلة 5: قمر مرافق */
 if(uStage>3.5){float a=uT*.7;vec3 m=vec3(1.15*cos(a),1.95+.12*sin(a*2.),1.15*sin(a));U(length(p-m)-.13*sat((uStage-3.5)*2.),38.);}
}
vec3 gL,gL0;float gK,gK0;
#ifdef WORLDP
/* ---------- الكوكب ---------- */
void place(int k,vec3 p){ /* p.y=0 سطح الأرض */
 if(k==0){vec3 q=p;vec3 a=q-vec3(0,.42,0);a.xz=rt(.12)*a.xz;U(box(a,vec3(1.2,.36,.85),.06),50.);a=q-vec3(.06,1.14,0);a.xz=rt(-.22)*a.xz;U(box(a,vec3(1.02,.32,.75),.06),51.);a=q-vec3(-.05,1.78,0);a.xz=rt(.3)*a.xz;U(box(a,vec3(.9,.28,.68),.06),52.);
  a=q-vec3(0,2.3,.1);a.yz=rt(.35)*a.yz;a.x=abs(a.x);a.xy=rt(-.28)*a.xy;U(box(a-vec3(.42,.0,0),vec3(.44,.035,.5),.03),53.);
  vec3 d=q-vec3(0,.36,.88);U(max(box(d,vec3(.24,.36,.05),.02),0.-.0),54.);}
 else if(k==1){vec3 q=p-vec3(0,1.35,0);float b=box(q,vec3(.82,1.35,.6),.1);b=smax(b,-box(q-vec3(0,.35,.78),vec3(.68,.62,.45),.06),.04);U(b,55.);U(box(q-vec3(0,.38,.36),vec3(.62,.5,.04),.02),56.);U(box(q-vec3(0,1.14,.58),vec3(.72,.17,.06),.04),57.);
  vec3 t=q-vec3(0,-.42,.68);t.yz=rt(-.25)*t.yz;U(box(t,vec3(.76,.07,.26),.04),58.);U(cap(q,vec3(-.32,-.38,.72),vec3(-.32+.06*sin(uT*2.),-.12,.74),.03),4.);U(length(q-vec3(-.32+.06*sin(uT*2.),-.08,.74))-.1,59.);U(length(q-vec3(.2,-.33,.76))-.075,9.);U(length(q-vec3(.42,-.31,.72))-.075,59.);}
 else if(k==2){vec3 q=p;float c=cone(q-vec3(0,.12,0),1.05,.3,1.75)-.1;float n=cyl(q-vec3(0,2.25,0),.33,.45,.04);float o=smin(c,n,.18);U(max(o,-(q.y-2.6)*-1.-10.),60.);U(tor(q-vec3(0,2.68,0),.36,.07),60.);U(cyl(q-vec3(0,.02,0),1.25,.09,.04),4.);}
 else if(k==3){vec3 q=p;U(cyl(q-vec3(0,.55,0),1.05,.55,.05),61.);vec3 d=q-vec3(0,1.1,0);float dm=max(abs(length(d)-1.02)-.04,-d.y);float an=.5+.12*sin(uT*.3);d.yz=rt(-an)*d.yz;dm=smax(dm,-max(abs(d.x)-.24,-d.y),.03);U(dm,62.);U(cap2(d,vec3(0,.3,0),vec3(0,1.38,0),.2,.24),4.);U(length(d-vec3(0,1.5,0))-.17,9.);U(tor(q-vec3(0,1.1,0),1.06,.06),4.);U(box(q-vec3(0,.36,1.02),vec3(.22,.36,.06),.02),54.);}
 else if(k==4){vec3 q=p;float r=length((q-vec3(0,.5,-.35))*vec3(.85,1,.95))-1.4-.18*n3(q*2.3)-.1*n3(q*5.);vec3 d=q-vec3(0,1.02,1.0);U(smax(r,-(length(d.xy)-.8),.1)*.7,63.);U(cyl(d.xzy,.86,.16,.05),64.);U(length(vec2(length(d.xy)-.84,d.z-.15))-.07,4.);float a=atan(d.y,d.x)+uT*.12;vec3 e=d;e.xy=rt(uT*.12)*e.xy;float w=length(vec2(length(e.xy)-.3,e.z-.3))-.04;vec2 s=e.xy;for(int i=0;i<3;i++){s=rt(PI/3.)*s;w=min(w,length(vec3(max(abs(s.x)-.42,0.),s.y,e.z-.3))-.035);}U(w,4.);}
 else if(k==5){vec3 q=p-vec3(0,.25,0);float b=cap2(q,vec3(0,.7,0),vec3(0,2.,0),.42,.36);b=smin(b,cap2(q,vec3(0,2.,0),vec3(0,2.75,0),.37,.04),.1);U(b,65.);float an=mod(atan(q.x,q.z)+PI/3.,PI*2./3.)-PI/3.;float l=length(q.xz);vec3 f=vec3(l*sin(an),q.y,l*cos(an));U(box(f-vec3(0,.42-.35*(f.z-.4),.6),vec3(.035,.34,.24),.03)*.8,66.);U(tor(vec3(q.x,q.y-1.75,q.z-.36).xzy,.15,.035),4.);U(length(q-vec3(0,1.75,.3))-.13,9.);}
 else if(k==6){vec3 q=p;float t=1e3;for(int i=0;i<2;i++){float s=i==0?1.:-1.;vec3 o=q-vec3(.5*s,0,-.1*s);float H=i==0?2.1:1.55;o.x-=.12*s*o.y*o.y*.3;U(max(cap(o,vec3(0),vec3(0,H,0),.09+.012*sin(o.y*26.)),0.-9.)*.8,67.);o.y-=H;if(length(o)<1.5){float a=atan(o.z,o.x);float se=PI*2./7.;a=mod(a+uT*.0+se*.5,se)-se*.5;float l=length(o.xz);vec3 lf=vec3(l*cos(a),o.y,l*sin(a));lf.y-=.35*lf.x-.62*lf.x*lf.x+.02*sin(uT*1.6+float(i));U(ell(lf-vec3(.5,0,0),vec3(.55,.035,.13))*.55,68.);}else U(length(o)-1.3,68.);}}
 else {vec3 q=p;U(cone(q,.5,.12,1.2)-.03,61.);vec3 d=q-vec3(0,1.75,0);d.xy=rt(.5+.15*sin(uT*.25))*d.xy;d.yz=rt(-.55)*d.yz;float s=length(d-vec3(0,1.15,0))-1.2;s=max(abs(s)-.03,d.y-.52);U(s,62.);U(cap(d,vec3(0,0,0),vec3(0,.95,0),.025),4.);U(length(d-vec3(0,1.,0))-.08,9.);}
}
float ground(vec3 p){vec3 c=p+vec3(0,RP,0);float r=length(c);if(r>RP+.6)return r-RP-.3;vec3 u=c/r;u.xy=rt(-uTh)*u.xy;float cr=0.;vec3 g=u*7.;vec3 id=floor(g);vec3 f=fract(g)-.5;float h=h3(id);if(h>.55){float rr=.18+.2*h3(id+5.);float d=length(f)/rr;cr=(smoothstep(1.,.6,d)*-.09+exp(-pow((d-1.)*6.,2.))*.035);}return r-RP-.12*(n3(u*8.)-.5)-.022*n3(u*34.)-cr;}
void worldMap(vec3 p){
 U(ground(p)*.85,10.);
 vec3 c=p+vec3(0,RP,0);float a=atan(c.x,c.y)-uTh;/* زاوية على الكوكب */
 float sc=PI/4.;float k=floor(a/sc+.5);float la=a-k*sc;float r=length(c.xy);vec3 l=vec3(sin(la)*r,cos(la)*r-RP,c.z+3.3);l.y+=.78;const float BS=1.75;l/=BS;
 float ki=mod(k,8.);gK=ki;gL=l;float bd=length(l-vec3(0,1.3,0))-2.25;
 U(max((sc*.5-abs(la))*r,0.)+.12,10.5);
 if(bd>.25)U(bd*BS,10.5);else{float gd=gD,gm=gM;gD=1e3;int id=int(ki+.5);id=id==0?0:id==1?6:id==2?1:id==3?2:id==4?5:id==5?3:id==6?7:4;place(id,l);gD*=BS;if(gd<gD){gD=gd;gM=gm;}}
}
#endif
float map(vec3 p){gD=1e3;gM=0.;
#ifdef WORLDP
 worldMap(p);
#else
 charMap(p);gD*=gS*min(uSq,1.);
#endif
 return gD;}
vec3 nrm(vec3 p,float e){vec3 n=vec3(0);for(int i=min(int(uT*0.),0);i<4;i++){vec3 k=.5773*(2.*vec3((((i+3)>>1)&1),((i>>1)&1),(i&1))-1.);n+=k*map(p+k*e);}return normalize(n);}
float shd(vec3 o,vec3 d){float t=.06,r=1.;
#ifdef CHARP
 for(int i=0;i<16;i++){float h=map(o+d*t);r=min(r,6.5*h/t);t+=clamp(h*.85,.035,.4);if(r<.01||t>2.4)break;}
#else
 for(int i=0;i<18;i++){float h=map(o+d*t);r=min(r,9.*h/t);t+=clamp(h,.05,.45);if(r<.01||t>5.)break;}
#endif
 return smoothstep(0.,1.,sat(r));}
float occ(vec3 p,vec3 n){float a=0.,s=1.;for(int i=1;i<4;i++){float h=.09*float(i);a+=(h-map(p+n*h))*s;s*=.7;}return sat(1.-2.2*a);}
/* ---------- العيون ---------- */
float eyeS(vec2 e,float w,float h){return length(e/vec2(w,h))-1.;}
vec3 face(vec3 q,vec3 col,out float em){em=0.;if(q.z<.02)return col;
 bool dk=(uHead==3||uHead==5);vec2 g=vec2(uLook.x*.05,-uLook.y*.05);float bl=mix(1.,.06,uBlink);
 vec2 p=q.xy-g-vec2(0,uHead==3?.07:uHead==2?.06:0.);float sx=sign(p.x);vec2 e=vec2(abs(p.x)-.205,p.y-.0);
 vec3 ink=dk?vec3(1.,.97,.93):vec3(.045,.02,.10);float m=0.,hi=0.;int E=uEye;if(uHappy>.5)E=3;float aa=max(.0035,gPx*.75);
 if(E==0||E==1||E==2){vec2 s=vec2(.092,.135*bl);float d=(length(e/s)-1.)*.09;if(E==1)d=max(d,(e.y-.045)*.9-e.x*.45*-1.-.02);if(E==2)d=max(d,e.y-.015);m=smoothstep(aa,-aa,d);
   if(!dk){hi=smoothstep(.028+aa,.028-aa,length(vec2(p.x*1.-sx*.205-.032,e.y-.05)*vec2(1,1.)))*step(.5,1.-uBlink);hi+=.8*smoothstep(.014+aa,.014-aa,length(vec2(p.x-sx*.205+.03,e.y+.055)));if(E!=0)hi*=step(e.y,E==2?.01:.06);}
   if(E==2)m=max(m,smoothstep(aa,-aa,max(abs(e.y-.015)-.014,abs(e.x)-.105)));}
 if(E==3){float r=length(e+vec2(0,.05));m=smoothstep(aa,-aa,max(abs(r-.1)-.024,-(e.y+.035)));}
 if(E==4){vec2 a=abs(e/vec2(1.,max(bl,.12)));float d=pow(a.x,.62)+pow(a.y,.62)-pow(.15,.62);m=smoothstep(aa*2.5,-aa*2.5,d);}
 if(E==5){m=smoothstep(aa,-aa,(length(e/vec2(.055,.075*bl))-1.)*.06);vec2 w=vec2(abs(p.x)-.055,p.y+.13);m=max(m,smoothstep(aa,-aa,max(abs(length(w)-.055)-.016,w.y)));}
 if(E!=5){vec2 w=vec2(p.x,p.y+.16);float r=length(w*vec2(1.,1.15));float md=E==2?max(abs(w.y+.02)-.012,abs(w.x)-.045):max(abs(r-.075)-.0135,w.y+.03);if(uHappy>.5)md=max(r-.085,w.y+.012);m=max(m,smoothstep(aa,-aa,md));}
 /* خدود */
 float ch=exp(-dot((e-vec2(.13,-.13))*vec2(1,1.5),(e-vec2(.13,-.13))*vec2(1,1.5))*130.);col=mix(col,dk?col+vec3(.35,.05,.25)*.4:vec3(1.,.36,.46)*max(max(col.r,col.g),col.b),ch*.5);
 col=mix(col,ink,m);col=mix(col,vec3(1.),sat(hi));em=dk?m*1.6:-m;return col;}
/* ---------- السماء ---------- */
vec3 rt3(vec3 n){n.xy=rt(-.38)*n.xy;return n;}
vec3 sky(vec3 d,vec2 uv){
 float y=d.y+uSkyY;vec3 c=mix(vec3(.030,.018,.085),vec3(.008,.006,.028),sat(y*1.2+.2));
 float hz=exp(-abs(y)*5.5);float sx=exp(-d.x*d.x*3.);
 c+=uDawn*(hz*mix(vec3(.16,.05,.36),uH1,sx*.8)*.34+exp(-abs(y)*17.)*uH2*sx*.5);
 vec3 nq=d*2.6+vec3(3.,1.,uTh*.15);float nb=n3(nq)*.56+n3(nq*2.03+7.)*.30+.07;c+=pow(sat(nb-.42)*2.,2.)*mix(vec3(.24,.08,.52),vec3(.08,.18,.5),n3(d*1.7))*.55*sat(y*2.+.5);
 if(uv.x>50.)return c;vec3 r=d;r.xy=rt(-uTh*.25)*r.xy;
 for(int i=0;i<3;i++){float s=i==0?30.:i==1?62.:120.;vec2 g=vec2(atan(r.x,-r.z),r.y)*s;vec2 id=floor(g);float h=h2(id+float(i)*31.);if(h>(i==2?.87:.84)){vec2 o=(fract(g)-.5-(vec2(h2(id+3.),h2(id+9.))-.5)*.6)/s;float tw=.65+.35*sin(uT*(1.+3.*h2(id))+h*90.);float b=pow((h-.84)*6.25,1.6);float q=max(gPx,.00055)*(i==0?1.5:1.05);float k=exp(-dot(o,o)/(q*q));
  vec3 tc=mix(vec3(.70,.80,1.),vec3(1.,.84,.64),h2(id+5.));c+=tc*k*b*tw*(i==0?4.2:i==1?2.0:1.0);
  if(i==0&&h2(id+77.)>.62&&b>.3){vec2 a=abs(o)/.0052,ce=abs(fract(g)-.5);c+=smoothstep(.5,.28,max(ce.x,ce.y))*tc*b*tw*(exp(-a.x*1.2-a.y*a.y*900.*.02)+exp(-a.y*1.2-a.x*a.x*900.*.02))*.55+tc*b*tw*.10*exp(-dot(a,a)*.35);}}}
 if(uMn.y>.001){/* قمر الليلة: طوره الحقيقي، وبحاره في أماكنها */
  vec3 M=normalize(vec3(-.125,.372,-1.)),X=normalize(cross(M,vec3(0,1,0))),Y=cross(X,M);vec2 g=vec2(dot(d,X),dot(d,Y))/uMn.z;float l=length(g),ph=uMn.x*2.*PI,il=.5-.5*cos(ph);
  if(d.z<0.){c=mix(c,vec3(.02,.018,.05),smoothstep(1.+gPx/uMn.z,1.-gPx/uMn.z,l)*uMn.y);
  c+=vec3(.72,.70,1.)*(exp(-max(l-1.,0.)*2.2)*.16+exp(-max(l-1.,0.)*.55)*.035)*il*uMn.y*step(1.,l);
  if(l<1.+gPx/uMn.z*2.){vec3 n=vec3(g,sqrt(max(1.-l*l,0.)));float ed=smoothstep(1.+gPx/uMn.z,1.-gPx/uMn.z,l);vec2 q=rt(-.38)*g;
   float lit=smoothstep(-.03,.16,dot(rt3(n),vec3(sin(ph),0.,-cos(ph))));float w=.05*(n3(vec3(q*9.,2.))-.5);
   float mr=0.;vec4 S[10];S[0]=vec4(-.30,.50,.33,1.);S[1]=vec4(.28,.44,.20,1.);S[2]=vec4(.45,.14,.24,1.);S[3]=vec4(.80,.29,.105,1.);S[4]=vec4(.70,-.09,.16,.9);S[5]=vec4(.50,-.27,.10,.9);S[6]=vec4(-.20,-.34,.21,.75);S[7]=vec4(-.56,-.40,.125,.95);S[8]=vec4(-.64,.12,.33,.75);S[9]=vec4(-.05,.20,.13,.5);
   for(int i=0;i<10;i++)mr=max(mr,S[i].w*smoothstep(1.12,.80,(length(q-S[i].xy)+w)/S[i].z));
   float al=mix(.98,.46,mr)*(.86+.28*n3(vec3(q*17.,5.)))-.10*n3(vec3(q*6.,8.));vec2 ty=q-vec2(-.13,-.70);float tr=length(ty);float ra=pow(.5+.5*sin(atan(ty.y,ty.x)*9.+2.*sin(atan(ty.y,ty.x)*4.)),4.);al+=.30*exp(-tr*tr*260.)+.20*ra*exp(-tr*2.6);al+=.22*exp(-dot(q-vec2(-.33,.17),q-vec2(-.33,.17))*190.);
   c+=vec3(1.,.965,.90)*al*(lit*1.22*(.62+.38*n.z)+.018)*ed*uMn.y;}}}
 return c;}
/* ---------- المدارات والأجنحة ---------- */
vec3 orbit(vec3 o,vec3 d,float th,vec3 c,float R,vec2 tilt,float ph,vec3 col){
 vec3 q=o-c;q.xy=rt(tilt.x)*q.xy;q.yz=rt(tilt.y)*q.yz;vec3 e=d;e.xy=rt(tilt.x)*e.xy;e.yz=rt(tilt.y)*e.yz;float t=-q.y/e.y;if(t<0.||t>th)return vec3(0);vec3 p=q+e*t;float r=length(p.xz);float a=fract((atan(p.z,p.x)-ph)/(2.*PI));
 float ln=exp(-pow((r-R)*42.,2.)*max(abs(e.y),.12)*1.);float tail=pow(1.-a,4.);vec3 k=col*ln*(.10+1.5*tail);
 vec3 hp=vec3(cos(ph)*R,0.,sin(ph)*R);float tc=max(dot(hp-q,e),0.);if(tc<th+.3){float dd=length(q+e*tc-hp);k+=(col+.5)*(.0011/(dd*dd+.0006))*smoothstep(.45,.0,dd);}return k;}
float seg(vec2 p,vec2 a,vec2 b){vec2 pa=p-a,ba=b-a;return length(pa-ba*sat(dot(pa,ba)/dot(ba,ba)));}
vec3 wings(vec2 p,float k){p.x=abs(p.x);float fl=.06*sin(uT*1.6);p.xy=rt(-fl*p.x)*p.xy;vec2 v[7];v[0]=vec2(.14,.02);v[1]=vec2(.58,.50);v[2]=vec2(1.12,.86);v[3]=vec2(1.62,.98);v[4]=vec2(1.42,.42);v[5]=vec2(1.02,.02);v[6]=vec2(.56,-.30);
 float d=1e3,s=0.;for(int i=0;i<7;i++){vec2 a=v[i]*k,b=v[(i+1)%7]*k;d=min(d,seg(p,a,b));float r=length(p-a);s+=.0009/(r*r+.0005)*(.7+.3*sin(uT*2.+float(i)*2.));}d=min(d,seg(p,v[2]*k,v[4]*k));d=min(d,seg(p,v[1]*k,v[5]*k));
 return (uC3*1.1*exp(-d*70.)*.8+uC3*exp(-d*12.)*.12)+(uC3*.5+.6)*s*.55;}
vec3 hsv(float h){return .5+.5*cos(6.283*(h+vec3(0.,.33,.67)));}
/* ================= */
float gA,gInk;
#ifdef WORLDP
/* ظل الشخصية على الأرض، محسوب لا مرسوم */
float chSh(vec3 p,vec3 L){float r=1.;for(int i=0;i<5;i++){float fi=float(i);vec3 c=vec3(0,uJump+gS*(i<4?.24+.26*fi:1.62),0)-p;float R=gS*(i<4?.31:.56),tc=dot(c,L);if(tc>0.)r=min(r,smoothstep(-.10,.16,(length(c-L*tc)-R)/max(tc,.25)));}
 return mix(1.,r,sat(uShow));}
#endif
#ifndef SKYP
vec3 shade(vec3 p,vec3 rd,float m,float t){
 gA=1.;gInk=0.;vec3 n=nrm(p,m>=10.&&m<11.?.01:max(.0016,gPx*.7));vec3 v=-rd;float fr=pow(1.-sat(dot(n,v)),3.);
 vec3 L1=normalize(vec3(-.55,.75,.62)),L2=normalize(vec3(.75,.25,-.7));
 vec3 c=vec3(.5),e=vec3(0);float rough=.5,wrap=.35,spec=.3;
#ifdef CHARP
 {
  vec3 b=toCh(p),q=toHd(b);
  if(m<1.5){ /* الرأس */
   float em;
   if(uHead==0){float r=length(q.xy);c=mix(mix(uC2,vec3(1),.45),uC1,smoothstep(.22,.78,r));e=uC1*.26*smoothstep(.2,.8,r)+uC2*.10;}
   else if(uHead==1){float cr=fb(q*3.2+4.);c=mix(uC1,vec3(.95),.5)*(.74+.42*cr);c*=mix(.62,1.,smoothstep(.545,.578,length(q)));e=uC1*.07;}
   else if(uHead==2){vec3 r=q;r.xy=rt(-.32)*r.xy;float w=r.y*7.+.5*fb(vec3(r.x*2.+uT*.05,r.y*7.,r.z*2.));float bd=.5+.5*sin(w*2.3);c=mix(uC1,uC2,bd*.75);c=mix(c,vec3(1.),.14*smoothstep(.7,1.,sin(w*4.7)));spec=.5;}
   else if(uHead==3){c=vec3(.004);spec=.05;e=uC1*pow(1.-sat(dot(n,v)),4.)*1.1+vec3(1.,.9,.8)*pow(1.-sat(dot(n,v)),9.)*1.6;}
   else if(uHead==4){float cr=fb(q*4.);c=mix(vec3(.80,.93,1.),uC1,.35+.4*cr);e=uC1*.10;spec=.8;rough=.2;}
   else {vec3 o=q,d=rd;d.xz=rt(uFace)*d.xz;d.xz=rt(uLook.x)*d.xz;d.yz=rt(uLook.y)*d.yz;d=normalize(d+.0);vec3 ax=normalize(vec3(.25,.75,.6));float tp=-dot(o,ax)/dot(d,ax);c=vec3(.012,.008,.03);
     for(int i=0;i<3;i++){vec3 s=o+d*(.12+.26*float(i));vec3 id=floor(s*16.);float h=h3(id);if(h>.9){vec3 f=fract(s*16.)-.5;e+=vec3(.8,.85,1.)*exp(-dot(f,f)*28.)*(h-.9)*9.;}}
     float ex=1.15;tp=clamp(tp,0.,ex);{vec3 s=o+d*tp;vec3 u=normalize(cross(ax,vec3(0,0,1))),w=cross(ax,u);vec2 g=vec2(dot(s,u),dot(s,w));float r=length(g);float a=atan(g.y,g.x);float sp=.5+.5*cos(2.*a+9.*log(r+.06)-uT*.5);float dn=exp(-r*4.6)*(.35+1.4*pow(sp,2.))*(.6+.8*fb(vec3(g*9.,1.)));e+=mix(uC3,uC1,sat(r*2.))*dn*1.7+vec3(1.,.9,.75)*exp(-r*r*70.)*1.2;}
     e+=uC1*fr*1.1;spec=1.3;rough=.05;}
   c=face(q,c,em);if(em>.0){c=mix(c,vec3(0),sat(em));e=mix(e,vec3(1.,.95,.88)*1.9,sat(em));}else{spec*=1.+em;wrap=mix(wrap,1.,-em);e*=1.+em;gInk=-em;if(uHead==0)e*=sat(dot(c,vec3(3.)));}
  }
  else if(m<2.5){float y=b.y;
   if(uSuit==0){c=vec3(.86,.87,.93);float s=smoothstep(.012,.0,abs(abs(b.x)-.17)-.012)*step(y,.9)*step(.45,y);c=mix(c,uC1*.8,s*step(0.,b.z));c*=1.-.12*smoothstep(.02,.0,abs(y-.6));}
   else if(uSuit==1){c=vec3(.93,.92,.90);c*=1.-.15*smoothstep(.01,.0,abs(b.x)-.004)*step(0.,b.z);spec=.1;}
   else if(uSuit==3){c=pow(uC1,vec3(1.25))*.72;spec=.08;wrap=.5;vec2 g=vec2(b.x,y-.82);if(b.z>0.){float r=length(g-vec2(0,-.05));float a=smoothstep(.01,.0,abs(r-.1)-.012)*step(-.04,g.y);c=mix(c,vec3(1.,.85,.55),a);c=mix(c,vec3(1.,.85,.55),smoothstep(.034,.026,length(g-vec2(0,-.02)))*step(-.04,g.y));c=mix(c,vec3(1.),smoothstep(.008,.0,abs(g.y+.05)-.006)*step(abs(g.x),.15));}}
   else if(uSuit==4){c=uC1*.7;}
   else if(uSuit==5){c=vec3(.11,.10,.2);float l=smoothstep(.012,.0,abs(fract(y*5.)-.5)*.2-.008);e+=uC3*l*.5;spec=.7;}
   else {c=vec3(.025,.022,.05);float l=smoothstep(.014,.003,abs(abs(b.x)-.12-.1*sin(y*4.)));l=max(l,smoothstep(.014,.003,abs(y-.62)));e+=uC3*l*1.5;spec=.9;rough=.2;}
   if(uStage>.5&&uSuit!=3&&uSuit!=0&&uSuit!=5&&b.z>0.){float r=length(b.xy-vec2(0,.84));e+=uC3*(smoothstep(.055,.04,r)*1.4)*sat(uStage);}}
  else if(m<3.5){c=uC1*.75;spec=.4;}
  else if(m<4.5){c=vec3(.95,.72,.36);spec=1.6;rough=.18;wrap=.1;}
  else if(m<5.5){c=uSuit==1?vec3(.23,.12,.06):vec3(.07,.06,.13);}
  else if(m<6.5){c=uSuit==0?mix(uC1,vec3(1),.5):uHead==3?vec3(.03):mix(uC1,vec3(1),.25);if(uHead==3)e=uC1*fr*1.5;if(uHead==5)c=mix(uC1,vec3(.1,.05,.2),.4);}
  else if(m<7.5){vec3 r=q;float a=atan(r.x,-r.z)*7.5;vec2 g=vec2(a,r.y*11.);vec2 f=abs(fract(g)-.5);float ck=step(.25,f.x)+step(.25,f.y);float tw=step(.5,fract((g.x+g.y)*3.));c=mix(vec3(.94,.92,.9),vec3(.72,.06,.09),ck>1.5?1.:ck>.5?tw*.85:.0);c=mix(c,vec3(.95),step(r.y,-.72));spec=.05;wrap=.5;}
  else if(m<8.5){c=vec3(.02);spec=.5;}
  else if(m<9.5){e=uC3*1.8;c=uC1;}
  else if(m<20.5){vec3 r=q+vec3(0,.13,0);r.xy=rt(-.32)*r.xy;r.yz=rt(.20)*r.yz;float l=length(r.xz);float g=.5+.3*fil(95.)*sin(l*95.)+.2*sin(l*41.)+.12*fil(210.)*sin(l*210.);c=mix(uC2,vec3(1.,.93,.82),.5)*(.45+.6*g);c*=smoothstep(.0,.02,abs(l-.955));e=c*.12;}
  else if(m<21.5){vec3 r=q+vec3(0,.17,0);r.xy=rt(-.28)*r.xy;r.yz=rt(.16)*r.yz;float l=length(r.xz);float a=atan(r.z,r.x);float g=fb(vec3(cos(a+uT*.9/l)*2.5,sin(a+uT*.9/l)*2.5,l*13.));float k=smoothstep(1.06,.72,l);e=mix(uC1*1.1,vec3(1.,.93,.8)*2.1,k*k)*(.35+1.5*g)*(1.+.5*sin(a+1.));c=vec3(0);spec=0.;}
  else if(m<22.5){vec3 a=normalize(vec3(.35,.86,-.42));float al=dot(q,a);vec3 r=q-a*al;float an=atan(r.x,r.z);float g=fb(vec3(an*2.2,al*3.-uT*2.6,1.));e=mix(vec3(.9,.97,1.),uC1,sat(al*1.1))*(.35+.95*g)*smoothstep(1.45,.3,al)*1.15;c=vec3(0);spec=0.;gA=smoothstep(1.40,.62,al);}
  else if(m<31.5){float cut=b.z-abs(b.x)*1.35+.10;c=vec3(.045,.03,.03);float ed=smoothstep(.075,.055,abs(cut+.02));ed=max(ed,smoothstep(.03,.02,abs(b.y-1.03)));if(abs(b.x)>.38&&b.y<.95)ed=max(ed*.0,smoothstep(.02,.01,abs(b.y-.5)));vec3 gd=vec3(1.,.70,.28);float br=.74+.10*fil(90.)*sin(b.y*90.)*sin(b.x*90.)+.26*fil(230.)*sin(b.y*230.+sin(b.x*120.))*sin(b.x*230.);c=mix(c,gd*br,ed);spec=mix(.12,1.2,ed);rough=mix(.6,.25,ed);wrap=.4;}
  else if(m<32.5){vec3 s=b;float a=atan(s.x,s.z);float nb=fb(vec3(a*1.5,s.y*2.5-uT*.05,2.));c=mix(vec3(.03,.02,.09),uC1*.55,nb);e=pow(sat(nb-.35)*2.2,2.)*mix(uC1,uC3,sat(s.y))*.55;vec2 g=vec2(a*7.,s.y*14.);float h=h2(floor(g));vec2 f=fract(g)-.5;e+=step(.8,h)*exp(-dot(f,f)*60.)*max(.6+.8*sin(uT*3.+h*60.),.12)*vec3(1.,.95,.85)*1.6;e+=uC3*smoothstep(.03,.0,abs(s.y-.09))*.9;wrap=.5;spec=.15;}
  else if(m<33.5){c=uSuit==0?vec3(.8,.82,.9):uSuit==5?vec3(.2,.18,.3):vec3(.9);vec3 s=b;if(s.y<.05){c=vec3(.12,.1,.2);if(uStage>1.5)e=uC3*.9;}}
  else if(m<34.5){c=vec3(.16,.14,.26);vec2 g=b.xy-vec2(0,.76);if(b.z>.33){e+=uC3*smoothstep(.03,.02,length(g+vec2(.07,-.03)))*1.6;e+=vec3(1.,.5,.35)*smoothstep(.022,.014,length(g+vec2(.0,-.03)))*1.4;e+=vec3(.4,1.,.7)*smoothstep(.022,.014,length(g-vec2(.06,.03)))*1.2;e+=uC3*.7*smoothstep(.008,.0,abs(g.y+.035)-.008)*step(abs(g.x),.09)*step(g.x,-.09+.18*sat(uStage/4.));}}
  else if(m<35.5){c=vec3(.93,.95,.98);c*=1.-.2*smoothstep(.01,.0,abs(b.y-.56)-.003)*step(.14,abs(b.x))*step(0.,b.z);spec=.1;}
  else if(m<36.5){c=vec3(.42,.21,.09)*(.8+.4*n3(q*14.));spec=.15;}
  else if(m<37.5){c=mix(uC2,vec3(1.,.4,.7),.35);spec=.6;}
  else {c=vec3(.85,.83,.9)*(.7+.5*fb(b*18.));e=vec3(.10,.08,.14);}

 }
#endif
#ifdef WORLDP
 if(m<11.){ /* الأرض */
  vec3 u=normalize(p+vec3(0,RP,0));u.xy=rt(-uTh)*u.xy;float f=fb(u*11.);float g=n3(u*60.);
  c=mix(vec3(.030,.024,.085),vec3(.17,.11,.26),f*f*1.6)*(.62+.6*g);float gx=abs(gL0.x),gz=max(gL0.z,0.);int gi=int(gK0+.5);vec3 lc=gi==0?vec3(1.,.62,.28):gi==2?vec3(1.,.28,.78):gi==3?vec3(.18,.95,.80):gi==5?vec3(.75,.72,1.):gi==7?vec3(1.,.66,.30):vec3(0);e+=lc*c*5.5*exp(-gx*gx*.55-gz*1.05);
  spec=.05;wrap=.05;{vec3 z=u*46.;float h=h3(floor(z));vec3 w=fract(z)-.5;if(h>.965)e+=uC3*exp(-dot(w,w)*26.)*(.7+.5*sin(uT*2.+h*400.))*1.1;}
  if(uOpen>0.){float r=length(p.xz-vec2(0.,.0));e+=uC3*exp(-pow((r-uOpen*3.)*3.,2.))*(1.-uOpen)*1.2;}
  e+=uC3*.16*exp(-dot(p.xz,p.xz)*1.1)*uShow*(.4+.35*uStage);
 }else{ /* المباني */
  vec3 l=gL0;
  if(m<50.5||m<53.0&&m<52.5){float k=m<50.5?0.:m<51.5?1.:2.;float cy=k<.5?.42:k<1.5?1.14:1.78,hh=k<.5?.36:k<1.5?.32:.28;c=k<.5?vec3(.40,.14,.62):k<1.5?vec3(.82,.30,.42):vec3(.16,.42,.72);
    float y=abs(l.y-cy);bool pg=y<hh-.09&&(abs(n.y)<.5);vec3 a=l;a.xz=rt(k<.5?.12:k<1.5?-.22:.3)*a.xz;float w=k<.5?1.2:k<1.5?1.02:.9;
    if(pg&&a.x>-w+.14){float ln=.5+.5*sin(l.y*150.+1.6*n3(vec3(a.x*1.3,l.y*9.,k)));c=vec3(.74,.64,.50)*(.78+.16*fil(150.)*ln+.16*fil(420.)*(.5+.5*sin(l.y*420.+2.*n3(vec3(a.x*2.,l.y*20.,k))))+.10*n3(vec3(a.x*3.,l.y*60.,k)));c*=smoothstep(hh-.08,hh-.20,y)*.45+.55;
     float wx=a.x*2.2+.25+k*.37;vec2 f=vec2(fract(wx)-.75,(l.y-cy)/hh);vec2 wq=vec2(abs(f.x)/.13,abs(f.y+.04)/.46);float md=max(wq.x,wq.y);float win=smoothstep(1.02,.97,md),fr2=smoothstep(1.22,1.18,md);
     if(k>.5&&abs(n.z)>.6){c=mix(c,vec3(.30,.16,.12),fr2);float mu=max(smoothstep(.10,.06,abs(f.x)/.13),smoothstep(.07,.04,abs(f.y+.04)/.46));float id=h1(floor(wx)+k*7.);e+=mix(vec3(1.,.52,.18),vec3(1.,.80,.42),sat(.5-f.y*.9))*win*(1.-mu*.85)*(.75+.55*id)*(.92+.08*sin(uT*.8+id*20.));}}
    else {float gl=smoothstep(.03,.02,abs(a.x+w-.24));c=mix(c,vec3(1.,.70,.28),gl*.9);gl+=smoothstep(.012,.006,abs(a.x+w-.34))+smoothstep(.012,.006,abs(a.x+w-.14));if(y<hh+.02&&y>hh-.10&&abs(n.y)<.5)gl+=smoothstep(.010,.004,abs(y-hh+.045));c=mix(c,vec3(1.,.70,.28),sat(gl)*.8);spec=mix(.35,1.1,sat(gl));c*=.90+.2*n3(vec3(a.x*24.,l.y*24.,l.z*24.));} }
  else if(m<53.5){c=vec3(.80,.74,.62)*(.86+.14*fil(60.)*sin(l.z*60.));e=vec3(1.,.8,.45)*.35;}
  else if(m<54.5){vec2 g=vec2(l.x/.24,(l.y-.36)/.36);float ar=length(vec2(g.x*.62,max(g.y-.42,0.)))/.60;float in_=smoothstep(1.04,.98,max(max(abs(g.x)/.80,ar),-g.y/.97)),mu=max(smoothstep(.10,.06,abs(g.x)),smoothstep(.07,.04,abs(g.y-.10)));
    c=mix(vec3(.36,.18,.11)*(.8+.3*n3(vec3(l.x*30.,l.y*6.,1.))),vec3(.16,.08,.05),in_);e=mix(vec3(1.,.46,.14),vec3(1.,.80,.44),sat(.55-g.y*.45))*in_*(1.-.8*mu)*(1.05+.10*sin(uT*2.));float hd=length((g-vec2(.62,-.08))*vec2(.24,.36))-.022;c=mix(c,vec3(1.,.75,.35),smoothstep(.006,-.006,hd));e*=smoothstep(-.006,.006,hd);}
  else if(m<55.5){c=vec3(.16,.09,.34);float s=smoothstep(.03,.0,abs(abs(l.x)-.74))*step(.5,abs(n.z));e+=vec3(1.,.25,.72)*s*1.3;spec=.6;}
  else if(m<56.5){vec2 g=(l.xy-vec2(0,1.73))/vec2(.62,.5);c=vec3(.02);vec2 h=g;float gr=smoothstep(.06,.0,abs(fract(g.x*3./(1.1-g.y)+.0)-.5)-.44)*0.;e=vec3(.05,.03,.22);float o=length(g-vec2(-.35,.35));e+=vec3(.3,.9,1.)*smoothstep(.2,.17,o);vec2 s=g-vec2(sin(uT*1.3)*.6,-.62);e+=vec3(1.,.85,.4)*step(abs(s.x)+max(s.y,-.0)*.9,.16)*step(0.,s.y+.05)*1.6;for(int i=0;i<4;i++){float fi=float(i);vec2 a=g-vec2(sin(fi*2.4+floor(uT*.5+fi*.25)*1.7)*.75,1.-2.*fract(uT*.5+fi*.25));e+=vec3(1.,.35,.6)*smoothstep(.10,.07,length(a))*1.4;}e*=.8+.2*fil(160.)*sin(l.y*160.);}
  else if(m<57.5){e=mix(vec3(1.,.3,.75),vec3(.35,.7,1.),.5+.5*sin(l.x*4.+uT*2.))*1.2;}
  else if(m<58.5){c=vec3(.10,.07,.2);}
  else if(m<59.5){c=vec3(1.,.18,.35);e=vec3(.7,.06,.2);spec=1.2;}
  else if(m<60.5){float lv=1.18+.05*sin(l.x*4.+uT*1.7);bool in_=l.y<lv;vec3 gl=mix(vec3(.12,.95,.75),vec3(.3,.5,1.),sat(l.y));c=vec3(.10,.12,.2);if(in_){e=gl*(.45+.35*fb(vec3(l.xy*2.,uT*.3)));for(int i=0;i<5;i++){float fi=float(i);float yy=fract(uT*.22+fi*.21);vec2 a=l.xy-vec2((fi-2.)*.26*(1.-yy*.6),.15+yy*1.);e+=vec3(.8,1.,.95)*smoothstep(.02,.0,abs(length(a)-.06-.02*sin(fi*7.)))*.7;}e+=vec3(.7,1.,.95)*smoothstep(.04,.0,abs(l.y-lv))*.9;}e+=vec3(.6,.75,1.)*fr*.9;float mk=smoothstep(.012,.0,abs(fract(l.y*4.)-.5)*.25-.006)*step(abs(l.x-.35),.09)*step(.3,l.y)*step(l.y,1.7)*step(0.,l.z);e+=vec3(.9)*mk*.5;spec=2.;rough=.06;}
  else if(m<61.5){c=vec3(.62,.60,.74);}
  else if(m<62.5){c=vec3(.80,.80,.92);c*=1.-.15*smoothstep(.03,.0,abs(fract(atan(l.x,l.z)*2.5)-.5)-.46);spec=.7;}
  else if(m<63.5){c=vec3(.24,.17,.36)*(.7+.6*fb(l*4.));spec=.08;}
  else if(m<64.5){vec2 g=l.xy-vec2(0,1.02);float r=length(g);c=vec3(.30,.30,.42)*(.85+.25*n3(vec3(g*40.,0.)));float a=atan(g.y,g.x);for(int i=0;i<7;i++){float fa=float(i)/7.*2.*PI+.45;vec2 o=g-vec2(cos(fa),sin(fa))*.62;e+=(float(i)<uMode?vec3(1.,.72,.3)*1.7:vec3(.16,.10,.3))*smoothstep(.07,.05,length(o));}spec=1.;rough=.3;e+=vec3(.55,.3,1.)*smoothstep(.03,.0,abs(r-.46))*.7;}
  else if(m<65.5){c=vec3(.92,.92,.97);c=mix(c,vec3(.9,.25,.4),smoothstep(.02,.0,2.1-l.y+.2));c=mix(c,vec3(.45,.25,.9),smoothstep(.02,.0,abs(l.y-1.25)-.09));spec=.8;}
  else if(m<66.5){c=vec3(.9,.25,.4);}
  else if(m<67.5){c=vec3(.42,.27,.17)*(.75+.3*sin(l.y*26.));}
  else {float vn=abs(fract(length(l.xz-vec2(.5*sign(l.x),0.))*7.)-.5);c=vec3(.10,.42,.30)*(.8+.4*n3(l*9.))*(.86+.2*fil(22.)*smoothstep(.1,.4,vn));wrap=.6;}
  c*=.9;
 }
#endif
 float dif=sat((dot(n,L1)+wrap)/(1.+wrap));float sh=1.;
#ifdef CHARP
 if(dif>.01)sh=shd(p+n*.02,L1);
#else
 if(m>=10.&&m<11.)sh=min(shd(p+n*.02,L1),chSh(p,L1));
#endif
 dif*=mix(.35,1.,sh);
 float ao=occ(p,n);
#ifdef CHARP
 ao*=mix(1.,sat(.42+(p.y+.02)*1.25),uGnd*sat(1.-uJump*2.));
#else
 if(m<11.)ao*=1.-.72*uShow*exp(-dot(p.xz,p.xz)/(.17*gS*gS))*exp(-uJump*2.6);
#endif
float amb=.5+.5*n.y;
 vec3 H=normalize(L1+v);float sp=pow(sat(dot(n,H)),mix(160.,8.,rough))*spec*sh;
 vec3 col=c*(dif*vec3(1.12,1.0,.98)*1.05+amb*ao*vec3(.34,.26,.62)*.62+ao*.05);
 col+=sp*vec3(1.,.95,.9)*(m<49.?1.:.6);
 float bk=sat(dot(n,L2));col+=(c*.55+.12*(1.-gInk))*pow(bk,1.5)*mix(vec3(.55,.32,1.),vec3(1.35,.62,.42),uDawn)*(.8*ao);
 col+=(1.-gInk)*fr*ao*mix(vec3(.34,.20,.75),vec3(.95,.46,.42),uDawn*.6)*(m<49.?.75:.4)*(m>=10.&&m<11.?.5:1.);
 col*=mix(.55,1.,ao);
#ifdef CHARP
 if(uFire>.001){float k=sat(dot(n,normalize(vec3(.86,-.18,.52)))*.75+.25);col=mix(col,col*vec3(.62,.52,.66),uFire)+(c+.03)*vec3(1.75,.70,.24)*k*k*uFire*(.92+.10*sin(uT*11.)*sin(uT*7.3))*(1.-gInk*.6);}
#endif
 return col+e;}
#endif
void main(){
 vec2 uv=(gl_FragCoord.xy+uJit-.5*uR)/uR.y;
 gS=.80+.062*clamp(uStage,0.,4.);
 vec3 ro=uCam,f=normalize(uTgt-ro),r=normalize(cross(f,vec3(0,1,0))),u=cross(r,f);vec3 rd=normalize(f*uFov+uv.x*r+uv.y*u);
 float px=1./(uFov*uR.y);vec3 col=vec3(0);
#ifdef SKYP
 vec4 w=uUse>.5?texture(uHst,gl_FragCoord.xy/uR):vec4(0);gPx=px;vec3 k=vec3(0);if(w.a<.995)k=min(max(sky(rd,uv),0.),8.)/8.;
 /* العالم فوق السماء، والسماء بدقة الشاشة كاملة */
 vec3 q=w.rgb/max(w.a,.02);O=vec4(sqrt(q*q*w.a+k*(1.-w.a)),0.);
#endif
#ifdef WORLDP
 float t=0.,m=0.;bool hit=false;
 for(int i=0;i<96;i++){if(t>=26.)break;float d=map(ro+rd*t);if(d<max(.0012,t*px*.35)){hit=true;m=gM;break;}t+=d;}
 if(hit&&m!=10.5){vec3 p=ro+rd*t;gL0=gL;gK0=gK;gPx=t*px*.36;col=shade(p,rd,m,t);float fg=1.-exp(-max(t-9.,0.)*.12);gPx=px*.6;col=mix(col,sky(vec3(rd.x,.0-uSkyY,rd.z),vec2(99))*.8,fg);}
 else t=40.;
 O=vec4(sqrt(min(max(col,0.),8.)/8.),min(t/40.,1.));
#endif
#ifdef CHARP
 float hb=.018*sin(uT*1.7)+.03*uWalkA*abs(sin(uWalk));
 vec3 HCw=vec3(0,uJump+(1.62+hb)*gS*uSq,0);float al=0.,t=1e3;
 if(uShow>.01){
  vec3 bo=ro-vec3(0,uJump+1.2*gS,0);float bb=dot(bo,rd),bh=bb*bb-dot(bo,bo)+3.8*gS*gS;
  if(bh>0.){bh=sqrt(bh);float s=max(-bb-bh,.02),e=-bb+bh,pd=1e3,ps=s,pm=0.,nt=-1.,nc=0.,nm=0.,m=0.;bool hit=false;
   for(int i=0;i<110;i++){if(s>e)break;float d=map(ro+rd*s),w=s*px;if(d<w*.35){hit=true;m=gM;break;}
    if(d>pd&&pd<w&&nt<0.){nt=ps;nc=1.-pd/w;nm=pm;}
    pd=d;ps=s;pm=gM;s+=max(d,w*2.5);}
   if(hit){s+=map(ro+rd*s);s+=map(ro+rd*s);t=s;gPx=s*px/gS;col=shade(ro+rd*s,rd,m,s);al=gA;col*=al;}
   if(nt>0.){gPx=nt*px/gS;vec3 c=shade(ro+rd*nt,rd,nm,nt);nc*=gA;col=mix(col,c,nc);al=mix(al,1.,nc);}
  }
  /* هالة الرأس */
  float tc=max(dot(HCw-ro,rd),0.);vec3 pr=(ro+rd*tc-HCw)/gS;pr.y/=uSq;pr.xz*=sqrt(uSq);vec2 pv=vec2(dot(pr,r),dot(pr,u));float b=length(pr);bool hit=t<999.;
  float gl=(uHead==0?.30:uHead==3?.24:uHead==5?.14:.12)*(1.+.22*uStage);
  if(!hit||t>tc+.3)col+=uC3*gl*exp(-max(b-.5,0.)*3.6)*uShow*smoothstep(3.,1.6,b);
  if(uHead==3&&(!hit||t>tc-.6)){float rr=abs(b-.68);col+=(uC1*.8+vec3(1.,.9,.8)*.7)*exp(-rr*rr*1500.)*1.5;col+=uC1*exp(-rr*14.)*.25*step(.56,b);}
  /* إكليل المرحلة الأخيرة */
  if(uStage>3.05&&(!hit||t>tc+.3)){float a=atan(pv.y,pv.x);float ry=pow(.5+.5*sin(a*9.+uT*.35),3.)*.6+pow(.5+.5*sin(a*17.-uT*.5),5.)*.5;col+=mix(uC3,vec3(1.,.86,.6),.45)*ry*exp(-max(b-.6,0.)*2.3)*smoothstep(.55,.8,b)*sat(uStage-3.)*.85;}
  /* أجنحة الكوكبة */
  if(uStage>2.05){vec3 q=toCh(ro),d2=rd;d2.xz=rt(uFace)*d2.xz;float sd=smoothstep(.10,.42,abs(d2.z));d2/=gS;d2.y/=uSq;d2.xz*=sqrt(uSq);float tw=(-.42-q.z)/d2.z;if(tw>0.&&tw<t){vec3 w=q+d2*tw;float k=sat(uStage-2.);if(abs(w.x)<2.6&&abs(w.y-1.02)<2.6)col+=wings(w.xy-vec2(0,1.02),.55+.5*k)*k*sd*.82;}}
  /* أثر الطريق */
  if(uStage>1.05){float k=sat(uStage-1.);vec3 c0=vec3(0,uJump+1.15*gS,0);
   if(uPath==1){col+=orbit(ro,rd,t,c0,1.22*gS,vec2(.22,.12),uT*2.1,uC3)*k;col+=orbit(ro,rd,t,c0,1.4*gS,vec2(-.35,.2),uT*1.6+2.,vec3(1.,.72,.35))*k;}
   if(uPath==2){for(int i=0;i<3;i++)col+=orbit(ro,rd,t,c0,1.22*gS,vec2(float(i)*1.047+.2,.35),uT*2.4+float(i)*2.1,mix(uC3,vec3(.45,1.,.9),.4))*k*.8;}
   if(uPath==0){for(int i=0;i<6;i++){float a=uT*.45+float(i)*1.0472;vec3 c=c0+vec3(cos(a)*1.30,-.38+.10*sin(uT*1.1+float(i)*1.7)-.30*sin(a),sin(a)*1.05)*gS;float ts=dot(c-ro,rd);if(ts<t+.0){vec3 o=ro+rd*ts-c;vec2 g=vec2(dot(o,r),dot(o,u))/(.34*gS)+.5;if(g.x>0.&&g.x<1.&&g.y>0.&&g.y<1.){float x=texture(uLet,vec2((g.x+float(i))/6.,g.y)).r;float gg=texture(uLet,vec2((g.x+float(i))/6.,g.y)).g;col+=(mix(uC3,vec3(1.,.88,.6),.55)*1.5*x+uC3*gg*.8)*k*(.65+.35*sin(a));}}}}
   if(uPath==3){for(int i=0;i<5;i++){float fi=float(i);float a=fi*1.256+.5+.1*sin(uT*.3+fi);vec3 c=c0+vec3(cos(a)*1.35,.75*sin(fi*2.3)+.05*sin(uT+fi),-.75+.2*sin(a))*gS;float ts=dot(c-ro,rd);if(ts<t){vec3 o=ro+rd*ts-c;vec2 g=vec2(dot(o,r),dot(o,u))/gS;float bl=step(.06,fract(uT*.17+fi*.37));vec2 e=vec2(abs(g.x)-.075,g.y);float d=max(length(e*vec2(1.,1.35))-.047,(e.y-.012-e.x*-.5));{float q=.55*exp(-dot(g,g)*9.)*k;col*=1.-q;al+=(1.-al)*q;}col+=mix(uC3,vec3(1.,.25,.5),.35)*smoothstep(.012,-.006,d)*2.*bl*k;}}}}
  /* الخوذة */
  if(uAcc==5){vec3 oc=ro-HCw;float R=.80*gS,b2=dot(oc,rd),c=dot(oc,oc)-R*R,h=b2*b2-c;if(h>0.){float ts=-b2-sqrt(h);if(ts<t){vec3 n=normalize(oc+rd*ts);float fr=pow(1.-sat(-dot(n,rd)),3.);al=al*.95+.05*step(.5,al);col=col*.95+vec3(.6,.75,1.)*fr*.75+vec3(1.)*pow(sat(dot(n,normalize(vec3(-.5,.62,.6)))),60.)*1.1+vec3(.9,.85,1.)*smoothstep(.02,.0,abs(length(n.xy-vec2(-.42,.42))-.23))*step(n.x,-.42)*step(.42,n.y)*.35;}}}
  if(uAcc==4){for(int i=0;i<8;i++){float a=float(i)*.7854+uT*.35;vec3 c=HCw+vec3(cos(a)*.74,.36+.05*sin(a*3.+uT),sin(a)*.74)*gS;float ts=dot(c-ro,rd);if(ts<t){vec3 o=(ro+rd*ts-c)/gS;vec2 g=abs(vec2(dot(o,r),dot(o,u)));float d=pow(g.x,.6)+pow(g.y,.6);col+=vec3(1.,.86,.5)*(smoothstep(.33,.2,d)*1.6+.0011/(dot(g,g)+.0008));}}}
 }
 col+=uEvo*uC3*.5*exp(-length(uv-vec2(0,.05))*2.5);
 if(uOrb>.001){vec3 oc=HCw-ro;float tc=dot(oc,rd);vec3 pr=ro+rd*tc-HCw;float b=length(pr);float an=atan(dot(pr,u),dot(pr,r));float k=uOrb;float ry=pow(.5+.5*sin(an*7.+uT*.9),4.)+.7*pow(.5+.5*sin(an*13.-uT*1.3),6.);col+=(uC3*.5+.5)*(.0030*k*k/(b*b+.0008))+uC3*.42*k*exp(-b*(4.6-2.2*min(k,1.6)))+uC3*ry*.55*k*k*exp(-b*2.2)*smoothstep(.03,.3,b);}
 col=max(col,0.);if(uCut>.5)al=max(al,sat(max(col.r,max(col.g,col.b))*1.3));
 O=vec4(sqrt(min(col,8.)/8.),al);
#endif
}
