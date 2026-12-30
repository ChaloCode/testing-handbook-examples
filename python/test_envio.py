import unittest

from envio import envio_gratis


class PruebasEnvio(unittest.TestCase):
    def test_vip_en_el_umbral(self):
        self.assertTrue(envio_gratis("VIP-1", 10000))
