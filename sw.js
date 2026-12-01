const F='https://fonts.googleapis.com/css2?family=Cairo:wght@500;800&display=swap',C='gym-v13',A=['./','index.html','manifest.json','icon-192.png','icon-512.png','icon-maskable.png','apple-touch-icon.png','001.mp3','hadith.json'];
self.addEventListener('install',e=>{e.waitUntil((async()=>{const c=await caches.open(C);
await Promise.allSettled(A.map(u=>c.add(new Request(u,{cache:'reload'}))));
try{const r=await fetch(F,{mode:'cors'}),t=await r.clone().text();await c.put(F,r);
await Promise.allSettled([...new Set(t.match(/https:\/\/fonts\.gstatic\.com[^)'"\s]+/g)||[])].map(u=>c.add(new Request(u,{mode:'cors'}))))}catch(x){}})());self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!=C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!='GET'||!r.url.startsWith('http'))return;const u=new URL(r.url);if(u.origin!=location.origin&&!/(^|\.)(googleapis|gstatic)\.com$/.test(u.hostname))return;
e.respondWith(caches.match(r,{ignoreSearch:true}).then(m=>{const n=fetch(r).then(x=>{if(x&&(x.ok||x.type=='opaque')){const y=x.clone();caches.open(C).then(c=>c.put(r,y))}return x}).catch(()=>m||(r.mode=='navigate'?caches.match('index.html'):Response.error()));return m||n}))});
