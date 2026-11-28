import unittest
import pandas as pd
import matplotlib

# Testele nu deschid ferestre, indiferent de calculator.
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from date_demo import creeaza_exemplu
from problema2.grafice import creeaza_grafice


class TestGrafice(unittest.TestCase):
    def setUp(self):
        self.date = creeaza_exemplu()
        self.figuri = creeaza_grafice(self.date)

    def tearDown(self):
        for figura in self.figuri:
            plt.close(figura)

    def test_toate_valorile(self):
        self.assertEqual(len(self.date), 24)
        self.assertEqual(self.date["Calorii"].isna().sum(), 1)
        linii = self.figuri[0].axes[0].lines
        self.assertEqual([l.get_label() for l in linii],
                         ["Durata", "Puls", "MaxPuls", "Calorii"])
        self.assertTrue(all(len(l.get_xdata()) == 24 for l in linii))

    def test_primele_15(self):
        linii = self.figuri[1].axes[0].lines
        self.assertEqual([l.get_label() for l in linii],
                         ["Durata", "Puls", "Calorii"])
        for linie in linii:
            self.assertEqual(list(linie.get_xdata()), list(range(1, 16)))
            pd.testing.assert_series_equal(pd.Series(linie.get_ydata()),
                                           self.date[linie.get_label()].head(15), check_names=False)

    def test_ultimele_5_culori_si_markeri(self):
        durata, puls = self.figuri[2].axes[0].lines
        self.assertEqual(list(durata.get_xdata()), [20, 21, 22, 23, 24])
        self.assertEqual(list(durata.get_ydata()), self.date["Durata"].tail(5).tolist())
        self.assertEqual(list(puls.get_ydata()), self.date["Puls"].tail(5).tolist())
        self.assertEqual((durata.get_color(), puls.get_color()), ("orange", "green"))
        self.assertEqual((durata.get_marker(), puls.get_marker()), ("+", "+"))


if __name__ == "__main__":
    unittest.main()
