// 세종 offline cache. Bump VERSION when the app or cards change.
const VERSION = 'sejong-v44';
const AUDIO = 'sejong-audio-v1'; // kept across app updates
const CORE = ['./', 'index.html', 'cards.json', 'idioms.json', 'jokes.json', 'stories.json', 'zh.html', 'zh.json', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION && k !== AUDIO).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const isFont = /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if (url.origin !== location.origin && !isFont) return;
  if (/\/(audio|talk|zh)\/(?:p\/)?[^/]+\.m4a$/.test(url.pathname)) { e.respondWith(media(req, url)); return; }
  e.respondWith(caches.open(VERSION).then(async cache => {
    const page = /zh\.html$/.test(url.pathname) ? 'zh.html' : 'index.html';
    const key = req.mode === 'navigate' ? page : req;
    const cached = await cache.match(key, { ignoreSearch: req.mode === 'navigate' });
    const fresh = fetch(req).then(res => {
      if (res && (res.ok || res.type === 'opaque')) cache.put(key, res.clone());
      return res;
    }).catch(() => cached);
    return cached || fresh;
  }));
});

// Audio: cache-first, and answer Range requests (iOS <audio> needs 206 responses).
async function media(req, url) {
  const cache = await caches.open(AUDIO);
  const key = url.origin + url.pathname;
  let res = await cache.match(key);
  if (!res) {
    try { res = await fetch(key); } catch (e) { return new Response('', { status: 504 }); }
    if (!res.ok) return res;
    await cache.put(key, res.clone());
  }
  const range = req.headers.get('range');
  if (!range) return res;
  const buf = await res.arrayBuffer(), size = buf.byteLength;
  const m = /bytes=(\d*)-(\d*)/.exec(range) || [];
  let start = m[1] ? +m[1] : 0, end = m[2] ? +m[2] : size - 1;
  if (!m[1] && m[2]) { start = size - +m[2]; end = size - 1; }
  end = Math.min(end, size - 1);
  return new Response(buf.slice(start, end + 1), { status: 206, headers: {
    'Content-Type': 'audio/mp4', 'Content-Range': `bytes ${start}-${end}/${size}`, 'Content-Length': String(end - start + 1), 'Accept-Ranges': 'bytes' } });
}
