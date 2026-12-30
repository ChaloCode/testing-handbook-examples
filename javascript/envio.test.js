const test = require("node:test");
const assert = require("node:assert/strict");
const { envioGratis } = require("./envio");

test("VIP en el umbral", () => {
    assert.equal(envioGratis("VIP-1", 10000), true);
});
