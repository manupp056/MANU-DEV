def semanas_completas(horas, horas_por_sesion, sesiones_por_semana=2):
    """Devuelve cuántas semanas completas dura un curso."""
    sesiones = horas // horas_por_sesion
    return sesiones // sesiones_por_semana


assert semanas_completas(60, 3) == 10
assert semanas_completas(40, 3) == 6
assert semanas_completas(20, 2, sesiones_por_semana=5) == 2
print("semanas_completas: correcto")
