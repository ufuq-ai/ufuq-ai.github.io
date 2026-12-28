#version 300 es
/* «نجمتك تعيش»: السماء والنجم. كل المسافات ببكسل CSS، والصفر أعلى يسار الشاشة */
precision highp float;
out vec4 o;
uniform vec2 uRes;      /* حجم الشاشة ببكسل CSS */
uniform float uPx,uT;   /* كثافة الرسم، والوقت */
uniform vec2 uC;        /* مركز النجم */
uniform float uHz;      /* ارتفاع خط الأفق */
uniform float uR;       /* نصف قطر النجم */
uniform vec3 uA,uB,uD;  /* لونه، وقلبه الفاتح، وظله */
uniform float uAct,uSpin,uGlow,uFlare; /* البقع، والدوران، والنور حوله، والتوهج */
uniform float uGr;      /* نعومة حبيبات السطح: العملاق خلاياه قليلة كبيرة */
uniform float uDisc;    /* قرص الغبار */
uniform float uCloud,uG;/* سحابة الولادة، وكم التمّت */
uniform vec4 uFl;       /* ومضة: القوة، ونصف قطر الموجة، وقوتها، والنفاثات */
uniform vec4 uSh;       /* غلاف بعد الموت: نصف القطر، القوة، النوع (0 انفجار، 1 سديم)، البذرة */
uniform float uBH;      /* نصف قطر ظل الثقب الأسود */
uniform vec3 uAir;      /* لون الهواء فوق الأفق */
uniform float uAirK,uSky;
uniform vec4 uS0,uS1;   /* نجوم الزائر الثانية: مكان، حجم، نوع */
uniform vec3 uS0c,uS1c;
uniform float uBirths;  /* نجوم وليدة من الرماد */
float h1(float n){return fract(sin(n)*43758.5453);}
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float h3(vec3 p){p=fract(p*.3183099+vec3(.1,.17,.13));p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*f*(f*(f*6.-15.)+10.);
 return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
const mat3 M=mat3(0.,.8,.6,-.8,.36,-.48,-.6,-.48,.64);
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n3(p);p=M*p*2.03;a*=.5;}return s;}
float fb2(vec3 p){return .62*n3(p)+.38*n3(M*p*2.1);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
vec3 stars(vec2 p){vec3 c=vec3(0);
 for(int k=0;k<3;k++){float s=k==0?74.:k==1?38.:21.;vec2 q=p/s+float(k)*17.3,i=floor(q),f=fract(q);float r=h2(i+3.1*float(k));
  if(r>(k==0?.52:k==1?.62:.66)){vec2 o2=.18+.64*vec2(h2(i+7.7),h2(i+1.9));float d=length((f-o2)*s),b=pow(h2(i+5.5),3.),w=(k==0?.75:k==1?.55:.42)+b*(k==0?.95:.4);
   float tw=.72+.28*sin(uT*(.6+2.2*h2(i+8.8))+r*60.);vec3 t=mix(vec3(.74,.70,1.),mix(vec3(1.,.90,.76),vec3(.80,.90,1.),h2(i+2.2)),h2(i+4.4));
   c+=t*tw*((.30+1.1*b)*exp(-d*d/(w*w))+(k==0?.16*b*exp(-d/3.4):0.));}}
 return c;}
vec3 sky(vec2 p){float y=clamp(p.y/uHz,0.,1.25),x=p.x/uRes.x;
 vec3 c=mix(vec3(.026,.018,.092),vec3(.105,.052,.285),pow(y,1.7));
 c+=vec3(.17,.028,.12)*pow(1.-x,2.2)*(.35+.65*y)*.72+vec3(.085,.04,.27)*pow(x,2.)*(.3+.7*y)*.66;
 vec3 q=vec3(p/uRes.x*2.2,3.);float n=fbm(q+vec3(0,0,uT*.004)),m=fbm(q*1.7+vec3(n*1.4,4.,0.));
 c+=(vec3(.17,.075,.42)*smoothstep(.40,.78,m)+vec3(.24,.055,.22)*smoothstep(.52,.85,n)*.6)*.58;
 c+=stars(p)*(1.-.75*smoothstep(.70,1.,y))*(1.-.5*uAirK*y);
 return c*uSky;}
/* سطح النجم */
vec3 surf(vec2 d,out float a){float r=length(d)/uR;a=1.-smoothstep(1.-1.4/uR,1.+.6/uR,r);if(r>1.02)return vec3(0);
 float z=sqrt(max(0.,1.-r*r));vec3 n=vec3(d/uR,z);n.yz=rot(.36)*n.yz;n.xy=rot(.22)*n.xy;vec3 b=n;n.xz=rot(uSpin)*n.xz;
 float t=uT*.10;
 vec3 q=n*uGr;float w=fbm(q+t);float g=fbm(q*2.1+w*2.6-t*1.4);float f=n3(q*8.+w*4.+t*4.);
 float heat=clamp(.56+(g-.47)*2.1+(f-.5)*.30*smoothstep(16.,50.,uR),0.,1.3);
 float vein=pow(1.-abs(2.*fbm(q*1.15+w*2.2+t*.7)-1.),9.);
 float sp=smoothstep(.60,.72,n3(n*2.6+11.))*uAct*smoothstep(.95,.35,abs(n.y)); /* بقع */
 float mu=pow(z,.72);
 vec3 hot=mix(uA,uB,.12+.55*mu*mu);
 vec3 c=mix(mix(uD,uA*(1.05+.6*mu),.70),hot*2.15,smoothstep(.02,.86,heat));c+=uB*(vein*.50+smoothstep(.80,1.2,heat)*.55)*(.35+.65*mu);
 c*=mix(1.,.42,sp);c+=uB*uFlare*pow(max(0.,dot(b,normalize(vec3(.62,-.42,.62)))),30.)*2.4;
 c*=mix(vec3(.30)+uA*.22,vec3(1.18),mu);
 c+=uA*pow(1.-z,2.6)*.95; /* حافة مضيئة */
 return c;}
vec3 glow(vec2 d){float r=length(d),R=max(uR,1.),e=max(0.,r-R)/R;float an=atan(d.y,d.x);
 vec2 dir=d/max(r,.001);float s=fb2(vec3(dir*2.6,e*.9-uT*.16)),s2=n3(vec3(dir*7.,e*1.6-uT*.30));
 float ray=.55+.9*s*s+.35*s2*exp(-e*2.);
 float k=exp(-e*(3.6-1.1*min(1.,uGlow)))*ray*.92+.17*exp(-e*.85)*(.7+.6*s)+.055/(1.+e*e*.55);
 float inside=1.-smoothstep(R-1.,R,r);
 float fl=uFlare*exp(-pow(length(d-vec2(.72,-.52)*R*1.04)/(R*(.22+.20*uFlare)),2.))*1.5;
 return (mix(uA,uB,.26*exp(-e*6.))*k*uGlow+uB*fl)*(1.-inside);}
/* قرص الغبار: نصفه خلف النجم ونصفه قدامه */
vec4 disc(vec2 d,float side){vec2 q=rot(-.20)*d;q.y/=.27;float rho=length(q)/uR;if(uDisc<.004||(side>0.?q.y<0.:q.y>=0.))return vec4(0);
 float a=atan(q.y,q.x),lr=log(max(rho,.01));float dens=0.;
 for(int k=0;k<2;k++){float ph=fract(uT*.045+float(k)*.5),w=1.-abs(2.*ph-1.);float sp=(ph-.5)*7.5*pow(max(rho,.6),-1.15);vec2 u=vec2(cos(a-sp),sin(a-sp));
  dens+=w*(.34+1.05*fbm(vec3(u*(2.4+rho*.9),rho*2.3+float(k)*9.)));}
 float gap=1.-.62*exp(-pow((rho-2.45)/.11,2.))-.5*exp(-pow((rho-3.25)/.11,2.));
 float env=smoothstep(1.34,1.75,rho)*(1.-smoothstep(3.0,4.5,rho))*gap;float k=dens*env*uDisc;
 vec3 c=mix(mix(uB,uA,smoothstep(1.4,2.2,rho)),mix(vec3(.86,.34,.62),vec3(.42,.24,.92),smoothstep(3.,5.,rho)),smoothstep(1.7,3.4,rho));
 return vec4(c*(1.65/(.55+.42*rho*rho)+.20)*k,clamp(k*.72,0.,.92));}
/* سحابة الولادة: تلتف وتلتم كلما زاد uG */
vec4 cloud(vec2 d){float S=min(uRes.x*.60,300.)*mix(1.,.20,pow(uG,1.25));float r=length(d)/S;if(r>2.6)return vec4(0);
 float sw=uG*uG*5.5/(.30+r*1.5)+uT*(.05+.35*uG);vec2 q=rot(sw)*d/S;q.y*=1.+.75*uG;
 vec3 p=vec3(q*1.65,uT*.05);float w=fbm(p+3.);float n=fbm(p*1.25+vec3(w*1.9,w*1.2,1.));float f=fbm(p*3.4+w*2.4);
 float e=exp(-r*r*(1.35+uG));float k=smoothstep(.34,.86,n*.85+f*.34)*e*1.55+e*.10*uG;
 vec3 c=mix(vec3(.38,.20,.98),vec3(.92,.28,.70),smoothstep(.36,.66,w));c=mix(c,vec3(.32,.66,1.),smoothstep(.56,.78,f)*.55);
 float core=exp(-r*r*(9.-5.*uG))*(.10+1.5*uG*uG);c=mix(c,uA*1.15,smoothstep(0.,.9,core));
 k*=1.-.45*smoothstep(.50,.70,fbm(p*2.2+7.))*(1.-uG*.6);
 return vec4(c*(k*(.95+.9*uG)+core*1.35),clamp(k*.62,0.,.85))*uCloud;}
vec4 shell(vec2 d){float R=uSh.x;if(uSh.y<.004)return vec4(0);float r=length(d)/R;if(r>1.75)return vec4(0);vec2 u=d/max(length(d),.01);
 bool pn=uSh.z>.5;float n=fbm(vec3(u*(pn?1.5:2.7),uSh.w)),m=fbm(vec3(d/R*(pn?2.2:4.6),uSh.w+3.+uT*.01));
 vec2 dd=pn?rot(.5)*d*vec2(1.12,.90):d;r=length(dd)/R;float nn=pn?n:.5*n+.5*fbm(vec3(u*6.5,uSh.w+9.));float edge=1.+(nn-.48)*(pn?.34:.46);float x=r/edge;
 float rim=exp(-pow((x-.92)/(x<.92?.17:.07),2.)),rim2=exp(-pow((x-.66)/.15,2.));
 float fil=pow(1.-abs(2.*m-1.),pn?3.:6.);
 vec3 c;float k;
 if(pn){c=mix(vec3(.18,.86,.94),vec3(1.,.34,.62),smoothstep(.50,.96,x));k=rim*(.55+.6*m)+rim2*(.42+.5*fil)+.12*exp(-x*x*2.);}
 else{c=mix(vec3(.45,.72,1.),mix(vec3(1.,.74,.36),vec3(1.,.24,.42),smoothstep(.55,1.05,x)),smoothstep(.18,.62,x));k=rim*(.35+1.25*fil)+(1.-smoothstep(.75,1.,x))*fil*.62+.16*exp(-x*x*3.)+.30*pow(n3(vec3(u*13.,uSh.w)),3.)*smoothstep(1.32,.8,r)*smoothstep(.2,.9,r);}
 return vec4(c*k*uSh.y,0.);}
float dotS(vec2 d,float s){float r=length(d);return exp(-r*r/(s*s))+.35*exp(-r/(s*2.6));}
void main(){
 vec2 p=vec2(gl_FragCoord.x,uRes.y*uPx-gl_FragCoord.y)/uPx,d=p-uC;float r=length(d);
 /* انحناء الضوء حول الثقب الأسود */
 vec2 ps=p;float ring=0.,shd=1.;
 if(uBH>.5){float rE=uBH*1.72;ps=uC+d*(1.-rE*rE/max(r*r,uBH*uBH*.6));shd=smoothstep(uBH-1.,uBH+1.2,r);
  float an=atan(d.y,d.x);ring=exp(-pow((r-uBH*1.10)/1.5,2.))*1.05+exp(-pow((r-uBH*1.16)/(uBH*.16),2.))*.42+.10*exp(-(r-uBH)/(uBH*.9))*step(uBH,r);ring*=.80+.35*sin(an*2.+.7+uT*.05);}
 vec3 c=sky(ps);
 if(uS0.z>0.){float s=uS0.z;vec2 e=ps-uS0.xy;if(uS0.w>.5){float q=length(p-uS0.xy);c=mix(c,vec3(0),1.-smoothstep(s-1.,s+.5,q));c+=vec3(1.,.86,.66)*exp(-pow((q-s*1.12)/1.1,2.))*.9;}else c+=uS0c*dotS(e,s);}
 if(uS1.z>0.)c+=uS1c*dotS(ps-uS1.xy,uS1.z);
 if(uBirths>0.){for(int i=0;i<11;i++){float f=float(i);vec2 b=vec2(cos(f*2.4+.6),sin(f*2.4+.6)*.62)*(46.+14.*f)*vec2(1.,1.)+uC+vec2(0.,-6.);float s=1.4+1.5*h1(f+2.);float w=smoothstep(f/11.,f/11.+.14,uBirths);
   vec3 t=mix(vec3(.62,.76,1.),mix(vec3(1.,.86,.55),vec3(1.,.52,.36),h1(f*3.)),step(.34,h1(f*7.)));c+=t*dotS(p-b,s)*1.5*w*(.85+.15*sin(uT*2.+f));}
  vec2 q=d/(uRes.x*.44);float n=fbm(vec3(q*2.3,uT*.02+5.));c+=mix(vec3(.36,.18,.88),vec3(.92,.30,.60),n)*smoothstep(.40,.85,n)*exp(-dot(q,q)*2.1)*.62*uBirths;}
 c+=shell(d).rgb;c*=shd;c+=vec3(1.,.90,.74)*ring;
 if(uCloud>.003){vec4 k=cloud(d);c=c*(1.-k.a)+k.rgb;}
 if(uR>.4){vec4 k=disc(d,-1.);c=c*(1.-k.a)+k.rgb;
  c+=glow(d);float a;vec3 s=surf(d,a);c=mix(c,s,a);
  k=disc(d,1.);c=c*(1.-k.a)+k.rgb;}
 if(uFl.w>.003){vec2 q=rot(-.20)*d;float w=5.+abs(q.y)*.055;float j=exp(-q.x*q.x/(w*w))*exp(-abs(q.y)/(uRes.y*.20))*smoothstep(0.,16.,abs(q.y))*(.55+.8*n3(vec3(q.x*.05,abs(q.y)*.03-uT*3.,2.)));c+=mix(uB,vec3(.62,.72,1.),.45)*j*uFl.w;}
 if(uFl.z>.003){float w=6.+uFl.y*.10;c+=mix(uB,vec3(.78,.62,1.),.5)*exp(-pow((r-uFl.y)/w,2.))*uFl.z;}
 c+=(uB*.55+.45)*uFl.x*(.35+1.8*exp(-r/(uRes.x*.36))+.35*exp(-abs(d.y)/9.)*exp(-abs(d.x)/(uRes.x*.42)));
 /* الهواء فوق الأفق، ونور النجم عليه */
 float y=max(0.,(uHz-p.y)/uRes.y);c+=uAir*uAirK*exp(-y*7.5)*(.55+.45*exp(-pow((p.x-uC.x)/(uRes.x*.6),2.)));
 c=1.-exp(-c*1.32);c=pow(c,vec3(.94));
 c+=(h2(gl_FragCoord.xy+fract(uT)*61.)-.5)/210.; /* يمنع خطوط التدرج */
 o=vec4(c,1.);}
