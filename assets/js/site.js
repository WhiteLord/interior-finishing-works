/* МЕРА – small progressive enhancements. The site works without JS; this adds
   the mobile menu, the before/after slider, the cabinet toggle, gallery filters,
   the lightbox and reveal-on-scroll. */
(function () {
  'use strict';
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  /* Mobile menu */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('open', open);
    });
  }

  /* Before / after slider */
  $$('.compare').forEach(function (box) {
    var input = box.querySelector('input[type=range]');
    if (!input) return;
    var set = function () { box.style.setProperty('--pos', input.value + '%'); };
    input.addEventListener('input', set);
    set();
  });

  /* Assembled / exploded cabinet */
  $$('.exploded-visual').forEach(function (box) {
    $$('.seg button', box).forEach(function (btn) {
      btn.addEventListener('click', function () {
        box.dataset.state = btn.dataset.show;
        $$('.seg button', box).forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
      });
    });
  });

  /* Gallery filters */
  $$('.filters').forEach(function (bar) {
    var gallery = bar.nextElementSibling;
    $$('button', bar).forEach(function (btn) {
      btn.addEventListener('click', function () {
        var f = btn.dataset.filter;
        $$('button', bar).forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
        $$('[data-room]', gallery).forEach(function (item) { item.hidden = f !== 'all' && item.dataset.room !== f; });
      });
    });
  });

  /* Lightbox: any element with data-zoom="<image name>". Items with the same data-group are browsable. */
  var lb = document.getElementById('lightbox');
  if (lb && typeof lb.showModal === 'function') {
    var img = lb.querySelector('img'), cap = lb.querySelector('figcaption');
    var list = [], idx = 0;
    // data-base = site.baseurl, e.g. "/interior-finishing-works" on GitHub Pages, "" on a custom domain
    var base = document.body.dataset.base || '';
    var src = function (name) { return base + '/assets/images/' + name + '.webp'; };
    var show = function (i) {
      idx = (i + list.length) % list.length;
      var el = list[idx];
      img.src = src(el.dataset.zoom);
      img.alt = el.dataset.caption || '';
      cap.textContent = el.dataset.caption || '';
    };
    document.addEventListener('click', function (e) {
      var el = e.target.closest('[data-zoom]');
      if (!el) return;
      e.preventDefault();
      var g = el.dataset.group;
      list = g ? $$('[data-zoom][data-group="' + g + '"]').filter(function (x) { return !x.hidden; }) : [el];
      if (list.length > 1) lb.removeAttribute('data-single'); else lb.setAttribute('data-single', '');
      show(list.indexOf(el));
      lb.showModal();
    });
    lb.addEventListener('click', function (e) {
      var a = e.target.closest('[data-lb]');
      if (a) {
        if (a.dataset.lb === 'close') lb.close();
        if (a.dataset.lb === 'prev') show(idx - 1);
        if (a.dataset.lb === 'next') show(idx + 1);
      } else if (e.target === lb || e.target.tagName === 'FIGURE') {
        lb.close();
      }
    });
    document.addEventListener('keydown', function (e) {
      if (!lb.open || list.length < 2) return;
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
    lb.addEventListener('close', function () { img.src = ''; });
  }

  /* Reveal on scroll */
  if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var targets = $$('.section-head, .service-card, .step, .compare-item, .offer, .mosaic-item, .gallery-item, .drawing, .price-card, .faq-item');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    targets.forEach(function (t) { t.classList.add('reveal'); io.observe(t); });
  }
})();
