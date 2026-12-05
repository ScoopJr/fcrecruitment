// F1rst Contact Recruitment — site behaviour
(function () {
  var header = document.querySelector('.site-header');
  var burger = document.querySelector('.burger');
  function onScroll() { header && header.classList.toggle('scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  if (burger) burger.addEventListener('click', function () {
    var open = document.body.classList.toggle('nav-open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  document.querySelectorAll('.menu a').forEach(function (a) {
    a.addEventListener('click', function () { document.body.classList.remove('nav-open'); });
  });

  // Pre-select enquiry type from ?type=employer|candidate
  var params = new URLSearchParams(location.search);
  var t = params.get('type');
  if (t) { var r = document.getElementById('type-' + t); if (r) r.checked = true; }

  // Enquiry form: posts JSON to data-endpoint when set, otherwise opens an email to Ryan.
  var form = document.querySelector('form.enquiry');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var data = Object.fromEntries(new FormData(form).entries());
    var status = form.querySelector('.form-status');
    var endpoint = form.getAttribute('data-endpoint');
    if (endpoint) {
      status.textContent = 'Sending…';
      fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw 0; form.reset(); status.textContent = 'Thanks — Ryan will be in touch shortly.'; })
        .catch(function () { status.textContent = 'Something went wrong. Please email ryan@fcrecruitment.com.au.'; });
    } else {
      var subject = (data.type === 'candidate' ? 'Candidate enquiry' : 'Hiring enquiry') + ' — ' + (data.name || '');
      var body = 'Name: ' + (data.name || '') + '\nEmail: ' + (data.email || '') + '\nPhone: ' + (data.phone || '') +
        '\nCompany / role: ' + (data.company || '') + '\n\n' + (data.message || '');
      location.href = 'mailto:ryan@fcrecruitment.com.au?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
      status.textContent = 'Opening your email app…';
    }
  });
})();
