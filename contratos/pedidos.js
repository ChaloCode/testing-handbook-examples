function costeEnEuros(importeEnEuros, consultar) {
    const respuesta = consultar({ importe: Math.round(importeEnEuros * 100) });
    if (!Number.isInteger(respuesta.coste)) {
        throw new Error("Falta el coste en céntimos");
    }
    return respuesta.coste / 100;
}

module.exports = { costeEnEuros };
