# 4.0.3 (28 ديسمبر 2026)، اقتراح ينتظر رأي خالد: «السؤال التالي» تحت الجواب، وقاموس يبدأ بعشرة مصطلحات.
# لإزالة الاقتراح كله: لا تشغّل هذا الملف. ولإزالة أحد الجزأين احذف كتلته. لا معلومة جديدة: كل سؤال هنا موجود في الموسوعة.
import os,json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html');s=open(P,encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:90]);s=s.replace(o,n)
# ---------- «السؤال التالي»: واحد فقط، قبل المصدر والرسمة. 251 سؤالًا من 363 له ما يكمله، والبقية بلا رابط ----------
NEXT="""1>313 313>312 312>74 2>40 3>4 4>5 5>168 168>210 210>167 167>211 6>217 7>272 8>359 359>324 324>214 214>212 212>213 9>93 10>356 356>358 358>228 55>358 228>17 17>229 86>50 87>303 303>56 56>362 304>88 88>346 89>265 90>91 164>165 165>162 166>206 206>306 162>224 201>202 202>204 198>199 199>200 347>250 348>349 349>351 216>77 323>102 357>68 19>266 20>21 21>232 232>308 308>321 321>328 328>325 325>361 22>314 23>105 105>104 24>231 25>101 26>267 267>268 27>316 28>81 81>141 29>115 30>148 148>149 77>80 78>102 79>77 84>340 92>93 93>94 94>308 97>98 98>22 99>101 100>23 102>343 106>109 109>108 110>67 111>112 112>113 113>114 114>115 115>116 116>117 117>120 230>118 302>341 341>342 342>343 343>344 344>345 345>346 33>34 34>238 234>355 355>233 233>237 237>236 235>236 236>180 35>242 36>236 31>335 335>336 336>247 247>39 39>37 37>131 131>129 129>130 337>32 32>248 248>38 38>127 127>128 128>130 132>133 239>240 240>241 241>252 11>12 12>317 317>307 224>13 13>220 14>225 16>225 219>15 15>126 126>226 18>144 144>141 141>142 142>143 143>182 121>218 218>18 122>221 124>237 220>223 222>223 227>179 40>41 41>43 44>45 45>360 360>354 46>252 252>253 253>254 254>290 290>291 47>74 48>243 243>15 70>71 71>305 305>331 331>332 332>333 72>75 75>76 76>61 73>47 244>17 245>246 246>337 249>353 250>338 338>251 322>363 363>56 326>327 58>69 69>59 59>60 60>284 61>160 160>161 62>158 158>281 281>282 282>283 156>159 159>281 63>280 280>278 279>280 64>118 118>116 65>66 66>271 350>66 169>170 170>186 186>187 171>176 176>296 296>297 172>173 173>174 174>175 177>178 181>182 183>295 295>184 185>288 286>287 292>293 57>300 49>153 153>330 319>320 320>50 50>51 51>155 155>264 264>265 52>258 53>261 54>117 134>135 135>136 138>139 137>144 140>141 145>229 150>274 151>27 152>89 188>195 195>189 191>189 189>190 193>194 194>51 196>190 197>256 256>257 257>258 255>259 259>260 260>311 311>309 309>310 263>112"""
A='const ans=el("div","ans");ans.append(el("p",null,e.a),metaFor(e));'
B='const ans=el("div","ans");ans.append(el("p",null,e.a));{const nx=nextFor(e,%s);if(nx)ans.append(nx);}ans.append(metaFor(e));'
i=s.index(A);assert s.count(A)==2;s=s[:i]+B%'ans'+s[i+len(A):];rep(A,B%'list')  # نتائج البحث، ثم صفحة الموضوع
rep('function renderTopic(id){','''/* 4.0.3: سؤال واحد يكمل الجواب بمنطق (رقم السؤال ثم رقم ما بعده). اختيرت كلها باليد، وما لا يكمله سؤال لا رابط له */
const NEXT_Q=Object.fromEntries("'''+NEXT+'''".split(" ").map(x=>x.split(">")));
function nextFor(e,list){const n=KB_BY_ID["K"+NEXT_Q[e.id.slice(1)]];if(!n||e.custom||e.id[0]!=="K")return null;
  const b=el("button","next-q");b.type="button";b.append(el("small",null,"السؤال التالي"),el("b",null,n.t));
  b.onclick=()=>{const d=list.querySelector(`details[data-id="${n.id}"]`);if(!d)return goTo(n);d.hidden=false;d.open=true;d.querySelector("summary").focus({preventScroll:true});
    scrollTo({top:scrollY+d.getBoundingClientRect().top-84,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"});};
  return b;}
function renderTopic(id){''')
rep('.q .ans p{line-height:1.95}','''.q .ans p{line-height:1.95}
.next-q{display:block;width:100%;text-align:start;padding:10px 14px;border:1px solid var(--accent);border-radius:14px;background:var(--accent-soft);color:var(--fg);font:inherit;cursor:pointer}
.next-q small{display:block;font-size:.8rem;color:var(--muted)}.next-q b{font-family:var(--f-display);font-size:1rem;line-height:1.6}
.next-q:hover{filter:brightness(1.08)}.next-q:active{transform:scale(.99)}''')
# ---------- القاموس: مصطلح اليوم وعشرة، ثم «أظهر كل المصطلحات» مثل صفحات المواضيع ----------
rep('''    list.forEach(t=>grid.append(card(t)));
    if(!list.length)''','''    const few=!q&&cat==="all"&&!letter&&!allOpen;(few?list.slice(0,10):list).forEach(t=>grid.append(card(t)));
    if(!list.length)''')
rep('''    body.append(grid);
  }
  function jump(name){''','''    body.append(grid);
    if(few){const b=el("button","btn btn-line g-all",`أظهر كل المصطلحات (${N})`);b.type="button";b.style.marginTop="14px";b.onclick=()=>{allOpen=true;draw();const x=body.querySelectorAll(".term")[11];if(x){x.tabIndex=-1;x.focus({preventScroll:true});}};body.append(b);}
  }
  let allOpen=false;
  function jump(name){allOpen=true;''')
rep('وبطاقات الاحتفال في آخر كل قسم.','وبطاقات الاحتفال في آخر كل قسم، وتحت كثير من الأجوبة سؤال واحد يكملها.')
open(P,'w',encoding='utf-8').write(s)
U=os.path.join(D,'..','src','en','ui.py');u=open(U,encoding='utf-8').read()
o='''    ('more.append(el("h2",null,s.name+" بالأرقام"));','''
assert u.count(o)==1
u=u.replace(o,'''    ('el("small",null,"السؤال التالي"),el("b",null,n.t)', 'el("small",null,"Next question"),el("b",null,n.t)'),
    ('`أظهر كل المصطلحات (${N})`', '`Show all terms (${N})`'),
'''+o);open(U,'w',encoding='utf-8').write(u)
print('patch212 ok')
