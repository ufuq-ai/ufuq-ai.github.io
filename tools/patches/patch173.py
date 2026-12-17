# 3.7 «تبويب بأسرار» (فكرة خالد، 17 ديسمبر 2026): وجوهه في التبويب الحي، وأشياء غامضة نادرة، وحماية الاسم من الحفظ ناقصًا.
# التفاصيل في tools/README.md، قسم «تبويب حيّ». يُطبَّق بعد patch172.py.
import os
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(rel,a[:70],s.count(a));s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)

src=open(os.path.join(T,'src/ai-horizon.html'),encoding='utf-8').read()
A='/* ===== تبويب حيّ (3.6، فكرة خالد) =====\n'
B='addEventListener("load",tabAgain);addEventListener("beforeprint",tabStop);addEventListener("afterprint",tabAgain);\n'
assert src.count(A)==1 and src.count(B)==1
OLD=src[src.index(A):src.index(B)+len(B)]
NEW=open(os.path.join(H,'patch173_tab.js'),encoding='utf-8').read()

FX_AR_OLD='const TAB_FX=["\\u200f🌑🌒🌓🌔🌝","قمر الليلة {m}","ارفع رأسك ✨","\\u200f🌚"];'
FX_EN_OLD='const TAB_FX=["🌑🌒🌓🌔🌝","Tonight’s moon {m}","Look up ✨","🌚"];'
FX_AR='const TAB_FX=["\\u200f🌑🌒🌓🌔🌝","3:","قمر الليلة {m}",":)","ارفع رأسك ✨",":(","\\u200f🌚"];'
FX_EN='const TAB_FX=["🌑🌒🌓🌔🌝","3:","Tonight’s moon {m}",":)","Look up ✨",":(","🌚"];'
SP_AR='const TAB_SP={see:"i see you :)",night:"ليش صاحي؟ :)",cat:">:3",wow:"📡 6EQUJ5"};'
SP_EN='const TAB_SP={see:"i see you :)",night:"why are you up? :)",cat:">:3",wow:"📡 6EQUJ5"};'
assert NEW.count(FX_AR)==1 and NEW.count(SP_AR)==1

edit('src/ai-horizon.html',[
 (OLD,NEW),
 ('<small class="ver">الإصدار 3.6 · آخر تحديث 17 ديسمبر 2026</small>','<small class="ver">الإصدار 3.7 · آخر تحديث 17 ديسمبر 2026</small>'),
 ('const CHANGELOG=[\n','const CHANGELOG=[\n {v:"3.7",date:"2026-12-17",title:"تبويب بأسرار",items:['
  '"صار تبويب «أفق» يكتب لك وجوهًا صغيرة بين مرة وأخرى، مثل \\u20663:\\u2069 و\\u2066:)\\u2069 و\\u2066:(\\u2069، وفيه أشياء غامضة لا تظهر إلا نادرًا أو في وقتها. لن نقول أين ولا متى، راقب التبويب 👀",'
  '"وإذا ذهبت بالفأرة إلى أعلى النافذة، أو ضغطت اختصارًا لحفظ الصفحة في المفضلة، أو تركت الصفحة إلى شيء آخر، يقف التبويب ويرجع اسم الصفحة كاملًا، فيُحفظ ويُشارك كاملًا.",'
  '"وعلى الجوال يرتاح الاسم كاملًا عشرين ثانية بين كل مرة وأخرى."]},\n'),
])
edit('src/en/ui.py',[
 ("    # ---------- the living tab title (3.6) ----------\n    ("+repr(FX_AR_OLD)+",\n     "+repr(FX_EN_OLD)+"),\n",
  "    # ---------- the living tab title (3.6, its faces and secrets 3.7) ----------\n    ("+repr(FX_AR)+",\n     "+repr(FX_EN)+"),\n"
  "    ("+repr(SP_AR)+",\n     "+repr(SP_EN)+"),\n"),
])
print('patch173 ok')
