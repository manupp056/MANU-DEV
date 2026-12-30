# Importa el módulo que permite leer archivos CSV.
import csv

# Importa Path para construir rutas de carpetas y archivos.
from pathlib import Path


# PASO 1. Localizar la carpeta donde está el CSV.

# __file__ es la ruta de este script. resolve() obtiene su ruta absoluta.
# El primer .parent lleva a la carpeta del script y el segundo sube un nivel más.
BASE = Path(__file__).resolve().parent.parent

# Añade "datos" a la ruta base. Con Path, la barra / sirve para unir partes de una ruta.
DATOS = BASE / "datos"


# PASO 2. Definir cómo se comprueba un número.

# texto es el valor leído del CSV, por ejemplo, "20".
# campo es el nombre de la columna, por ejemplo, "horas".
def entero_positivo(texto, campo):
    """Convierte a entero positivo o da ValueError."""

    # Intenta ejecutar la conversión de la línea siguiente.
    try:
        # Convierte el texto en un entero. Por ejemplo, "20" pasa a ser 20.
        numero = int(texto)

    # Si int() recibe algo como "veinte", genera un ValueError y se entra aquí.
    except ValueError:
        # raise interrumpe la función y comunica qué campo y qué valor han fallado.
        raise ValueError(f"{campo} no es un número: «{texto}»")

    # Si la conversión ha funcionado, comprueba si el número es cero o negativo.
    if numero <= 0:
        # Por ejemplo, si plazas vale 0, el mensaje será "plazas debe ser positivo: 0".
        raise ValueError(f"{campo} debe ser positivo: {numero}")

    # Si el número ha pasado las dos comprobaciones, lo devuelve como entero.
    return numero


# PASO 3. Definir cómo se convierte una fila en un curso.

# fila es un diccionario con los datos que se han leído de una fila del CSV.
def convertir_curso(fila):
    """Devuelve el curso con horas y plazas enteras."""

    # Construye y devuelve un diccionario con cuatro campos.
    return {
        # Copia el código tal como aparece en el CSV.
        "codigo": fila["codigo"],

        # Copia el nombre del curso.
        "curso": fila["curso"],

        # fila["horas"] aporta el valor, por ejemplo, "40".
        # El segundo argumento, "horas", identifica el campo si hay un error.
        "horas": entero_positivo(fila["horas"], "horas"),

        # Hace lo mismo con las plazas. Si el valor es válido, guarda un entero.
        "plazas": entero_positivo(fila["plazas"], "plazas"),
    }


# PASO 4. Definir cómo se lee el catálogo completo.

def cargar_catalogo(ruta):
    """Devuelve los cursos válidos y los avisos."""

    # Empieza con una lista vacía donde guardará los cursos válidos.
    cursos = []

    # Prepara otra lista para guardar los mensajes de las filas que fallen.
    avisos = []

    # Abre el archivo en modo lectura. UTF-8 permite leer las tildes y la ñ.
    # newline="" deja que el módulo csv gestione los saltos de línea.
    # Al salir del bloque with, el archivo se cierra automáticamente.
    with open(ruta, newline="", encoding="utf-8") as archivo:

        # Usa la primera fila como encabezado. Así se puede acceder a cada
        # dato por el nombre de su columna, por ejemplo, fila["horas"].
        lector = csv.DictReader(archivo)

        # Recorre las filas de datos. enumerate() entrega un número y una fila.
        # Empieza en 2 porque la línea 1 del CSV contiene el encabezado.
        for linea, fila in enumerate(lector, start=2):

            # Intenta procesar esta fila.
            try:
                # Llama a la función anterior para convertir las horas y las plazas.
                curso = convertir_curso(fila)

                # Solo llega aquí si la conversión ha ido bien.
                # append() añade el curso al final de la lista.
                cursos.append(curso)

            # Si la conversión lanza un ValueError, lo recoge con el nombre error.
            except ValueError as error:
                # Guarda el número de línea junto con el motivo del fallo.
                # Después, el bucle continúa con la siguiente fila.
                avisos.append(f"Línea {linea}: {error}")

    # Cuando termina de leer el archivo, devuelve las dos listas en este orden.
    return cursos, avisos


# PASO 5. Cargar el archivo y mostrar los resultados.

# Une la carpeta "datos" con el nombre del archivo que se va a leer.
ruta = DATOS / "m2u1_cursos-sede-norte.csv"

# Ejecuta cargar_catalogo(). El primer resultado se guarda en cursos
# y el segundo en avisos, en el mismo orden que en el return.
cursos, avisos = cargar_catalogo(ruta)

# c representa cada curso válido. c["codigo"] obtiene su código.
# Los corchetes forman una lista con esos códigos y print() la muestra.
print("Cargados:", [c["codigo"] for c in cursos])

# Recorre los avisos guardados. Si la lista está vacía, el bucle termina sin imprimir nada.
for aviso in avisos:
    # Muestra un aviso por línea.
    print(aviso)
