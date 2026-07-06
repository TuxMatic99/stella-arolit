# -*- coding: utf-8 -*-
"""
Corteza Prefrontal (IA Ligera)
Usa TinyLlama para tareas cognitivas rápidas como resúmenes y extracción de datos.
"""

import json
import urllib.request
from maria.config import OLLAMA_API_URL, AGENTE_PREFRONTAL


def resumir_texto(texto: str) -> str:
    """Envía un texto a TinyLlama para generar un resumen ultrarrápido."""
    if not texto.strip():
        return "No hay texto para resumir."

    prompt = f"Resume la idea principal del siguiente texto en una sola frase breve y directa en español:\n\nTEXTO:\n{texto}\n\nRESUMEN:"

    payload = {
        "model": AGENTE_PREFRONTAL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2,  # Muy baja creatividad, máxima precisión
            "num_predict": 100,  # Respuesta corta garantizada
        },
    }

    try:
        req = urllib.request.Request(
            OLLAMA_API_URL, data=json.dumps(payload).encode("utf-8"), method="POST"
        )
        res_data = json.loads(
            urllib.request.urlopen(req, timeout=500).read().decode("utf-8")
        )
        return res_data.get("response", "").strip()
    except urllib.error.URLError:
        return "Error: No se pudo conectar a Ollama. ¿Está el servicio activo?"
    except Exception as e:
        return f"Error de inferencia ({AGENTE_PREFRONTAL}): {e}"
