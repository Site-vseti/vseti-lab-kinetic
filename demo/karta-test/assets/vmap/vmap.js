/* Живая карта без рекламы для сайтов «Всети» (KATE 21.12.2026, правило Сергея: чужой рекламы на картах не надо).
   Подложка — OpenStreetMap (бесплатно, без ключа и без рекламы, нужна только подпись «© OpenStreetMap»),
   движок — Leaflet 1.9.4 (BSD-2), жесты — leaflet-gesture-handling 1.2.2 (MIT): страница листается одним пальцем,
   карта двигается и приближается двумя, на компьютере — Ctrl + колесо или кнопки «+» и «−».
   Точка кликабельна: открывает место в Яндекс Картах. Кнопки «Проложить маршрут» и «Открыть в Картах» — ссылки
   в самой разметке, работают и без скрипта. Карта грузится, только когда блок подходит к экрану.
   Не загрузилась (нет связи с OpenStreetMap) — вместо неё карточка с адресом, кнопки остаются.
   Разметку и файлы даёт vmap.py (vmap_html, copy_assets). */
(function () {
  var me = document.currentScript, base = me ? me.src.replace(/[^\/]*$/, '') : 'assets/vmap/';
  var CSS = '.vmap{position:relative;width:100%;height:100%;min-height:300px;overflow:hidden;background:#e8eef3;font:inherit}' +
    '.vmap-canvas{position:absolute;inset:0;z-index:0}' +
    '.vmap-btns{position:absolute;left:0;right:0;bottom:12px;z-index:1001;display:flex;gap:8px;justify-content:center;flex-wrap:wrap;padding:0 10px;pointer-events:none}' +
    '.vmap-btn{pointer-events:auto;display:inline-block;padding:10px 14px;border-radius:999px;background:#fff;color:#1b2430;font-weight:600;font-size:14px;line-height:1.2;text-decoration:none;box-shadow:0 2px 10px rgba(0,0,0,.18);white-space:nowrap}' +
    '.vmap-btn:hover{box-shadow:0 3px 14px rgba(0,0,0,.28)}' +
    '.vmap-btn.vmap-main{background:var(--vmap-color,var(--accent,#e53935));color:#fff}' +
    '.vmap-off{display:none;position:absolute;inset:0;align-items:center;justify-content:center;text-align:center;padding:20px 20px 70px;color:#1b2430;font-size:16px;line-height:1.4}' +
    '.vmap.vmap-failed .vmap-off{display:flex}.vmap.vmap-failed .vmap-canvas{display:none}' +
    '.vmap .leaflet-control-attribution{font-size:10px}' +
    '.vmap-pin{width:34px;height:44px}.vmap-pin svg{display:block;filter:drop-shadow(0 2px 3px rgba(0,0,0,.35))}' +
    '.vmap .leaflet-tooltip.vmap-tip{font:inherit;font-size:13px;font-weight:600;padding:3px 8px;border-radius:8px}' +
    '.vmap .leaflet-container{font:inherit}';
  var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);

  function ya(p) { return 'https://yandex.ru/maps/?pt=' + p.lon + ',' + p.lat + '&z=17&l=map'; }
  function css(h) { var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = h; document.head.appendChild(l); }
  function js(s, cb) { var e = document.createElement('script'); e.src = s; e.onload = function () { cb(); }; e.onerror = function () { cb(1); }; document.head.appendChild(e); }
  var state = 0, queue = [];
  function lib(cb) {
    if (state === 2) return cb(); if (state === 3) return cb(1);
    queue.push(cb); if (state) return; state = 1;
    css(base + 'leaflet.css'); css(base + 'gesture.css');
    js(base + 'leaflet.js', function (err) {
      if (err || !window.L) return done(1);
      js(base + 'gesture.js', function () { done(); });
    });
  }
  function done(err) { state = err ? 3 : 2; var q = queue; queue = []; q.forEach(function (f) { f(err); }); }
  function fail(el) { el.classList.add('vmap-failed'); }

  function pin(color) {
    return L.divIcon({
      className: 'vmap-pin', iconSize: [34, 44], iconAnchor: [17, 43], tooltipAnchor: [0, -40],
      html: '<svg width="34" height="44" viewBox="0 0 34 44" aria-hidden="true"><path d="M17 1C8.2 1 1 8 1 16.8 1 28.6 17 43 17 43s16-14.4 16-26.2C33 8 25.8 1 17 1z" fill="' + color +
        '" stroke="#fff" stroke-width="2"/><circle cx="17" cy="16.5" r="6" fill="#fff"/></svg>'
    });
  }

  function init(el) {
    var pts;
    try { pts = el.dataset.points ? JSON.parse(el.dataset.points) : [{ lat: +el.dataset.lat, lon: +el.dataset.lon, title: el.dataset.title || '' }]; }
    catch (e) { return fail(el); }
    var cs = getComputedStyle(el), color = (el.dataset.color || cs.getPropertyValue('--vmap-color').trim() || cs.getPropertyValue('--accent').trim() || '#e53935');
    var z = +(el.dataset.z || 16);
    lib(function (err) {
      if (err) return fail(el);
      var canvas = el.querySelector('.vmap-canvas');
      var map = L.map(canvas, { center: [pts[0].lat, pts[0].lon], zoom: z, attributionControl: false, zoomControl: true,
        gestureHandling: !!(window.leafletGestureHandling || L.GestureHandling),   // плагин кладёт себя в window.leafletGestureHandling
        gestureHandlingOptions: { duration: 1500, text: { touch: 'Двигайте карту двумя пальцами', scroll: 'Чтобы приблизить карту, крутите колесо с нажатой Ctrl', scrollMac: 'Чтобы приблизить карту, крутите колесо с нажатой ⌘' } } });
      L.control.attribution({ prefix: false }).addAttribution('<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap</a>').addTo(map);
      var loaded = 0, errors = 0;
      L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 19, minZoom: 3 })
        .on('tileload', function () { loaded++; })
        .on('tileerror', function () { errors++; })
        .addTo(map);
      setTimeout(function () { if (!loaded) fail(el); }, 12000);   // за 12 с ни одной плитки — карточка с адресом
      var b = [];
      pts.forEach(function (p) {
        var m = L.marker([p.lat, p.lon], { icon: pin(color), title: p.title ? p.title + ' — открыть в Яндекс Картах' : 'Открыть в Яндекс Картах', keyboard: true }).addTo(map);
        if (p.title && pts.length <= 3) m.bindTooltip(p.title, { permanent: true, direction: 'top', className: 'vmap-tip' });
        m.on('click', function () { window.open(ya(p), '_blank', 'noopener'); });
        b.push([p.lat, p.lon]);
      });
      if (pts.length > 1) map.fitBounds(b, { padding: [40, 40], maxZoom: z });
    });
  }

  function start() {
    var els = [].slice.call(document.querySelectorAll('.vmap'));
    if (!('IntersectionObserver' in window)) return els.forEach(init);
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); init(e.target); } });
    }, { rootMargin: '300px' });
    els.forEach(function (el) { io.observe(el); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
