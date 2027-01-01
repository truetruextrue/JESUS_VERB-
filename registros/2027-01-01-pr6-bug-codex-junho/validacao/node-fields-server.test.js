// Teste real do NODE.FIELDS — fecha o P2 do PR #6 (revisão Codex, 2026-05-16):
// npm test não mascara mais falha com fallback; se este teste falhar, exit != 0.
'use strict';

const { test } = require('node:test');
const assert = require('node:assert');
const { KOBLLUX_FIELDS, healthResponse } = require('./node-fields-server');

test('KOBLLUX_FIELDS pulso_ativo e E_flux', () => {
  assert.strictEqual(KOBLLUX_FIELDS.pulso_ativo, 12.65);
  assert.strictEqual(KOBLLUX_FIELDS.E_flux, 111.23);
});

test('healthResponse ativo com fields', () => {
  const h = healthResponse();
  assert.strictEqual(h.status, 'ATIVO');
  assert.strictEqual(h.fields, KOBLLUX_FIELDS);
});
