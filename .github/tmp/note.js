// مؤقت: يحوّل آخر أسطر ملف نتيجة إلى تنبيه يُقرأ من check-runs (يُحذف قبل الدمج)
const fs=require('fs');const [f,title]=process.argv.slice(2);const t=fs.existsSync(f)?fs.readFileSync(f,'utf8'):'missing';
const lines=t.split('\n');const bad=lines.filter(l=>/^(FAIL|EXC|JS ERROR)/.test(l));
const keep=[...bad.slice(0,40),'---',...lines.filter(l=>/ASK SCORE|GOATCOUNTER|passed|problem|ERR |changelog|^ok .*(report|copied|second guard|real site)/i.test(l)).slice(0,60),'--- tail',...lines.slice(-8)].join('\n');
const enc=s=>s.replace(/%/g,'%25').replace(/\r/g,'%0D').replace(/\n/g,'%0A');
console.log(`::notice title=${title}::${enc(keep.slice(0,6000))}`);
