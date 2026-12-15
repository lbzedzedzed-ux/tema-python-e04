# Tema de parcurs Python · Bucur Matei-Alexandru

Grupa **421E** · Echipa **E04** · Coleg de echipă **Petrescu Andrei-Cosmin**  
Departament comun `E04_Bucur_Petrescu` · Ramură individuală `bucur-matei-alexandru`

## Pornire în Windows și VS Code

Deschide în VS Code folderul `421E/E04/Bucur.Matei-Alexandru` și alege **Terminal → New Terminal**. Fișierul de curs `data.csv` cu 169 de înregistrări este inclus lângă `main.py`. Poți rula proiectul direct după instalarea dependențelor. Scriptul opțional `date_demo.py` creează 24 de rânduri fictive doar dacă fișierul lipsește. Comenzile de mai jos folosesc Python 3.12 și nu necesită activarea mediului în PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

În terminal apar rezultatele problemei 1. Se deschid apoi cele trei grafice Matplotlib. Pentru a genera fișierele fără ferestre folosește `main.py --fara-ferestre`. Cu un mediu Python deja activat, înlocuiește `.\.venv\Scripts\python.exe` cu `python`. Pe macOS sau Linux creează mediul cu `python3 -m venv .venv` și apelează `./.venv/bin/python`.

| Ce vrei să rulezi | Comanda cu mediul activ |
| --- | --- |
| Doar clasele și contoarele | `python -m problema1.main` |
| Doar graficele | `python -m problema2.grafice` |
| Ambele probleme fără ferestre | `python main.py --fara-ferestre` |
| Interfața web Flask | `python app.py` |
| Suita completă de teste | `python -m pytest -q` |

După `python app.py`, deschide [pagina locală](http://127.0.0.1:5000) pentru a vedea cele trei grafice unul sub altul. Linkurile de sus duc direct la fiecare grafic. Apasă pe **Vezi valorile** sub un grafic pentru a deschide tabelul corespunzător. Oprește serverul cu **Ctrl+C**. După rulare, poți deschide `grafice/index.html` direct în browser. Păstrează cele trei imagini în același folder cu pagina.

## Varianta individuală

| Parametru | Calcul | Ce rezultă |
| --- | --- | --- |
| X | Matei (5) + cratimă (1) + Alexandru (9) | 15 |
| Y | Bucur | 5 |
| X % 6 | 15 % 6 | 3 |
| Număr de manageri | 5 / 5 | 1 |
| Taskuri pentru fiecare manager | ceil(5 / 6) | 1 |

Enunțul lasă deschisă regula de rotunjire. Soluția folosește `ceil`, astfel încât exemplul să aibă un task vizibil. Împărțirea întreagă `5 // 6` ar da 0. Decizia este localizată în `config.py`.

### Problema 1

`Manager` moștenește `Employee`. Constructorul primește `name, salary, task, position, department` și copiază dicționarul de taskuri. În varianta 3, metoda suprascrisă afișează cheile. În demo, angajatul este Alin, managerul are poziția Team Lead, iar cheia afișată este `Planificare_1_1`. Ambele instanțe raportează `emp_count = 2`. Numărul cumulativ al managerilor creați este `mgr_count = 1`.

### Problema 2

| Grafic | Rânduri de date, numerotate de la 1 | Serii |
| --- | --- | --- |
| Toate valorile | 1–169 | Durata, Puls, MaxPuls, Calorii |
| Primele X | 1–15 | Durata, Puls, Calorii |
| Ultimele Y | 165–169 | Durata oranj și Puls verde, ambele cu markerul `+` |

Intervalele de mai sus corespund fișierului de curs. Pe exemplul sintetic, ultima selecție cuprinde rândurile 20–24. Celulele goale sunt păstrate în pandas ca NaN și întrerup curba respectivă.

### Repere pentru prezentare

În `config.py`, liniile 13–17 calculează parametrii din nume. În `problema1/manager.py`, linia 10 apelează constructorul moștenit, linia 12 copiază dicționarul, iar metoda de la linia 17 afișează cheile. În `problema2/grafice.py`, linia 19 citește CSV-ul. Liniile 26–31 selectează rândurile și coloanele, iar linia 46 trasează fiecare serie. În `app.py`, ruta principală servește pagina construită din aceleași selecții.

## Verificare și predare

`tests/test_tema.py` verifică moștenirea, constructorul, contoarele, cheile și independența taskurilor. `tests/test_grafice.py` compară seriile, indicii, culorile și markerii cu cerința. `tests/test_pagina.py` verifică linkurile, imaginile și tabelele. `tests/test_flask.py` folosește fixture-ul `tmp_path` al pytest și clientul de test Flask pentru pagină și imagini.

Documentația Word cu rezultatele pentru CSV-ul de curs însoțește arhiva de predare. [Bibliografia comentată](BIBLIOGRAFIE.md) leagă fiecare sursă de o operație. [Repository-ul GitHub](https://github.com/lbzedzedzed-ux/tema-python-e04) și [ramura individuală](https://github.com/lbzedzedzed-ux/tema-python-e04/tree/bucur-matei-alexandru) identifică proiectul.

Pentru predarea din curs, acest folder personal se plasează în `Shared / General / rezolvare.tema.de.parcurs / 421E / E04`.

Comenzi folosite:
python -m pip install -r requirements.txt

python main.py

python -m problema1.main

python -m problema2.grafice

py main.py

python app.py

py -m pytest -v

py -m pip install -r requirements.txt

py -m venv .venv && call .venv\Scripts\activate.bat && python -m pip install -r requirements.txt && python main.py
