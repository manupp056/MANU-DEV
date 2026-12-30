import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
SALIDAS = BASE / "salidas"

ruta = DATOS / "m2u1_inscripciones.csv"
print(ruta)
with open(ruta, newline="", encoding="utf-8") as archivo:
    filas = list(csv.DictReader(archivo))

normalizadas = []
for fila in filas:
    normalizadas.append({
        "fecha": fila["fecha"],
        "nombre": fila["nombre"].strip().title(),
        "correo": fila["correo"].strip().lower(),
        "curso": fila["curso"].strip().upper(),
    })
print(len(normalizadas), "filas")

SALIDAS.mkdir(parents=True, exist_ok=True)
destino = SALIDAS / "m2u1_inscripciones-normalizadas_v01.csv"
columnas = ["fecha", "nombre", "correo", "curso"]
with open(destino, "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=columnas)
    escritor.writeheader()
    escritor.writerows(normalizadas)

lineas = destino.read_text(encoding="utf-8").splitlines()
print(len(lineas), "líneas")
print(lineas[2])
