# المعاينة الخاصة: الموقع قبل (الحي 4.1) وبعد (4.2)، وصفحة صغيرة تبدّل بينهما بالسؤال نفسه
import sys,os,shutil,subprocess,re
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');O=os.path.abspath(sys.argv[1]);BASE=sys.argv[2] if len(sys.argv)>2 else 'origin/main'
if not os.path.isdir(O):os.makedirs(O)
new=open(R+'/index.html',encoding='utf-8').read()
old=subprocess.run(['git','-C',R,'show',BASE+':index.html'],capture_output=True).stdout.decode()
INJ='''<script>/* للمعاينة فقط: تفتح «اسأل أفق» مباشرة، وتخبر الصفحة الأم بآخر سؤال ليُسأل في النسخة الثانية */
{const add=q=>{q=String(q||"").trim();if(q)parent.postMessage({asked:q},"*");};
document.getElementById("ask-form").addEventListener("submit",()=>add(document.getElementById("ask-input").value),true);
document.getElementById("drawer").addEventListener("click",e=>{const b=e.target.closest(".schip,.aq-opt");if(b&&!b.classList.contains("no"))add(b.textContent);},true);
let busy=Promise.resolve();addEventListener("message",e=>{if(e.source!==parent||!e.data||!Array.isArray(e.data.ask))return;if(drawer.hidden)openDrawer();for(const q of e.data.ask)busy=busy.then(()=>ask(String(q))).catch(()=>{});});
const go=()=>setTimeout(()=>{openDrawer();document.activeElement.blur();parent.postMessage({ready:1},"*");},300);document.readyState==="complete"?go():addEventListener("load",go);}
</script>'''
def fix(s):
    n=s.count('(location.hostname||"")');assert n>=3,n
    s=s.replace('(location.hostname||"")','("ufuq-ai.github.io")')
    i=s.rindex('</body>');return s[:i]+INJ+s[i:]
open(O+'/after.html','w',encoding='utf-8').write(fix(new));
# القديمة تقرأ بنكها هي، لا البنك الجديد
for a,b in (('ASKQ_URL="ai/askq.txt','ASKQ_URL="old/ai/askq.txt'),('miniGet("kb.json"','miniGet("../old/ai/kb.json"'),('miniGet("kb.bin"','miniGet("../old/ai/kb.bin"')):
    assert old.count(a)==1,a;old=old.replace(a,b)
open(O+'/before.html','w',encoding='utf-8').write(fix(old))
for f in ('askq.txt','kb.json','kb.bin'):
    os.makedirs(O+'/old/ai',exist_ok=True);open(O+'/old/ai/'+f,'wb').write(subprocess.run(['git','-C',R,'show',BASE+':ai/'+f],capture_output=True).stdout)
# ملفات الموقع التي تطلبها الصفحتان (الجديدة أولًا، ثم ما ينقص من القديمة)
KEEP=('ai/','fest/','fonts/','lazy/','me/','sky/','star/','up/','vault/','favicon.svg','apple-touch-icon.png')
def put(rel,data):
    p=O+'/'+rel;os.makedirs(os.path.dirname(p) or O,exist_ok=True);open(p,'wb').write(data)
for root,_,fs in os.walk(R):
    for f in fs:
        rel=os.path.relpath(root+'/'+f,R)
        if rel.startswith(KEEP) :put(rel,open(root+'/'+f,'rb').read())
shutil.copy(R+'/tools/preview/ask.html',O+'/index.html')
for r in ('LICENSE-MiniLM.txt',):
    if os.path.exists(O+'/ai/'+r):os.remove(O+'/ai/'+r)
