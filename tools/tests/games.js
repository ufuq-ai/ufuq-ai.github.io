/* 3.10 «مقلاع الجاذبية»: يتأكد أن لكل مرحلة حلًّا (رمية واحدة على الأقل تصل البوابة)، وأن مرحلة «مساعدة الجاذبية» لا تُحل بلا المشتري،
   يعني أن الوصول يحتاج فعلًا السرعة التي يعطيها المشتري المتحرك. يشتغل بلا متصفح: node games.js (من داخل tools/tests)
   الفيزياء من tools/patches/patch182_sling.js، وهي نفسها المزروعة في الصفحة. إن غيّرت المراحل في الصفحة فغيّرها هناك وشغّل هذا. */
const path=require('path');
const {SL_LV,slSim,SL_VMAX}=require(path.join(__dirname,'..','patches','patch182_sling.js'));
const fs=require('fs');const page=fs.readFileSync(path.join(__dirname,'..','src','ai-horizon.html'),'utf8');
let fail=0;
const src=fs.readFileSync(path.join(__dirname,'..','patches','patch182_sling.js'),'utf8');
const lv=src.slice(src.indexOf('const SL_LV='),src.indexOf('function slPos'));
if(!page.includes(lv.trim())){console.log('FAIL المراحل في الصفحة غير المراحل في patch182_sling.js');fail++;}
function solve(L){let wins=0,loops=0;const vm=L.vmax||SL_VMAX,phases=L.b.some(o=>o.mv)?[0,.5,1,1.5,2,2.5,3,3.5]:[0];
  for(const t0 of phases)for(let a=-176;a<=-4;a+=2)for(let sp=30;sp<=vm;sp+=10){const r=a*Math.PI/180,o=slSim(L,sp*Math.cos(r),sp*Math.sin(r),t0);if(o.res==='win')wins++;if(o.loops)loops++;}
  return {wins,loops};}
let loops=0;
SL_LV.forEach((L,i)=>{const r=solve(L);loops+=r.loops;console.log((r.wins?'ok  ':'FAIL')+' المرحلة '+(i+1)+' «'+L.n+'»: '+r.wins+' رمية تصل');if(!r.wins)fail++;});
{const L=SL_LV.find(l=>l.sun),r=solve({...L,b:[]});console.log((r.wins?'FAIL':'ok  ')+' «'+L.n+'» بلا المشتري: '+r.wins+' رمية تصل (المطلوب صفر)');if(r.wins)fail++;}
console.log((loops?'ok  ':'FAIL')+' السر «دورة كاملة» ممكن: '+loops+' رمية تلف حول جرم');if(!loops)fail++;
console.log(fail?'GAMES FAIL '+fail:'GAMES OK');process.exit(fail?1:0);
