// Prueba anti-regreso (Carlos 10-dic): quien ya pagó no sale en "Llenando / Caducado" del panel del grupo.
const assert = require('assert');
const { gaYaPago } = require('../group-admin.js');
const paid = [{ n: 'Jordy Prueba', e: 'jordy@example.com', w: '15555550101' }];
assert.ok(gaYaPago({ n: 'Jordy Prueba', e: 'jordy@example.com', w: '15555550101' }, paid), 'mismo correo');
assert.ok(gaYaPago({ n: 'J P', e: 'otro@example.com', w: '+1 555 555 0101' }, paid), 'mismo WhatsApp');
assert.ok(gaYaPago({ n: 'jordy  prueba ', e: '', w: '' }, paid), 'mismo nombre');
assert.ok(!gaYaPago({ n: 'jalen prueba', e: 'jalen@example.com', w: '15555550102' }, paid), 'otra persona sigue saliendo');
console.log('check_group_admin OK');
