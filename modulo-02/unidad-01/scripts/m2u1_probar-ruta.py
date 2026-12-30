import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
ruta = DATOS / "m2u1_cursos.csv"

try:
    with open(ruta, newline="", encoding="utf-8") as archivo:
        filas = list(csv.DictReader(archivo))
    print(len(filas), "cursos leídos")
except FileNotFoundError:
    print("No encuentro el archivo:", ruta)
    print("Revisa el nombre y que esté en datos.")
