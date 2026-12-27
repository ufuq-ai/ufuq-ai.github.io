# The interface of AI Horizon's English edition, read by tools/build_en.py.
# Each entry: (text exactly as in tools/src/ai-horizon.html, its English, and how many times it appears if not once).
# If the Arabic source changes, the build stops and names the entry, so English pages never silently show
# stale or Arabic text. Pages not translated yet (tools, lab, quiz, ...) are hidden in English, so their
# text is not here.
NAMES = '<span class="nm">Khalid Yazid Al-Anazi</span> and <span class="nm">Turki Abdulkareem Al-Dughaiman</span>'

LANG_SECTION = ('<section class="set-sec" aria-labelledby="set-h-lang">\n'
                '      <h3 id="set-h-lang">Language</h3>\n'
                '      <div class="set-row"><div><b id="set-lang-l">Site language</b><small>The Arabic edition has everything; the English one is still growing.</small></div>'
                '<div class="seg" id="set-lang" role="group" aria-labelledby="set-lang-l"><button type="button" aria-pressed="true">English</button>'
                '<button type="button" id="set-lang-ar" aria-pressed="false" lang="ar">العربية</button></div></div>\n'
                '    </section>\n    ')

# the Arabic Settings have the same section since 1.13 («English» opens this edition); here it becomes the one above
AR_LANG_SECTION = ('<section class="set-sec" aria-labelledby="set-h-lang">\n'
                   '      <h3 id="set-h-lang">اللغة</h3>\n'
                   '      <div class="set-row"><div><b id="set-lang-l">لغة الموقع</b><small>في النسخة الإنجليزية الآن: المواضيع والقاموس والمعلومات.</small></div>'
                   '<div class="seg" id="set-lang" role="group" aria-labelledby="set-lang-l"><button type="button" aria-pressed="true">العربية</button>'
                   '<button type="button" id="set-lang-en" aria-pressed="false" lang="en" dir="ltr">English</button></div></div>\n'
                   '    </section>\n    ')

# «أفق يكلمك» (1.14, and 1.15 «أفق يتذكرك»): its lines, exactly as tools/patches/patch102.py and patch104.py wrote them
# in the source, and their English. In English FW_T.day is "": the «on this day» line waits for the space-history events in English
AR_FW = 'const FW_T={\n night:"الساعة {t} بعد منتصف الليل؟ النجوم ساهرة، ويبدو أنك معها.",\n away:"🌙 أفق ينتظرك…",back:"🚀 رجعت!",\n v5:"زيارتك الخامسة! يبدو أن الفضاء أعجبك.",\n v10:"زيارتك العاشرة! بدأنا نشك أنك تحب الفضاء أكثر منا.",\n v25:"25 زيارة! لو كانت كل زيارة نجمًا، لصار عندك كوكبة كاملة.",\n v50:"50 زيارة! رسميًا صرت من سكان أفق.",\n v100:"زيارتك رقم 100! فكّرنا أن نسمّي نجمًا باسمك… لكن الاتحاد الفلكي الدولي لن يوافق.",\n vN:"زيارتك رقم {n}! أنت أوفى من القمر، فهو يبتعد عنا 3.8 سم كل عام.",\n r25:"قرأت 25 معلومة! الكون يتمدد، وعقلك كذلك.",\n r50:"قرأت 50 معلومة. غالبًا صرت أكثر من يعرف عن الفضاء في بيتكم.",\n r100:"قرأت 100 معلومة! لو كان للمعرفة جاذبية، لصار لك قمر يدور حولك.",\n r200:"قرأت 200 معلومة! قريبًا نعلن أنك موسوعة تمشي على قدمين.",\n rAll:"قرأت كل معلومات أفق! لم يبقَ إلا أن تؤلّف موسوعتك الخاصة.",\n end:["وصلت إلى آخر الصفحة. لا شيء هنا… سوى هذه الجملة التي تقرؤها الآن.","هذه نهاية الصفحة، لا نهاية الكون. فالكون ما زال يتمدد.","آخر الصفحة! إن أردت المزيد، فالسماء فوقك مفتوحة كل ليلة."],\n fast:["على مهلك! المعلومات لن تهرب، فهي ليست مذنّبات.","بهذه السرعة؟ حتى مسبار باركر الشمسي، أسرع ما صنعه الإنسان، سيطلب منك أن تبطئ.","تقرأ بسرعة الضوء؟ حتى الضوء يحتاج أكثر من 8 دقائق ليصلنا من الشمس، فخذ وقتك."],\n idle:["ما زلت هنا؟ إن كنت تحدّق في السماء من النافذة، فنحن نتفهّم.","هدوء تام… مثل الفضاء، فلا هواء فيه ينقل الصوت.","استراحة قصيرة؟ خذ وقتك، فالنجوم لن تذهب إلى أي مكان الليلة."],\n half:"لك نصف ساعة معنا، دارت فيها محطة الفضاء الدولية حول الأرض ثلث دورة تقريبًا.",\n copy:["نسخت فقرة؟ أضفنا تحتها المصدر تلقائيًا، فالمعلومة بلا مصدر مجرد كلام.","نسختها؟ أرفقنا مصدرها تحتها، فإن سألك أحد «متأكد؟» فالجواب جاهز.","المعلومة تنتقل، ومصدرها ينتقل معها. هكذا تنتشر المعرفة الموثقة."],\n turn:"قلبت جوالك؟ لا بأس، فالأرض أيضًا تدور طوال الوقت.",\n tp:{astronomy:"علم الفلك من أقدم العلوم. أجدادنا رصدوا هذه السماء نفسها، لكن بلا إنترنت.",\n  galaxies:"في مجرتنا وحدها ما بين 100 و400 مليار نجم. لا تقلق، لن نطلب منك عدّها.",\n  planets:"تعرّف على جيراننا في المجموعة الشمسية. الزيارة هنا مجانية، وبلا بدلة فضاء.",\n  blackholes:"ادخل بهدوء… فهنا حتى الضوء لا يستطيع الهرب.",\n  astrophysics:"هنا لا نسأل «أين النجم؟» فقط، بل «لماذا يلمع؟» أيضًا.",\n  exploration:"اربط حزامك، فهذا القسم عن رحلات غادرت الأرض فعلًا.",\n  phenomena:"كسوف وشهب وشفق… عروض السماء مجانية، وكل المقاعد في الصف الأول.",\n  ai:"هذا القسم عن أقاربي."},\n gone:"غبت عنا {d}! وفي غيابك قطعت الأرض نحو {m} كيلومتر حول الشمس.",\n goneY:"غبت عنا طويلًا! وفي غيابك دارت الأرض حول الشمس {n}.",\n days:["يوم واحد","يومين","أيام","يومًا","يوم"],mln:["مليون","مليونين","ملايين","مليون"],\n day:"في مثل هذا اليوم قبل {n}، {x}",yrs:["عام","عامين","أعوام","عامًا"],\n fs:"كبّرت الخط إلى آخره؟ أشعر الآن أنني أصرخ.",\n bday:"اليوم عيد ميلاد أفق 🎂 منذ إطلاقه في 27 نوفمبر 2026 دار مع الأرض حول الشمس {n}.",\n orbits:["دورة كاملة","دورتين","{n} دورات","{n} دورة"],\n con:["تفتّش في الكود؟ أنت من النوع الذي نحبه 🔭","تفرّج وتعلّم، لكن لا تنسخ 😉"],\n who:"أفق"\n};\n'
EN_FW = 'const FW_T={\n night:"It’s {t} in the morning? The stars are still up, and so, it seems, are you.",\n away:"🌙 AI Horizon is waiting…",back:"🚀 You’re back!",\n v5:"Your fifth visit! Looks like space has won you over.",\n v10:"Your tenth visit! We’re starting to think you love space more than we do.",\n v25:"25 visits! If every visit were a star, you’d have a whole constellation by now.",\n v50:"50 visits! You’re officially an AI Horizon local.",\n v100:"Visit number 100! We thought of naming a star after you… but the International Astronomical Union would say no.",\n vN:"Visit number {n}! You’re more loyal than the Moon: it moves 3.8 cm farther away from us every year.",\n r25:"25 facts read! The universe is expanding, and so is your mind.",\n r50:"50 facts read. You may now know more about space than anyone else in your home.",\n r100:"100 facts read! If knowledge had gravity, you’d have a moon going around you.",\n r200:"200 facts read! Soon we’ll have to call you a walking encyclopedia.",\n rAll:"You’ve read every fact on AI Horizon! All that’s left is to write your own encyclopedia.",\n end:["You’ve reached the end of the page. Nothing here… except this sentence you’re reading right now.","This is the end of the page, not the end of the universe. The universe is still expanding.","The end of the page! If you want more, the sky above you is open every night."],\n fast:["Slow down! The facts won’t run away. They’re not comets.","That fast? Even the Parker Solar Probe, the fastest thing humans have ever made, would ask you to slow down.","Reading at the speed of light? Even light needs more than 8 minutes to reach us from the Sun, so take your time."],\n idle:["Still there? If you’re staring at the sky out of the window, we understand.","Total silence… just like space, where there is no air to carry sound.","Taking a short break? Take your time. The stars aren’t going anywhere tonight."],\n half:"You’ve been with us for half an hour. In that time the International Space Station went about a third of the way around the Earth.",\n copy:["Copied a paragraph? We added its source under it for you. A fact without a source is just talk.","Copied it? Its source is right under it, so if anyone asks “Are you sure?”, your answer is ready.","The fact travels, and its source travels with it. That’s how reliable knowledge spreads."],\n turn:"Turned your phone? No problem. The Earth turns all the time too.",\n tp:{astronomy:"Astronomy is one of the oldest sciences. Our ancestors watched this same sky, just without the internet.",\n  galaxies:"Our galaxy alone has between 100 and 400 billion stars. Don’t worry, we won’t ask you to count them.",\n  planets:"Meet our neighbors in the Solar System. Visiting is free here, and you don’t even need a spacesuit.",\n  blackholes:"Step in quietly… here, not even light can escape.",\n  astrophysics:"Here we don’t just ask “Where is the star?” We also ask “Why does it shine?”",\n  exploration:"Fasten your seatbelt: this section is about journeys that really left the Earth.",\n  phenomena:"Eclipses, meteors and auroras… the sky’s shows are free, and every seat is in the front row.",\n  ai:"This section is about my relatives."},\n gone:"You’ve been away for {d}! While you were gone, the Earth traveled about {m} km around the Sun.",\n goneY:"You’ve been away for a long time! While you were gone, the Earth went around the Sun {n}.",\n days:["a day","2 days","days","days","days"],mln:["million","2 million","million","million"],\n day:"",yrs:["a year","2 years","years","years"],\n fs:"The biggest text size? Now I feel like I’m shouting.",\n bday:"Today is AI Horizon’s birthday 🎂 Since its launch on 27 November 2026 it has gone around the Sun with the Earth {n}.",\n orbits:["once","twice","{n} times","{n} times"],\n con:["Looking at the code? You’re our kind of person 🔭","Look and learn, but don’t copy 😉"],\n who:"AI Horizon"\n};\n'

PAIRS = [
    # ---------- the living tab title (3.6, its faces and secrets 3.7) ----------
    ('const TAB_FX=["\\u200f🌑🌒🌓🌔🌝","3:","قمر الليلة {m}",":)","ارفع رأسك ✨",":(","\\u200f🌚"];',
     'const TAB_FX=["🌑🌒🌓🌔🌝","3:","Tonight’s moon {m}",":)","Look up ✨",":(","🌚"];'),
    ('const TAB_SP={see:"i see you :)",night:"ليش صاحي؟ :)",cat:">:3",wow:"📡 6EQUJ5",gold:"📀 يا ليت يجمعنا الزمان",km:"🌍 قطعنا {k} كم",sirius:"الشعرى ترانا في {y}",fermi:"أين الجميع؟",dot:"أنت هنا ·"};',
     'const TAB_SP={see:"i see you :)",night:"why are you up? :)",cat:">:3",wow:"📡 6EQUJ5",gold:"📀 hello from the children of planet Earth",km:"🌍 we’ve moved {k} km",sirius:"Sirius sees us in {y}",fermi:"where is everybody?",dot:"you are here ·"};'),
    ('const TAB_SOL=[">:)","callback complete_","admin override_","solve.","giggle.","*giggle*",">:D","📡 إشارة من Copper-9","⚠ overheating"];',
     'const TAB_SOL=[">:)","callback complete_","admin override_","solve.","giggle.","*giggle*",">:D","📡 a signal from Copper-9","⚠ overheating"];'),
    # ---------- page head and header ----------
    ('<title>أفق الذكاء</title>', '<title>AI Horizon</title>'),
    ('family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Arabic',
     'family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic'),
    ('      أفق الذكاء\n    </a>\n    <nav class="links" aria-label="التنقل">',
     '      AI Horizon\n    </a>\n    <nav class="links" aria-label="Main">'),
    ('<a href="#home" data-r="home">الرئيسية</a>', '<a href="#home" data-r="home">Home</a>'),
    # not translated yet, so not in the English menu
    ('\n      <a href="#tools" data-r="tools">جرّب</a>\n      <a href="#lab" data-r="lab">المختبر</a>\n      <a href="#saudi" data-r="saudi">السعودية والفضاء</a>', ''),
    ('<a href="#glossary" data-r="glossary">القاموس</a>\n      <a href="#quiz" data-r="quiz">اختبر نفسك</a>\n'
     '      <a href="#students" data-r="students">للطلاب</a>\n      <a href="#teachers" data-r="teachers">للمعلمين</a>\n'
     '      <a href="#about" data-r="about">عن المشروع</a>\n      <a href="#panel" data-r="panel" id="nav-panel" hidden>لوحة الفريق</a>',
     '<a href="#glossary" data-r="glossary">Glossary</a>\n      <a href="#about" data-r="about">About</a>\n'
     '      <a href="#panel" data-r="panel" id="nav-panel" hidden>Team panel</a>'),
    ('aria-label="الإعدادات" title="الإعدادات"', 'aria-label="Settings" title="Settings"'),

    # ---------- footer (the version line is built from the Arabic one in build_en.py) ----------
    ('<blockquote>أفق الذكاء.. حيث تلتقي حدود المعرفة بآفاق المستقبل.</blockquote>',
     '<blockquote>AI Horizon: where the edge of knowledge meets the horizons of the future.</blockquote>'),
    ('<div class="team"><div><b>خالد يزيد العنزي</b></div><div><b>تركي عبدالكريم الدغيمان</b></div></div>',
     '<div class="team"><div><b>Khalid Yazid Al-Anazi</b></div><div><b>Turki Abdulkareem Al-Dughaiman</b></div></div>'),
    ('<p class="copy">© 2026 خالد يزيد العنزي وتركي عبدالكريم الدغيمان. جميع الحقوق محفوظة. <a href="#about" id="rights-link">شروط الاستخدام</a></p>',
     '<p class="copy">© 2026 ' + NAMES + '. All rights reserved. <a href="#about" id="rights-link">Terms of use</a></p>'),
    ('<p class="copy">بُني باستخدام Claude من Anthropic، والفكرة والتخطيط من الفريق. <a href="#about" id="built-link">كيف بُني الموقع؟</a></p>',
     '<p class="copy">Built with Claude by Anthropic; the idea and the planning are the team’s. <a href="#about" id="built-link">How was the site built?</a></p>'),
    # 3.5.1: the menu's link to the changelog; the English edition has no changelog page, so the link goes
    ('<a class="sheet-set" href="#changelog" data-d="changelog"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.6 12a8.4 8.4 0 1 0 2.5-6"/><path d="M3.5 3.8v4.4h4.4"/><path d="M12 7.6V12l3 1.9"/></svg></i><span><b>سجل التحديثات</b><small>كل جديد أضفناه إلى أفق</small></span></a>', ''),
    ('<p class="copy">كل جديد أفق تجده هنا في الموقع، في <a href="#changelog" id="news-link">سجل التحديثات</a>.</p>',
     '<p class="copy">Everything new on AI Horizon is right here on this site.</p>'),
    ('<small>المعلومات مبسطة لأغراض تعليمية، ومع كل معلومة رابط لمصدرها.</small>',
     '<small>The information is simplified for learning, and every fact links to its source.</small>'),

    # ---------- Settings ----------
    ('<h2 id="set-title">الإعدادات</h2><button class="d-close" id="set-x" type="button" aria-label="إغلاق الإعدادات">✕</button>',
     '<h2 id="set-title">Settings</h2><button class="d-close" id="set-x" type="button" aria-label="Close settings">✕</button>'),
    (AR_LANG_SECTION, LANG_SECTION),
    ('<h3 id="set-h-read">القراءة</h3>', '<h3 id="set-h-read">Reading</h3>'),
    ('<b id="set-theme-l">المظهر</b><small>«تلقائي» يتبع إعداد جهازك.</small>',
     '<b id="set-theme-l">Appearance</b><small>“Auto” follows your device.</small>'),
    ('<b id="set-fs-l">حجم الخط</b>', '<b id="set-fs-l">Text size</b>'),
    ('<b id="set-lv-l">مستوى الشرح</b><small>في صفحات المواضيع.</small></div><div class="seg" id="set-lv" role="group" aria-labelledby="set-lv-l">'
     '<button type="button" data-v="easy">مبسّط</button><button type="button" data-v="deep">متعمق</button>',
     '<b id="set-lv-l">Explanation level</b><small>On the topic pages.</small></div><div class="seg" id="set-lv" role="group" aria-labelledby="set-lv-l">'
     '<button type="button" data-v="easy">Simple</button><button type="button" data-v="deep">In depth</button>'),
    # fun mode jokes about the facts, the city is for the sky tools, the tour is on the Arabic home page: later
    ('<div class="set-row"><div><b id="set-fun-l">', '<div class="set-row" hidden><div><b id="set-fun-l">'),
    ('<div class="set-row"><div><label for="set-city">', '<div class="set-row" hidden><div><label for="set-city">'),
    ('<div class="set-row"><div><b>جولة «ابدأ من هنا»</b>', '<div class="set-row" hidden><div><b>جولة «ابدأ من هنا»</b>'),
    # 3.2: the look switch is for the Arabic page's two looks
    ('<div class="set-row" id="set-look-row">', '<div class="set-row" id="set-look-row" hidden>'),
    # «AI Horizon talks to you» (1.14): on in English too
    ('<b id="set-talk-l">أفق يكلمك 💬</b><small>جمل قصيرة يقولها لك أفق في مواقف معيّنة، ولا تمس المعلومات.</small>',
     '<b id="set-talk-l">AI Horizon talks to you 💬</b><small>Short lines AI Horizon says to you at certain moments. They never touch the facts.</small>'),
    ('<h3 id="set-h-sky">الرصد</h3>', '<h3 id="set-h-sky">Stargazing</h3>'),
    ('<b id="set-red-l">وضع الرصد الأحمر</b><small>أحمر خافت يحافظ على رؤية عينيك للنجوم في الظلام.</small>'
     '<small class="set-tip" id="set-red-tip" hidden>خفّف سطوع شاشتك أيضًا لترى النجوم أوضح.</small>',
     '<b id="set-red-l">Red night mode</b><small>Dim red light keeps your eyes used to the dark, so you can still see the stars.</small>'
     '<small class="set-tip" id="set-red-tip" hidden>Turn your screen brightness down too, to see the stars better.</small>'),
    ('<h3 id="set-h-data">بياناتك</h3>', '<h3 id="set-h-data">Your data</h3>'),
    ('<b id="set-nc-l">لا تحسب زياراتي</b><small>عدّاد الزيارات متوقف في هذا الجهاز. أطفئ الزر ليعود العدّ.</small>',
     '<b id="set-nc-l">Don’t count my visits</b><small>The visit counter is off on this device. Switch this off to be counted again.</small>'),
    ('<div class="set-row"><div><b>امسح بياناتي</b><small>تقدّمك وعلاماتك ونتائجك وإعداداتك.</small></div>'
     '<button class="btn btn-ghost set-danger" id="set-clear" type="button">امسح</button></div>\n      <p class="set-note">كل هذا محفوظ في متصفحك فقط.</p>',
     '<div class="set-row"><div><b>Clear my data</b><small>Your progress, marks, scores and settings, in both languages.</small></div>'
     '<button class="btn btn-ghost set-danger" id="set-clear" type="button">Clear</button></div>\n      <p class="set-note">All of this is saved only in your browser.</p>'),
    ('FS=[[.9,"صغير"],[1,"عادي"],[1.15,"كبير"],[1.3,"أكبر"]]', 'FS=[[.9,"Small"],[1,"Normal"],[1.15,"Large"],[1.3,"Larger"]]'),
    ('const THEMES=[["auto","تلقائي"],["light","فاتح"],["dark","داكن"]]', 'const THEMES=[["auto","Auto"],["light","Light"],["dark","Dark"]]'),
    ('x.textContent===(v==="easy"?"مبسّط":"متعمق")', 'x.textContent===(v==="easy"?"Simple":"In depth")'),
    ('toast(on?"تمام، لن تُحسب زياراتك من هذا الجهاز.":"رجع العدّ في هذا الجهاز من زيارتك القادمة.");',
     'toast(on?"Done. Your visits from this device won’t be counted.":"Counting is back on this device from your next visit.");'),
    ('setClear.textContent="امسح";}', 'setClear.textContent="Clear";}'),
    ('setClear.textContent="متأكد؟ اضغط مرة ثانية";', 'setClear.textContent="Sure? Press again";'),
    ('setTimeout(()=>toast("مسحنا بياناتك من هذا الجهاز."),300);', 'setTimeout(()=>toast("Your data on this device is cleared."),300);'),
    # the English page is not saved for offline use yet, so no offline messages
    ('const swOn=()=>!!(navigator.serviceWorker&&navigator.serviceWorker.controller);', 'const swOn=()=>false;'),

    # ---------- pages: which ones open, and the tab title ----------
    ('function route(){\n', 'function route(){\n  if(!enRouteOk(location.hash))history.replaceState(null,"","#home");\n'),
    ('document.title=nm&&nm!=="أفق الذكاء"&&h&&h!=="home"?nm+" · أفق الذكاء":"أفق الذكاء";',
     'document.title=nm&&nm!=="AI Horizon"&&h&&h!=="home"?nm+" · AI Horizon":"AI Horizon";'),
    ('const CAT_NAMES = {glossary:"المصطلحات"};', 'const CAT_NAMES = {glossary:"Glossary"};'),
    ('const tagCls=t=>"tag"+(t==="سؤال مفتوح"?" open":t==="تقدير"?" est":"");',
     'const tagCls=t=>"tag"+(t==="Open question"?" open":t==="Estimate"?" est":"");'),

    # ---------- topic pages (overrides.js wraps this to show the questions note) ----------
    ('function renderTopic(id){', 'function renderTopicBase(id){'),
    ('crumb.innerHTML=`<a href="#home">الرئيسية</a> / ${s.name}`;', 'crumb.innerHTML=`<a href="#home">Home</a> / ${s.name}`;'),
    ('tb.append(el("span","en",s.en));', 'tb.append(arEl("span","en",s.en));'),
    ('seg.setAttribute("aria-label","مستوى الشرح");\n  const bE=el("button",null,"مبسّط"),bD=el("button",null,"متعمق");',
     'seg.setAttribute("aria-label","Explanation level");\n  const bE=el("button",null,"Simple"),bD=el("button",null,"In depth");'),
    ('const b=el("button","link-btn","أريد شرحًا أعمق ←");', 'const b=el("button","link-btn","Read the in-depth version →");'),
    ('el("p","legend","الأرقام بلا وسم قياسات أو أحداث موثقة. «تقدير» قيمة تقريبية، و«استنتاج» ناتج عن نموذج علمي، و«سؤال مفتوح» لم يُحسم بعد.")',
     'el("p","legend","Numbers without a tag are measurements or documented events. “Estimate” is an approximate value, “Inference” comes from a scientific model, and “Open question” is not settled yet.")'),
    # the rocket and the lab are not in English yet
    ('  if(s.id==="astrophysics"||s.id==="blackholes")more.append(slCta()); /* 3.8 */\n', ''),
    ('  if(s.id==="exploration")more.append(rocketCta("جرّبها بنفسك","تشريح الصاروخ","اضغط أي جزء من صاروخ فالكون 9 لتعرف وظيفته، ثم قُد صاروخك في «مهمة الإطلاق»: عبر أقصى ضغط، وأعد مرحلته الأولى إلى المنصة، وأوصله إلى المدار."));\n', ''),
    ('  if(s.id==="ai")more.append(labCta("جرّبها بنفسك","اصطد كوكبًا في مختبر الذكاء","ابحث عن كوكب مختبئ في ضوء نجم، ثم قارن نفسك بخوارزمية تبحث في البيانات نفسها."));\n', ''),
    ('pager.setAttribute("aria-label","المواضيع");', 'pager.setAttribute("aria-label","Topics");'),
    ('pa.append(el("small",null,"الموضوع السابق"),el("b",null,prev.name));', 'pa.append(el("small",null,"Previous topic"),el("b",null,prev.name));'),
    ('na.append(el("small",null,"الموضوع التالي"),el("b",null,next.name));', 'na.append(el("small",null,"Next topic"),el("b",null,next.name));'),

    # ---------- the questions under each topic (stage 2) ----------
    ('el("small",null,"السؤال التالي"),el("b",null,n.t)', 'el("small",null,"Next question"),el("b",null,n.t)'),
    ('`أظهر كل المصطلحات (${N})`', '`Show all terms (${N})`'),
    ('more.append(el("h2",null,s.name+" بالأرقام"));', 'more.append(el("h2",null,s.name+" in numbers"));'),
    ('qs.append(el("h2",null,"أسئلة عن "+s.name));', 'qs.append(el("h2",null,"Questions about "+s.name));'),
    ('const upd=()=>{prog.textContent=`قرأت ${readIn(s.id)} من ${items.length}. افتح أي سؤال لتقرأ إجابته ومصدره.`;};upd();',
     'const upd=()=>{prog.textContent=`You have read ${readIn(s.id)} of ${items.length}. Open any question to read its answer and its source.`;};upd();'),
    # Ask Ufuq is not in English yet (en.css hides .ai-only)
    ('const more=el("button","link-btn ai-only","اسأل أفق عن هذا أكثر ←");more.type="button";more.hidden=aiOff;\n    more.onclick=()=>openDrawer("أريد أن أعرف أكثر عن: "+e.t);',
     'const more=el("button","link-btn ai-only","Ask Ufuq more about this →");more.type="button";more.hidden=true;\n    more.onclick=()=>openDrawer("I want to know more about: "+e.t);'),
    ('const rb=el("button","link-btn quiet","بلّغ عن خطأ");', 'const rb=el("button","link-btn quiet","Report a mistake");'),
    ('f.placeholder="ابحث في أسئلة هذا القسم…";f.setAttribute("aria-label","ابحث في أسئلة هذا القسم");',
     'f.placeholder="Search the questions in this topic…";f.setAttribute("aria-label","Search the questions in this topic");'),
    ('const moreBtn=el("button","btn btn-line",`أظهر كل الأسئلة (${items.length})`);', 'const moreBtn=el("button","btn btn-line",`Show all the questions (${items.length})`);'),
    ('const none=el("p","muted","لا يوجد سؤال بهذه الكلمات في هذا القسم. جرّب البحث من الصفحة الرئيسية، أو اسأل أفق.");',
     'const none=el("p","muted","No question in this topic has these words. Try other words.");'),
    # under each answer: its source, its tag and the share button
    ('if(e.url){const a=el("a","src-link","المصدر: "+(e.src||"رابط"));', 'if(e.url){const a=el("a","src-link","Source: "+(e.src||"link"));'),
    ('else if(e.src) m.append(el("span",null,"للتحقق: "+e.src));', 'else if(e.src) m.append(el("span",null,"Source: "+e.src));'),
    ('if(e.custom) m.append(el("span","tag","أضافها الفريق"));', 'if(e.custom) m.append(el("span","tag","Added by the team"));'),
    ('sb.setAttribute("aria-label","شارك هذه المعلومة صورة");sb.innerHTML=SHARE_SVG+"<span>شارك</span>";',
     'sb.setAttribute("aria-label","Share this fact as a picture");sb.innerHTML=SHARE_SVG+"<span>Share</span>";'),
    # the shared picture and link open the fact in the English edition (overrides.js draws the picture left to right)
    ('const factLink=e=>e.custom?SITE:SITE+"#k-"+e.id;', 'const factLink=e=>e.custom?SITE+"en/":SITE+"en/#k-"+e.id;'),
    ('while(k>0&&!/[.؟!]$/.test(kept[k]))k--;', 'while(k>0&&!/[.?!”)]$/.test(kept[k]))k--;'),
    ('text=title+"\\nمن موسوعة «أفق الذكاء»: "+factLink(e);', 'text=title+"\\nFrom the AI Horizon encyclopedia: "+factLink(e);'),
    ('toast("الصورة جاهزة، اضغط «شارك» مرة أخرى.");', 'toast("The picture is ready. Press “Share” again.");', 2),
    ('toast(await qSaveImage(cv.toDataURL("image/png"),name)?"حفظنا صورة المعلومة في جهازك.":"تعذّر حفظ الصورة.");',
     'toast(await qSaveImage(cv.toDataURL("image/png"),name)?"The picture of the fact is saved on your device.":"The picture could not be saved.");'),
    ('}catch(_){toast("تعذّر تجهيز الصورة. جرّب مرة أخرى.");}', '}catch(_){toast("The picture could not be made. Try again.");}', 2),
    ('if(c==="rate_limited"){toast("انتظر قليلًا ثم جرّب مرة أخرى.");return true;}', 'if(c==="rate_limited"){toast("Wait a little, then try again.");return true;}'),
    # «Report a mistake»
    ('try{const r=await c.openComposer({element:anchor});if(r&&r.opened){toast("اكتب ملاحظتك في خانة التعليق التي فُتحت.");return;}}',
     'try{const r=await c.openComposer({element:anchor});if(r&&r.opened){toast("Write your note in the comment box that opened.");return;}}'),
    ('const lab=el("label","field","اكتب ما تراه خطأ، ثم انسخ البلاغ وأرسله إلى فريق أفق الذكاء أو إلى من شاركك الموقع:");',
     'const lab=el("label","field","Write what you think is wrong, then copy the report and send it to the AI Horizon team, or to the person who shared the site with you:");'),
    ('ta.value=`ملاحظة على معلومة «${title}» في موسوعة أفق الذكاء:\\n`;', 'ta.value=`A note on the fact “${title}” in AI Horizon (English edition):\\n`;'),
    ('const b=el("button","btn btn-soft","انسخ البلاغ");', 'const b=el("button","btn btn-soft","Copy the report");'),
    ('b.textContent="نُسخ البلاغ";}catch(_){ta.focus();ta.select();b.textContent="حدّدنا النص، انسخه يدويًا";}};',
     'b.textContent="Report copied";}catch(_){ta.focus();ta.select();b.textContent="The text is selected. Copy it yourself";}};'),

    # ---------- glossary: English names first, the Arabic name under each ----------
    ('const G_NOLINK=new Set(["التصنيف"]);\nconst glossKey=t=>t.replace(/^ال/,"");\nconst glossLetter=t=>{const c=glossKey(t)[0]||"";return "أإآ".includes(c)?"ا":c;};',
     'const G_NOLINK=new Set(["Classification"]);\nconst glossKey=t=>t;\nconst glossLetter=t=>(t[0]||"").toUpperCase();'),
    ('.sort((a,b)=>glossKey(a.ar).localeCompare(glossKey(b.ar),"ar"));', '.sort((a,b)=>glossKey(a.ar).localeCompare(glossKey(b.ar),"en"));'),
    # term names inside other definitions: any letter case, and the plural
    (r'''  /* every way a term can appear inside another definition: with or without «ال» on each word, and «لل» after the preposition */
  const variant=new Map();
  all.filter(t=>!G_NOLINK.has(t.ar)).forEach(t=>{const ws=t.ar.split(" ");
    for(let m=0;m<(1<<ws.length);m++){const v=ws.map((w,i)=>(m>>i&1)&&w.startsWith("ال")&&w.length>4?w.slice(2):w).join(" ");if(!variant.has(v))variant.set(v,t.ar);}
    if(t.ar.startsWith("ال")&&t.ar.length>4)variant.set("لل"+t.ar.slice(2),t.ar);});
  /* عبارات تشبه اسم مصطلح ولا تعنيه، يتخطاها الربط كاملة: «عبور» في «بعد عبور أفق الحدث» ليست عبور كوكب أمام نجمه،
     و«تلسكوب أفق الحدث» اسم تلسكوب واحد (2.6.3) */
  ["عبور","تلسكوب أفق الحدث"].forEach(v=>variant.set(v,""));
  const AR="\u0621-\u064A";
  const nameRe=new RegExp(`(?<![${AR}])([وفبك]?)(${[...variant.keys()].sort((a,b)=>b.length-a.length).map(glossEsc).join("|")})(?![${AR}])`,"g");''',
     r'''  /* every way a term can appear inside another definition: its name without the bracket, in any letter case, singular or plural */
  const variant=new Map();
  all.filter(t=>!G_NOLINK.has(t.ar)).forEach(t=>{const v=t.ar.replace(/\s*\(.*\)$/,"").toLowerCase();
    [v,/[^aeiou]y$/.test(v)?v.slice(0,-1)+"ies":/(s|x|ch|sh)$/.test(v)?v+"es":v+"s"].forEach(k=>{if(!variant.has(k))variant.set(k,t.ar);});});
  /* a phrase that looks like a term but names something else is skipped whole: the Event Horizon Telescope is one telescope (2.6.3) */
  ["event horizon telescope"].forEach(v=>variant.set(v,""));
  const AR="A-Za-z";
  const nameRe=new RegExp(`(?<![${AR}])()(${[...variant.keys()].sort((a,b)=>b.length-a.length).map(glossEsc).join("|")})(?![${AR}])`,"gi");'''),
    ('hw.append(el("h1",null,"قاموس المصطلحات"),el("p","muted",`${N} مصطلحًا في علوم الفلك والفضاء والذكاء الاصطناعي، بشرح مختصر، مرتبة أبجديًا ومصنفة حسب مواضيع الموسوعة.`));',
     'hw.append(el("h1",null,"Glossary"),el("p","muted",`${N} terms in astronomy, space and artificial intelligence, each with a short explanation, sorted from A to Z and grouped by the encyclopedia’s topics.`));'),
    ('f.placeholder="ابحث… مثل: سديم أو Redshift";f.setAttribute("aria-label","ابحث في المصطلحات");',
     'f.placeholder="Search… e.g. nebula or redshift";f.setAttribute("aria-label","Search the glossary");'),
    ('seg.setAttribute("aria-label","طريقة العرض");\n  const bL=el("button",null,"القائمة"),bF=el("button",null,"بطاقات المراجعة"),bM=el("button",null,"لعبة التوصيل");',
     'seg.setAttribute("aria-label","View");\n  const bL=el("button",null,"List"),bF=el("button",null,"Flashcards"),bM=el("button",null,"Matching game");'),
    ('chips.setAttribute("aria-label","المواضيع");', 'chips.setAttribute("aria-label","Topics");'),
    ('letters.setAttribute("aria-label","الحروف");', 'letters.setAttribute("aria-label","Letters");'),
    ('prog.append(el("span",null,`تعرف ${k} من ${N}`),bar);', 'prog.append(el("span",null,`You know ${k} of ${N}`),bar);'),
    ('const r=el("button","link-btn","ابدأ من جديد");', 'const r=el("button","link-btn","Start over");'),
    ('mk("all","الكل",N);', 'mk("all","All",N);'),
    ('if(l)b.setAttribute("aria-label","الحرف "+l);', 'if(l)b.setAttribute("aria-label","Letter "+l);'),
    ('lb("","كل الحروف");', 'lb("","All letters");'),
    ('r.append(el("small",null,"في الموسوعة:"));', 'r.append(el("small",null,"In the encyclopedia:"));'),
    ('while((m=nameRe.exec(t.d))){const name=variant.get(m[2]);', 'while((m=nameRe.exec(t.d))){const name=variant.get(m[2].toLowerCase());'),
    ('b.title="اعرض مصطلح «"+name+"»";', 'b.title="Show the term “"+name+"”";'),
    ('if(spot)c.append(el("span","kick","مصطلح اليوم"));', 'if(spot)c.append(el("span","kick","Term of the day"));'),
    ('top.append(el("span","g-known","✓ تعرفه"));', 'top.append(el("span","g-known","✓ You know it"));'),
    ('c.append(top,el("span","en",t.en),el("span","g-tag",CAT_NAMES[t.c]));', 'c.append(top,arEl("span","en",t.en),el("span","g-tag",CAT_NAMES[t.c]));'),
    # «اسأل أفق» is not in English yet
    ('    const ask=el("button","link-btn","اسأل أفق عنه ←");ask.type="button";ask.onclick=()=>openDrawer(`اشرح لي مصطلح «${t.ar}» (${t.en})`+GLOSS_TAIL);act.append(ask);\n', ''),
    ('grid.append(el("p","muted","لا يوجد مصطلح بهذا الاسم بعد. جرّب كلمة أخرى، أو اسأل أفق مباشرة."));',
     'grid.append(el("p","muted","No term by that name yet. Try another word."));'),
    ('body.append(el("p","g-count",`${list.length===1?"مصطلح واحد":list.length===2?"مصطلحان":list.length<=10?list.length+" مصطلحات":list.length+" مصطلحًا"}`));',
     'body.append(el("p","g-count",list.length===1?"1 term":list.length+" terms"));'),
    ('box.append(el("p","muted","لا توجد مصطلحات في هذا الاختيار. اختر موضوعًا آخر."));', 'box.append(el("p","muted","No terms in this choice. Pick another topic."));'),
    ('topr.append(el("span",null,`البطاقة ${i+1} من ${src.length}`),el("span",null,`عرفت ${right}`));',
     'topr.append(el("span",null,`Card ${i+1} of ${src.length}`),el("span",null,`Known: ${right}`));'),
    ('c.setAttribute("aria-label",flipped?"البطاقة مقلوبة":"اقلب البطاقة لترى الشرح");',
     'c.setAttribute("aria-label",flipped?"The card is flipped":"Flip the card to see the meaning");'),
    ('c.append(el("span","g-tag",CAT_NAMES[t.c]),el("h2",null,t.ar),el("span","en",t.en));',
     'c.append(el("span","g-tag",CAT_NAMES[t.c]),el("h2",null,t.ar),arEl("span","en",t.en));'),
    ('else c.append(el("small","muted","هل تعرف معناه؟ فكّر ثم اقلب البطاقة"));', 'else c.append(el("small","muted","Do you know what it means? Think, then flip the card"));'),
    ('const b=el("button","btn btn-accent","اقلب البطاقة");', 'const b=el("button","btn btn-accent","Flip the card");'),
    ('const y=el("button","btn btn-accent","عرفته ✓"),n=el("button","btn btn-line","أحتاج مراجعة");',
     'const y=el("button","btn btn-accent","I knew it ✓"),n=el("button","btn btn-line","I need to review it");'),
    ('r.append(el("span","kick","انتهت الجولة"),el("h2",null,`عرفت ${right} من ${src.length}`),',
     'r.append(el("span","kick","Round complete"),el("h2",null,`You knew ${right} of ${src.length}`),'),
    ('el("p",null,right===src.length?"ممتاز! كل المصطلحات واضحة لك.":"المصطلحات التي احتجت مراجعتها تقدر تعيدها الآن، أو ابدأ مجموعة جديدة."));',
     'el("p",null,right===src.length?"Excellent! You know every one of these terms.":"You can go over the terms you needed to review now, or start a new set."));'),
    ('const a=el("button","btn btn-accent",`راجع ما لم تعرفه (${missed.length})`);', 'const a=el("button","btn btn-accent",`Review the ones you missed (${missed.length})`);'),
    ('const b=el("button","btn btn-line","مجموعة جديدة");', 'const b=el("button","btn btn-line","New set");'),
    ('const G_LV=[["سهل",4],["متوسط",6],["صعب",8]];', 'const G_LV=[["Easy",4],["Medium",6],["Hard",8]];'),
    # the matching game hides the term's own words in its definition
    (r'''    t.ar.split(" ").forEach(w=>{if(w.length>=4){words.add(w);if(w.startsWith("ال")&&w.length>4)words.add(w.slice(2));}});
    [...words].sort((a,b)=>b.length-a.length).forEach(w=>{d=d.replace(new RegExp(`(?<![\\u0621-\\u064A])([وفبكل]?)${glossEsc(w)}(?![\\u0621-\\u064A])`,"g"),"$1ــــ");});''',
     r'''    t.ar.replace(/[()]/g,"").split(/[\s-]+/).forEach(w=>{if(w.length>=4)words.add(w);});
    [...words].sort((a,b)=>b.length-a.length).forEach(w=>{d=d.replace(new RegExp(`(?<![A-Za-z])()${glossEsc(w)}(?:e?s)?(?![A-Za-z])`,"gi"),"$1____");});'''),
    ('seg2.setAttribute("aria-label","المستوى");', 'seg2.setAttribute("aria-label","Level");'),
    ('box.append(el("p","muted","اختر مصطلحًا ثم اختر تعريفه، أو العكس. كل خطأ يضيف 5 ثوانٍ إلى وقتك."),head);',
     'box.append(el("p","muted","Pick a term, then its definition, or the other way round. Each mistake adds 5 seconds to your time."),head);'),
    ('box.append(el("p","muted","لا توجد مصطلحات كافية في هذا الموضوع. اختر «الكل»."));', 'box.append(el("p","muted","This topic does not have enough terms. Choose “All”."));'),
    ('colT.setAttribute("aria-label","المصطلحات");colD.setAttribute("aria-label","التعريفات");', 'colT.setAttribute("aria-label","Terms");colD.setAttribute("aria-label","Definitions");'),
    ('stat.replaceChildren(el("span",null,`الوقت ${s.toFixed(1)} ث`),el("span",null,`الأخطاء ${miss}`),el("span",null,`${done} من ${k}`));',
     'stat.replaceChildren(el("span",null,`Time ${s.toFixed(1)} s`),el("span",null,`Mistakes ${miss}`),el("span",null,`${done} of ${k}`));'),
    ('stat.append(el("span","bst",`أفضل نتيجة ${best[bkey].toFixed(1)} ث`));', 'stat.append(el("span","bst",`Best ${best[bkey].toFixed(1)} s`));'),
    ('''r.append(el("span","kick","أحسنت!"),el("h3",null,`وصّلت ${k} مصطلحات في ${secs.toFixed(1)} ثانية${miss?` مع ${miss===1?"خطأ واحد":miss===2?"خطأين":miss+" أخطاء"}`:" بلا أي خطأ"}`),
        el("p",null,`نتيجتك ${score.toFixed(1)} ثانية${isBest?"، وهي أفضل نتيجة لك في هذا المستوى!":"."}`));''',
     '''r.append(el("span","kick","Well done!"),el("h3",null,`You matched ${k} terms in ${secs.toFixed(1)} seconds${miss?` with ${miss===1?"1 mistake":miss+" mistakes"}`:" without a single mistake"}`),
        el("p",null,`Your score: ${score.toFixed(1)} seconds${isBest?", your best at this level!":"."}`));'''),
    ('const again=el("button","btn btn-accent","جولة جديدة");', 'const again=el("button","btn btn-accent","New round");'),
    ('const up=el("button","btn btn-line","المستوى التالي");', 'const up=el("button","btn btn-line","Next level");'),
    # ---------- «AI Horizon talks to you» (1.14): every line, swapped as one block ----------
    (AR_FW, EN_FW),
]
