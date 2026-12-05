(function () {
  var v = document.getElementById('v');
  var intro = document.getElementById('intro');
  var start = document.getElementById('start');
  var hot = document.getElementById('hot');
  var site = document.getElementById('site');
  var top = document.getElementById('top');
  var played = false;
  var revealed = false;

  // Decode the embedded video into a Blob so it plays with a proper video/mp4 type.
  try {
    var bin = atob("%%VIDEO%%");
    var bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    v.src = URL.createObjectURL(new Blob([bytes], { type: 'video/mp4' }));
  } catch (e) {
    reveal();
  }

  // "Anreise" animation: embedded the same way, plays muted and looping while on screen.
  var route = document.getElementById('route');
  try {
    var rbin = atob("%%ROUTE_VIDEO%%");
    var rbytes = new Uint8Array(rbin.length);
    for (var k = 0; k < rbin.length; k++) rbytes[k] = rbin.charCodeAt(k);
    route.src = URL.createObjectURL(new Blob([rbytes], { type: 'video/mp4' }));
    route.muted = true;
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!reduce && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) { var pr = route.play(); if (pr && pr.catch) pr.catch(function () {}); }
          else route.pause();
        });
      }, { threshold: 0.35 }).observe(route);
    }
  } catch (e) { /* the poster image stays visible */ }

  // Tap area around ignition, key fob and hand (video pixels, 1280x720).
  var VW = 1280, VH = 720, FOCUS = 0.42;
  var HOT = { x: 440, y: 300, w: 400, h: 370 };
  function layout() {
    var cw = intro.clientWidth, ch = intro.clientHeight;
    var s = Math.max(cw / VW, ch / VH);
    var ox = (cw - VW * s) * FOCUS, oy = (ch - VH * s) / 2;
    hot.style.left = (ox + HOT.x * s) + 'px';
    hot.style.top = (oy + HOT.y * s) + 'px';
    hot.style.width = (HOT.w * s) + 'px';
    hot.style.height = (HOT.h * s) + 'px';
  }
  layout();
  window.addEventListener('resize', layout);

  function go() {
    if (played) return;
    played = true;
    start.classList.add('hidden');
    hot.style.display = 'none';
    v.muted = false;   // allowed: this runs inside a tap
    v.volume = 1.0;
    var p = v.play();
    if (p && p.catch) {
      p.catch(function () {
        // Browser refused sound: play silently instead.
        v.muted = true;
        var q = v.play();
        if (q && q.catch) q.catch(reveal);
      });
    }
  }
  document.getElementById('btn').addEventListener('click', go);
  hot.addEventListener('click', go);

  // Step 2: after the video the last frame stays, the invitation fades in over it.
  function reveal() {
    if (revealed) return;
    revealed = true;
    start.classList.add('hidden');
    hot.style.display = 'none';
    site.classList.add('on');
    window.scrollTo(0, 0);
    requestAnimationFrame(function () {
      requestAnimationFrame(function () {
        site.classList.add('show');
        document.body.classList.remove('locked');
        watchReveals();
      });
    });
    setTimeout(function () { intro.style.display = 'none'; try { v.pause(); } catch (e) {} }, 1300);
  }
  v.addEventListener('ended', function () { setTimeout(reveal, 600); });
  v.addEventListener('error', reveal);

  // Header turns solid once the user scrolls.
  function onScroll() { top.classList.toggle('solid', (window.scrollY || document.documentElement.scrollTop) > 80); }
  window.addEventListener('scroll', onScroll, { passive: true });

  // Fade sections in while scrolling.
  function watchReveals() {
    var els = document.querySelectorAll('.rv, .rv-s');
    if (!('IntersectionObserver' in window)) {
      els.forEach(function (el) { el.classList.add('in'); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    els.forEach(function (el) { io.observe(el); });
  }

  // Countdown to Sunday 13.06.2027, 08:00 German time (CEST = UTC+2).
  var target = Date.UTC(2027, 5, 13, 6, 0, 0);
  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function tick() {
    var left = Math.max(0, target - Date.now());
    var s = Math.floor(left / 1000);
    document.getElementById('cd-d').textContent = Math.floor(s / 86400);
    document.getElementById('cd-h').textContent = pad(Math.floor(s % 86400 / 3600));
    document.getElementById('cd-m').textContent = pad(Math.floor(s % 3600 / 60));
    document.getElementById('cd-s').textContent = pad(s % 60);
  }
  tick();
  setInterval(tick, 1000);

  // For automated checks.
  window.__reveal = reveal;
})();
