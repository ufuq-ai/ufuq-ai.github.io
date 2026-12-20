// شاشات فتح أفق المثبّت على الآيفون والآيباد (3.15، apple-touch-startup-image).
// ترسم بكل مقاس إلى ../../splash/ سماء الأيقونة نفسها: ليل بنفسجي ونجوم، والأيقونة في الوسط تحتها «أفق الذكاء»، وحافة كوكب في الأسفل.
// وتكتب splash.json الذي يقرؤه build_public.py ليضيف روابطها، وترسم apple-touch-icon.png مربعًا كاملًا من icon-maskable.svg
// (الآيفون يقص الزوايا بنفسه، والزوايا الشفافة في الأيقونة القديمة كان يعبيها أسود).
// لا تحتاج متصفحًا: تستعمل @napi-rs/canvas. شغّلها من tools/brand: node splash.js  (أو NODE_PATH يشير إلى مكان الحزمة)
const {createCanvas,GlobalFonts,loadImage}=require('@napi-rs/canvas'),fs=require('fs'),path=require('path');
const ROOT=path.join(__dirname,'..','..');
// كل مقاس [عرض, طول, كثافة] بنقاط CSS العمودية كما يبلغ عنها الجهاز
const SIZES=[
 [440,956,3],  // iPhone 16/17 Pro Max
 [420,912,3],  // iPhone Air
 [402,874,3],  // iPhone 16 Pro، 17، 17 Pro
 [430,932,3],  // iPhone 14 Pro Max، 15 Plus/Pro Max، 16 Plus
 [393,852,3],  // iPhone 14 Pro، 15، 15 Pro، 16
 [428,926,3],  // iPhone 12/13 Pro Max، 14 Plus
 [390,844,3],  // iPhone 12، 13، 14، 16e
 [375,812,3],  // iPhone X، XS، 11 Pro، 12/13 mini
 [414,896,3],  // iPhone XS Max، 11 Pro Max
 [414,896,2],  // iPhone XR، 11
 [414,736,3],  // iPhone 8 Plus
 [375,667,2],  // iPhone SE 2/3، 8
 [1024,1366,2],// iPad Pro 12.9
 [834,1194,2], // iPad Pro 11
 [820,1180,2], // iPad Air
 [768,1024,2], // iPad mini والأقدم
];
GlobalFonts.registerFromPath(path.join(ROOT,'fonts/cairo-arabic.woff2'),'UfuqCairo');
GlobalFonts.registerFromPath(path.join(ROOT,'fonts/plex-arabic-400-arabic.woff2'),'UfuqPlex');
const svgAt=(n)=>loadImage(Buffer.from(fs.readFileSync(path.join(__dirname,'icon-maskable.svg'),'utf8')
  .replace('<svg ',`<svg width="${n}" height="${n}" `)));
function rr(x,a,b,w,h,r){x.beginPath();x.moveTo(a+r,b);x.arcTo(a+w,b,a+w,b+h,r);x.arcTo(a+w,b+h,a,b+h,r);x.arcTo(a,b+h,a,b,r);x.arcTo(a,b,a+w,b,r);x.closePath();}
async function splash(W,H,d){
  const c=createCanvas(W*d,H*d),x=c.getContext('2d');x.scale(d,d);
  // السماء
  const R=Math.hypot(W,H);let g=x.createRadialGradient(W*.28,H*.14,0,W*.28,H*.14,R*.85);
  g.addColorStop(0,'#3d1f96');g.addColorStop(.42,'#1a1245');g.addColorStop(1,'#0b0822');x.fillStyle=g;x.fillRect(0,0,W,H);
  // نجوم ثابتة بالبذرة نفسها في كل المقاسات
  let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;
  for(let i=0;i<Math.round(W*H/7600);i++){const z=r()<.12?1.25:r()<.5?.85:.6,a=.25+r()*.6,px=r()*W,py=r()*H*.72;
    x.globalAlpha=a;x.fillStyle='#fff';x.beginPath();x.arc(px,py,z,0,7);x.fill();}
  x.globalAlpha=1;
  // الكوكب في الأسفل، بحافة لافندر متوهجة مثل الأيقونة
  const top=H*.86,Rp=Math.max(W*1.15,H*.75),cy=top+Rp;
  x.save();x.shadowColor='rgba(139,92,255,.5)';x.shadowBlur=46;
  g=x.createLinearGradient(0,top,0,H);g.addColorStop(0,'#8b5cff');g.addColorStop(.35,'#3b2296');g.addColorStop(1,'#1b1150');
  x.fillStyle=g;x.beginPath();x.arc(W/2,cy,Rp,0,7);x.fill();x.restore();
  x.strokeStyle='#e6dbff';x.lineWidth=2.4;x.beginPath();x.arc(W/2,cy,Rp,Math.PI*1.05,Math.PI*1.95);x.stroke();
  // وهج ذهبي خفيف خلف الأيقونة
  const ic=W>700?140:116,cx=W/2,iy=H*.40-ic/2-34;
  g=x.createRadialGradient(cx,iy+ic/2,0,cx,iy+ic/2,ic*1.45);
  g.addColorStop(0,'rgba(255,205,122,.20)');g.addColorStop(.45,'rgba(255,205,122,.06)');g.addColorStop(1,'rgba(255,205,122,0)');
  x.fillStyle=g;x.fillRect(cx-ic*1.5,iy+ic/2-ic*1.5,ic*3,ic*3);
  // الأيقونة
  const img=await svgAt(ic*d),ix=cx-ic/2,rad=ic*.235;
  x.save();x.shadowColor='rgba(8,4,32,.6)';x.shadowBlur=36;x.shadowOffsetY=14;x.fillStyle='#1a1245';rr(x,ix,iy,ic,ic,rad);x.fill();x.restore();
  x.save();rr(x,ix,iy,ic,ic,rad);x.clip();x.drawImage(img,ix,iy,ic,ic);x.restore();
  x.strokeStyle='rgba(196,171,255,.3)';x.lineWidth=1;rr(x,ix+.5,iy+.5,ic-1,ic-1,rad-.5);x.stroke();
  // الاسم: «أفق» فاتح و«الذكاء» بلون التمييز، كما في شعار أفق
  const fs1=W>700?40:34,ty=iy+ic+30+fs1;x.direction='rtl';x.textAlign='left';x.textBaseline='alphabetic';
  x.font=`800 ${fs1}px UfuqCairo`;const w1=x.measureText('أفق').width,w2=x.measureText('الذكاء').width,sp=fs1*.28,x0=cx-(w1+sp+w2)/2;
  x.fillStyle='#c4abff';x.fillText('الذكاء',x0,ty);x.fillStyle='#efebfa';x.fillText('أفق',x0+w2+sp,ty);
  const fs2=W>700?17:15;x.font=`400 ${fs2}px UfuqPlex`;x.textAlign='center';x.fillStyle='#aca4ca';
  x.fillText('موسوعة عربية للفلك والفضاء',cx,ty+fs2*1.9);
  return c.toBuffer('image/png');
}
(async()=>{
  const out=path.join(ROOT,'splash');fs.mkdirSync(out,{recursive:true});
  for(const [w,h,d] of SIZES)fs.writeFileSync(path.join(out,`splash-${w*d}x${h*d}.png`),await splash(w,h,d));
  const c=createCanvas(180,180);c.getContext('2d').drawImage(await svgAt(180),0,0,180,180);
  fs.writeFileSync(path.join(__dirname,'apple-touch-icon.png'),c.toBuffer('image/png'));
  fs.writeFileSync(path.join(__dirname,'splash.json'),JSON.stringify(SIZES)+'\n');
})();
