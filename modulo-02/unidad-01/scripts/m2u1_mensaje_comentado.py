# Importa Path para trabajar con rutas de archivos y carpetas.
from pathlib import Path

# Importa datetime para obtener la fecha y la hora de cada ejecución.
from datetime import datetime

# Obtiene la ruta absoluta de este script y sube dos niveles:
# el primer .parent llega a la carpeta del script y el segundo, a la carpeta del proyecto.
BASE = Path(__file__).resolve().parent.parent

# Forma la ruta de la carpeta "datos" dentro del proyecto.
DATOS = BASE / "datos"

# Forma la ruta de la carpeta "salidas". La carpeta se crea más adelante con mkdir().
SALIDAS = BASE / "salidas"

# Forma la ruta del archivo que contiene los mensajes.
ruta = DATOS / "m2u1_mensajes.txt"

# Lee el archivo como texto UTF-8 y lo divide en una lista de líneas.
lineas = ruta.read_text(encoding="utf-8").splitlines()

# Recorre las líneas. La variable l (letra ele) representa una línea cada vez.
# if l.strip() descarta las líneas vacías o que solo tienen espacios.
# El primer l.strip() guarda cada línea válida sin espacios al principio ni al final.
mensajes = [l.strip() for l in lineas if l.strip()]

# Recorre los mensajes y asigna a cada uno un número, empezando por 1.
for numero, mensaje in enumerate(mensajes, start=1):
    # Muestra el número, un punto y el texto del mensaje.
    print(f"{numero}. {mensaje}")

# Define las tres palabras que se buscarán en los mensajes.
palabras = ["curso", "certificado", "horario"]

# Crea una lista vacía donde se guardará una línea de resumen por palabra.
lineas_resumen = []

# Toma una palabra cada vez: primero "curso", después "certificado" y por último "horario".
for palabra in palabras:
    # Reinicia el contador a cero cada vez que empieza a buscar una palabra distinta.
    veces = 0

    # Recorre todos los mensajes para buscar la palabra actual.
    for mensaje in mensajes:
        # Pasa el mensaje a minúsculas y comprueba si contiene la palabra.
        # Por ejemplo, al buscar "curso" también encuentra "CURSO" y "cursos".
        if palabra in mensaje.lower():
            # Suma un mensaje al contador, aunque la palabra aparezca varias veces en él.
            veces += 1

    # Al terminar de revisar todos los mensajes, añade el resultado a la lista.
    # Por ejemplo, si tres mensajes contienen "curso", añade "curso: 3".
    lineas_resumen.append(f"{palabra}: {veces}")

# Crea la carpeta "salidas" y las carpetas superiores que falten.
# exist_ok=True permite volver a ejecutar el programa si la carpeta ya existe.
SALIDAS.mkdir(parents=True, exist_ok=True)

# Forma la ruta del archivo donde se guardará el resumen.
ruta_resumen = SALIDAS / "m2u1_resumen.txt"

# Une las líneas del resumen con saltos de línea (\n) y las escribe en el archivo.
# Si el archivo ya existe, reemplaza su contenido por el resumen de esta ejecución.
ruta_resumen.write_text("\n".join(lineas_resumen), encoding="utf-8")

# Muestra en pantalla la ruta donde se ha guardado el resumen.
print(f"Resumen guardado en: {ruta_resumen}")

# Obtiene la fecha y la hora actuales y les da el formato año-mes-día hora:minuto.
momento = datetime.now().strftime("%Y-%m-%d %H:%M")

# Forma la ruta del archivo que guardará el historial de ejecuciones.
registro = SALIDAS / "m2u1_registro.txt"

# Abre el registro en modo "a" para añadir texto al final y conservar las entradas anteriores.
# Si el archivo aún no existe, lo crea. Al salir del bloque with, se cierra automáticamente.
with open(registro, "a", encoding="utf-8") as archivo:
    # Añade la fecha, la hora y el total de mensajes leídos tras descartar las líneas vacías.
    # El salto de línea final (\n) deja preparada la siguiente entrada del registro.
    archivo.write(f"{momento}, {len(mensajes)} mensajes\n")
