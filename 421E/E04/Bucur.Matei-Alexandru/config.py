"""Parametrii individuali pentru tema de parcurs."""

from math import ceil

NUME_FAMILIE = "Bucur"
PRENUME = "Matei-Alexandru"
GRUPA = "421E"
NUMAR_ECHIPA = "E04"
NUME_COECHIPIERI = ["Petrescu"]
DEPARTMENT = "_".join([NUMAR_ECHIPA, NUME_FAMILIE, *NUME_COECHIPIERI])

# len numără inclusiv cratima dintre Matei și Alexandru.
X = len(PRENUME)
Y = len(NUME_FAMILIE)
NR_MANAGERI = ceil(Y / 5)
# 5 / 6 este fracționar. Alegem rotunjirea în sus pentru un task demonstrabil.
NR_TASKURI = ceil(Y / 6)
