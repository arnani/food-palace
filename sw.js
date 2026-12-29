// Keeps the app working offline. Raise the version whenever any file changes.
const V='food-palace-1',FILES=['./','index.html','foods.json','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  e.respondWith(caches.match(e.request,{ignoreSearch:e.request.mode==='navigate'}).then(hit=>hit||fetch(e.request).then(r=>{
    if(r.ok&&/fonts\.(googleapis|gstatic)\.com/.test(e.request.url)){const copy=r.clone();caches.open(V).then(c=>c.put(e.request,copy))}
    return r;
  })));
});
