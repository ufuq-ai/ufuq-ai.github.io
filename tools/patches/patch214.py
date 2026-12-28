# 4.2 «اسأل أفق» يفهمك (28 ديسمبر 2026). من جذر المستودع: python3 tools/patches/patch214.py
# مخ جديد يفهم العامية والأخطاء الإملائية والأسئلة التي تكمّل ما قبلها، و66 معلومة، وشكل جديد للجواب.
# التدريب وملفاته في tools/ai/aq/ (اقرأ README هناك)، والمعلومات في patch214_facts.json وpatch214_facts_en.json.
import json,os,re,sys
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.join(H,'..','..');P=os.path.join(RT,'tools','src','ai-horizon.html')
s=open(P,encoding='utf-8').read();rd=lambda f:open(os.path.join(H,f),encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]);s=s.replace(o,n)
assert 'AQ:BEGIN' not in s,'already applied'
# 1) المعلومات ومصادرها (صيغ أسئلتها في ai/askq.txt)
F=json.loads(rd('patch214_facts.json'))
i=s.index('\n["K380"');j=s.index('\n',i+1);line=s[i:j]
add=''.join('\n'+json.dumps([k,v['c'],v['t'],v['k'],v['a'],v['tag'],v['src']],ensure_ascii=False)+',' for k,v in F.items())
s=s[:i]+line.rstrip(',')+','+add.rstrip(',')+(',' if line.endswith(',') else '')+s[j:]
rep('Object.assign(SRC,{"K364": [','Object.assign(SRC,'+json.dumps({k:[v['url'],v['src']] for k,v in F.items()},ensure_ascii=False)+');\nObject.assign(SRC,{"K364": [')
# 2) المخ وما حوله
rep("window.pqSetRaw=t=>{ASKQ_RAW=t;PQ=null;};","window.pqSetRaw=t=>{ASKQ_RAW=t;PQ=null;};\n/* AQ:BEGIN */\n"+rd('patch214.js').rstrip('\n')+"\n/* AQ:END */")
rep("function searchKB(q){q=kRoute(q);const r=searchKB1(q);if(kbPick(r)||!kLong(q))return r;","/* 4.2: «اسأل أفق» يسأل المخ أولًا (aqHits)، والبحث بالكلمات (searchKBw) لبقية الموقع، ولـ«اسأل أفق» إن لم يصل ملف المخ */\nfunction searchKB(q){return aqHits(q,null)||searchKBw(q);}\nfunction searchKBw(q){q=kRoute(q);const r=searchKB1(q);if(kbPick(r)||!kLong(q))return r;")
rep("  const hits=searchKB(q).filter(h=>h.score>=1.5).slice(0,6);","  const hits=searchKBw(q).filter(h=>h.score>=1.5).slice(0,6);")
rep('const r=searchKB(t.ar+" "+t.en)','const r=searchKBw(t.ar+" "+t.en)')
rep("const hits=searchKB(q).filter(h=>h.score>=2&&h.e.c","const hits=searchKBw(q).filter(h=>h.score>=2&&h.e.c")
rep("function kbPick(hits){const h=hits[0];","function kbPick(hits){const h=hits[0];if(hits.aq)return aqAns(hits.aq)?h:null;")
rep("function kbNear(hits){","function kbNear(hits){if(hits.aq)return false;")
rep("function kbOff(hits){","function kbOff(hits){if(hits.aq)return false;")
rep("function kbOutside(hits){","function kbOutside(hits){if(hits.aq)return !hits.aq.E.length&&hits.aq.none>.5;")
rep("function pqLoad(){pmLoad();","function pqLoad(){aqFetch().then(()=>{if(!AQ.ok)pmLoad();});")
rep("then(t=>{ASKQ_RAW=t;PQ=null;pqWarm();})","then(t=>{ASKQ_RAW=t;PQ=null;aqReadyUp();if(!AQ_URL)pqWarm();})")
rep("Promise.race([Promise.all([pqLoad(),pmLoad()]),","Promise.race([Promise.all([pqLoad(),aqFetch().then(()=>AQ.ok?0:pmLoad())]),")
rep("  await pqReady(3000);","  await pqReady(AQ_URL?7000:3000);")
rep('["يقرأ سؤالك","يبحث في "+arN(KB.length,W_INFO),"يرتّب أقرب ما وجد"]','AQ_OK?["يفهم سؤالك","يبحث في "+arN(KB.length,W_INFO)]:["يقرأ سؤالك","يبحث في "+arN(KB.length,W_INFO),"يرتّب أقرب ما وجد"]')
rep("function answerLocal(bubble,hits,q,deep,lead){","function answerLocal(bubble,hits,q,deep,lead){if(hits.aq)return aqAnswer(bubble,hits,q,lead);")
rep('  const lead=sm&&sm.lead||"",qq=sm&&sm.rest||q,f=chatFollow(qq),L=CHAT.last;','  const lead=sm&&sm.lead||"",qq=sm&&sm.rest||q,f0=chatFollow(qq),f=AQ_OK&&f0&&f0.q?null:f0,L=CHAT.last;')
rep("  if(f&&!f.q){\n    if(!L.e){","  if(AQ_OK&&f&&!f.q&&!f.first&&!f.sure&&L&&L.ask){aqTurn(bubble,L.subj?L.subj.s:qq,lead);return;}\n  if(f&&!f.q){\n    if(!L.e){")
rep("  if(f){const h2=searchKB(f.q)","  if(AQ_OK){aqTurn(bubble,qq,lead);return;}\n  if(f){const h2=searchKB(f.q)")
rep('+(MINI_URL?" وإذا لم أفهم سؤالك من كلماته، يفكّر «مخي الصغير» في معناه.":"")','+(AQ_OK?" وأفهم العامية وأخطاء الكتابة، وإن لم أتأكد من قصدك سألتك.":MINI_URL?" وإذا لم أفهم سؤالك من كلماته، يفكّر «مخي الصغير» في معناه.":"")')
rep("if(!ASK_ANIM()){fill();log.scrollTop=log.scrollHeight;return;}","if(!ASK_ANIM()){fill();askFollow(bubble,{follow:true});return;}") # بلا حركة: يبقى السؤال وأول الجواب ظاهرين
# 3) الشكل
rep(".d-form{display:flex;gap:8px;align-items:flex-end}",rd('patch214.css').rstrip('\n')+"\n.d-form{display:flex;gap:8px;align-items:flex-end}")
# 4) «كيف يعمل أفق؟» بعد التغيير
m=re.search(r'\["K187", "ai", "كيف يعمل أفق، مساعد هذه الموسوعة؟", "([^"]*)", "([^"]*)"',s);K187A="أفق يعمل بطريقة اسمها «البحث المعزز بالاسترجاع»: يبحث أولًا في معلومات الموسوعة الموثقة، ثم يجيب منها. حين تسأله، يقرأ سؤالك مخ صغير تدرّب على آلاف الأسئلة بالفصحى والعامية وبأخطاء الكتابة، ويعطي كل معلومة احتمالًا. فإن كان الاحتمال كافيًا عرض نص المعلومة كما هو مع مصدرها، وإن لم يتأكد سألك ماذا تقصد، وإن لم يجد الجواب قال لك ذلك. وكل هذا يحدث داخل جهازك، فلا يُرسل سؤالك إلى أي مكان. وفي نسخة أفق داخل Claude يرسل أفضل المعلومات إلى نموذج لغوي ليكتب منها جوابًا ويذكر أرقامها. اضغط «كيف فكّر أفق؟» تحت أي جواب لترى الخطوات."
s=s[:m.start(2)]+K187A+s[m.end(2):]
# 5) الإصدار 4.2
rep('الإصدار 4.1 · آخر تحديث 28 ديسمبر 2026','الإصدار 4.2 · آخر تحديث 28 ديسمبر 2026')
rep('const CHANGELOG=[\n','''const CHANGELOG=[
 {v:"4.2",date:"2026-12-28",title:"«اسأل أفق» يفهمك",items:["صار «اسأل أفق» يفهم كلامك كما تكتبه: بالفصحى أو العامية، وبأخطاء الكتابة، وبسؤال قصير يكمل ما قبله مثل «وكم حجمه؟». دربناه من جديد على آلاف الأسئلة، ويعمل كله داخل جهازك.","وإن لم يتأكد من قصدك سألك: «هل تقصد واحدًا من هذه؟»، وإن لم يعرف الجواب قال لا أعرف، ولم يخمّن.","ولو كتبت سؤالين في سطر واحد، مثل «كم يبعد القمر وكم حجمه؟»، يقسمهما ويجيب كل واحد.","وافتح «كيف فكّر أفق؟» تحت أي جواب لترى خلايا مخه وهي تعمل على سؤالك: كل نقطة خلية حقيقية، والذهبية هي التي دفعت نحو الجواب.","وصار له قاموس خاص به: أكثر من 800 كلمة من كلام الموسوعة ومعها مرادفاتها بالفصحى والعامية السعودية، فمن كتب «يزدرد» أو «يهلك» فهم أنه يقصد «يبتلع» و«يموت». كتبناه بأنفسنا، وراجعنا جزءًا منه على مصدرين مفتوحين برخصة CC BY 4.0: ووردنت العربية 4.0، ومرادفات جامعة بيرزيت.","والجواب صار أوضح على الجوال: الخلاصة أولًا بخط كبير، ثم بقية الشرح، ثم المصدر، ثم أسئلة تكمل بها.","وفي الموسوعة 66 معلومة جديدة عن أسئلة يسألها الناس كثيرًا: لماذا السماء زرقاء، ولماذا يبدو القمر كأنه يمشي معنا، وماذا يحدث لو اختفى القمر أو الشمس، والسفر عبر الزمن، وأكبر ثقب أسود معروف، ونجم سهيل، ولون الشمس الحقيقي، وأبولو 13، وغيرها."]},
''')
open(P,'w',encoding='utf-8').write(s)
# 6) البناء: رابطا المخ ببصمتهما
B=os.path.join(RT,'tools','build_public.py');b=open(B,encoding='utf-8').read()
def rb(o,n):
    global b
    assert b.count(o)==1,(b.count(o),o[:80]);b=b.replace(o,n)
rb("# 3.19 «وجهك في أفق»: صفحة شخصية الزائر me/","""# 4.2: مخ «اسأل أفق» في ai/aq.json وai/aq.bin (يكتبهما tools/ai/aq/build.sh)، يُجلبان عند فتح «اسأل أفق». بدونهما يعمل البحث القديم بالكلمات
AQJ,AQN=[os.path.join(AI_DIR,x) for x in ('aq.json','aq.bin')]
AQL='const AQ_URL="",AQ_BIN="";'
assert body.count(AQL)==1,'build_public: the 4.2 AQ_URL line changed'
if os.path.exists(AQJ) and os.path.exists(AQN):
    _h=hashlib.sha1(open(AQJ,'rb').read()+open(AQN,'rb').read()).hexdigest()[:12]
    body=body.replace(AQL,'const AQ_URL="ai/aq.json?v=%s",AQ_BIN="ai/aq.bin?v=%s";'%(_h,_h))
else:
    print('build_public: تنبيه: ai/aq.json أو ai/aq.bin غير موجود، فـ«اسأل أفق» بالبحث القديم')
# 3.19 «وجهك في أفق»: صفحة شخصية الزائر me/""")
rb('380 معلومة موثقة بمصادرها، وألعاب','446 معلومة موثقة بمصادرها، وألعاب')
open(B,'w',encoding='utf-8').write(b)
# 7) الإنجليزية
C=os.path.join(RT,'tools','src','en','content.json');c=json.load(open(C,encoding='utf-8'));E=json.loads(rd('patch214_facts_en.json'))
c['facts']+=[{"id":k,"t":E[k][0],"a":E[k][1],"ar":{"t":v['t'],"a":v['a'],"tag":v['tag']}} for k,v in F.items()]
k=[f for f in c['facts'] if f['id']=='K187'][0];k['ar']['a']=K187A
k['a']="Ufuq works with a method called “retrieval-augmented generation” (RAG): it first searches the encyclopedia's sourced facts, then answers from them. In the Arabic edition, a small brain trained on thousands of questions, in formal and everyday Arabic and with spelling mistakes, reads your question and gives each fact a probability. If the probability is high enough, it shows the fact as it is, with its source; if it is not sure, it asks you what you mean; and if it does not find the answer, it tells you so. All of this happens on your own device, so your question is not sent anywhere. This English edition matches the keywords in your question. In the edition of Ufuq inside Claude, it sends the best facts to a language model, which writes an answer from them and cites their numbers. The “How did Ufuq think?” button under each answer shows the steps."
c['sources'].update({'الجمعية الأمريكية لتقدم العلوم':'American Association for the Advancement of Science','مركز الشمس في جامعة ستانفورد':'Stanford Solar Center','سيرن':'CERN','أرشيف ناسا للكواكب الخارجية':'NASA Exoplanet Archive','فلكية جدة (صحيفة اليوم)':'Jeddah Astronomy Society (Alyaum newspaper)','StarDate (مرصد ماكدونالد)':'StarDate (McDonald Observatory)','ناسا (مركز غودارد)':'NASA Goddard','متحف سميثسونيان للطيران والفضاء':'Smithsonian National Air and Space Museum','المعهد الأمريكي للفيزياء':'American Institute of Physics','ناسا والمعهد الوطني الأمريكي للمعايير':'NASA and NIST','وزارة الطاقة الأمريكية':'U.S. Department of Energy','جامعة بورتسموث':'University of Portsmouth','مجلة Quanta':'Quanta Magazine','إحصاء الفلكي جوناثان ماكدويل':"Jonathan McDowell's satellite statistics",'موقع الوظائف الحكومي الأمريكي':'USAJOBS','الموقع الرسمي لستيفن هوكينغ':"Stephen Hawking's official website",'جامعة شيكاغو':'University of Chicago','ورقة مصفوفة التلسكوب في Science':'Telescope Array paper in Science','أرشيف الأمن القومي (جامعة جورج واشنطن)':'National Security Archive (George Washington University)','متاحف غرينتش الملكية':'Royal Museums Greenwich'})
open(C,'w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=1)+'\n')
print('patch214 ok')
