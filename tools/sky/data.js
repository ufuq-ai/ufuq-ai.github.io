/* ================= العدد: زيارة لكل نجمة =================
   لكل زيارة سجّلها عدّاد أفق نجمة (وللشخص الواحد أكثر من زيارة). لا نعرف من زار، ولا ننسب نجمة إلى أحد.
   العدد وتاريخه في visits.json: سطر واحد يتغيّر كلما وصل عدد جديد. */
const VISITS=/*VISITS*/;
const per=Math.max(1,Math.ceil(VISITS.n/4000)), NS=Math.ceil(VISITS.n/per); /* فوق 4,000 زيارة تصير النجمة الواحدة عدة زيارات، ونقولها */
const FACTS=/*FACTS*/[];
/* النور: كل ما فعله الزائر في أفق، من المفاتيح التي يحفظها الموقع في جهازه. الحساب نفسه في meCount (الموقع) وcount (tools/me/app.js)، فغيّرها معًا */
function lights(){const ar=k=>{const v=store.get(k);return Array.isArray(v)?v:[];},ob=k=>{const v=store.get(k);return v&&typeof v==="object"?v:{};},sum=a=>Array.isArray(a)?a.reduce((x,y)=>x+(+y||0),0):0,at=(v,...n)=>n.filter(x=>(+v||0)>=x).length,L=a=>Array.isArray(a)?a:[],len=k=>new Set(ar(k)).size,
  gm=ob("ufuq-gm"),me=ob("ufuq-me"),b=me.born?me.base||{}:S.base||{},best=k=>(gm[k]||{}).best;
  const c=[new Set([...ar("ufuq-read"),...L(me.read)]).size+Math.floor(len("ufuq-gloss-known")/3)+(b.read||0),
    ["catch","sling","throw","sky","seasons"].reduce((a,k)=>a+sum((gm[k]||{}).stars),0)+at(best("scale"),8,15,25)+at(best("guard"),3,5,8)+(me.play||0)+(b.play||0),
    Object.values(ob("ufuq-xp").d||{}).reduce((a,x)=>a+sum(x),0)+L(me.lab).length+(b.lab||0),
    len("ufuq-eggs")+len("ufuq-secrets")+len("ufuq-eggx")+((ob("ufuq-wow").s||0)>=3?1:0)+L(me.dark).length+(b.dark||0)];
  const w=[c[0],c[1]*1.1,c[2]*2,c[3]*2];return {n:c[0]+c[1]+c[2]*2+c[3]*2+(me.obs?1:0),path:w.indexOf(Math.max(...w))};}
const stageOf=n=>{let i=0;while(i<4&&n>=NEED[i+1])i++;return i;};
const grow=()=>{const l=lights();S.stage=stageOf(l.n);S.path=l.path;return l.n;};
