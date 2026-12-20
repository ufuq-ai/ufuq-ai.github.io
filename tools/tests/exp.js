/* 3.13 «قاعة التجارب»: نماذج التجارب الخمس (tools/patches/patch187_models.js، وهي نفسها في الصفحة)، بلا متصفح: node exp.js (من داخل tools/tests)
   يتأكد من الأرقام التي تقولها التجارب والمعلومات K352-K360، ومن أن الجدول الدوري كامل ومرتب، وأن كل اكتشاف ممكن الوصول إليه. */
const path=require('path'),fs=require('fs');
const M=require(path.join(__dirname,'..','patches','patch187_models.js'));
const page=fs.readFileSync(path.join(__dirname,'..','src','ai-horizon.html'),'utf8');
let fail=0;const t=(ok,msg)=>{console.log((ok?'ok   ':'FAIL ')+msg);if(!ok)fail++;};
{const ms=fs.readFileSync(path.join(__dirname,'..','patches','patch187_models.js'),'utf8'),body=ms.slice(0,ms.indexOf('if(typeof module!=="undefined")')).trim();
 t(page.includes(body),'نماذج التجارب في الصفحة مطابقة لـ patch187_models.js');}
/* الجدول الدوري: 118 عنصرًا، كل خانة في مكان واحد، وكل مصدر من الثمانية */
t(M.XP_EL.length===118,'118 عنصرًا');
{const seen=new Set();let dup=0;for(const e of M.XP_EL){const k=e.p.join(',');if(seen.has(k))dup++;seen.add(k);}t(dup===0,'لا تتكرر خانة في الجدول');}
t(M.XP_EL.every(e=>e.o.every(o=>M.XP_OR[o])&&e.o.length<=2),'كل عنصر له مصدر أو مصدران معروفان');
const pos=s=>M.XP_EL.find(e=>e.s===s).p.join(',');
t(pos('H')==='1,1'&&pos('He')==='1,18'&&pos('Fe')==='4,8'&&pos('Au')==='6,11'&&pos('La')==='9,3'&&pos('Lr')==='10,17'&&pos('Og')==='7,18','أماكن العناصر صحيحة (H وHe وFe وAu وLa وLr وOg)');
const or=s=>M.XP_EL.find(e=>e.s===s).o.join('+');
t(or('H')==='bb'&&or('Fe')==='wd'&&or('Au')==='ns'&&or('C')==='lm'&&or('O')==='hm'&&or('Be')==='cr'&&or('Tc')==='rd'&&or('Am')==='hu','مصادر العناصر كما في جدول ناسا (H وFe وAu وC وO وBe وTc وAm)');
t(or('Ca')==='hm+wd'&&or('Pb')==='ns+lm','العناصر المشتركة (Ca وPb)');
t(Object.keys(M.XP_LIFE).every(s=>M.XP_EL.some(e=>e.s===s)),'«من حياتك» كلها عناصر في الجدول');
/* النجوم */
{const c=M.xpBB(3000),h=M.xpBB(30000);t(c[0]>c[2]&&h[2]>h[0],'النجم البارد محمر والساخن مزرق');}
t(Math.abs(M.xpWien(5780)-501)<2,'ذروة الشمس نحو 500 نانومتر (K360)');
t(Math.abs(M.xpWien(260)/1000-11.1)<.2,'ذروة الأرض قرب 11 ميكرومتر (K360)');
t(Math.abs(M.xpLum(1,2*M.XP_SUN_T)-16)<1e-9&&Math.abs(M.xpLum(2,M.XP_SUN_T)-4)<1e-9,'ضعف الحرارة 16 مرة، وضعف نصف القطر 4 مرات (K354)');
t(M.xpLum(1,M.XP_SUN_T)===1,'الشمس سطوعها 1');
/* الثقب الأسود */
{const e=M.xpRs(5.972e24)*100;t(e>.8&&e<.95,'الأرض ثقبًا أسود: '+e.toFixed(2)+' سم، أقل من سنتيمتر (ناسا 0.86، K355)');}
{const s=M.xpRs(1.989e30)/1000;t(s>2.9&&s<3,'الشمس: '+s.toFixed(2)+' كم، نحو 3 (K355)');}
{const g=M.xpRs(4e6*1.989e30)/1e9;t(g>11.5&&g<12.3,'القوس أ*: '+g.toFixed(1)+' مليون كم، نحو 12 (K355)');const r=M.xpRs(4e6*1.989e30)/6.957e8;t(r>16&&r<18,'القوس أ* نحو 17 ضعف نصف قطر الشمس');}
{const a=M.xpRs(6.5e9*1.989e30)/1.496e11;t(a>4*30.07&&a<4.5*30.07,'ثقب M87 أكبر من مدار نبتون بنحو 4 مرات ('+a.toFixed(0)+' وحدة فلكية)');}
{const [[u1,a1],[u2,a2]]=M.xpLens(0.05);t(u1>0&&u2<0&&a1>5&&Math.abs(u1-1)<.05,'العدسة: نجم قريب من الاصطفاف يظهر صورتين ساطعتين قرب حلقة أينشتاين');}
/* القمر */
t(Math.abs(M.xpLit(90)-.5)<1e-9&&M.xpLit(180)===1&&M.xpLit(0)===0,'الجزء المضاء: صفر في المحاق، ونصف في التربيع، وكله في البدر');
t(M.xpPhase(180)[0]==='بدر'&&M.xpPhase(90)[0]==='التربيع الأول'&&M.xpPhase(270)[0]==='التربيع الأخير'&&M.xpPhase(2)[0]==='محاق','أسماء الأطوار');
t(M.XP_SYN===29.53&&M.XP_SID===27.32,'الشهر 29.5 والدورة 27.3 (K357)');
/* التلسكوب */
t(M.xpGain(70)===100,'فتحة 70 مم تجمع 100 ضعف حدقة 7 مم (K356)');
t(M.xpMaxMag(50)<300,'التكبير 300 مرة أكبر من المفيد لفتحة 50 مم ('+M.xpMaxMag(50)+')');
{const r=M.xpGain(6500)/M.xpGain(2400);t(r>7.2&&r<7.4,'دائرتان كاملتان 6.5 و2.4 متر: النسبة '+r.toFixed(2)+' (K358 يقول نحو 7.3)');}
/* المعلومات الجديدة في الصفحة، ونصوصها لا تخالف الحسابات */
const K=id=>{const i=page.indexOf('\n["'+id+'", ');return i<0?null:JSON.parse(page.slice(i+1,page.indexOf('\n',i+1)).replace(/,$/,''));};
for(const id of ['K352','K353','K354','K355','K356','K357','K358','K359','K360'])t(!!K(id),'المعلومة '+id+' في الموسوعة');
t(K('K355')[4].includes('0.86')&&K('K355')[4].includes('12 مليون'),'K355 فيها رقم ناسا للأرض وحساب القوس أ*');
t(K('K358')[4].includes('7.3')&&K('K358')[4].includes('18'),'K358 فيها 7.3 و18 قطعة');
/* الاكتشافات: لكل تجربة ثلاثة، والجواب الصحيح أحد الخيارات */
const xs=page.slice(page.indexOf('const XP_LIST=['),page.indexOf('const XP_BY='));
t((xs.match(/\{q:"/g)||[]).length===15,'15 اكتشافًا في القاعة');
t(!/ok:(\d)/.test(xs.replace(/ok:[0-2]/g,'')),'كل جواب صحيح رقمه بين 0 و2');
console.log(fail?'EXP FAIL '+fail:'EXP OK');process.exit(fail?1:0);
