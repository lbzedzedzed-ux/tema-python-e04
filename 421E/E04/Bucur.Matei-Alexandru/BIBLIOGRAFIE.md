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

## Cursuri și exerciții suplimentare de Python

| Resursă | Legătura cu tema |
| --- | --- |
| Udemy · Dr. Angela Yu, [100 Days of Code™: The Complete Python Pro Bootcamp](https://www.udemy.com/course/100-days-of-code/) | Programare orientată pe obiecte pentru clasele `Employee` și `Manager`, prelucrarea datelor cu pandas, grafice cu Matplotlib și aplicații web cu Flask. |
| TryHackMe · [Python for Beginners](https://tryhackme.com/resources/blog/python-for-beginners) și [Python: Simple Demo](https://tryhackme.com/room/pythonsimpledemo) | Variabile, condiții și bucle. În problema 1, două bucle `for` creează managerii și taskurile fiecăruia. |
| TryHackMe · [Python Basics](https://tryhackme.com/room/pythonbasics) și [Python: Core Concepts](https://tryhackme.com/room/pythoncoreconcepts) | Liste, dicționare și șiruri de caractere. Funcția `creeaza_obiecte()` adaugă fiecare manager într-o listă și păstrează taskurile într-un dicționar. |
| TryHackMe · [Python: Building Scripts](https://tryhackme.com/room/pythonbuildingscripts) | Funcții, parametri și valori returnate. În problema 2, `citeste_date()` încarcă datele, iar `selectii()` pregătește cele trei seturi de valori. |
| TryHackMe · [Scripting](https://tryhackme.com/room/scripting) și [L4-3 Automation with Python](https://tryhackme.com/room/automationwithpython) | Automatizarea operațiilor repetitive, precum salvarea fiecărei figuri în fișierul PNG corespunzător. |
| TryHackMe · [Jupyter 101](https://tryhackme.com/room/jupyter101) | Analiza tabelelor cu pandas și reprezentarea grafică a seriilor cu Matplotlib, bibliotecile folosite pentru `data.csv`. |
| TryHackMe · [Advent of Cyber 2023](https://tryhackme.com/room/adventofcyber2023), secțiunile „Data Science 101” și „Python3 Crash Course” | Exerciții de analiză a datelor în Python, utile pentru interpretarea valorilor din grafice. |

### Python în securitatea informatică

Aceste materiale TryHackMe extind studiul limbajului dincolo de cerințele celor două probleme.

- Ghid introductiv — [Python for Cybersecurity: A Hands-On Introduction](https://tryhackme.com/resources/blog/python-for-cybersecurity-a-hands-on-introduction)
- Laboratoare de programare — [Python for Pentesters](https://tryhackme.com/room/pythonforcybersecurity), [Python: Pentesting Scripts](https://tryhackme.com/room/pythonpentestingscripts) și [Intro PoC Scripting](https://tryhackme.com/room/intropocscripting)
- Exercițiu practic — [Python Playground](https://tryhackme.com/room/pythonplayground)
