// Keeps the card maker working offline. Bump VERSION when files change.
const VERSION = "ecm-2026-12-17e";
const FILES = [
  "./", "index.html", "manifest.webmanifest",
  "js/html2canvas.min.js", "js/jspdf.umd.min.js",
  "fonts/inter-latin-400-normal.woff2", "fonts/inter-latin-600-normal.woff2", "fonts/inter-latin-700-normal.woff2", "fonts/inter-latin-800-normal.woff2",
  "apple-touch-icon.png", "icon-32.png", "icon-192.png", "icon-512.png", "icon-maskable-512.png"
];
const FONT_HOSTS = ["fonts.googleapis.com", "fonts.gstatic.com"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== VERSION && k !== "ecm-fonts").map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);

  // Fonts: use the saved copy if there is one, otherwise fetch and save it.
  if (FONT_HOSTS.includes(url.hostname)) {
    e.respondWith(caches.open("ecm-fonts").then(async c => {
      const hit = await c.match(req);
      if (hit) return hit;
      try { const res = await fetch(req); c.put(req, res.clone()); return res; }
      catch (_) { return new Response("", { status: 504 }); }
    }));
    return;
  }
  if (url.origin !== location.origin) return;

  // The page itself: get the newest copy when online (so a refresh shows updates), the saved copy when offline or slow.
  if (req.mode === "navigate") {
    e.respondWith(caches.open(VERSION).then(async c => {
      const net = fetch(req).then(res => { if (res.ok) c.put("index.html", res.clone()); return res; });
      const slow = new Promise(r => setTimeout(r, 4000));
      try {
        const res = await Promise.race([net, slow]);
        if (res) return res;
      } catch (_) {}
      e.waitUntil(net.catch(() => {}));
      return (await c.match("index.html")) || (await net.catch(() => undefined)) ||
        new Response("Offline", { status: 503, headers: { "Content-Type": "text/plain" } });
    }));
    return;
  }

  // The site's other files: answer from the cache right away, refresh it in the background.
  e.respondWith(caches.open(VERSION).then(async c => {
    const hit = await c.match(req, { ignoreSearch: true }) ||
      (req.mode === "navigate" ? await c.match("index.html") : undefined);
    const fresh = fetch(req).then(res => { if (res.ok) c.put(req, res.clone()); return res; }).catch(() => undefined);
    if (hit) { e.waitUntil(fresh); return hit; }
    return (await fresh) || new Response("Offline", { status: 503, headers: { "Content-Type": "text/plain" } });
  }));
});
