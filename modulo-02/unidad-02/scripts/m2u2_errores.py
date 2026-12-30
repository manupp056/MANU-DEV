"""Resumen de inscripciones por curso. Versión corregida."""

PLAZAS = {"TP-101": 20, "TP-205": 12, "TP-310": 30}


def normalizar_curso(texto):
    """Devuelve el código oficial: mayúsculas, sin espacios y con guion."""
    texto = texto.strip().replace(" ", "-").upper()
    return texto


def contar_por_curso(cursos):
    """Devuelve cuántas inscripciones hay de cada curso."""
    recuento = {}
    for codigo in cursos:
        codigo = normalizar_curso(codigo)
        recuento[codigo] = recuento.get(codigo, 0) + 1
    return recuento


def ocupacion(codigo, inscritos):
    """Devuelve la ocupación del curso entre 0 y 1."""
    return inscritos / PLAZAS[codigo]


cursos = ["TP-205", " tp-205", "TP-101", "TP-205", "tp 310", "TP-310 "]
recuento = contar_por_curso(cursos)
for codigo, plazas in PLAZAS.items():
    inscritos = recuento.get(codigo, 0)
    if inscritos:
        print(
            f"{codigo}: {inscritos} inscritos · ocupación {ocupacion(codigo, inscritos):.0%}")
