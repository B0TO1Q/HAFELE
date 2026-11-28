/* Google Analytics (Google tag GTM-W5HDWHFT) for hafelelandscaping.com.
   Loads after the page has finished loading, so it never slows the first view.
   Also records the actions that matter to the business:
   estimate requests, call taps, text taps and email taps. */
(function () {
  var ID = 'GTM-W5HDWHFT';
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date());
  dataLayer.push({'gtm.start': new Date().getTime(), event: 'gtm.js'});

  function load() {
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtm.js?id=' + ID;
    document.head.appendChild(s);
  }
  function later() { (window.requestIdleCallback || function (f) { setTimeout(f, 200); })(load, {timeout: 3000}); }
  if (document.readyState === 'complete') later(); else addEventListener('load', later);

  window.hafTrack = function (name, params) { gtag('event', name, params || {}); };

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
