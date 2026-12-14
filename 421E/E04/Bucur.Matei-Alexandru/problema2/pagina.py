from html import escape
from pathlib import Path
from string import Template

from config import GRUPA, NUMAR_ECHIPA, NUME_FAMILIE, PRENUME, X, Y


def scrie_pagina(destinatie, selectii, fisiere):
    sablon = Path(__file__).with_name("sablon.html").read_text(encoding="utf-8")
    grafice = ""
    for nume, date, fisier in zip(["toate", "primele", "ultimele"], selectii, fisiere):
        titlu = "Toate înregistrările" if nume == "toate" else f"{nume.capitalize()} {len(date)} înregistrări"
        tabel = date.rename_axis("Nr.").reset_index()
        tabel["Nr."] += 1
        grafice += f"""
        <section id="{nume}">
          <img src="{escape(fisier)}" alt="{titlu}">
          <details>
            <summary>Vezi valorile ({len(date)} rânduri)</summary>
            {tabel.to_html(index=False, na_rep="—", border=0)}
          </details>
        </section>"""

    pagina = Template(sablon).substitute(
        student=escape(f"{NUME_FAMILIE} {PRENUME}"), grupa=escape(GRUPA),
        echipa=escape(NUMAR_ECHIPA), x=X, y=Y, grafice=grafice
    )
    (destinatie / "index.html").write_text(pagina, encoding="utf-8")
