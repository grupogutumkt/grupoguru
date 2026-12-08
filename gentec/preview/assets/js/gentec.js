/*!
 * GENTEC México — efectos motion
 * Slider panorámico 3D (Swiper), parallax con mouse, red de moléculas de gas,
 * reveal on scroll, tarjetas 3D tilt, galería con zoom, botones magnéticos y cursor.
 */
(function () {
  'use strict';

  var doc = document.documentElement;
  doc.classList.add('gtc-js');
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- Header ---------- */
  function initHeader() {
    var header = document.querySelector('.gtc-header');
    if (!header) return;
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 40); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });

    var burger = header.querySelector('.gtc-burger');
    if (burger) {
      burger.addEventListener('click', function () {
        var open = document.body.classList.toggle('gtc-menu-open');
        burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      header.querySelectorAll('.gtc-nav a').forEach(function (a) {
        a.addEventListener('click', function () {
          document.body.classList.remove('gtc-menu-open');
          burger.setAttribute('aria-expanded', 'false');
        });
      });
    }
  }

  /* ---------- Dividir títulos en letras ---------- */
  function splitChars(el) {
    if (!el || el.dataset.gtcSplit) return;
    el.dataset.gtcSplit = '1';
    var walk = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 3) {
          var frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(function (word) {
            if (!word) return;
            if (/^\s+$/.test(word)) { frag.appendChild(document.createTextNode(' ')); return; }
            var w = document.createElement('span');
            w.style.display = 'inline-block';
            w.style.whiteSpace = 'nowrap';
            Array.prototype.forEach.call(word, function (ch) {
              var s = document.createElement('span');
              s.className = 'gtc-char';
              s.textContent = ch;
              w.appendChild(s);
            });
            frag.appendChild(w);
          });
          child.parentNode.replaceChild(frag, child);
        } else if (child.nodeType === 1) {
          walk(child);
        }
      });
    };
    walk(el);
    el.querySelectorAll('.gtc-char').forEach(function (c, i) {
      c.style.transitionDelay = (0.25 + i * 0.028).toFixed(3) + 's';
    });
  }

  /* ---------- Moléculas de gas (red de partículas conectadas) ---------- */
  function initParticles(canvas) {
    if (!canvas || reduceMotion || canvas.dataset.gtcOn) return;
    canvas.dataset.gtcOn = '1';
    var ctx = canvas.getContext('2d');
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var w, h, parts = [], mx = -999, my = -999;
    var resize = function () {
      w = canvas.offsetWidth; h = canvas.offsetHeight;
      canvas.width = w * dpr; canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    resize();
    window.addEventListener('resize', resize);
    var host = canvas.parentElement;
    host.addEventListener('mousemove', function (e) { var r = canvas.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; });
    host.addEventListener('mouseleave', function () { mx = my = -999; });
    var count = Math.min(70, Math.floor(w / 22));
    for (var i = 0; i < count; i++) {
      parts.push({ x: Math.random() * w, y: Math.random() * h, vx: (Math.random() - 0.5) * 0.35, vy: (Math.random() - 0.5) * 0.35, r: Math.random() * 2 + 0.8, red: Math.random() < 0.12 });
    }
    var visible = true;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(canvas);
    }
    (function loop() {
      requestAnimationFrame(loop);
      if (!visible) return;
      ctx.clearRect(0, 0, w, h);
      for (var i = 0; i < parts.length; i++) {
        var p = parts[i];
        p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > w) p.vx *= -1;
        if (p.y < 0 || p.y > h) p.vy *= -1;
        var dxm = p.x - mx, dym = p.y - my, dm = Math.sqrt(dxm * dxm + dym * dym);
        if (dm < 120) { p.x += dxm / dm * 1.2; p.y += dym / dm * 1.2; }
        for (var j = i + 1; j < parts.length; j++) {
          var q = parts[j], dx = p.x - q.x, dy = p.y - q.y, d = dx * dx + dy * dy;
          if (d < 15000) {
            ctx.strokeStyle = 'rgba(63,216,238,' + (0.22 * (1 - d / 15000)) + ')';
            ctx.lineWidth = 1;
            ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke();
          }
        }
        ctx.fillStyle = p.red ? 'rgba(239,51,64,.85)' : 'rgba(63,216,238,.8)';
        ctx.shadowColor = p.red ? '#ef3340' : '#3fd8ee'; ctx.shadowBlur = 8;
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fill();
        ctx.shadowBlur = 0;
      }
    })();
  }

  /* ---------- Slider panorámico 3D ---------- */
  function initHero(root) {
    if (!root || root.dataset.gtcReady || typeof window.Swiper === 'undefined') return;
    root.dataset.gtcReady = '1';
    var el = root.querySelector('.swiper');
    var delay = parseInt(root.getAttribute('data-delay'), 10) || 7000;
    var countEl = root.querySelector('.gtc-hero__count b');
    var bar = root.querySelector('.gtc-hero__progress i');
    var thumbs = root.querySelectorAll('.gtc-hero__thumb');

    root.querySelectorAll('.gtc-hero__title').forEach(splitChars);

    var swiper = new window.Swiper(el, {
      loop: true,
      speed: reduceMotion ? 0 : 1500,
      grabCursor: true,
      keyboard: { enabled: true },
      effect: 'creative',
      creativeEffect: {
        limitProgress: 2,
        perspective: true,
        prev: { translate: ['-35%', 0, -600], rotate: [0, 38, 0], opacity: 0.2, shadow: true },
        next: { translate: ['100%', 0, -200], rotate: [0, -38, 0], shadow: true }
      },
      autoplay: reduceMotion ? false : { delay: delay, disableOnInteraction: false, pauseOnMouseEnter: false },
      a11y: { enabled: true, prevSlideMessage: doc.lang.indexOf('en') === 0 ? 'Previous' : 'Anterior', nextSlideMessage: doc.lang.indexOf('en') === 0 ? 'Next' : 'Siguiente' },
      navigation: { prevEl: root.querySelector('.gtc-hero__arrow--prev'), nextEl: root.querySelector('.gtc-hero__arrow--next') },
      on: {
        slideChange: function (s) {
          var n = s.realIndex + 1;
          if (countEl) countEl.textContent = (n < 10 ? '0' : '') + n;
          thumbs.forEach(function (t, i) { t.classList.toggle('is-active', i === s.realIndex); });
        },
        autoplayTimeLeft: function (s, time, progress) {
          if (bar) bar.style.transform = 'scaleX(' + (1 - progress) + ')';
        }
      }
    });
    thumbs.forEach(function (t, i) {
      t.addEventListener('click', function () { swiper.slideToLoop(i); });
    });
    if (thumbs[0]) thumbs[0].classList.add('is-active');

    // Parallax 3D con el mouse: el fondo y el texto se mueven en capas distintas
    if (finePointer && !reduceMotion) {
      var rx = 0, ry = 0, tx = 0, ty = 0;
      root.addEventListener('mousemove', function (e) {
        var r = root.getBoundingClientRect();
        tx = ((e.clientX - r.left) / r.width - 0.5);
        ty = ((e.clientY - r.top) / r.height - 0.5);
      });
      root.addEventListener('mouseleave', function () { tx = 0; ty = 0; });
      (function frame() {
        requestAnimationFrame(frame);
        rx += (tx - rx) * 0.06; ry += (ty - ry) * 0.06;
        var active = root.querySelector('.swiper-slide-active');
        if (!active) return;
        var depth = active.querySelector('.gtc-hero__depth');
        var content = active.querySelector('.gtc-hero__content-inner');
        if (depth) depth.style.transform = 'rotateY(' + (rx * 5) + 'deg) rotateX(' + (-ry * 4) + 'deg) translate3d(' + (-rx * 30) + 'px,' + (-ry * 20) + 'px,0)';
        if (content) content.style.transform = 'translate3d(' + (rx * 24) + 'px,' + (ry * 16) + 'px,0)';
      })();
    }
    initParticles(root.querySelector('.gtc-hero__particles'));
  }

  /* ---------- Reveal on scroll ---------- */
  function initReveal() {
    var els = document.querySelectorAll('.gtc-reveal, .gtc-reveal-left, .gtc-reveal-right, .gtc-reveal-3d, .gtc-stagger, .gtc-mask-reveal');
    if (!('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('is-inview'); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-inview'); io.unobserve(en.target); }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -60px 0px' });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------- Tarjetas 3D tilt con brillo ---------- */
  function initTilt() {
    if (!finePointer || reduceMotion) return;
    document.querySelectorAll('.gtc-tilt').forEach(function (card) {
      if (card.dataset.gtcTilt) return;
      card.dataset.gtcTilt = '1';
      var glare = document.createElement('span');
      glare.className = 'gtc-glare';
      card.appendChild(glare);
      var max = parseFloat(card.getAttribute('data-tilt')) || 10;
      card.addEventListener('mousemove', function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        card.style.transform = 'perspective(1000px) rotateY(' + ((x - 0.5) * max) + 'deg) rotateX(' + ((0.5 - y) * max) + 'deg) scale3d(1.02,1.02,1.02)';
        card.style.setProperty('--gx', (x * 100) + '%');
        card.style.setProperty('--gy', (y * 100) + '%');
      });
      card.addEventListener('mouseleave', function () { card.style.transform = ''; });
    });
  }

  /* ---------- Galería de producto: miniaturas + zoom con lupa ---------- */
  function initProductGallery() {
    var stage = document.querySelector('.gtc-zoom-stage');
    if (!stage) return;
    var main = stage.querySelector('img');
    document.querySelectorAll('.gtc-product__thumb').forEach(function (t) {
      t.addEventListener('click', function () {
        document.querySelectorAll('.gtc-product__thumb').forEach(function (o) { o.classList.remove('is-active'); });
        t.classList.add('is-active');
        main.style.opacity = 0;
        setTimeout(function () { main.src = t.getAttribute('data-full'); main.style.opacity = 1; }, 180);
      });
    });
    if (!finePointer) return;
    stage.addEventListener('mousemove', function (e) {
      var r = stage.getBoundingClientRect();
      main.style.transformOrigin = ((e.clientX - r.left) / r.width * 100) + '% ' + ((e.clientY - r.top) / r.height * 100) + '%';
      main.style.transform = 'scale(1.9)';
    });
    stage.addEventListener('mouseleave', function () { main.style.transform = ''; });
  }

  /* ---------- Contacto: prellenar producto desde ?producto= ---------- */
  function initQuotePrefill() {
    var m = /[?&]producto=([^&#]+)/.exec(window.location.search);
    if (!m) return;
    var val = decodeURIComponent(m[1].replace(/\+/g, ' '));
    var f = document.querySelector('[name="form_fields[producto]"], #form-field-producto');
    if (f) f.value = val;
  }

  /* ---------- Marquesina continua ---------- */
  function initMarquee() {
    document.querySelectorAll('.gtc-marquee__track').forEach(function (track) {
      if (track.dataset.gtcDup) return;
      track.dataset.gtcDup = '1';
      track.innerHTML += track.innerHTML;
    });
  }

  /* ---------- Cursor reflector ---------- */
  function initCursor() {
    if (!finePointer || reduceMotion || document.querySelector('.gtc-cursor')) return;
    var c = document.createElement('div');
    c.className = 'gtc-cursor';
    document.body.appendChild(c);
    var x = 0, y = 0, cx = 0, cy = 0;
    window.addEventListener('mousemove', function (e) { x = e.clientX; y = e.clientY; c.classList.add('is-on'); });
    (function f() { requestAnimationFrame(f); cx += (x - cx) * 0.18; cy += (y - cy) * 0.18; c.style.transform = 'translate3d(' + cx + 'px,' + cy + 'px,0)'; })();
    document.addEventListener('mouseover', function (e) {
      c.classList.toggle('is-hover', !!e.target.closest('a, button, .gtc-tilt, .gtc-hero__thumb, .gtc-zoom-stage'));
    });
  }

  /* ---------- Botones magnéticos ---------- */
  function initMagnetic() {
    if (!finePointer || reduceMotion) return;
    document.querySelectorAll('.gtc-magnetic, .gtc-btn').forEach(function (b) {
      var el = b.classList.contains('elementor-widget-button') ? b.querySelector('.elementor-button') : b;
      if (!el || el.dataset.gtcMag) return;
      el.dataset.gtcMag = '1';
      el.addEventListener('mousemove', function (e) {
        var r = el.getBoundingClientRect();
        el.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * 0.22) + 'px,' + ((e.clientY - r.top - r.height / 2) * 0.3) + 'px)';
      });
      el.addEventListener('mouseleave', function () { el.style.transform = ''; });
    });
  }

  /* ---------- Parallax de elementos ---------- */
  function initParallax() {
    if (reduceMotion) return;
    var els = document.querySelectorAll('[data-gtc-speed], .gtc-parallax');
    if (!els.length) return;
    var tick = false;
    var run = function () {
      els.forEach(function (el) {
        var speed = parseFloat(el.getAttribute('data-gtc-speed')) || 0.15;
        var r = el.getBoundingClientRect();
        var off = (r.top + r.height / 2 - window.innerHeight / 2) * -speed;
        el.style.transform = 'translate3d(0,' + off.toFixed(1) + 'px,0)';
      });
      tick = false;
    };
    window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(run); } }, { passive: true });
    run();
  }

  function initAll() {
    initHeader();
    document.querySelectorAll('.gtc-hero').forEach(initHero);
    initReveal(); initTilt(); initMarquee(); initCursor(); initMagnetic(); initParallax();
    initProductGallery(); initQuotePrefill();
    document.querySelectorAll('.gtc-molecules').forEach(initParticles);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initAll);
  else initAll();

  // Soporte para el editor de Elementor (re-inicializa al editar el widget)
  window.addEventListener('elementor/frontend/init', function () {
    if (!window.elementorFrontend || !window.elementorFrontend.hooks) return;
    window.elementorFrontend.hooks.addAction('frontend/element_ready/gtc-slider-3d.default', function ($scope) {
      var el = $scope[0] && $scope[0].querySelector('.gtc-hero');
      if (el) { delete el.dataset.gtcReady; initHero(el); }
    });
    window.elementorFrontend.hooks.addAction('frontend/element_ready/global', function () {
      initReveal(); initTilt(); initMarquee();
      document.querySelectorAll('.gtc-molecules').forEach(initParticles);
    });
  });
})();
