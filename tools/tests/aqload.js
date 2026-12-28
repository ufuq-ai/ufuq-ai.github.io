/* 4.2: يعطي الصفحة مخ «اسأل أفق» (ai/aq.json وai/aq.bin)، لأن نسخة الاختبار لا تجلب الملفات. يُستدعى بعد pqSetRaw */
const fs=require('fs'),path=require('path'),R=path.join(__dirname,'..','..','ai');
module.exports=async p=>{const j=path.join(R,'aq.json'),b=path.join(R,'aq.bin');if(!fs.existsSync(j)||!fs.existsSync(b))return;
  await p.evaluate(([j,b])=>{if(!window.aqSetModel)return;const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);aqSetModel(JSON.parse(j),u.buffer);},[fs.readFileSync(j,'utf8'),fs.readFileSync(b).toString('base64')]);};
