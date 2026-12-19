/* «مقلاع الجاذبية»: فيزياء نيوتن بخطوة ثابتة (1/240 ثانية)، والكود نفسه يشتغل في الصفحة وفي اختبار node (tools/tests/games.js)
   الذي يتأكد أن لكل مرحلة حلًّا، وأن مرحلة «مساعدة الجاذبية» لا تُحل بلا المشتري (يعني أن السرعة الزائدة تأتي فعلًا من حركته).
   الوحدات «نقاط» في عالم عرضه 360 وطوله 600، والسرعة بالنقاط في الثانية. القيم مضبوطة لتكون اللعبة ممتعة، لا أرقامًا حقيقية. */
const SL_W=360,SL_H=600,SL_DT=1/240,SL_TMAX=14,SL_EPS=6,SL_VMAX=250;
/* الأجرام: k رسم الجرم، x,y,r، mu قوة الجذب، mv: لا شيء | ["orb",cx,cy,R,w,ph] يدور | ["lin",x0,y,vx,0,span] يتحرك أفقيًا ويعود من أوله */
const SL_LV=[
 {n:"أول انطلاقة",tip:"اسحب المسبار للخلف ثم أفلته. كلما سحبت أكثر انطلق أسرع، والخط المنقط يريك بداية طريقه.",s:[180,540],g:[180,90,32],
  b:[{k:"mars",x:262,y:300,r:22,mu:4.0e5}]},
 {n:"التفاف",tip:"الكوكب في طريقك. أطلق المسبار بجانبه، ودع جاذبيته تلف به نحو البوابة.",s:[180,540],g:[180,80,26],
  b:[{k:"neptune",x:180,y:310,r:40,mu:1.6e6}]},
 {n:"ممر العملاقين",tip:"جاذبيتان تشدانك في اتجاهين. ابحث عن الطريق الذي يمر بينهما.",s:[70,545],g:[295,80,24],
  b:[{k:"saturn",x:110,y:290,r:34,mu:1.3e6},{k:"uranus",x:262,y:330,r:28,mu:1.0e6}]},
 {n:"قمر في الطريق",tip:"القمر يدور حول الأرض. انتظر اللحظة المناسبة ثم أطلق.",s:[180,545],g:[180,75,24],
  b:[{k:"earth",x:180,y:300,r:30,mu:1.2e6},{k:"moon",x:180,y:300,r:12,mu:1.2e5,mv:["orb",180,300,105,0.9,0]}]},
 {n:"مساعدة الجاذبية",tip:"الشمس تحتك تشدك إليها، وقوة الإطلاق وحدها لا تكفي. مرّ خلف المشتري وهو يتحرك فيعطيك من سرعته، كما فعل فوييجر 2.",
  s:[180,550],g:[300,70,26],sun:{x:180,y:1400,mu:5.5e7},vmax:190,
  b:[{k:"jupiter",x:0,y:330,r:34,mu:3.0e6,mv:["lin",-60,330,120,0,480]}]},
 {n:"المتاهة الكبرى",tip:"ثلاث جاذبيات بينك وبين البوابة. خطط طريقك قبل أن تطلق.",s:[300,550],g:[60,80,24],
  b:[{k:"jupiter",x:200,y:420,r:30,mu:1.5e6},{k:"venus",x:90,y:300,r:22,mu:6.0e5},{k:"saturn",x:240,y:180,r:30,mu:1.2e6}]}];
function slPos(o,t){const m=o.mv;if(!m)return [o.x,o.y];
  if(m[0]==="orb"){const a=m[5]+m[4]*t;return [m[1]+m[3]*Math.cos(a),m[2]+m[3]*Math.sin(a)];}
  const u=(Math.abs(m[3])*t)%m[5];return [m[1]+Math.sign(m[3])*u,m[2]];}
/* رمية واحدة: ترجع نقاط المسار (كل step خطوات) ونتيجتها: win أو hit أو out أو time، وكم دورة كاملة لفّ حول جرم واحد (سر) */
function slSim(L,vx,vy,t0,maxT,step){const out={pts:[],res:"time",t:0,loops:0,vmax:0,hitK:null};let x=L.s[0],y=L.s[1],t=0,i=0;
  const T=maxT||SL_TMAX,st=step||8;let ang=null,acc=0,near=-1;
  while(t<T){
    let ax=0,ay=0,hit=null,nb=-1,nd=1e9;
    for(let j=0;j<L.b.length;j++){const o=L.b[j],p=slPos(o,t0+t),dx=p[0]-x,dy=p[1]-y,d2=dx*dx+dy*dy,d=Math.sqrt(d2);
      if(d<o.r+4){hit=o;break;}const f=o.mu/Math.pow(d2+SL_EPS*SL_EPS,1.5);ax+=f*dx;ay+=f*dy;if(d<nd){nd=d;nb=j;}}
    if(hit){out.res="hit";out.hitK=hit.k;break;}
    if(L.sun){const dx=L.sun.x-x,dy=L.sun.y-y,d2=dx*dx+dy*dy,f=L.sun.mu/Math.pow(d2,1.5);ax+=f*dx;ay+=f*dy;}
    vx+=ax*SL_DT;vy+=ay*SL_DT;x+=vx*SL_DT;y+=vy*SL_DT;t+=SL_DT;i++;
    if(nb>=0&&nd<150){const p=slPos(L.b[nb],t0+t),a=Math.atan2(y-p[1],x-p[0]);
      if(near===nb&&ang!==null){let da=a-ang;if(da>Math.PI)da-=2*Math.PI;if(da<-Math.PI)da+=2*Math.PI;acc+=da;if(Math.abs(acc)>=2*Math.PI){out.loops++;acc=0;}}
      else acc=0;near=nb;ang=a;}else{near=-1;ang=null;acc=0;}
    const sp=Math.hypot(vx,vy);if(sp>out.vmax)out.vmax=sp;
    if(i%st===0)out.pts.push(x,y);
    const gx=L.g[0]-x,gy=L.g[1]-y;if(gx*gx+gy*gy<L.g[2]*L.g[2]){out.res="win";break;}
    if(x<-60||x>SL_W+60||y<-60||y>SL_H+80){out.res="out";break;}
  }
  out.t=t;out.x=x;out.y=y;out.pts.push(x,y);return out;}
if(typeof module!=="undefined")module.exports={SL_LV,slSim,slPos,SL_VMAX,SL_W,SL_H,SL_DT};
