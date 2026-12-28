import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
from unittest.mock import patch


class TestEjercicios(unittest.TestCase):
    def comprobar_salida(self, carpeta, paquete, esperado):
        proyecto = Path(__file__).resolve().parents[1] / carpeta
        archivo = proyecto / "src" / paquete / "__init__.py"
        salida = StringIO()

        with redirect_stdout(salida):
            run_path(str(archivo), run_name="__main__")

        self.assertEqual(salida.getvalue().splitlines(), esperado)

    def test_001_su_primera_suma(self):
        self.comprobar_salida(
            "001-Su-primera-suma", "001_su_primera_suma", ["10", "80"]
        )

    def test_002_una_variable_que_cambia(self):
        self.comprobar_salida(
            "002-Una-variable-que-cambia", "002_una_variable_que_cambia", ["88", "100"]
        )

    def test_003_saludo_personalizado(self):
        with patch("builtins.input", return_value="Isaac"):
            self.comprobar_salida(
                "003-Saludo-personalizado",
                "003_saludo_personalizado",
                ["Hola, Isaac. Bienvenido a IF4101"],
            )
