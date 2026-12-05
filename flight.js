// flight.html: selector de idioma (EN/DE/FR/IT/ES) por clic; recuerda la elección.
(function () {
  var langs = ['en', 'de', 'fr', 'it', 'es'];
  function pick() {
    try { var q = new URLSearchParams(location.search).get('lang'); if (q && langs.indexOf(q) > -1) return q; } catch (e) {}
    try { var s = localStorage.getItem('epc_flight_lang'); if (s && langs.indexOf(s) > -1) return s; } catch (e) {}
    var n = (navigator.language || 'en').slice(0, 2).toLowerCase();
    return langs.indexOf(n) > -1 ? n : 'en';
  }
  function set(l, save) {
    document.documentElement.lang = l;
    Array.prototype.forEach.call(document.querySelectorAll('.lx'), function (el) { el.classList.toggle('on', el.getAttribute('data-l') === l); });
    Array.prototype.forEach.call(document.querySelectorAll('.lsw button'), function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-set') === l ? 'true' : 'false'); });
    if (save) try { localStorage.setItem('epc_flight_lang', l); } catch (e) {}
  }
  function init() {
    document.documentElement.classList.add('fj');
    set(pick(), false);
    Array.prototype.forEach.call(document.querySelectorAll('.lsw button'), function (b) {
      b.addEventListener('click', function () { set(b.getAttribute('data-set'), true); });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
