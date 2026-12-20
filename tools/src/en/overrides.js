/* AI Horizon, English edition (December 2026). Stage 1: the topics, the glossary and the about page.
   Stage 2: the facts under each topic, with their sources, the share picture and «Report a mistake».
   tools/build_en.py adds this at the end of the site's code. A function declared here replaces the Arabic
   one of the same name (renderHome, renderAbout, renderTopic, factCard, the easter eggs). */
const EN_AR_FACTS=__AR_FACTS__,EN_AR_Q=__AR_Q__;
/* the pages that exist in English; any other address opens the home page. #k-K12 opens a fact that is in English */
function enRouteOk(h){const k=/^#k-([KG]\d+)$/.exec(h||"");if(k)return !!KB_BY_ID[k[1]];return /^(#(home|about|glossary|topic-[a-z]+|no-count|count-me))?$/.test(h||"");}
/* the same page in the Arabic edition (the addresses after # are the same in both) */
function enArabic(h){return "../"+(h&&h!=="#home"?h:"");}
function arEl(tag,cls,text){const e=el(tag,cls,text);e.lang="ar";e.dir="rtl";return e;}
/* the hidden surprises speak Arabic, so they wait for a later stage */
function eggTap(){return false;}
function eggShow(){}
function eggFx(){}
function eggSilk(){}
function eggDoor(){}
/* the deeper secrets (2.7) are Arabic too: no secret answers, no sky nights, no binary stars */
function secretAsk(){return false;}
function skyStart(){}
function binOn(){return false;}
function plutoEgg(){}
function secBin(){}
/* 2.8: the Wow! signal secret is Arabic too: the antenna does nothing, and #wow is not an English page */
function wowAntenna(){}
function wowFind(){}
function wowAsk(){}
/* Settings → Language → العربية */
{const b=document.getElementById("set-lang-ar");if(b)b.onclick=()=>{location.href=enArabic(location.hash);};}

/* topic pages: a question shows in English once its translation matches the Arabic (tools/build_en.py checks);
   the questions that are not in English yet are counted here, with a link to the Arabic page */
function renderTopic(id){
  const kept=renderTopicBase(id),qs=view.querySelector(".qs"),s=SECTIONS.find(x=>x.id===id);
  const have=KQ.filter(e=>e.c===id&&!e.custom).length,rest=(EN_AR_Q[id]||0)-have;
  if(qs&&s&&rest>0){
    const box=el("div","en-later"),a=el("a","btn btn-line",have?"Read them in Arabic":"Read the questions in Arabic");a.href=enArabic("#topic-"+id);
    box.append(el("p",null,have?`${rest===1?"One more question is":rest+" more questions are"} still only in the Arabic edition, while we translate ${rest===1?"it":"them"}.`
      :`This topic has ${rest} questions with short answers, each linked to its source. We are translating them into English. Until then, you can read them in the Arabic edition.`),a);
    if(have)qs.append(box);else qs.replaceChildren(el("h2",null,"Questions about "+s.name),box);
  }
  return kept;
}

/* the jokes of «joke mode» and the charts inside the answers are still Arabic, so they wait for a later stage
   (joke mode is saved in the browser and shared with the Arabic page, so it may be on here too) */
function funFor(){return null;}
function chartFor(){return null;}
/* 3.8: «حياة نجم» (#starlife) is Arabic only for now, so no link to it under the facts */
function slFor(){return null;}
/* 3.13: «قاعة التجارب» (#exp) is Arabic only for now, so no link to it under the facts */
function xpFor(){return null;}

/* the share picture (1080×1350), the Arabic design drawn left to right */
async function factCard(e){
  const W=1080,H=1350,c=document.createElement("canvas");c.width=W;c.height=H;const x=c.getContext("2d");
  try{await Promise.race([Promise.all([document.fonts.load('700 64px Cairo'),document.fonts.load('400 42px "IBM Plex Sans"'),document.fonts.load('600 32px "IBM Plex Sans"')]),new Promise(r=>setTimeout(r,800))]);}catch(_){}
  const D='Cairo,"IBM Plex Sans","Segoe UI",sans-serif',B='"IBM Plex Sans","Segoe UI",system-ui,sans-serif',M=84,R=W-M,TW=W-2*M;
  const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,"#0b0822");g.addColorStop(.55,"#1d1150");g.addColorStop(1,"#3a1a6e");x.fillStyle=g;x.fillRect(0,0,W,H);
  const glow=x.createRadialGradient(W*.1,0,0,W*.1,0,760);glow.addColorStop(0,"rgba(140,80,255,.42)");glow.addColorStop(1,"rgba(140,80,255,0)");x.fillStyle=glow;x.fillRect(0,0,W,H);
  let a=(parseInt(String(e.id).replace(/\D/g,""),10)||7)*977+3;const rnd=()=>(a=(a*16807)%2147483647)/2147483647;
  for(let i=0;i<150;i++){x.globalAlpha=rnd()*.55+.15;x.fillStyle="#fff";x.beginPath();x.arc(rnd()*W,rnd()*H,rnd()*1.7+.4,0,7);x.fill();}x.globalAlpha=1;
  x.direction="ltr";x.textAlign="left";x.textBaseline="alphabetic";
  const lg=await cardLogoImg();if(lg)x.drawImage(lg,M,74,92,92);
  x.fillStyle="#fff";x.font=`700 46px ${D}`;x.fillText("AI Horizon",M+(lg?114:0),134);
  const cat=CAT_NAMES[e.c]||"";
  if(cat){x.font=`600 30px ${B}`;const cw=x.measureText(cat).width+48;x.fillStyle="rgba(196,171,255,.18)";x.beginPath();if(x.roundRect)x.roundRect(R-cw,94,cw,56,28);else x.rect(R-cw,94,cw,56);x.fill();x.fillStyle="#c4abff";x.textAlign="center";x.fillText(cat,R-cw/2,132);x.textAlign="left";}
  x.fillStyle="#ffd796";x.font=`700 62px ${D}`;let y=300;
  wrapLines(x,e.t,TW,4).lines.forEach(l=>{x.fillText(l,M,y);y+=92;});
  y+=4;x.strokeStyle="rgba(255,215,150,.5)";x.lineWidth=4;x.beginPath();x.moveTo(M,y);x.lineTo(M+150,y);x.stroke();y+=78;
  x.fillStyle="#ece8ff";x.font=`400 41px ${B}`;
  const ans=wrapLines(x,e.a,TW,Math.max(3,Math.floor((H-262-y)/66)+1));ans.lines.forEach(l=>{x.fillText(l,M,y);y+=66;});
  x.strokeStyle="rgba(196,171,255,.28)";x.lineWidth=2;x.beginPath();x.moveTo(M,H-176);x.lineTo(R,H-176);x.stroke();
  const from=e.src?"Source: "+cleanTxt(e.src):"From the AI Horizon encyclopedia";let fs=32;x.font=`500 ${fs}px ${B}`;
  while(fs>24&&x.measureText(from).width>TW){fs-=2;x.font=`500 ${fs}px ${B}`;}
  x.fillStyle="#d8d0ff";x.fillText(from,M,H-112,TW);
  x.fillStyle="#a99fd6";x.font=`400 28px ${B}`;x.fillText(ans.cut?"Read the rest on the site":"An encyclopedia of astronomy and space",M,H-64);
  x.textAlign="right";x.fillStyle="#c4abff";x.font=`600 32px ${B}`;x.fillText("ufuq-ai.github.io/en",R,H-64);
  return c;
}

function renderHome(){
  setNav("home");
  view.innerHTML=`
  <section class="hero">
    <canvas aria-hidden="true"></canvas>
    <div class="wrap">
      <span class="hero-badge">A student project</span>
      <h1>AI Horizon</h1>
      <p class="lede">An encyclopedia of astronomy and space that uses artificial intelligence. It began in Arabic, and this is its English edition.</p>
      <div class="hero-stats" id="hero-stats"></div>
      <p class="en-pv"><b>Preview.</b> The topics, the glossary and ${KN>=EN_AR_FACTS?"all "+KN:KN+" of the "+EN_AR_FACTS} sourced facts are in English now. The AI Lab, the quiz and the assistant come next. For now, they are in the <a href="../">Arabic edition</a>.</p>
    </div>
  </section>
  <section class="sec"><div class="wrap">
    <h2>Where to start?</h2>
    <p class="sec-sub">Eight topics, each explained at two levels: simple and in depth.</p>
    <div class="topics" id="topics"></div>
  </div></section>
  <section class="sec" style="padding-top:0"><div class="wrap trio">
    <div class="card" id="en-term"></div>
    <a class="card" href="#glossary"><span class="kick">Glossary</span><h3>${TERMS.length} terms in plain English</h3><p class="muted">From black holes to machine learning, each with a short explanation. Learn them with flashcards, or race the clock in the matching game.</p><span class="link-btn">Open the glossary →</span></a>
    <a class="card" href="#about"><span class="kick">About the project</span><h3>Made by students, built with AI</h3><p class="muted">The team planned AI Horizon and built it with Claude, an AI model by Anthropic. See who did what, and what we are aiming for.</p><span class="link-btn">About the project →</span></a>
  </div></section>`;
  stopStars=stars(view.querySelector(".hero canvas"));
  const hs=$("#hero-stats");
  [[KN,"sourced facts"],[SECTIONS.length,"topics, at two levels each"],[TERMS.length,"glossary terms"],[3,"ways to learn the terms"]].forEach(([n,l])=>{const d=el("div");d.append(el("b",null,String(n)),el("span",null,l));hs.append(d);});
  const grid=$("#topics");
  SECTIONS.forEach(s=>{
    const a=el("a","topic");a.href="#topic-"+s.id;a.style.setProperty("--h",HUE[s.id]);
    const ic=el("span","ic");ic.innerHTML=icon(s.id);
    const box=el("div");box.append(el("h3",null,s.name),el("p",null,BLURB[s.id]));
    const n=KQ.filter(e=>e.c===s.id).length,r=readIn(s.id);
    if(n){const c=el("span","cnt");c.innerHTML=r?`Read <b>${r}</b> of ${n}`:n===1?"1 question":n+" questions";box.append(c);}
    a.append(ic,box);grid.append(a);
  });
  let ti=Math.floor((Date.now()+SK_OFF)/864e5)%TERMS.length;
  function term(){
    const [name,ar,def]=TERMS[ti],c=$("#en-term");c.replaceChildren();
    c.append(el("span","kick","Term of the day"),el("h3",null,name),arEl("span","en",ar),el("p",null,def));
    const row=el("div","row"),go=el("a","btn btn-soft","Open in the glossary");go.href="#k-G"+(ti+1);
    const more=el("button","btn btn-line","Another term");more.type="button";
    more.onclick=()=>{let n;do{n=Math.floor(Math.random()*TERMS.length);}while(n===ti);ti=n;term();};
    row.append(go,more);c.append(row);
  }
  term();
}

function renderAbout(){
  setNav("about");
  view.innerHTML=`
  <section class="page-head"><div class="wrap"><h1>About the project</h1><p class="muted">A project that brings artificial intelligence and the science of astronomy and space together.</p></div></section>
  <section class="wrap about">
    <div class="prose">
      <p>Technology is changing fast, and artificial intelligence has become one of the most important tools for advancing science and knowledge. Astronomy and space science are among the fields that benefit from it the most.</p>
      <p><b>AI Horizon</b> is a knowledge and technology project that aims to build an online Arabic encyclopedia of astronomy, space and astrophysics. It uses artificial intelligence to organize information and simplify scientific ideas, so that knowledge becomes easier and clearer for students, researchers and anyone who is curious.</p>
      <h2>Our goals</h2>
      <ul class="goals">
        <li>Spread knowledge of science and astronomy in Arabic.</li><li>Make reliable scientific information easier to reach.</li><li>Use artificial intelligence in learning and research.</li><li>Encourage students to explore and invent.</li><li>Make complex scientific ideas simple.</li><li>Create specialized Arabic content about space science.</li><li>Grow interest in science and modern technology.</li>
      </ul>
      <h2>Who is it for?</h2>
      <div class="chips"><span>Students</span><span>Astronomy and space fans</span><span>Anyone interested in technology and AI</span><span>Researchers</span><span>Everyone who wants to discover the secrets of the universe</span></div>
    </div>
    <div class="prose">
      <h2 style="margin-top:0">Our plan</h2>
      <ol class="plan">
        <li><b>Planning</b><span>Setting the encyclopedia’s goals, its sections and the kind of content.</span></li>
        <li><b>Gathering information</b><span>Finding reliable scientific sources, then collecting and organizing the information.</span></li>
        <li><b>Building the content</b><span>Writing the articles and explanations, and sorting them by field.</span></li>
        <li><b>Technical development</b><span>Building an easy-to-use platform, with artificial intelligence tools inside it.</span></li>
        <li><b>Review and updates</b><span>Reviewing the content all the time, correcting information and adding new discoveries.</span></li>
      </ol>
      <div class="card">
        <span class="kick">Our vision</span>
        <p>For AI Horizon to become a complete Arabic science encyclopedia, with interactive AI tools that help every visitor explore the universe deeply and with joy.</p>
        <p class="muted">We believe that knowledge is where every discovery begins: we turn curiosity into knowledge, and ideas into achievements.</p>
      </div>
      <div class="card" id="built">
        <span class="kick">How was this site built?</span>
        <p>This site was built with <b>Claude</b>, the AI model by Anthropic. Because we believe in being open, here is who did what.</p>
        <div class="built-grid">
          <div><b>What the team did</b><ul>
            <li>The project’s idea, name and goals, and the first text that everything started from.</li>
            <li>Choosing the sections and features, and asking for every addition to the site, such as the AI Lab and the rocket breakdown.</li>
            <li>Decisions about the look and the content: the fonts and colors, and what to add or remove.</li>
            <li>Creating the site’s repository on GitHub and publishing it online.</li>
          </ul></div>
          <div><b>What Claude did</b><ul>
            <li>The programming and the design.</li>
            <li>Gathering the information from its sources and writing it in Arabic, with a link to the source of every fact.</li>
            <li>Testing the site automatically on phones and computers, and reviewing the accuracy of the content.</li>
            <li>Suggesting ideas for the team to choose from.</li>
          </ul></div>
        </div>
        <p class="muted">Claude also translated this English edition from the Arabic.</p>
        <p class="muted">The assistant “Ufuq” works in two ways: inside Claude, it writes its answers with the Claude model itself, from the encyclopedia’s information; on the public website, it shows the encyclopedia’s saved information as it is, without a language model.</p>
        <p class="muted">We see this as the project’s own idea in practice: artificial intelligence is a tool that helps us, and people make the decisions.</p>
      </div>
      <div class="card rights" id="rights">
        <span class="kick">Rights and terms of use</span>
        <p>© 2026 <span class="nm">Khalid Yazid Al-Anazi</span> and <span class="nm">Turki Abdulkareem Al-Dughaiman</span>. All rights reserved by the AI Horizon team.</p>
        <ul>
          <li><b>Allowed:</b> browsing the site, sharing its link, and quoting it with “AI Horizon” named as the source.</li>
          <li><b>Not allowed without the team’s permission:</b> copying the texts, the design or the code, republishing them, or presenting them as someone else’s project.</li>
          <li>The scientific information comes from the sources named with each fact, and the rights to those sources belong to their owners.</li>
          <li><b>Privacy:</b> we count visits to the site and its most visited pages with GoatCounter, without cookies and without saving any personal data about visitors. We also count how many times “Ask Ufuq” was opened and how many times it found an answer or apologized, how many times the hidden surprises were found, and how many times “joke mode” was switched on and its 😂 button pressed, without saving the text of any question. And if a copy of the site is opened at an address other than its own, it sends the counter only the name of that address (such as example.com), and nothing about its visitor. “AI Horizon talks to you” uses only your device’s clock, your number of visits and the date of your last one, and what you have read, and all of that stays in your browser and is never sent to anyone.</li>
        </ul>
      </div>
    </div>
  </section>`;
}
