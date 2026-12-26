/* أفق الذكاء: ثقب أسود يبلع الصفحة، ثم ظلام، ثم الشكل المزحة، ثم يبلعه أيضًا، ثم يشرق أفق.
   الصفحة نفسها لا تتغير: قطعها تتحرك بـtransform فقط ثم ترجع كما كانت، فلا يضيع شيء مما فتحه الزائر أو كتبه. */
(()=>{'use strict';
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,sm=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
/* ---- الرسم: الثقب، والغبار، والشروق، ثم توهج العدسة ---- */
const BC=2.5980762,BM=40,NX=384,NY=256,PM=9.42477796;
const bOf=x=>x<.5?BC*(1-Math.pow(1-2*x,3)):BC+(BM-BC)*Math.pow(2*x-1,3);
/* مسار الضوء حول ثقب شوارزشيلد، u″ = 1.5u² − u (نصف قطر الأفق = 1)، محسوب مرة واحدة في جدول */
function lut(){const U=new Float32Array(NX*NY),F=new Float32Array(NX);
 for(let i=0;i<NX;i++){const b=Math.max(.02,bOf((i+.5)/NX));let u=0,v=1/b,done=0;const S=6,h=PM/NY/S;let ph=0;F[i]=0;
  for(let j=0;j<NY;j++)for(let k=0;k<S;k++){if(k===S/2)U[j*NX+i]=done?(done===1?0:4):u;if(done)continue;
   const k1=v,l1=1.5*u*u-u,u2=u+h/2*k1,k2=v+h/2*l1,l2=1.5*u2*u2-u2,u3=u+h/2*k2,k3=v+h/2*l2,l3=1.5*u3*u3-u3,u4=u+h*k3,k4=v+h*l3,l4=1.5*u4*u4-u4,pu=u;
   u+=h/6*(k1+2*k2+2*k3+k4);v+=h/6*(l1+2*l2+2*l3+l4);ph+=h;if(u>=1)done=2;else if(u<=0&&v<0){done=1;F[i]=ph-h*(-u)/Math.max(1e-6,pu-u)}}}
 return{U,F}}
const VS=`#version 300 es
in vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}`;
const HD=`#version 300 es
precision highp float;precision highp sampler2D;out vec4 o;in vec2 uv;
#define PI 3.14159265
float h21(vec2 q){vec3 a=fract(vec3(q.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float h31(vec3 q){q=fract(q*.1031);q+=dot(q,q.zyx+31.32);return fract((q.x+q.y)*q.z);}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
`;
const PG=`
uniform highp sampler2D L0,L1,L2;uniform float EX,SA,DM,LT,LR,WM;
vec3 lin(vec3 c){return -log(1.-min(pow(c,vec3(2.2)),vec3(.985)))/EX;}
/* اللون يموت مع البلع، والبنفسجي أولًا. ونور القرص الدافئ يوصل للقطع */
vec3 tint(vec3 c,float r){float l=dot(c,vec3(.3,.5,.2));float vi=clamp((c.b-c.g)/(max(c.b,.001)),0.,1.);c=mix(c,vec3(l)*vec3(1.04,.98,.94),SA*mix(.65,1.,vi));c=mix(c,l*vec3(1.42,.90,.40),.80*WM);return c*(DM+LT*vec3(1.22,1.,.84)*1.3*pow(clamp(1.-r/LR,0.,1.),1.25));}
`;
/* مسار القطعة: مدار ينقص ويتسارع كل ما قرب، يميل من سطح الصفحة إلى مستوى القرص، وضوؤه ينحني، وبعضه يمر قدام العين */
const OR=`
uniform vec2 Rv,Cc;uniform float T,E,S1,I,RO,LFT;
vec2 rot(vec2 v,float a){float c=cos(a),s=sin(a);return vec2(v.x*c-v.y*s,v.x*s+v.y*c);}
float ek(float k){return k*k/(k*.80+.20);}
vec4 orb(vec2 b,float k,float sd,float fl){k=clamp(k,0.,1.);vec2 d=b-Cc;float r0=length(d)+1.,a0=atan(d.y,d.x),q=ek(k);float ri=min(S1*(3.6+5.*sd),r0);
 float r=max(r0*pow(max(1.-q,0.),.6667),ri);float a=a0+1.35*log(1./max(1.-q,.018));float t=smoothstep(.55,.98,k);
 vec2 p=rot(vec2(cos(a),sin(a))*r,RO);float m=mix(1.,max(sin(I),.05),t);float z=p.y*sqrt(max(0.,1.-m*m));p.y*=m;p=rot(p,-RO);
 float zb=mix(1.,smoothstep(.12,-.3,z/r),t),R=length(p)+.001;p*=mix(R,.5*(R+sqrt(R*R+4.*E*E)),zb)/R;vec2 P=Cc+p;
 float h=LFT*(fl>.88?.56+1.3*(fl-.88):.14*fl)*pow(sin(3.14159*smoothstep(0.,.66,k)),1.4);float sc=1./(1.-h);vec2 V=vec2(.5,.52)*Rv;P=V+(P-V)*mix(1.,sc,.85);return vec4(P,sc,zb);}
`;
const FH=HD+PG+`uniform highp sampler2D TM,TG;uniform vec2 Rv,Cc;uniform float X,E,PGE,TW,RP,PU,TP;
/* الصفحة سطح رقيق ورا الثقب: ضوؤها ينحني حوله، يتشقق، ثم تنفلت قطعه */
vec4 page(vec2 fc){vec2 p=vec2(fc.x/X,Rv.y-fc.y/X),d=p-Cc;float r=length(d)+.01;d*=1.-E*E/(r*r+.5);float a=TW*exp(-r/150.);d=vec2(d.x*cos(a)-d.y*sin(a),d.x*sin(a)+d.y*cos(a));
 if(RP>0.){float wv=(r-RP)/34.;d-=normalize(d+.001)*13.*exp(-wv*wv)*exp(-RP*.0022);}
 vec2 b=Cc+d*(1.-PU*exp(-r/220.)),u=b/Rv;if(WM>.001)u=clamp(u,.002,.998);if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)return vec4(0,0,0,0);
 vec2 m=textureLod(TM,vec2(u.x,1.-u.y),0.).rg;vec2 tf=textureLod(TG,u,0.).rg;float re=TP-m.r;if(re>0.)return vec4(0);
 vec2 dx=dFdx(b),dy=dFdy(b);float lod=clamp(.5*log2(max(dot(dx,dx),dot(dy,dy))*2.),0.,5.);
 vec3 c;if(TP<tf.x)c=textureLod(L1,u,lod).rgb;else if(TP<tf.y)c=textureLod(L2,u,lod).rgb;else c=textureLod(L0,u,lod).rgb;c=tint(lin(c),r);if(E>.5)c*=smoothstep(.58,1.05,r/E);
 float on=smoothstep(-.95,-.1,re),w=.55+.9*on;float ck=on*(1.-smoothstep(w*.4,w*1.5,m.g));c=mix(c,vec3(0),ck*.8);c+=LT*vec3(1.,.55,.26)*.9*ck*smoothstep(-.35,0.,re)*exp(-r*.004);
 return vec4(c,1.);}
uniform vec2 R,C,SP;uniform float S,T,I,RO,Q,K,G,VL,VR,Z,HT,W,WA,SR,PT;uniform sampler2D LU,LF;
float xb(float b){return b<${BC}?.5*(1.-pow(1.-b/${BC},1./3.)):.5+.5*pow((b-${BC})/${(BM-BC).toFixed(6)},1./3.);}
/* لون الجسم الأسود على حسب حرارته النسبية */
vec3 bb(float t){t=clamp(t,.05,6.);vec3 c=vec3(1.,pow(t,.72)*.50,pow(t,1.7)*.22);return c/max(c.r,max(c.g,c.b));}
float oct(float r,vec2 u,float fr,float fu,float w,float sd){return mix(.5,n3(vec3(r*fr,u*fu)+sd),w);}
/* غاز القرص: الأقرب يدور أسرع فتتمطط العُقد. التفاصيل الأدق من البكسل تذوب بدل أن ترتعش */
float dn(float an,float r,float dr){float w=2.6/pow(r,1.5),s=0.;for(int i=0;i<2;i++){float ph=fract(T*.055+.5*float(i));float k=1.-abs(2.*ph-1.);float a=an-w*(ph*15.+3.*float(i));vec2 u=vec2(cos(a),sin(a))*r;
 s+=k*(oct(r,u,2.2,.62,1.,float(i)*9.)*.36+oct(r,u,7.,1.05,clamp(1.8-dr*7.,0.,1.),3.)*.28+oct(r,u,19.,1.7,clamp(1.8-dr*19.,0.,1.),5.)*.22+oct(r,u,46.,2.6,clamp(1.8-dr*46.,0.,1.),7.)*.16);}return s;}
vec3 st(vec2 q,float w){vec3 s=vec3(0);for(int j=0;j<2;j++){float k=j==0?3.9:1.5;vec2 g=q/k+float(j)*7.3;vec2 i=floor(g),f=fract(g);float m=h21(i+3.7),m2=h21(i+91.1);if(m<(j==0?.42:.70))continue;vec2 c=.2+.6*vec2(m2,h21(i+17.));float d=length(f-c)*k;
  float br=j==0?.25+3.2*pow(m2,7.):.20;s+=mix(vec3(1.,.80,.62),vec3(.70,.76,1.),h21(i+5.))*br*exp(-d*d/(w*w))*(1.+.2*sin(T*(1.+2.*m2)+m*40.));}return s;}
void main(){vec2 fc=gl_FragCoord.xy,q=(fc-C)/S;float b=length(q);vec2 e=q/max(b,1e-4);float cr=cos(RO),sr=sin(RO);vec2 er=vec2(e.x*cr+e.y*sr,-e.x*sr+e.y*cr);
 vec3 col=vec3(0),sk=vec3(0);float al=1.;float px=1./S;
 if(b<${(BM-.5).toFixed(1)}){float x=xb(b);
  if(Q>.001&&b<14.){vec3 N=vec3(0.,cos(I),sin(I));float ph=atan(-N.z,N.y*er.y);if(ph<0.)ph+=PI;
   for(int k=0;k<2;k++){float u=texture(LU,vec2(x,ph/${PM})).r;if(ph<.14)u=min(sin(ph)/max(b,.01),2.);if(u>=1.)break;float r=1./max(u,1e-3);
    if(r>2.6&&r<11.5){vec3 P=r*vec3(er*sin(ph),cos(ph));float az=atan(dot(P,vec3(0.,-sin(I),cos(I))),P.x);float dr=min(fwidth(r),1.);
     float g=sqrt(1.-1.5/r)/(1.-sqrt(.5/(r*r*r))*b*er.x*cos(I));           /* دوبلر وانزياح الجاذبية معًا */
     float t=pow(3./r,.75)*pow(max(1.-sqrt(2.6/r),0.)+.02,.25)*1.55,n=dn(az,r,dr),ed=smoothstep(2.6,3.1,r)*smoothstep(11.5,5.2,r);
     float a=ed*clamp(.10+1.5*pow(n*1.55,2.8),0.,1.);float L=pow(t*g,3.6)*3.4;col+=Q*al*a*bb(t*g*(.92+HT*.5))*L*(.25+1.7*n*n);al*=1.-a*.9*min(Q,1.);}
    ph+=PI;}
   float wd=max(px*.9,.022),rg=exp(-pow((b-2.62)/wd,2.))*min(1.,.05/wd);col+=Q*al*rg*bb(1.35+HT)*(.9+.55*er.x)*(2.6+5.*HT);   /* حلقة الفوتونات */
   }
  float in_=smoothstep(${BC}+px*.8,${BC}-px*.8,b),F=texture(LF,vec2(x,.5)).r;
  if(b>${BC}&&K>0.){float de=F>0.?F-PI:0.;vec2 s=q-e*min(de,9.)*13.;sk+=K*st(s*Z,max(px*1.05,.045)*Z)*smoothstep(${BC},${BC}*1.06,b);}
  al*=1.-in_;float d=max(b-${BC},0.);
  col+=(1.-in_)*G*(vec3(1.,.55,.32)*.007*exp(-d*.16)+vec3(1.,.42,.20)*.018*exp(-d*.7));
 }else if(K>0.)sk+=K*st((q-e*2./b*13.)*Z,max(px*1.05,.045)*Z);
 if(PGE>.5){vec4 pg=page(fc);col+=al*(pg.a>.5?pg.rgb:sk);o=vec4(col,1.);
  float dq=length(fc-C);o.rgb+=PT*vec3(1.,.93,.86)*(18./(1.+dq*dq*.35)+.9*exp(-dq*.05));return;}
 col+=al*sk;float v=1.-(1.-VL)*(1.-.92*exp(-max(b-${BC},0.)/max(VR,.01))*min(G*4.,1.));
 v*=1.-SR*exp(-dot(fc-SP,fc-SP)/(W*W));
 /* نقطة الولادة، والموجة بعد الضربة */
 float dp=length(fc-C);col+=PT*vec3(1.,.93,.86)*(18./(1.+dp*dp*.35)+.9*exp(-dp*.05)+1.6*exp(-abs(fc.y-C.y)*.9)*exp(-abs(fc.x-C.x)*.018));
 if(WA>0.){float wv=(dp-WA)/26.;col+=vec3(.62,.44,1.)*.13*exp(-wv*wv)*exp(-WA*.0016);}
 o=vec4(col,1.-al*(1.-v));}`;
/* الغبار: ضوء الصفحة ينسحب إلى القرص، وشرر الأسطرلاب، ونور الشروق الصاعد */
const VP=`#version 300 es
in vec2 p;in vec4 a,b,c;uniform vec2 R,C;uniform float T,E,M,X;out vec4 k;out vec2 v;
vec2 pos(float q){if(M<.5){vec2 d=a.xy-C;float r0=length(d)+1.,a0=atan(d.y,d.x);float r=r0*pow(max(1.-pow(q,2.1),0.),.8);float an=a0+1.5*pow(q,2.4)*(1.+90./(r/X+60.));r=.5*(r+sqrt(r*r+4.*E*E));return C+vec2(cos(an),sin(an))*r;}
 float s=q*a.w;return a.xy+c.xy*s*(1.-.35*q)+vec2(sin(s*1.7+b.w*40.),cos(s*1.3+b.w*70.))*c.w*s;}
void main(){float q=(T-a.z)/a.w;if(q<=0.||q>=1.){gl_Position=vec4(9,9,0,1);return;}vec2 h=pos(q),l=pos(max(q-(M<.5?.028+.05*q:.007),0.));vec2 d=h-l;float L=max(length(d),.01);d/=L;vec2 n=vec2(-d.y,d.x);float w=c.z*X;
 vec2 P=mix(l,h,p.x*.5+.5)+d*w*p.x+n*w*p.y;v=vec2(p.x*(1.+L/(2.*w)),p.y);k=vec4(b.rgb,smoothstep(0.,.18,q)*(M<.5?smoothstep(1.,.86,q):smoothstep(1.,.45,q)*(.7+.3*sin(T*5.+b.w*60.))));k.a*=min(1.,1.4/(1.+L/(9.*w)));
 if(M<.5)k.rgb=mix(k.rgb,vec3(1.,.52,.20)*1.6,smoothstep(.55,.95,q));
 float g=L/(2.*w);v.x=p.x*(1.+g);k.a=k.a;gl_Position=vec4(P/R*2.-1.,0,1);v.y=p.y;k=vec4(k.rgb*k.a,g);}`;
const FP=`#version 300 es
precision highp float;in vec4 k;in vec2 v;out vec4 o;void main(){float x=max(abs(v.x)-k.a,0.);float d=x*x+v.y*v.y;float t=mix(1.,smoothstep(-k.a-1.,k.a+1.,v.x),min(k.a,1.));o=vec4(k.rgb*exp(-d*3.2)*t*2.2,0.);}`;
/* الشروق: شمس الشعار في مكانها من القوس. سلّم ألوان واحد على حسب البعد عنها، خلط بالدرجات مو جمع أضواء، فيبقى مشبعًا */
const FD=HD+`uniform vec2 R,C;uniform float RP,T,A,SX,SN,OA,X,K,NI,GO,EX,ZF,SF;
vec3 L(vec3 c){return -log(1.-min(pow(c,vec3(2.2)),vec3(.985)))/EX;}
vec3 lad(float e){vec3 c=mix(vec3(1.,.965,.886),vec3(1.,.843,.588),smoothstep(0.,.16,e));c=mix(c,vec3(1.,.624,.525),smoothstep(.16,.40,e));c=mix(c,vec3(.851,.337,.722),smoothstep(.40,.66,e));c=mix(c,vec3(.482,.271,1.),smoothstep(.66,.98,e));c=mix(c,vec3(.227,.122,.627),smoothstep(.98,1.5,e));return mix(c,vec3(.078,.051,.22),smoothstep(1.5,2.3,e));}
vec3 gnd(float q){vec3 c=mix(vec3(.416,.247,.878),vec3(.192,.118,.51),smoothstep(0.,42.,q));c=mix(c,vec3(.102,.067,.286),smoothstep(42.,140.,q));c=mix(c,vec3(.059,.039,.169),smoothstep(140.,300.,q));return mix(c,vec3(.043,.031,.133),smoothstep(300.,460.,q));}
void main(){vec2 f=gl_FragCoord.xy;vec2 c=vec2(C.x,C.y-RP);float h=(length(f-c)-RP)/X,hz=h/ZF;float sx=(SX-C.x);vec2 s=vec2(SX,c.y+sqrt(max(RP*RP-sx*sx,0.))+SN*X);vec2 q=(f-s)/X/ZF;float ds=length(q),ax=q.x;float hp=max(hz,0.);
 float e1=.86*(1.35*pow(hp/150.,.62)+.62*(sqrt(ax*ax+4900.)-40.)/195.),e2=pow(max(ds-16.,0.)/118.,.8);float e=pow(pow(max(e1,.001),-4.)+pow(max(e2,.001),-4.),-.25);e*=pow(1./clamp(A,.05,1.),.55);e=max(e,SF)+SF*.25*exp(-e*e);
 vec3 ng=vec3(.043,.031,.133);vec3 sky=L(mix(ng,lad(e),smoothstep(.0,.55,A)));
 float sun=GO;sky+=L(vec3(1.,.878,.627))*(smoothstep(19.6,18.,ds)*7.+exp(-max(ds-19.,0.)/9.)*.9)*sun;
 {vec2 u=f/X/25.;vec2 i=floor(u);float m=h21(i+4.);if(m>.60){vec2 cc=.2+.6*vec2(h21(i+9.),h21(i+23.));float dd=length(fract(u)-cc)*25.;sky+=K*vec3(.85,.8,1.)*(.10+.75*pow(h21(i+31.),4.))*exp(-dd*dd*1.7)*clamp((hp-14.)/60.,0.,1.)*(1.-.8*exp(-ds/170.)*sun)*(.85+.15*sin(T*1.6+m*50.));}}
 float z=max(-h,0.);vec3 g=L(gnd(z))*(.03+.97*A);g+=L(vec3(1.,.804,.478))*exp(-z/16.)*exp(-ax*ax/4900.)*.75*A*sun;
 float up=smoothstep(-.6,.6,h);vec3 col=mix(g,sky,up);
 float rim=exp(-pow(h/1.25,2.)),halo=exp(-abs(h)/7.)*.32;float day=.32+.95*exp(-ax*ax/14400.),nt=1.1*exp(-ax*ax/7225.)+.10*exp(-pow((f.x-C.x)/X/170./ZF,2.));float fall=mix(nt*NI,day,A);
 col+=vec3(1.,.97,1.)*rim*fall*1.3+L(vec3(.659,.518,1.))*halo*fall;col+=NI*(1.-A)*L(vec3(1.,.804,.478))*exp(-abs(h)/10.)*exp(-ax*ax/2116.)*.6;
 o=vec4(col*OA,OA);}`;
const FB=HD+`uniform sampler2D A;uniform vec2 D;uniform float B;vec3 s(vec2 u){vec3 c=texture(A,u).rgb;if(B>0.){float l=max(c.r,max(c.g,c.b));c*=smoothstep(.6,2.6,l);c=min(c,vec3(14.));}return c;}
void main(){vec3 c=s(uv)*4.;c+=s(uv+D)+s(uv-D)+s(uv+vec2(D.x,-D.y))+s(uv+vec2(-D.x,D.y));o=vec4(c/8.,1);}`;
const FU=HD+`uniform sampler2D A;uniform vec2 D;void main(){vec3 c=texture(A,uv+vec2(-D.x*2.,0)).rgb+texture(A,uv+vec2(D.x*2.,0)).rgb+texture(A,uv+vec2(0,D.y*2.)).rgb+texture(A,uv+vec2(0,-D.y*2.)).rgb;c+=2.*(texture(A,uv+D).rgb+texture(A,uv-D).rgb+texture(A,uv+vec2(D.x,-D.y)).rgb+texture(A,uv+vec2(-D.x,D.y)).rgb);o=vec4(c/12.,1);}`;
const FC=HD+`uniform sampler2D A,B1,B2;uniform vec2 R,C;uniform float T,BS,FL,PW,EX,CA,SH,FT;
void main(){vec2 u=uv;vec4 a=texture(A,u);if(CA>0.){vec2 e=(u-.5)*CA;a.r=texture(A,u+e).r;a.b=texture(A,u-e).b;}
 vec3 bl=texture(B1,u).rgb;vec3 fl=vec3(0);if(FL>0.){float j=h21(gl_FragCoord.xy)-.5;for(int i=1;i<11;i++){float k=(float(i)+j)*.6,x=k*k*.011;fl+=(texture(B2,u+vec2(x,0)).rgb+texture(B2,u-vec2(x,0)).rgb)*exp(-k*.42)*.6;}fl*=mix(vec3(.62,.50,1.),vec3(1.,.62,.36),FT)*.30;}
 float sh=SH>0.?mix(.03,1.,smoothstep(.90,1.12,length(gl_FragCoord.xy-C)/SH)):1.;   /* الظل يبقى أسود تحت الوهج */
 vec3 c=(a.rgb+(bl*BS+fl*FL)*sh)*EX;c=vec3(1.)-exp(-c);c=pow(c,vec3(1./2.2));float al=a.a;c+=(h21(gl_FragCoord.xy+fract(T)*61.)-.5)*.016*max(al,.0);o=vec4(max(c,0.)*PW,al*PW);}`;
/* الزجاج */
const VG=`#version 300 es
layout(location=0) in vec4 a;layout(location=1) in vec4 b;layout(location=2) in vec4 c;`+OR+`uniform float MP;out vec2 uv;out vec4 v;out float hr;
void main(){if(MP>.5){gl_Position=vec4(a.xy/Rv*2.-1.,0,1);gl_Position.y*=-1.;v=vec4(b.x,c.x*17.,0,0);return;}
 float k=(T-b.x)/b.y,kb=b.w>.88?.66:.36+.20*b.z;if(b.y<=0.||k<=0.||k>kb+.24){gl_Position=vec4(9,9,0,1);return;}float q=ek(k);vec2 o=(a.xy-a.zw);float ax=b.w*6.283,ph=(b.z-.35)*17.*q;vec2 n=vec2(cos(ax),sin(ax));o+=n*dot(o,n)*(cos(ph)-1.);o=rot(o,(b.w-.5)*9.*q);
 vec4 P=orb(a.zw,k,b.z,b.w);hr=length(P.xy-Cc);vec2 s=P.xy+o*P.z;gl_Position=vec4(s/Rv*2.-1.,0,1);gl_Position.y*=-1.;uv=a.xy;vec2 w=Cc-a.zw;float sd=dot(a.xy-a.zw,w/(length(w)+1.))/40.;v=vec4(clamp((k-kb+.20+.16*sd)/.40,0.,1.),cos(ph),c.x,P.z);}`;
const FG=HD+PG.replace('uniform highp','uniform highp')+`uniform vec2 Rv;uniform float MP;in vec4 v;in float hr;out float dm;
void main(){if(MP>.5){o=vec4(v.xy,0,1);return;}vec2 u=uv/Rv;if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)discard;float nn=n3(vec3(uv*.13,1.)),er=v.x*1.25-.12;float e=nn-er+.12*v.z*(1.-v.x);if(e<0.)discard;
 vec3 c=tint(lin(textureLod(L0,u,0.).rgb),hr);float f=abs(v.y);c*=.55+.9*f;c+=LT*vec3(1.,.62,.34)*(.20*pow(1.-abs(v.y-.55),14.)+.06*(1.-smoothstep(0.,.10,v.z)))*exp(-hr*.005)*1.6;
 c+=vec3(1.,.42,.13)*.7*smoothstep(.07,0.,e)*smoothstep(.02,.2,v.x)*smoothstep(.55,.22,v.x)*min(1.,LT*1.6);o=vec4(c,1.);}`.replace('out float dm;','');
/* الحروف والرمل والحبيبات */
const VQ=`#version 300 es
in vec2 p;layout(location=1) in vec4 a;layout(location=2) in vec4 b;layout(location=3) in vec4 c;`+OR+PG+`uniform vec2 HC;uniform float HU,HV,HA,DN;out vec2 uv;out vec4 v;out vec4 k4;flat out vec3 fc3;
vec2 sc;vec4 at(float k,vec2 B,vec2 S,float g,vec2 cr,out vec2 rg){float q=ek(clamp(k,0.,1.));vec4 A=orb(S,k,b.z,c.w);vec2 o=(B-S)+cr;float ph=(b.z-.4)*11.*q,ax=c.w*6.283;vec2 n=vec2(cos(ax),sin(ax));o+=n*dot(o,n)*(cos(ph)-1.);o=rot(o,(c.w-.5)*10.*q);rg=A.xy+o*A.z;if(c.y>1.5)rg=mix(B+cr,rg,smoothstep(0.,.16,k));vec4 G=orb(B,k,c.z,.0);return vec4(mix(rg,G.xy,g),A.z,G.w);}
void main(){float ty=c.y;vec2 B=a.xy,S=a.zw;float sz=c.x;if(ty>1.5){B=HC+B*HU;S=HC+S*HU;sz*=HU;}else if(ty>2.5)return;
 if(ty>.7&&ty<1.5){if(c.z>DN){gl_Position=vec4(9,9,0,1);return;}sz/=sqrt(DN);}
 float k=(T-b.x)/b.y;if(ty>1.5?(k>=1.||HA<=0.):(k<=0.||k>=1.)){gl_Position=vec4(9,9,0,1);return;}if(ty>.5&&ty<1.5&&k<b.w){gl_Position=vec4(9,9,0,1);return;}
 float g=smoothstep(b.w,b.w+.18,k);if(ty>.5&&ty<1.5)g=max(g,.0);vec2 cr=p*sz*.5,rg,rt;vec4 P=at(k,B,S,g,vec2(0),rg),Q=at(k-.075/b.y,B,S,g,vec2(0),rt);vec2 d=P.xy-Q.xy;float L=max(length(d),.001);d/=L;vec2 nn=vec2(-d.y,d.x);
 float w=mix(sz*.62,(.62+.62*c.z)*max(1.,sz*.30),smoothstep(0.,.22,k-b.w*.9))*mix(1.,P.z,.6);L=min(L,60.);vec2 st=P.xy+d*(p.x>0.?w:-L-w)+nn*w*p.y;vec2 rr;at(k,B,S,g,cr,rr);
 float m=ty>.5&&ty<1.5?1.:g;vec2 s=mix(rr,st,m);gl_Position=vec4(s/Rv*2.-1.,0,1);gl_Position.y*=-1.;
 uv=ty>1.5?a.xy+p*c.x*.5:B+cr;float hr=length(P.xy-Cc);vec3 q=ty>1.5?lin(vec3(.93,.90,1.)):tint(lin((ty<.25?textureLod(L1,a.xy/Rv,1.).rgb:ty<.75?textureLod(L2,a.xy/Rv,1.).rgb:textureLod(L0,a.xy/Rv,1.).rgb)),hr);
 float Rs=S1*2.6,heat=pow(clamp(1.-(hr-Rs)/(Rs*2.6),0.,1.),1.4)*min(1.,LT*1.4);float gl=max(q.r,max(q.g,q.b));q=q*(1.+2.4*g*LT)/(1.+2.2*max(gl*(1.+2.4*LT)-.75,0.)*g)+mix(vec3(.016,.010,.026),vec3(.030,.016,.007),WM)*g*LT;q=mix(q,vec3(1.,.55,.22)*(.35+2.2*min(gl,1.)+.5*heat),heat);fc3=q;
 v=vec4(p,m,L/(2.*w));if(ty>1.5)fc3*=HV;k4=vec4(ty,min(1.,(1.-k)*5.)*(ty>1.5&&k<.2?1.:smoothstep(Rs*.72,Rs*1.08,hr)),hr,ty>1.5?HA:1.);}`;
const FQ=HD+PG+`uniform vec2 Rv,NW;uniform sampler2D LN;uniform float HV;in vec4 v;in vec4 k4;flat in vec3 fc3;
void main(){vec3 c;float a;if(v.z<.999){vec3 q;if(k4.x>1.5){vec4 t=texture(LN,uv/NW+.5);a=t.a;q=lin(t.rgb/max(t.a,.01))*HV;}
  else{vec2 u=uv/Rv;vec3 x,y;if(k4.x<.25){x=textureLod(L1,u,0.).rgb;y=textureLod(L2,u,0.).rgb;}else{x=textureLod(L2,u,0.).rgb;y=textureLod(L0,u,0.).rgb;}vec3 z=abs(x-y);a=smoothstep(.05,.26,max(z.r,max(z.g,z.b)));q=tint(lin(x),k4.z);}c=q;}
 else{a=0.;c=vec3(0);}
 float x=v.x*(1.+v.w)-v.w,dx=v.x>0.?max(v.x*(1.+v.w)-v.w,0.):max(-v.x*(1.+v.w)-v.w,0.);float l=exp(-(dx*dx+v.y*v.y)*2.6)*mix(1.,smoothstep(-1.,1.,v.x),min(v.w,1.))*min(1.,2.2/(1.+v.w*.35));
 vec3 s=fc3*l*1.25;o=vec4((c*a*(1.-v.z)+s*v.z),a*(1.-v.z)+l*v.z*.35)*k4.y*k4.w;}`;
function glStage(cv,lite){const g=cv.getContext('webgl2',{alpha:true,premultipliedAlpha:true,antialias:false,powerPreference:'high-performance'});if(!g)return null;
 const hf=g.getExtension('EXT_color_buffer_float')||g.getExtension('EXT_color_buffer_half_float');g.getExtension('OES_texture_float_linear');
 const par=g.getExtension('KHR_parallel_shader_compile');const sh=(t,s)=>{const x=g.createShader(t);g.shaderSource(x,s);g.compileShader(x);return x},PR=[];
 const mk=(v,f)=>{const P=g.createProgram(),a=sh(35633,v),b=sh(35632,f);g.attachShader(P,a);g.attachShader(P,b);g.bindAttribLocation(P,0,'p');g.bindAttribLocation(P,1,'a');g.bindAttribLocation(P,2,'b');g.bindAttribLocation(P,3,'c');g.linkProgram(P);const o={P,z:{},ok(){if(o.k)return 1;if(!g.getProgramParameter(P,35714)){throw Error('gw '+(g.getShaderInfoLog(b)||g.getShaderInfoLog(a)||g.getProgramInfoLog(P)))}return o.k=1},use(u){o.ok();g.useProgram(P);for(const k in u){const l=k in o.z?o.z[k]:(o.z[k]=g.getUniformLocation(P,k)),v=u[k];if(l)if(v.length===2)g.uniform2f(l,v[0],v[1]);else g.uniform1f(l,v)}},tex(n,i,t){g.activeTexture(33984+i);g.bindTexture(3553,t);const l=n in o.z?o.z[n]:(o.z[n]=g.getUniformLocation(P,n));g.uniform1i(l,i)}};PR.push(o);return o};
 const H=mk(VS,FH),PA=mk(VP,FP),DW=mk(VS,FD),DN=mk(VS,FB),UP=mk(VS,FU),CM=mk(VS,FC),GG=mk(VG,FG),GQ=mk(VQ,FQ);
 const vq=g.createVertexArray();g.bindVertexArray(vq);const qb=g.createBuffer();g.bindBuffer(34962,qb);g.bufferData(34962,new Float32Array([-1,-1,3,-1,-1,3]),35044);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,5126,false,0,0);
 const vp=g.createVertexArray();g.bindVertexArray(vp);const sb=g.createBuffer();g.bindBuffer(34962,sb);g.bufferData(34962,new Float32Array([-1,-1,1,-1,-1,1,1,1]),35044);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,5126,false,0,0);const ib=g.createBuffer();g.bindBuffer(34962,ib);for(let i=1;i<4;i++){g.enableVertexAttribArray(i);g.vertexAttribPointer(i,4,5126,false,48,(i-1)*16);g.vertexAttribDivisor(i,1)}
 const tx=(w,h,a)=>{const t=g.createTexture();g.bindTexture(3553,t);g.texImage2D(3553,0,33325,w,h,0,6403,5126,a);par4(9729);return t},par4=f=>{for(const[k,v]of[[10242,33071],[10243,33071],[10240,f],[10241,f]])g.texParameteri(3553,k,v)};
 const L=lut(),LU=tx(NX,NY,L.U),LF=tx(NX,1,L.F);let W=0,Hh=0,q=0,F=[],np=0,sl=[],src=null,LV=lite?3:4;
 const fbo=(w,h)=>{const t=g.createTexture();g.bindTexture(3553,t);if(hf)g.texImage2D(3553,0,34842,w,h,0,6408,5131,null);else g.texImage2D(3553,0,32856,w,h,0,6408,5121,null);par4(9729);const f=g.createFramebuffer();g.bindFramebuffer(36160,f);g.framebufferTexture2D(36160,36064,3553,t,0);return{t,f,w,h}};
 const size=(w,h)=>{F.forEach(x=>{g.deleteTexture(x.t);g.deleteFramebuffer(x.f)});F=[fbo(w,h)];let a=w>>1,b=h>>1;for(let i=0;i<=LV;i++){a=Math.max(2,a>>(i?1:1));b=Math.max(2,b>>(i?1:1));F.push(fbo(a,b))}};
 const tri=()=>{g.bindVertexArray(vq);g.drawArrays(4,0,3)},to=x=>{g.bindFramebuffer(36160,x?x.f:null);g.viewport(0,0,x?x.w:W,x?x.h:Hh)};
 
 /* الصفحة على الكرت: خريطة مواعيد الانفلات لكل بكسل، ثم الزجاج والحبيبات */
 let PM=null;const vz=g.createVertexArray(),zb=g.createBuffer();g.bindVertexArray(vz);g.bindBuffer(34962,zb);for(let i=0;i<3;i++){g.enableVertexAttribArray(i);g.vertexAttribPointer(i,4,5126,false,48,i*16)}
 const vk=g.createVertexArray(),kb=g.createBuffer();g.bindVertexArray(vk);g.bindBuffer(34962,sb);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,5126,false,0,0);g.bindBuffer(34962,kb);for(let i=1;i<4;i++){g.enableVertexAttribArray(i);g.vertexAttribPointer(i,4,5126,false,48,(i-1)*16);g.vertexAttribDivisor(i,1)}
 const im=(c,mip)=>{const t=g.createTexture();g.bindTexture(3553,t);g.pixelStorei(37441,0);g.texImage2D(3553,0,6408,6408,5121,c);par4(9729);if(mip){g.generateMipmap(3553);g.texParameteri(3553,10241,9987)}return t};
 const setPage=(sh,M,W1,H1)=>{if(PM){[PM.a,PM.b,PM.c2,PM.tm,PM.tg].forEach(t=>g.deleteTexture(t))}g.bindVertexArray(null);const a=im(sh.base,1),b=im(sh.full,1),c2=im(sh.art,1);const mw=Math.round(W1*1.5),mh=Math.round(H1*1.5),tm=(g.activeTexture(33991),g.createTexture());g.bindTexture(3553,tm);g.texImage2D(3553,0,33327,mw,mh,0,33319,5131,null);par4(9728);const f=g.createFramebuffer();g.bindFramebuffer(36160,f);g.framebufferTexture2D(36160,36064,3553,tm,0);g.viewport(0,0,mw,mh);g.clearColor(M.fill,99,0,1);g.clear(16384);g.clearColor(0,0,0,0);g.disable(3042);
  g.bindBuffer(34962,zb);g.bufferData(34962,M.v,35044);GG.use({Rv:[W1,H1],MP:1});g.bindVertexArray(vz);g.drawArrays(4,0,M.v.length/12);g.deleteFramebuffer(f);g.bindTexture(3553,null);
  const tg=g.createTexture();g.bindTexture(3553,tg);g.texImage2D(3553,0,33328,M.gw,M.gh,0,33319,5126,M.tf);par4(9728);g.bindTexture(3553,null);g.activeTexture(33984);g.bindBuffer(34962,kb);const n0=M.f.length/12,ix=Array.from({length:n0},(_,i)=>i).sort((p,q)=>M.f[p*12+4]-M.f[q*12+4]),fs=new Float32Array(M.f.length),st=new Float32Array(n0),en=new Float32Array(n0);let mx=-1e9;ix.forEach((s,i)=>{fs.set(M.f.subarray(s*12,s*12+12),i*12);st[i]=M.f[s*12+4];mx=Math.max(mx,st[i]+M.f[s*12+5]);en[i]=mx});g.bufferData(34962,fs,35044);PM={a,b,c2,tm,tg,n:M.nv,m:n0,n0,f:fs,st,en}};
 const bs=(a,v)=>{let l=0,h=a.length;while(l<h){const m=l+h>>1;a[m]>v?h=m:l=m+1}return l},span=(i,n)=>{if(n<1)return;g.bindBuffer(34962,kb);for(let k=1;k<4;k++)g.vertexAttribPointer(k,4,5126,false,48,i*48+(k-1)*16);g.drawArraysInstanced(5,0,4,n)};let DS=1;
 return{gl:1,hf:!!hf,page:setPage,noPage(){PM=null},name(c,nw,nh,F){const t=im(c,1);PM.nm={t,w:nw,h:nh};const a=new Float32Array(PM.f.length+F.length);a.set(PM.f);a.set(F,PM.f.length);g.bindBuffer(34962,kb);g.bufferData(34962,a,35044);PM.m=a.length/12},ready(){return !par||PR.every(o=>g.getProgramParameter(o.P,par.COMPLETION_STATUS_KHR))},
  parts(a,y){src=a;np=a.length/12},
  draw(o,w1,h1,dt){const Dp=Math.min(devicePixelRatio||1,3);if(!q)q=Math.min(Dp,Math.sqrt((window.GW.qm||(lite?.5e6:1.15e6))/(w1*h1)));
   if(dt>0&&dt<400){sl.push(dt);if(sl.length>12){sl.sort((a,b)=>a-b);if(sl[6]>29&&window.GW.at==null){if(q>.6)q=Math.max(.55,q*.8);else DS=Math.max(.3,DS*.6)}sl=[]}}
   const w=Math.round(w1*q),h=Math.round(h1*q);if(w!==W||h!==Hh){W=cv.width=w;Hh=cv.height=h;size(w,h)}
   const X=q,R=[w,h],Y=y=>h-y*X;to(F[0]);g.disable(3042);
   if(o.D){const d=o.D;DW.use({R,C:[d.x*X,Y(d.y)],RP:d.r*X,T:o.T,A:d.a,SX:d.sx*X,SN:d.sn,GO:d.g,NI:d.n,SF:d.f||0,OA:d.o,X,K:d.k,EX:o.EX||1,ZF:clamp(w1/390,1,1.9)});tri()}
   else{H.use({R,C:[o.x*X,Y(o.y)],S:Math.max(.02,o.s*X),T:o.TH==null?o.T:o.TH,I:o.I,RO:o.RO,Q:o.Q,K:o.K,G:o.G,VL:o.VL,VR:o.VR,Z:1,HT:o.HT,WA:o.WA*X,PT:o.PT,SR:o.SR,SP:[o.sx*X,Y(o.sy)],W:o.sw*X});H.tex('LU',0,LU);H.tex('LF',1,LF);const pv={Rv:[w1,h1],Cc:[o.x,o.y],E:o.E||0,EX:o.EX||1,SA:o.SA||0,WM:o.WM||0,DM:o.DM==null?1:o.DM,LT:o.LT||0,LR:Math.max(60,9*BC*(o.s||0)),T:o.T};const on=PM&&o.PG;H.use({PGE:on?1:0});if(on){{const{T:_t,...pq}=pv;H.use({...pq,TP:o.T,X,TW:o.TW||0,RP:o.WA||0,PU:o.PU||0})}H.tex('L0',2,PM.a);H.tex('L1',3,PM.b);H.tex('L2',6,PM.c2);H.tex('TM',4,PM.tm);H.tex('TG',5,PM.tg)}tri();
    if(on){const u={...pv,S1:o.s,I:o.I,RO:o.RO,LFT:o.LFT==null?1:o.LFT,MP:0};g.enable(3042);g.blendFunc(1,771);GG.use(u);GG.tex('L0',2,PM.a);g.bindVertexArray(vz);g.drawArrays(4,0,PM.n);GQ.use({...u,DN:DS,HC:o.HC||[0,0],HU:o.HU||1,HA:o.HA||0,HV:o.HV==null?1:o.HV,NW:PM.nm?[PM.nm.w,PM.nm.h]:[1,1]});GQ.tex('L0',2,PM.a);GQ.tex('L1',3,PM.b);GQ.tex('L2',6,PM.c2);if(PM.nm)GQ.tex('LN',4,PM.nm.t);g.bindVertexArray(vk);{const i0=bs(PM.en,o.T),i1=bs(PM.st,o.T);span(i0,i1-i0);if(PM.nm&&o.HA)span(PM.n0,PM.m-PM.n0)}g.disable(3042)}}
   if(np&&o.P){if(src){const a=new Float32Array(src);for(let i=0;i<a.length;i+=12){a[i]*=1;a[i+1]*=1}g.bindBuffer(34962,ib);g.bufferData(34962,a,35044);src=null}
    /* المواضع بوحدات الصفحة، وتتحول هنا إلى بكسلات */
    g.enable(3042);g.blendFunc(1,1);PA.use({R:[w1,h1],C:[o.x,h1-o.y],T:o.T,E:o.E||0,M:o.M||0,X:1});g.bindVertexArray(vp);g.drawArraysInstanced(5,0,4,np);g.disable(3042)}
   let a=F[0];for(let i=1;i<F.length;i++){to(F[i]);DN.use({D:[.5/a.w*(i===1?2:1),.5/a.h*(i===1?2:1)],B:i===1?1:0});DN.tex('A',0,a.t);tri();a=F[i]}
   g.enable(3042);g.blendFunc(1,1);for(let i=F.length-1;i>1;i--){to(F[i-1]);UP.use({D:[.5/F[i].w,.5/F[i].h]});UP.tex('A',0,F[i].t);tri()}g.disable(3042);
   to(null);CM.use({R,C:[o.x*X,Y(o.y)],SH:o.D||!o.s?0:o.s*BC*X,T:o.T,BS:o.BS,FL:o.FL,PW:o.PW,EX:o.EX||1,CA:o.CA||0,FT:o.FT||0});CM.tex('A',0,F[0].t);CM.tex('B1',1,F[1].t);CM.tex('B2',2,F[Math.min(4,F.length-1)].t);tri()},
  q:()=>q,end(){const x=g.getExtension('WEBGL_lose_context');x&&x.loseContext()}}}
/* ---- تصوير الصفحة: الشاشة كما هي الآن تصير صورة يقرأها كرت الشاشة. نسختان: كاملة، وبلا كلام ولا رسوم ---- */
const TX={fc:null,url:{},d2u(b){return new Promise((k,x)=>{const f=new FileReader();f.onload=()=>k(f.result);f.onerror=x;f.readAsDataURL(b)})},
 get(u){return TX.url[u]||(TX.url[u]=fetch(u).then(r=>r.ok?r.blob():Promise.reject(r.status)).then(TX.d2u).catch(()=>'data:,'))},
 /* الأنماط والخطوط مرة واحدة، قبل الصفر */
 css(){return TX.fc||(TX.fc=(async()=>{let o='',F=[];for(const s of document.styleSheets){let R;try{R=s.cssRules}catch(e){continue}const base=s.href||location.href;const Q=[...R];for(let qi=0;qi<Q.length;qi++){const r=Q[qi];if(r.type===4){/* سفاري يصوّر الصفحة كأن عرض الشاشة صفر، فنحسم شروط المقاس قبل التصوير */if(matchMedia(r.conditionText||r.media.mediaText).matches)Q.splice(qi+1,0,...r.cssRules);continue}if(r.type===5){const fam=r.style.getPropertyValue('font-family').replace(/['"]/g,''),ur=r.style.getPropertyValue('unicode-range');const m=(r.style.getPropertyValue('src')||r.cssText).match(/url\(["']?([^"')]+)/);if(m&&/cairo|plex.*arab|gw|uthman/i.test(fam+m[1])&&!/symbols|cyr|latin-ext/i.test(m[1]))F.push([r,m[1].startsWith('data:')?m[1]:new URL(m[1],base).href,fam,ur])}else if(r.type!==7)o+=r.cssText+'\n'}}
   const L=await Promise.all(F.map(async f=>`@font-face{font-family:"${f[2]}";font-weight:${f[0].style.getPropertyValue('font-weight')||400};${f[3]?`unicode-range:${f[3]};`:''}src:url(${f[1].startsWith('data:')?f[1]:await TX.get(f[1])})}`));return L.join('')+o})())},
 wk(){return/apple/i.test(navigator.vendor)},
 /* وحدات الشاشة تصير بكسل، للسبب نفسه */
 px(c,W,H){return TX.pc&&TX.pc[0]===c&&TX.pc[1]===W&&TX.pc[2]===H?TX.pc[3]:(TX.pc=[c,W,H,c.replace(/url\([^)]*\)|(-?\d*\.?\d+)[dsl]?v(w|h|min|max)\b/g,(m,n,u)=>n===undefined?m:(n*(u==='w'?W:u==='h'?H:u==='min'?Math.min(W,H):Math.max(W,H))/100).toFixed(3)+'px')])[3]},
 /* شاهد لكل رسمة ظاهرة: ألمع نقاطها، نقارن بها اللقطة. سفاري يرسم اللقطة أحيانًا قبل ما تجهز الصور اللي داخلها */
 wit(e,r,W,H){try{const l=Math.max(0,r.left),t=Math.max(0,r.top),x1=Math.min(W,r.right),y1=Math.min(H,r.bottom);if(x1-l<60||y1-t<60)return null;const ew=e.width||1,nw=e.naturalWidth||ew,nh=e.naturalHeight||e.height;if(Math.abs(nw/nh/(r.width/r.height)-1)>.06)return null;
  const n=36,c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(e,(l-r.left)/r.width*nw,(t-r.top)/r.height*nh,(x1-l)/r.width*nw,(y1-t)/r.height*nh,0,0,n,n);const d=g.getImageData(0,0,n,n).data,S=[];for(let i=0;i<n*n;i++)if(d[i*4+3]>240)S.push([d[i*4]+d[i*4+1]+d[i*4+2],i]);if(S.length<60)return null;S.sort((a,b)=>b[0]-a[0]);if(S[0][0]-S[S.length-1][0]<90)return null;
  return{e,r,b:[l,t,x1-l,y1-t],n,p:S.slice(0,48).map(q=>[q[1],d[q[1]*4],d[q[1]*4+1],d[q[1]*4+2]])}}catch(x){return null}},
 has(c,w,sc){const t=document.createElement('canvas');t.width=t.height=w.n;const g=t.getContext('2d',{willReadFrequently:true});g.drawImage(c,w.b[0]*sc,w.b[1]*sc,w.b[2]*sc,w.b[3]*sc,0,0,w.n,w.n);const d=g.getImageData(0,0,w.n,w.n).data;let k=0;for(const q of w.p)if(Math.abs(d[q[0]*4]-q[1])+Math.abs(d[q[0]*4+1]-q[2])+Math.abs(d[q[0]*4+2]-q[3])<130)k++;return k>=w.p.length*.4},
 /* ولو ما جهزت أبدًا: نرسمها فوق اللقطة بأيدينا، ويبقى الكلام فوقها */
 mend(o,w,sc){const b=w.b.map(v=>Math.round(v*sc)),box=w.e.closest('.kf,.card,button')||w.e,R=box.getBoundingClientRect(),q=Math.min(60,parseFloat(getComputedStyle(box).borderTopLeftRadius)||0)*sc,put=c=>{const g=c.getContext('2d');g.save();g.beginPath();const X=R.left*sc,Y=R.top*sc,Z=R.width*sc,V=R.height*sc;g.moveTo(X+q,Y);g.arcTo(X+Z,Y,X+Z,Y+V,q);g.arcTo(X+Z,Y+V,X,Y+V,q);g.arcTo(X,Y+V,X,Y,q);g.arcTo(X,Y,X+Z,Y,q);g.clip();g.drawImage(w.e,w.r.left*sc,w.r.top*sc,w.r.width*sc,w.r.height*sc);g.restore()};
  const rd=c=>c.getContext('2d').getImageData(...b),F=o.full&&rd(o.full),B=o.base&&rd(o.base);for(const m of['art','full'])if(o[m]&&!TX.has(o[m],w,sc))put(o[m]);
  if(F&&B){const P=rd(o.full),f=F.data,z=B.data,p=P.data;for(let i=0;i<f.length;i+=4){const k=Math.min(1,(Math.abs(f[i]-z[i])+Math.abs(f[i+1]-z[i+1])+Math.abs(f[i+2]-z[i+2]))/90);if(k>.08)for(let j=0;j<3;j++)p[i+j]+=(f[i+j]-p[i+j])*k}o.full.getContext('2d').putImageData(P,b[0],b[1])}},
 async shot(root,W,H,sc,modes,q,ext,chk){const T1=performance.now();const css=TX.px(await TX.css(),innerWidth,innerHeight),jobs=[],wits=[],glow=[],wk=TX.wk(),ns='http://www.w3.org/1999/xhtml',sx=scrollX,sy=scrollY;
  const inl=(e,c,ps)=>{const cs=getComputedStyle(e,ps);for(const p of['background-image','mask-image','-webkit-mask-image','content']){const v=cs.getPropertyValue(p);if(v&&/url\("?(?!data:|#)/.test(v)&&!/url\("?[^")]*#/.test(v)){const us=[...v.matchAll(/url\("?([^")]+)"?\)/g)].map(m=>m[1]).filter(u=>!u.startsWith('data:'));jobs.push(Promise.all(us.map(TX.get)).then(ds=>{let x=v;us.forEach((u,i)=>x=x.split(u).join(ds[i]));if(ps){const id='gwx'+jobs.length+Math.random().toString(36).slice(2,6);c.setAttribute('data-'+id,'');extra+=`[data-${id}]${ps}{${p}:${x}!important}`}else c.style.setProperty(p,x,'important')}))}}};
  let extra='';
  const seen=r=>r.width>0&&r.height>0&&r.bottom>-60&&r.top<H+60&&r.right>-60&&r.left<W+60;
  const cl=(e)=>{if(e.nodeType===3)return document.createTextNode(e.data);if(e.nodeType!==1||/^(SCRIPT|STYLE|TEMPLATE|LINK|IFRAME|NOSCRIPT)$/.test(e.tagName)||e.dataset&&e.dataset.gw&&!root.dataset.gw||e.classList.contains('fw')&&root===document.body)return null;
   const svg=e instanceof SVGElement;if(svg){const n=e.cloneNode(true);n.querySelectorAll&&n.querySelectorAll('image').forEach(i=>{const h=i.getAttribute('href')||i.getAttributeNS('http://www.w3.org/1999/xlink','href');if(h&&!h.startsWith('data:'))jobs.push(TX.get(new URL(h,location.href).href).then(d=>i.setAttribute('href',d)))});return n}
   const cs=getComputedStyle(e);if(cs.display==='none')return null;const r=e.getBoundingClientRect(),n=e.cloneNode(false);
   const fixd=cs.position==='fixed'||cs.position==='sticky';
   if(cs.display!=='contents'&&!seen(r)&&!fixd&&e!==root&&!(cs.position==='static'&&r.height===0)){if(cs.position==='absolute')return null;n.style.setProperty('height',cs.height);n.style.setProperty('width',cs.width);n.style.setProperty('min-height','0');n.style.setProperty('visibility','hidden');n.style.setProperty('box-sizing',cs.boxSizing);if(cs.display==='inline')n.append(...[...e.childNodes].map(x=>x.nodeType===3?document.createTextNode(x.data):null).filter(Boolean));return n}
   if(e.tagName==='CANVAS'||e.tagName==='IMG'||e.tagName==='VIDEO'){const i=document.createElement('img');for(const a of e.attributes)if(!/^(src|srcset|sizes|loading|width|height)$/.test(a.name))i.setAttribute(a.name,a.value);let u='';if(e.tagName!=='VIDEO'){const w=TX.wit(e,r,W,H);w&&wits.push(w)}try{if(e.tagName==='CANVAS')u=e.width?e.toDataURL('image/webp',.92):'';else if(e.naturalWidth){if(/^data:/.test(e.currentSrc))u=e.currentSrc;else jobs.push(TX.get(e.currentSrc).then(d=>i.src=d))}}catch(x){}if(u)i.src=u;i.style.cssText+=`;width:${cs.width};height:${cs.height};box-sizing:${cs.boxSizing}`;if(e.tagName!=='IMG')for(const p of['position','top','left','right','bottom','z-index','display','margin','opacity','border-radius','mix-blend-mode','filter','transform','object-fit','max-width','mask-image','-webkit-mask-image','grid-area','align-self','justify-self'])i.style.setProperty(p,cs.getPropertyValue(p));i.setAttribute('data-gwim','');return i}
   if(e.tagName==='INPUT'){n.setAttribute('value',e.type==='checkbox'||e.type==='radio'?e.value:e.value);if(e.checked)n.setAttribute('checked','')}else if(e.tagName==='TEXTAREA'){n.textContent=e.value;return n}
   if(e.tagName==='DETAILS'&&e.open)n.setAttribute('open','');
   inl(e,n);inl(e,n,'::before');inl(e,n,'::after');if(cs.webkitBackgroundClip==='text'||cs.backgroundClip==='text')n.setAttribute('data-gwbc','');if(parseFloat(cs.opacity)<1)n.style.opacity=cs.opacity;if(cs.animationName!=='none')for(const p of['opacity','transform','translate','scale','clip-path','filter','visibility'])n.style.setProperty(p,cs.getPropertyValue(p),'important');
   /* الخط بمقاسه المحسوب: بعض قواعده ما ترجع كاملة من المتصفح */for(const p of['font-size','font-weight','line-height','font-family'])n.style.setProperty(p,cs.getPropertyValue(p));
   /* سفاري يزيح الظلال داخل اللقطة عن أصحابها: الحد الرفيع يصير إطارًا، ووهج اللمبات نرسمه بأيدينا، والباقي ينشال */
   if(wk&&cs.boxShadow!=='none'){n.style.setProperty('box-shadow','none','important');const L=cs.boxShadow.split(/,(?![^(]*\))/).map(x=>{const c=(x.match(/(rgba?|color)\([^)]*\)|#\w+/)||['#0000'])[0],m=x.replace(c,'').match(/-?[\d.]+(?=px)/g)||[];return{c,m:m.map(Number),i:/inset/.test(x)}}),b=L.find(x=>!x.m[0]&&!x.m[1]&&!x.m[2]&&x.m[3]>0&&x.m[3]<5);
    if(b){n.style.setProperty('outline',b.m[3]+'px solid '+b.c);n.style.setProperty('outline-offset',(b.i?-b.m[3]:0)+'px')}
    else if(r.width<26&&r.height<26&&r.width>3)L.forEach(x=>!x.i&&x.m[2]>4&&glow.push([r.left+r.width/2+x.m[0],r.top+r.height/2+x.m[1],r.width/2+x.m[3],x.m[2],x.c,+cs.opacity]))}
   if((cs.backdropFilter||cs.webkitBackdropFilter||'none')!=='none'){n.style.setProperty('backdrop-filter','none');n.style.setProperty('-webkit-backdrop-filter','none');const q=cs.backgroundColor,a=(q.match(/[,/]\s*(0?\.\d+)\)$/)||[])[1];if(a>=.8)n.style.setProperty('background-color',q.replace(/([,/]\s*)0?\.\d+\)$/,'$11)'),'important')}
   for(const k of e.childNodes){const c=cl(k);if(c)n.append(c)}
   if((e.scrollLeft||e.scrollTop)&&e!==document.body){const w=document.createElement('div');[...n.children].forEach(c=>{c.style.translate=`${-e.scrollLeft}px ${-e.scrollTop}px`})}
   if(fixd&&e!==root){const h=document.createElement(e.tagName);if(cs.position==='sticky'){h.style.cssText=`height:${r.height}px;visibility:hidden;margin:${cs.margin};padding:0;border:0`}n.style.setProperty('position','fixed','important');n.style.setProperty('inset','auto','important');n.style.setProperty('left',r.left+'px','important');n.style.setProperty('top',r.top+'px','important');n.style.setProperty('width',r.width+'px','important');n.style.setProperty('height',r.height+'px','important');n.style.setProperty('margin','0','important');n.style.setProperty('transform','none','important');n.style.setProperty('box-sizing','border-box','important');if(cs.position==='sticky'){const f=document.createDocumentFragment();f.append(n,h);return f}return n}
   return n};
  const isB=root===document.body,R=root.getBoundingClientRect(),body=cl(root);const Hm=document.createElement('html');for(const a of document.documentElement.attributes)Hm.setAttribute(a.name,a.value);Hm.classList.remove('gw-lk','gw-lz','gw-on');await Promise.all(jobs);
  {const have=new Set([...body.querySelectorAll('[id]')].map(e=>e.id)),need=new Set();[body,...body.querySelectorAll('*')].forEach(e=>{for(const a of e.attributes)for(const m of a.value.matchAll(/url\(["']?#([^"')]+)/g))if(!have.has(m[1]))need.add(m[1]);const h=e.tagName==='use'&&(e.getAttribute('href')||'');if(h&&h[0]==='#'&&!have.has(h.slice(1)))need.add(h.slice(1))});if(need.size){const g=document.createElementNS('http://www.w3.org/2000/svg','svg');g.setAttribute('width',0);g.setAttribute('height',0);g.style.position='absolute';need.forEach(i=>{const e=document.getElementById(i);e&&g.append(e.cloneNode(true))});body.prepend(g)}}
  const bw=isB?body:document.createElement('body');if(!isB)bw.append(body);bw.style.cssText+=`;position:absolute!important;left:${isB?-sx:0}px!important;top:${isB?-sy:0}px!important;width:${W}px!important;margin:0!important;overflow:visible!important;transform:none!important`;if(!isB)body.style.cssText+=`;position:absolute!important;left:0!important;top:0!important;width:${R.width}px!important;height:${R.height}px!important;opacity:1!important;visibility:visible!important`;
  Hm.append(bw);
  const bg=getComputedStyle(document.body),bh=getComputedStyle(document.documentElement);Hm.style.cssText+=`;display:block;position:relative;width:${W}px;height:${H}px;overflow:hidden;background-color:${!isB?'transparent':/, 0\)$/.test(bg.backgroundColor)?bh.backgroundColor:bg.backgroundColor}`;
  TX.ms=[performance.now()-T1|0];const xs=new XMLSerializer(),ser=xs.serializeToString(Hm).replace(/[\x00-\x08\x0b\x0c\x0e-\x1f]/g,'');const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');const at=[...document.documentElement.attributes].filter(a=>/^(class|data-|dir|lang)/.test(a.name)).map(a=>`${a.name}="${esc(a.value)}"`).join(' ');
  const OV='*,*::before,*::after{animation:none!important;transition:none!important;text-shadow:none!important;caret-color:transparent!important}';
  const TT='foreignObject *,foreignObject *::before,foreignObject *::after{color:transparent!important;-webkit-text-fill-color:transparent!important}::placeholder{color:transparent!important}[data-gwbc]{background-image:none!important}';const M={full:'',art:TT,base:'[data-gwbc]{background-image:none!important}foreignObject *,foreignObject *::before,foreignObject *::after{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}[data-gwim],foreignObject svg{visibility:hidden!important}::placeholder{color:transparent!important}'};
  const out={};for(const m of modes){const t9=performance.now(),s=`<svg xmlns="http://www.w3.org/2000/svg" ${at} width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" style="font-size:${getComputedStyle(document.documentElement).fontSize}"><foreignObject x="0" y="0" width="${W}" height="${H}"><style xmlns="${ns}">${esc(css+OV+extra+(ext||'')+(M[m]||''))}</style>${ser}</foreignObject></svg>`;
   const im=new Image();im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s);await im.decode();if(q)await new Promise(k=>setTimeout(k,m===modes[0]?q:30));TX.ms=(TX.ms||[]).concat(performance.now()-t9|0,s.length);const c=document.createElement('canvas');c.width=Math.round(W*sc);c.height=Math.round(H*sc);const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0,c.width,c.height);/* الصور داخل اللقطة أحيانًا تتأخر عن أول رسم */const bad=()=>chk?!chk(c):m!=='base'&&wits.some(w=>!w.no&&!TX.has(c,w,sc));let k=0;for(;k<(m==='full'?12:8)&&bad();k++){await new Promise(r=>setTimeout(r,70));x.clearRect(0,0,c.width,c.height);x.drawImage(im,0,0,c.width,c.height)}if(glow.length){x.save();x.scale(sc,sc);for(const[gx,gy,a,b,col,op]of glow){const R=a+b,g=x.createRadialGradient(gx,gy,0,gx,gy,R),e=clamp((a-b/2)/R);g.addColorStop(0,col);g.addColorStop(e,col);g.addColorStop(1,`rgba(${(col.match(/[\d.]+/g)||[0,0,0]).slice(0,3).join()},0)`);x.globalAlpha=.34*op;x.fillStyle=g;x.fillRect(gx-R,gy-R,2*R,2*R)}x.restore()}out[m]=c;TX.tries=(TX.tries||'')+m+k+' '}
  /* شي مغطى أصلًا ما نرسمه، إلا ساعة العدّ */if(!chk)for(const w of wits)if(w.e.closest('.kf')&&(out.full&&!TX.has(out.full,w,sc)||out.art&&!TX.has(out.art,w,sc))){TX.mend(out,w,sc);TX.tries+='mend '}
  return out}};
/* ---- مادة الصفحة: زجاج للبطاقات والخلفية، وحروف للكلام، ورمل للرسوم. كل قطعة لها وقت انفلات ---- */
const inv=c=>-Math.log(1-Math.min(Math.pow(c,2.2),.985));
/* tm(d,a,r): وقت انفلات نقطة تبعد d (0..1) بزاوية a */
function matter(sh,o){const{W,H,cx,cy,tm,lite,root}=o,life=(x,y)=>(o.life||1)*(1+1.75*Math.min(1.25,Math.hypot(x-cx,y-cy)/560)),R1=o.near==null?205:o.near,S=[],R=rng(o.seed||7),Rm=Math.max(Math.hypot(cx,cy),Math.hypot(W-cx,cy),Math.hypot(cx,H-cy),Math.hypot(W-cx,H-cy));
 const at=(x,y)=>{const dx=x-cx,dy=y-cy;return tm(Math.hypot(dx,dy)/Rm,Math.atan2(dy,dx))};
 /* زجاج: خلايا فورونوي، أصغر قرب الثقب */
 const G=(lite?50:Math.max(34,Math.sqrt(W*H/360)))*(o.gl||1),nx=Math.ceil(W/G)+2,ny=Math.ceil(H/G)+2,P=[];for(let j=-1;j<ny;j++)for(let i=-1;i<nx;i++)P.push([(i+.08+.84*R())*G,(j+.08+.84*R())*G]);
 const add=(x,y,near)=>{if(near.length<3)return;let ax=0,ay=0;near.forEach(p=>{ax+=p[0]/near.length;ay+=p[1]/near.length});const t=at(ax,ay)+.16*R(),L=life(ax,ay)*(.92+.22*R()),sd=R(),fl=R();const n=near.length;S.push({x:ax,y:ay,t,L,sd,fl,p:near})};
 const Nx=nx+1;P.forEach((p,k)=>{let g=[[p[0]-G*2,p[1]-G*2],[p[0]+G*2,p[1]-G*2],[p[0]+G*2,p[1]+G*2],[p[0]-G*2,p[1]+G*2]];const ci=k%Nx,cj=(k/Nx)|0;
  for(let j=cj-2;j<=cj+2;j++)for(let i=ci-2;i<=ci+2;i++){if(i<0||j<0||i>=Nx||j>ny||i===ci&&j===cj)continue;const q=P[j*Nx+i];if(!q)continue;const mx=(p[0]+q[0])/2,my=(p[1]+q[1])/2,vx=q[0]-p[0],vy=q[1]-p[1],o2=[];for(let a=0;a<g.length;a++){const A=g[a],B=g[(a+1)%g.length],da=(A[0]-mx)*vx+(A[1]-my)*vy,db=(B[0]-mx)*vx+(B[1]-my)*vy;if(da<=0)o2.push(A);if(da<0&&db>0||da>0&&db<0){const t=da/(da-db);o2.push([A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t])}}g=o2;if(g.length<3)break}
  if(g.length>2&&p[0]>-G&&p[1]>-G&&p[0]<W+G&&p[1]<H+G&&Math.hypot(p[0]-cx,p[1]-cy)>R1-G*.35*R())add(p[0],p[1],g)});
 /* رؤوس المثلثات: x y قطعة(x y) t L sd fl حافة */
 const v=[];for(const s of S)for(let i=0;i<s.p.length;i++){const a=s.p[i],b=s.p[(i+1)%s.p.length];for(const[q,e]of[[[s.x,s.y],1],[a,0],[b,0]])v.push(q[0],q[1],s.x,s.y,s.t,s.L,s.sd,s.fl,e,0,0,0)}
 const nv=v.length/12;
 /* الفرق بين النسختين هو الكلام والرسوم */
 const c=lite?5:Math.max(2.6,Math.sqrt(W*H/44000)),gw=Math.ceil(W/c),gh=Math.ceil(H/c),px=k=>{const e=document.createElement('canvas');e.width=gw*2;e.height=gh*2;const x=e.getContext('2d',{willReadFrequently:true});x.drawImage(sh[k],0,0,sh[k].width,sh[k].height,0,0,W/c*2,H/c*2);return x.getImageData(0,0,gw*2,gh*2).data},A=px('full'),Q=px('art'),B=px('base');
 const own=new Int32Array(gw*gh),ar=new Int32Array(gw*gh),U=[null];const mark=(x0,y0,x1,y1,u)=>{const own_=u.k?ar:own;const id=U.push(u)-1;for(let j=Math.max(0,Math.floor(y0/c));j<Math.min(gh,Math.ceil(y1/c));j++)for(let i=Math.max(0,Math.floor(x0/c));i<Math.min(gw,Math.ceil(x1/c));i++)own_[j*gw+i]=id};
 const vis=e=>{const r=e.getBoundingClientRect();return r.width>2&&r.height>2&&r.bottom>0&&r.top<H&&r.right>0&&r.left<W&&r};
 root.querySelectorAll('img,canvas,svg').forEach(e=>{if(e.closest('[data-gw]')&&!root.dataset.gw)return;const r=vis(e);if(!r)return;const big=r.width*r.height>5200;mark(r.left,r.top,r.right,r.bottom,{k:big?1:2,x:r.left+r.width/2,y:r.top+r.height/2,t:at(r.left+r.width/2,r.top+r.height/2),sd:R()})});
 const tw=document.createTreeWalker(root,4),rg=document.createRange();let n,cnt=0;while((n=tw.nextNode())&&cnt<900){if(!n.data.trim())continue;const e=n.parentElement;if(!e||/^(SCRIPT|STYLE|TEMPLATE)$/.test(e.tagName)||e.closest('[data-gw]')&&!root.dataset.gw)continue;const er=vis(e);if(!er)continue;const re=/\S+/g;let m;while((m=re.exec(n.data))){rg.setStart(n,m.index);rg.setEnd(n,m.index+m[0].length);const r=rg.getBoundingClientRect();if(r.width<1||r.bottom<0||r.top>H)continue;cnt++;/* الكلمة تنفك حروفًا، من الجهة الأقرب للثقب */
   const k=Math.max(1,Math.round(r.width/Math.max(7,r.height*.42))),w=r.width/k,wt=at(r.left+r.width/2,r.top+r.height/2),near=cx>r.left+r.width/2?k-1:0;for(let i=0;i<k;i++)mark(r.left+i*w,r.top-1,r.left+(i+1)*w,r.bottom+1,{k:0,x:r.left+(i+.5)*w,y:r.top+r.height/2,t:wt+.045*Math.abs(i-near),sd:R()})}}
 const F=[],tf=new Float32Array(gw*gh*2).fill(99),skip=o.skip,df=(P1,P2,i,j)=>{let d=0;for(let q=0;q<4;q++){const z=((j*2+(q>>1))*gw*2+i*2+(q&1))*4;d=Math.max(d,Math.abs(P1[z]-P2[z]),Math.abs(P1[z+1]-P2[z+1]),Math.abs(P1[z+2]-P2[z+2]))}return d};
 for(let j=0;j<gh;j++)for(let i=0;i<gw;i++){const x=(i+.5)*c,y=(j+.5)*c,z=(j*gw+i)*2;if(skip&&x>skip[0]&&x<skip[2]&&y>skip[1]&&y<skip[3]){tf[z]=tf[z+1]=o.skipT;continue}
   /* كلام: يطير حروفًا */if(df(A,Q,i,j)>12){let u=U[own[j*gw+i]];if(!u||u.k)u={x,y,t:at(x,y),sd:R()};const t=u.t-.16;tf[z]=t;F.push(x,y,u.x,u.y,t,life(u.x,u.y)*(.95+.14*u.sd),u.sd,.26+.2*u.sd,c,0,R(),u.sd*7.3%1)}
   /* رسوم: الكبير رمل من جهة الثقب، والأيقونة قطعة */if(df(Q,B,i,j)>9){const u=ar[j*gw+i]?U[ar[j*gw+i]]:0;if(u&&u.k===2){const t=u.t-.06;tf[z+1]=t;F.push(x,y,u.x,u.y,t,life(u.x,u.y)*(.95+.14*u.sd),u.sd,.3+.2*u.sd,c,.5,R(),u.sd)}else{const t=at(x,y)-.12+.14*R();tf[z+1]=t;F.push(x,y,x,y,t,life(x,y)*(.92+.16*R()),R(),.05,c,.5,R(),R()*.8)}}}
 /* حبيبات الزجاج: تركب القطعة ثم تنفصل عنها، والطرف القريب من الثقب قبل البعيد */
 const cg=lite?6:Math.max(3.4,Math.sqrt(W*H/24000)),cn=lite?4.2:Math.max(2.5,Math.sqrt(W*H/52000));
 for(const s of S){const n=s.p.length,nx=(cx-s.x)/(Math.hypot(cx-s.x,cy-s.y)+1),ny=(cy-s.y)/(Math.hypot(cx-s.x,cy-s.y)+1);let ae=0;for(let e=0;e<n;e++){const a=s.p[e],b=s.p[(e+1)%n];ae+=a[0]*b[1]-b[0]*a[1]}ae=Math.abs(ae)/2;const N=ae/(cg*cg);for(let i=0;i<N;i++){const e=(R()*n)|0,a=s.p[e],b=s.p[(e+1)%n],m=Math.sqrt(R()),q=R(),x=s.x+(a[0]+(b[0]-a[0])*q-s.x)*m,y=s.y+(a[1]+(b[1]-a[1])*q-s.y)*m;if(x<0||y<0||x>W||y>H)continue;const sd=((x-s.x)*nx+(y-s.y)*ny)/G;F.push(x,y,s.x,s.y,s.t,life(x,y)*(.84+.34*R()),s.sd,clamp(.24-.26*sd+.18*R(),.02,.6),cg,1,R(),s.fl)}}
 /* الرمل القريب: كل خلية حبة، وتنفلت على جبهة أصابع */
 {const nx=Math.ceil(2*R1/cn);for(let j=0;j<nx;j++)for(let i=0;i<nx;i++){const x=cx-R1+(i+.5)*cn,y=cy-R1+(j+.5)*cn;if(x<-cn||y<-cn||x>W+cn||y>H+cn||Math.hypot(x-cx,y-cy)>R1+G)continue;const t=at(x,y)+.10*R();const h=cn/2+.1;for(const[a,b]of[[-h,-h],[h,-h],[h,h],[-h,-h],[h,h],[-h,h]])v.push(x+a,y+b,x,y,t,0,0,0,1,0,0,0);if(x>0&&y>0&&x<W&&y<H)F.push(x,y,x,y,t,life(x,y)*(.94+.16*R()),R(),0,cn,1,R(),0)}}
 return{v:new Float32Array(v),f:new Float32Array(F),tf,gw,gh,c,n:S.length,nv,fill:S.reduce((a,p)=>Math.max(a,Math.min(p.t,tm(1,0)+1)),0)}}
/* اسم أفق: صورة لحاله بدقة أعلى، وينفك حرفًا حرفًا */
function nameOf(cv,r,hx,hy,t0,span,life,lite){const c=lite?2.4:1.25,F=[],R=rng(11),x=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data,sx=cv.width/r.width,far=Math.hypot(r.width/2,r.height/2);
 const col=[];/* فراغات الأعمدة تفصل الحروف */{const w=cv.width;let run=0,id=0;for(let i=0;i<w;i++){let q=0;for(let j=0;j<cv.height;j+=2)q+=x[(j*w+i)*4+3]>40;if(!q||run>sx*13){if(run)id++;run=0}else run++;col[i]=id}}const M={};for(let j=0;j*c<r.height;j++)for(let i=0;i*c<r.width;i++){const X=(i+.5)*c,Y=(j+.5)*c,al=[[0,0],[-.5,-.5],[.5,-.5],[-.5,.5],[.5,.5]].some(([u,v])=>x[((clamp((Y+v*c)*sx|0,0,cv.height-1))*cv.width+clamp((X+u*c)*sx|0,0,cv.width-1))*4+3]>8);if(!al)continue;const k=col[Math.min(cv.width-1,X*sx|0)];(M[k]=M[k]||[]).push([X,Y])}
 const K=Object.keys(M).map(k=>{const a=M[k];const mx=a.reduce((s,p)=>s+p[0],0)/a.length,my=a.reduce((s,p)=>s+p[1],0)/a.length;return{a,mx,my}});K.sort((a,b)=>Math.abs(b.mx-r.width/2)-Math.abs(a.mx-r.width/2));K.forEach((g,i)=>{const sd=R(),lg=g.mx>r.width*.80,t=lg?t0+span:t0+span*.82*Math.pow(i/Math.max(1,K.length-1),.8);g.a.forEach(p=>F.push(p[0]-r.width/2,p[1]-r.height/2,g.mx-r.width/2,g.my-r.height/2,t,life*(.80+.55*R()),sd,.16+.26*R(),c,2,R(),R()))});return new Float32Array(F)}
const rng=s=>()=>(s=(s*16807)%2147483647)/2147483647;
/* بلا WebGL2: نفس المشهد مرسوم ببساطة */
function flatStage(cv){const c=cv.getContext('2d');return{draw(o,w,h){const D=Math.min(devicePixelRatio||1,1.5);if(cv.width!==Math.round(w*D)||cv.height!==Math.round(h*D)){cv.width=Math.round(w*D);cv.height=Math.round(h*D)}c.setTransform(D,0,0,D,0,0);c.clearRect(0,0,w,h);if(!o.PW)return;c.globalAlpha=o.PW;
  if(o.D){/* شروق بلا كرت شاشة: نفس السلّم اللوني بتدرج واحد */const d=o.D,sy=d.y+Math.pow(d.sx-d.x,2)/(2*d.r)-d.sn,L=Math.max(d.a,.05),q=1-(d.f||0);c.globalAlpha=o.PW*d.o;c.fillStyle='#0b0821';c.fillRect(0,0,w,h);const g=c.createRadialGradient(d.sx,sy,0,d.sx,sy,h*.62*L+20);g.addColorStop(0,`rgba(255,240,214,${q*L})`);g.addColorStop(.12,`rgba(255,190,140,${.95*q*L})`);g.addColorStop(.26,`rgba(217,86,184,${.9*q*L})`);g.addColorStop(.5,`rgba(123,69,255,${.75*L})`);g.addColorStop(1,'rgba(58,31,160,0)');c.fillStyle=g;c.fillRect(0,0,w,d.y+260);if(d.g){c.globalAlpha=o.PW*d.o*d.g;c.fillStyle='#fff3da';c.beginPath();c.arc(d.sx,sy,19,0,7);c.fill()}c.globalAlpha=o.PW*d.o;const s=c.createLinearGradient(0,d.y,0,d.y+300);s.addColorStop(0,L>.1?'#6a3fe0':'#150e3a');s.addColorStop(.14,L>.1?'#311e82':'#0f0a2c');s.addColorStop(.5,'#0f0a2b');s.addColorStop(1,'#0b0822');c.beginPath();c.arc(d.x,d.y+d.r,d.r,0,7);c.fillStyle=s;c.fill();c.globalAlpha=o.PW*d.o*Math.max(d.a,d.n*.8);const e=c.createLinearGradient(0,0,w,0);e.addColorStop(0,'#5a3fd0');e.addColorStop(clamp(d.sx/w),'#fff');e.addColorStop(1,'#7a5be8');c.strokeStyle=e;c.lineWidth=2;c.stroke();return}
  if(o.VL>0){const v=c.createRadialGradient(o.sx,o.sy,0,o.sx,o.sy,o.sw*1.5||1);v.addColorStop(0,`rgba(4,2,12,${o.VL*(1-(o.SR||0))})`);v.addColorStop(1,`rgba(4,2,12,${o.VL})`);c.fillStyle=o.SR?v:`rgba(4,2,12,${o.VL})`;c.fillRect(0,0,w,h)}
  if(o.PT){c.globalAlpha=o.PW*Math.min(1,o.PT*1.6);const p=c.createRadialGradient(o.x,o.y,0,o.x,o.y,40);p.addColorStop(0,'#fff');p.addColorStop(.15,'rgba(255,230,200,.7)');p.addColorStop(1,'rgba(180,140,255,0)');c.fillStyle=p;c.fillRect(o.x-40,o.y-40,80,80);c.globalAlpha=o.PW}
  const r=o.s*BC;if(r<.5)return;const g=c.createRadialGradient(o.x,o.y,r*.9,o.x,o.y,r*4);g.addColorStop(0,'rgba(4,2,12,.95)');g.addColorStop(1,'rgba(4,2,12,0)');c.fillStyle=g;c.fillRect(0,0,w,h);
  const el=(a,b,s,e)=>{const k=c.createLinearGradient(o.x-r*4,0,o.x+r*4,0);k.addColorStop(0,'rgba(255,90,90,0)');k.addColorStop(.3,'#ff9d4f');k.addColorStop(.75,'#fff3dc');k.addColorStop(1,'rgba(255,240,214,0)');c.strokeStyle=k;c.globalAlpha=o.PW*Math.min(1,o.Q);c.lineWidth=r*.42;c.beginPath();c.ellipse(o.x,o.y,a,b,-.16,s,e);c.stroke();c.globalAlpha=o.PW};
  el(r*1.32,r*1.32,0,7);c.fillStyle='#000';c.beginPath();c.arc(o.x,o.y,r,0,7);c.fill();if(r<Math.hypot(w,h)*.5)el(r*3.1,r*.42,.05,3.09)},end(){}}}
/* ---- قطع الصفحة ---- */
/* whole: القطعة كما هي بلا تفكيك كلمات، لرجوع المحتوى في الشروق */
function pieces(root,W,H,max,whole){const out=[],undo=[];const set=(e,p,v)=>{undo.push([e,p,e.style.getPropertyValue(p),e.style.getPropertyPriority(p)]);e.style.setProperty(p,v,'important')};
 const seen=e=>{const r=e.getBoundingClientRect();return r.width>1&&r.height>1&&r.bottom>-20&&r.top<H+20&&r.right>-20&&r.left<W+20?r:null};
 const add=(e,r,lv,end)=>{const c=getComputedStyle(e);if(c.display==='inline')set(e,'display','inline-block');const P={e,lv,x:r.left+r.width/2,y:r.top+r.height/2,w:r.width,m:Math.max(r.width,r.height),im:/^(CANVAS|IMG)$/.test(e.tagName)&&r.width>110,base:c.transform==='none'?'':' '+c.transform,op:+c.opacity,end};out.push(P);return P};
 const walk=(e,lv)=>{if(e.nodeType!==1||/^(SCRIPT|STYLE|TEMPLATE|BR)$/.test(e.tagName)||e.tagName==='DIALOG'&&!e.open||e.dataset.gw&&e!==root)return[];const r=seen(e);if(!r)return[];const c=getComputedStyle(e);if(c.display==='none'||c.visibility==='hidden'||+c.opacity<.02||c.clipPath!=='none'&&r.width<4)return[];
  const vh=Math.min(r.bottom,H)-Math.max(r.top,0),big=r.width*vh>W*H*.8||r.height>H*1.3;const kids=[...e.children],leaf=e instanceof SVGElement||/^(IMG|CANVAS|INPUT|TEXTAREA|SELECT|VIDEO|IFRAME|BUTTON)$/.test(e.tagName)&&!big&&kids.length<2||!kids.length||/^(P|H1|H2|H3|LI|SMALL|B|SPAN|LABEL)$/.test(e.tagName)||lv>8;
  if(leaf){if(big)return[];
   /* الجمل تنفكّ كلمة كلمة */
   const t=e.firstChild;if(!whole&&!e.children.length&&t&&t.nodeType===3&&e.childNodes.length===1&&out.length<max&&r.height<240&&c.webkitTextFillColor===c.color&&/^(P|H2|H3|SPAN)$/.test(e.tagName)){const w=t.data.split(/(\s+)/),n=w.filter(x=>x.trim()).length;if(n>3&&n<26&&out.length+n<max+20){const f=document.createDocumentFragment(),S=[];w.forEach(x=>{if(!x)return;if(x.trim()){const s=document.createElement('span');s.textContent=x;s.style.display='inline-block';f.append(s);S.push(s)}else f.append(x)});e.replaceChildren(f);undo.push([()=>e.replaceChildren(t)]);return S.map(s=>{const q=s.getBoundingClientRect();return add(s,q,lv)})}}
   return[add(e,r,lv)]}
  let k=[];for(const x of kids)k=k.concat(walk(x,lv+1));
  const paint=c.backgroundImage!=='none'||!/rgba\(0, 0, 0, 0\)|transparent/.test(c.backgroundColor)||parseFloat(c.borderTopWidth)>0||[...e.childNodes].some(n=>n.nodeType===3&&n.data.trim());
  if(k.length&&!whole){for(const[p,v]of[['overflow','visible'],['contain','none'],['content-visibility','visible']])if(c.getPropertyValue(p)&&c.getPropertyValue(p)!==v&&c.getPropertyValue(p)!=='none')if(!big||p!=='overflow')set(e,p,v)}
  if(paint&&!big){const s=add(e,r,lv,k);return k.concat(s)}return k};
 walk(root,0);
 out.forEach(p=>{set(p.e,'animation','none');set(p.e,'transition','none');p.e.style.willChange='transform'});
 return{list:out,undo(){out.forEach(p=>{p.e.style.willChange='';p.e.style.transform=p.t0||'';p.e.style.opacity=p.o0||'';if(p.im)p.e.style.borderRadius=''});undo.reverse().forEach(u=>typeof u[0]==='function'?u[0]():(u[2]?u[0].style.setProperty(u[1],u[2],u[3]):u[0].style.removeProperty(u[1])))}}}
/* ترتيب السقوط: الأقرب أولًا، ويبدأ بكلمة ثم يتسارع إلى انهيار. والبطاقة بعد ما بداخلها */
function plan(P,cx,cy,t0,span,dur,pw){const O=[...P].filter(p=>!p.hero).sort((a,b)=>Math.hypot(a.x-cx,a.y-cy)-Math.hypot(b.x-cx,b.y-cy)),n=O.length;O.forEach((p,i)=>{const j=((i*.618)%1)-.5;p.a=t0+span*clamp(Math.pow(i/Math.max(1,n-1),pw)+j*.10);p.d=dur*(.86+.28*((i*.382)%1))});
 P.forEach(p=>{p.t0=p.e.style.transform;p.o0=p.e.style.opacity;p.r1=Math.hypot(p.x-cx,p.y-cy);if(p.end&&p.end.length&&!p.hero){const l=Math.max(...p.end.filter(k=>!k.hero).map(k=>k.a+k.d*.8),0);p.a=Math.max(p.a,Math.min(l,t0+span+dur*.4))}})}
/* انحناء الضوء حول الثقب يزيح ما حوله للخارج: r′ = (r + √(r² + 4θ²))/2 */
const lf=m=>sm(190,64,m);
const lens=(r,E)=>.5*(r+Math.sqrt(r*r+4*E*E));
function path(p,k,cx,cy,E,out){const X=p.x-cx,Y=p.y-cy,r0=Math.hypot(X,Y)+1,a0=Math.atan2(Y,X),r=r0*Math.pow(Math.max(0,1-Math.pow(k,2.1)),.8),a=a0-1.5*Math.pow(k,2.4)*(1+90/(r+60)),R=k>0||r0>30?lens(r,E*lf(p.m)):r;out[0]=cx+Math.cos(a)*R;out[1]=cy+Math.sin(a)*R;out[2]=r;out[3]=r0;return out}
const A0=[0,0,0,0],A1=[0,0,0,0];
/* w: {t,x,y,s,E,wave:نصف قطر الموجة,wk:قوتها,sx,sy:اهتزاز الكاميرا} */
function fall(P,w){for(const p of P){if(p.gone||p.hero)continue;const k=clamp((w.t-p.a)/p.d);path(p,k,w.x,w.y,w.E,A0);const r0=A0[3];let dx=A0[0]-p.x+w.sx,dy=A0[1]-p.y+w.sy;
  if(w.wk>0){const z=(r0-w.wave)/80,g=w.wk*Math.exp(-z*z)*Math.exp(-r0/900);dx+=(p.x-w.x)/r0*g;dy+=(p.y-w.y)/r0*g}
  if(k<=0){const q=w.E*lf(p.m),mt=q>1?Math.min(1.35,lens(r0,q)/r0):1,mr=q>1?Math.max(.72,.5*(1+r0/Math.sqrt(r0*r0+4*q*q))):1;
   if(mt<1.004){p.e.style.transform=`translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px)`+p.base;continue}
   const a=Math.atan2(p.y-w.y,p.x-w.x),c=Math.cos(a),s=Math.sin(a);p.e.style.transform=`translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px) matrix(${(mr*c*c+mt*s*s).toFixed(4)},${((mr-mt)*c*s).toFixed(4)},${((mr-mt)*c*s).toFixed(4)},${(mr*s*s+mt*c*c).toFixed(4)},0,0)`+p.base;continue}
  path(p,Math.max(0,k-.02),w.x,w.y,w.E,A1);const va=Math.atan2(A0[1]-A1[1],A0[0]-A1[0]),q=A0[2]/r0,k3=k*k*k,sc=Math.pow(Math.max(q,.0001),.62)*(1/(1+k3*p.m/200)),str=1+2.6*k3,sa=sc*str,st=sc/Math.pow(str,.8),tw=-1.1*Math.pow(k,2.2),c=Math.cos(va),s=Math.sin(va),ct=Math.cos(tw),sn=Math.sin(tw);
  /* تمطّط باتجاه الحركة، بعد لفّة صغيرة */
  const m=sm(0,.35,k),SA=mix(1,sa,1),ST=mix(1,st,1),a=SA*c*c+ST*s*s,b=(SA-ST)*c*s,d=SA*s*s+ST*c*c,bb=b*m,aa=mix((SA+ST)/2,a,m),dd=mix((SA+ST)/2,d,m);
  p.e.style.transform=`translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px) matrix(${(aa*ct+bb*sn).toFixed(4)},${(bb*ct+dd*sn).toFixed(4)},${(-aa*sn+bb*ct).toFixed(4)},${(-bb*sn+dd*ct).toFixed(4)},0,0)`+p.base;
  if(p.im)p.e.style.borderRadius=(50*Math.min(1,k*1.5)).toFixed(1)+'%';p.e.style.opacity=k>=1?0:(p.op*(1-sm(.78,.99,k))).toFixed(3);if(k>=1)p.gone=1}}
/* لون القطعة لغبارها */
const rgb=s=>{const m=s&&s.match(/[\d.]+/g);return m&&m.length>=3&&(m.length<4||+m[3]>.15)?[m[0]/255,m[1]/255,m[2]/255]:null},PAL=[[.62,.40,1],[1,.55,.78],[1,.80,.52],[.45,.55,1]];
const R1=(()=>{let s=20261231;return()=>(s=(s*16807)%2147483647)/2147483647})();
function dustOf(P,N,h,t0,t1,amb){const o=[],w=innerWidth,V=P.filter(p=>!p.hero),W=V.reduce((a,p)=>a+Math.sqrt(p.m)*(p.im?5:1),0)||1;
 for(const p of V){const c=getComputedStyle(p.e),C=p.im?null:(p.end?rgb(c.backgroundColor):rgb(c.color))||null,n=Math.round(N*Math.sqrt(p.m)*(p.im?5:1)/W),r=p.e.getBoundingClientRect();for(let i=0;i<n;i++){const q=C?C.map(x=>.25+.75*x):PAL[(R1()*4)|0],b=.35+.9*Math.pow(R1(),3);o.push(r.left+R1()*r.width,h-(r.top+R1()*r.height),p.a+p.d*(.05+.5*R1()),p.d*(.75+.5*R1()),q[0]*b,q[1]*b,q[2]*b,R1(),0,0,.55+.9*Math.pow(R1(),2),0)}}
 for(let i=0;i<amb;i++){const q=PAL[(R1()*4)|0],b=.12+.5*Math.pow(R1(),3);o.push((R1()*1.5-.25)*w,(R1()*1.4-.2)*h,t0+(t1-t0)*Math.pow(R1(),.7),1.3+1.2*R1(),q[0]*b,q[1]*b,q[2]*b,R1(),0,0,.5+.7*R1(),0)}return o}
/* ---- المقلب: أول شاشة من الاتجاه الذي رفضه خالد، صورة ونصوص، بدخلة مبالغ فيها عمدًا ---- */
const JOKE=`<div class="gj-im" data-gw="1"></div><div class="gj-sh" data-gw="1"></div><div class="gj-gl" data-gw="1"></div><div class="gj-hd"><b>أفق الذكاء</b><span></span><svg viewBox="0 0 24 24"><path d="M4 8h9M19 8h1M4 16h1M11 16h9"/><circle cx="16" cy="8" r="2.6"/><circle cx="8" cy="16" r="2.6"/></svg></div>
<div class="gj-tx"><b class="gj-k">نقدّم لكم الشكل الجديد</b><b class="gj-h">أفق الذكاء</b><div class="gj-n"><span>فوق أفق الرياض الآن: الشعرى اليمانية والعيوق</span></div><p>موسوعة عربية للفلك والفضاء تستخدم الذكاء الاصطناعي: اسأل «أفق» فيجيبك من معلومات موثقة بمصادرها.</p><div class="gj-q"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.200-4.200"/></svg>مثل: لماذا المريخ أحمر؟</div></div>
<div class="gj-nv"><b>الرئيسية</b><b>جرّب</b><div class="gj-as"><svg viewBox="-50 -50 100 100"><defs><linearGradient id="gjg" x2="1" y2="1"><stop offset="0" stop-color="#fff0c0"/><stop offset=".35" stop-color="#e3b04b"/><stop offset=".62" stop-color="#a8731f"/><stop offset="1" stop-color="#f6d583"/></linearGradient></defs><path d="M0-48 14-34 34-34 34-14 48 0 34 14 34 34 14 34 0 48-14 34-34 34-34 14-48 0-34-14-34-34-14-34Z" fill="url(#gjg)" stroke="#5a3a10"/></svg><b>اسأل<br>أفق</b></div><b>المختبر</b><b>المزيد</b></div><div class="gj-v"><b>وش رأيك في شكلنا الجديد؟</b><div><i>رهيب</i><i>رجعوا القديم</i></div></div>`;
/* مواعيد المشهد بالثواني */
const A={spark:.45,bend:1.15,out:2.55,hit:3.5,fall:3.55,span:3.7,dur:1.3,last:7.35,snap:8.95,solo:9.95,dive:12,dark:13.5,joke:14.4,vote:18.7,plip:24,slurp:24.55,jend:25.4,burp:25.65,line:25.85,ask:27.35,rep:31.95,dress:33.95,dawn:35.65,sun:37,title:37.25,page:39.25,end:41.9};
/* جبهة التمزق: ثلاث بلعات، كل وحدة أوسع من اللي قبلها، وبأصابع مو دائرة */
const front=(d,a)=>{const x=clamp(Math.pow(d,.86)+(d*.6+.12)*(.13*Math.sin(3*a+1.2+d*5)+.10*Math.sin(5*a-.6-d*7)+.05*Math.sin(11*a+2.1+d*9)));return x<.27?A.fall+x/.27*.95:x<.60?A.fall+1.25+(x-.27)/.33*.85:A.fall+2.45+(x-.60)/.40*1.15};
/* مسار ناعم يمر بالنقاط في أوقاتها */
const spl=(K,t)=>{let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const a=K[Math.max(0,i-1)],b=K[i],c=K[i+1],d=K[Math.min(K.length-1,i+2)],h=c[0]-b[0],s=clamp((t-b[0])/h),s2=s*s,s3=s2*s;return b.slice(1).map((v,j)=>{const m0=i?(c[j+1]-a[j+1])/(c[0]-a[0])*h:0,m1=(d[j+1]-b[j+1])/(d[0]-b[0]||1)*h;return(2*s3-3*s2+1)*v+(s3-2*s2+s)*m0+(-2*s3+3*s2)*c[j+1]+(s3-s2)*m1})};
/* اهتزاز الكاميرا: مربع مجموع الصدمات، بضجيج ناعم */
const nz=(t,s)=>Math.sin(t*7.3+s)*.5+Math.sin(t*12.7+s*2.3)*.3+Math.sin(t*19.1+s*4.1)*.2,shake=t=>{let q=0;for(const[a,v,d]of[[A.hit,.85,.9],[A.snap+.1,.5,.9],[A.slurp+.55,.42,1.5]])if(t>=a)q=Math.max(q,v-(t-a)*d);q=Math.max(q,.36*sm(A.fall,A.fall+A.span,t)*(1-sm(A.solo-1.2,A.solo-.6,t)),.55*sm(A.dive+.45,A.dark-.35,t)*(1-sm(A.dark-.25,A.dark,t)));q=clamp(q);return[15*q*q*nz(t,1),15*q*q*nz(t,5),q]};
/* كلام الموقع مع الزائر: جملة وحدة في كل لحظة. [بداية، نهاية، الجملة، مكانها]. أي جملة جديدة تنضاف هنا. اللقب من شخصيته المحفوظة، ومن ما عنده لقب تكفيه الجملة بلا اسم */
const NM=["سهيل","الشعرى","العيوق","السماك","الدبران","الثريا","السها","الفرقد","النسر الطائر","فم الحوت","قلب العقرب","الجدي"],
 nick=()=>{try{const m=JSON.parse(localStorage.getItem('ufuq-me')||'null');if(m&&m.born&&Array.isArray(m.nm)&&NM[m.nm[0]]&&+m.nm[1]>0)return NM[m.nm[0]]+' '+(+m.nm[1])}catch(e){}return''},
 ANS=[['خوّفتوني','نعتذر…\nما توقعنا المقلب يضبط كذا'],['كنت عارف','أكيد،\nواضح إنك ما رمشت']],
 SAY=(n,a)=>[[.55,2.35,'لحظة… مو أنا اللي سويتها','lo'],[A.line,A.ask-.12,n?`يا ${n}، لسا معنا؟`:'لسا معنا؟'],[A.ask,A.rep-.1,'لا تخاف، نمزح معك'],...(a==null?[]:[[A.rep,A.dress-.1,ANS[a][1]]]),[A.dress,A.dawn+.1,'ما راح أفق،\nكان يغيّر ملابسه']];
let on=false,BAR=null,PRE=null;
const mk=(c,h)=>{const e=document.createElement('div');e.className=c;e.dataset.gw=1;if(h)e.innerHTML=h;return e};
/* زر التخطي وزر الصوت. الصوت لا يبدأ إلا منه */
function bars(){if(BAR)return BAR;const bar=mk('gw-bar'),skip=document.createElement('button'),snd=document.createElement('button');skip.type=snd.type='button';skip.className='gw-sk';skip.textContent='تخطَّ المشهد';snd.className='gw-sk gw-sn';snd.setAttribute('aria-pressed','false');snd.textContent='شغّل الصوت';bar.append(skip,snd);document.body.append(bar);
 const B=BAR={bar,skip,snd,S:null,now:()=>0,tog(){const v=snd.getAttribute('aria-pressed')!=='true';snd.setAttribute('aria-pressed',v);snd.textContent=v?'اكتم الصوت':'شغّل الصوت';try{if(!B.S)B.S=soundOn(()=>B.now());B.S.mute(!v)}catch(e){console.warn(e)}}};snd.onclick=B.tog;return B}
/* قبل الصفر بخمس ثوانٍ: أطراف الشاشة تعتم مع كل ثانية، والعين تنجمع على العدّ. left ترجع ما بقي بالملي ثانية */
function pre(o){if(on||PRE)return;const e=mk('gw-pre'),B=bars();e.setAttribute('aria-hidden','true');document.body.append(e);PRE={e,x:innerWidth/2,y:innerHeight*.42};B.skip.hidden=true;B.now=()=>-o.left()/1e3;B.bar.style.visibility='visible';
 const f=()=>{if(on||!PRE)return;const L=o.left()/1e3;if(L<-3){B.bar.remove();e.remove();BAR=PRE=null;return}const bp=o.at&&o.at();if(bp&&bp.y>40&&bp.y<innerHeight-40){PRE.x=bp.x;PRE.y=clamp(bp.y,90,innerHeight-90)}
  const k=clamp(5-L,0,5),n=Math.floor(k),v=(n+sm(0,.45,k-n))/5;e.style.setProperty('--x',PRE.x+'px');e.style.setProperty('--y',PRE.y+'px');e.style.opacity=(.86*v).toFixed(3);B.bar.style.opacity=sm(5.4,4.6,L)||sm(0,1,5.4-L);requestAnimationFrame(f)};f()}
/* o: base مكان الملفات، from عنصر العدّ، dark() يبدّل الشكل في الظلام، arc() قوس الأفق في أول شاشة، done() */
function play(o={}){if(on)return;on=true;
 /* رسوم الصفحة المتحركة تقف وقت المشهد، فيبقى الجهاز كله له، وترجع مع الشروق */
 const RA=window.requestAnimationFrame,CA=window.cancelAnimationFrame,raf0=RA.bind(window),caf0=CA.bind(window);let hold=[],hid=0;window.requestAnimationFrame=f=>{if(!hold)return raf0(f);hold.push([--hid,f]);return hid};window.cancelAnimationFrame=i=>{if(hold&&i<0)hold=hold.filter(x=>x[0]!==i);else caf0(i)};let sv=[];const quiet=()=>document.querySelectorAll('#view svg,header svg,.fw svg').forEach(s=>{if(s.pauseAnimations&&!s.ownerSVGElement&&!s.animationsPaused()){s.pauseAnimations();sv.push(s)}});
 const free=()=>{if(!hold)return;sv.forEach(s=>s.isConnected&&s.unpauseAnimations());sv=[];root.classList.remove('gw-lz');const h=hold;hold=null;window.requestAnimationFrame=RA;window.cancelAnimationFrame=CA;h.forEach(x=>raf0(x[1]))};
 const W=()=>innerWidth,H=()=>innerHeight,b=o.base||'',root=document.documentElement,B=bars(),{bar,skip,snd}=B,was=!!PRE;skip.hidden=false;
 const box=mk('gw');box.setAttribute('aria-hidden','true');const bk=mk('gw-bk'),jk=mk('gw-jk',JOKE.replace(/@/g,b)),cv=document.createElement('canvas'),tt=mk('gw-tt'),ln=mk('gw-ln','<b></b>'),dot=mk('gw-dt','<i></i>'),say=mk('gw-say'),rp=mk('gw-rp');ANS.forEach((x,i)=>{const e=document.createElement('button');e.type='button';e.textContent=x[0];e.onclick=()=>{if(ans!=null||!rp.classList.contains('on'))return;ans=i;off+=Math.max(0,A.rep-T);say.textContent=x[1].replace('\n',' ');B.S&&B.S.jump()};rp.append(e)});rp.inert=true;
 /* زرا السؤال فوق المرسوم في المزحة: أي واحد يجيب الثقب في لحظته */
 const vt=mk('gw-vt'),vk=[...jk.querySelectorAll('.gj-v i')];let vote=null,von=0;vk.forEach((v,i)=>{const e=document.createElement('button');e.type='button';e.setAttribute('aria-label',v.textContent);e.onclick=()=>{if(vote!=null||!von)return;vote=i;v.classList.add('on');jumpTo(A.plip-.30)};vt.append(e)});vt.inert=true;
 say.setAttribute('role','status');box.append(bk,jk,cv,dot,tt,ln);document.body.append(box,say);document.body.append(bar,rp,vt);root.classList.add('gw-lk','gw-lz');quiet();
 if(document.querySelector('dialog[open]')&&box.showPopover)[box,bar,rp,vt].forEach(e=>{e.popover='manual';e.showPopover()});
 setTimeout(()=>say.textContent='أفق يلبس شكله الجديد. المحتوى نفسه لم يتغير.',60);
 const lite=(navigator.deviceMemory||8)<=3||(navigator.hardwareConcurrency||8)<=4&&W()<700&&(navigator.deviceMemory||8)<4,NP=lite?420:1300;
 let tex=false,hole=null;try{hole=glStage(cv,lite)}catch(e){console.warn(e)}let canvas=cv;const flat=()=>{tex=false;canvas=document.createElement('canvas');cv.replaceWith(canvas);hole=flatStage(canvas)};if(!hole)flat();
 const bp=o.at&&o.at(),born=bp&&bp.y>40&&bp.y<H()-40?{x:bp.x,y:clamp(bp.y,90,H()-90)}:null;
 tex=!!(hole&&hole.hf)&&!window.GW.old;let sh=null,jsh=null,brR=null,hold0=0,hdd=false,hold1=0,stage=0;const dpr=Math.min(devicePixelRatio||1,lite?1.5:2),fail=e=>{console.warn('gw-tex',e);tex=false};
 const capture=async()=>{const w=W(),h=H(),be=document.querySelector('header .brand,.brand');const o=await TX.shot(document.body,w,h,Math.min(dpr,Math.sqrt(2.6e6/(w*h))),['full','art','base'],160);
  const c0=o.full.getContext('2d').getImageData(o.full.width*.5|0,o.full.height*.35|0,60,60).data;let a=0;for(let i=3;i<c0.length;i+=4)a+=c0[i];if(!a)throw Error('blank');
  if(be){const r=be.getBoundingClientRect();if(r.width>40&&r.bottom>0){const n=await TX.shot(be,r.width,r.height,Math.min(4,dpr*1.8),['full'],160,'*{box-shadow:none!important;filter:none!important;text-shadow:none!important}.brand,.brand *{color:#fff!important;-webkit-text-fill-color:#fff!important}');o.name=n.full;brR=r}}return o};
 const ready=o=>{const w=W(),h=H(),bo=born||{x:w/2,y:h*.42};const cx=mix(bo.x,w/2,.3),cy=mix(bo.y,h*.42,.3);const M=matter(o,{W:w,H:h,cx,cy,tm:front,lite,root:document.body,skip:brR&&[brR.left-6,brR.top-6,brR.right+6,brR.bottom+6],skipT:A.last-1.1});hole.page(o,M,w,h);if(o.name)hole.name(o.name,brR.width,brR.height,nameOf(o.name,brR,0,0,A.snap,.95,.95,lite));stage=1};
 if(tex)capture().then(o=>{if(!fin&&tex)ready(o)}).catch(fail);
 let pc=null,jc=null,dc=null,hero=null,ph=0,T=0,last=0,raf=0,off=0,fin=false,jokeOK=false,quick=0,rate=1;const small=()=>Math.min(W(),H()*.72);
 const lit=(m=>m&&(+m[0]+ +m[1]+ +m[2])>380)(getComputedStyle(document.body).backgroundColor.match(/[\d.]+/g));
 const big=new Image();big.src=b+(W()>H()?'as-w.webp':'as-p.webp');jk.style.setProperty('--im',`url("${big.src}")`);
 Promise.all([big.decode(),document.fonts?Promise.all([document.fonts.load('700 40px GwReem','أفق'),document.fonts.load('400 18px GwNaskh','أفق')]):0]).then(()=>jokeOK=true,()=>{});
 const hush=()=>{if(bk.style.opacity!=='1'){bk.style.opacity=1;root.classList.add('gw-on')}};let ud=0;const back=()=>{if(ud)return;ud=1;hush();if(pc){pc.undo();pc=null;root.classList.remove('gw-wh');if(hero&&hero.up){hero.up.e.style.background='';hero.up.e.style.borderColor=''}}};
 const swap=()=>{if(ph>=1)return;back();ph=1;try{o.dark&&o.dark()}catch(e){console.warn(e)}if(hold)quiet()};
 const finish=()=>{if(fin)return;fin=true;caf0(raf);free();clearTimeout(dog);clearInterval(slow);swap();if(dc){dc.undo();dc=null}EV.forEach(([t,f])=>removeEventListener(t,f,true));box.remove();bar.remove();rp.remove();vt.remove();root.classList.remove('gw-on','gw-lk','gw-wh','gw-hd');setTimeout(()=>say.remove(),4e3);try{hole.end()}catch(e){}B.S&&B.S.end();BAR=null;if(PRE){PRE.e.remove();PRE=null}on=false;o.done&&o.done()};
 /* أي لمسة وقت المقلب تكشف أفق مباشرة، والزر يتخطى المشهد كله */
 const jumpTo=t=>{off=0;T=t;B.S&&B.S.jump()};
 const reveal=e=>{if(T>=A.dawn||e===1&&quick===2)return;/* لمسات ورا بعض ما تعيد الجملة */von=0;vt.inert=true;vt.classList.remove('on');const pk=e===1&&T>A.joke-.2;quick=pk?2:1;rate=pk?1:1.6;swap();jk.style.display='none';dot.style.opacity=0;hole.noPage&&hole.noPage();if(pk)ph=3;jumpTo(pk?A.dawn-1.75:A.dawn+.55)};
 const next=()=>{if(T<A.line||quick)return reveal(1);const v=SAY(nk,ans).find(x=>x[0]>T+.15);if(T>A.line+.5)jumpTo(v?v[0]-.05:A.dawn)},near=e=>{for(const k of von?vt.children:rp.children){const b=k.getBoundingClientRect();if(e.clientX>b.left-22&&e.clientX<b.right+22&&e.clientY>b.top-26&&e.clientY<b.bottom+26)return von||rp.classList.contains('on')}};
 B.now=()=>T;const sound=B.tog;
 const inB=e=>e.target===skip||e.target===snd||rp.contains(e.target)||vt.contains(e.target),at=(e,k)=>{const r=k.getBoundingClientRect();return T>.8&&T<A.dark&&e.clientX>r.left&&e.clientX<r.right&&e.clientY>r.top&&e.clientY<r.bottom};
 const EV=[['pointerdown',e=>{if(inB(e))return;if(at(e,skip))setTimeout(reveal);else if(at(e,snd))sound();e.preventDefault();e.stopPropagation();if(T>A.dark&&!near(e))next()}],['click',e=>{if(inB(e))return;e.preventDefault();e.stopPropagation()}],['wheel',e=>{e.preventDefault();if(T>A.dark&&T<A.line)reveal(1)}],['touchmove',e=>e.preventDefault()],['keydown',e=>{if(e.metaKey||e.ctrlKey||e.altKey)return;if(e.key==='Tab'){/* التنقل بين أزرار المشهد فقط، لا الصفحة اللي وراه */const F=von?[...vt.children]:rp.classList.contains('on')?[...rp.children]:bar.style.visibility==='visible'?[skip,snd]:[];e.preventDefault();if(F.length){const i=F.indexOf(document.activeElement);F[(i+(e.shiftKey?-1:1)+F.length)%F.length].focus()}return}if(inB(e)&&/^(Enter| )$/.test(e.key))return;if(e.key==='Escape'){e.preventDefault();reveal()}else if(T>A.dark){e.preventDefault();next()}if(/^( |Page|Arrow|Home|End)/.test(e.key))e.preventDefault()}]];
 EV.forEach(([t,f])=>addEventListener(t,f,{capture:true,passive:false}));skip.onclick=()=>reveal();
 /* لو علق شيء، ترجع الصفحة طبيعية مهما صار */
 const dog=setTimeout(()=>window.GW.at==null&&finish(),(A.end+14)*1e3);let beat=performance.now();const slow=setInterval(()=>{if(!document.hidden&&window.GW.at==null&&performance.now()-beat>3500)finish()},1000);
 const frame=n=>{if(fin)return;raf=raf0(frame);beat=performance.now();try{step(n)}catch(e){console.warn('gw',e);if(hole&&hole.gl){try{flat();return}catch(x){}}finish()}};
 const css=(q,k,v)=>{const e=typeof q==='string'?jk.querySelector(q):q;e.style[k]=v};
 const step=n=>{const dt=last?n-last:0;last=n;T+=Math.min(dt,250)/1e3*rate+off;off=0;if(window.GW.at!=null){T=window.GW.at;if(T===window.GW._t&&++window.GW._n>1)return;if(T!==window.GW._t){window.GW._t=T;window.GW._n=0}}if(tex&&jsh&&!jsh.ok&&!jsh.no&&T>A.plip-.03&&T<A.plip+.3&&hold1<1400&&window.GW.at==null){hold1+=dt;T=A.plip-.03}
  if(tex&&!stage&&T>=A.bend&&T<A.dark){hold0+=dt;if(hold0>4600&&window.GW.at==null)fail('late');else{if(window.GW.at!=null)window.GW._n=0;else T=A.bend-.001}}
  const w=W(),h=H(),u=small(),mx=w/2,my=h*(w>h?.46:.42),[qx,qy]=shake(T);
  const q={x:mx,y:my,s:0,T,I:.15,RO:.16,Q:0,K:0,G:0,VL:0,VR:1.2,HT:0,WA:0,PT:0,SR:0,sx:0,sy:0,sw:120,PW:1,BS:.034,FL:0,CA:0,EX:1.15,P:0,E:0,M:0};
  bar.classList.toggle('z0',T>.6);bar.classList.toggle('dm',T>2.6);bar.style.opacity=(was?1:sm(.8,1.3,T))*(1-sm(A.dark-.2,A.dark,T));bar.style.visibility=(was||T>.8)&&T<A.dark?'visible':'hidden';if(PRE)PRE.e.style.opacity=.86*(1-sm(A.hit,A.hit+.7,T));
  if(T<A.dark&&tex&&stage===1&&T>=A.bend-.02){const bo=born||{x:mx,y:my},m=sm(A.hit,A.fall+3.6,T),mR=w/BC;hush();
   q.x=mix(bo.x,mx,m)+qx;q.y=mix(bo.y,my,m)+qy;q.PG=1;q.BS=.034*sm(A.bend,A.hit,T)+.002;
   /* الأثر قبل الشيء: الصفحة تنحني حول نقطة فاضية، وتعتم. ثم ظل بلا قرص. ثم يشتعل من أول رمل */
   const bn=sm(A.bend,A.out,T),op=sm(A.out-.25,A.hit-.25,T),ta=T-A.hit,g1=sm(0,.9,ta),g2=sm(1.25,2.1,ta),g3=sm(2.45,3.7,ta),maj=clamp((T-A.solo+.7)/(A.dive-A.solo+.7)),dv=clamp((T-A.dive)/(A.dark-A.dive-.03));
   const Mj=maj*maj*(3-2*maj)*.55+maj*.45;let R=mR*(.036*op*(1+.05*Math.sin(T*2.1))+.022*g1+.022*g2+.024*g3);R=R*Math.pow((w>h?.26*h/w:.40)/.104,Mj);if(dv>0)R*=Math.exp(Math.pow(dv,1.6)*3.6);q.s=Math.max(R,.02);
   q.E=Math.max(R*BC*1.22,mR*BC*(.03*bn+.045*bn*bn+.02*g1)*(1-Mj));q.TW=(.10*bn+.42*sm(A.hit-.2,A.fall+2.5,T))*(1+.6*g3);q.PU=.05*bn+.10*sm(A.hit,A.fall+3,T);
   const ig=sm(A.hit-.03,A.hit+.45,T),eat=.34*g1+.30*g2+.36*g3;
   q.Q=ig*(.40+.95*eat*(1-.25*Mj)+1.2*Math.exp(-Math.max(0,ta)*2.6))*(1+1.0*sm(.2,.7,dv))*(1-sm(.60,.90,dv));
   q.I=(mix(.10,.165,eat)+.005*Mj+.010*Math.sin(T*.6)*(1-Mj))*Math.exp(-Math.pow(dv,1.5)*3.3);q.RO=(.16+.06*Mj)*(1-sm(.25,.85,dv));q.HT=.25*Mj+dv*.6;q.TH=T<A.solo?T:A.solo+(T-A.solo)*.42;
   q.G=op*(1-sm(.5,1,dv));q.VL=1;q.K=sm(A.hit+.4,A.fall+2.2,T)*(1-sm(.5,.95,dv))*.42;q.WA=ta>0?ta*760:0;if(q.WA>1500)q.WA=0;
   q.DM=mix(mix(.80,.42,bn),lit?.16:.13,sm(A.out,A.hit-.1,T))*(1-.45*sm(A.fall+2,A.fall+3.6,T))+.10*Math.exp(-Math.max(0,ta)*1.5)*(ta>0?1:0);q.LT=ig*(.62+.38*eat);q.SA=.30*sm(A.fall+.6,A.last,T)+.6*sm(A.last,A.snap+.6,T);q.LFT=sm(A.fall+.3,A.fall+1.6,T);
   q.FL=.62*ig*(1-sm(.6,1,dv))*(1-.35*Mj);q.CA=.012*sm(.3,1,dv)*(1-sm(.9,1,dv))+.006*Math.exp(-Math.max(0,ta)*4)*ig;q.PT=0;
   if(brR){/* الاسم: ينسحب، يوقف، يرجع شوي عكس التيار، ثم ينفك حرفًا حرفًا، والشعار آخر شيء */
    const bx=brR.left+brR.width/2,by=brR.top+brR.height/2,g=sm(A.last-1.0,A.last+.35,T),st=Math.max(0,T-A.last),up=mix(1,Math.min(1.8,w*.66/brR.width),g),hx=clamp(bx,brR.width*up/2+14,w-brR.width*up/2-14),X=q.x-hx,Y=q.y-by;
    const f=.26*(1-Math.exp(-st*1.5))-.13*sm(.62,1.0,st)*(1-sm(1.15,1.6,st))+.16*sm(1.2,1.9,st),tr=(T>A.last?1.1+st*1.5:0)*(1-sm(1.5,1.9,st));q.HC=[mix(bx,hx,g)+X*f*.8+Math.sin(T*61)*tr*.55,by+34*g+Y*f*.8+Math.cos(T*53)*tr*.45];q.HU=up;q.HA=T>=A.last-1.1?1:0;q.HV=mix(q.DM,.44,g);q.FL*=1-.8*g*(1-sm(1.5,2,st));
    /* الشعار يثبت آخر واحد. ثم يذوب، ونقطته الذهبية آخر نور: تطيح، وتعبر القرص، وتلف في الظل، ثم تحمر وتقف عند الأفق */
    const lg=brR.height>0?Math.min(brR.height,brR.width*.24,44):34,lx=q.HC[0]+(brR.width/2-lg/2)*up,t0=A.snap+.95,fr=T-t0;
    if(fr<0){dot._p=[lx+(41/64-.5)*lg*up,q.HC[1]+(22/64-.5)*lg*up];const dg=sm(A.snap+.1,A.snap+.8,T);dot.style.opacity=dg;dot.style.transform=`translate(${dot._p[0].toFixed(1)}px,${dot._p[1].toFixed(1)}px) scale(${mix(.7,1.15,dg).toFixed(3)})`}
    else{const D=A.dive+.12-t0,k=clamp(fr/D),r=q.s*BC,d0=dot._p||[lx,by],K=[[0,d0[0],d0[1],1.15],[.20*D,d0[0]+5,d0[1]+12,1.3],[.43*D,q.x+r*.70,q.y-r*.66,1.55],[.57*D,q.x+r*.46,q.y-r*.20,1.4],[.71*D,q.x+r*.02,q.y-r*.12,1.2],[.85*D,q.x-r*.26,q.y-r*.36,.95],[D,q.x-r*.05,q.y-r*.42,.55]],P=spl(K,k*D),Q=spl(K,Math.max(0,k*D-.03)),vx=(P[0]-Q[0])/.03,vy=(P[1]-Q[1])/.03,rd=sm(.72,.97,k),sp=Math.hypot(vx,vy);
     dot.style.opacity=1-sm(.90,1,k);dot.style.filter=rd>0?`hue-rotate(${(-30*rd).toFixed(1)}deg) saturate(${(1+rd).toFixed(2)})`:'none';dot.style.transform=`translate(${P[0].toFixed(1)}px,${P[1].toFixed(1)}px) scale(${P[2].toFixed(3)})`;
     const tl=dot.firstChild;tl.style.opacity=sm(.10,.24,k)*(1-sm(.80,.95,k));tl.style.transform=`rotate(${(Math.atan2(vy,vx)*57.3).toFixed(1)}deg) scaleX(${clamp(sp/210,.05,1.5).toFixed(3)})`}}}
  else if(T<A.dark&&tex){/* السكون */q.PW=0;q.PT=0}
  else if(T<A.dark){const bo=born||{x:mx,y:my},m=sm(A.fall-.3,A.fall+2.6,T);q.x=mix(bo.x,mx,m)+qx;q.y=mix(bo.y,my,m)+qy;
   if(!pc&&T>.05){pc=pieces(document.body,w,h,lite?52:92);const Bx=mix(bo.x,mx,.35),By=mix(bo.y,my,.35);
    /* آخر من يبقى: «أفق الذكاء» */
    const br=pc.list.find(p=>p.e.matches('.brand'));if(br){hero={P:[br],x:br.x,y:br.y,w:br.w};br.hero=1;for(let i=pc.list.length;i--;){const p=pc.list[i];if(p===br)continue;if(br.e.contains(p.e))p.hero=2;else if(p.e.contains(br.e)){p.hero=3;hero.up=p}}}
    plan(pc.list,Bx,By,A.fall,A.span,A.dur,.52);hole.parts&&hole.parts(dustOf(pc.list,NP*.78,h,A.hit,A.solo-.6,NP*.22))}
   const seed=sm(A.out-.12,A.out+.5,T),eat=sm(A.hit,A.solo-.6,T),dv=clamp((T-A.dive)/(A.dark-A.dive-.04));
   q.PT=sm(A.spark,A.out-.12,T)*(1-sm(A.out-.1,A.out+.06,T))*.62;
   q.s=u*(.0125*seed+.0125*sm(A.hit-.05,A.hit+.35,T)+.027*eat)*Math.pow(1.3,sm(A.solo-.3,A.dive,T))*Math.exp(Math.pow(dv,1.9)*4.7);
   const ig=sm(A.hit-.04,A.hit+.5,T);q.Q=ig*(1.35+1.5*Math.exp(-Math.max(0,T-A.hit)*2.4)+.55*eat*(1-sm(A.solo-.6,A.solo+.5,T))+1.6*Math.exp(-Math.pow((T-A.snap-.62)/.28,2)))*(1+2.2*sm(.3,.7,dv))*(1-sm(.86,1,dv));
   q.I=(mix(.10,.20,sm(A.fall,A.solo,T))+.012*Math.sin(T*.7))*Math.exp(-Math.pow(dv,1.5)*5.6);q.RO=.16+.10*sm(A.fall,A.dive,T)*Math.sin(T*.35);q.HT=dv*.9;
   q.G=seed*(1-sm(.5,1,dv));q.VR=mix(.7,3.4,eat);
   /* الضوء ينسحب من الصفحة قبل الضربة، ثم يبرد كل شيء */
   q.VL=Math.min(1,.16*sm(.2,A.out,T)+(lit?.62:.22)*eat*(1-sm(A.solo-2.4,A.solo-2,T))+sm(A.last-(lit?1.3:.5),lit?A.last+.3:A.snap-.7,T)*(lit?1:.985)*1);if(T>A.snap-.7)q.VL=1;
   q.K=sm(A.hit,A.solo-.4,T)*sm(.12,.9,q.VL)*(1-sm(.5,.95,dv));
   q.WA=T>A.hit?(T-A.hit)*1150:0;if(q.WA>1500)q.WA=0;q.E=q.s*BC*1.12;q.P=T<A.solo+.3?1:0;q.BS=.034+.03*dv;q.FL=.75*ig*(1-sm(.6,1,dv));q.CA=.010*sm(.35,1,dv)*(1-sm(.9,1,dv))+.006*Math.exp(-Math.max(0,T-A.hit)*4)*ig;
   if(pc)fall(pc.list,{t:T,x:q.x,y:q.y,s:q.s,E:q.E,wave:q.WA,wk:q.WA?17:0,sx:qx,sy:qy});
   if(hero&&pc){/* تقاوم، تنسحب شبرًا، ترجع نصفه، ثم تُخطف */
    if(lit&&T>A.last+.35&&!hero.wt){hero.wt=1;root.classList.add('gw-wh')}
    if(hero.up&&T>A.last+(lit?.35:-.6)&&!hero.cl){hero.cl=1;hero.up.e.style.background='none';hero.up.e.style.borderColor='transparent'}
    const g=sm(A.last-.9,A.last+.5,T),z=clamp((T-A.snap)/.72),st=T>A.last?(T-A.last):0,X=q.x-hero.x,Y=q.y-hero.y,D=Math.hypot(X,Y)||1,pull=.42*(1-Math.exp(-st*.85))+.045*Math.sin(st*5.2)*Math.min(1,st)*(1-z),tr=(T>A.last?1.6+st*1.3:0)*(1-z),jx=Math.sin(T*61)*tr*.6,jy=Math.cos(T*53)*tr*.5;
    const f=z>0?mix(pull,1,Math.pow(z,2.3)):pull,up=mix(1,Math.min(1.75,w*.62/hero.w),g),hx=clamp(hero.x,hero.w*up/2+14,w-hero.w*up/2-14),cx=hx+(q.x-hx)*f+jx,cy=hero.y+Y*f+jy+26*g*(1-z),va=Math.atan2(Y,X),q1=1-Math.pow(z,2.6),str=1+.10*Math.min(1,st*.5)+3.2*Math.pow(z,1.6),sa=up*str*Math.max(q1,.02),sb=up*Math.max(q1,.02)/Math.pow(str,.75),c=Math.cos(va),s=Math.sin(va),al=sa*c*c+sb*s*s,be=(sa-sb)*c*s,de=sa*s*s+sb*c*c;
    for(const p of hero.P){const ox=p.x-hero.x,oy=p.y-hero.y;p.e.style.transform=`translate(${(cx+al*ox+be*oy-p.x+qx).toFixed(2)}px,${(cy+be*ox+de*oy-p.y+qy).toFixed(2)}px) matrix(${al.toFixed(4)},${be.toFixed(4)},${be.toFixed(4)},${de.toFixed(4)},0,0)`+p.base;p.e.style.opacity=z>=1?0:1-sm(.8,1,z)}
    q.SR=g*(1-sm(.55,1,z))*(lit?sm(A.last+.4,A.last+1.1,T):1);q.sx=cx;q.sy=cy;q.sw=Math.max(90,hero.w*up*.62)}}
  else if(T<A.dawn){hush();dot.style.opacity=0;if(T>A.dark+.18)back();if(T>A.dark+.4)swap();q.PW=0;if(T<A.joke-.1){/* تسخين رسمة الشروق وقت السواد، عشان ما تعلّق أول ظهورها */q.D=low(w,h);q.D.a=.02;q.D.n=.01;q.D.o=1;q.D.k=0;q.D.g=0;q.D.sn=-24}
   if(ph<2&&T>A.joke-.05){if(!jokeOK){/* الصورة ما وصلت: لا مقلب، والجملة الأخيرة تكفي */off=A.dress-.1-T;ph=3;box.classList.add('gw-nj');jk.style.display='none';hole.noPage&&hole.noPage();B.S&&B.S.jump();return}ph=2;box.classList.add('gw-j');
    /* ذرّ ذهب مع الدخلة */
    const g=[];for(let i=0;i<(lite?90:240);i++){const a=R1()*6.283,v=30+150*Math.pow(R1(),2),b=.25+.9*Math.pow(R1(),3);g.push(mx+(R1()-.5)*w*.9,h-h*(.10+.5*R1()),A.joke+.35+R1()*2.6,1.4+2.2*R1(),1*b,.72*b,.32*b,R1(),Math.cos(a)*v*.25,-14-26*R1(),.6+.8*R1(),6)}hole.parts&&hole.parts(g)}
   if(ph===2){const z=T-A.joke,wd=w>h,sc0=wd?Math.max(w/1440,h/900):Math.max(w/430,h/932),ix=mx,iy=(wd?252:264)*sc0,rA=(wd?300:228)*sc0,R0=Math.hypot(w,h),im=jk.querySelector('.gj-im');
    jk.style.opacity=1;q.PW=1;q.P=1;q.M=1;q.x=ix;q.y=iy;q.BS=.09;
    if(tex&&!jsh&&z>5.1){jsh={};TX.shot(jk,w,h,Math.min(dpr,1.6),['full','art','base'],120,'.gj-gl{display:none!important}',c=>{const d=c.getContext('2d').getImageData(c.width*.5-20|0,iy/h*c.height*.55|0,40,40).data;let m=0;for(let i=0;i<d.length;i+=4)m=Math.max(m,d[i]);return m>70}).then(o=>{if(fin)return;const M=matter(o,{W:w,H:h,cx:ix,cy:iy,lite,root:jk,seed:91,life:.44,near:w>h?300:235,gl:.9,tm:(d,a)=>A.slurp+.02+.56*clamp(Math.pow(d,.8)+d*(.07*Math.sin(4*a+2)+.05*Math.sin(9*a)))});hole.page(o,M,w,h);jsh.ok=1}).catch(e=>{jsh.no=1;console.warn(e)})}
    if(T<A.plip+.3||!jc&&!(jsh&&jsh.ok)){/* كشاف ينفتح، والآلة تنزل وتلف وتستقر بثقل */
     const op=sm(0,1.0,z),ez=1-Math.pow(1-clamp(z/1.5),4),over=Math.exp(-z*2.6)*Math.sin(z*7)*.05,r1=mix(rA*.12,R0*1.15,Math.pow(op,2.2));css(im,'webkitMaskImage',css(im,'maskImage',0)||'');const M=`radial-gradient(circle at ${ix}px ${iy}px,#000 ${r1*.72}px,transparent ${r1}px)`;im.style.webkitMaskImage=im.style.maskImage=op<1?M:'none';
     im.style.transformOrigin=`${ix}px ${iy}px`;/* بعد التصوير تتنفس الآلة ببطء، وترجع لمكانها قبل ما يجي الثقب */
     const pz=A.plip-A.joke,hp=vote==null?Math.pow(Math.sin(Math.PI*clamp((z-5.5)/(pz-5.9))),2):0;if(vote==null)jk._h=hp;const hm=vote==null?hp:(jk._h||0)*(1-sm(-.30,-.06,T-A.plip));im.style.transform=`scale(${(mix(1.36,1.06,ez)+over+.022*hm).toFixed(4)}) rotate(${(mix(-16,0,ez)+over*60+1.6*hm).toFixed(2)}deg)`;im.style.filter=op<1?`brightness(${(.25+.75*op+.35*Math.sin(op*Math.PI)).toFixed(3)})`:'none';
     css('.gj-sh','opacity',sm(.7,1.3,z));const gl=z<4?(z-.7)/2.6:(z-5.8)/2.2;css('.gj-gl','transform',`translateX(${mix(75,-75,clamp(gl))}%)`);css('.gj-gl','opacity',gl>0&&gl<1?1:0);
     const E=(s,a,y)=>{const k=1-Math.pow(1-clamp((z-a)/.7),3),e=jk.querySelector(s);e.style.opacity=k;e.style.transform=k<1?`translateY(${(y*(1-k)).toFixed(1)}px)`:'none'};E('.gj-hd',1.25,-26);E('.gj-k',.95,18);E('.gj-n',1.55,20);const pp=jk.querySelector('.gj-tx>p');pp.style.opacity=clamp((z-1.7)/.6);E('.gj-q',1.8,24);E('.gj-nv',1.45,90);E('.gj-v',A.vote-A.joke,190);css('.gj-v','opacity',z>A.vote-A.joke?1:0);{const on=vote==null&&z>A.vote-A.joke+.45&&T<A.plip-.08?1:0;if(on!==von){von=on;vt.inert=!on;vt.classList.toggle('on',!!on);if(on)say.textContent='وش رأيك في شكلنا الجديد؟ تقدر تختار: رهيب، أو رجعوا القديم.'}if(on)vk.forEach((v,i)=>{const r=v.getBoundingClientRect();vt.children[i].style.cssText=`left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px`})}
     const k=clamp((z-1.05)/.95),e=jk.querySelector('.gj-h');e.style.opacity=sm(0,.3,k);e.style.backgroundPosition=`${mix(140,0,1-Math.pow(1-k,3)).toFixed(1)}% 0`;e.style.transform=`scale(${mix(1.25,1,1-Math.pow(1-k,4)).toFixed(4)})`}
    if(T>A.plip-.02&&jsh&&jsh.ok){const x=sm(A.jend-.16,A.jend+.2,T),e=sm(A.slurp-.1,A.slurp+.55,T),pop=sm(0,.18,T-A.plip)*(1+.5*Math.exp(-(T-A.plip)*7)*Math.sin((T-A.plip)*26)),mR=w>h?h*.62/BC:w/BC;q.PG=1;q.M=0;q.P=0;q.x=mix(ix,mx,e)+qx;q.y=mix(iy,my,e)+qy;q.s=mR*(.030*pop+.095*e)*(1-x)+.02;q.E=q.s*BC*1.25;q.TW=.5*e;q.PU=.12*e;q.Q=(1.1*sm(.05,.35,T-A.plip)+1.2*e)*(1-x);q.G=pop*(1-x);q.I=.2;q.VL=1;q.K=e*(1-x);q.DM=mix(.98,.55,sm(0,.6,T-A.plip))*(1-.62*e);q.LT=(.5*pop+.5*e)*(1-x);q.SA=.2*e;q.WM=.002+.998*e;q.LFT=.8;q.FL=.4*e;q.BS=.034;q.EX=1.15;jk.style.opacity=0}
    else if(T>A.plip-.02){if(!jc){jc=pieces(jk,w,h,60);plan(jc.list,ix,iy,A.slurp,.42,.52,.8);const as=jc.list.filter(p=>p.e.closest&&p.e.closest('.gj-as'));as.forEach(p=>{p.a=A.slurp+.55;p.d=.42})}
     const pop=sm(0,.16,T-A.plip)*(1+.55*Math.exp(-(T-A.plip)*7)*Math.sin((T-A.plip)*26)),e=sm(A.slurp-.12,A.slurp+.5,T),x=sm(A.jend-.12,A.jend+.28,T),k=clamp((T-A.slurp)/.72);
     q.x=mix(ix,mx,e)+qx;q.y=mix(iy,my,e)+qy;q.s=u*(.0085*pop+.040*e)*(1-x);q.Q=(1.0*sm(0,.3,T-A.plip)+1.6*e*(1-x))*(1-x);q.G=pop*(1-x);q.VR=.5+2.5*e;q.I=.17;q.E=q.s*BC*1.1;q.VL=sm(A.slurp+.1,A.slurp+.6,T);q.K=q.VL*(1-x);q.FL=.5*e;q.BS=.030;q.M=0;q.P=0;
     fall(jc.list,{t:T,x:q.x,y:q.y,s:q.s,E:q.E,wave:0,wk:0,sx:qx,sy:qy});css('.gj-sh','opacity',1-e);
     /* الآلة تميل كأنها فهمت، ثم تُشفط */
     const gulp=sm(A.plip+.25,A.slurp-.1,T);im.style.transformOrigin=`${ix}px ${iy}px`;const r1=mix(R0,rA*1.02,sm(A.slurp-.08,A.slurp+.22,T)),M=`radial-gradient(circle at ${ix}px ${iy}px,#000 ${r1}px,transparent ${r1*1.12}px)`;im.style.webkitMaskImage=im.style.maskImage=M;const sc=Math.pow(1-Math.pow(k,1.7),.9)*(1.06-.03*gulp);im.style.transform=`translate(${(q.x-ix).toFixed(1)}px,${(q.y-iy).toFixed(1)}px) rotate(${(-3*gulp+Math.sin(T*30)*.5*gulp*(1-k)-210*k*k).toFixed(2)}deg) scale(${Math.max(.001,sc).toFixed(4)})`;if(k>=1)im.style.opacity=0}
    if(T>A.jend+.3){ph=3;hole.noPage&&hole.noPage();jk.style.display='none';/* شرارة ذهب أخيرة، ثم يستعد أفق في الظلام */
     const g=[];for(let i=0;i<34;i++){const a=R1()*6.283,v=20+120*R1();g.push(mx,h-my,A.burp+R1()*.05,.5+.5*R1(),1.3,.9,.42,R1(),Math.cos(a)*v,Math.sin(a)*v,.8+.5*R1(),2)}hole.parts&&hole.parts(g)}}
   if(ph===3){q.PW=1;q.P=1;q.M=1;q.x=mx;q.y=my;q.BS=.10;if(T>A.line+.7&&!dc)rise0();if(T>A.line-.15){const k=sm(A.line-.15,A.line+.9,T);q.D=low(w,h);q.D.a=.02;q.D.n=k*mix(mix(.34,.62,sm(A.ask,A.ask+.8,T)),1,sm(A.dress-.1,A.dress+.9,T))*(.88+.12*Math.sin((T-A.line)*2.4));q.D.o=sm(A.line-.15,A.line+.4,T);q.D.k=k;q.D.g=0;q.D.sn=-24}}
   if(ph>=2)talk()}
  else{/* الشروق */
   swap();if(ph<5){ph=5;jk.style.display='none';if(!dc)rise0();if(hole.parts){const g=[];for(let i=0;i<(lite?40:80);i++){const q=PAL[(R1()*4)|0],b=.06+.5*Math.pow(R1(),3),x=(R1()+R1()+R1()-1.5)*.55*w+low(w,h).sx;g.push(x,h-low(w,h).y+(R1()-.3)*6,A.sun-.1+R1()*1.7,1.5+1.7*R1(),q[0]*b+.1,q[1]*b+.05,q[2]*b,R1(),(x-mx)*.10,40+190*Math.pow(R1(),1.6),.5+.9*R1(),7)}hole.parts(g)}}
   const z=T-A.dawn,S=A.sun-A.dawn,Pg=A.page-A.dawn,end=A.end-A.dawn,ti=A.title-A.dawn,L0=low(w,h);talk();
   /* دفعات: خط، ثم وهج، ثم الشمس، ثم الاسم. تثبت اللقطة، ثم ترتفع كلها إلى مكانها في أول شاشة */
   const k1=sm(0,1.0,z)*.42+sm(.9,S+.55,z)*.58,up=(x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2)(clamp((z-Pg)/1.25)),fit=arc.fit,out=fit?sm(Pg+1.15,Pg+1.75,z):sm(Pg,Pg+1.0,z),sn=mix(-24,21,1-Math.pow(1-clamp((z-S+.75)/1.1),3));
   const D=q.D={...L0,a:Math.max(.02,k1),n:1-sm(0,.8,z),o:1-out,k:1-.35*up,g:sm(S-.75,S-.2,z)*(1-sm(Pg+.02,Pg+.34,z)),sn:sn+34*up};if(fit){D.y=mix(L0.y,arc.y,up);D.r=mix(L0.r,arc.r,up);D.a*=1-.5*up;D.f=.95*sm(0,.55,clamp((z-Pg)/1.25));}
   bk.style.opacity=1-sm(Pg+(fit?.95:-.05),Pg+(fit?1.15:.3),z);if(z>Pg+(fit?.95:0))root.classList.remove('gw-on');q.PW=1;q.EX=1.15;q.BS=.05;q.FL=0;q.P=1;q.M=1;q.x=D.x;q.y=D.y;
   /* الاسم فوق الأفق والشمس وراه، ثم يصغر لمكانه */
   if(z>ti-.5&&!tt._r){tt._r=1;const n=document.createElement('b'),e=document.querySelector('.hero h1');n.textContent=e?e.textContent.trim():'أفق الذكاء';tt.append(n);tt._w=n.offsetWidth||1;tt._h=n.offsetHeight;const f=fit&&e&&(()=>{const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect()})();tt._f=f&&f.width>20?[f.left+f.width/2,f.top+f.height/2,f.width]:null}
   if(tt.firstChild){const k=1-Math.pow(1-clamp((z-ti)/.8),3),n=tt.firstChild,s0=Math.min(1,(w-40)/tt._w),f=tt._f,cx=f?mix(w/2,f[0],up):w/2,cy=f?mix(L0.y-128*zf(w),f[1],up):L0.y-128*zf(w),sc=f?mix(s0,f[2]/tt._w,up):s0;tt.style.opacity=sm(0,.6,k)*(1-(fit?sm(Pg+1.55,Pg+2.0,z):sm(Pg,Pg+.6,z)));n.style.transform=`translate(${(cx-tt._w/2).toFixed(1)}px,${(cy-tt._h/2+18*(1-k)).toFixed(1)}px) scale(${sc.toFixed(4)})`}
   /* الشمس ترجع نقطة في شعار الشريط */
   {const b2=document.querySelector('header .brand svg,header .brand img'),g=clamp((z-Pg)/1.3);if(b2&&g>0&&!quick){const B=b2.getBoundingClientRect(),e=g*g*(3-2*g),yS=D.y+Math.pow(D.sx-D.x,2)/(2*D.r)-D.sn*zf(w);dot.style.filter='none';dot.style.opacity=sm(0,.10,g)*(1-sm(.93,1,g));dot.style.transform=`translate(${mix(D.sx,B.left+B.width*41/64,e).toFixed(1)}px,${mix(yS,B.top+B.height*22/64,e).toFixed(1)}px) scale(${mix(3.7,.8,sm(0,.8,g)).toFixed(3)})`}else dot.style.opacity=0;dot.firstChild.style.opacity=0}
   rise(z-Pg-(fit?.95:.2));if(z>Pg+2.4)free();if(z>=end){finish();return}}
  if(T<A.dark)talk();{const hd=ph>=1&&T<A.page+(arc.fit?.7:-.1);if(hd!==hdd){hdd=hd;root.classList.toggle('gw-hd',hd)}}hole.draw(q,w,h,dt)};
 /* بعد البلع يرجع كل شيء: محتوى أفق يصعد من خط أفقه، الأقرب للقوس أولًا */
 const zf=w=>clamp(w/390,1,1.9),low=(w,h)=>({x:w/2,y:h*.557,r:Math.max(1100,w*1.9),sx:w/2+Math.min(w*.14,180)});
 const nk=nick();let ans=null,asked=0;
 const talk=()=>{let v=null;for(const x of SAY(nk,ans))if(T>x[0]-.05&&T<x[1]+.45)v=x;if(quick)v=quick>1&&T<A.dawn+.6?[A.dawn-1.75,A.dawn+.1,'لا تخاف، نمزح معك']:null;const K=T>A.ask+.45&&T<A.rep-.15&&ans==null&&!quick;rp.classList.toggle('on',K);rp.inert=!K;if(K&&!asked){asked=1;say.textContent='لا تخاف، نمزح معك. تقدر ترد: خوّفتوني، أو كنت عارف.'}
  if(!v){ln.style.opacity=0;return}if(ln._v!==v[2]){ln._v=v[2];ln.firstChild.textContent=v[2];ln.className='gw-ln '+(v[3]||'')}const a=sm(v[0],v[0]+.32,T),z=1-sm(v[1],v[1]+.38,T);ln.style.opacity=a*z;ln.style.transform=`translateY(${(10*(1-a)-7*(1-z)).toFixed(1)}px)`;if(T>=A.rep-.12&&T<A.dress-.2&&ans==null&&!quick&&window.GW.at==null){off+=A.dress-.05-T;B.S&&B.S.jump()}};
 let arc={x:W()/2,y:H()*.4,r:Math.max(1100,W()*1.9)};
 const rise0=()=>{root.classList.remove('gw-hd');hdd=false;const w=W(),h=H(),a=o.arc&&o.arc();if(a&&a.y>60&&a.y<h-60){arc=a;arc.fit=1}else arc={x:w/2,y:h*.42,r:Math.max(1100,w*1.9)};
  dc=pieces(document.body,w,h,lite?40:70,1);dc.list.forEach(p=>{p.t0=p.e.style.transform;p.o0=p.e.style.opacity;const top=p.e.closest('header.top'),dock=p.e.closest('.dock,.fab,.fw');p.kind=top?1:dock?2:0;p.del=top?.2:dock?.95:p.e.closest('h1')?0:.12+Math.min(1,Math.abs(p.y-arc.y)/h)*.95;if(p.end&&p.end.length)p.del=Math.max(.1,Math.min(...p.end.map(k=>k.del))-.12)});rise(-1)};
 const rise=z=>{for(const p of dc?dc.list:[]){if(p.fin)continue;const k=clamp((z-p.del)/1.05),e=1-Math.pow(1-k,3.4);if(k>=1){p.fin=1;p.e.style.transform=p.t0||'';p.e.style.opacity=p.o0||'';continue}const y=p.e.matches('.hero h1')?0:p.kind===1?-30:p.kind===2?70:p.y>arc.y?Math.min(90,26+(p.y-arc.y)*.14):22;p.e.style.transform=`translate(0,${(y*(1-e)).toFixed(2)}px) scale(${(p.e.matches('.hero h1')?1:mix(.965,1,e)).toFixed(4)})`+p.base;p.e.style.opacity=(p.op*sm(0,.75,k)).toFixed(3)}};
 window.GW.seek=t=>{T=t;last=0};window.GW.t=()=>T;window.GW.ans=i=>ans=i;window.GW.vote=i=>vt.children[i].click();window.GW.rdy=()=>[stage,!!(jsh&&jsh.ok)];window.GW.q=()=>hole.q&&hole.q();raf=raf0(frame)}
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
window.GW={play,pre,warm:TX.css}})();
