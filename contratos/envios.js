function cotizar({ importe }) {
    const coste = importe >= 10000 ? 0 : 500;
    return { coste };
}

module.exports = { cotizar };
