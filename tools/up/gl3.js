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
