function envioGratis(codigo, centimos) {
    return centimos >= 10000 || codigo.startsWith("VIP");
}

module.exports = { envioGratis };
