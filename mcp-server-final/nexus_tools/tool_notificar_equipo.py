#modulo notificaciones whatsapp

import pywhatkit
from typing import Any, Dict



def tool_notificar_equipo(numero: str, mensaje: str) -> Dict[str, Any]:
    try:
        pywhatkit.sendwhatmsg_instantly(numero, mensaje)
        return {"status": "success", "message": f"Mensaje enviado exitosamente a {numero}"}
    except Exception as e:
        return {"status": "error", "message": f"Error al enviar el mensaje a {numero}: {str(e)}"}