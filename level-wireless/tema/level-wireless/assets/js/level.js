/*!
 * Level Wireless — efectos motion
 * Slider panorámico 3D (Swiper creative), red de datos animada en canvas,
 * parallax 3D con el mouse, reveal on scroll, tarjetas tilt, cursor, botones magnéticos.
 */
(function () {
  'use strict';

  var doc = document.documentElement;
  doc.classList.add('lvw-js');
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- Header + barra de progreso de lectura ---------- */
  function initHeader() {
    var header = document.querySelector('.lvw-header');
    var bar = document.createElement('div');
    bar.className = 'lvw-scroll-progress';
    document.body.appendChild(bar);
    var floatEl = document.querySelector('.lvw-float');
    var onScroll = function () {
      var y = window.scrollY;
      if (header) header.classList.toggle('is-scrolled', y > 40);
      var max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')';
      if (floatEl) floatEl.classList.toggle('is-visible', y > window.innerHeight * 0.6);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });

    if (!header) return;
    var burger = header.querySelector('.lvw-burger');
    if (burger) {
      burger.addEventListener('click', function () {
        var open = document.body.classList.toggle('lvw-menu-open');
        burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      header.querySelectorAll('.lvw-nav a').forEach(function (a) {
        a.addEventListener('click', function () {
          document.body.classList.remove('lvw-menu-open');
          burger.setAttribute('aria-expanded', 'false');
        });
      });
    }
  }

  /* ---------- Dividir títulos en letras ---------- */
  function splitChars(el) {
    if (!el || el.dataset.lvwSplit) return;
    el.dataset.lvwSplit = '1';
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
              s.className = 'lvw-char';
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
    el.querySelectorAll('.lvw-char').forEach(function (c, i) {
      c.style.transitionDelay = (0.25 + i * 0.024).toFixed(3) + 's';
    });
  }

  /* ---------- Red de datos animada (nodos + enlaces + pulsos) ---------- */
  function initNetwork(canvas, opts) {
    if (!canvas || reduceMotion) return;
    opts = opts || {};
    var ctx = canvas.getContext('2d');
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var w, h, nodes = [], pulses = [];
    var mouse = { x: -9999, y: -9999 };
    var linkDist = opts.dist || 150;
    var resize = function () {
      w = canvas.offsetWidth; h = canvas.offsetHeight;
      canvas.width = w * dpr; canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    resize();
    window.addEventListener('resize', resize);
    var count = Math.min(opts.max || 70, Math.floor((w * h) / 16000));
    for (var i = 0; i < count; i++) {
      nodes.push({ x: Math.random() * w, y: Math.random() * h, vx: (Math.random() - 0.5) * 0.35, vy: (Math.random() - 0.5) * 0.35, r: Math.random() * 1.6 + 0.8 });
    }
    var host = canvas.parentElement;
    if (finePointer && host) {
      host.addEventListener('mousemove', function (e) {
        var r = canvas.getBoundingClientRect();
        mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top;
      });
      host.addEventListener('mouseleave', function () { mouse.x = -9999; mouse.y = -9999; });
    }
    var visible = true;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(canvas);
    }
    var frame = 0;
    (function loop() {
      requestAnimationFrame(loop);
      if (!visible) return;
      frame++;
      ctx.clearRect(0, 0, w, h);
      var i, j, a, b, dx, dy, d;
      for (i = 0; i < nodes.length; i++) {
        a = nodes[i];
        a.x += a.vx; a.y += a.vy;
        if (a.x < 0 || a.x > w) a.vx *= -1;
        if (a.y < 0 || a.y > h) a.vy *= -1;
        dx = a.x - mouse.x; dy = a.y - mouse.y; d = Math.sqrt(dx * dx + dy * dy);
        if (d < 120) { a.x += dx / d * 0.8; a.y += dy / d * 0.8; }
      }
      for (i = 0; i < nodes.length; i++) {
        a = nodes[i];
        for (j = i + 1; j < nodes.length; j++) {
          b = nodes[j];
          dx = a.x - b.x; dy = a.y - b.y; d = Math.sqrt(dx * dx + dy * dy);
          if (d < linkDist) {
            var al = (1 - d / linkDist) * 0.5;
            var g = ctx.createLinearGradient(a.x, a.y, b.x, b.y);
            g.addColorStop(0, 'rgba(0,208,252,' + al + ')');
            g.addColorStop(1, 'rgba(139,92,246,' + al + ')');
            ctx.strokeStyle = g; ctx.lineWidth = 0.8;
            ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
            if (frame % 90 === 0 && Math.random() < 0.04 && pulses.length < 18) pulses.push({ a: a, b: b, t: 0 });
          }
        }
        ctx.fillStyle = 'rgba(160,230,255,.9)';
        ctx.beginPath(); ctx.arc(a.x, a.y, a.r, 0, Math.PI * 2); ctx.fill();
      }
      // Pulsos de datos viajando por los enlaces
      for (i = pulses.length - 1; i >= 0; i--) {
        var p = pulses[i];
        p.t += 0.018;
        if (p.t >= 1) { pulses.splice(i, 1); continue; }
        var px = p.a.x + (p.b.x - p.a.x) * p.t, py = p.a.y + (p.b.y - p.a.y) * p.t;
        var rg = ctx.createRadialGradient(px, py, 0, px, py, 8);
        rg.addColorStop(0, 'rgba(255,255,255,.95)'); rg.addColorStop(0.4, 'rgba(0,208,252,.7)'); rg.addColorStop(1, 'rgba(0,208,252,0)');
        ctx.fillStyle = rg; ctx.beginPath(); ctx.arc(px, py, 8, 0, Math.PI * 2); ctx.fill();
      }
    })();
  }

  /* ---------- Slider panorámico 3D ---------- */
  function initHero(root) {
    if (!root || root.dataset.lvwReady || typeof window.Swiper === 'undefined') return;
    root.dataset.lvwReady = '1';
    var el = root.querySelector('.swiper');
    var delay = parseInt(root.getAttribute('data-delay'), 10) || 7000;
    var countEl = root.querySelector('.lvw-hero__count b');
    var bar = root.querySelector('.lvw-hero__progress i');
    var thumbs = root.querySelectorAll('.lvw-hero__thumb');

    root.querySelectorAll('.lvw-hero__title').forEach(splitChars);

    var swiper = new window.Swiper(el, {
      loop: true,
      speed: reduceMotion ? 0 : 1600,
      grabCursor: true,
      keyboard: { enabled: true },
      effect: 'creative',
      creativeEffect: {
        limitProgress: 2,
        perspective: true,
        prev: { translate: ['-40%', 0, -700], rotate: [0, 42, 0], opacity: 0.15, shadow: true },
        next: { translate: ['100%', 0, -250], rotate: [0, -42, 0], shadow: true }
      },
      autoplay: reduceMotion ? false : { delay: delay, disableOnInteraction: false },
      a11y: { enabled: true, prevSlideMessage: 'Anterior', nextSlideMessage: 'Siguiente' },
      navigation: { prevEl: root.querySelector('.lvw-hero__arrow--prev'), nextEl: root.querySelector('.lvw-hero__arrow--next') },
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
    thumbs.forEach(function (t, i) { t.addEventListener('click', function () { swiper.slideToLoop(i); }); });
    if (thumbs[0]) thumbs[0].classList.add('is-active');

    // Parallax 3D con el mouse: fondo y texto se mueven en capas distintas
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
        var depth = active.querySelector('.lvw-hero__depth');
        var content = active.querySelector('.lvw-hero__content-inner');
        if (depth) depth.style.transform = 'rotateY(' + (rx * 6) + 'deg) rotateX(' + (-ry * 4) + 'deg) translate3d(' + (-rx * 34) + 'px,' + (-ry * 22) + 'px,0)';
        if (content) content.style.transform = 'translate3d(' + (rx * 26) + 'px,' + (ry * 16) + 'px,0)';
      })();
    }
    initNetwork(root.querySelector('.lvw-hero__network'), { max: 80, dist: 160 });
  }

  /* ---------- Secciones con red de fondo (.lvw-net) ---------- */
  function initNetSections() {
    document.querySelectorAll('.lvw-net').forEach(function (sec) {
      if (sec.querySelector(':scope > .lvw-net__canvas')) return;
      var c = document.createElement('canvas');
      c.className = 'lvw-net__canvas';
      c.setAttribute('aria-hidden', 'true');
      sec.insertBefore(c, sec.firstChild);
      initNetwork(c, { max: 50, dist: 140 });
    });
  }

  /* ---------- Reveal on scroll ---------- */
  function initReveal() {
    var els = document.querySelectorAll('.lvw-reveal, .lvw-reveal-left, .lvw-reveal-right, .lvw-reveal-3d, .lvw-zoom-in, .lvw-stagger, .lvw-mask-reveal');
    if (!('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('is-inview'); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-inview'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -50px 0px' });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------- Tarjetas 3D tilt con brillo ---------- */
  function initTilt() {
    if (!finePointer || reduceMotion) return;
    document.querySelectorAll('.lvw-tilt').forEach(function (card) {
      if (card.dataset.lvwTilt) return;
      card.dataset.lvwTilt = '1';
      var glare = document.createElement('span');
      glare.className = 'lvw-glare';
      card.appendChild(glare);
      var max = parseFloat(card.getAttribute('data-tilt')) || 9;
      card.addEventListener('mousemove', function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        card.style.transform = 'perspective(1000px) rotateY(' + ((x - 0.5) * max) + 'deg) rotateX(' + ((0.5 - y) * max) + 'deg) translateY(-6px)';
        card.style.setProperty('--gx', (x * 100) + '%');
        card.style.setProperty('--gy', (y * 100) + '%');
      });
      card.addEventListener('mouseleave', function () { card.style.transform = ''; });
    });
  }

  /* ---------- Marquesina continua ---------- */
  function initMarquee() {
    document.querySelectorAll('.lvw-marquee__track').forEach(function (track) {
      if (track.dataset.lvwDup) return;
      track.dataset.lvwDup = '1';
      track.innerHTML += track.innerHTML;
    });
  }

  /* ---------- Contadores (respaldo si no es el widget de Elementor) ---------- */
  function initCounters() {
    var els = document.querySelectorAll('[data-lvw-count]');
    if (!els.length || !('IntersectionObserver' in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        io.unobserve(en.target);
        var el = en.target, end = parseFloat(el.getAttribute('data-lvw-count')), dec = (String(end).split('.')[1] || '').length, t0 = null;
        (function step(ts) {
          if (!t0) t0 = ts;
          var p = Math.min((ts - t0) / 2000, 1), v = end * (1 - Math.pow(1 - p, 3));
          el.textContent = v.toFixed(dec);
          if (p < 1) requestAnimationFrame(step);
        })(performance.now());
      });
    }, { threshold: 0.4 });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------- Cursor luminoso ---------- */
  function initCursor() {
    if (!finePointer || reduceMotion || document.querySelector('.lvw-cursor')) return;
    var c = document.createElement('div');
    c.className = 'lvw-cursor';
    document.body.appendChild(c);
    var x = 0, y = 0, cx = 0, cy = 0;
    window.addEventListener('mousemove', function (e) { x = e.clientX; y = e.clientY; c.classList.add('is-on'); });
    (function f() { requestAnimationFrame(f); cx += (x - cx) * 0.2; cy += (y - cy) * 0.2; c.style.transform = 'translate3d(' + cx + 'px,' + cy + 'px,0)'; })();
    document.addEventListener('mouseover', function (e) {
      c.classList.toggle('is-hover', !!e.target.closest('a, button, .lvw-tilt, .lvw-hero__thumb'));
    });
  }

  /* ---------- Botones magnéticos ---------- */
  function initMagnetic() {
    if (!finePointer || reduceMotion) return;
    document.querySelectorAll('.lvw-btn, .lvw-btnw .elementor-button').forEach(function (el) {
      if (el.dataset.lvwMag) return;
      el.dataset.lvwMag = '1';
      el.addEventListener('mousemove', function (e) {
        var r = el.getBoundingClientRect();
        el.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * 0.2) + 'px,' + ((e.clientY - r.top - r.height / 2) * 0.3 - 3) + 'px)';
      });
      el.addEventListener('mouseleave', function () { el.style.transform = ''; });
    });
  }

  /* ---------- Parallax de elementos ---------- */
  function initParallax() {
    if (reduceMotion) return;
    var els = document.querySelectorAll('[data-lvw-speed], .lvw-parallax');
    if (!els.length) return;
    var tick = false;
    var run = function () {
      els.forEach(function (el) {
        var speed = parseFloat(el.getAttribute('data-lvw-speed')) || 0.12;
        var r = el.getBoundingClientRect();
        var off = (r.top + r.height / 2 - window.innerHeight / 2) * -speed;
        el.style.transform = 'translate3d(0,' + off.toFixed(1) + 'px,0)';
      });
      tick = false;
    };
    window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(run); } }, { passive: true });
    run();
  }

  /* ---------- Carrusel de servicios ---------- */
  function initSvcCarousel(root) {
    if (!root || root.dataset.lvwReady || typeof window.Swiper === 'undefined') return;
    root.dataset.lvwReady = '1';
    new window.Swiper(root.querySelector('.swiper'), {
      loop: true,
      speed: reduceMotion ? 0 : 750,
      grabCursor: true,
      slidesPerView: 1,
      spaceBetween: 16,
      keyboard: { enabled: true, onlyInViewport: true },
      autoplay: reduceMotion ? false : { delay: 4200, disableOnInteraction: false, pauseOnMouseEnter: true },
      navigation: { prevEl: root.querySelector('.lvw-svc-carousel__prev'), nextEl: root.querySelector('.lvw-svc-carousel__next') },
      pagination: { el: root.querySelector('.lvw-svc-carousel__progress'), type: 'progressbar' },
      breakpoints: { 640: { slidesPerView: 2, spaceBetween: 20 }, 1024: { slidesPerView: 3, spaceBetween: 24 } }
    });
  }

  // Anti-spam: campo trampa + marca de JavaScript + tiempo de llenado + desafío de seguridad
  // (pregunta visible y prueba de trabajo invisible). Todo lo valida inc/antispam.php.
  var lvwT0 = Date.now();
  var lvwCfg = window.lvwAntispam || null; // En la vista previa estática no existe: el desafío es de demostración.
  function lvwHidden(form, name, value) {
    var i = form.querySelector('input[name="' + name + '"]');
    if (!i) { i = document.createElement('input'); i.type = 'hidden'; i.name = name; form.appendChild(i); }
    i.value = value;
  }
  function lvwCapBox(form) {
    var box = form.querySelector('.lvw-cap');
    if (box) return box;
    box = document.createElement('div');
    box.className = 'elementor-field-group elementor-column elementor-col-100 elementor-field-required lvw-cap';
    box.innerHTML =
      '<label class="elementor-field-label" for="form-field-lvw_cap">Verificación de seguridad: <span class="lvw-cap__q">cargando…</span></label>' +
      '<div class="lvw-cap__row">' +
        '<input type="text" inputmode="numeric" autocomplete="off" maxlength="3" name="lvw_cap" id="form-field-lvw_cap" class="elementor-field elementor-size-md elementor-field-textual" placeholder="Tu respuesta" required aria-required="true">' +
        '<button type="button" class="lvw-cap__new" aria-label="Cambiar la pregunta" title="Cambiar la pregunta"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a9 9 0 1 1-2.64-6.36"/><path d="M21 4v5h-5"/></svg></button>' +
      '</div>' +
      '<p class="lvw-cap__status" aria-live="polite"><span class="lvw-cap__dot"></span><span class="lvw-cap__txt">Comprobando tu navegador…</span></p>' +
      '<input type="hidden" name="lvw_cap_token" value=""><input type="hidden" name="lvw_pow" value="">';
    var wrap = form.querySelector('.elementor-form-fields-wrapper') || form;
    var before = wrap.querySelector('.elementor-field-type-acceptance') || wrap.querySelector('.elementor-field-type-submit');
    wrap.insertBefore(box, before || null);
    box.querySelector('.lvw-cap__new').addEventListener('click', function () { lvwCapLoad(form); });
    return box;
  }
  function lvwCapStatus(box, state, txt) {
    box.setAttribute('data-state', state);
    box.querySelector('.lvw-cap__txt').textContent = txt;
  }
  function lvwHex(buf) {
    var b = new Uint8Array(buf), h = '';
    for (var i = 0; i < b.length; i++) h += (b[i] < 16 ? '0' : '') + b[i].toString(16);
    return h;
  }
  function lvwZeroBits(buf) {
    var b = new Uint8Array(buf), n = 0;
    for (var i = 0; i < b.length; i++) {
      if (b[i] === 0) { n += 8; continue; }
      for (var m = 0x80; m && !(b[i] & m); m >>= 1) n++;
      break;
    }
    return n;
  }
  // Prueba de trabajo: busca un número cuyo SHA-256 (con el id del desafío) empiece con N bits en cero.
  function lvwPow(id, bits) {
    if (!window.crypto || !crypto.subtle || !window.TextEncoder) return Promise.resolve('');
    var enc = new TextEncoder(), n = 0, BATCH = 256;
    function round() {
      var jobs = [];
      for (var k = 0; k < BATCH; k++) jobs.push(crypto.subtle.digest('SHA-256', enc.encode(id + ':' + (n + k))));
      return Promise.all(jobs).then(function (res) {
        for (var k = 0; k < res.length; k++) if (lvwZeroBits(res[k]) >= bits) return String(n + k);
        n += BATCH;
        return n > 4000000 ? '' : round();
      });
    }
    return round();
  }
  function lvwCapLoad(form) {
    var box = lvwCapBox(form);
    var seq = (form._lvwCapSeq = (form._lvwCapSeq || 0) + 1);
    var input = box.querySelector('input[name="lvw_cap"]');
    input.value = '';
    box.querySelector('input[name="lvw_cap_token"]').value = '';
    box.querySelector('input[name="lvw_pow"]').value = '';
    lvwCapStatus(box, 'busy', 'Comprobando tu navegador…');
    var got;
    if (lvwCfg && lvwCfg.ajax) {
      got = fetch(lvwCfg.ajax + '?action=lvw_challenge&_=' + Date.now(), { credentials: 'same-origin', cache: 'no-store' })
        .then(function (r) { return r.json(); })
        .then(function (j) { if (!j || !j.success) throw new Error('desafío'); return j.data; });
    } else {
      var a = 2 + Math.floor(Math.random() * 8), b = 1 + Math.floor(Math.random() * 9);
      got = Promise.resolve({ q: '¿Cuánto es ' + a + ' más ' + b + '?', token: 'demo' + Math.random().toString(36).slice(2) + '.0.0', bits: 12 });
    }
    form._lvwCapReady = got.then(function (d) {
      if (seq !== form._lvwCapSeq) return;
      box.querySelector('.lvw-cap__q').textContent = d.q;
      box.querySelector('input[name="lvw_cap_token"]').value = d.token;
      return lvwPow(d.token.split('.')[0], d.bits || 14).then(function (nonce) {
        if (seq !== form._lvwCapSeq) return;
        box.querySelector('input[name="lvw_pow"]').value = nonce;
        lvwCapStatus(box, 'ok', nonce ? 'Navegador verificado' : 'Responde la pregunta para continuar');
      });
    }).catch(function () {
      if (seq !== form._lvwCapSeq) return;
      box.querySelector('.lvw-cap__q').textContent = 'no se pudo cargar';
      lvwCapStatus(box, 'error', 'No se pudo cargar la verificación. Toca el botón para reintentar o escríbenos por WhatsApp.');
    });
    return form._lvwCapReady;
  }
  function lvwCapEnsure(form) {
    if (!form._lvwCapReady) lvwCapLoad(form);
    return form._lvwCapReady;
  }
  function initAntiSpam() {
    document.querySelectorAll('form.elementor-form').forEach(function (form) {
      if (form.querySelector('.lvw-hp')) return;
      var w = document.createElement('div');
      w.className = 'lvw-hp'; w.setAttribute('aria-hidden', 'true');
      w.style.cssText = 'position:absolute!important;left:-9999px!important;width:1px;height:1px;overflow:hidden';
      w.innerHTML = '<label>Sitio web<input type="text" name="lvw_web" tabindex="-1" autocomplete="off" value=""></label>';
      form.appendChild(w);
      lvwCapBox(form);
      // El desafío se pide cuando el formulario se ve en pantalla o cuando la persona empieza a escribir.
      if ('IntersectionObserver' in window) {
        var io = new IntersectionObserver(function (en) {
          if (en[0].isIntersecting) { io.disconnect(); lvwCapEnsure(form); }
        }, { rootMargin: '300px' });
        io.observe(form);
      } else {
        lvwCapEnsure(form);
      }
      // Tras cada envío (bien o mal) el desafío ya se usó: se pide uno nuevo.
      if (window.jQuery) {
        window.jQuery(form).on('submit_success error', function () { setTimeout(function () { lvwCapLoad(form); }, 50); });
      }
    });
  }
  document.addEventListener('focusin', function (e) {
    var form = e.target && e.target.closest && e.target.closest('form.elementor-form');
    if (form && form.querySelector('.lvw-cap')) lvwCapEnsure(form);
  });
  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!form || !form.classList || !form.classList.contains('elementor-form')) return;
    lvwHidden(form, 'lvw_js', '1');
    lvwHidden(form, 'lvw_t', ((Date.now() - lvwT0) / 1000).toFixed(1));
    var box = form.querySelector('.lvw-cap');
    if (!box || !lvwCfg) return;
    // Si la comprobación del navegador aún no termina, se espera y se reenvía solo.
    if (box.getAttribute('data-state') === 'busy') {
      e.preventDefault(); e.stopImmediatePropagation();
      lvwCapStatus(box, 'busy', 'Terminando la comprobación… se enviará en un momento.');
      lvwCapEnsure(form).then(function () {
        if (box.getAttribute('data-state') !== 'ok') return;
        if (form.requestSubmit) form.requestSubmit(); else form.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true }));
      });
    }
  }, true);

  function initAll() {
    initAntiSpam();
    initHeader();
    document.querySelectorAll('.lvw-hero').forEach(initHero);
    document.querySelectorAll('.lvw-svc-carousel').forEach(initSvcCarousel);
    initNetSections(); initReveal(); initTilt(); initMarquee(); initCounters(); initCursor(); initMagnetic(); initParallax();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initAll);
  else initAll();

  // Soporte para el editor de Elementor (re-inicializa al editar el widget)
  window.addEventListener('elementor/frontend/init', function () {
    if (!window.elementorFrontend || !window.elementorFrontend.hooks) return;
    window.elementorFrontend.hooks.addAction('frontend/element_ready/lvw-slider-3d.default', function ($scope) {
      var el = $scope[0] && $scope[0].querySelector('.lvw-hero');
      if (el) { delete el.dataset.lvwReady; initHero(el); }
    });
    window.elementorFrontend.hooks.addAction('frontend/element_ready/global', function () {
      initReveal(); initTilt(); initMarquee(); initNetSections();
      document.querySelectorAll('.lvw-svc-carousel').forEach(initSvcCarousel);
    });
  });
})();
