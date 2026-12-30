import tempfile
import unittest
from pathlib import Path

from pedidos import registrar


class BasePedidos(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(carpeta.cleanup)
        self.ruta = Path(carpeta.name) / "tienda.db"


class PruebasPedidos(BasePedidos):
    def test_asigna_numero(self):
        self.assertGreater(registrar(self.ruta, 10000), 0)
