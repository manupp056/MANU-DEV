import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
SALIDAS = BASE / "salidas"

ruta = DATOS / "m2u1_cursos.csv"
with open(ruta, newline="", encoding="utf-8") as archivo:
    filas = list(csv.DictReader(archivo))
    total_horas = 0
    total_plazas = 0
for fila in filas:
    fila["horas"] = int(fila["horas"])
    fila["plazas"] = int(fila["plazas"])
    total_horas += fila["horas"]
    total_plazas += fila["plazas"]

print("Horas:", total_horas, "y plazas:", total_plazas)

primero = min(filas, key=lambda f: f["inscripcion_hasta"])
print(primero["codigo"], primero["inscripcion_hasta"])
