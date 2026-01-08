#modulo organizar carpetas
import os
import shutil
from collections import defaultdict
import time
from typing import Dict, Any

def tool_organizar_directorio(ruta: str, criterio: str) -> Dict[str, Any]:

    if not os.path.exists(ruta):
        return {"error": "La ruta especificada no existe."}

    archivos = [f for f in os.listdir(ruta) if os.path.isfile(os.path.join(ruta, f))]
    organizacion = defaultdict(list)

    if criterio == "extension":
        for archivo in archivos:
            ext = os.path.splitext(archivo)[1][1:] or "sin_extension"
            organizacion[ext].append(archivo)

        for ext, archivos_ext in organizacion.items():
            carpeta_ext = os.path.join(ruta, ext)
            os.makedirs(carpeta_ext, exist_ok=True)
            for archivo in archivos_ext:
                shutil.move(os.path.join(ruta, archivo), os.path.join(carpeta_ext, archivo))

    elif criterio == "fecha":
        for archivo in archivos:
            fecha_mod = os.path.getmtime(os.path.join(ruta, archivo))
            fecha_str = time.strftime("%Y-%m-%d", time.localtime(fecha_mod))
            organizacion[fecha_str].append(archivo)

        for fecha, archivos_fecha in organizacion.items():
            carpeta_fecha = os.path.join(ruta, fecha)
            os.makedirs(carpeta_fecha, exist_ok=True)
            for archivo in archivos_fecha:
                shutil.move(os.path.join(ruta, archivo), os.path.join(carpeta_fecha, archivo))
    else:
        return {"error": "Criterio no válido. Use 'extension' o 'fecha'."}

    return {"mensaje": f"Directorio organizado por {criterio}."}