"""Limpia las inscripciones de noviembre y separa las válidas de las rechazadas."""
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
SALIDAS = BASE / "salidas"

EQUIVALENCIAS = {"PYTHON": "TP-205", "TP205": "TP-205",
                 "TP 205": "TP-205", "OFIMÁTICA": "TP-101"}
DOMINIOS = (".org", ".com", ".es")


def normalizar_nombre(nombre):
    """Quita espacios sobrantes y pone mayúscula inicial a cada palabra."""
    return " ".join(nombre.split()).title()


def normalizar_correo(correo):
    """Quita espacios y pasa a minúsculas."""
    return correo.strip().lower()


def correo_valido(correo):
    """True si el correo tiene una sola @, algo antes y un dominio conocido."""
    return correo.count("@") == 1 and not correo.startswith("@") and correo.endswith(DOMINIOS)


def normalizar_curso(texto):
    """Devuelve el código oficial del curso."""
    texto = texto.strip().upper()
    return EQUIVALENCIAS.get(texto, texto)


def normalizar_fecha(texto):
    """Devuelve la fecha en AAAA-MM-DD; acepta también DD/MM/AAAA."""
    texto = texto.strip()
    if "/" in texto:
        dia, mes, anio = texto.split("/")
        return f"{anio}-{mes}-{dia}"
    return texto


def leer_csv(ruta):
    """Devuelve las filas de un CSV como lista de diccionarios."""
    with open(ruta, newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def limpiar_inscripcion(fila, plazos):
    """Devuelve la inscripción normalizada y la lista de motivos de rechazo."""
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
    if limpia["curso"] not in plazos:
        motivos.append(f"curso desconocido ({limpia['curso']})")
    elif limpia["fecha"] > plazos[limpia["curso"]]:
        motivos.append(f"fuera de plazo (cerró el {plazos[limpia['curso']]})")
    return limpia, motivos


def procesar(filas, plazos):
    """Separa las filas en válidas y rechazadas; detecta duplicados por correo y curso."""
    validas, rechazadas, vistas = [], [], []
    for fila in filas:
        limpia, motivos = limpiar_inscripcion(fila, plazos)
        clave = (limpia["correo"], limpia["curso"])
        if not motivos and clave in vistas:
            motivos.append("duplicada")
        if motivos:
            limpia["motivo"] = "; ".join(motivos)
            rechazadas.append(limpia)
        else:
            validas.append(limpia)
            vistas.append(clave)
    return validas, rechazadas


def escribir_csv(ruta, filas, columnas):
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)


def informe(validas, rechazadas, plazos):
    """Devuelve el texto del informe."""
    por_curso = {}
    for fila in validas:
        por_curso[fila["curso"]] = por_curso.get(fila["curso"], 0) + 1
    lineas = [f"Inscripciones leídas: {len(validas) + len(rechazadas)}",
              f"Válidas: {len(validas)}", f"Rechazadas: {len(rechazadas)}", "", "Válidas por curso:"]
    for codigo in plazos:
        lineas.append(f"  {codigo}: {por_curso.get(codigo, 0)}")
    if not rechazadas:
        lineas.append("No hay inscripciones rechazadas.")
        return "\n".join(lineas) + "\n"
    lineas += ["", "Rechazadas:"]
    for fila in rechazadas:
        lineas.append(f"  {fila['nombre']}: {fila['motivo']}")
    return "\n".join(lineas) + "\n"


plazos = {curso["codigo"]: curso["inscripcion_hasta"]
          for curso in leer_csv(DATOS / "m2u1_cursos.csv")}
filas = leer_csv(DATOS / "m2u1_inscripciones.csv")

validas, rechazadas = procesar(filas, plazos)
SALIDAS.mkdir(parents=True, exist_ok=True)
escribir_csv(SALIDAS / "m2u2_inscripciones-validas_v01.csv",
             validas, ["fecha", "nombre", "correo", "curso"])
escribir_csv(SALIDAS / "m2u2_inscripciones-rechazadas_v01.csv",
             rechazadas, ["fecha", "nombre", "correo", "curso", "motivo"])
texto = informe(validas, rechazadas, plazos)
(SALIDAS / "m2u2_informe-inscripciones_v01.txt").write_text(texto, encoding="utf-8")
print(texto)
