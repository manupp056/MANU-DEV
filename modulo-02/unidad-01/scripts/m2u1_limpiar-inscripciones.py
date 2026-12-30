# Último día en el que se puede solicitar la inscripción al TP-205.
from pathlib import Path
import csv
INSCRIPCION_HASTA = "2026-11-09"


def normalizar_correo(correo):
    """Quita los espacios de los extremos y pasa el correo a minúsculas."""
    return correo.strip().lower()


def correo_valido(correo):
    """Devuelve True si el correo contiene @ y termina en .org, .com o .es."""
    # Limpiamos el correo antes de comprobar su terminación.
    correo = normalizar_correo(correo)
    return "@" in correo and correo.endswith((".org", ".com", ".es"))


def decidir_inscripcion(correo, plazas_libres, fecha_solicitud,
                        tiene_tp101, prueba_superada):
    """Devuelve el mensaje que corresponde a la solicitud de inscripción al TP-205."""
    # Las reglas se comprueban en orden. Cada return termina la función.

    # Regla 1. Si el correo no es válido, la solicitud queda pendiente de revisión.
    if not correo_valido(correo):
        return "Pendiente de revisión: el correo no es válido."

    # Regla 2. Si quedan cero plazas, la persona pasa a la lista de espera.
    elif plazas_libres == 0:
        return "Lista de espera: no quedan plazas."

    # Regla 3. Con fechas en formato AAAA-MM-DD, > indica una fecha posterior.
    # El propio día 2026-11-09 todavía está dentro del plazo.
    elif fecha_solicitud > INSCRIPCION_HASTA:
        return f"Rechazada: el plazo terminó el {INSCRIPCION_HASTA}."

    # Regla 4. Basta con tener el TP-101 o haber superado la prueba.
    # Si ambas condiciones son False, se ofrece la prueba de nivel.
    elif not (tiene_tp101 or prueba_superada):
        return "Ofrecer la prueba de nivel: no consta el TP-101."

    # Regla 5. El correo es válido, quedan plazas, está en plazo y cumple el requisito.
    else:
        return "Aceptada."


# Ejemplo inicial. Daniel tiene el TP-101, así que cumple el requisito. → Aceptada.
print(decidir_inscripcion("daniel.prieto@example.org", 3, "2026-11-05", True, False))

# 1. Falta la @. → Pendiente de revisión: el correo no es válido.
print(decidir_inscripcion("daniel.prieto.example.org", 3, "2026-11-05", True, False))

# 2. Quedan cero plazas. → Lista de espera: no quedan plazas.
print(decidir_inscripcion("daniel.prieto@example.org", 0, "2026-11-05", True, False))

# 3. La solicitud llega un día tarde. → Rechazada: el plazo terminó el 2026-11-09.
print(decidir_inscripcion("daniel.prieto@example.org", 3, "2026-11-10", True, False))

# 4. No tiene el TP-101 y tampoco ha superado la prueba.
# → Ofrecer la prueba de nivel: no consta el TP-101.
print(decidir_inscripcion("daniel.prieto@example.org", 3, "2026-11-05", False, False))

# 5. La solicitud llega el último día de plazo. → Aceptada.
print(decidir_inscripcion("daniel.prieto@example.org", 3, "2026-11-09", True, False))

# 6. El correo llega con espacios en los extremos y en mayúsculas. → Aceptada.
print(decidir_inscripcion(
    "  DANIEL.PRIETO@EXAMPLE.ORG  ", 3, "2026-11-05", True, False))

# Desde el archivo .py, subimos dos niveles hasta la carpeta del proyecto.
BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
SALIDAS = BASE / "salidas"

# Relacionamos cada variante del nombre o código con el código oficial.
EQUIVALENCIAS = {
    "PYTHON": "TP-205",
    "TP205": "TP-205",
    "TP 205": "TP-205",
    "OFIMÁTICA": "TP-101",
}

# Terminaciones de correo admitidas en esta práctica.
DOMINIOS = (".org", ".com", ".es")


def normalizar_nombre(nombre):
    """Quita espacios sobrantes y pone mayúsculas iniciales."""
    # split() separa las palabras y " ".join(...) las une con un solo espacio.
    # title() pone en mayúscula la inicial de cada palabra.
    return " ".join(nombre.split()).title()


# 1. Corrige las minúsculas y los espacios sobrantes, incluso entre palabras.
assert normalizar_nombre("  marcos   gil ") == "Marcos Gil"

# 2. Conserva un nombre que ya está bien escrito.
assert normalizar_nombre("Irene Soto") == "Irene Soto"

# 3. Quita los espacios de los extremos y conserva las mayúsculas correctas.
assert normalizar_nombre("  Daniel Prieto ") == "Daniel Prieto"


def normalizar_correo(correo):
    """Quita los espacios de los extremos y devuelve el correo en minúsculas."""
    return correo.strip().lower()


# Corrige los espacios de los extremos y las mayúsculas.
assert normalizar_correo(
    "  Marcos.Gil@Example.org ") == "marcos.gil@example.org"

# Conserva un correo que ya está normalizado.
assert normalizar_correo("irene.soto@example.org") == "irene.soto@example.org"

# Si el campo solo contiene espacios, devuelve una cadena vacía.
assert normalizar_correo("   ") == ""


def correo_valido(correo):
    """Devuelve True si el correo cumple las tres condiciones."""
    return (
        correo.count("@") == 1          # Tiene exactamente una arroba.
        and not correo.startswith("@")  # Hay texto antes de la arroba.
        and correo.endswith(DOMINIOS)   # Termina en .org, .com o .es.
    )


assert correo_valido("irene.soto@example.org")
assert not correo_valido("sara.medina@example")
assert not correo_valido("@example.org")


def normalizar_curso(texto):
    """Normaliza el texto del curso y devuelve su código si hay una equivalencia."""
    # Quita los espacios de los extremos y convierte el texto a mayúsculas.
    texto = texto.strip().upper()

    # Si la clave existe, devuelve su código. Si no, devuelve el texto ya normalizado.
    return EQUIVALENCIAS.get(texto, texto)


assert normalizar_curso("TP 205") == "TP-205"
assert normalizar_curso("tp-310") == "TP-310"
assert normalizar_curso("TP-999") == "TP-999"


def normalizar_fecha(texto):
    """Convierte una fecha con barras al formato AAAA-MM-DD."""
    if "/" in texto:
        # Separa las tres partes en el orden en que llegan.
        dia, mes, anio = texto.split("/")

        # Coloca el año primero y usa dos cifras para el mes y el día.
        return f"{anio}-{mes.zfill(2)}-{dia.zfill(2)}"

    # Si la fecha no lleva barras, la devuelve tal como llegó.
    return texto


assert normalizar_fecha("06/11/2026") == "2026-11-06"
assert normalizar_fecha("2026-11-02") == "2026-11-02"
print("Funciones: todo correcto")


def leer_csv(ruta):
    """Devuelve las filas de un CSV como diccionarios."""
    with open(ruta, newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def limpiar(fila, plazos):
    """Devuelve la fila normalizada y sus motivos de rechazo."""
    limpia = {
        "fecha": normalizar_fecha(fila["fecha"]),
        "nombre": normalizar_nombre(fila["nombre"]),
        "correo": normalizar_correo(fila["correo"]),
        "curso": normalizar_curso(fila["curso"]),
    }
    motivos = []
    if not limpia["correo"]:
        motivos.append("falta el correo")
    elif not correo_valido(limpia["correo"]):
        motivos.append("correo no válido")
    # reglas del curso: desconocido y fuera de plazo
    return limpia, motivos


def procesar(filas, plazos):
    """Separa las filas en válidas y rechazadas."""
    validas = []
    rechazadas = []
    for fila in filas:
        limpia, motivos = limpiar(fila, plazos)
        if motivos:
            limpia["motivo"] = "; ".join(motivos)
            rechazadas.append(limpia)
        else:
            validas.append(limpia)
    return validas, rechazadas


cursos = leer_csv(DATOS / "m2u1_cursos.csv")
plazos = {c["codigo"]: c["inscripcion_hasta"] for c in cursos}
filas = leer_csv(DATOS / "m2u1_inscripciones.csv")
validas, rechazadas = procesar(filas, plazos)
print("Válidas:", len(validas), "y rechazadas:", len(rechazadas))
