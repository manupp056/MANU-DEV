import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"


def entero_positivo(texto, campo):
    """Convierte a entero positivo o da ValueError."""
    try:
        numero = int(texto)
    except ValueError:
        raise ValueError(f"{campo} no es un número: «{texto}»")

    if numero <= 0:
        raise ValueError(f"{campo} debe ser positivo: {numero}")
    return numero


def convertir_curso(fila):
    """Devuelve el curso con horas y plazas enteras."""
    return {
        "codigo": fila["codigo"],
        "curso": fila["curso"],
        "horas": entero_positivo(fila["horas"], "horas"),
        "plazas": entero_positivo(fila["plazas"], "plazas"),

    }


def cargar_catalogo(ruta):
    """Devuelve los cursos válidos y los avisos."""
    cursos = []
    avisos = []
    with open(ruta, newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for linea, fila in enumerate(lector, start=2):
            try:
                curso = convertir_curso(fila)
                cursos.append(curso)
            except ValueError as error:
                avisos.append(f"Línea {linea}: {error}")
            # try / except ValueError as error
    return cursos, avisos


ruta = DATOS / "m2u1_cursos-sede-norte.csv"
cursos, avisos = cargar_catalogo(ruta)
print("Cargados:", [c["codigo"] for c in cursos])
for aviso in avisos:
    print(aviso)
