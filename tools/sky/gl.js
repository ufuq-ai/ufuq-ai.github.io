/* ================= المشهد: برامج الرسم ================= */
const HD="#version 300 es\nprecision highp float;precision highp int;precision highp sampler2D;\n";
const FSQ=HD+"in vec2 a;void main(){gl_Position=vec4(a,0,1);}";
const CAMU="uniform vec2 uR,uOff;uniform vec3 uCam,uF,uX,uU;uniform float uFo,uT;\n";
const HASH="float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}\n";
/* نسيج الضجيج: أربع سحب مختلفة تتكرر بلا حواف */
const NOISE=HD+"out vec4 O;uniform vec2 uR;"+HASH+`float n2(vec2 x,float w){vec2 i=floor(x),f=fract(x);f=f*f*f*(f*(f*6.-15.)+10.);vec2 j=mod(i+1.,w);i=mod(i,w);return mix(mix(h2(i),h2(vec2(j.x,i.y)),f.x),mix(h2(vec2(i.x,j.y)),h2(j),f.x),f.y);}
float fb(vec2 u,float w,float s){float a=.5,r=0.;for(int i=0;i<6;i++){r+=a*n2(u*w+s*vec2(17.,31.),w);w*=2.;a*=.5;}return r;}
void main(){vec2 u=gl_FragCoord.xy/uR;float a=fb(u,4.,0.),b=fb(u,6.,1.),r=1.-abs(2.*fb(u,5.,2.)-1.);vec2 q=u+vec2(a,b)*.22;O=vec4(a,b,r*r,fb(q,5.,3.));}`;
/* نسيج المجرّة: ذراعان، وممرات غبار، وعُقد وردية تولد فيها النجوم */
const GALX=HD+"out vec4 O;uniform vec2 uR;uniform sampler2D uN;uniform float uK;"+HASH+`void main(){vec2 p=(gl_FragCoord.xy/uR*2.-1.)*1.25;float r=length(p)+1e-4,t=atan(p.y,p.x),ph=t-uK*log(r);
 vec4 n=texture(uN,p*1.1),m=texture(uN,p*2.7+.3),w=texture(uN,p*.6+.7);float d=(n.r-.5)*1.5+(m.g-.5)*.5;
 float arm=pow(.5+.5*cos(2.*(ph+d*.55)),2.2),ln=pow(.5+.5*cos(2.*(ph+.42+d*.7)),6.),ed=smoothstep(1.18,.62,r+(w.r-.5)*.5);
 float a=arm*(.35+1.5*pow(n.a,1.5))*exp(-r*1.35)*ed;a*=1.-.72*ln*smoothstep(.08,.3,r)*(.4+m.b);
 float o=exp(-r*4.6)*.8+exp(-r*r*70.)*1.5+.10*exp(-r*1.8)*ed;o*=1.-.45*ln*smoothstep(.10,.3,r);
 float k=pow(max(m.a-.52,0.)*3.2,2.)*arm*ed*smoothstep(.12,.3,r)*exp(-r*.7);
 O=vec4(sqrt(clamp(vec3(a,o,k)*.5,0.,1.)),1.);}`;
/* الخلفية: ليل، وسديم بعيد، وقرص المجرّة طبقات يمر بينها النظر */
const BG=HD+"out vec4 O;"+CAMU+`uniform sampler2D uN,uG;uniform float uRg,uGrot,uGal,uWave,uDim;uniform vec3 uMe;
void main(){vec2 v=(gl_FragCoord.xy-.5*uR)/uR.y-uOff;vec3 d=normalize(uF*uFo+uX*v.x+uU*v.y);float y=d.y;
 vec3 c=mix(vec3(.021,.013,.060),vec3(.0045,.0035,.018),smoothstep(-.1,.75,abs(y)));
 vec2 q=d.xz/(abs(y)+.55);vec4 a=texture(uN,q*.42+.1),b=texture(uN,q*.95+a.rg*.25);float nb=pow(clamp(a.a*1.25+b.r*.5-.72,0.,1.),1.7);
 c+=nb*mix(vec3(.20,.07,.46),vec3(.05,.15,.42),b.g)*(.30+.5*uGal)*.42;
 if(uGal>.001){vec3 g=vec3(0);float cs=cos(uGrot),sn=sin(uGrot);
  for(int i=0;i<7;i++){float h=(float(i)-3.)*(.030+.0115*uRg);float t=(h-uCam.y)/y;if(t<=0.||t>400.)continue;vec3 p=uCam+d*t;float r=length(p.xz)/uRg;if(r>1.25)continue;
   vec2 z=vec2(cs*p.x+sn*p.z,-sn*p.x+cs*p.z)/uRg/1.25*.5+.5;vec3 k=texture(uG,z).rgb;k*=k*2.;
   float th=exp(-abs(float(i)-3.)*.42),fr=smoothstep(.8,8.5,t),wv=smoothstep(0.,1.4,uWave-length(p-uMe));
   vec3 e=k.r*mix(vec3(.36,.22,1.05),vec3(.20,.42,1.10),smoothstep(.25,.95,r))+k.g*mix(vec3(1.35,.86,.50),vec3(.75,.42,.62),smoothstep(.0,.55,r))+k.b*vec3(1.5,.32,.72)*(abs(float(i)-3.)<1.5?1.7:0.);
   g+=e*th*fr*wv;}
  c+=g*uGal*min(.30/max(abs(y),.045),2.2)*.62;
  float tc=max(dot(-uCam,d),0.);float bd=length(uCam+d*tc)/uRg;c+=vec3(1.25,.74,.42)*exp(-bd*bd*160.)*.55*uGal*smoothstep(0.,1.5,uWave-length(uMe));}
 O=vec4(c*uDim,1.);}`;
/* موضع كل نجمة: بين ترتيب الليالي وترتيب الاهتمامات */
const MOR=`uniform float uMo;uniform vec2 uDn;vec3 dnc(vec3 p,float g){float k=uDn.y*(1.-step(.5,abs(g-uDn.x)));p.x+=sin(uT*6.3+p.z*1.15)*.13*k;p.z-=abs(sin(uT*6.3))*.16*k;return p;}vec3 mor(vec3 A,vec3 B,float s){float m=clamp(uMo*1.7-s*.7,0.,1.);m=m*m*(3.-2.*m);vec3 p=mix(A,B,m);p.y+=sin(m*3.14159)*(.9+2.2*s);return p;}
vec3 prj(vec3 p){vec3 c=p-uCam;float z=dot(c,uF);return vec3(vec2(dot(c,uX),dot(c,uU))/max(z,1e-3)*uFo+uOff,z);}
`;
const STV=HD+"in vec2 a;in vec3 iA,iB,iC;in vec4 iD;in vec2 iE;"+CAMU+MOR+`uniform float uCnt,uWave,uPx,uDay,uFoc,uAl;uniform vec3 uMe;uniform vec4 uPu;uniform float uGrp;out vec2 q;flat out vec4 vC;flat out vec3 vS;
void main(){vec3 P=dnc(mor(iA,iB,iD.w),iE.y),s=prj(P);float st=iD.y,on=clamp((uCnt-iD.x)*.5,0.,1.),dw=uWave-distance(P,uMe),w=smoothstep(0.,.5,dw),fl=exp(-dw*dw*5.)*step(-.2,dw);{float pd=distance(P.xz,uPu.xy)-uPu.z;fl+=uPu.w*exp(-pd*pd*3.2);}
 float sz=.0085*(.75+.30*st)*(1.+fl*.8),r=sz/max(s.z,.02)*uFo,rm=uPx*(.66+.13*st),L=.42+.42*st*st*.55+.25*st;float k=min(pow(r/rm,.55),1.);r=max(r,rm);r=min(r,uPx*7.);
 float same=uGrp>=0.?(abs(iE.y-uGrp)<.5?1.25:.16):uDay<0.?1.:(abs(iE.x-uDay)<.5?1.35:.62);L*=(.13+.87*k)*same*on*w*uAl*(.80+.20*sin(uT*(1.2+iD.w*2.6)+iD.w*70.))*(1.+fl*3.5);if(abs(iD.x-uFoc)<.25)L=0.;
 float E=st>2.5?mix(9.,24.,k):9.;vS=vec3(st,E,k);vC=vec4(iC,L);q=a*E;if(s.z<.06||L<.002){gl_Position=vec4(3,3,3,1);return;}
 vec2 u=s.xy+a*E*r;gl_Position=vec4(u*vec2(2.*uR.y/uR.x,2.),0,1);}`;
const STF=HD+`in vec2 q;flat in vec4 vC;flat in vec3 vS;out vec4 O;void main(){float d=length(q);float c=exp(-d*d*.85),h=.34/(1.+d*d*.75)*smoothstep(9.,3.,d);vec3 k=mix(vC.rgb*1.5,vec3(1.,.985,.96),.25+.65*vS.z)*c*1.5+vC.rgb*(h+c*.6);
 if(vS.x>2.5){vec2 a=abs(q);float g=smoothstep(vS.y,4.,d);k+=(vC.rgb*.75+.25)*g*(exp(-a.y*1.9-a.x*.13)+exp(-a.x*1.9-a.y*.13))*.42*vS.z*vS.z;}
 O=vec4(k*vC.a,0.);}`;
/* الغبار: نجوم بعيدة لا تُلمس، تملأ المجرّة ولا تُحسب على أحد */
const DUV=HD+"in vec2 a;in vec4 iP;in vec2 iQ;"+CAMU+`uniform float uRg,uGrot,uGal,uWave,uPx,uDim;uniform vec3 uMe;out vec2 q;flat out vec4 vC;
vec3 prj(vec3 p){vec3 c=p-uCam;float z=dot(c,uF);return vec3(vec2(dot(c,uX),dot(c,uU))/max(z,1e-3)*uFo+uOff,z);}
void main(){vec3 P=iP.xyz;float L=iP.w,al;if(iQ.x<.5){float c=cos(uGrot),s=sin(uGrot);P=vec3(c*P.x-s*P.z,P.y,s*P.x+c*P.z)*uRg;al=uGal*smoothstep(0.,1.,uWave-distance(P,uMe));}else{P=uCam+P*50.;al=.30+.45*uGal;}
 vec3 s=prj(P);float r=uPx*(iQ.x<.5?.62:.72)*(.8+.7*iQ.y);L*=al*uDim*(.7+.3*sin(uT*(1.+iQ.y*3.)+iQ.y*90.));if(iQ.x<.5)L*=smoothstep(.2,1.2,s.z);
 q=a*2.6;vC=vec4(iQ.x<.5?mix(vec3(1.,.82,.66),vec3(.66,.70,1.),smoothstep(.1,.55,length(iP.xz))):mix(vec3(.75,.82,1.),vec3(1.,.88,.74),iQ.y),L);
 if(s.z<.05||L<.004){gl_Position=vec4(3,3,3,1);return;}gl_Position=vec4((s.xy+a*2.6*r)*vec2(2.*uR.y/uR.x,2.),0,1);}`;
const DUF=HD+"in vec2 q;flat in vec4 vC;out vec4 O;void main(){O=vec4(vC.rgb*vC.a*exp(-dot(q,q)),0.);}";
/* الخيوط بين النجوم */
const LNV=HD+"in vec2 a;in vec3 iA,iB,iG,iH;in vec4 iD;"+CAMU+MOR+`uniform float uCnt,uWave,uPx,uDay,uAl,uKind,uDrw;uniform vec3 uMe;out vec3 q;flat out vec4 vC;
void main(){vec3 P=dnc(mor(iA,iB,iD.y),iD.w),Q=dnc(mor(iG,iH,iD.z),iD.w);vec3 s=prj(P),e=prj(Q);float on=clamp((uCnt-iD.x)*.5,0.,1.)*smoothstep(.2,1.,uWave-max(distance(P,uMe),distance(Q,uMe)));
 float me=step(.5,uDay+1.)*(1.-step(.5,abs(iD.w-uDay)));float al=on*uAl*mix(.10,.85,me);float z=min(s.z,e.z);al*=smoothstep(.08,.4,z);
 if(z<.06||al<.003){gl_Position=vec4(3,3,3,1);return;}
 vec2 d=e.xy-s.xy;float l=length(d);vec2 t=d/max(l,1e-5),n=vec2(-t.y,t.x);float g=min(uPx*4.5,l*.3);vec2 p0=s.xy+t*g,p1=mix(p0,e.xy-t*g,uDrw);float w=uPx*4.5;
 vec2 u=mix(p0,p1,a.x*.5+.5)+n*a.y*w;q=vec3(a.y*4.5,a.x*.5+.5,l/uPx);vC=vec4(mix(vec3(.50,.36,1.),vec3(1.,.80,.50),me),al);gl_Position=vec4(u*vec2(2.*uR.y/uR.x,2.),0,1);}`;
const LNF=HD+"in vec3 q;flat in vec4 vC;out vec4 O;void main(){float x=q.x*q.x;O=vec4(vC.rgb*vC.a*(exp(-x*2.6)*.75+exp(-x*.28)*.10),0.);}";
/* النجمة عن قرب، وولادتها، وثقب أسود في القلب */
const HEV=HD+"in vec2 a;"+CAMU+`uniform vec3 uP;uniform float uRad,uExt;out vec2 q;
void main(){vec3 c=uP-uCam;float z=dot(c,uF);vec2 s=vec2(dot(c,uX),dot(c,uU))/max(z,1e-3)*uFo+uOff;q=a*uExt;if(z<.03){gl_Position=vec4(3,3,3,1);return;}gl_Position=vec4((s+a*uExt*uRad/z*uFo)*vec2(2.*uR.y/uR.x,2.),0,1);}`;
const HEF=HD+`in vec2 q;out vec4 O;uniform sampler2D uN;uniform float uT,uStg,uBir,uHa,uExt,uKind,uAAp;uniform vec3 uC1,uC2,uC3;
mat2 rt(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
void main(){float d=length(q),an=atan(q.y,q.x)/6.28318;float ed=smoothstep(uExt,uExt*.45,d);vec3 c=vec3(0);float al=0.;
 if(uKind>.5){/* الثقب الأسود */
  vec2 p=rt(.28)*q;float sh=smoothstep(1.+uAAp,1.-uAAp,d);al=sh;vec3 g1=vec3(1.7,1.15,.62),g2=vec3(1.2,.42,.30);
  float ph=exp(-pow((d-1.07)*13.,2.));c+=g1*ph*2.2;
  float a2=an*2.;float sw=texture(uN,vec2(an*3.+.35/d+uT*.05,d*.22)).a;float rb=exp(-pow((d-1.42)*3.4,2.))*(.45+1.1*sw)*(p.y>0.?1.:.55);c+=mix(g1,g2,smoothstep(1.2,1.9,d))*rb*1.1*(1.-sh);
  vec2 e=vec2(p.x,p.y*6.5);float r=length(e),ea=atan(e.y,e.x)/6.28318;float dn=smoothstep(1.35,1.8,r)*smoothstep(5.2,2.0,r)*(.30+1.5*texture(uN,vec2(ea*3.+1.4/r+uT*.09,r*.13)).a);float fr=p.y<0.||r>1.?1.:0.;
  float front=smoothstep(.12,-.05,p.y);dn*=mix(1.-sh,1.,front);vec3 dc=mix(vec3(1.9,1.5,1.05),g2,smoothstep(1.6,4.4,r))*dn*(1.25-.35*p.x/max(r,.1)*2.);c+=dc*1.25;c+=g2*.10*exp(-d*.9)*(1.-sh);
  O=vec4(c*uHa*ed*.72,al*uHa);return;}
 float S=uStg,lit=1.-step(.0001,uBir)*(1.-step(1.,uBir));
 if(uBir>=1.){
  float aa=uAAp;float ds=smoothstep(1.+aa,1.-aa,d);al=ds;
  if(d<1.02){float z=sqrt(max(1.-d*d,0.));vec2 m=vec2(atan(q.x,z)/6.28318+uT*.012,q.y*.30);vec4 n=texture(uN,m*2.1),k=texture(uN,m*4.6+n.rg*.18+uT*.004);
   float ht=.30+.55*n.a+.55*k.b;float cr=smoothstep(.52,.86,k.b*.8+n.b*.45);float f=clamp(S,0.,1.);
   vec3 em=mix(uC1*.10+uC2*cr*1.7,uC1*.34+mix(uC1,uC2,.6)*pow(ht,3.)*1.75,f);em+=vec3(1.,.95,.88)*pow(ht,3.2)*(.06+.07*S)*f;em*=.30+.80*z;em+=uC3*pow(1.-z,2.2)*.75;em+=uC1*.16*(1.-f);em*=.54+.05*S;c+=em*ds;}
  float o=max(d-1.,0.);vec4 ry=texture(uN,vec2(an*2.+uT*.004,d*.07-uT*.012)),rz=texture(uN,vec2(an*5.-uT*.006,d*.10-uT*.02));
  float co=exp(-o*(2.6-.32*S))*(.55+1.1*ry.a)+pow(ry.b*rz.a*1.7,2.2)*exp(-o*(1.05-.12*S))*(.4+.35*S);c+=uC3*co*(.34+.085*S)*(1.-ds);c+=uC1*.07*exp(-o*.8)*(1.-ds);
  if(S>2.5){vec2 a=abs(rt(.0)*q);float g=min(S-2.5,1.);c+=(uC3*.7+.35)*(exp(-a.y*7.)*exp(-a.x*.38)+exp(-a.x*7.)*exp(-a.y*.42))*g*.55*(1.-ds*.85);c+=uC2*exp(-pow((d-3.1)*7.,2.))*.09*g;}
  if(S>3.5){float w=uT*.75;vec2 dr=normalize(vec2(cos(w),.42*sin(w)+.30));float fs=.55+.45*abs(cos(w));for(int i=0;i<2;i++){float sg=i==0?1.:-1.;float x=dot(q,dr)*sg,y=dot(q,vec2(-dr.y,dr.x));if(x>.4){float wd=.12+.13*x;c+=(uC2*.6+.5)*exp(-y*y/(wd*wd))*exp(-x*.20)*.50*fs*(1.-ds)*(.75+.5*texture(uN,vec2(x*.12-uT*.25,y*.2)).a);}}}
 }else{/* سحابة تدور وتنهار على نفسها */
  float k=uBir;vec2 p=rt(-.30)*q;vec2 e=vec2(p.x,p.y*3.1);float r=length(e)+.001,ea=atan(e.y,e.x)/6.28318;float R=mix(6.,2.3,k);
  vec4 n=texture(uN,vec2(ea*2.+1.1/r+uT*(.05+.22*k),r*.11+uT*.015)),m=texture(uN,vec2(ea*4.+1.8/r+uT*(.09+.4*k),r*.2));
  float dn=pow(n.a*.75+m.b*.5,2.6)*exp(-r/R*1.7)*smoothstep(.1,.9,r)*k*(1.1+1.6*k);c+=mix(uC2,uC1,smoothstep(.4,3.6,r))*dn*2.6;
  float gl=k*k;c+=(uC2*.6+.5)*gl*1.5*exp(-d*d*(9.-5.*k))+uC3*gl*.55/(1.+d*d*2.);
  float jt=smoothstep(.55,1.,k);vec2 j=abs(p);c+=(uC3*.6+.45)*jt*exp(-pow(j.x/(.07+.045*j.y),2.))*exp(-j.y*.42)*smoothstep(.1,.6,j.y)*(.6+.8*texture(uN,vec2(p.x*.4,j.y*.18-uT*.9)).a)*1.2;}
 O=vec4(max(c,0.)*uHa*ed,al*uHa);}`;
/* الدمج: السماء + الأرض + الشخصية + التوهج + الألوان */
const CMP=HD+`out vec4 O;uniform sampler2D uA,uB,uC,uE,uN;uniform vec2 uR,uD,uShk;uniform float uT,uM,uFl,uBl,uGr,uLit,uCk,uCl,uVg;uniform vec4 uBox,uSh,uEy;uniform vec3 uLc,uSp;uniform float uEa,uEs,uKk,uFt,uLx;uniform sampler2D uKm;uniform vec4 uKb;
vec3 dec(vec4 c){return c.rgb*c.rgb*8.;}vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec3 grade(vec3 x){x*=.86;float l=dot(x,vec3(.25,.6,.15));x=max(mix(vec3(l),x,1.16),0.);x=pow(aces(x),vec3(1./2.2));return mix(x,x*x*(3.-2.*x),.30);}
vec4 chr(vec2 v){vec2 q=(v-uBox.xy)/uBox.zw*.5+.5;if(uCk<.002||q.x<0.||q.y<0.||q.x>1.||q.y>1.)return vec4(0);vec4 c=texture(uB,q);vec2 e=uEy.w>.01?vec2(1):smoothstep(vec2(0),vec2(.06),q)*smoothstep(vec2(1),vec2(.94),q);
 vec3 x=dec(c)*mix(vec3(.030,.026,.060),vec3(1.),uCl);return vec4(x*uCk*e.x*e.y,c.a*uCk);}
/* الشبّة أمام الشخصية */
vec4 fgd(vec2 v){vec4 a=chr(v);if(uKk<.01)return a;vec2 q=(v-uKb.xy)/uKb.zw*.5+.5;if(q.x<0.||q.y<0.||q.x>1.||q.y>1.)return a;vec4 k=texture(uKm,q);vec2 e=smoothstep(vec2(0),vec2(.05),q)*smoothstep(vec2(1),vec2(.95),q);k=vec4(dec(k),k.a)*uKk*e.x*e.y;return vec4(a.rgb*(1.-k.a)+k.rgb,a.a+k.a-a.a*k.a);}
/* كثبان أمام السماء */
float du1(float x){return -.262+mix(.030*cos(x*6.2+.35)+.010*sin(x*15.+1.),.036-.30*(x-.02)*(x-.02),uFt);}float du2(float x){return -.205+.020*sin(x*9.+2.1)+.012*sin(x*21.);}float du3(float x){return -.185+.013*sin(x*17.+.4);}
vec4 land(vec2 v){float s=(1.-uGr)*.62,y=v.y+s,aa=1.3/uR.y;vec4 o=vec4(0);if(uGr<.003||y>-.10)return o;vec3 L=uLc*uLit;
 float h=du3(v.x),k=smoothstep(h+aa,h-aa,y);o=mix(o,vec4(vec3(.018,.012,.045)+L*.012,1.),k);
 float lx=v.x-uLx;h=du2(v.x);k=smoothstep(h+aa,h-aa,y);float e=h-y;o=mix(o,vec4(vec3(.0085,.006,.026)+L*(.05*exp(-e*34.)+.012)*exp(-lx*lx*14.),1.),k);
 h=du1(v.x);k=smoothstep(h+aa,h-aa,y);e=max(h-y,0.);vec2 g=vec2(v.x*2.2+y*1.1,e*(15.-22.*e)+v.x*.9);float rp=texture(uN,g*vec2(.35,1.)).b,rq=texture(uN,g*vec2(1.3,2.6)+.4).r;
 vec3 sd=vec3(.0048,.0036,.015)+vec3(.012,.008,.03)*rp*exp(-e*7.)+L*(.30*(.35+rp*.9)*(.75+.5*rq)*exp(-dot(vec2(lx,e*1.15),vec2(lx,e*1.15))*26.)+.32*exp(-e*170.)*exp(-lx*lx*18.));
 sd*=1.-.55*uCk*exp(-dot(vec2(v.x-uBox.x,(e-.012)*2.6)*13.,vec2(v.x-uBox.x,(e-.012)*2.6)*13.))*step(.5,uGr);
 return mix(o,vec4(sd,1.),k);}
void main(){vec2 u=gl_FragCoord.xy/uR;
 if(uM<.5){vec3 s=vec3(0);for(int i=0;i<16;i++){vec2 q=u+(vec2(float(i&3),float(i>>2))-1.5)*.25*uD;vec2 v=(q-.5)*vec2(uR.x/uR.y,1.);vec4 c=fgd(v);vec4 g=land(v);s+=max(texture(uA,q).rgb-.55,0.)*(1.-c.a)*(1.-g.a)*step(uEy.w,.01)+max(c.rgb-.75*max(c.a,.6),0.)+max(g.rgb-.6,0.);}O=vec4(sqrt(min(s/16.,8.)/8.),1.);return;}
 if(uM<1.5){float w[5]=float[](.227,.194,.121,.054,.016);vec3 s=dec(texture(uA,u))*w[0];for(int i=1;i<5;i++){vec2 o=uD*float(i)*1.35;s+=(dec(texture(uA,u+o))+dec(texture(uA,u-o)))*w[i];}O=vec4(sqrt(min(s,8.)/8.),1.);return;}
 if(uM>2.5){vec4 c=texture(uB,u);vec3 x=dec(c);float al=clamp(max(c.a,max(x.r,max(x.g,x.b))*.5),0.,1.);x=grade(x);O=vec4(x*al,al);return;}
 float as=uR.x/uR.y;vec2 v=(u-.5)*vec2(as,1.);vec2 sv=v-uSh.xy;float sd=length(sv),rg=exp(-pow((sd-uSh.z)*16.,2.))*uSh.w;vec2 q=u+uShk-(sv/max(sd,.01))*rg*.030/vec2(as,1.);
 vec3 x;if(uEy.w>.01){/* السماء كلها داخل العين */
   vec4 c=chr(v);vec2 e=(v-uEy.xy)/uEy.z;float m=smoothstep(1.,.90,length(e*vec2(1.,uEa)))*uEy.w;x=c.rgb;x+=texture(uA,clamp(e*uEs/vec2(as,1.)+.5,0.,1.)).rgb*m*1.15;}
 else{x=texture(uA,q).rgb;
  float hz=exp(-max(v.y+.20+(1.-uGr)*.62,0.)*9.);x+=uGr*(vec3(.085,.030,.165)*hz+vec3(.42,.17,.16)*exp(-max(v.y+.195,0.)*26.)*exp(-pow(v.x-.09,2.)*22.)*.55);
  vec2 lv=(q-.5)*vec2(as,1.);vec4 g=land(lv);x=x*(1.-g.a)+g.rgb;vec4 c=fgd(lv);x=x*(1.-min(c.a,1.))+c.rgb+c.a*uLc*uLit*(1.-uCl)*.25*smoothstep(-.1,.2,lv.y-uBox.y);x+=uLc*rg*.55;}
 vec3 b=dec(texture(uC,q)),w=dec(texture(uE,q));x+=(b*.50+w*.40)*uBl;x+=uSp*(exp(-sd*9.)*.8+exp(-sd*sd*60.)*.5);
 vec2 vv=u-.5;x*=1.-dot(vv,vv)*uVg;x=mix(grade(x),vec3(1.,.985,1.),uFl);x+=(fract(sin(dot(floor(gl_FragCoord.xy)+uT,vec2(12.9898,78.233)))*43758.5453)-.5)*.016;O=vec4(x,1.);}`;

/* الشبّة: نار ودلّة وفنجال، كلها مجسّمة بالحساب */
const CAMPF=HD+`out vec4 O;uniform vec2 uR;uniform sampler2D uN;uniform float uT,uPour,uFill,uCup,uFl;
#define sat(x) clamp(x,0.,1.)
mat2 rt(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float cap2(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=sat(dot(pa,ba)/dot(ba,ba));return length(pa-ba*h)-mix(r1,r2,h);}
float ell(vec3 p,vec3 r){float k=length(p/r);return k*(k-1.)/max(length(p/(r*r)),1e-4);}
float cn(vec2 q,float y0,float r0,float y1,float r1){float t=sat((q.y-y0)/(y1-y0)),s=(r1-r0)/(y1-y0);return max((q.x-mix(r0,r1,t))/sqrt(1.+s*s),max(y0-q.y,q.y-y1));}
float tor(vec3 p,float R,float r){return length(vec2(length(p.xz)-R,p.y))-r;}
float gD,gM;void U(float d,float m){if(d<gD){gD=d;gM=m;}}
const vec3 CP=vec3(.36,0.,.62);const vec2 TIP=vec2(-.55,.80);
vec3 dPos(){float k=uPour;vec2 t=rt(-.80*k)*TIP;vec3 e=vec3(CP.x+uCup-t.x,.62-t.y,CP.z);return mix(vec3(1.08,0.,.12),e,smoothstep(0.,1.,k))+vec3(0,.22*sin(3.14159*k),0);}
vec3 dD;mat2 dR;
float dallah(vec3 p){vec3 q=p-dD;q.xy=dR*q.xy;if(length(q-vec3(0,.5,0))>.95)return length(q-vec3(0,.5,0))-.80;vec2 c=vec2(length(q.xz),q.y);
 float b=max(ell(q-vec3(0,.245,0),vec3(.315,.265,.315)),.02-q.y);b=smin(b,cn(c,.40,.165,.64,.125)-.01,.16);b=smin(b,cn(c,.63,.125,.75,.185)-.012,.05);b=min(b,cn(c,.75,.205,.785,.195)-.008);
 b=min(b,cn(c,.785,.185,.92,.045)-.012);b=min(b,length(q-vec3(0,.965,0))-.042);b=min(b,cap2(q,vec3(0,.98,0),vec3(0,1.09,0),.022,.008));b=min(b,tor(q-vec3(0,.415,0),.178,.016));
 vec3 s=q;s.z*=1.35;float sp=min(cap2(s,vec3(-.13,.44,0),vec3(-.34,.60,0),.10,.058),cap2(s,vec3(-.34,.60,0),vec3(-.55,.80,0),.058,.018));sp=max(sp,-cap2(s,vec3(-.36,.67,0),vec3(-.58,.88,0),.03,.03));b=smin(b,sp,.05);
 float h=min(min(cap2(q,vec3(.15,.70,0),vec3(.36,.72,0),.03,.026),cap2(q,vec3(.36,.72,0),vec3(.42,.44,0),.026,.03)),cap2(q,vec3(.42,.44,0),vec3(.26,.18,0),.03,.034));return min(b,h)*.82;}
float map(vec3 p){gD=1e3;gM=0.;
 for(int i=0;i<8;i++){float a=float(i)*.785+.2;vec3 c=vec3(cos(a)*.50,.045,sin(a)*.42);U(ell(p-c,vec3(.125+.02*sin(a*5.),.085+.02*cos(a*7.),.11)),1.);}
 for(int i=0;i<4;i++){float a=float(i)*.79+.35;vec3 d=vec3(cos(a),0.,sin(a));U(cap2(p,d*-.40+vec3(0,.06,0),d*.30+vec3(0,.25,0),.062,.048),2.);}
 U(ell(p-vec3(0,.03,0),vec3(.33,.10,.27)),7.);
 U(dallah(p),3.);
 vec3 c=p-CP-vec3(uCup,0,0);vec2 r=vec2(length(c.xz),c.y);float cu=max(cn(r,.02,.085,.20,.15)-.008,-cn(r,.045,.075,.30,.158));U(cu*.8,4.);float lv=.05+.105*uFill;if(uFill>.01)U(max(cn(r,.045,.08,.22,.152),c.y-lv),5.);
 if(uPour>.86){vec2 t=rt(-.80*uPour)*TIP;float top=dD.y+t.y;vec3 w=c;float y=clamp(w.y,lv,top);U(length(vec3(w.x+.006*sin(w.y*30.+uT*30.),w.y-y,w.z))-.013,6.);}
 return gD;}
vec3 nrm(vec3 p){vec2 e=vec2(.0018,-.0018);return normalize(e.xyy*map(p+e.xyy)+e.yyx*map(p+e.yyx)+e.yxy*map(p+e.yxy)+e.xxx*map(p+e.xxx));}
vec3 env(vec3 d){float f=exp(-dot(d-normalize(vec3(-.7,.1,.35)),d-normalize(vec3(-.7,.1,.35)))*3.);return mix(vec3(.05,.03,.12),vec3(.16,.10,.36),sat(d.y*.5+.5))+vec3(2.2,.95,.32)*f*uFl+vec3(.9,.8,1.1)*smoothstep(.72,.95,dot(d,normalize(vec3(.35,.8,.45))))*.7;}
vec4 flame(vec2 p){p.y-=.06;float h=p.y/(1.18*uFl);if(h<-.05||h>1.25)return vec4(0);float t=uT;vec2 n=texture(uN,vec2(p.x*.42+.1,p.y*.30-t*.50)).rg-.5,m=texture(uN,vec2(p.x*.9-.2,p.y*.62-t*.86)).ga-.5;
 float x=p.x+(n.x*.75+m.x*.42)*(.10+.62*max(h,0.));float w=.30*pow(sat(1.-h),.72)*smoothstep(-.07,.13,h)+.004;float d=1.-abs(x)/w;d+=(m.y+n.y)*(.35+1.3*max(h,0.));float k=smoothstep(.0,.85,d)*smoothstep(1.22,.55,h);
 float c=smoothstep(.35,1.5,d+.42*(1.-h));vec3 o=mix(vec3(.95,.13,.07),vec3(1.9,.62,.12),smoothstep(.05,.55,k));o=mix(o,vec3(2.6,1.85,.80),c*c);o+=vec3(.35,.10,.70)*smoothstep(.30,.0,k)*k*1.8;return vec4(o*k*1.25,k*.55);}
void main(){vec2 uv=(gl_FragCoord.xy-.5*uR)/uR.y;vec3 ro=vec3(0,1.25,6.4),ta=vec3(0,.70,0),f=normalize(ta-ro),r=normalize(cross(f,vec3(0,1,0))),u=cross(r,f);float F=3.25;vec3 rd=normalize(f*F+uv.x*r+uv.y*u);dD=dPos();dR=rt(.80*uPour);
 float t=5.0,m=0.,px=1./(F*uR.y),mn=1e3,ft=0.;bool hit=false;for(int i=0;i<72;i++){float d=map(ro+rd*t);if(d<t*px*.5){hit=true;m=gM;break;}if(d/t<mn){mn=d/t;ft=t;}t+=d;if(t>8.2)break;}
 vec3 col=vec3(0);float al=0.;float fk=.92+.12*sin(uT*11.)*sin(uT*7.3);vec3 L=vec3(0,.50,.16);
 if(hit){vec3 p=ro+rd*t,n=nrm(p),l=L-p;float d2=dot(l,l);l=normalize(l);float df=sat(dot(n,l)*.75+.25)/(.35+d2*1.25)*fk*uFl;vec3 fc=vec3(2.5,1.02,.36)*df;float fr=pow(1.-sat(dot(n,-rd)),3.);vec3 am=vec3(.20,.15,.42)*(.45+.55*n.y);vec3 R=reflect(rd,n);al=1.;
  if(m<1.5){float g=texture(uN,p.xz*1.7+p.y).r;col=vec3(.20,.17,.24)*(.6+.8*g)*(fc+am)+fr*vec3(.20,.12,.42)*.5;}
  else if(m<2.5){float g=texture(uN,vec2(p.x*2.+p.z,p.y*3.)).b,e=smoothstep(.36,.10,length(p.xz))*smoothstep(.2,.75,texture(uN,p.xz*2.+uT*.02).a+.2);col=vec3(.20,.095,.05)*(.5+g)*(fc+am)+vec3(2.4,.50,.08)*e*uFl*(.6+.4*sin(uT*3.+p.x*9.));}
  else if(m<3.5){vec3 q=p-dD;q.xy=dR*q.xy;float en=smoothstep(.45,.6,sin(atan(q.z,q.x)*14.)*sin(q.y*46.))*smoothstep(.10,.16,q.y)*smoothstep(.36,.30,q.y);vec3 br=mix(vec3(1.,.66,.26),vec3(.74,.40,.14),en);col=br*(env(R)*1.15+fc*.42+am*.5)+br*fr*vec3(.7,.5,1.1)*.8;}
  else if(m<4.5){vec3 c=p-CP-vec3(uCup,0,0);float an=atan(c.z,c.x);float bd=smoothstep(.012,.004,abs(c.y-.182))+smoothstep(.5,.7,sin(an*9.))*smoothstep(.022,.012,abs(c.y-.125));vec3 b=mix(vec3(.96,.92,.98),vec3(.50,.26,.95),sat(bd));col=b*(fc*.62+am*1.4+.10)+env(R)*.10+fr*.12;}
  else if(m<5.5){col=vec3(.80,.46,.12)*(fc*.8+am+.16)+env(R)*.18;}
  else if(m<6.5){col=vec3(1.25,.74,.22)*(.55+fc*.5);}
  else{float e=texture(uN,p.xz*2.3+vec2(uT*.03,0.)).a;col=vec3(.10,.04,.03)+vec3(3.,.70,.10)*smoothstep(.35,.75,e)*uFl;}
 }else{/* ظل على الرمل */float tg=-ro.y/rd.y;vec3 p=ro+rd*tg;if(rd.y<0.){float s=.62*exp(-dot((p.xz-dD.xz)/vec2(.40,.30),(p.xz-dD.xz)/vec2(.40,.30)))*sat(1.-dD.y*2.)+.5*exp(-dot((p.xz-CP.xz-vec2(uCup,0.))/vec2(.15,.12),(p.xz-CP.xz-vec2(uCup,0.))/vec2(.15,.12)))+.45*exp(-dot(p.xz/vec2(.62,.50),p.xz/vec2(.62,.50)));al=sat(s);}float a=smoothstep(px*1.5,0.,mn);al=max(al,a*.6);}
 float tf=-ro.z/rd.z;vec3 fp=ro+rd*tf;vec4 fl=flame(fp.xy);if(hit&&t<tf-.02)fl*=0.;col=col*(1.-fl.a*.6)+fl.rgb;al=max(al,fl.a);col+=vec3(1.2,.42,.12)*exp(-dot((fp.xy-vec2(0,.42))*vec2(1.5,1.1),(fp.xy-vec2(0,.42))*vec2(1.5,1.1))*2.6)*.16*fk*uFl;
 {/* بخار الفنجال */vec2 s=fp.xy-CP.xy-vec2(uCup,.30);float st=smoothstep(0.,.1,s.y)*smoothstep(.75,.1,s.y)*exp(-pow((s.x+.08*sin(s.y*9.-uT*1.6))*9.,2.))*texture(uN,vec2(s.x*.8,s.y*.6-uT*.12)).a;col+=vec3(.7,.6,.9)*st*.35*uFill;}
 O=vec4(sqrt(min(max(col,0.),8.)/8.),al);}`;
