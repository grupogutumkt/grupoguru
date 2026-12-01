/* Vista previa multipágina: idioma ES/EN (en WordPress lo hace Polylang), contadores,
   galería con lightbox y formularios de demostración. */
(function () {
  'use strict';
  var KEY = 'mct-lang';
  var nodes = Array.prototype.slice.call(document.querySelectorAll('[data-en]'));
  nodes.forEach(function (n) { n.setAttribute('data-es', n.innerHTML); });
  var attrNodes = Array.prototype.slice.call(document.querySelectorAll('[data-en-attr]'));
  var titleEs = document.title, titleEn = document.documentElement.getAttribute('data-title-en') || titleEs;

  function split(el) {
    if (el.dataset.mctSplit) return;
    el.dataset.mctSplit = '1';
    var i = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (c) {
        if (c.nodeType === 3) {
          var f = document.createDocumentFragment();
          c.textContent.split(/(\s+)/).forEach(function (w) {
            if (!w) return;
            if (/^\s+$/.test(w)) { f.appendChild(document.createTextNode(' ')); return; }
            var s = document.createElement('span'); s.style.display = 'inline-block'; s.style.whiteSpace = 'nowrap';
            Array.prototype.forEach.call(w, function (ch) {
              var x = document.createElement('span'); x.className = 'mct-char'; x.textContent = ch;
              x.style.transitionDelay = (0.25 + (i++) * 0.028).toFixed(3) + 's'; s.appendChild(x);
            });
            f.appendChild(s);
          });
          c.parentNode.replaceChild(f, c);
        } else if (c.nodeType === 1) walk(c);
      });
    })(el);
  }

  function setLang(l, initial) {
    try { localStorage.setItem(KEY, l); } catch (e) {}
    document.documentElement.lang = l;
    document.title = l === 'en' ? titleEn : titleEs;
    nodes.forEach(function (n) {
      n.innerHTML = n.getAttribute(l === 'en' ? 'data-en' : 'data-es');
      if (n.classList.contains('mct-hero__title')) delete n.dataset.mctSplit;
    });
    attrNodes.forEach(function (n) {
      n.getAttribute('data-en-attr').split(';').forEach(function (pair) {
        var p = pair.split('|'); if (p.length < 2) return;
        if (!n.hasAttribute('data-es-' + p[0])) n.setAttribute('data-es-' + p[0], n.getAttribute(p[0]) || '');
        n.setAttribute(p[0], l === 'en' ? p[1] : n.getAttribute('data-es-' + p[0]));
      });
    });
    document.querySelectorAll('[data-only]').forEach(function (b) { b.hidden = b.getAttribute('data-only') !== l; });
    document.querySelectorAll('.mct-lang a').forEach(function (a) { a.classList.toggle('is-current', a.dataset.lang === l); });
    if (!initial) document.querySelectorAll('.mct-hero__title').forEach(split);
  }

  document.querySelectorAll('.mct-lang a').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); setLang(a.dataset.lang); });
  });
  var saved = 'es';
  try { saved = localStorage.getItem(KEY) || 'es'; } catch (e) {}
  setLang(saved, true);

  // Contadores
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) {
        if (!e.isIntersecting) return;
        io.unobserve(e.target);
        var el = e.target, end = +el.dataset.count, suf = el.dataset.suffix || '', t0 = performance.now();
        (function f(t) { var p = Math.min(1, (t - t0) / 2000); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + suf; if (p < 1) requestAnimationFrame(f); })(t0);
      });
    }, { threshold: .5 });
    document.querySelectorAll('[data-count]').forEach(function (c) { io.observe(c); });
  }

  // Lightbox
  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-lightbox]');
    if (!a) return;
    e.preventDefault();
    var box = document.createElement('div');
    box.className = 'pv-lightbox';
    box.setAttribute('role', 'dialog');
    box.innerHTML = '<button type="button" aria-label="Cerrar">✕</button><figure style="margin:0"><img alt=""><p></p></figure>';
    box.querySelector('img').src = a.getAttribute('href');
    box.querySelector('img').alt = a.getAttribute('data-caption') || '';
    box.querySelector('p').textContent = (a.querySelector('span') || {}).textContent || '';
    var close = function () { box.remove(); document.removeEventListener('keydown', esc); };
    var esc = function (ev) { if (ev.key === 'Escape') close(); };
    box.addEventListener('click', function (ev) { if (ev.target === box || ev.target.tagName === 'BUTTON') close(); });
    document.addEventListener('keydown', esc);
    document.body.appendChild(box);
    box.querySelector('button').focus();
  });

  // Formularios (demostración: en WordPress los envía Elementor Pro)
  document.querySelectorAll('form.pv-form').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = f.querySelector('.pv-ok');
      if (!ok) { ok = document.createElement('p'); ok.className = 'pv-ok'; f.appendChild(ok); }
      ok.textContent = document.documentElement.lang === 'en'
        ? 'Preview only: in WordPress this form sends an email to the museum.'
        : 'Solo vista previa: en WordPress este formulario envía un correo al museo.';
    });
  });
})();
