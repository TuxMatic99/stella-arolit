# -*- coding: utf-8 -*-
"""
Motor de Redacción Principal (Cerebro Superior)
Utiliza modelos pesados (Gemma/Qwen) para generar respuestas extensas y fluidas (Streaming).
"""

import json
import urllib.request
from typing import Tuple
from maria.config import OLLAMA_API_URL


def redactar_ensayo_streaming(
    pregunta: str,
    contexto: str,
    dominio: str,
    modelo: str,
    temperatura: float,
    limite_tokens: int,
) -> Tuple[str, float]:
    """
    Envía el contexto y la pregunta al modelo de IA y muestra la respuesta letra por letra.

    Returns:
        Tupla con (Respuesta_Final_Completa, Velocidad_Tokens_por_Segundo)
    """
    # 1. Definición del Prompt (La personalidad de Stella)
    if dominio == "FILOSOFIA":
        prompt_sistema = f"""SYSTEM: Eres un sabio filósofo. Escribe un ensayo profundo en ESPAÑOL usando ÚNICAMENTE las ideas extraídas del dossier. EXPLICA a detalle cada punto, no escatimes en palabras.
IDEAS CLAVE DEL DOSSIER:\n{contexto}\nPREGUNTA A RESPONDER: {pregunta}\nENSAYO FILOSÓFICO COMPLETO:"""
    else:
        prompt_sistema = f"""SYSTEM: Eres un profesor erudito. Escribe un ensayo académico en ESPAÑOL basado ÚNICAMENTE en las IDEAS extraídas del dossier. Explica a fondo cada concepto, usa ejemplos si es necesario.
IDEAS CLAVE DEL DOSSIER:\n{contexto}\nPREGUNTA A RESPONDER: {pregunta}\nENSAYO UNIVERSITARIO COMPLETO:"""

    payload = {
        "model": modelo,
        "prompt": prompt_sistema,
        "stream": True,  # Clave para el efecto "máquina de escribir"
        "options": {
            "temperature": temperatura,
            "num_predict": limite_tokens,
            "repeat_penalty": 1.2,
        },
    }

    respuesta_final = ""
    eval_count = 0
    eval_dur_ns = 0
    velocidad_tps = 0.0

    C_MARIA = "\033[93m"  # Yellow
    C_RESET = "\033[0m"

    try:
        req = urllib.request.Request(
            OLLAMA_API_URL, data=json.dumps(payload).encode("utf-8"), method="POST"
        )

        print(f"\n{C_MARIA}Stella Arolit:{C_RESET} ", end="", flush=True)

        with urllib.request.urlopen(req, timeout=3600) as response:
            for linea in response:
                if linea:
                    chunk = json.loads(linea)
                    fragmento_texto = chunk.get("response", "")

                    # Imprimir letra por letra en la terminal
                    print(fragmento_texto, end="", flush=True)
                    respuesta_final += fragmento_texto

                    # Cuando la IA termina, recolectamos métricas de rendimiento
                    if chunk.get("done"):
                        eval_count = chunk.get("eval_count", 0)
                        eval_dur_ns = chunk.get("eval_duration", 0)
                        break

        # 2. Cálculo Forense de Rendimiento (Protegiendo el Celeron)
        if eval_dur_ns > 0:
            velocidad_tps = eval_count / (eval_dur_ns / 1e9)

        print("\n")  # Salto de línea final al terminar de hablar
        return respuesta_final.strip(), velocidad_tps

    except Exception as e:
        error_msg = f"Error crítico en el motor de inferencia: {e}"
        print(error_msg)
        return error_msg, 0.0
