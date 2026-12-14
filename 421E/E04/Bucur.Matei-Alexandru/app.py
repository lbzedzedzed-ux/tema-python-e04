"""Interfața Flask pentru vizualizarea graficelor din data.csv."""

from flask import Flask

from problema2.grafice import ROOT, main as genereaza_grafice


def create_app(cale=ROOT / "data.csv", destinatie=ROOT / "grafice"):
    # Pagina și imaginile sunt regenerate din CSV la pornirea aplicației.
    genereaza_grafice(afiseaza=False, cale=cale, destinatie=destinatie)
    app = Flask(__name__, static_folder=str(destinatie), static_url_path="")

    @app.get("/")
    def index():
        return app.send_static_file("index.html")

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5000)
