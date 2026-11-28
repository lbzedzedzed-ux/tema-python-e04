"""Graficele cerute la problema 2 și exportul pentru interfața web."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import MaxNLocator

from config import X, Y

ROOT = Path(__file__).resolve().parents[1]
COLOANE = ["Durata", "Puls", "MaxPuls", "Calorii"]
FISIERE = ["01_toate_valorile.png", "02_primele_X.png", "03_ultimele_Y.png"]
CULORI = {"Durata": "#985019", "Puls": "#176755", "MaxPuls": "#426baf", "Calorii": "#775992"}


def citeste_date(cale=ROOT / "data.csv"):
    date = pd.read_csv(cale)
    lipsa = set(COLOANE) - set(date.columns)
    if lipsa:
        raise ValueError(f"Coloane absente din CSV: {sorted(lipsa)}")
    return date


def selectii(date):
    """Fiecare tabel păstrează indicii rândurilor din CSV."""
    toate = date[COLOANE]
    primele = date.head(X)[["Durata", "Puls", "Calorii"]]
    ultimele = date.tail(Y)[["Durata", "Puls"]]
    return toate, primele, ultimele


def creeaza_grafice(date):
    titluri = ["Toate înregistrările", f"Primele {X} înregistrări", f"Ultimele {Y} înregistrări"]
    figuri = []
    for numar, (titlu, selectie) in enumerate(zip(titluri, selectii(date)), start=1):
        figura, axa = plt.subplots(figsize=(10, 4.5), layout="constrained")
        randuri = selectie.index + 1  # Prima înregistrare apare ca 1.
        for coloana in selectie:
            stil = {"color": CULORI[coloana]}
            if numar == 3:
                # X % 6 = 3. Ordinea cerută este Durata oranj, apoi Puls verde.
                stil = {"color": {"Durata": "orange", "Puls": "green"}[coloana],
                        "marker": "+", "markersize": 12, "markeredgewidth": 2}
            axa.plot(randuri, selectie[coloana], label=coloana, linewidth=1.6, **stil)

        axa.set_title(titlu, loc="left", fontsize=15, fontweight="bold", pad=12)
        axa.set_xlabel("Numărul înregistrării în CSV")
        axa.set_ylabel("Valoarea din CSV")
        axa.set_axisbelow(True)
        axa.grid(axis="y", color="#d9e1de", linewidth=0.8)
        axa.spines[["top", "right"]].set_visible(False)
        axa.legend(loc="best", ncols=2, framealpha=0.95)
        if numar > 1:
            axa.set_xticks(randuri)
        else:
            axa.xaxis.set_major_locator(MaxNLocator(nbins=11, integer=True))
        figuri.append(figura)
    return figuri


def main(afiseaza=True, cale=ROOT / "data.csv", destinatie=ROOT / "grafice"):
    from problema2.pagina import scrie_pagina

    if not afiseaza:
        plt.switch_backend("Agg")
    date = citeste_date(cale)
    figuri = creeaza_grafice(date)
    destinatie = Path(destinatie)
    try:
        destinatie.mkdir(parents=True, exist_ok=True)
        for figura, fisier in zip(figuri, FISIERE):
            figura.savefig(destinatie / fisier, dpi=145)
        scrie_pagina(destinatie, selectii(date), FISIERE)
        print(f"CSV: {len(date)} înregistrări. Valori lipsă la Calorii: {date['Calorii'].isna().sum()}.")
        print("Pagina cu grafice:", destinatie / "index.html")
        if afiseaza:
            plt.show()
    finally:
        for figura in figuri:
            plt.close(figura)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generează graficele din data.csv.")
    parser.add_argument("--fara-ferestre", action="store_true")
    main(afiseaza=not parser.parse_args().fara_ferestre)
