// TrainSmart 1.4.1
// Guarda o app no aparelho para abrir sem internet. A versão muda sozinha a cada publicação.
const V='trainsmart-e54cedb18d',ARQ=["./", "three.min.js", "nuvem.js", "medida.js", "manifest.webmanifest", "favicon.svg", "favicon-32.png", "icon-180.png", "icon-192.png", "icon-512.png", "fontes/barlow-condensed-latin-600-normal.woff2", "fontes/barlow-condensed-latin-700-normal.woff2", "fontes/barlow-latin-400-normal.woff2", "fontes/barlow-latin-500-normal.woff2", "fontes/barlow-latin-600-normal.woff2", "fontes/barlow-latin-700-normal.woff2"];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(ARQ.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('trainsmart-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const q=e.request;if(q.method!=='GET'||new URL(q.url).origin!==location.origin)return;
  // página: tenta a versão nova por 3 segundos e, sem resposta, abre a guardada
  if(q.mode==='navigate'){e.respondWith((async()=>{const c=await caches.open(V),g=await c.match('./');
    const rede=fetch(q).then(r=>{if(r.ok&&new URL(q.url).pathname===new URL('./',location).pathname)c.put('./',r.clone());return r});
    if(!g)return rede;rede.catch(()=>{});return Promise.race([rede.then(r=>r.ok?r:g,()=>g),new Promise(k=>setTimeout(()=>k(g),3000))])})());return}
  e.respondWith(caches.match(q,{ignoreSearch:true}).then(r=>r||fetch(q)))
});
