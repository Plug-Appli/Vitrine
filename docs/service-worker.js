/* Plug Design — service worker minimal pour installation et cache de l'interface.
   Les API, authentifications, commandes et données privées ne sont jamais mises en cache. */
'use strict';
const CACHE_NAME = 'plug-design-shell-v187';
const SHELL = [
  './lancer.html', './manifest.webmanifest', './service-worker.js',
  './index.html', './gestion.html', './livreur.html', './reglages.html',
  './styles.css', './gestion.css', './theme.css', './theme.js',
  './logo/plug-design-192.png', './logo/plug-design-512.png', './logo/plug-design-apple.png'
];
self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key.startsWith('plug-design-shell-') && key !== CACHE_NAME).map(key => caches.delete(key)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET') return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.includes('/functions/') || url.pathname.includes('/rest/') || url.pathname.includes('/auth/')) return;
  event.respondWith(fetch(request).then(response => {
    if (response && response.ok && response.type === 'basic') {
      const copy = response.clone();
      caches.open(CACHE_NAME).then(cache => cache.put(request, copy));
    }
    return response;
  }).catch(() => caches.match(request).then(cached => cached || (request.mode === 'navigate' ? caches.match('./lancer.html') : undefined))));
});
