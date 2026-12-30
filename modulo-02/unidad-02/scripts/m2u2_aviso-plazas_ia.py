# Propuesta generada por un asistente de IA para:
# "Avisa de los cursos a los que les quedan 3 plazas libres o menos."
import csv
import os
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def leer(ruta):
    try:
        with open(ruta, encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except:
        return []


def plazas_libres(plazas, inscritos):
    libres = plazas - inscritos
    return libres if libres > 0 else 0


cursos = leer(BASE / "datos" / "m2u1_cursos.csv")
inscripciones = leer(BASE / "datos" / "m2u2_inscripciones-prueba.csv")

avisos = []
for curso in cursos:
    inscritos = len([i for i in inscripciones if i["curso"] == curso["codigo"]])
    libres = plazas_libres(int(curso["plazas"]), inscritos)
    if libres < 3:
        avisos.append(f"{curso['codigo']}: quedan {libres} plazas")

with open("avisos.txt", "w") as f:
    f.write("\n".join(sorted(avisos)))

print(f"{len(avisos)} avisos generados")
