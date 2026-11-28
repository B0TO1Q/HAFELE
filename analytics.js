/* Google Analytics 4 (G-59WLMYDST0) for hafelelandscaping.com.
   Loads after the page has finished loading, so it never slows the first view.
   Also records the actions that matter to the business:
   estimate requests, call taps, text taps and email taps, each also sent as
   generate_lead, plus the steps of the estimate form (estimate_start, estimate_details). */
(function () {
  var ID = 'G-59WLMYDST0';
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date());
  gtag('config', ID);

  function load() {
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
    document.head.appendChild(s);
  }
  function later() { (window.requestIdleCallback || function (f) { setTimeout(f, 200); })(load, {timeout: 3000}); }
  if (document.readyState === 'complete') later(); else addEventListener('load', later);

  // Every lead also sends Google's standard generate_lead event, which fills the
  // Analytics "Generate leads" reports (Overview, Lead acquisition, Landing page).
  var LEADS = {
    estimate_request: 'Estimate form',
    phone_call_click: 'Phone call',
    text_click: 'Text message',
    estimate_request_email: 'Estimate by email',
    email_click: 'Email'
  };
  window.hafTrack = function (name, params) {
    params = params || {};
    gtag('event', name, params);
    if (LEADS[name]) {
      var p = {lead_source: LEADS[name]};
      for (var k in params) p[k] = params[k];
      gtag('event', 'generate_lead', p);
    }
  };

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href') || '', inBook = !!a.closest('#book');
    var where = {link_location: a.closest('footer') ? 'footer' : a.closest('header') ? 'header' : inBook ? 'estimate form' : 'page'};
    if (/^tel:/i.test(h)) hafTrack('phone_call_click', where);
    else if (/^sms:/i.test(h)) hafTrack(inBook ? 'estimate_request_retry' : 'text_click', where);
    else if (/^mailto:/i.test(h)) hafTrack(inBook ? 'estimate_request_email' : 'email_click', where);
  }, true);
})();
