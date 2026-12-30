from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
SALIDAS = BASE / "salidas"

REGLAS = {
    "revisión humana": ["no me llega", "problema"],
    "horario": ["cuándo", "horario", "tarde", "mañana"],
    "requisitos": ["requisito", "puedo hacer", "necesito"],
    "certificado": ["certificado", "título", "diploma"],
}


def leer_mensajes(ruta):
    """Devuelve las líneas no vacías, sin espacios."""
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    return [l.strip() for l in lineas if l.strip()]


def clasificar(mensaje, reglas):
    """Primera categoría con alguna palabra en el mensaje."""
    texto = mensaje.lower()
    for categoria, palabras in reglas.items():
        for palabra in palabras:
            if palabra in texto:
                return categoria
        # si alguna palabra está en texto, return categoria
    return "revisión humana"


def informe(mensajes, reglas):
    """Devuelve las líneas: resumen por categoría y detalle."""
    recuento = {}
    detalle = []
    for mensaje in mensajes:
        categoria = clasificar(mensaje, reglas)
        recuento[categoria] = recuento.get(categoria, 0) + 1
        detalle.append(f"{categoria}: {mensaje}")
    lineas = [f"Mensajes: {len(mensajes)}"]
    for categoria in reglas:
        lineas.append(f"{categoria}: {recuento.get(categoria, 0)}")
    # una línea por categoría de reglas: "horario: 4"
    lineas.append("")
    lineas = lineas + detalle
    return lineas


mensajes = leer_mensajes(DATOS / "m2u1_mensajes.txt")
SALIDAS.mkdir(parents=True, exist_ok=True)
destino = SALIDAS / "m2u1_informe-mensajes_v01.txt"
with open(destino, "w", encoding="utf-8") as archivo:
    for linea in informe(mensajes, REGLAS):
        archivo.write(linea + "\n")
print(destino.read_text(encoding="utf-8"))
