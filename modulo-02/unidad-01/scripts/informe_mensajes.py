# Importa Path para trabajar con rutas de archivos y carpetas.
from pathlib import Path

# __file__ es la ruta de este script. resolve() la convierte en una ruta absoluta.
# El primer .parent sube a la carpeta del script y el segundo sube a m2u1.
BASE = Path(__file__).resolve().parent.parent

# Forma la ruta de la carpeta «datos». Con Path, el operador / une partes de una ruta.
DATOS = BASE / "datos"

# Forma la ruta de la carpeta «salidas», donde se guardará el informe.
SALIDAS = BASE / "salidas"

# Crea un diccionario. Cada clave es una categoría y su valor es una lista de palabras o frases.
# El orden importa porque clasificar() devuelve la primera categoría que coincida.
REGLAS = {
    # Comprueba primero si el mensaje comunica un problema, aunque también mencione otra categoría.
    "revisión humana": ["no me llega", "problema"],

    # Asigna «horario» si encuentra alguna de estas palabras en el mensaje.
    "horario": ["cuándo", "horario", "tarde", "mañana"],

    # Asigna «requisitos» si encuentra alguna de estas palabras o frases.
    "requisitos": ["requisito", "puedo hacer", "necesito"],

    # Asigna «certificado» si encuentra alguno de estos términos.
    "certificado": ["certificado", "título", "diploma"],
}  # Aquí termina el diccionario REGLAS.


# Define una función que recibe la ruta del archivo que contiene los mensajes.
def leer_mensajes(ruta):
    """Devuelve las líneas no vacías, sin espacios."""  # Describe la función.

    # read_text() lee todo el archivo como texto UTF-8 y splitlines() lo separa en líneas.
    lineas = ruta.read_text(encoding="utf-8").splitlines()

    # «l» representa cada línea. if l.strip() descarta las líneas vacías o con solo espacios.
    # El primer l.strip() guarda cada línea válida sin espacios al principio ni al final.
    return [l.strip() for l in lineas if l.strip()]


# Define una función que recibe un mensaje y el diccionario de reglas que debe aplicar.
def clasificar(mensaje, reglas):
    """Primera categoría con alguna palabra en el mensaje."""  # Describe la función.

    # Pasa el mensaje a minúsculas para que, por ejemplo, «HORARIO» coincida con «horario».
    texto = mensaje.lower()

    # .items() permite recorrer cada categoría junto con su lista de palabras, en orden.
    for categoria, palabras in reglas.items():

        # Recorre una a una las palabras o frases de la categoría actual.
        for palabra in palabras:

            # Comprueba si la palabra aparece en cualquier parte del texto.
            # Por ejemplo, «requisito» también aparece dentro de «requisitos».
            if palabra in texto:

                # Devuelve la categoría y termina la función en cuanto encuentra una coincidencia.
                return categoria

    # Si termina ambos bucles sin encontrar coincidencias, asigna «revisión humana».
    return "revisión humana"


# Define una función que recibe la lista de mensajes y las reglas para preparar el informe.
def informe(mensajes, reglas):
    """Devuelve las líneas: resumen por categoría y detalle."""  # Describe la función.

    # Crea un diccionario vacío para contar cuántos mensajes hay en cada categoría.
    recuento = {}

    # Crea una lista vacía para guardar cada mensaje junto con su categoría.
    detalle = []

    # Recorre los mensajes en el mismo orden en que se leyeron del archivo.
    for mensaje in mensajes:

        # Clasifica el mensaje actual y guarda el nombre de su categoría.
        categoria = clasificar(mensaje, reglas)

        # .get(categoria, 0) recupera la cuenta anterior o devuelve 0 si es el primer mensaje.
        # Después suma 1 y guarda la cuenta actualizada en el diccionario.
        recuento[categoria] = recuento.get(categoria, 0) + 1

        # Añade al detalle una línea con la categoría y el mensaje original.
        detalle.append(f"{categoria}: {mensaje}")

    # Crea la lista de líneas del informe. La primera indica el número total de mensajes.
    lineas = [f"Mensajes: {len(mensajes)}"]

    # Recorre todas las categorías de las reglas, incluidas las que tengan cero mensajes.
    for categoria in reglas:

        # Añade una línea como «horario: 4». Si la categoría no figura en recuento, muestra 0.
        lineas.append(f"{categoria}: {recuento.get(categoria, 0)}")

    # Añade una línea en blanco para separar el resumen del detalle.
    lineas.append("")

    # Une las dos listas: primero las líneas del resumen y después los mensajes clasificados.
    lineas = lineas + detalle

    # Devuelve la lista completa de líneas, lista para escribirla en el archivo.
    return lineas


# Forma la ruta del archivo de entrada, llama a leer_mensajes() y guarda la lista que devuelve.
mensajes = leer_mensajes(DATOS / "m2u1_mensajes.txt")

# Crea «salidas». parents=True crea las carpetas superiores que falten.
# exist_ok=True permite continuar si la carpeta ya existe.
SALIDAS.mkdir(parents=True, exist_ok=True)

# Forma la ruta completa del archivo de salida, incluido su nombre y su extensión .txt.
destino = SALIDAS / "m2u1_informe-mensajes_v01.txt"

# Abre el archivo en modo escritura ("w"): lo crea o reemplaza su contenido si ya existe.
# «archivo» permite escribir en él. Al salir del bloque with, se cierra automáticamente.
with open(destino, "w", encoding="utf-8") as archivo:

    # Genera el informe y recorre una a una las líneas que devuelve la función.
    for linea in informe(mensajes, REGLAS):

        # Escribe la línea y añade "\n" para que la siguiente empiece en un renglón nuevo.
        archivo.write(linea + "\n")

# Lee el informe ya guardado y muestra su contenido en el terminal.
print(destino.read_text(encoding="utf-8"))
