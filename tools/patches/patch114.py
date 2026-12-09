# 2.2 احتفال «بحر الأحزان» (خالد، 9 ديسمبر 2026: «نغير ثيم الموقع كله … لفترة بس و نرجع للاساسي»، «اول ما تدخل يكون مفعل»،
# «لمدة اسبوع»، وزر يرجّع الشكل المعتاد «اكيد»، والإنجليزية «لا»):
#  - من الخميس 11 ديسمبر 00:00 حتى الجمعة 18 ديسمبر 00:00 بتوقيت السعودية: صنف sea-on على <html> يبدّل ألوان الموقع إلى ألوان بحر ليلي وفانوس.
#    يُطبَّق في سكربت الرأس قبل الرسم (لا وميض)، ولا يعمل مع «وضع الرصد الأحمر» (CSS :not(.red-mode)) ولا في النسخة الإنجليزية.
#  - بطاقة في الرئيسية فيها «سهيل»: شخصية بكسل أصلية من رسم أفق، لا من رسومات اللعبة. ونص يقول إن الاحتفال من محبي اللعبة ولا علاقة رسمية له بالشركة.
#    (خالد أراد هورنت نفسها، فاتفقنا أن يرسمها هو إن شاء ويحل رسمه محل سهيل؛ ولا تُنسخ رسومات اللعبة ولا رسومات فنانين آخرين.)
#  - زر في البطاقة ومفتاح في الإعدادات (يظهر في الأسبوع فقط): ufuq-set.sea=false يرجّع الشكل المعتاد.
#  - المعلومة (موعد التوسعة ومجانيتها) من Gematsu وGame Informer؛ لم نصل إلى صفحة رسمية من تيم شيري في هذه الجلسة.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

ART='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 44" shape-rendering="crispEdges" role="img" aria-label="سهيل، رحّال يحمل فانوسًا على صخرة في البحر ليلًا"><defs><linearGradient id="sea-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120f26"/><stop offset="1" stop-color="#23315a"/></linearGradient></defs><rect width="48" height="44" fill="url(#sea-sky)"/><path fill="#e9e4ff" d="M15 2h1v1h-1zM3 3h1v1h-1zM27 4h1v1h-1zM20 7h1v1h-1zM9 9h1v1h-1zM24 12h1v1h-1zM11 14h1v1h-1zM44 16h1v1h-1zM6 17h1v1h-1zM35 20h1v1h-1zM2 24h1v1h-1z"/><path fill="#efe2b8" d="M35 1h6v1h-6zM34 2h8v1h-8zM33 3h10v1h-10zM33 4h10v1h-10zM33 5h9v1h-9zM33 6h8v1h-8zM33 7h7v1h-7zM33 8h6v1h-6zM34 9h4v1h-4zM35 10h2v1h-2z"/><path fill="#fff6d6" d="M12 4h1v1h-1z"/><path fill="#fff6d6" fill-opacity="0.55" d="M10 5h2v1h-2zM8 6h2v1h-2z"/><path fill="#d6c491" d="M42 5h1v1h-1zM41 6h2v1h-2zM40 7h3v1h-3zM39 8h4v1h-4zM38 9h4v1h-4zM37 10h4v1h-4z"/><path fill="#241d2f" d="M20 29h1v1h-1zM22 29h4v1h-4zM27 29h1v1h-1zM19 30h1v1h-1zM21 30h4v1h-4zM26 30h3v1h-3zM18 31h1v1h-1zM20 31h4v1h-4zM25 31h4v1h-4zM17 32h1v1h-1zM19 32h4v1h-4zM24 32h4v1h-4zM29 32h2v1h-2zM16 33h1v1h-1zM18 33h4v1h-4zM23 33h4v1h-4zM28 33h4v1h-4zM15 34h1v1h-1zM17 34h4v1h-4zM22 34h4v1h-4zM27 34h4v1h-4zM32 34h1v1h-1z"/><path fill="#322840" d="M21 29h1v1h-1zM26 29h1v1h-1zM20 30h1v1h-1zM25 30h1v1h-1zM19 31h1v1h-1zM24 31h1v1h-1zM29 31h1v1h-1zM18 32h1v1h-1zM23 32h1v1h-1zM28 32h1v1h-1zM17 33h1v1h-1zM22 33h1v1h-1zM27 33h1v1h-1zM16 34h1v1h-1zM21 34h1v1h-1zM26 34h1v1h-1zM31 34h1v1h-1z"/><path fill="#173a5c" d="M0 32h1v1h-1zM4 32h8v1h-8zM15 32h2v1h-2zM31 32h3v1h-3zM39 32h6v1h-6zM2 33h8v1h-8zM13 33h3v1h-3zM35 33h8v1h-8zM46 33h2v1h-2zM0 34h8v1h-8zM11 34h4v1h-4zM33 34h4v1h-4zM39 34h2v1h-2zM44 34h4v1h-4zM0 35h6v1h-6zM9 35h8v1h-8zM20 35h8v1h-8zM31 35h8v1h-8zM42 35h6v1h-6z"/><path fill="#2b5f86" d="M1 32h1v1h-1zM3 32h1v1h-1zM12 32h1v1h-1zM14 32h1v1h-1zM34 32h1v1h-1zM36 32h1v1h-1zM45 32h1v1h-1zM47 32h1v1h-1zM1 33h1v1h-1zM10 33h1v1h-1zM12 33h1v1h-1zM32 33h1v1h-1zM34 33h1v1h-1zM43 33h1v1h-1zM45 33h1v1h-1zM8 34h1v1h-1zM10 34h1v1h-1zM41 34h1v1h-1zM43 34h1v1h-1zM6 35h1v1h-1zM8 35h1v1h-1zM17 35h1v1h-1zM19 35h1v1h-1zM28 35h1v1h-1zM30 35h1v1h-1zM39 35h1v1h-1zM41 35h1v1h-1zM4 36h1v1h-1zM6 36h1v1h-1zM15 36h1v1h-1zM17 36h1v1h-1zM26 36h1v1h-1zM28 36h1v1h-1zM39 36h1v1h-1zM2 37h1v1h-1zM4 37h1v1h-1zM13 37h1v1h-1zM15 37h1v1h-1zM24 37h1v1h-1zM26 37h1v1h-1zM35 37h1v1h-1zM37 37h1v1h-1zM46 37h1v1h-1z"/><path fill="#a9d6ea" d="M2 32h1v1h-1zM13 32h1v1h-1zM35 32h1v1h-1zM46 32h1v1h-1zM0 33h1v1h-1zM11 33h1v1h-1zM33 33h1v1h-1zM44 33h1v1h-1zM9 34h1v1h-1zM42 34h1v1h-1zM7 35h1v1h-1zM18 35h1v1h-1zM29 35h1v1h-1zM40 35h1v1h-1zM5 36h1v1h-1zM16 36h1v1h-1zM27 36h1v1h-1zM3 37h1v1h-1zM14 37h1v1h-1zM25 37h1v1h-1zM36 37h1v1h-1zM47 37h1v1h-1zM1 38h1v1h-1zM12 38h1v1h-1zM23 38h1v1h-1zM34 38h1v1h-1zM45 38h1v1h-1zM10 39h1v1h-1zM21 39h1v1h-1zM32 39h1v1h-1zM43 39h1v1h-1z"/><path fill="#d9cc9e" d="M37 32h2v1h-2zM37 34h2v1h-2zM37 36h2v1h-2zM37 38h2v1h-2zM37 40h2v1h-2zM37 42h2v1h-2z"/><path fill="#10283f" d="M0 36h4v1h-4zM7 36h8v1h-8zM18 36h8v1h-8zM29 36h8v1h-8zM40 36h8v1h-8zM0 37h2v1h-2zM5 37h8v1h-8zM16 37h8v1h-8zM27 37h8v1h-8zM38 37h8v1h-8zM0 38h1v1h-1zM2 38h10v1h-10zM13 38h10v1h-10zM24 38h10v1h-10zM35 38h2v1h-2zM39 38h6v1h-6zM46 38h2v1h-2zM0 39h10v1h-10zM11 39h10v1h-10zM22 39h10v1h-10zM33 39h10v1h-10zM44 39h4v1h-4z"/><path fill="#0b1c2e" d="M0 40h37v1h-37zM39 40h9v1h-9zM0 41h48v1h-48zM0 42h37v1h-37zM39 42h9v1h-9zM0 43h48v1h-48z"/><path fill="#ffe3a0" fill-opacity="0.03" d="M28 10h1v1h-1zM32 10h1v1h-1zM26 12h1v1h-1zM34 12h1v1h-1zM34 16h1v1h-1zM28 18h1v1h-1zM32 18h1v1h-1z"/><path fill="#ffe3a0" fill-opacity="0.06" d="M29 10h1v1h-1zM31 10h1v1h-1zM26 13h1v1h-1zM34 13h1v1h-1zM26 15h1v1h-1zM34 15h1v1h-1zM29 18h1v1h-1zM31 18h1v1h-1z"/><path fill="#ffe3a0" fill-opacity="0.07" d="M30 10h1v1h-1zM26 14h1v1h-1zM34 14h1v1h-1z"/><path fill="#ffe3a0" fill-opacity="0.05" d="M27 11h1v1h-1zM33 11h1v1h-1zM27 17h1v1h-1zM33 17h1v1h-1z"/><path fill="#ffe3a0" fill-opacity="0.1" d="M28 11h1v1h-1zM32 11h1v1h-1zM27 12h1v1h-1zM33 12h1v1h-1zM27 16h1v1h-1zM33 16h1v1h-1zM28 17h1v1h-1zM32 17h1v1h-1z"/><path fill="#ffe3a0" fill-opacity="0.14" d="M29 11h1v1h-1zM31 11h1v1h-1zM27 13h1v1h-1zM33 13h1v1h-1zM27 15h1v1h-1zM33 15h1v1h-1zM29 17h1v1h-1zM31 17h1v1h-1z"/><path fill="#ffe3a0" fill-opacity="0.16" d="M30 11h1v1h-1zM27 14h1v1h-1zM33 14h1v1h-1z"/><path fill="#ffe3a0" fill-opacity="0.17" d="M28 12h1v1h-1zM32 12h1v1h-1zM28 16h1v1h-1z"/><path fill="#ffe3a0" fill-opacity="0.22" d="M29 12h1v1h-1zM31 12h1v1h-1zM28 13h1v1h-1zM28 15h1v1h-1zM32 15h1v1h-1z"/><path fill="#ffe3a0" fill-opacity="0.24" d="M30 12h1v1h-1zM28 14h1v1h-1zM32 14h1v1h-1z"/><path fill="#9a8458" d="M29 13h4v1h-4zM29 14h1v1h-1zM31 14h1v1h-1zM29 15h1v1h-1zM31 15h1v1h-1zM29 16h4v1h-4z"/><path fill="#ffd796" d="M30 14h1v1h-1zM30 15h1v1h-1zM21 16h1v1h-1zM23 16h1v1h-1z"/><path fill="#2f1f5e" d="M25 14h1v1h-1zM25 15h1v1h-1zM26 16h1v1h-1zM26 17h1v1h-1zM26 18h1v1h-1zM16 19h1v1h-1zM27 19h1v1h-1zM16 20h1v1h-1zM28 20h2v1h-2zM15 21h1v1h-1zM29 21h1v1h-1zM15 22h1v1h-1zM29 22h1v1h-1zM15 23h1v1h-1zM29 23h1v1h-1zM15 24h1v1h-1zM29 24h1v1h-1zM16 25h1v1h-1zM21 25h1v1h-1zM25 25h1v1h-1zM29 25h1v1h-1zM16 26h2v1h-2zM20 26h2v1h-2zM24 26h2v1h-2zM28 26h2v1h-2zM18 27h2v1h-2zM27 27h2v1h-2z"/><path fill="#7a5532" d="M30 17h1v1h-1zM30 18h1v1h-1zM30 19h1v1h-1zM30 20h1v1h-1zM30 21h1v1h-1zM30 22h1v1h-1zM30 23h1v1h-1zM30 24h1v1h-1zM30 25h1v1h-1zM30 26h1v1h-1zM30 27h1v1h-1zM30 28h1v1h-1z"/><path fill="#5b3fa8" d="M20 11h3v1h-3zM19 12h1v1h-1zM21 12h3v1h-3zM18 13h1v1h-1zM20 13h5v1h-5zM18 14h1v1h-1zM20 14h5v1h-5zM17 15h1v1h-1zM19 15h1v1h-1zM24 15h1v1h-1zM17 16h1v1h-1zM25 16h1v1h-1zM17 17h2v1h-2zM25 17h1v1h-1zM17 18h3v1h-3zM24 18h2v1h-2zM17 19h10v1h-10zM17 20h1v1h-1zM19 20h9v1h-9zM16 21h2v1h-2zM19 21h10v1h-10zM16 22h2v1h-2zM19 22h10v1h-10zM16 23h13v1h-13zM16 24h13v1h-13zM17 25h4v1h-4zM22 25h3v1h-3zM26 25h3v1h-3zM18 26h2v1h-2zM22 26h2v1h-2zM26 26h2v1h-2z"/><path fill="#8466d8" d="M20 12h1v1h-1zM19 13h1v1h-1zM19 14h1v1h-1zM18 15h1v1h-1zM18 16h1v1h-1zM18 20h1v1h-1zM18 21h1v1h-1zM18 22h1v1h-1z"/><path fill="#15102a" d="M20 15h4v1h-4zM19 16h2v1h-2zM22 16h1v1h-1zM24 16h1v1h-1zM19 17h6v1h-6zM20 18h4v1h-4z"/><path fill="#1c1530" d="M21 28h2v1h-2zM25 28h2v1h-2z"/></svg>'

# ---------- سكربت الرأس: قبل الرسم ----------
rep('if(u.theme==="light"||u.theme==="dark")r.setAttribute("data-theme",u.theme);}catch(e){}</script>',
    'if(u.theme==="light"||u.theme==="dark")r.setAttribute("data-theme",u.theme);var n=Date.now();if(n>=1796936400000&&n<1797541200000&&u.sea!==false&&r.lang!=="en")r.classList.add("sea-on");}catch(e){}</script>')

# ---------- CSS ----------
rep('/* home: this day in space history */\n',
"""/* احتفال «بحر الأحزان» (2.2): ألوان بحر ليلي وفانوس، أسبوعًا. لا تعمل مع الوضع الأحمر */
:root.sea-on:not(.red-mode){
  --bg:#eef5f6; --surface:#ffffff; --surface-2:#dcedf0; --fg:#0e2430; --muted:#445f6b; --line:#c3dbe0;
  --accent:#0e6b78; --accent-soft:#d4ecef; --accent-ink:#ffffff; --cyan:#0b6470; --gold:#8a5a00;
  --grad:linear-gradient(135deg,#0e6b78,#29508f); --glow:rgba(14,107,120,.25);
  --sky:#061823; --sky-2:#0d2c3b; --sky-fg:#eaf6f8; --sky-muted:#a6c5cd; --sky-line:rgba(150,210,222,.26); --sky-accent:#ffd796; --rim:#8fd0da;
}
@media (prefers-color-scheme:dark){:root.sea-on:not(.red-mode):not([data-theme="light"]){
  --bg:#05131b; --surface:#0b2230; --surface-2:#113043; --fg:#e7f3f5; --muted:#9dbbc4; --line:#1d475b;
  --accent:#6fd0dc; --accent-soft:#0e3946; --accent-ink:#04161e; --cyan:#6fd0dc; --gold:#ffd796;
  --grad:linear-gradient(135deg,#1a8796,#2c5ca0); --glow:rgba(90,200,215,.34);
}}
:root.sea-on:not(.red-mode)[data-theme="dark"]{
  --bg:#05131b; --surface:#0b2230; --surface-2:#113043; --fg:#e7f3f5; --muted:#9dbbc4; --line:#1d475b;
  --accent:#6fd0dc; --accent-soft:#0e3946; --accent-ink:#04161e; --cyan:#6fd0dc; --gold:#ffd796;
  --grad:linear-gradient(135deg,#1a8796,#2c5ca0); --glow:rgba(90,200,215,.34);
}
:root.sea-on:not(.red-mode) .top{background:rgba(5,22,32,.92)}
:root.sea-on:not(.red-mode) .links a[aria-current="page"]{background:linear-gradient(135deg,#1a8796,#2c5ca0)}
:root.sea-on:not(.red-mode) .hero{background:
  radial-gradient(55% 50% at 80% 8%,rgba(255,215,150,.20),transparent 70%),
  radial-gradient(60% 55% at 14% 12%,rgba(40,150,170,.45),transparent 70%),
  radial-gradient(70% 45% at 50% 100%,rgba(20,80,130,.55),transparent 75%),
  var(--sky)}
@supports ((-webkit-background-clip:text) or (background-clip:text)){
  :root.sea-on:not(.red-mode) .hero h1{background:linear-gradient(100deg,#ffffff 8%,#bfe9ef 50%,#ffd796 94%);-webkit-background-clip:text;background-clip:text;color:transparent}}
:root.sea-on:not(.red-mode) .hero .lede{color:#cfe6ea}
:root.sea-on:not(.red-mode) .search input{border-color:rgba(150,215,225,.5)}
:root.sea-on:not(.red-mode) .quick button{border-color:rgba(150,215,225,.4)}
:root.sea-on:not(.red-mode) .quick button:hover{background:rgba(111,208,220,.25)}
.sea-card{display:flex;align-items:center;gap:18px;padding:18px 20px;color:var(--sky-fg);border:1px solid var(--sky-line);border-radius:18px;
  background:radial-gradient(80% 120% at 100% 0%,rgba(255,215,150,.14),transparent 60%),radial-gradient(90% 120% at 0% 100%,rgba(40,140,170,.38),transparent 62%),var(--sky-2)}
.sea-art{flex:none;width:132px;border-radius:12px;overflow:hidden;border:1px solid var(--sky-line);line-height:0}
.sea-art svg{width:100%;height:auto;display:block}
.sea-tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.sea-tx .kick{color:#ffd796;font-size:.85rem}
.sea-tx h3{font-family:var(--f-display);font-weight:700;font-size:1.3rem;line-height:1.6;color:var(--sky-fg)}
.sea-tx p{color:var(--sky-muted);font-size:.95rem;line-height:1.8}
.sea-tx .sea-fine{font-size:.82rem}
.sea-tx .src-link{color:var(--sky-accent)}
.sea-tx .btn{align-self:flex-start;margin-top:6px;color:var(--sky-fg);border-color:var(--sky-line);background:rgba(255,255,255,.06)}
.sea-tx .btn:hover{border-color:var(--sky-accent)}
@media (max-width:480px){.sea-card{flex-direction:column;align-items:stretch}.sea-art{width:100%;max-width:300px;align-self:center}}
/* home: this day in space history */
""")

# ---------- الإعدادات: مفتاح يظهر في الأسبوع فقط ----------
rep('<button class="sw" id="set-red" type="button" role="switch" aria-checked="false" aria-labelledby="set-red-l"></button></div>',
    '<button class="sw" id="set-red" type="button" role="switch" aria-checked="false" aria-labelledby="set-red-l"></button></div>\n      <div class="set-row" id="set-sea-row" hidden><div><b id="set-sea-l">ثيم «بحر الأحزان» 🌊</b><small>ألوان البحر احتفالًا بالتوسعة، حتى آخر يوم الخميس 17 ديسمبر.</small></div><button class="sw" id="set-sea" type="button" role="switch" aria-checked="false" aria-labelledby="set-sea-l"></button></div>')
rep('  H.classList.toggle("red-mode",!!setGet().red);H.classList.toggle("fun-on",!!setGet().fun);}',
    '  H.classList.toggle("red-mode",!!setGet().red);H.classList.toggle("fun-on",!!setGet().fun);H.classList.toggle("sea-on",seaWeek()&&setGet().sea!==false);}')
rep('$("#set-red-tip").hidden=!setGet().red;\n',
    '$("#set-red-tip").hidden=!setGet().red;\n  $("#set-sea").setAttribute("aria-checked",String(seaWeek()&&setGet().sea!==false));$("#set-sea-row").hidden=!seaWeek();\n')
rep('function setPut(p){store.set(SET_K,Object.assign(setGet(),p));applySet();setSync();}\n',
    'function setPut(p){store.set(SET_K,Object.assign(setGet(),p));applySet();setSync();}\n$("#set-sea").onclick=()=>{setPut({sea:setGet().sea===false});seaHome();};\n')

# ---------- الرئيسية: بطاقة الاحتفال ----------
rep('  <div id="sg-home"></div>\n','  <div id="sea-home"></div>\n  <div id="sg-home"></div>\n')
rep('  sgHome();\n','  seaHome();\n  sgHome();\n')

rep('/* استطلاع «تحديث أفق الجاي» (2.1): صوت واحد',
"""/* احتفال «بحر الأحزان» (2.2): أسبوع من الخميس 11 ديسمبر بتوقيت السعودية. «سهيل» شخصية أصلية من رسم أفق */
const SEA_A=1796936400000,SEA_B=1797541200000;
function seaWeek(){const n=Date.now();return n>=SEA_A&&n<SEA_B&&document.documentElement.lang!=="en";}
const SEA_ART='"""+ART+"""';
const SEASRC={gm:["Gematsu (موعد التوسعة)","https://gematsu.com/2026/11/hollow-knight-silksong-free-expansion-sea-of-sorrow-launches-december-11"],gi:["Game Informer (إعلان التوسعة المجانية)","https://gameinformer.com/2025/12/16/hollow-knight-silksong-sea-of-sorrow-is-a-free-nautical-expansion-launching-next-year"]};
function seaHome(){const ph=$("#sea-home")||$("#view .sea-sec");if(!ph)return;
  if(!seaWeek()){if(ph.id==="sea-home")ph.remove();return;}
  const on=setGet().sea!==false,sec=el("section","sec sea-sec"),w=el("div","wrap"),card=el("div","sea-card");
  card.innerHTML=`<div class="sea-art">${SEA_ART}</div><div class="sea-tx"><span class="kick">احتفال 🌊</span><h3>أسبوع «بحر الأحزان»</h3>
    <p>«بحر الأحزان» أول توسعة للعبة «هولو نايت: سلكسونغ»، وموعدها 11 ديسمبر، مجانًا لكل من يملك اللعبة. فلبس أفق ثوب البحر احتفالًا بها أسبوعًا، حتى آخر يوم الخميس 17 ديسمبر.</p>
    <p class="sea-fine">احتفال من محبي اللعبة في أفق، ولا علاقة رسمية له بشركة «تيم شيري» صانعة اللعبة. و«سهيل» شخصية من رسم أفق. المصادر: ${Object.values(SEASRC).map(([n,u])=>`<a class="src-link" href="${u}" target="_blank" rel="noopener noreferrer">${n}</a>`).join("، ")}</p>
    <button class="btn btn-line" type="button">${on?"رجّع شكل أفق المعتاد":"شغّل ثيم البحر 🌊"}</button></div>`;
  card.querySelector("button").onclick=()=>{setPut({sea:!on});seaHome();};
  w.append(card);sec.append(w);ph.replaceWith(sec);}
/* استطلاع «تحديث أفق الجاي» (2.1): صوت واحد""")

# ---------- سجل التحديثات والإصدار ----------
rep(' {v:"2.1",date:"2026-12-09",title:"استطلاع التحديث الجاي",items:[',
 ' {v:"2.2",date:"2026-12-09",title:"أسبوع «بحر الأحزان»",items:[\n'
 '   "احتفال «بحر الأحزان» 🌊: أول توسعة للعبة «هولو نايت: سلكسونغ» موعدها 11 ديسمبر، فيلبس أفق ثوب البحر أسبوعًا كاملًا، من الخميس 11 ديسمبر حتى آخر يوم الخميس 17 ديسمبر بتوقيت السعودية، ثم يعود إلى شكله المعتاد.",\n'
 '   "وفي الرئيسية بطاقة الاحتفال، ومعها «سهيل»: رحّال يحمل فانوسًا على صخرة في البحر، شخصية بكسل من رسم أفق.",\n'
 '   "لا يعجبك؟ زر في البطاقة ومفتاح في الإعدادات يرجّعان شكل أفق المعتاد في أي وقت."]},\n'
 ' {v:"2.1",date:"2026-12-09",title:"استطلاع التحديث الجاي",items:[')
rep('الإصدار 2.1 · آخر تحديث 9 ديسمبر 2026','الإصدار 2.2 · آخر تحديث 9 ديسمبر 2026')

open(P,'w',encoding='utf-8').write(s)
print('ok')
