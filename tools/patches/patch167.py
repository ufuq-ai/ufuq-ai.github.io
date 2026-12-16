# 3.2 (تكملة): صف «شكل أفق» يُخفى في النسخة الإنجليزية بالخاصية hidden مثل بقية الصفوف العربية فقط،
#  لأن اختبار en.js يعدّ الصفوف بلا hidden، والإخفاء بالـCSS وحده لا يكفيه.
import os
D=os.path.dirname(os.path.abspath(__file__))
T=os.path.join(D,'..')
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80]);s=s.replace(o,n)
    open(p,'w',encoding='utf-8').write(s)
edit('src/en/ui.py',[
 ("    ('<div class=\"set-row\"><div><b>جولة «ابدأ من هنا»</b>', '<div class=\"set-row\" hidden><div><b>جولة «ابدأ من هنا»</b>'),\n",
  "    ('<div class=\"set-row\"><div><b>جولة «ابدأ من هنا»</b>', '<div class=\"set-row\" hidden><div><b>جولة «ابدأ من هنا»</b>'),\n"
  "    # 3.2: the look switch is for the Arabic page's two looks\n"
  "    ('<div class=\"set-row\" id=\"set-look-row\">', '<div class=\"set-row\" id=\"set-look-row\" hidden>'),\n"),
])
print('patch167 ok')
