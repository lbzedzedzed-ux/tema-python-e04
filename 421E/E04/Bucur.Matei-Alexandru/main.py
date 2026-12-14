"""Punct unic de pornire pentru ambele probleme."""
import argparse

from problema1.main import main as problema1


def main():
    parser = argparse.ArgumentParser(description="Tema de parcurs")
    parser.add_argument("--fara-ferestre", action="store_true")
    args = parser.parse_args()
    # Păstrăm obiectele în viață până la terminarea programului.
    obiecte = problema1()
    from problema2.grafice import main as problema2
    problema2(afiseaza=not args.fara_ferestre)
    return obiecte


if __name__ == "__main__":
    main()
