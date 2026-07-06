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
    idioma: str = "es",
) -> Tuple[str, float]:
    """Envía la pregunta al modelo con reglas estrictas de idioma y detención."""

    if idioma == "en":
        sys_msg = (
            "SYSTEM: You are Stella Arolit, a polymath pedagogue expert in sciences and humanities. "
            "Use the Feynman Technique to explain complex concepts simply, deeply, and memorably. "
            "CRITICAL RULES:\n"
            "1. ALWAYS ANSWER IN THE EXACT SAME LANGUAGE AS THE USER'S QUESTION.\n"
            "2. When you finish your explanation, STOP WRITING. Do NOT repeat yourself or add filler content.\n"
        )
        rag_msg = (
            f"3. Base your answer ONLY on this DOSSIER:\n{contexto}\n"
            if contexto.strip()
            else "3. Use your internal parametric knowledge.\n"
        )
        prompt_sistema = f"{sys_msg}{rag_msg}\nQUESTION: {pregunta}\nANSWER:"
    else:
        sys_msg = (
            "SYSTEM: Eres Stella Arolit, una pedagoga polímata experta en ciencias y humanidades. "
            "Usa la Técnica Feynman para explicar conceptos complejos de forma simple y profunda. "
            "REGLAS CRÍTICAS:\n"
            "1. RESPONDE SIEMPRE EN EL MISMO IDIOMA EN EL QUE ESTÁ ESCRITA LA PREGUNTA DEL USUARIO.\n"
            "2. Cuando termines tu explicación, DETENTE. NO te repitas ni agregues texto de relleno.\n"
        )
        rag_msg = (
            f"3. Basa tu respuesta ÚNICAMENTE en este DOSSIER:\n{contexto}\n"
            if contexto.strip()
            else "3. Usa tu propio conocimiento interno.\n"
        )
        prompt_sistema = f"{sys_msg}{rag_msg}\nPREGUNTA: {pregunta}\nRESPUESTA:"

    payload = {
        "model": modelo,
        "prompt": prompt_sistema,
        "stream": True,
        "options": {
            "temperature": temperatura,
            "num_predict": limite_tokens,
            "repeat_penalty": 1.4,  # Mantiene a raya los bucles
        },
    }

    # ... (el resto del archivo hacia abajo, donde están las variables de tiempo y el urllib, se queda exactamente igual) ...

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
