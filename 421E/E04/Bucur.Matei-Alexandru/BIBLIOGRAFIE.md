# Bibliografie și asistență

Bucur Matei-Alexandru · 421E · E04

## Materialul de curs

Enunțul `Tema1.v0.3.pdf`, pp. 1–2, definește calculele X și Y, varianta de afișare și stilul ultimului grafic. Clasa de bază și exemplul cu Alin provin din `employee.py`. Cele patru serii de măsurători provin din `data.csv`.

## Surse tehnice

| Subiect | Aplicare în soluție | Sursă |
| --- | --- | --- |
| Atribute de clasă și moștenire | `super().__init__` inițializează partea de angajat a managerului. `emp_count` se poate citi prin ambele instanțe. | [Python · Classes](https://docs.python.org/3/tutorial/classes.html) |
| Dicționare | `dict(task)` copiază perechile, iar `keys()` furnizează numele taskurilor. | [Python · Mapping types](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict) |
| Structuri pandas | Tabelul este un DataFrame. O singură coloană selectată cu un șir este o Series. | [pandas · 10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) |
| Citirea fișierului | `read_csv` interpretează antetul și câmpurile lipsă. | [pandas · read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html) |
| Selectarea rândurilor | `head(15)` ia primele înregistrări, iar `tail(5)` le ia pe ultimele în ordinea originală. | [pandas · head](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.head.html) · [pandas · tail](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.tail.html) |
| Obiectele unei figuri | `subplots` furnizează figura și axa, iar `plot` creează câte o serie. | [Matplotlib · Quick start](https://matplotlib.org/stable/users/explain/quick_start.html) |
| Markeri și valori lipsă | Markerul `+` identifică observațiile variantei 3. O valoare lipsă întrerupe segmentul. | [Matplotlib · Markers](https://matplotlib.org/stable/api/markers_api.html) · [Matplotlib · Masked and NaN values](https://matplotlib.org/stable/gallery/lines_bars_and_markers/masked_demo.html) |
| Interfața web | Ruta `/` răspunde cu pagina HTML, iar Flask servește și fișierele PNG. | [Flask · Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) |
| Teste | pytest descoperă clasele `unittest.TestCase` și funcția de integrare. Directorul temporar separă imaginile de test de cele predate. | [pytest · unittest](https://docs.pytest.org/en/stable/how-to/unittest.html) · [pytest · tmp_path](https://docs.pytest.org/en/stable/how-to/tmp_path.html) |
| Verificarea aplicației | Clientul de test trimite cereri către rutele aplicației și permite verificarea conținutului răspunsurilor. | [Flask · Testing Flask applications](https://flask.palletsprojects.com/en/stable/testing/) |
| Git și GitHub | Arhiva Git păstrează ramurile și commiturile. Repository-ul public identifică versiunea proiectului. | [Git · bundle](https://git-scm.com/docs/git-bundle) · [GitHub · Publicarea unui proiect local](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github) |

## Asistență la rezolvare

Pentru pregătirea codului, a explicațiilor și a testelor s-a folosit ChatGPT. Două decizii verificabile sunt rotunjirea lui (5/6) la un task și păstrarea rândurilor cu valori lipsă în pozițiile lor originale. Acestea sunt explicate în [nota tehnică din proiect](https://github.com/lbzedzedzed-ux/tema-python-e04/blob/bucur-matei-alexandru/421E/E04/Bucur.Matei-Alexandru/README.md#varianta-individual%C4%83).

Linkul distribuibil al conversației se poate adăuga după generarea lui din meniul **Partajează** al conversației.
