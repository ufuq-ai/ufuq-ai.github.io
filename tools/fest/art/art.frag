#version 300 es
/* مجسمات احتفال الألف (3.21): تُرسم مرة واحدة خارج الموقع وتُحفظ صورًا شفافة في tools/fest/art/. التشغيل: node render.mjs */
precision highp float;precision highp int;
uniform vec2 R;uniform int O,V;uniform vec2 J;out vec4 o;
#define PI 3.14159265
mat2 rt(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float h1(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float bx(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float cy(vec3 p,float r,float h,float e){vec2 d=vec2(length(p.xz)-r,abs(p.y)-h)+e;return min(max(d.x,d.y),0.)+length(max(d,0.))-e;}
float cn(vec3 p,float h,float a,float b,float e){vec2 q=vec2(length(p.xz),p.y),k1=vec2(b,h),k2=vec2(b-a,2.*h),ca=vec2(q.x-min(q.x,(q.y<0.)?a:b),abs(q.y)-h),cb=q-k1+k2*clamp(dot(k1-q,k2)/dot(k2,k2),0.,1.);float s=(cb.x<0.&&ca.y<0.)?-1.:1.;return s*sqrt(min(dot(ca,ca),dot(cb,cb)))-e;}
float to(vec3 p,float a,float b){return length(vec2(length(p.xz)-a,p.y))-b;}
float cp(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.))-r;}
float st5(vec2 p,float r,float rf){const vec2 k1=vec2(.809016994375,-.587785252292),k2=vec2(-k1.x,k1.y);p.x=abs(p.x);p-=2.*max(dot(k1,p),0.)*k1;p-=2.*max(dot(k2,p),0.)*k2;p.x=abs(p.x);p.y-=r;vec2 ba=rf*vec2(-k1.y,k1.x)-vec2(0,1);float h=clamp(dot(p,ba)/dot(ba,ba),0.,r);return length(p-ba*h)*sign(p.y*ba.x-p.x*ba.y);}
/* المواد: 1 لؤلؤ، 2 بنفسجي، 3 ذهب، 4 زجاج سماوي، 5 ورق، 6 داكن، 7 زجاج ملون، 8 بالون، 9 زجاج شفاف، 10 سبورة، 11 خشب، 12 كرة، 13 نحاس */
vec2 U(vec2 a,float d,float m){return d<a.x?vec2(d,m):a;}
vec2 mp(vec3 p){vec2 r=vec2(1e3,0);
 if(O==0){/* صاروخ */
  vec3 q=p-vec3(0,.12,0);float y=q.y;float w=.40*sqrt(max(0.,1.-pow(abs(y-(-.12))/1.16,2.2)));float b=(length(q.xz)-w)*.62;b=max(b,-(y+.86));b=max(b,y-1.05);
  float nose=smoothstep(.0,.01,y-.52);float band=min(abs(y-.50),abs(y+.60));r=U(r,b-(band<.022?.012:0.),band<.026?3.:(y>.52?2.:1.));
  vec3 f=q;float a=atan(f.z,f.x);float s=PI*2./3.;a=mod(a+PI/2.+s*.5,s)-s*.5;f=vec3(cos(a)*length(q.xz),q.y,sin(a)*length(q.xz));
  float fx=f.x-.30;float fin=max(abs(f.z)-.045,max(fx-.36+.55*max(0.,(f.y+.42)*(f.y+.42)*2.2),max(f.y+.32+fx*.95,-(f.y+1.02+fx*.15-.0)-.10*0.)));r=U(r,(fin-.03)*.6,2.);
  r=U(r,cn(q+vec3(0,.98,0),.09,.25,.17,.012),3.);r=U(r,cn(q+vec3(0,1.03,0),.09,.19,.13,.005),6.);
  vec3 g=q-vec3(0,.13,-.372);r=U(r,length(vec2(length(g.xy)-.150,g.z))-.036,3.);r=U(r,length(g*vec3(1,1,2.2))-.145,4.);
  vec3 g2=q-vec3(0,-.235,-.395);r=U(r,length(vec2(length(g2.xy)-.070,g2.z))-.020,3.);r=U(r,length(g2*vec3(1,1,2.2))-.068,4.);
 }else if(O==1){/* كتاب مفتوح */
  vec3 q=p;q.x=abs(q.x);float X=q.x;float c=.20*sin(clamp(X/1.06,0.,1.)*PI*.92)+.02;float top=-.10+c;float pg=max(max(q.y-top,-(q.y+.26-c*.35)),max(X-1.02,abs(q.z)-.70));pg=max(pg,-(X-.012-.02*(q.y+.2)));r=U(r,(pg-.012)*.6,5.);
  float cv=max(max(q.y+.235-c*.35,-(q.y+.30-c*.35)),max(X-1.12,abs(q.z)-.79));r=U(r,(cv-.018)*.6,2.);r=U(r,cp(p,vec3(0,-.27,-.78),vec3(0,-.27,.78),.07),3.);
  vec3 e=vec3(X-1.08,q.y+.20,abs(q.z)-.75);r=U(r,length(e*vec3(1,1.2,1))-.075,3.);
  vec3 b=p-vec3(.30,.10,-.72);r=U(r,bx(b-vec3(0,-.16,-.06),vec3(.055,.20,.012),.01),14.);
 }else if(O==2){/* فانوس: V=0 مطفأ، 1 مضيء */
  vec3 q=p;float a=atan(q.z,q.x),s=PI/3.;float am=mod(a+s*.5,s)-s*.5;vec3 h=vec3(cos(am)*length(q.xz),q.y,sin(am)*length(q.xz));float w=.40+.13*cos(clamp(q.y/.5,-1.,1.)*1.5);
  float gl=max(h.x-w,abs(q.y)-.46);r=U(r,gl*.8,7.);
  float ed=length(vec2(h.x*cos(.0)-(w+.012)/cos(0.)*1.,abs(h.z)-(w+.01)*tan(s*.5)))-.028;ed=max(ed,abs(q.y)-.48);r=U(r,ed*.7,3.);
  float y2=min(abs(q.y-.0),1e3);float bd=max(abs(h.x-w-.012)-.016,abs(y2)-.018);r=U(r,bd*.8,3.);
  vec3 rs=vec3(h.x-w-.012,abs(q.y)-.235,h.z);float ros=length(vec2(length(rs.yz)-.105,rs.x))-.014;r=U(r,ros*.8,3.);float cr=min(length(vec2(rs.y,rs.x)),length(vec2(rs.z,rs.x)))-.011;cr=max(cr,length(rs.yz)-.105);r=U(r,cr*.8,3.);
  r=U(r,cy(q-vec3(0,.50,0),.50,.035,.02),3.);r=U(r,cy(q+vec3(0,.50,0),.50,.035,.02),3.);r=U(r,cy(q+vec3(0,.58,0),.36,.05,.02),3.);
  vec3 d=q-vec3(0,.54,0);float on=length(vec3(d.x,max(d.y*.80,-0.0),d.z))-.37;float rb=.012*cos(a*12.);on=max(on-rb,-d.y);r=U(r,on*.7,2.);r=U(r,cy(d-vec3(0,.46,0),.055,.07,.02),3.);r=U(r,length(d-vec3(0,.58,0))-.075,3.);
  vec3 k=d-vec3(0,.76,0);r=U(r,length(vec2(length(k.xy)-.12,k.z))-.022,3.);
 }else if(O==3){/* بالون: V لونه */
  vec3 q=p-vec3(0,.16,0);float y=q.y;float k=1.+.24*smoothstep(.5,-.9,y);vec3 e=vec3(q.x*k,y*.86,q.z*k);r=U(r,(length(e)-.78)*.72,8.);r=U(r,cn(p+vec3(0,.83,0),.055,.12,.03,.012),8.);r=U(r,to(p+vec3(0,.785,0),.045,.022),8.);
 }else if(O==4){/* حلقة التلسكوب */
  vec3 q=p.xzy;float a=atan(p.y,p.x);float kn=.012*smoothstep(-.3,.3,sin(a*72.));r=U(r,(length(max(abs(vec2(length(q.xz)-.93,q.y))-vec2(.040,.10),0.))-.035-kn)*.7,2.);r=U(r,to(q-vec3(0,-.13,0),.86,.030),3.);r=U(r,to(q-vec3(0,-.10,0),1.01,.020),3.);r=U(r,length(vec2(length(q.xz)-.835,q.y+.06))-.022,6.);
  for(int i=0;i<4;i++){float b=float(i)*PI/2.+PI/4.;vec3 z=p-vec3(cos(b)*.955,sin(b)*.955,-.15);r=U(r,length(z)-.040,3.);}
 }else if(O==5){/* منشور زجاجي */
  vec3 q=p+vec3(0,.12,0);float t=max(abs(q.z)-.34,max(dot(vec2(abs(q.x),q.y),vec2(.866,.5))-.44,-q.y-.44));r=U(r,t-.035,9.);
 }else if(O==6){/* نجمة القطعة: V=0 ذهب، 1 زجاج بنفسجي */
  float d=st5(p.xy,.80,.50);float e=clamp(-d/.34,0.,1.);float t=.28*sqrt(1.-(1.-e)*(1.-e));float z=max(d-.02,abs(p.z)-t);vec2 w=vec2(d+.05,abs(p.z)-t+.05);r=U(r,(min(max(w.x,w.y),0.)+length(max(w,0.))-.07)*.55,V==0?3.:12.);
 }else if(O==7){/* طائرة ورق */
  vec3 q=p;float s=sign(q.z);q.z=abs(q.z);/* الأنف إلى -x */
  float L=clamp((q.x+1.05)/2.05,0.,1.);float wd=.80*L;vec3 n1=normalize(vec3(0.,1.,-.16));float w1=abs(dot(q-vec3(0,.10,0),n1))-.007;w1=max(w1,max(q.z-wd,max(q.x-.98+q.z*.12,-q.x-1.05)));r=U(r,w1*.7,5.);
  vec3 n2=normalize(vec3(0.,.12,1.));float kd=.44*L;float w2=abs(dot(q-vec3(0,.10,.008),n2))-.007;w2=max(w2,max(q.y-.11,max(-q.y+.10-kd,max(q.x-.90-(q.y-.1)*.25,-q.x-1.05))));r=U(r,w2*.7,15.);
 }else if(O==8){/* كرة: V=0 بنفسجية، 1 ذهبية */
  r=U(r,length(p)-.86,V==0?12.:16.);
 }else if(O==9){/* الساعة الرملية: الذهب والخشب فقط، والزجاج فوقه في 10 */
  for(int i=0;i<2;i++){float s=i==0?1.:-1.;vec3 q=p-vec3(0,s*1.06,0);r=U(r,cy(q,.70,.050,.03),3.);r=U(r,cy(q-vec3(0,s*.085,0),.60,.045,.03),2.);r=U(r,to(q+vec3(0,s*.07,0),.56,.030),3.);r=U(r,length(q-vec3(0,s*.16,0))-.0,2.);}
  for(int i=0;i<2;i++){float a=i==0?-.50:PI+.50;vec3 q=p-vec3(cos(a)*.60,0,sin(a)*.60);float w=.040+.018*cos(q.y*9.)*smoothstep(1.,.2,abs(q.y));r=U(r,(max(length(q.xz)-w,abs(q.y)-1.02))*.8,3.);r=U(r,length(q)-.075,2.);}
 }else if(O==10){/* زجاج الساعة */
  float y=abs(p.y);float w=.055+.475*pow(smoothstep(.02,.80,y),.9);w*=sqrt(max(.0,1.-pow(max(0.,(y-.62)/.45),3.)));float b=(length(p.xz)-w)*.5;b=max(b,y-1.01);r=U(r,b,9.);
 }else if(O==11){/* سبورة */
  r=U(r,bx(p,vec3(1.40,.80,.05),.03),11.);r=U(r,bx(p+vec3(0,0,.04),vec3(1.29,.69,.03),.02),10.);r=U(r,bx(p-vec3(0,-.84,-.12),vec3(.85,.030,.09),.02),11.);r=U(r,cp(p,vec3(-.35,-.78,-.14),vec3(-.12,-.78,-.15),.026),5.);r=U(r,bx(p-vec3(.40,-.765,-.14),vec3(.13,.045,.05),.02),2.);
  vec3 q=vec3(abs(p.x)-1.33,abs(p.y)-.73,p.z+.05);r=U(r,length(q)-.045,3.);
 }
 return r;}
vec3 nr(vec3 p){vec2 e=vec2(.0011,-.0011);return normalize(e.xyy*mp(p+e.xyy).x+e.yyx*mp(p+e.yyx).x+e.yxy*mp(p+e.yxy).x+e.xxx*mp(p+e.xxx).x);}
/* استوديو: سماء بنفسجية، وصندوقا ضوء، وأفق ذهبي وردي */
vec3 env(vec3 d){vec3 c=mix(vec3(.10,.04,.26),vec3(.30,.18,.72),smoothstep(-.4,1.,d.y));c+=vec3(1.05,.42,.55)*exp(-pow((d.y+.05)*4.5,2.))*.65;
 float k=smoothstep(.76,.84,dot(d,normalize(vec3(-.60,.62,-.55))));c+=vec3(3.4,3.2,3.6)*k;float k2=smoothstep(.10,.03,abs(d.x-.80))*smoothstep(.62,.45,abs(d.y-.10));c+=vec3(2.6,1.5,2.2)*k2;float k3=smoothstep(.90,.97,dot(d,normalize(vec3(.35,.80,-.45))));c+=vec3(1.6,1.3,2.)*k3;return c;}
float ao(vec3 p,vec3 n){float s=0.,k=1.;for(int i=1;i<6;i++){float h=.045*float(i);s+=(h-mp(p+n*h).x)*k;k*=.72;}return clamp(1.-2.2*s,0.,1.);}
float sh(vec3 p,vec3 l){float t=.03,r=1.;for(int i=0;i<40;i++){float h=mp(p+l*t).x;r=min(r,9.*h/t);t+=clamp(h,.02,.12);if(r<.01||t>3.)break;}return clamp(r,0.,1.);}
vec3 pal(int v){return v==0?vec3(1.,.13,.42):v==1?vec3(1.,.60,.10):v==2?vec3(.42,.20,1.):v==3?vec3(.08,.56,1.):vec3(.10,.82,.50);}
void main(){vec2 u=(2.*(gl_FragCoord.xy+J)-R)/R.y;
 vec3 T=vec3(0),C;float F=3.2,D=5.;float yw=0.,pt=.12;float Z=1.3;
 if(O==0){yw=-.34;pt=.10;Z=1.22;}else if(O==1){yw=-.22;pt=.62;Z=.84;T.y=-.06;}else if(O==2){yw=.30;pt=.14;Z=1.24;T.y=.36;}else if(O==3){Z=1.10;pt=.04;T.y=.05;}else if(O==4){Z=1.12;pt=0.;}else if(O==5){yw=.42;pt=.20;Z=1.02;T.y=.06;}else if(O==6){yw=.30;pt=.10;Z=1.;}else if(O==7){yw=.30;pt=.42;Z=.74;}else if(O==8){Z=.96;pt=0.;}else if(O==9||O==10){Z=1.36;yw=.0;pt=.10;}else if(O==11){Z=.96;yw=.0;pt=.05;T.y=-.03;}
 vec3 ro=vec3(sin(yw)*cos(pt),sin(pt),-cos(yw)*cos(pt))*9.;vec3 f=normalize(-ro),r=normalize(cross(vec3(0,1,0),f)),v=cross(f,r);vec3 rd=normalize(f*6.+(u.x*r+u.y*v)*Z*6./9.);ro+=T;
 float t=5.5;vec2 h;bool hit=false;for(int i=0;i<260;i++){h=mp(ro+rd*t);if(h.x<.0006){hit=true;break;}t+=h.x*.85;if(t>13.)break;}
 if(!hit){o=vec4(0);return;}
 vec3 p=ro+rd*t,n=nr(p);int m=int(h.y+.5);vec3 a=vec3(1);float g=.25,me=0.,cl=0.;vec3 em=vec3(0);float al=1.;
 if(m==1){a=vec3(.60,.57,.70);g=.10;cl=1.;float q=p.y-.12;a*=1.-.35*smoothstep(.012,.0,abs(q+.02))-.0;}
 else if(m==2){a=vec3(.30,.10,.92);g=.16;cl=1.;}
 else if(m==3){a=O==6?vec3(1.05,.70,.16):vec3(1.,.62,.20);g=.22;me=1.;}
 else if(m==4){a=vec3(.05,.20,.42);g=.03;cl=1.;em=vec3(.06,.35,.60)*(.4+.6*smoothstep(-.3,.3,p.x-p.y));}
 else if(m==5){a=vec3(.56,.52,.50);g=.7;if(O==1){float X=abs(p.x);if(n.y>.3&&X>.10&&X<.92&&abs(p.z)<.56){float ln=smoothstep(.35,.6,abs(fract((p.z+.56)*7.)-.5)*2.);float w=.92-.22*h1(vec3(floor((p.z+.56)*7.),sign(p.x),3.));if(X<w)a=mix(a,vec3(.20,.12,.36),.70*(1.-ln));}else if(n.y<.3)a*=.80+.20*step(.5,fract(p.y*60.));em=vec3(.06,.035,.01);}}
 else if(m==6){a=vec3(.05,.03,.10);g=.3;}
 else if(m==7){float an=atan(p.z,p.x);float k=mod(floor((an+PI/6.)/(PI/3.))+(p.y>0.?0.:1.),3.);vec3 q=k<.5?vec3(1.,.16,.30):k<1.5?vec3(.10,.62,1.):vec3(1.,.62,.10);float hl=exp(-3.*dot(p.xy,p.xy));if(V==1){em=mix(q*q*.62,vec3(1.,.46,.10)*.95,hl*.40);a=q*.06;}else{a=q*.16+.02;}g=.06;cl=1.;}
 else if(m==8){a=pal(V);g=.05;cl=1.;em=a*.05;}
 else if(m==9){a=vec3(.7,.6,1.);g=.02;cl=1.;}
 else if(m==10){a=vec3(.012,.085,.075)*(1.+.5*ns(p*vec3(3,9,1))+.25*ns(p*30.));g=.8;}
 else if(m==11){float w=ns(vec3(p.x*2.,p.y*22.,1.))*.6+.4*ns(vec3(p.x*9.,p.y*70.,4.));a=mix(vec3(.30,.12,.05),vec3(.62,.32,.13),w);g=.35;cl=.4;}
 else if(m==12){a=vec3(.36,.18,.95);g=.05;cl=1.;em=vec3(.10,.03,.30)*(1.-abs(dot(n,rd)));}
 else if(m==14){a=vec3(1.,.12,.40);g=.4;}
 else if(m==15){a=vec3(.36,.30,.54);g=.7;}
 else if(m==16){a=vec3(1.,.62,.18);g=.05;cl=1.;em=vec3(1.,.34,.02)*.42;a=vec3(1.,.48,.06);}
 vec3 l=normalize(vec3(-.60,.80,-.62));float N=dot(n,l),s=m==9?1.:sh(p+n*.004,l),A=m==9?1.:ao(p,n);vec3 rf=reflect(rd,n);float fr=pow(1.-max(0.,-dot(n,rd)),5.);
 vec3 df=vec3(1.06,.98,1.10)*max(0.,N*.86+.14)*(.25+.75*s)+vec3(.20,.13,.50)*(.5+.5*n.y)*A+vec3(.90,.32,.42)*max(0.,dot(n,normalize(vec3(.9,-.15,.35))))*A*.9+vec3(.55,.32,.14)*max(0.,-n.y)*.5*A;
 vec3 c=a*df*(1.-me);float so=clamp(A*1.15,.2,1.);
 vec3 E=env(rf);if(g>.12){vec3 e2=vec3(0);for(int i=0;i<12;i++){float q=float(i)*2.399;float w=g*.7*sqrt((float(i)+.5)/12.);e2+=env(normalize(rf+w*(cos(q)*normalize(cross(rf,vec3(.1,1,.2)))+sin(q)*normalize(cross(rf,cross(rf,vec3(.1,1,.2)))))));}E=e2/12.;}
 if(me>.5)c+=a*E*(.82+.4*fr)*so+a*.10;else c+=E*(cl*(.045+.75*fr)+(1.-cl)*.02)*so;
 c+=vec3(1.,.35,.75)*pow(1.-max(0.,-dot(n,rd)),3.)*.38*smoothstep(-.1,.8,n.x)*A+vec3(.35,.45,1.)*pow(1.-max(0.,-dot(n,rd)),3.)*.34*smoothstep(-.1,.8,-n.x)*A;
 c+=em;
 if(m==9){float fq=1.-max(0.,-dot(n,rd));al=clamp(.10+.75*pow(fq,2.4)+.5*dot(E,vec3(.10)),0.,1.);if(O==5)al=clamp(al+.10,0.,1.);c=E*(.18+.9*pow(fq,2.))+a*(.18+.35*pow(fq,2.))+ (O==5?.25*(.5+.5*cos(6.283*(n.x*.6+p.y*.7+vec3(0,.33,.67)))):vec3(0));c/=max(al,.2)*1.15;}
 c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(.4545));o=vec4(c*al,al);}
