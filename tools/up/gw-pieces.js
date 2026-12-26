/* ---- قطع الصفحة ---- */
/* whole: القطعة كما هي بلا تفكيك كلمات، لرجوع المحتوى في الشروق */
function pieces(root,W,H,max,whole){const out=[],undo=[];const set=(e,p,v)=>{undo.push([e,p,e.style.getPropertyValue(p),e.style.getPropertyPriority(p)]);e.style.setProperty(p,v,'important')};
 const seen=e=>{const r=e.getBoundingClientRect();return r.width>1&&r.height>1&&r.bottom>-20&&r.top<H+20&&r.right>-20&&r.left<W+20?r:null};
 const add=(e,r,lv,end)=>{const c=getComputedStyle(e);if(c.display==='inline')set(e,'display','inline-block');const P={e,lv,x:r.left+r.width/2,y:r.top+r.height/2,w:r.width,m:Math.max(r.width,r.height),im:/^(CANVAS|IMG)$/.test(e.tagName)&&r.width>110,base:c.transform==='none'?'':' '+c.transform,op:+c.opacity,end};out.push(P);return P};
 const walk=(e,lv)=>{if(e.nodeType!==1||/^(SCRIPT|STYLE|TEMPLATE|BR)$/.test(e.tagName)||e.tagName==='DIALOG'&&!e.open||e.dataset.gw&&e!==root)return[];const r=seen(e);if(!r)return[];const c=getComputedStyle(e);if(c.display==='none'||c.visibility==='hidden'||+c.opacity<.02||c.clipPath!=='none'&&r.width<4)return[];
  const vh=Math.min(r.bottom,H)-Math.max(r.top,0),big=r.width*vh>W*H*.8||r.height>H*1.3;const kids=[...e.children],leaf=e instanceof SVGElement||/^(IMG|CANVAS|INPUT|TEXTAREA|SELECT|VIDEO|IFRAME|BUTTON)$/.test(e.tagName)&&!big&&kids.length<2||!kids.length||/^(P|H1|H2|H3|LI|SMALL|B|SPAN|LABEL)$/.test(e.tagName)||lv>8;
  if(leaf){if(big)return[];
   /* الجمل تنفكّ كلمة كلمة */
   const t=e.firstChild;if(!whole&&!e.children.length&&t&&t.nodeType===3&&e.childNodes.length===1&&out.length<max&&r.height<240&&c.webkitTextFillColor===c.color&&/^(P|H2|H3|SPAN)$/.test(e.tagName)){const w=t.data.split(/(\s+)/),n=w.filter(x=>x.trim()).length;if(n>3&&n<26&&out.length+n<max+20){const f=document.createDocumentFragment(),S=[];w.forEach(x=>{if(!x)return;if(x.trim()){const s=document.createElement('span');s.textContent=x;s.style.display='inline-block';f.append(s);S.push(s)}else f.append(x)});e.replaceChildren(f);undo.push([()=>e.replaceChildren(t)]);return S.map(s=>{const q=s.getBoundingClientRect();return add(s,q,lv)})}}
   return[add(e,r,lv)]}
  let k=[];for(const x of kids)k=k.concat(walk(x,lv+1));
  const paint=c.backgroundImage!=='none'||!/rgba\(0, 0, 0, 0\)|transparent/.test(c.backgroundColor)||parseFloat(c.borderTopWidth)>0||[...e.childNodes].some(n=>n.nodeType===3&&n.data.trim());
  if(k.length&&!whole){for(const[p,v]of[['overflow','visible'],['contain','none'],['content-visibility','visible']])if(c.getPropertyValue(p)&&c.getPropertyValue(p)!==v&&c.getPropertyValue(p)!=='none')if(!big||p!=='overflow')set(e,p,v)}
  if(paint&&!big){const s=add(e,r,lv,k);return k.concat(s)}return k};
 walk(root,0);
 out.forEach(p=>{set(p.e,'animation','none');set(p.e,'transition','none');p.e.style.willChange='transform'});
 return{list:out,undo(){out.forEach(p=>{p.e.style.willChange='';p.e.style.transform=p.t0||'';p.e.style.opacity=p.o0||'';if(p.im)p.e.style.borderRadius=''});undo.reverse().forEach(u=>typeof u[0]==='function'?u[0]():(u[2]?u[0].style.setProperty(u[1],u[2],u[3]):u[0].style.removeProperty(u[1])))}}}
