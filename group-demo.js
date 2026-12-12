/* Página de EJEMPLO de grupo Saona para agencias (Carlos 11-dic, Stephanie): sin pagos, sin datos reales, sin llamadas a Make. */
(function () {
  'use strict';
  var f = document.getElementById('gp-form'); if (!f) return;
  var g = function (n) { return parseInt(f.querySelector('[name=' + n + ']').value, 10) || 0; };
  var tot = function () { document.getElementById('gp-tot').textContent = 'Total: US$' + (75 * g('adults') + 37.5 * g('kids')).toFixed(2).replace(/\.00$/, ''); };
  ['adults', 'kids'].forEach(function (n) { f.querySelector('[name=' + n + ']').addEventListener('change', tot); }); tot();
  f.addEventListener('submit', function (e) { e.preventDefault(); var m = document.getElementById('gp-msg'); m.textContent = 'This is an example page, so payments are turned off. On your group\'s real page, this button opens secure Stripe checkout.'; m.hidden = false; });
})();
