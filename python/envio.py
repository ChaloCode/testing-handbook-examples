def envio_gratis(codigo, centimos):
    return centimos >= 10000 or codigo.startswith("VIP")
