# بيضة «November 2011»: مفتاح ذهبي يزحف على حافة «التسجيل»، وصوت اختياري (طلب خالد).
#  الصوت مصنوع بالكود (Web Audio): تشويش راديو، وصفارات، ولحن خافت غريب كأنه «الغناء في التهوية»، ثم قطع مفاجئ.
#  لا ملفات صوت، ولا أصوات أشخاص حقيقيين. لا يعمل إلا بزر «شغّل التسجيل» (المتصفحات تمنع التشغيل التلقائي،
#  ولا نريد مفاجأة من يفتح الموقع في فصل أو ليلًا)، وصوته منخفض ومدته نحو 6 ثوانٍ.
#  المفتاح الزاحف يختفي عند «تقليل الحركة».
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('''@media (prefers-reduced-motion:reduce){.egg-tx p,.egg-tx .egg-cut,.egg-real{animation:none}}''','''.egg-tx{position:relative;overflow:hidden;padding-bottom:26px}
.egg-crawl{position:absolute;bottom:5px;left:calc(100% + 4px);opacity:0;animation:egg-crawl 2.6s linear .4s both}
.egg-crawl svg{display:block;animation:egg-wig .35s ease-in-out infinite alternate}
@keyframes egg-crawl{0%{left:calc(100% + 4px);opacity:1}90%{opacity:1}100%{left:-30px;opacity:0}}
@keyframes egg-wig{from{transform:rotate(-8deg) translateY(1px)}to{transform:rotate(8deg) translateY(-1px)}}
.egg-snd{align-self:flex-start;margin-top:6px;min-height:44px;border-radius:999px;border:1px solid rgba(255,215,150,.45);background:rgba(255,215,150,.08);color:#ffd796;padding:6px 16px;font:inherit;font-size:.88rem}
.egg-snd[disabled]{opacity:.55}
@media (prefers-reduced-motion:reduce){.egg-tx p,.egg-tx .egg-cut,.egg-real{animation:none}.egg-crawl{display:none}}''')

rep('''  bubble.append(tx,real);
}''','''  /* المفتاح الزاحف */
  const cr=el("span","egg-crawl");cr.setAttribute("aria-hidden","true");cr.innerHTML=key.replace('class="egg-key" ','');tx.append(cr);
  /* زر الصوت: لا يعمل الصوت إلا بضغطة */
  const sb=el("button","egg-snd","▶ شغّل التسجيل");sb.type="button";
  sb.onclick=()=>{if(eggSound()){sb.disabled=true;sb.textContent="… يُشغَّل";setTimeout(()=>{sb.disabled=false;sb.textContent="▶ أعد التسجيل";},6200);}else sb.textContent="المتصفح لا يدعم الصوت";};
  tx.append(sb);
  bubble.append(tx,real);
}
/* صوت «التسجيل»: مصنوع بالكود، منخفض، نحو 6 ثوانٍ */
let eggAC=null;
function eggSound(){
  try{
    const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return false;
    const ac=eggAC||(eggAC=new AC());if(ac.resume)ac.resume();
    const t0=ac.currentTime+.05,out=ac.createGain();out.gain.value=.16;out.connect(ac.destination);
    /* تشويش راديو: ضجيج عبر مرشح، يرتجف ثم ينقطع */
    const len=Math.floor(ac.sampleRate*5.4),buf=ac.createBuffer(1,len,ac.sampleRate),d=buf.getChannelData(0);
    for(let i=0;i<len;i++)d[i]=(Math.random()*2-1)*(.55+.45*Math.sin(i/ac.sampleRate*23)*Math.sin(i/ac.sampleRate*3.1));
    const ns=ac.createBufferSource(),bp=ac.createBiquadFilter(),ng=ac.createGain();ns.buffer=buf;bp.type="bandpass";bp.frequency.value=1700;bp.Q.value=.9;
    ng.gain.setValueAtTime(0,t0);ng.gain.linearRampToValueAtTime(.55,t0+.25);ng.gain.linearRampToValueAtTime(.3,t0+5);ng.gain.setValueAtTime(.3,t0+5.25);ng.gain.linearRampToValueAtTime(0,t0+5.27);
    ns.connect(bp);bp.connect(ng);ng.connect(out);ns.start(t0);ns.stop(t0+5.4);
    const tone=(at,f,dur,vol,type)=>{const o=ac.createOscillator(),g=ac.createGain();o.type=type||"sine";o.frequency.value=f;
      g.gain.setValueAtTime(0,t0+at);g.gain.linearRampToValueAtTime(vol,t0+at+.02);g.gain.setValueAtTime(vol,t0+at+dur-.03);g.gain.linearRampToValueAtTime(0,t0+at+dur);
      o.connect(g);g.connect(out);o.start(t0+at);o.stop(t0+at+dur+.05);return o;};
    /* صفارات الاتصال */
    tone(.35,1250,.12,.22);tone(.6,1250,.12,.22);tone(1.05,880,.18,.2);
    /* «الغناء في التهوية»: لحن خافت ينزل ببطء ويهتز */
    [[1.7,523.25],[2.3,493.88],[2.9,466.16],[3.6,392]].forEach(([at,f])=>{const o=tone(at,f,.62,.13,"triangle"),l=ac.createOscillator(),lg=ac.createGain();
      l.frequency.value=6;lg.gain.value=f*.012;l.connect(lg);lg.connect(o.frequency);l.start(t0+at);l.stop(t0+at+.7);});
    /* انقطاع البث: نقرة قصيرة ثم صمت */
    tone(5.25,140,.06,.35,"square");
    return true;
  }catch(_){return false;}
}''')
open(P,'w',encoding='utf-8').write(s);print('patch64 ok')
