// F1rst Contact Recruitment — site behaviour
(function () {
  var root = document.documentElement;
  var header = document.querySelector('.site-header');
  var burger = document.querySelector('.burger');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header: transparent at the top, solid once you scroll (or while the mobile menu is open)
  var wasSolid = null;
  function setSolid() {
    if (!header) return;
    var solid = window.scrollY > 10 || document.body.classList.contains('nav-open');
    if (solid === wasSolid) return;
    header.classList.toggle('solid', solid);
    if (solid && wasSolid === false && !reduce) {
      header.classList.remove('settle'); void header.offsetWidth; header.classList.add('settle');
    }
    wasSolid = solid;
  }
  if (burger) burger.addEventListener('click', function () {
    var open = document.body.classList.toggle('nav-open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    setSolid();
  });
  document.querySelectorAll('.menu a').forEach(function (a) {
    a.addEventListener('click', function () { document.body.classList.remove('nav-open'); setSolid(); });
  });

  // ---- Reveal on scroll ----
  // Content is visible by default; animations only switch on once this script runs.
  // Uses scroll position (getBoundingClientRect) rather than IntersectionObserver,
  // plus a timer, so nothing can stay hidden on mobile browsers.
  var groups = [
    ['.section-head, .page-hero + section .prose > *, .fund-head', ''],
    ['.grid > .card, .grid > a.card', ''],
    ['.stat', 'rv-zoom'],
    ['.tgrid > .tcard', ''],
    ['.split > :first-child, .founder > :last-child, .contact-grid > :first-child', 'rv-left'],
    ['.split > :last-child, .founder > :first-child, .contact-grid > :last-child', 'rv-right'],
    ['.duo > .panel, .cta-band, .xp, .toc, .crow', ''],
    ['.regions > .region', 'rv-zoom'],
  ];
  var items = [];
  if (!reduce) {
    groups.forEach(function (g) {
      document.querySelectorAll(g[0]).forEach(function (el) {
        if (el.classList.contains('rv') || el.closest('.hero')) return;
        el.classList.add('rv');
        if (g[1]) el.classList.add(g[1]);
        var sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
        el.style.setProperty('--i', Math.min(sib, 5));
        items.push(el);
      });
    });
    root.classList.add('anim');
  }

  // ---- Count-up for stats ----
  var counters = Array.prototype.slice.call(document.querySelectorAll('[data-count]'));
  function runCount(el) {
    var target = +el.getAttribute('data-count'), suffix = el.getAttribute('data-suffix') || '';
    var from = target > 100 ? target - 25 : 0, t0 = null, dur = 1400;
    function step(t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(from + (target - from) * e) + suffix;
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  // ---- Fundamentals: highlight the step at the reading line ----
  var rails = Array.prototype.slice.call(document.querySelectorAll('.fund-rail'));

  function check() {
    var vh = window.innerHeight;
    for (var i = items.length - 1; i >= 0; i--) {
      var r = items[i].getBoundingClientRect();
      if (r.top < vh * 0.9 && r.bottom > 0) { items[i].classList.add('in'); items.splice(i, 1); }
    }
    for (var j = counters.length - 1; j >= 0; j--) {
      var c = counters[j].getBoundingClientRect();
      if (c.top < vh * 0.92) { if (!reduce) runCount(counters[j]); counters.splice(j, 1); }
    }
  }

  // ---- Fundamentals: scroll-linked, eased highlight ----
  // Each step gets a focus value (0..1) from its distance to the middle of the screen.
  // Values ease towards their target every frame, so chunky mouse-wheel steps still glide.
  var fx = rails.map(function (rail) {
    return { rail: rail, steps: Array.prototype.slice.call(rail.querySelectorAll('.fstep')).map(function (el) { return { el: el, f: 0, tf: 0, d: 0, td: 0 }; }), p: 0, tp: 0 };
  });
  var fxRunning = false;
  function fxTargets() {
    var vh = window.innerHeight, line = vh * 0.5, range = vh * 0.3, plateau = vh * 0.1;
    fx.forEach(function (r) {
      r.steps.forEach(function (s) {
        var b = s.el.getBoundingClientRect(), mid = b.top + Math.min(b.height, 160) / 2;
        var t = Math.max(0, Math.min(1, 1 - (Math.abs(mid - line) - plateau) / range));
        s.tf = t * t * (3 - 2 * t);
        s.td = Math.max(s.tf, Math.max(0, Math.min(1, (line - b.top) / 60)));
      });
      var rr = r.rail.getBoundingClientRect();
      r.tp = Math.max(0, Math.min(1, (line - rr.top) / rr.height));
    });
  }
  function fxFrame() {
    var moving = false, k = reduce ? 1 : 0.12;
    fx.forEach(function (r) {
      r.steps.forEach(function (s) {
        s.f += (s.tf - s.f) * k; s.d += (s.td - s.d) * k;
        if (Math.abs(s.tf - s.f) > 0.002 || Math.abs(s.td - s.d) > 0.002) moving = true; else { s.f = s.tf; s.d = s.td; }
        s.el.style.setProperty('--f', s.f.toFixed(4));
        s.el.style.setProperty('--d', s.d.toFixed(4));
      });
      r.p += (r.tp - r.p) * k;
      if (Math.abs(r.tp - r.p) > 0.001) moving = true; else r.p = r.tp;
      r.rail.style.setProperty('--p', r.p.toFixed(4));
    });
    fxRunning = moving;
    if (moving) requestAnimationFrame(fxFrame);
  }
  function fxUpdate() {
    if (!fx.length) return;
    fxTargets();
    if (!fxRunning) { fxRunning = true; requestAnimationFrame(fxFrame); }
  }

  // only the elements that use the scroll value get it, so scrolling doesn't restyle the whole page
  var para = Array.prototype.slice.call(document.querySelectorAll('.hero, .hero-art, .page-hero, .marquee-track'));
  var ticking = false;
  function onScroll() {
    setSolid();
    fxUpdate();
    if (!reduce) { var sy = Math.min(window.scrollY, 1400); for (var q = 0; q < para.length; q++) para[q].style.setProperty('--sy', sy); }
    if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; check(); }); }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  window.addEventListener('resize', fxUpdate);
  window.addEventListener('load', onScroll);
  setInterval(check, 400);
  onScroll();


  // ---- Mobile carousels: dots that follow the swipe ----
  document.querySelectorAll('.mcar').forEach(function (car) {
    var kids = Array.prototype.slice.call(car.children);
    if (kids.length < 2) return;
    var dots = document.createElement('div');
    dots.className = 'mcar-dots';
    kids.forEach(function (k, n) {
      var d = document.createElement('button');
      d.type = 'button';
      d.setAttribute('aria-label', 'Show item ' + (n + 1));
      d.addEventListener('click', function () { car.scrollTo({ left: k.offsetLeft - car.offsetLeft - 24, behavior: 'smooth' }); });
      dots.appendChild(d);
    });
    car.insertAdjacentElement('afterend', dots);
    var btns = dots.children, raf = 0;
    function sync() {
      raf = 0;
      var best = 0, min = Infinity, left = car.getBoundingClientRect().left + 24;
      kids.forEach(function (k, n) { var dx = Math.abs(k.getBoundingClientRect().left - left); if (dx < min) { min = dx; best = n; } });
      for (var i = 0; i < btns.length; i++) btns[i].classList.toggle('on', i === best);
    }
    car.addEventListener('scroll', function () { if (!raf) raf = requestAnimationFrame(sync); }, { passive: true });
    sync();
  });

  // Pre-select enquiry type from ?type=employer|candidate
  var t = new URLSearchParams(location.search).get('type');
  if (t) { var rb = document.getElementById('type-' + t); if (rb) rb.checked = true; }

  // ---- Enquiry form: sends to the shared site-leads backend, which emails Ryan ----
  var form = document.querySelector('form.enquiry');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var data = Object.fromEntries(new FormData(form).entries());
    var status = form.querySelector('.form-status');
    var btn = form.querySelector('button[type=submit]');
    if (!data.name || !data.email || !data.phone) { status.textContent = 'Please add your name, email and phone.'; return; }
    if (!form.querySelector('#f-email').checkValidity()) { status.textContent = 'Please check your email address.'; return; }
    var lines = [
      'Enquiry type: ' + (data.type === 'candidate' ? 'Looking for a role' : 'Hiring'),
      'Company / current role: ' + (data.company || '-'),
      'Area: ' + (data.area || '-'),
      '',
      data.message || ''
    ];
    btn.disabled = true; status.textContent = 'Sending…';
    fetch(form.getAttribute('data-endpoint'), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        client_slug: form.getAttribute('data-slug'),
        enquiry_type: 'enquiry',
        name: data.name, email: data.email, phone: data.phone,
        message: lines.join('\n'),
        website: data.website || ''
      })
    })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.success) throw 0; }); })
      .then(function () { form.reset(); status.textContent = 'Thank you — your enquiry has been sent. Ryan will be in touch shortly.'; })
      .catch(function () { status.textContent = 'Sorry, something went wrong. Please call Ryan on 0430 306 679 or email ryan@fcrecruitment.com.au.'; })
      .then(function () { btn.disabled = false; });
  });
})();
