"""Exemplu sintetic pentru rularea locală a proiectului public."""

from pathlib import Path

import pandas as pd


def creeaza_exemplu():
    pozitii = range(24)
    return pd.DataFrame({
        "Durata": [18 + 2 * (i % 9) for i in pozitii],
        "Puls": [72 + 3 * (i % 11) for i in pozitii],
        "MaxPuls": [112 + 2 * (i % 7) for i in pozitii],
        "Calorii": [None if i == 6 else 85 + 4.25 * i for i in pozitii],
    })


if __name__ == "__main__":
    cale = Path(__file__).with_name("data.csv")
    try:
        creeaza_exemplu().to_csv(cale, index=False, mode="x")
        print("Am creat data.csv cu 24 de observații fictive.")
    except FileExistsError:
        print("data.csv există deja. Fișierul existent a fost păstrat.")
