/* Service worker: visa svetainė veikia be interneto po pirmo apsilankymo.
   Sugeneruota build/export.py. Talpyklos versija keičiasi kartu su failų turiniu. */
const CACHE = "skanaus-b13737d451c9";
const FILES = ["./", "details.js", "draw.js", "fonts/abril-latin-ext.woff2", "fonts/abril-latin.woff2", "fonts/onest-latin-ext.woff2", "fonts/onest-latin.woff2", "icon.svg", "manifest.webmanifest", "recipes.js"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const req = e.request; if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;
  const key = req.mode === "navigate" ? "./" : req;
  e.respondWith(caches.open(CACHE).then(c => c.match(key, { ignoreSearch: true }).then(hit => {
    const net = fetch(req).then(r => { if (r.ok && req.mode !== "navigate") c.put(req, r.clone()); return r; });
    if (hit) { net.catch(() => {}); return hit; }
    return net.catch(() => c.match("./"));
  })));
});
