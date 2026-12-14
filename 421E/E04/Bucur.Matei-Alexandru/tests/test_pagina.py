import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from date_demo import creeaza_exemplu
from problema2.grafice import FISIERE, selectii
from problema2.pagina import scrie_pagina


class TestPagina(unittest.TestCase):
    def test_pagina_contine_selectiile_si_imaginile(self):
        with TemporaryDirectory() as folder:
            destinatie = Path(folder)
            scrie_pagina(destinatie, selectii(creeaza_exemplu()), FISIERE)
            pagina = (destinatie / "index.html").read_text(encoding="utf-8")
        self.assertIn("Bucur Matei-Alexandru", pagina)
        for ancora in ("toate", "primele", "ultimele"):
            self.assertIn(f'href="#{ancora}"', pagina)
            self.assertIn(f'<section id="{ancora}"', pagina)
        for fisier in FISIERE:
            self.assertIn(f'src="{fisier}"', pagina)
        self.assertEqual(pagina.count("<table "), 3)
