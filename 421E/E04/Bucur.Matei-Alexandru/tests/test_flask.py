"""Test de integrare cu fixture-ul tmp_path furnizat de pytest."""


def test_serverul_serveste_pagina_si_graficele(tmp_path):
    from app import create_app
    from problema2.grafice import FISIERE

    from date_demo import creeaza_exemplu

    cale = tmp_path / "exemplu.csv"
    creeaza_exemplu().to_csv(cale, index=False)
    client = create_app(cale=cale, destinatie=tmp_path / "grafice").test_client()
    pagina = client.get("/")
    assert pagina.status_code == 200
    assert "Bucur Matei-Alexandru" in pagina.get_data(as_text=True)
    for fisier in FISIERE:
        raspuns = client.get("/" + fisier)
        assert raspuns.status_code == 200
        assert raspuns.mimetype == "image/png"
        assert raspuns.data.startswith(b"\x89PNG\r\n\x1a\n")
    assert client.get("/absent.png").status_code == 404
