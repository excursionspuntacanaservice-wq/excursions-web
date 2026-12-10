// Prueba anti-regreso (Carlos 10-dic): quien ya pagó no sale en "Llenando / Caducado" del panel del grupo.
const assert = require('assert');
const { gaYaPago } = require('../group-admin.js');
const paid = [{ n: 'Julianna Prespakis', e: 'juliannaprespakis@gmail.com', w: '16476062245' }];
assert.ok(gaYaPago({ n: 'Julianna Prespakis', e: 'juliannaprespakis@gmail.com', w: '16476062245' }, paid), 'mismo correo');
assert.ok(gaYaPago({ n: 'J P', e: 'otro@x.com', w: '+1 647 606 2245' }, paid), 'mismo WhatsApp');
assert.ok(gaYaPago({ n: 'julianna  prespakis ', e: '', w: '' }, paid), 'mismo nombre');
assert.ok(!gaYaPago({ n: 'hannah taylor', e: 'hannahataylor@icloud.com', w: '16476424129' }, paid), 'otra persona sigue saliendo');
console.log('check_group_admin OK');
