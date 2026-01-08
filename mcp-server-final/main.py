# PROYECTO FINAL (Integración Total)

#Todos los temas vistos + Servidor MCP.

### Proyecto Final: "NEXUS: Servidor de Herramientas para IA"

#*Duración:* 3 días.

#Descripción General:

#El estudiante construirá un Servidor MCP (Model Context Protocol). El objetivo no es hacer una IA, sino crear el "cuerpo" que una IA (como Gemini) utilizaría para interactuar con la computadora del estudiante. NEXUS expondrá todas las habilidades aprendidas en el curso como "herramientas".

#*Arquitectura del Proyecto:*

#1. *Estructura del Proyecto:*
#    - Uso estricto de entorno virtual (uv o venv).
#   - Archivo main.py (Servidor FastMCP).
#    - Paquete nexus_tools/ con módulos importados.
#2. Herramientas a Desarrollar (Tools):
    
#    El servidor debe exponer al menos 4 herramientas funcionales decoradas con @mcp.tool:
    
#    - tool_analizar_csv(ruta): Reutiliza lógica del Proyecto 2. Lee un CSV y devuelve un resumen JSON (total de deuda, promedio, etc.).
#    - tool_web_resumen(url): Reutiliza lógica del Proyecto 3. Hace scraping a una URL y devuelve título y texto limpio.
#    - tool_organizar_directorio(ruta): Reutiliza lógica del Proyecto 3 (OS). Ordena una carpeta por extensiones o fechas.
#    - tool_notificar_equipo(mensaje, numeros): Reutiliza lógica del Proyecto 2 (WhatsApp). Envía mensajes.
#3. *Integración y Lógica:*
#    - El alumno debe implementar validaciones robustas.
#    - Las respuestas deben estar formateadas correctamente para que la IA las entienda (JSON/Texto).
#4. *Entregable Final:*
#    - Código fuente completo.
#    - Archivo de configuración JSON para el cliente MCP.
#    - *El éxito del proyecto es que la IA logre ejecutar esa cadena de comandos usando el código Python del alumno.*

import sys
from fastmcp import FastMCP
import json
from typing import Any, Dict
from nexus_tools.tool_notificar_equipo import tool_notificar_equipo   
from nexus_tools.tool_organizar_directorio import tool_organizar_directorio
from nexus_tools.tool_web_resumen import tool_web_resumen
from nexus_tools.tool_analizar_csv import tool_analizar_csv
#nombre del servidor
mcp = FastMCP("Servidor NEXUS Alfredo", "1.0.0")

#formateador de respuestas
def format_response(data: Any) -> Dict[str, Any]:
    if isinstance(data, str):
        payload = data
    else:
        payload = json.dumps(data, indent=4, ensure_ascii=False)
    
    return {"content": [{
        "type": "text",
        "text": payload
    }]} 

#modulo notificaciones whatsapp

@mcp.tool(name="tool_notificar_equipo", description="Envía un mensaje de WhatsApp a un número específico.")
def tool_notificar_equipo_wrapper(numero: str, mensaje: str) -> Dict[str, Any]:
    return tool_notificar_equipo(numero, mensaje)


#modulo csv
@mcp.tool(name="tool_analizar_csv", description="Analiza un archivo CSV y devuelve un resumen.")
def tool_analizar_csv_wrapper(ruta_archivo: str) -> Dict[str, Any]:
    return tool_analizar_csv(ruta_archivo)


#modulo scraping web
@mcp.tool(name="tool_web_resumen", description="Hace scraping a una URL y devuelve título y texto limpio.")
def tool_web_resumen_wrapper(url: str) -> Dict[str, Any]:
    return tool_web_resumen(url)


#modulo organizar carpetas
@mcp.tool(name="tool_organizar_directorio", description="Organiza una carpeta por extensiones o fechas.")
def tool_organizar_directorio_wrapper(ruta: str, criterio: str) -> Dict[str, Any]:
    return tool_organizar_directorio(ruta, criterio)






def main():
    print("Iniciando el Servidor NEXUS...", flush=True)

    try:
        if hasattr(mcp, "run_server_async"):
            import asyncio
            asyncio.run(mcp.run_stdio_async())
        else:
            
            mcp.run()
    except Exception as e:
        import traceback
        print ("Error al iniciar el servidor MCP:", file=sys.stderr)
        traceback.print_exc()


if __name__ == "__main__":
    main()
