/* أفق الذكاء: يعمل دون إنترنت (الموقع العام فقط).
   الصفحة: من الشبكة أولًا حتى تصل التحديثات فورًا، ومن النسخة المحفوظة إذا انقطع الإنترنت أو تأخر الرد أكثر من 4 ثوانٍ.
   الأيقونات والخطوط: من النسخة المحفوظة أولًا. ملفات التقويم cal/ لا تُحفظ لأنها تتغير مع كل تحديث.
   ملفات «مخ أفق الصغير» ai/ (2.6) لا تمر بهذا الملف: تحفظها الصفحة نفسها في ufuq-mini، ولا يحذفها تحديث هذا الملف.
   صفحة الشخصية me/ (3.19) مثل الصفحة الرئيسية: من الشبكة أولًا، ومن المحفوظ إذا انقطع الإنترنت.
   غيّر رقم CACHE فقط إذا غيّرت منطق هذا الملف أو أيقونة من CORE (3.15: ufuq-v3 لأن apple-touch-icon.png تغيّرت، و3.19: ufuq-v4 لصفحة me/، و3.20: ufuq-v5 لصفحة sky/، و4.1: ufuq-v6 لصفحة star/)؛ تحديثات المحتوى لا تحتاج ذلك. */
const CACHE = "ufuq-v6", FONTS = "ufuq-fonts-v1", MINI = "ufuq-mini";
const CORE = ["./", "./manifest.webmanifest", "./favicon.svg", "./favicon-32.png", "./apple-touch-icon.png", "./icon-192.png", "./icon-512.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== FONTS && k !== MINI).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

const shell = key => caches.open(CACHE).then(c => c.match(key));
function page(req, key) {
  return new Promise(resolve => {
    let done = false;
    const finish = r => { if (!done && r) { done = true; resolve(r); } };
    const slow = setTimeout(() => shell(key).then(finish), 4000);
    fetch(req).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(key, copy)); }
      clearTimeout(slow); finish(res);
    }).catch(() => { clearTimeout(slow); shell(key).then(r => finish(r || Response.error())); });
  });
}

self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET") return;
  const u = new URL(r.url);
  if (u.origin === location.origin) {
    if (u.pathname.startsWith("/cal/") || u.pathname.startsWith("/ai/") || u.pathname.endsWith("/sw.js")) return;
    if (r.mode === "navigate") { if (u.pathname === "/" || u.pathname === "/index.html") e.respondWith(page(r, "./"));
      else if (u.pathname === "/me/" || u.pathname === "/me/index.html") e.respondWith(page(r, "./me/"));
      else if (u.pathname === "/sky/" || u.pathname === "/sky/index.html") e.respondWith(page(r, "./sky/"));
      else if (u.pathname === "/star/" || u.pathname === "/star/index.html") e.respondWith(page(r, "./star/")); return; }
    e.respondWith(caches.match(r, { ignoreSearch: true }).then(m => m || fetch(r).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(r, copy)); }
      return res;
    })));
    return;
  }
  if (u.hostname === "fonts.googleapis.com" || u.hostname === "fonts.gstatic.com") {
    e.respondWith(caches.open(FONTS).then(c => c.match(r).then(m => {
      const net = fetch(r).then(res => { if (res.ok || res.type === "opaque") c.put(r, res.clone()); return res; })
        .catch(() => m || Response.error());
      return m || net;
    })));
  }
});
