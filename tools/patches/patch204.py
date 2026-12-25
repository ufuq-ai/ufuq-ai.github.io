# 3.21.5: الصفحة المفتوحة من قبل تأخذ آخر نسخة من الموقع وحدها وقت العدّ، فلا يبقى زائر على نسخة قديمة
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r('الإصدار 3.21.4 · آخر تحديث 25 ديسمبر','الإصدار 3.21.5 · آخر تحديث 25 ديسمبر')
r('fixes:[{v:"3.21.4",','fixes:[{v:"3.21.5",date:"2026-12-25",text:"صارت الصفحة المفتوحة عندك وقت العدّ تأخذ آخر نسخة من الموقع وحدها، ولا تتحدث وأنت تكتب أو تلعب."},{v:"3.21.4",')
r('const kfOn=()=>!!KF_JS&&Date.now()<KF_END;\n','''const kfOn=()=>!!KF_JS&&Date.now()<KF_END;
/* 3.21.5: الصفحة المفتوحة من قبل تأخذ آخر نسخة من الموقع وحدها، من ربع ساعة قبل نهاية العدّ. لا تتحدث إلا والزائر على الرئيسية بلا كتابة ولا بطاقة مفتوحة، وبين كل محاولتين دقيقة ونصف، وأربع محاولات على الأكثر */
if(KF_CD&&/^http/.test(location.protocol)){const A=KF_CD-9e5,Z=KF_CD+1728e5,t0=Date.now();let touch=0,base=Date.parse(document.lastModified)||0,busy=0;if(base>t0-3e4)base=0;
  const calm=()=>/^#?(home)?$/.test(location.hash)&&Date.now()-touch>6e3&&!document.querySelector("dialog[open],.egg-pop,.gw,.drawer:not([hidden])")&&![...document.querySelectorAll("input,textarea")].some(e=>e===document.activeElement||e.type!=="checkbox"&&e.type!=="radio"&&e.type!=="range"&&e.value!==e.defaultValue);
  const look=async()=>{const n=Date.now();if(busy||n<A||n>Z)return;busy=1;try{const q=await fetch(location.pathname+"?t="+n,{method:"HEAD",cache:"no-store"}),m=q.ok&&Date.parse(q.headers.get("last-modified"));if(m){if(!base)base=m;else if(m>base+1e3&&(m-base>504e5||(m-base)%9e5>1e3)){/* فرق أرباع ساعة كاملة: منطقة زمنية مختلفة لا نسخة جديدة */const k="ufuq-new",[c,t]=(sessionStorage.getItem(k)||"0,0").split(",").map(Number);if(c<4&&Math.abs(n-t)>9e4&&calm()&&Math.abs(KF_CD-Date.now())>3e4){sessionStorage.setItem(k,(c+1)+","+n);location.reload();}}}}catch(e){}busy=0;};
  ["pointerdown","keydown","scroll"].forEach(e=>addEventListener(e,()=>{touch=Date.now();},{passive:true}));document.addEventListener("visibilitychange",()=>{if(!document.hidden)setTimeout(look,800);});
  setTimeout(look,6e3);const nx=()=>{const L=A-Date.now();if(L>0)setTimeout(nx,Math.min(L+Math.random()*9e4,36e5));else if(Date.now()<Z){look();setTimeout(nx,Date.now()<KF_CD?6e4+Math.random()*6e4:18e5);}};nx();}
''')
open(P,'w',encoding='utf-8').write(s);print('patch204 ok')
