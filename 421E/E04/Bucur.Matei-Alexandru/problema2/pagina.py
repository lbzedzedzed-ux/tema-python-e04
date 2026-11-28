"""Generează pagina cu cele trei grafice și valorile folosite la trasare."""

from html import escape
from pathlib import Path
from string import Template

from config import GRUPA, NUMAR_ECHIPA, NUME_FAMILIE, PRENUME, X, Y


def scrie_pagina(destinatie, selectii, fisiere):
    etichete = ["Toate", f"Primele {X}", f"Ultimele {Y}"]
    ancore = ["toate", "primele", "ultimele"]
    linkuri = []
    sectiuni = []
    for ancora, eticheta, date, fisier in zip(ancore, etichete, selectii, fisiere):
        linkuri.append(f'<a href="#{ancora}">{eticheta}</a>')
        tabel = date.rename_axis("Nr.").copy()
        tabel.index = tabel.index + 1
        # Folosim aceleași selecții pentru grafice și tabele. Celulele lipsă apar ca „—”.
        tabel_html = tabel.reset_index().to_html(index=False, na_rep="—", border=0)
        coloane = ", ".join(escape(nume) for nume in date.columns)
        sectiuni.append(f"""
        <section id="{ancora}" aria-label="{eticheta}">
          <div class="selectie"><p>{len(date)} înregistrări</p><p>{coloane}</p></div>
          <img src="{fisier}" alt="{eticheta} înregistrări. Serii reprezentate: {coloane}.">
          <details>
            <summary>Vezi valorile din grafic</summary>
            <div class="tabel" tabindex="0" aria-label="Valorile din CSV">{tabel_html}</div>
          </details>
        </section>""")
    sablon = Path(__file__).with_name("sablon.html").read_text(encoding="utf-8")
    pagina = Template(sablon).substitute(
        student=escape(f"{NUME_FAMILIE} {PRENUME}"),
        grupa=escape(GRUPA), echipa=escape(NUMAR_ECHIPA),
        navigare="\n".join(linkuri), sectiuni="\n".join(sectiuni),
    )
    (destinatie / "index.html").write_text(pagina, encoding="utf-8")
