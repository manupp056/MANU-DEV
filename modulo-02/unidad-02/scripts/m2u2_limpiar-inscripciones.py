"""Limpia las inscripciones de noviembre y separa las válidas de las rechazadas."""
import csv
from datetime import datetime
from pathlib import Path

# Las rutas parten de la ubicación del script, no del directorio desde el que se ejecuta.
BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
SALIDAS = BASE / "salidas"

# Convierte distintas formas de escribir un curso en su código oficial.
EQUIVALENCIAS = {
    "PYTHON": "TP-205",
    "TP205": "TP-205",
    "TP 205": "TP-205",
    "OFIMÁTICA": "TP-101",
    "OFIMATICA": "TP-101",
    "TP101": "TP-101",
    "TP 101": "TP-101",
    "TP310": "TP-310",
    "TP 310": "TP-310",
}
PARTICULAS_NOMBRE = {"de", "del", "la", "las", "los", "y"}


def normalizar_nombre(nombre):
    """Quita espacios sobrantes y pone mayúscula inicial a cada palabra."""
    # Las partículas del nombre permanecen en minúscula después de la primera palabra.
    palabras = nombre.split()
    return " ".join(
        p.lower() if i > 0 and p.lower() in PARTICULAS_NOMBRE else p.title()
        for i, p in enumerate(palabras)
    )


def normalizar_correo(correo):
    """Quita espacios extremos y pasa a minúsculas."""
    return correo.strip().lower()


def correo_valido(correo):
    """True si el correo tiene formato básico válido (local@dominio.tld) sin espacios."""
    # Se comprueba el formato básico, no si el buzón existe realmente.
    if not correo or any(c.isspace() for c in correo) or correo.count("@") != 1:
        return False
    local, dominio = correo.split("@")
    if not local or local.startswith(".") or local.endswith(".") or ".." in local:
        return False
    etiquetas = dominio.split(".")
    return (
        len(etiquetas) >= 2
        and all(etiquetas)
        and len(etiquetas[-1]) >= 2
        and etiquetas[-1].isalpha()
    )


def normalizar_curso(texto):
    """Devuelve el código oficial del curso."""
    texto = " ".join(texto.split()).upper()
    return EQUIVALENCIAS.get(texto, texto)


def parsear_fecha(texto):
    """Convierte AAAA-MM-DD o DD/MM/AAAA en un objeto date; si no es válida, devuelve None."""
    texto = texto.strip()
    # Se aceptan dos formatos de entrada y se convierten al mismo tipo interno.
    for formato in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            continue
    return None


def normalizar_fecha(texto):
    """Devuelve la fecha en AAAA-MM-DD; si no es válida, devuelve el texto limpio."""
    fecha = parsear_fecha(texto)
    return fecha.isoformat() if fecha else texto.strip()


def leer_csv(ruta):
    """Devuelve las filas de un CSV como lista de diccionarios."""
    with open(ruta, newline="", encoding="utf-8-sig") as archivo:
        return list(csv.DictReader(archivo, restval=""))


def limpiar_inscripcion(fila, plazos):
    """Devuelve la inscripción normalizada y la lista de motivos de rechazo."""
    # Primero se normalizan los datos para validar y exportar un formato común.
    fecha_obj = parsear_fecha(fila["fecha"])
    limpia = {
        "fecha": fecha_obj.isoformat() if fecha_obj else fila["fecha"].strip(),
        "nombre": normalizar_nombre(fila["nombre"]),
        "correo": normalizar_correo(fila["correo"]),
        "curso": normalizar_curso(fila["curso"]),
    }
    motivos = []
    # Se acumulan todos los errores de la fila, en lugar de detenerse en el primero.
    if not limpia["nombre"]:
        motivos.append("falta el nombre")
    if not limpia["correo"]:
        motivos.append("falta el correo")
    elif not correo_valido(limpia["correo"]):
        motivos.append("correo no válido")
    if not limpia["fecha"]:
        motivos.append("falta la fecha")
    elif fecha_obj is None:
        motivos.append(f"fecha no válida ({limpia['fecha']})")
    if limpia["curso"] not in plazos:
        motivos.append(f"curso desconocido ({limpia['curso']})")
    elif fecha_obj is not None:
        plazo_obj = parsear_fecha(plazos[limpia["curso"]])
        if plazo_obj is not None and fecha_obj > plazo_obj:
            motivos.append(
                f"fuera de plazo (cerró el {plazo_obj.isoformat()})")
    return limpia, motivos


def procesar(filas, plazos):
    """Separa las filas en válidas y rechazadas; detecta duplicados por correo y curso."""
    # 'vistas' guarda las combinaciones ya aceptadas para detectar duplicados.
    validas, rechazadas, vistas = [], [], set()
    for fila in filas:
        limpia, motivos = limpiar_inscripcion(fila, plazos)
        clave = (limpia["correo"], limpia["curso"])
        # Solo se considera duplicada una inscripción que por lo demás era válida.
        if not motivos and clave in vistas:
            motivos.append("duplicada")
        if motivos:
            limpia["motivo"] = "; ".join(motivos)
            rechazadas.append(limpia)
        else:
            validas.append(limpia)
            vistas.add(clave)
    return validas, rechazadas


def escribir_csv(ruta, filas, columnas):
    """Escribe una lista de diccionarios en un archivo CSV."""
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)


def informe(validas, rechazadas, plazos):
    """Devuelve el texto del informe."""
    # El resumen por curso cuenta únicamente las inscripciones válidas.
    por_curso = {}
    for fila in validas:
        por_curso[fila["curso"]] = por_curso.get(fila["curso"], 0) + 1
    lineas = [
        f"Inscripciones leídas: {len(validas) + len(rechazadas)}",
        f"Válidas: {len(validas)}",
        f"Rechazadas: {len(rechazadas)}",
        "",
        "Válidas por curso:",
    ]
    for codigo in plazos:
        lineas.append(f"  {codigo}: {por_curso.get(codigo, 0)}")
    if not rechazadas:
        lineas += ["", "No hay inscripciones rechazadas."]
        return "\n".join(lineas) + "\n"
    lineas += ["", "Rechazadas:"]
    for fila in rechazadas:
        nombre = fila["nombre"] or "(sin nombre)"
        lineas.append(f"  {nombre}: {fila['motivo']}")
    return "\n".join(lineas) + "\n"


def cargar_plazos(ruta):
    """Carga el diccionario {codigo_curso: fecha_limite_iso} desde el CSV de cursos."""
    # El diccionario permite consultar rápidamente la fecha límite de cada curso.
    plazos = {}
    for curso in leer_csv(ruta):
        codigo = normalizar_curso(curso["codigo"])
        fecha = parsear_fecha(curso["inscripcion_hasta"])
        if fecha is None:
            raise ValueError(
                f"Fecha límite no válida para {codigo}: {curso['inscripcion_hasta']!r}"
            )
        plazos[codigo] = fecha.isoformat()
    return plazos


def main():
    """Ejecuta la limpieza de inscripciones y genera los archivos de salida."""
    # Flujo principal: cargar datos -> procesar -> guardar CSV e informe.
    plazos = cargar_plazos(DATOS / "m2u1_cursos.csv")
    filas = leer_csv(DATOS / "m2u1_inscripciones.csv")

    validas, rechazadas = procesar(filas, plazos)
    # Se crea la carpeta de resultados si todavía no existe.
    SALIDAS.mkdir(parents=True, exist_ok=True)
    escribir_csv(SALIDAS / "m2u2_inscripciones-validas_v01.csv",
                 validas, ["fecha", "nombre", "correo", "curso"])
    escribir_csv(SALIDAS / "m2u2_inscripciones-rechazadas_v01.csv",
                 rechazadas, ["fecha", "nombre", "correo", "curso", "motivo"])
    texto = informe(validas, rechazadas, plazos)
    (SALIDAS / "m2u2_informe-inscripciones_v01.txt").write_text(texto, encoding="utf-8")
    print(texto)


docs: comentar script de limpieza de inscripciones

# Evita ejecutar el proceso si este archivo se importa como módulo.
if __name__ == "__main__":
    main()
