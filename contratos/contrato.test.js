const test = require("node:test");
const assert = require("node:assert/strict");
const { costeEnEuros } = require("./pedidos");
const { cotizar } = require("./envios");

test("La tienda obtiene un número para el envío", () => {
    assert.equal(typeof costeEnEuros(80, cotizar), "number");
});
