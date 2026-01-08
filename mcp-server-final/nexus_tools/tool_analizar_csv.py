#modulo analizar csv que de un total del contenido de las columnas

import csv
from typing import Dict, Any

def tool_analizar_csv(ruta_archivo: str) -> Dict[str, Any]:
    try:
        with open(ruta_archivo, mode='r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            for row in lector:
                print(f"Nombre: {row['name']}, Email: {row['email']}, Telefono: {row['phone']}")

            
            return {"content": f"Archivo CSV analizado correctamente: {ruta_archivo}"}
    except FileNotFoundError:
        return {"error": f"No se encontró el archivo: {ruta_archivo}"}
    except Exception as e:
        return {"error": str(e)}