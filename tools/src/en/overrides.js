/* AI Horizon, English edition, stage 1 (December 2026): the topics, the glossary and the about page.
   tools/build_en.py adds this at the end of the site's code. A function declared here replaces the Arabic
   one of the same name (renderHome, renderAbout, renderTopic, the easter eggs). */
const EN_AR_FACTS=__AR_FACTS__,EN_AR_Q=__AR_Q__;
/* the pages that exist in English; any other address opens the home page */
function enRouteOk(h){return /^(#(home|about|glossary|topic-[a-z]+|k-G\d+|no-count|count-me))?$/.test(h||"");}
/* the same page in the Arabic edition (the addresses after # are the same in both) */
function enArabic(h){return "../"+(h&&h!=="#home"?h:"");}
function arEl(tag,cls,text){const e=el(tag,cls,text);e.lang="ar";e.dir="rtl";return e;}
/* the hidden surprises speak Arabic, so they wait for a later stage */
function eggTap(){return false;}
function eggShow(){}
function eggFx(){}
function eggSilk(){}
function eggDoor(){}
/* Settings → Language → العربية */
{const b=document.getElementById("set-lang-ar");if(b)b.onclick=()=>{location.href=enArabic(location.hash);};}

/* topic pages: the article and the number cards are in English; the questions are not yet */
function renderTopic(id){
  const kept=renderTopicBase(id),qs=view.querySelector(".qs"),s=SECTIONS.find(x=>x.id===id);
  if(qs&&s&&!KQ.some(e=>e.c===id)){
    const n=EN_AR_Q[id]||0,box=el("div","en-later");
    box.append(el("p",null,`This topic has ${n} questions with short answers, each linked to its source. We are translating them into English. Until then, you can read them in the Arabic edition.`));
    const a=el("a","btn btn-line","Read them in Arabic");a.href=enArabic("#topic-"+id);box.append(a);
    qs.replaceChildren(el("h2",null,"Questions about "+s.name),box);
  }
  return kept;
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
      <p class="en-pv"><b>Preview.</b> The topics and the glossary are in English now. The ${EN_AR_FACTS} sourced facts, the AI Lab, the quiz and the assistant come next. For now, they are in the <a href="../">Arabic edition</a>.</p>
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
  [[SECTIONS.length,"topics"],[2,"reading levels for each"],[TERMS.length,"glossary terms"],[3,"ways to learn the terms"]].forEach(([n,l])=>{const d=el("div");d.append(el("b",null,String(n)),el("span",null,l));hs.append(d);});
  const grid=$("#topics");
  SECTIONS.forEach(s=>{
    const a=el("a","topic");a.href="#topic-"+s.id;a.style.setProperty("--h",HUE[s.id]);
    const ic=el("span","ic");ic.innerHTML=icon(s.id);
    const box=el("div");box.append(el("h3",null,s.name),el("p",null,BLURB[s.id]));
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
        <p>© 2026 <span lang="ar" dir="rtl">خالد يزيد العنزي</span> and <span lang="ar" dir="rtl">تركي عبدالكريم الدغيمان</span>. All rights reserved by the AI Horizon team.</p>
        <ul>
          <li><b>Allowed:</b> browsing the site, sharing its link, and quoting it with “AI Horizon” named as the source.</li>
          <li><b>Not allowed without the team’s permission:</b> copying the texts, the design or the code, republishing them, or presenting them as someone else’s project.</li>
          <li>The scientific information comes from the sources named with each fact, and the rights to those sources belong to their owners.</li>
          <li><b>Privacy:</b> we count visits to the site and its most visited pages with GoatCounter, without cookies and without saving any personal data about visitors. We also count how many times “Ask Ufuq” was opened and how many times it found an answer or apologized, how many times the hidden surprises were found, how many times “joke mode” was switched on and its 😂 button pressed, and how many times the newsletter link was opened, without saving the text of any question.</li>
        </ul>
      </div>
    </div>
  </section>`;
}
