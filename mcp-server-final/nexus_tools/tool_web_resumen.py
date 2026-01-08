#modulo scraping web
from bs4 import BeautifulSoup
import requests
from typing import Dict, Any

def tool_web_resumen(url: str) -> Dict[str, Any]:
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ...",
        "Accept-Language": "es-ES,es;q=0.9",
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        titulo = soup.title.string if soup.title else 'Sin título'
        parrafos = soup.find_all('p')
        texto_limpio = '\n'.join(p.get_text() for p in parrafos)

        return {
            "titulo": titulo,
            "texto": texto_limpio
        }
    except requests.RequestException as e:
        return {"error": f"No se pudo acceder a la URL: {e}"}