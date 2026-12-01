/*!
 * Museo de Cera Tijuana — efectos motion
 * Slider panorámico 3D (Swiper), parallax con mouse, partículas doradas,
 * reveal on scroll, tarjetas 3D tilt, efecto linterna, cursor reflector.
 */
(function () {
  'use strict';

  var doc = document.documentElement;
  doc.classList.add('mct-js');
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- Header ---------- */
  function initHeader() {
    var header = document.querySelector('.mct-header');
    if (!header) return;
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 40); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });

    var burger = header.querySelector('.mct-burger');
    if (burger) {
      burger.addEventListener('click', function () {
        var open = document.body.classList.toggle('mct-menu-open');
        burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      header.querySelectorAll('.mct-nav a').forEach(function (a) {
        a.addEventListener('click', function () {
          document.body.classList.remove('mct-menu-open');
          burger.setAttribute('aria-expanded', 'false');
        });
      });
    }
  }

  /* ---------- Dividir títulos en letras ---------- */
  function splitChars(el) {
    if (!el || el.dataset.mctSplit) return;
    el.dataset.mctSplit = '1';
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
              s.className = 'mct-char';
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
    el.querySelectorAll('.mct-char').forEach(function (c, i) {
      c.style.transitionDelay = (0.25 + i * 0.028).toFixed(3) + 's';
    });
  }

  /* ---------- Partículas doradas (polvo de luz) ---------- */
  function initParticles(canvas) {
    if (!canvas || reduceMotion) return;
    var ctx = canvas.getContext('2d');
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var w, h, parts = [];
    var resize = function () {
      w = canvas.offsetWidth; h = canvas.offsetHeight;
      canvas.width = w * dpr; canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    resize();
    window.addEventListener('resize', resize);
    var count = Math.min(90, Math.floor(w / 16));
    for (var i = 0; i < count; i++) {
      parts.push({
        x: Math.random() * w, y: Math.random() * h,
        r: Math.random() * 1.8 + 0.3,
        vy: -(Math.random() * 0.35 + 0.08), vx: (Math.random() - 0.5) * 0.2,
        a: Math.random() * 0.6 + 0.15, t: Math.random() * Math.PI * 2
      });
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
        p.t += 0.02; p.x += p.vx + Math.sin(p.t) * 0.15; p.y += p.vy;
        if (p.y < -10) { p.y = h + 10; p.x = Math.random() * w; }
        var g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r * 4);
        g.addColorStop(0, 'rgba(255,226,160,' + (p.a * (0.6 + Math.sin(p.t) * 0.4)) + ')');
        g.addColorStop(1, 'rgba(255,226,160,0)');
        ctx.fillStyle = g;
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 4, 0, Math.PI * 2); ctx.fill();
      }
    })();
  }

  /* ---------- Slider panorámico 3D ---------- */
  function initHero(root) {
    if (!root || root.dataset.mctReady || typeof window.Swiper === 'undefined') return;
    root.dataset.mctReady = '1';
    var el = root.querySelector('.swiper');
    var delay = parseInt(root.getAttribute('data-delay'), 10) || 7000;
    var countEl = root.querySelector('.mct-hero__count b');
    var bar = root.querySelector('.mct-hero__progress i');
    var thumbs = root.querySelectorAll('.mct-hero__thumb');

    root.querySelectorAll('.mct-hero__title').forEach(splitChars);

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
      a11y: { enabled: true, prevSlideMessage: 'Anterior', nextSlideMessage: 'Siguiente' },
      navigation: { prevEl: root.querySelector('.mct-hero__arrow--prev'), nextEl: root.querySelector('.mct-hero__arrow--next') },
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
        var depth = active.querySelector('.mct-hero__depth');
        var content = active.querySelector('.mct-hero__content-inner');
        if (depth) depth.style.transform = 'rotateY(' + (rx * 5) + 'deg) rotateX(' + (-ry * 4) + 'deg) translate3d(' + (-rx * 30) + 'px,' + (-ry * 20) + 'px,0)';
        if (content) content.style.transform = 'translate3d(' + (rx * 24) + 'px,' + (ry * 16) + 'px,0)';
      })();
    }
    initParticles(root.querySelector('.mct-hero__particles'));
  }

  /* ---------- Reveal on scroll ---------- */
  function initReveal() {
    var els = document.querySelectorAll('.mct-reveal, .mct-reveal-left, .mct-reveal-right, .mct-reveal-3d, .mct-stagger, .mct-mask-reveal');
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
    document.querySelectorAll('.mct-tilt').forEach(function (card) {
      if (card.dataset.mctTilt) return;
      card.dataset.mctTilt = '1';
      var glare = document.createElement('span');
      glare.className = 'mct-glare';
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

  /* ---------- Efecto linterna (Mazmorra del Terror) ---------- */
  function initLinterna() {
    document.querySelectorAll('.mct-linterna').forEach(function (sec) {
      var set = function (x, y) { sec.style.setProperty('--lx', x + 'px'); sec.style.setProperty('--ly', y + 'px'); };
      var r0 = sec.getBoundingClientRect();
      set(r0.width * 0.5, r0.height * 0.5);
      if (finePointer) {
        sec.addEventListener('mousemove', function (e) {
          var r = sec.getBoundingClientRect();
          set(e.clientX - r.left, e.clientY - r.top);
        });
      } else if (!reduceMotion) {
        // En móvil la linterna "busca" sola por la escena
        var t = 0;
        (function wander() {
          requestAnimationFrame(wander);
          t += 0.008;
          var r = sec.getBoundingClientRect();
          set(r.width * (0.5 + Math.sin(t) * 0.35), r.height * (0.5 + Math.cos(t * 1.3) * 0.3));
        })();
      }
    });
  }

  /* ---------- Marquesina continua ---------- */
  function initMarquee() {
    document.querySelectorAll('.mct-marquee__track').forEach(function (track) {
      if (track.dataset.mctDup) return;
      track.dataset.mctDup = '1';
      track.innerHTML += track.innerHTML;
    });
  }

  /* ---------- Cursor reflector ---------- */
  function initCursor() {
    if (!finePointer || reduceMotion || document.querySelector('.mct-cursor')) return;
    var c = document.createElement('div');
    c.className = 'mct-cursor';
    document.body.appendChild(c);
    var x = 0, y = 0, cx = 0, cy = 0;
    window.addEventListener('mousemove', function (e) { x = e.clientX; y = e.clientY; c.classList.add('is-on'); });
    (function f() { requestAnimationFrame(f); cx += (x - cx) * 0.18; cy += (y - cy) * 0.18; c.style.transform = 'translate3d(' + cx + 'px,' + cy + 'px,0)'; })();
    document.addEventListener('mouseover', function (e) {
      c.classList.toggle('is-hover', !!e.target.closest('a, button, .mct-tilt, .mct-hero__thumb'));
    });
  }

  /* ---------- Botones magnéticos ---------- */
  function initMagnetic() {
    if (!finePointer || reduceMotion) return;
    document.querySelectorAll('.mct-magnetic, .mct-btn').forEach(function (b) {
      var el = b.classList.contains('elementor-widget-button') ? b.querySelector('.elementor-button') : b;
      if (!el || el.dataset.mctMag) return;
      el.dataset.mctMag = '1';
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
    var els = document.querySelectorAll('[data-mct-speed], .mct-parallax');
    if (!els.length) return;
    var tick = false;
    var run = function () {
      els.forEach(function (el) {
        var speed = parseFloat(el.getAttribute('data-mct-speed')) || 0.15;
        var r = el.getBoundingClientRect();
        var off = (r.top + r.height / 2 - window.innerHeight / 2) * -speed;
        el.style.transform = 'translate3d(0,' + off.toFixed(1) + 'px,0)';
      });
      tick = false;
    };
    window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(run); } }, { passive: true });
    run();
  }

  /* ---------- CTA flotante ---------- */
  function initFloatCta() {
    var cta = document.querySelector('.mct-float-cta');
    if (!cta) return;
    window.addEventListener('scroll', function () { cta.classList.toggle('is-visible', window.scrollY > window.innerHeight * 0.8); }, { passive: true });
  }

  function initAll() {
    initHeader();
    document.querySelectorAll('.mct-hero').forEach(initHero);
    initReveal(); initTilt(); initLinterna(); initMarquee(); initCursor(); initMagnetic(); initParallax(); initFloatCta();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initAll);
  else initAll();

  // Soporte para el editor de Elementor (re-inicializa al editar el widget)
  window.addEventListener('elementor/frontend/init', function () {
    if (!window.elementorFrontend || !window.elementorFrontend.hooks) return;
    window.elementorFrontend.hooks.addAction('frontend/element_ready/mct-slider-3d.default', function ($scope) {
      var el = $scope[0] && $scope[0].querySelector('.mct-hero');
      if (el) { delete el.dataset.mctReady; initHero(el); }
    });
    window.elementorFrontend.hooks.addAction('frontend/element_ready/global', function () {
      initReveal(); initTilt(); initMarquee(); initLinterna();
    });
  });
})();
