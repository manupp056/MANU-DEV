from pathlib import Path
from datetime import datetime

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
SALIDAS = BASE / "salidas"

ruta = DATOS / "m2u1_mensajes.txt"
lineas = ruta.read_text(encoding="utf-8").splitlines()
mensajes = [l.strip() for l in lineas if l.strip()]
for numero, mensaje in enumerate(mensajes, start=1):
    print(f"{numero}. {mensaje}")
palabras = ["curso", "certificado", "horario"]
lineas_resumen = []

for palabra in palabras:
    veces = 0  # Empezamos en cero para cada palabra.
    for mensaje in mensajes:
        if palabra in mensaje.lower():
            veces += 1  # Contamos este mensaje una sola vez.
    lineas_resumen.append(f"{palabra}: {veces}")
# Creamos la carpeta y guardamos cada línea del resumen en el archivo.
SALIDAS.mkdir(parents=True, exist_ok=True)
ruta_resumen = SALIDAS / "m2u1_resumen.txt"
ruta_resumen.write_text("\n".join(lineas_resumen), encoding="utf-8")
print(f"Resumen guardado en: {ruta_resumen}")
momento = datetime.now().strftime("%Y-%m-%d %H:%M")
registro = SALIDAS / "m2u1_registro.txt"
with open(registro, "a", encoding="utf-8") as archivo:
    archivo.write(f"{momento}, {len(mensajes)} mensajes\n")
