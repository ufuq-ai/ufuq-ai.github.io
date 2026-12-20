const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
let p;for(const o of ['og','og-en']){p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1});await p.goto('file://'+process.cwd()+'/'+o+'.html');await p.waitForTimeout(200);await p.screenshot({path:o+'.png'});}
// 3.15: apple-touch-icon.png مربع كامل من icon-maskable.svg (الآيفون يقص زواياه بنفسه، والزوايا الشفافة يعبيها أسود)
for(const [svg,n,out,bg] of [['favicon.svg',32,'favicon-32.png',false],['icon-maskable.svg',180,'apple-touch-icon.png',true]]){p=await b.newPage({viewport:{width:n,height:n},deviceScaleFactor:1});await p.goto('file://'+process.cwd()+'/'+svg);await p.waitForTimeout(100);await p.screenshot({path:out,omitBackground:!bg});}
await b.close();})();
